# P vs NP — End-to-End Mathematical Research Workspace

> **Millennium Prize Problem**: Does $\mathbf{P} = \mathbf{NP}$ or $\mathbf{P} \neq \mathbf{NP}$?
> Formalized for rigorous, line-by-line literature deconstruction, barrier-aware proof engineering, computational falsification, and machine-checked formal verification.

---

## Philosophy & Operating Standard

Attempting a Millennium Prize Problem requires **extreme intellectual honesty and formal discipline**. Over a hundred published "proofs" of $\mathbf{P} = \mathbf{NP}$ or $\mathbf{P} \neq \mathbf{NP}$ have failed because they overlooked one of the three known formal barriers, hid an exponential blowup, or confused nonuniform with uniform computation.

This repository enforces a **6-stage hyper-mathematical research pipeline**:

```mermaid
flowchart LR
    S1["1. Formalize Problem<br/>(00-problem-statement)"] --> S2["2. Line-by-Line Literature<br/>(01-literature-map)"]
    S2 --> S3["3. Barrier Mapping<br/>(02-barriers-and-obstructions)"]
    S3 --> S4["4. Hypothesis & Attack Design<br/>(03-research-directions)"]
    S4 --> S5["5. Computational Falsification<br/>(05-computational-lab)"]
    S5 -->|"Refuted"| Log["Falsification Log<br/>(06-falsification-log)"]
    S5 -->|"Survives"| S6["6. Lean 4 Formalization & Manuscript<br/>(04-formal-verification / 07-manuscripts)"]
```

---

## Repository Architecture

| Directory | Purpose |
| :--- | :--- |
| `00-problem-statement/` | Official CMI problem statement, complexity class landscape, and 10+ equivalent mathematical formulations |
| `01-literature-map/` | Master canon of 40+ landmark papers (`MASTER_BIBLIOGRAPHY.md`, `references.bib`), 6-phase reading curriculum, and line-by-line paper deconstructions |
| `02-barriers-and-obstructions/` | Formal matrix of the 3 barriers (**Relativization**, **Natural Proofs**, **Algebrization**) + classic proof-fallacy checklist |
| `03-research-directions/` | Comparative analysis of active attack vectors (Williams' Algorithmic Method, GCT, Meta-Complexity, Proof Complexity, Lifting) + structured hypothesis cards |
| `04-formal-verification/` | Lean 4 / Mathlib formalization workspace (`ComplexityFoundations.lean`) and Z3/SMT verification specs |
| `05-computational-lab/` | Python CLI tools (`fetch_arxiv_paper.py`, `barrier_audit_check.py`) and falsification experiments |
| `06-falsification-log/` | Scientific lab notebook recording every refuted lemma/idea with its exact counterexample |
| `07-manuscripts/` | Publication-grade LaTeX manuscript template (AMS / STOC / FOCS conventions) |
| `.agents/` | Always-on mathematical rigor rules and 11 specialist skills (5 custom P vs NP skills + 6 verified mathematical/formal/scientific skills) |
| `docs/DECISIONS.md` | Cross-session Research & Architecture Decision Record (ADR) |

---

## Loaded Specialist Skills (`.agents/skills/`)

When this repository is opened as an active workspace in Antigravity (or any `AGENTS.md`-compatible agent), all rules and skills are discovered automatically:

### Custom P vs NP Research Skills
1. **`p-vs-np-barrier-auditor`** — Mandatory adversarial audit against Relativization (BGS 1975), Natural Proofs (RR 1997), and Algebrization (AW 2009).
2. **`paper-line-by-line-deconstructor`** — Ingests papers line-by-line into formal definitions, theorem/lemma DAGs, hidden assumptions, and open gaps.
3. **`complexity-formal-verification`** — Translates complexity definitions, reductions, and proof obligations into Lean 4 / Mathlib and Z3.
4. **`hypothesis-falsification-engine`** — Rapid computational falsification via Python, SymPy, PySAT, and Z3 before investing proof effort.
5. **`mathematical-proof-architecture`** — Structured proof decomposition, invariant discovery, duality analysis, and quantifier hygiene.

### Verified Mathematical & Scientific Skills
6. **`writing-lean-proofs`** — Lean 4 proof engineering, tactics, library design, and anti-patterns.
7. **`sympy`** — Exact symbolic algebra, polynomials, representation theory, and combinatorics.
8. **`scientific-writing`** — Publication-grade mathematical and theoretical computer science writing.
9. **`verify-citations`** — Rigorous verification of arXiv IDs, DOIs, theorem attributions, and references.
10. **`scientific-thinking-literature-review`** — Systematic literature screening, synthesis, and evidence logging.
11. **`scientific-thinking-scholar-evaluation`** — Adversarial peer-review rubric for proofs and manuscripts.

---

## Quickstart

```bash
# 1. Create a Python virtual environment for computational experiments & arXiv ingestion
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -e .

# 2. Fetch any paper from arXiv into 01-literature-map/
python 05-computational-lab/tools/fetch_arxiv_paper.py 0802.3269 --category 02-barriers

# 3. Run a structured barrier audit on a proposed hypothesis
python 05-computational-lab/tools/barrier_audit_check.py --title "My Lemma"

# 4. Run the starter 3-SAT phase transition probe
python 05-computational-lab/experiments/sat_phase_transition_probe.py
```

---

## Recommended Starting Sequence

1. Read [`00-problem-statement/formal-definition.md`](00-problem-statement/formal-definition.md) and [`00-problem-statement/equivalent-formulations.md`](00-problem-statement/equivalent-formulations.md).
2. Follow [`01-literature-map/reading-roadmap.md`](01-literature-map/reading-roadmap.md) phase by phase, deconstructing each paper line-by-line using `01-literature-map/papers/TEMPLATE_LINE_BY_LINE.md`.
3. Study [`02-barriers-and-obstructions/BARRIER_MATRIX.md`](02-barriers-and-obstructions/BARRIER_MATRIX.md) until every barrier condition is second nature.
4. Choose a primary attack vector in [`03-research-directions/APPROACH_COMPARISON.md`](03-research-directions/APPROACH_COMPARISON.md) and log concrete hypotheses in `03-research-directions/hypotheses/`.
