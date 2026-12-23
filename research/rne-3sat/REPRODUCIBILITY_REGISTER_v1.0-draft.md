# Reproducibility and Evidence Register

**Track:** DW-RNE-3SAT-001  
**Version:** 1.0-draft  
**Date:** 2026-12-23  
**Owner:** Anthony Stephano Hart (ASH), DW Labs LLC

## Current state

The supplied research snapshot describes a DPLL baseline and an otherwise identical solver with exact failed-state memoization; planted SAT and constructionally forced UNSAT families; deterministic seeds; CSV work counters; exhaustive small-CNF tests; and a GitHub Actions correctness/smoke workflow.

The snapshot explicitly states that full-scale benchmarks and CI are pending. The present repository addition records the protocol and snapshot; it does not provide or certify an executable implementation, raw benchmark output, or a passing workflow unless those artifacts are separately present and verified.

## Evidence register

| Item | Current classification | Required evidence to advance |
|---|---|---|
| Successor-prototype description | Observed as supplied draft text | Preserve source snapshot and digest |
| Forced-UNSAT construction | Constructionally guaranteed by described all-eight-sign-pattern family | Exact generator/source and independent truth-table check |
| SAT witness checking | Described in draft; execution not verified by this document | Source, tests, and captured passing output |
| Expected SAT/UNSAT gating | Described in draft; execution not verified here | Source, tests, and captured passing output |
| Exhaustive small-CNF suite | Pending verification | Test domain, exact count, test output |
| GitHub Actions correctness/smoke | Pending | Workflow URL, run ID, commit, conclusion |
| Full-scale benchmark | Pending | Raw CSV, logs, config, environment, completion status |
| Memory/timeouts | Pending | Peak-memory method, limits, raw records |
| Independent solver comparison | Pending | Independent solver/version/config and matching instance results |
| TRANSFER-001 | Preliminary | Recover original source, formulas, configuration, raw logs |
| ADAPTIVE-SEARCH-002 | Preliminary | Recover original source, formulas, configuration, raw logs |
| P=NP / polynomial-time claim | Not claimed | Outside current scope; no evidence asserted |

## Minimum run record

For every execution, preserve:
- UTC start/end timestamps;
- repository commit SHA and dirty/clean working-tree status;
- source and benchmark-generator digests;
- exact command line and configuration;
- Python/runtime and dependency versions;
- OS/platform and hardware summary;
- instance IDs and instance digests;
- raw CSV and stdout/stderr logs;
- exit status, timeout status, and any errors;
- peak memory measurement method and result.

## CSV schema

Required columns:

`instance_id,family,seed,n_vars,n_clauses,solver_variant,result,decisions,propagations,clause_scans,states,cache_hits,cache_misses,cache_entries_peak,runtime_seconds,peak_memory_bytes,timeout_seconds,run_index,exit_status`

Counter semantics must be documented by the executable implementation. Missing measurements must be represented as NA/empty rather than zero.

## Release checklist

- [ ] Source and test suite included.
- [ ] Benchmark generators and configurations included.
- [ ] Deterministic instance IDs and seeds recorded.
- [ ] SAT witnesses validated clause-by-clause.
- [ ] Expected SAT/UNSAT labels independently checked.
- [ ] Baseline and memoized solver differ only in the declared memoization treatment.
- [ ] Exhaustive test domain and exact count published.
- [ ] CI workflow run passed and linked.
- [ ] Raw CSV and logs preserved.
- [ ] Memory and timeout behavior measured.
- [ ] Independent solver comparison recorded.
- [ ] Historical artifacts recovered or clearly left preliminary.
- [ ] SHA-256 manifest generated and independently checked.

## Interpretation guardrail

Report measured work and runtime separately. A reduction in decisions or states does not by itself establish a runtime improvement; cache lookup, memory, and implementation overhead can offset search savings. Results apply to the tested instance families and configurations unless broader evidence is supplied.
