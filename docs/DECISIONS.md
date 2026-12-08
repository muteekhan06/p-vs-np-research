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

## ADR-004: Primary Research Direction (Strategic Fork — Awaiting User Selection)
- **Date**: 2026-12-08
- **Status**: **PHASE 1–3 EXIT GATES PASSED** — Ready for attack-vector selection (see `03-research-directions/UNIFIED_BOTTLENECK_MAP.md`).
- **Verification Milestones Achieved**:
  - Phase 1: `Cook1971`, `Karp1972`, `Fagin1974`, `Ladner1975`, `KarpLipton1980` verified line-by-line; Z3/PySAT lab suite passing; Lean 4 (`ComplexityFoundations.lean`) machine-checked with zero `sorry`s and clean `#print axioms`.
  - Phase 2: `BGS1975`, `RR1997`, `AW2009`, `Impagliazzo1995` verified line-by-line (corrected 2 erroneous arXiv IDs in starter bibliography); Formal Barrier Bypass Taxonomy codified in `BARRIER_MATRIX.md`.
  - Phase 3: All 4 barrier-bypassing paradigms synthesized (`Williams`, `Meta-Complexity`, `GCT/Algebraic`, `Proof Complexity & Lifting`) and unified bottleneck map constructed.
- **Ranked 5-Gate Pre-Screened Attack Vectors**:
  1. **(Recommended)** **Meta-Complexity $\times$ Williams Bridge (`H-001`)**: Conditional $K^t(x \mid y)$ asymmetry / closing Hirahara's $t \ll |y| \to t \ge |y|$ regime gap & non-local compression.
  2. **Williams' Algorithmic Method (`H-002`)**: Pushing CAPP / quantified derandomization past $\mathbf{ACC}^0 \circ \mathrm{THR}$ to depth-2 $\mathrm{THR} \circ \mathrm{THR}$.
  3. **Algebraic Complexity (`H-003`)**: Word-adaptive shifted rank pushing `LST2021` past $d^{O(d)}$ / constant depth $\Delta = O(1)$ (subject to Algebraic Natural Proofs audit).
