#!/usr/bin/env python3
"""DW-RNE-SAT-SCALE-001 successor benchmark.

A transparent DPLL baseline compared with the same solver plus failed-state
memoization (the retained-state experimental arm). This is NOT the historical
RNE implementation and makes no polynomial-time claim.

CNF literals are signed 1-based integers. A clause is a tuple/list of literals.
"""
from __future__ import annotations
import argparse, csv, random, time
from dataclasses import dataclass
from typing import Optional

@dataclass
class Stats:
    decisions: int = 0
    propagations: int = 0
    clause_scans: int = 0
    cache_hits: int = 0
    states: int = 0

def simplify(clauses, lit, stats):
    out = []
    for clause in clauses:
        stats.clause_scans += 1
        if lit in clause:
            continue
        reduced = tuple(x for x in clause if x != -lit)
        if not reduced:
            return None
        out.append(reduced)
    return tuple(out)

def canonical(clauses):
    # Stable exact representation; duplicate clauses are removed.
    return tuple(sorted(set(tuple(sorted(c, key=lambda x: (abs(x), x < 0))) for c in clauses)))

def choose_literal(clauses):
    counts = {}
    for clause in clauses:
        for lit in clause:
            counts[lit] = counts.get(lit, 0) + 1
    # Highest occurrence; deterministic tie-break.
    return max(counts, key=lambda x: (counts[x], -abs(x), x > 0))

def solve(cnf, retained=False):
    stats = Stats()
    failed = set()
    def search(clauses):
        clauses = canonical(clauses)
        stats.states += 1
        if not clauses:
            return {}
        if retained and clauses in failed:
            stats.cache_hits += 1
            return None
        # Repeated unit propagation.
        current = clauses
        forced = {}
        while True:
            unit = next((c[0] for c in current if len(c) == 1), None)
            if unit is None:
                break
            if -unit in forced:
                if retained: failed.add(clauses)
                return None
            forced[unit] = True
            stats.propagations += 1
            current = simplify(current, unit, stats)
            if current is None:
                if retained: failed.add(clauses)
                return None
            if not current:
                return {abs(k): k > 0 for k in forced}
        if not current:
            return {abs(k): k > 0 for k in forced}
        lit = choose_literal(current)
        stats.decisions += 1
        for choice in (lit, -lit):
            nxt = simplify(current, choice, stats)
            if nxt is not None:
                result = search(nxt)
                if result is not None:
                    result.update({abs(k): k > 0 for k in forced})
                    return result
        if retained:
            failed.add(current)
        return None
    answer = search(tuple(tuple(c) for c in cnf))
    return answer, stats

def verify(cnf, assignment):
    if assignment is None:
        return False
    return all(any(assignment.get(abs(lit), False) == (lit > 0) for lit in clause)
               for clause in cnf)

def planted_3sat(n, m, seed):
    rng = random.Random(seed)
    hidden = {i: bool(rng.getrandbits(1)) for i in range(1, n + 1)}
    cnf, seen = [], set()
    while len(cnf) < m:
        vars_ = rng.sample(range(1, n + 1), 3)
        clause = tuple(v if rng.random() < .5 else -v for v in vars_)
        key = tuple(sorted(clause, key=lambda x: (abs(x), x < 0)))
        if key in seen: continue
        seen.add(key)
        if not any(hidden[abs(x)] == (x > 0) for x in clause):
            j = rng.randrange(3)
            clause = clause[:j] + (-clause[j],) + clause[j+1:]
            key = tuple(sorted(clause, key=lambda x: (abs(x), x < 0)))
            if key in seen: continue
            seen.add(key)
        cnf.append(clause)
    return cnf

def run(args):
    rows = []
    for n in args.sizes:
        m = args.ratio * n
        for instance in range(args.instances):
            seed = args.seed + n * 1009 + instance
            cnf = planted_3sat(n, m, seed)
            for arm, retained in (("baseline", False), ("retained_state", True)):
                start = time.perf_counter()
                assignment, stats = solve(cnf, retained=retained)
                elapsed = time.perf_counter() - start
                valid = verify(cnf, assignment)
                rows.append({
                    "family": "planted_satisfiable", "n": n, "m": m,
                    "instance": instance, "seed": seed, "arm": arm,
                    "sat_result": assignment is not None, "witness_verified": valid,
                    "seconds": f"{elapsed:.9f}", "decisions": stats.decisions,
                    "propagations": stats.propagations, "clause_scans": stats.clause_scans,
                    "states": stats.states, "cache_hits": stats.cache_hits,
                })
                if assignment is None or not valid:
                    raise RuntimeError(f"Correctness gate failed: n={n}, instance={instance}, arm={arm}")
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {args.output}; all returned witnesses verified")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sizes", type=int, nargs="+", default=[20, 30, 40, 60])
    p.add_argument("--instances", type=int, default=5)
    p.add_argument("--ratio", type=float, default=4.2, help="clauses per variable")
    p.add_argument("--seed", type=int, default=421)
    p.add_argument("--output", default="sat_scale_results.csv")
    run(p.parse_args())

if __name__ == "__main__":
    main()
