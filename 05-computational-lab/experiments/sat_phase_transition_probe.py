#!/usr/bin/env python3
"""Starter Computational Lab Experiment: Random 3-SAT Phase Transition & DPLL Branching Probe.

Demonstrates the sharp satisfiability phase transition around clause-to-variable ratio
alpha = m / n ~= 4.26 and the corresponding spike in DPLL search tree size.
Zero external dependencies required (uses Python stdlib only).
"""

from __future__ import annotations

import random
from typing import List, Optional, Tuple

Clause = List[int]
CNF = List[Clause]


def generate_random_3sat(n_vars: int, n_clauses: int, rng: random.Random) -> CNF:
    clauses: CNF = []
    variables = list(range(1, n_vars + 1))
    for _ in range(n_clauses):
        chosen = rng.sample(variables, 3)
        clause = [v if rng.random() < 0.5 else -v for v in chosen]
        clauses.append(clause)
    return clauses


def simplify(cnf: CNF, lit: int) -> Optional[CNF]:
    new_cnf: CNF = []
    for clause in cnf:
        if lit in clause:
            continue
        if -lit in clause:
            reduced = [x for x in clause if x != -lit]
            if not reduced:
                return None
            new_cnf.append(reduced)
        else:
            new_cnf.append(clause)
    return new_cnf


def dpll(cnf: CNF, counter: List[int]) -> bool:
    counter[0] += 1
    # Unit propagation
    while True:
        unit = next((c[0] for c in cnf if len(c) == 1), None)
        if unit is None:
            break
        nxt = simplify(cnf, unit)
        if nxt is None:
            return False
        cnf = nxt
        if not cnf:
            return True

    if not cnf:
        return True

    # Branch on first literal in shortest clause
    shortest = min(cnf, key=len)
    lit = shortest[0]
    for choice in (lit, -lit):
        nxt = simplify(cnf, choice)
        if nxt is not None and dpll(nxt, counter):
            return True
    return False


def run_probe(n_vars: int = 24, trials: int = 25, seed: int = 42) -> None:
    rng = random.Random(seed)
    ratios = [2.5, 3.5, 4.0, 4.26, 4.5, 5.0, 6.0]
    print(f"3-SAT Phase Transition Probe (n={n_vars}, trials={trials})")
    print(f"{'alpha=m/n':>10} | {'SAT %':>8} | {'Avg DPLL Calls':>15}")
    print("-" * 40)
    for alpha in ratios:
        m = int(round(alpha * n_vars))
        sat_count = 0
        total_calls = 0
        for _ in range(trials):
            cnf = generate_random_3sat(n_vars, m, rng)
            counter = [0]
            if dpll(cnf, counter):
                sat_count += 1
            total_calls += counter[0]
        print(f"{alpha:10.2f} | {100.0 * sat_count / trials:7.1f}% | {total_calls / trials:15.1f}")


if __name__ == "__main__":
    run_probe()
