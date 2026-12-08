#!/usr/bin/env python3
"""Generate a structured Three-Barrier & P-Sanity Audit report for a P vs NP hypothesis.

Usage:
    python 05-computational-lab/tools/barrier_audit_check.py --title "My Candidate Lemma"
"""

from __future__ import annotations

import argparse
import datetime
from pathlib import Path
import re


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50]


def generate_audit_markdown(title: str) -> str:
    today = datetime.date.today().isoformat()
    return f"""# Barrier Audit Report: {title}

- **Date**: {today}
- **Audit Verdict**: `[PENDING — MUST COMPLETE ALL 4 GATES]`

---

## Gate 1: Relativization Barrier (Baker–Gill–Solovay, 1975)
- [ ] **Question**: If every Turing machine / algorithm $M$ in the proof is replaced by an oracle machine $M^O$, does the proof still go through?
- **Exact Step That Breaks Under an Oracle $O$**:
  > *(Specify the exact lemma/line that inspects TM transition tables, circuit gates, or local tableaux.)*
- **Gate 1 Status**: `[PASS / FAIL]`

---

## Gate 2: Natural Proofs Barrier (Razborov–Rudich, 1997)
- [ ] **Question**: If proving a circuit lower bound, does the proof define a property $C_n$ of Boolean functions that is simultaneously:
  1. **Constructive** (decidable in $\\mathrm{{poly}}(2^n)$ time from the truth table), AND
  2. **Large** ($\\Pr_{{f}}[f \\in C_n] \\ge 2^{{-O(n)}}$)?
- **Which Condition Is Violated (Largeness or Constructivity) and Why?**:
  > *(Explain why a random function fails $C_n$, OR why testing $C_n$ is not in $\\mathbf{{P/poly}}(2^n)$.)*
- **Gate 2 Status**: `[PASS / FAIL / N/A (Uniform Only)]`

---

## Gate 3: Algebrization Barrier (Aaronson–Wigderson, 2009)
- [ ] **Question**: Does the argument remain valid if the weaker class receives an oracle $A$ and the stronger class receives its low-degree multilinear extension $\\tilde{{A}}$?
- **Exact Step That Breaks Under Algebraic Oracles $(A, \\tilde{{A}})$**:
  > *(Standard arithmetization / sum-check / PCPs FAIL this gate. Specify the non-algebrizing ingredient.)*
- **Gate 3 Status**: `[PASS / FAIL]`

---

## Gate 4: The $\\mathbf{{P}}$-Sanity Test
- [ ] **2-SAT Test**: Exact line where the lower-bound proof breaks for $\\mathrm{{2\\text{{-}}SAT}} \\in \\mathbf{{P}}$:
- [ ] **XOR-SAT Test**: Exact line where the lower-bound proof breaks for $\\mathrm{{XOR\\text{{-}}SAT}} \\in \\mathbf{{P}}$:
- [ ] **Perfect Matching Test**: Exact line where the lower-bound proof breaks for $\\mathrm{{MATCHING}} \\in \\mathbf{{P}}$:
- **Gate 4 Status**: `[PASS / FAIL]`

---

## Final Decision
- If **ALL 4 GATES PASS**: Promote to `03-research-directions/hypotheses/` and design a computational falsification script in `05-computational-lab/experiments/`.
- If **ANY GATE FAILS**: Log the exact failure mode in `06-falsification-log/FALSIFIED_IDEAS.md`.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a Three-Barrier Audit report.")
    parser.add_argument("--title", required=True, help="Short title of the hypothesis or lemma")
    parser.add_argument("--out", help="Optional output markdown path")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[2]
    out_path = (
        Path(args.out)
        if args.out
        else repo_root / "03-research-directions" / "hypotheses" / f"audit-{slugify(args.title)}.md"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(generate_audit_markdown(args.title), encoding="utf-8")
    print(f"Created barrier audit report: {out_path}")


if __name__ == "__main__":
    main()
