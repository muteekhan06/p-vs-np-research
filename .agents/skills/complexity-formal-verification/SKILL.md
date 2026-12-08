---
name: complexity-formal-verification
description: >-
  Translates complexity-theoretic definitions, Karp/Turing reductions, circuit
  identities, and proof obligations into machine-checked Lean 4 / Mathlib code
  (04-formal-verification/lean/) and Z3/SMT specifications.
---

# Complexity Formal Verification

Use this skill to eliminate all logical gaps by machine-checking definitions, reductions, and lemmas in **Lean 4** (alongside `.agents/skills/writing-lean-proofs/SKILL.md`) and **Z3**.

## Workflow

### 1. Choose the Verification Tier
- **Tier A — Finite Gadgets, Circuit Identities, Small-$n$ Bounds**: Encode in Python `z3-solver` or `sympy` first to verify exactness over finite domains before writing a general proof.
- **Tier B — Abstract Complexity Structure & Reductions**: Formalize in Lean 4 under `04-formal-verification/lean/` extending `ComplexityFoundations.lean`.
- **Tier C — Full Theorem / Lemma Formalization**: Use Lean 4 + Mathlib (`Computability.TM2`, `Finset`, `Polynomial`, `ProbabilityTheory`).

### 2. Lean 4 Formalization Rules
1. **Read `writing-lean-proofs/SKILL.md` first** for tactic discipline, naming conventions, and anti-patterns.
2. **Never leave `sorry` silently**: If a sub-lemma is deferred as a proof obligation, tag it with a comment `-- OBLIGATION [H-XXX]: <exact description>` and track it in the Hypothesis Card.
3. **Model Fidelity Check**: Ensure the Lean definition of `InP`, `InNP`, `Circuit`, or `KarpReducible` does not accidentally trivialize the statement (e.g., vacuous hypotheses, degenerate size functions, or non-computable functions sneaking in via `Classical.choice` where computable functions are required!).
4. **Verify Compilation**: Run `lake build` and confirm zero errors and zero unintended axioms (`#print axioms <theorem_name>`).

### 3. Z3 / SMT Verification Rules
- When verifying a reduction gadget (e.g., 3-SAT $\to$ CLIQUE or Tseitin encoding), assert `Not(iff(original_sat, gadget_sat))` and verify `unsat` — this proves **total equivalence** across all truth assignments for fixed $n$.
