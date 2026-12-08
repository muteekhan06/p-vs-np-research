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

## ADR-004: Primary Research Direction (LOCKED)
- **Date**: 2026-12-08
- **Decision**: **LOCK Option #1 (Primary: Meta-Complexity $\times$ Williams Bridge — `H-001`)**, targeting conditional $K^t(X \mid Y)$ witness-encoding asymmetry ($t \ll |Y| \to t \ge |Y|$ regime gap) and non-local compression bypassing `CHOPRS2020`.
- **Secondary Fallback**: **Option #2 (`H-002`: Williams' depth-2 $\mathrm{THR} \circ \mathrm{THR}$ CAPP)** if `H-001` hits a provable structural obstruction across 3 Phase 5 refinement cycles.
- **Verification Milestones**:
  - Phases 1–3 PASSED (`Cook1971`..`KarpLipton1980`, `BGS1975`..`Impagliazzo1995`, 4 frontier syntheses, Z3/PySAT lab, `ComplexityFoundations.lean`, `UNIFIED_BOTTLENECK_MAP.md`).
  - Phases 4–6 COMPLETED on `H-001` / `H-001b`:
    - Refuted `L-1` (Linear Share Dichotomy, `F-001`), `L-3` (Full-Scan Collapse, `F-002`), `L-2` ($\mathbf{SZK}$ Barrier, `F-003`), and Tseitin CDCL proxy (`F-004`) in `falsify_h001.py` & `FALSIFIED_IDEAS.md`.
    - Machine-checked 8 theorems in `H001MetaComplexity.lean` (zero `sorryAx`, zero `Classical.choice`, zero warnings).
    - Drafted `07-manuscripts/h001-working-paper.tex`; exact remaining gap isolated as `OBLIGATION [H-001b-OpenGap]`.
  - **Next Strategic Choice**: Continue attacking `H-001b-OpenGap` (non-local white-box compression / planted $\Delta_{\mathrm{SoI}}^t$) OR trigger Secondary Fallback **`H-002`** (Williams' depth-2 $\mathrm{THR} \circ \mathrm{THR}$ CAPP).
