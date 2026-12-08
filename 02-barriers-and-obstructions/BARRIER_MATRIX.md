# Formal Barrier Matrix for $\mathbf{P}$ vs $\mathbf{NP}$

Every serious attempt at $\mathbf{P}$ vs $\mathbf{NP}$ MUST simultaneously bypass **all three** formal barriers below. Use this matrix to audit any proposed technique before investing proof effort.

---

## 1. The Three Barriers at a Glance

| Barrier | Authors & Year | Formal Obstruction | What It Kills | How to Bypass |
| :--- | :--- | :--- | :--- | :--- |
| **1. Relativization** | Baker, Gill, Solovay (1975) | $\exists A,\; \mathbf{P}^A = \mathbf{NP}^A$ and $\exists B,\; \mathbf{P}^B \neq \mathbf{NP}^B$ | Pure diagonalization, black-box TM simulation, padding, Savitch-style recursion | Inspect the *internal structure* of computation (gate-by-gate circuits, local TM tableaux, arithmetization, PCPs) |
| **2. Natural Proofs** | Razborov, Rudich (1997) | If $\mathbf{P/poly}$ has $2^{n^\varepsilon}$-hard PRFs, no property that is **Constructive** ($\mathbf{P/poly}$ in $2^n$), **Large** ($\ge 2^{-O(n)}$), and **Useful** can prove $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ | Random restrictions, Switching Lemma, polynomial approximation ($\mathbf{AC}^0[p]$), monotone approximation, most combinatorial circuit lower bounds | Break **Largeness** (use properties specific to structured/complete functions like $\mathrm{SAT}$/$\mathrm{Perm}$, not random functions) **OR** break **Constructivity** (indirect contradiction / diagonalization) |
| **3. Algebrization** | Aaronson, Wigderson (2009) | $\exists (A, \tilde{A}),\; \mathbf{NP}^A \subseteq \mathbf{P}^{\tilde{A}}$ and $\exists (B, \tilde{B}),\; \mathbf{NP}^{\tilde{B}} \not\subseteq \mathbf{P}^B$ | Standard arithmetization, sum-check, $\mathbf{IP} = \mathbf{PSPACE}$, $\mathbf{MIP} = \mathbf{NEXP}$, standard PCPs | Exploit *gate-level* / *representation-theoretic* / *non-black-box* properties that fail when machines get a multilinear oracle extension $\tilde{A}$ |

---

## 2. How Leading Modern Frameworks Score Against the Three Barriers

| Research Paradigm | Non-Relativizing? | Non-Naturalizing? | Non-Algebrizing? | Current Bottleneck |
| :--- | :---: | :---: | :---: | :--- |
| **Williams' Algorithmic Method** | Yes | Yes (non-constructive / indirect) | Yes (uses gate-by-gate Circuit-SAT) | Scaling faster-than-$2^n$ Circuit-SAT beyond $\mathbf{ACC}^0 \circ \mathrm{THR}$ to $\mathbf{TC}^0$, $\mathbf{NC}^1$, and $\mathbf{P/poly}$; bringing $\mathbf{NEXP}$ down to $\mathbf{NP}$ |
| **Geometric Complexity Theory (GCT)** | Yes | Yes (non-large: symmetry of $\mathrm{Perm}$ / $\mathrm{Det}$) | Yes (representation theory over $\mathbb{C}$) | Occurrence obstructions ruled out (BIP 2019); multiplicity obstructions require understanding Kronecker/plethysm coefficients |
| **Meta-Complexity ($\mathrm{MCSP}$, $\mathrm{MK}^t\mathrm{P}$)** | Yes | Yes (non-black-box reductions) | Yes | Proving $\mathrm{MCSP}$ is $\mathbf{NP}$-hard under deterministic poly-time reductions; bridging average-case to worst-case without barriers |
| **Propositional Proof Complexity** | Yes | Often avoids Largeness (specific tautologies) | Yes (for strong proof systems) | No super-polynomial lower bounds even for Frege or Extended Frege systems |
| **Query-to-Communication Lifting** | Yes | Currently monotone / restricted models | Yes | Lifting works cleanly for monotone circuits & decision trees; extending to non-monotone circuits hits Natural Proofs unless combined with uniformity |

---

## 3. Mandatory Pre-Proof Audit Protocol

Before writing a proof of any theorem claiming a separation (or collapse) related to $\mathbf{P}$ vs $\mathbf{NP}$, run:
```bash
python 05-computational-lab/tools/barrier_audit_check.py --title "<Hypothesis Name>"
```
and document the exact step where the proof **fails to relativize**, **fails to be natural**, and **fails to algebrize**. If you cannot pinpoint all three exact steps, **stop** — the proof contains a hidden flaw.
