---
name: hypothesis-falsification-engine
description: >-
  Rapid computational falsification protocol for P vs NP conjectures, lemmas,
  circuit lower-bound candidates, algebraic invariants, and SAT gadgets using
  Python, SymPy, Z3, PySAT, and NetworkX. Kills false lemmas in minutes.
---

# Hypothesis Falsification Engine

Before spending days attempting to prove a conjecture or intermediate lemma, **try to break it computationally**. A counterexample at $n = 4$ or $n = 8$ saves weeks of futile proof effort.

## Falsification Protocol

### Step 1: Operationalize the Lemma for Small $n$
Convert the abstract statement into a concrete, testable predicate $P(n, \text{instance})$ for $n \in \{2, 3, \dots, 12\}$ (or larger for sparse/structured instances).

### Step 2: Select the Right Falsification Weapon
| Domain | Primary Tool | Test Strategy |
| :--- | :--- | :--- |
| Boolean circuits / truth tables / switching lemmas | Python + `numpy` + `python-sat` | Exhaustive over $n \le 4$; Monte Carlo + extremal functions (Parity, Majority, Clique, Tribes, Pointer-Jumping) for $n \le 16$ |
| Algebraic complexity / polynomials / ranks / GCT | `sympy` + `numpy` | Exact symbolic rank, shifted partial derivatives, Jacobian rank, Kronecker/plethysm small-partition checks |
| SAT / CSP / Proof Complexity / Resolution width | `python-sat` + `z3-solver` | Test on Pigeonhole Principle ($\mathrm{PHP}_n$), Tseitin formulas on expanders, Ordering Principle ($\mathrm{GT}_n$), random 3-SAT at $\alpha \approx 4.26$ |
| Graph / Reduction gadgets | `networkx` + `z3-solver` | Exhaustive isomorphism / satisfiability equivalence check on all small graphs |

### Step 3: Run Adversarial Stress Tests
Never test only uniform random instances! Always include:
1. Known $\mathbf{P}$ instances ($\mathrm{2\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, bipartite/planar graphs, Horn clauses).
2. Known hard structured instances ($\mathrm{PHP}_n$, Tseitin on 3-regular expanders, planted SAT, cryptographic/PRF-like circuits).
3. Boundary/degenerate cases ($n=1$, empty clauses, all-zero/all-one inputs, duplicate constraints).

### Step 4: Log the Verdict
- **If FALSIFIED**: Save the minimal counterexample and immediately log it in `06-falsification-log/FALSIFIED_IDEAS.md` with the script path and exact counterexample.
- **If SURVIVES**: Record the tested parameter range in the Hypothesis Card (`03-research-directions/hypotheses/`) and proceed to proof architecture (`mathematical-proof-architecture`) and Lean 4 formalization.
