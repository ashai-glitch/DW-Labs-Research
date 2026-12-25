# DW-RNE-3SAT-001 — Reproducible Research Protocol and Successor Prototype

**Version:** 1.0-draft  
**Date:** 2026-12-23  
**Research architect / author:** Anthony Stephano Hart (ASH)  
**Organization:** DW Labs LLC  
**Repository:** `ashai-glitch/DW-Labs-Research`  
**Branch:** `research/rne-3sat-protocol-v1`  
**Status:** Draft; proposed for review; not merged  
**Evidence boundary:** Protocol specification and provenance record. This document does not assert that pending experiments or CI have passed.

## 1. Purpose and scope

Define a reproducible experimental track comparing a deterministic DPLL baseline with an otherwise identical DPLL solver that memoizes exact failed states. The research question is whether retaining previously established failed-state information reduces repeated search work, and under what conditions any benefit persists after memory and runtime costs are counted.

This is a successor prototype for testing a research direction. It is not the recovered historical RNE implementation and must not be represented as such.

## 2. Claims and non-claims

The current research scope permits measurement claims about the tested implementation, inputs, configurations, and observed counters only. It does not establish polynomial-time SAT solving, P=NP, a general complexity-class result, or a universal performance advantage.

Historical TRANSFER-001 and ADAPTIVE-SEARCH-002 numerical results remain preliminary until their original source, formulas, configurations, execution environment, and raw logs are recovered and independently reproduced.

## 3. Controlled comparison

The baseline and memoized solver must share the same:
- DPLL implementation and unit-propagation semantics;
- variable-selection and branching rules;
- polarity/branch ordering;
- clause representation, normalization, and ordering;
- input instances and deterministic instance-generation seeds;
- timeout and resource limits;
- runtime measurement boundaries.

The sole intended treatment difference is exact failed-state memoization. Any additional difference must be documented as a separate experimental factor, not silently included in the treatment.

### 3.1 Failed-state key

Specify the state key in the implementation documentation. It must encode the complete information required to make the failure result reusable without conflating distinct residual problems. If the key is based on assignments, define variable ordering, unassigned representation, and canonicalization. A cached state may be inserted only after the solver has soundly established that the represented state is unsatisfiable. SAT states must not be cached as failed states.

### 3.2 Correctness invariants

- A returned SAT assignment is checked against every original clause.
- Every generated instance has a known expected SAT/UNSAT label.
- Both solver variants must agree with the expected label.
- A timeout or resource-limit exit is not an UNSAT result.
- Cache lookup and insertion must not change logical semantics.
- Tests include empty formulas, empty clauses, unit clauses, duplicate literals/clauses, tautological clauses, and contradictory units, with normalization behavior explicitly specified.

## 4. Benchmark families

### 4.1 Planted SAT
Generate a hidden satisfying assignment, then generate clauses satisfied by that assignment. Record the planted assignment or its reproducible seed-derived commitment in the benchmark metadata so the expected SAT label can be independently checked. Do not expose a hidden assignment to the solver.

### 4.2 Constructionally forced UNSAT
Preserve the existing construction containing all eight sign patterns over three variables. For each assignment to the three variables, one of the eight clauses is falsified; therefore no assignment satisfies the complete family. Record the exact clause-generation rule and verify the family independently.

### 4.3 Required expansion families
Add separately labelled random-SAT, random-UNSAT, and adversarial families. Do not call a random instance UNSAT merely because a solver times out. Random-UNSAT labels require a sound construction or independent proof/solver confirmation. Adversarial families must document the property being stressed (for example, repeated subproblem structure, branching sensitivity, or cache-unfriendly state diversity).

## 5. Determinism and instance metadata

Every instance must have a stable identifier and record:
- family and generator version;
- PRNG algorithm and seed;
- variable count and clause count;
- clause-to-variable ratio;
- clause width and any distribution parameters;
- normalization/canonicalization settings;
- expected result and how that result is established;
- instance file digest.

A seed alone is insufficient if generator code or PRNG behavior changes. Version the generator and record the source revision.

## 6. Work counters and resource measurements

CSV output must include at least:
- `instance_id`, `family`, `seed`, `n_vars`, `n_clauses`, `solver_variant`;
- `result` (`SAT`, `UNSAT`, `TIMEOUT`, `ERROR`, or another explicitly defined status);
- `decisions`, `propagations`, `clause_scans`, `states`;
- `cache_hits`, `cache_misses`, `cache_entries_peak`;
- `runtime_seconds`, `peak_memory_bytes`;
- `timeout_seconds`, `run_index`, `exit_status`.

