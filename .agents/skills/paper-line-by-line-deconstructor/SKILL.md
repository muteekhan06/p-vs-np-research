---
name: paper-line-by-line-deconstructor
description: >-
  Rigorous protocol for ingesting complexity theory and mathematics papers
  line-by-line: extracting exact definitions, quantifier-complete theorems,
  lemma dependency DAGs, hidden assumptions, barrier footprints, and reusable
  primitives into 01-literature-map/papers/.
---

# Paper Line-by-Line Deconstructor

Use this skill whenever the user asks to study, ingest, map, or deeply understand a research paper in the $\mathbf{P}$ vs $\mathbf{NP}$ literature.

## Step-by-Step Protocol

### Step 1: Acquire & Verify Source
- If the paper has an arXiv ID, run:
  ```bash
  python 05-computational-lab/tools/fetch_arxiv_paper.py <arxiv_id> --category <pillar-dir>
  ```
- Verify exact authors, title, venue, year, and theorem numbering (never guess citations; invoke `verify-citations` if uncertain).
- Add or confirm the BibTeX entry in `01-literature-map/references.bib` and update `01-literature-map/MASTER_BIBLIOGRAPHY.md`.

### Step 2: Extract Exact Formal Vocabulary
Build a complete **Definitions & Notation Table** covering:
- Computational model (TM, circuit class $\mathcal{C}$, proof system, algebraic model)
- Every symbol, parameter ($n, m, s, d, \varepsilon$), and asymptotic regime
- Exact uniformity condition (DLOGTIME-uniform, $\mathbf{P}$-uniform, nonuniform)

### Step 3: Map the Theorem & Lemma Dependency DAG
Construct a Mermaid `flowchart TD` DAG showing which definitions and lemmas feed into the main theorem. Identify the **single core technical engine** (e.g., Switching Lemma, Easy Witness Lemma, Arithmetization + Sum-Check, Symmetry of Information, Shifted Partial Derivatives).

### Step 4: Line-by-Line Proof Audit
For every key lemma and the main theorem:
1. State the exact claim with explicit quantifiers.
2. Walk through every proof step sequentially — do not skip algebra, probability bounds (Chernoff/Markov/union bound), or encoding overhead.
3. Explicitly verify edge cases:
   - Does a polynomial overhead stay polynomial across nested compositions?
   - Does a randomized step require derandomization or nonuniform advice?
   - What happens at boundary parameter values?

### Step 5: Barrier Footprint & Open-Gap Extraction
1. Classify the paper's technique against **Relativization**, **Natural Proofs**, and **Algebrization**.
2. Identify the **exact mathematical bottleneck** where the paper stops short of $\mathbf{P} \neq \mathbf{NP}$.
3. Extract any **reusable primitive** (gadget, reduction, invariant, or algorithm) that could be combined with other pillars.

### Step 6: Optional Computational Sanity Check
If the paper introduces a finite gadget, combinatorial inequality, or small-$n$ claim, write a quick verification script in `05-computational-lab/experiments/` to confirm it concretely.
