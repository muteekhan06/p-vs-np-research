---
name: mathematical-proof-architecture
description: >-
  Hyper-analytical proof-engineering methodology for complexity theory:
  backwards/forwards reduction trees, invariant discovery, duality and
  contradiction loops (e.g., Williams-style), quantifier hygiene, and
  zero-gap lemma decomposition.
---

# Mathematical Proof Architecture

Use this skill when designing, structuring, or debugging a mathematical proof in complexity theory.

## 1. Decompose Before Proving (The Proof Tree)
Never write a monolithic prose proof. Build an explicit **Lemma Dependency Tree**:
- **Root**: Exact target theorem statement (with full quantifiers).
- **Branches**: Independent, falsifiable intermediate lemmas. Every lemma must be *self-contained* so it can be audited against barriers and tested computationally in isolation.
- **Leaves**: Known published theorems (with exact citation key from `01-literature-map/references.bib`) or elementary axioms.

## 2. High-Leverage Proof Paradigms in Complexity Theory
When attacking an open problem, systematically test which structural engine applies:
1. **Indirect Contradiction / Algorithmic Method (Williams)**: Assume $\mathcal{C}$ has small circuits $\implies$ Easy Witness $\implies$ Speedup for $\mathbf{NEXP}/\mathbf{NP}$ via Circuit-SAT $\implies$ contradicts Nondeterministic Time Hierarchy.
2. **Hardness vs. Randomness / Meta-Complexity**: Assume average-case easiness or small circuits $\implies$ break PRG / reconstruct circuits / violate symmetry of information for $K^t$.
3. **Lifting & Bottleneck Transfer**: Prove a clean lower bound in a simpler model (decision tree / query complexity / resolution width) and lift it via a gadget (e.g., indexing, inner product) to communication / monotone / proof complexity.
4. **Algebraic / Geometric Obstruction**: Embed computation into a variety / polynomial ideal / representation space and find an invariant (rank, degree, multiplicity) that separates the target from the class.

## 3. Zero-Gap Verification Checklist
Before declaring any proof draft complete:
- [ ] Every variable's scope and dependency order is explicit.
- [ ] All asymptotic notations ($O, \Omega, \Theta, o, \omega$) specify which variable tends to $\infty$ and which parameters are held fixed.
- [ ] Every composition of reductions checks that output size remains polynomial in the *original* input length $n$.
- [ ] Passed all 5 gates of `p-vs-np-barrier-auditor`.
- [ ] Critical lemmas passed computational sanity checks (`hypothesis-falsification-engine`).
- [ ] Structural skeleton verified in Lean 4 (`complexity-formal-verification`).
