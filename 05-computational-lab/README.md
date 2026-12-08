# Computational Lab (`05-computational-lab/`)

Use this lab for two high-leverage workflows:
1. **Automated Literature Ingestion & Barrier Auditing** (`tools/`):
   - `fetch_arxiv_paper.py`: Fetches exact arXiv metadata, abstract, BibTeX, and scaffolds a line-by-line deconstruction note in `01-literature-map/papers/`.
   - `barrier_audit_check.py`: Generates a structured Three-Barrier + $\mathbf{P}$-Sanity Audit report for any hypothesis.
2. **Rapid Hypothesis Falsification** (`experiments/`):
   - Before attempting a multi-week proof of any lemma, write a script using `sympy`, `z3-solver`, `python-sat`, or `networkx` to test it on small $n$, random instances, and adversarial gadgets.
   - If falsified, immediately log the counterexample in `06-falsification-log/FALSIFIED_IDEAS.md`.
