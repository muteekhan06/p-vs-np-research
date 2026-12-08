---
trigger: always_on
---

# End-to-End 6-Stage Research Workflow Rule

All research work in this workspace follows a disciplined 6-stage lifecycle:

1. **Stage 1 — Formal Definition (`00-problem-statement/`)**: Ground the exact problem formulation and complexity class equivalences.
2. **Stage 2 — Line-by-Line Literature Deconstruction (`01-literature-map/`)**: Ingest exact papers (via `fetch_arxiv_paper.py` or verified references), extract every definition/lemma/proof DAG, and audit barrier footprints.
3. **Stage 3 — Barrier Mapping (`02-barriers-and-obstructions/`)**: Verify that candidate techniques bypass all three formal barriers and avoid all classic fallacies.
4. **Stage 4 — Hypothesis Formulation (`03-research-directions/hypotheses/`)**: Write a formal Hypothesis Card (`TEMPLATE_HYPOTHESIS.md`) with exact quantifiers and a barrier audit report (`barrier_audit_check.py`).
5. **Stage 5 — Computational Falsification (`05-computational-lab/` -> `06-falsification-log/`)**: Stress-test the hypothesis with Python/SymPy/Z3/PySAT scripts. If refuted, log the exact counterexample in `06-falsification-log/FALSIFIED_IDEAS.md`.
6. **Stage 6 — Formal Verification & Manuscript (`04-formal-verification/` -> `07-manuscripts/`)**: Formalize surviving lemmas in Lean 4 + Mathlib, then write up in publication-grade LaTeX.
