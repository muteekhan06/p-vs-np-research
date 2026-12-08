# Line-by-Line Paper Deconstruction Template

- **Paper ID**: `[AuthorYear]`
- **Title**: 
- **Authors**: 
- **Venue / Year / arXiv**: 
- **Pillar**: `[Foundations | Barriers | Circuits | Proof Complexity | GCT | Meta-Complexity]`
- **Deconstruction Status**: `[Stub | In Progress | Verified Line-by-Line | Lean-Formalized]`

---

## 1. Core Thesis (1–3 Sentences)
> What exact mathematical theorem does this paper prove, and why does it matter to $\mathbf{P}$ vs $\mathbf{NP}$?

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| | | |

---

## 3. Theorem & Lemma Dependency Graph

```mermaid
flowchart TD
    D1["Def 1: ..."] --> L1["Lemma 1: ..."]
    L1 --> T1["Theorem 1: ..."]
```

---

## 4. Line-by-Line Proof Audit

### Lemma 1: [Name]
- **Exact Statement (with all quantifiers)**:
- **Proof Steps**:
  1. ...
  2. ...
- **Hidden Assumptions / Edge Cases Checked**:
  - Uniformity?
  - Asymptotic constants / poly blowup?
  - Field characteristic / alphabet size?

### Theorem 1: [Name]
- **Exact Statement**:
- **Proof Steps**:
  1. ...
- **Crucial Non-Trivial Trick (The "Engine")**:

---

## 5. Barrier Footprint Analysis

| Barrier | Does This Technique Bypass It? | Exact Mathematical Reason |
| :--- | :--- | :--- |
| **Relativization (BGS 1975)** | `[Yes / No / N/A]` | |
| **Natural Proofs (RR 1997)** | `[Yes / No / N/A]` | |
| **Algebrization (AW 2009)** | `[Yes / No / N/A]` | |

---

## 6. Open Gaps, Bottlenecks & Reusable Primitives
- **Where does the proof stop short of $\mathbf{P} \neq \mathbf{NP}$?**
- **Which lemma/gadget can be extracted and generalized?**
- **Computational verification script (if any)**: `05-computational-lab/experiments/...`
