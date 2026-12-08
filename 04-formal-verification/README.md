# Formal Verification Workspace (`04-formal-verification/`)

Every lemma that survives the Three-Barrier Audit and Computational Falsification is formalized here so that **zero hidden assumptions, quantifier inversions, or hand-waved steps** can survive.

## Toolchain
- **Lean 4** + **Mathlib** (`elan` / `lake`) for machine-checked mathematical proofs.
- **Z3 / SMT-LIB** (via `z3-solver` in Python) for verifying finite gadgets, Boolean circuit identities, and small-$n$ invariants.

## Installing Lean 4 (Windows)
1. Install `elan` from https://github.com/leanprover/elan
2. Initialize a Lake project inside `04-formal-verification/lean/` with Mathlib:
   ```powershell
   lake init ComplexityProofs math
   lake exe cache get
   lake build
   ```
3. See `.agents/skills/writing-lean-proofs/SKILL.md` and `.agents/skills/complexity-formal-verification/SKILL.md` for our Lean 4 proof engineering standards.
