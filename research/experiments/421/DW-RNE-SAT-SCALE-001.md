# DW-RNE-SAT-SCALE-001 — Scaling and Generalization Protocol

**Research lead:** ASH, DW Labs LLC  
**Status:** Protocol established; execution pending recovery of the original TRANSFER-001 and ADAPTIVE-SEARCH-002 solver implementations and raw logs.  
**Purpose:** Determine whether the recorded RNE search-efficiency gains persist as 3-SAT instances grow in size and difficulty, and whether any observed scaling supports a polynomial-time claim.

## 1. Starting evidence (historical, not independently reproduced here)

The earlier research record reports:

- **TRANSFER-001:** approximately 5× fewer candidate checks on specially constructed instances sharing a satisfying assignment.
- **ADAPTIVE-SEARCH-002:** 20 structured satisfiable instances; 13.43% fewer decisions, 18.97% fewer clause scans, and 17.36% lower runtime for the RNE variant.
- Candidate solutions were reported as independently verified.

These are preliminary reported results. The original source code, exact instance files, run configuration, and raw per-instance logs must be recovered before the figures can be treated as independently reproduced measurements. The shared-witness construction in TRANSFER-001 must remain a separate test family; it cannot stand in for arbitrary 3-SAT.

## 2. Experimental question

Does retained search information reduce work as problem size grows, without changing SAT/UNSAT correctness, and does the resulting algorithm have a defensible polynomial worst-case bound?

Three claims must be evaluated separately:

1. **Correctness:** every SAT result includes a valid assignment; every UNSAT result is supported by a sound complete solver result or independently checkable certificate.
2. **Empirical scaling:** measured work grows at a lower rate than the baseline on specified instance families.
3. **Complexity proof:** a mathematical argument bounds worst-case work by a polynomial in total input length for every valid input.

Empirical scaling alone does not establish claim 3.

## 3. Instance matrix

Run all solver variants on identical, versioned instances. Use fixed, published seeds and retain every generated CNF.

| Family | Construction | Purpose |
|---|---|---|
| Random satisfiable | Planted assignments, multiple clause/variable ratios | Measure search on satisfiable inputs |
| Random unsatisfiable | Controlled generation near difficult regimes, with independently established UNSAT status | Test proof-of-unsatisfiability workload |
| Structured | Preserve the historical TRANSFER-001 and ADAPTIVE-SEARCH-002 families | Reproduce prior results |
| Adversarial | Formulas designed to defeat the RNE retention/pruning rule, including variable renamings and clause permutations | Detect hidden exponential behavior |
| Boundary/control | Tiny exhaustive instances and known easy families | Check correctness and instrumentation |

Suggested size ladder: n = 20, 30, 40, 60, 80, 120, 160 variables, subject to compute limits. For each size and family, generate at least 30 independent instances where feasible. Include multiple clause/variable ratios rather than selecting only favorable densities. Record the number of clauses m; complexity is measured against total encoded input length, not n alone.

## 4. Solver arms

- **A — Baseline:** a clearly identified complete SAT solver with fixed configuration.
- **B — RNE:** the exact retained-information algorithm from the historical experiments, with no unlogged changes.
- **C — Ablation:** same implementation as B with RNE retention disabled, to isolate the contribution of the retained state.

If a modern external solver is used as an additional reference, identify its version and configuration. Do not compare a complete solver against an incomplete heuristic as if they had equivalent correctness guarantees.

## 5. Required measurements

For every run, record:

- instance ID, family, n, m, seed, generator version, CNF SHA-256;
- solver commit, runtime version, machine/OS, configuration;
- SAT/UNSAT/UNKNOWN result and independent correctness-check result;
- wall time and CPU time, peak memory;
- decisions, propagations, conflicts, clause inspections/scans, candidate checks;
- RNE state size, cache hits/misses, retained/pruned states, and reason codes;
- timeout/resource limit and whether the run completed.

Preserve raw logs. Report per-instance data, medians, percentiles, worst observed values, and failures—not only averages or best cases. Never discard timeouts or regressions.

## 6. Correctness gates

1. Independently verify every SAT assignment against every clause.
2. For UNSAT, use a complete solver and retain a checkable proof trace where supported (for example, DRAT/LRAT); verify the proof independently.
3. Differential-test A, B, and C on the same instances.
4. Exhaustively enumerate all formulas for very small n where feasible.
5. Test variable renaming, clause permutation, literal permutation, duplicate clauses, tautologies, and equivalent encodings.
6. Ensure any RNE pruning rule is logically sound: it must not discard a state needed by a satisfying assignment or an UNSAT proof.

A disagreement is a correctness failure until resolved. A timeout is not an UNSAT result.

## 7. Scaling analysis

Plot each work metric against total input size and n, using log-log axes where appropriate. Fit descriptive growth models only over declared ranges. Compare polynomial and exponential candidate curves, but label curve fits as empirical descriptions, not proofs.

Report:
- baseline versus RNE speedup and work ratios by family and size;
- scaling exponents with uncertainty and sensitivity to excluded/timeout cases;
- worst-case regressions and adversarial results;
- whether gains survive on held-out seeds and unseen instance families;
- whether memory retention itself becomes a bottleneck.

Do not infer polynomial time from a straight-looking plot over a finite size range.

## 8. Complexity-proof obligations

A P=NP claim requires a deterministic, complete algorithm for 3-SAT and a proof that its worst-case running time is polynomial in the encoded input length for every instance.

The proof must explicitly bound:
- number of retained/search states;
- work per state and per transition;
- cost of checking, updating, and retrieving RNE information;
- number of restarts, backtracks, and conflict-resolution operations;
- memory use and any preprocessing;
- all parameter-dependent terms, including dependence on m as well as n.

If the state count can still grow exponentially, or if an adversarial family forces exponentially many states, the polynomial-time claim is not established. Average-case, planted-instance, or benchmark-only performance does not satisfy this obligation.

## 9. Stop/go criteria

**Go to larger-scale testing** when correctness gates pass and all runs are reproducible.

**Go to a formal complexity review** only when a complete algorithm and a candidate polynomial upper bound are written explicitly, including the state-count bound and proof that pruning is sound.

**Do not claim P=NP** unless the formal proof establishes a deterministic polynomial-time algorithm for an NP-complete problem such as 3-SAT.

## 10. Immediate execution blockers

- Recover the exact source for TRANSFER-001 and ADAPTIVE-SEARCH-002.
- Recover original CNF instances, seeds, raw logs, and environment details.
- Identify which reported baseline and RNE variants were used.
- Reproduce the historical 5× and 20-instance results before extending the size ladder.
- If source artifacts cannot be recovered, rebuild a clearly labeled successor implementation and do not present it as the original experiment.

## 11. Provenance

This protocol extends the DW Labs RNE/3-SAT research record. It does not replace or rewrite earlier observations. Every future result must link to immutable source, instance, configuration, and log hashes. Research direction and architecture are attributed to ASH; implementation contributions must be credited separately and accurately.
