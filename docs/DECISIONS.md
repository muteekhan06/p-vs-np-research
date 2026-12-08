# Research & Architecture Decision Record (`docs/DECISIONS.md`)

> Compact cross-session memory (<4 KB). Record major strategic choices, chosen attack vectors, formalization conventions, and resolved research forks.

## ADR-001: Repository & Methodology Architecture
- **Date**: 2026-12-08
- **Decision**: Organize the P vs NP research workspace around a strict 6-stage pipeline: Formal Problem Definition -> Line-by-Line Literature Deconstruction -> Formal Barrier Auditing -> Hypothesis Design -> Computational Falsification -> Lean 4 Formalization & Manuscript.
- **Rationale**: Prevents unverified intuition, barrier-violating detours, and repeated exploration of refuted ideas.

## ADR-002: Mandatory Barrier Gate
- **Date**: 2026-12-08
- **Decision**: No candidate proof strategy or main lemma enters full proof development without passing an explicit audit against **Relativization** (BGS 1975), **Natural Proofs** (Razborov-Rudich 1997), and **Algebrization** (Aaronson-Wigderson 2009) in `02-barriers-and-obstructions/BARRIER_MATRIX.md`.
- **Rationale**: Any proof technique that relativizes, is natural, or algebrizes is provably incapable of resolving P vs NP (under standard cryptographic assumptions for Natural Proofs).

## ADR-003: Formal Verification Target
- **Date**: 2026-12-08
- **Decision**: Use **Lean 4 + Mathlib** for formal proof checking (`04-formal-verification/lean/`) and **Python + Z3 + PySAT + SymPy** for rapid computational falsification (`05-computational-lab/`).
- **Rationale**: Lean 4 enforces zero-gap logic; Python/Z3/PySAT kills false conjectures in minutes rather than months.

## ADR-004: Primary Research Direction (Pending Phase 1-2 Literature Synthesis)
- **Status**: Open — to be decided after completing Phase 1-3 of `01-literature-map/reading-roadmap.md`.
- **Leading Candidates**:
  1. Meta-Complexity (MCSP, MKTP, K^t-complexity) & Average-Case-to-Worst-Case reductions
  2. Williams' Algorithmic Method (Circuit-SAT algorithms -> Circuit Lower Bounds)
  3. Proof Complexity & TFNP / Lifting Theorems
  4. Geometric Complexity Theory (GCT) / Algebraic Complexity (VP vs VNP)