Define each counter in the implementation and increment it at one documented point. In particular, define whether `states` means entered recursive states, unique canonical states, or another exact quantity. `clause_scans` must count actual clause examinations, not an estimate. Use a monotonic high-resolution clock for runtime. Record unavailable measurements as empty/NA, never as zero.

Run baseline and memoized variants on the same instance. Use repeated runs for timing, report the aggregation method (median and spread recommended), and preserve every raw run. Do not discard failed or timed-out runs.

## 7. Correctness and test strategy

The exhaustive small-CNF suite should enumerate a clearly specified bounded domain (variable count, clause width, permitted literals, and formula size). State the exact enumeration count and ensure the test actually covers the stated domain.

For every formula, compare the solver output with a simple independent truth-table evaluator. Verify every SAT witness clause-by-clause. Add unit tests for cache-key equivalence, cache soundness, and no reuse across non-equivalent states. Include regression tests for every discovered bug.

## 8. Independent comparison

Compare selected benchmark instances with an independent SAT solver. Record solver name, version, configuration, command line, platform, exit status, runtime, memory, and any proof/certificate output. The independent solver is a cross-check, not a substitute for the project's own correctness tests. Where possible, validate UNSAT using independently checkable proof traces.

## 9. CI and execution gates

GitHub Actions should run:
1. static/import checks;
2. exhaustive small-CNF correctness tests;
3. deterministic generator tests;
4. a bounded smoke benchmark;
5. CSV schema and witness validation.

CI success must be evidenced by the actual workflow run URL, run ID, commit SHA, conclusion, and timestamp. A workflow file existing in the repository does not mean CI has passed. Full-scale benchmarks remain a separate controlled run and should not be placed in routine CI if runtime is excessive.

## 10. Memory, timeout, and scaling analysis

Report peak memory and cache growth alongside runtime and search counters. Test explicit time and memory limits. Preserve timeout records. Plot or tabulate performance by family and size; report cases where memoization helps, has no material effect, or harms performance. Avoid selecting only favorable instances.

## 11. Evidence classification

Use these labels in reports:
- **Observed:** directly recorded output from a named run and exact artifact set.
- **Demonstrated:** independently reproducible result with code, inputs, configuration, and validation available.
- **Hypothesized:** proposed explanation or predicted mechanism not yet established.
- **Unverified / pending:** missing artifacts, incomplete run, or result not yet reproduced.

A protocol definition is not an experimental result. A passing unit test is not a full benchmark. A successful smoke test is not a scale result.

## 12. Provenance, versioning, and hashes

For every release candidate, preserve source, tests, generators, configurations, input instances, raw CSV, logs, analysis scripts, environment details, and report. Produce a SHA-256 manifest over the exact files included. Record relative paths, byte sizes, and SHA-256 digests. Hash the manifest separately and publish its digest outside the manifest (for example, in the release notes or a detached checksum file) to avoid self-reference.

Do not rewrite historical snapshots. Corrections are additive: preserve the prior artifact, add a dated correction note, and identify the superseding artifact. Distinguish Git commit IDs (Git object hashes) from SHA-256 file digests. Neither a Git commit nor a checksum alone proves authorship, priority, scientific validity, or independent verification.

## 13. Historical lineage

Keep the following tracks distinct:
- Historical TRANSFER-001 and ADAPTIVE-SEARCH-002: preliminary, pending recovery and reproduction.
- Successor DPLL/memoization prototype: independently versioned implementation and experiments.
- RNE interpretation: hypotheses about retained failed-state information, to be evaluated against measured behavior.

Do not retroactively attribute successor code or results to the historical implementation.

## 14. Next gates

1. Confirm the implementation and test files are present and match the protocol.
2. Pass correctness tests and GitHub Actions smoke workflow.
3. Expand adversarial and random-UNSAT families with sound labels.
4. Measure peak memory, cache growth, and timeout behavior.
5. Compare with an independent solver.
6. Recover and reproduce historical artifacts.
7. Publish a tagged, fully hashed release with raw data and environment record.

## 15. Authorship and responsibility

Research architecture and direction: Anthony Stephano Hart (ASH), DW Labs LLC. Experimental claims remain bounded by the evidence actually recorded. Implementation details, generated data, external tools, and independent validation must be attributed accurately in the eventual release.

---
**Document state:** Draft protocol. No claim is made here that CI, full-scale benchmarks, independent comparison, or historical reproduction have passed.
