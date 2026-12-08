---
name: p-vs-np-barrier-auditor
description: >-
  Mandatory adversarial audit of any proposed P vs NP proof, lemma, reduction,
  or circuit lower-bound strategy against Relativization (Baker-Gill-Solovay 1975),
  Natural Proofs (Razborov-Rudich 1997), Algebrization (Aaronson-Wigderson 2009),
  and the P-Sanity Test (2-SAT, XOR-SAT, Matching).
---

# P vs NP Barrier Auditor

Use this skill whenever a new proof idea, lemma, circuit lower bound, or algorithm is proposed in this workspace. Act as an adversarial STOC/FOCS referee whose job is to **find the exact failure mode** before time is wasted.

## Mandatory 5-Gate Audit Procedure

### Gate 1: Relativization Check (Baker–Gill–Solovay 1975)
1. Replace every Turing machine $M$ in the argument with an oracle machine $M^O$ for an arbitrary oracle $O \subseteq \{0,1\}^*$.
2. Trace every single lemma line-by-line.
3. **Verdict**: If every lemma still holds verbatim for all $O$, the proof **RELATIVIZES** and is **IMMEDIATELY REJECTED** (since $\exists A, \mathbf{P}^A = \mathbf{NP}^A$ and $\exists B, \mathbf{P}^B \neq \mathbf{NP}^B$).
4. **Requirement to Pass**: Point to the *exact line* that inspects TM transition tables, local computation tableaux, circuit gates, or arithmetized polynomials in a way that fails for black-box oracles.

### Gate 2: Natural Proofs Check (Razborov–Rudich 1997)
Applies to any circuit lower-bound argument targeting $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ (or $\mathbf{TC}^0$, $\mathbf{NC}^1$):
1. Extract the implicit or explicit combinatorial property $C_n \subseteq \mathcal{F}_n$ separating the target function from small circuits.
2. Check **Constructivity**: Given the $2^n$-bit truth table of $f$, can $f \in C_n$ be decided in $\mathrm{poly}(2^n)$ time (or $\mathbf{P/poly}(2^n)$)?
3. Check **Largeness**: Does a uniformly random Boolean function $f \sim \mathcal{F}_n$ satisfy $C_n$ with probability $\ge 2^{-O(n)}$?
4. **Verdict**: If **both** Constructivity and Largeness hold, the proof is **NATURAL** and cannot prove $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ unless strong PRFs do not exist in $\mathbf{P/poly}$.
5. **Requirement to Pass**: Prove rigorously which of Largeness or Constructivity is violated.

### Gate 3: Algebrization Check (Aaronson–Wigderson 2009)
1. If attempting $\mathbf{P} \neq \mathbf{NP}$: grant $\mathbf{P}$ access to a low-degree multilinear extension $\tilde{A}$ of an oracle $A$, while $\mathbf{NP}$ only gets $A$.
2. If attempting $\mathbf{P} = \mathbf{NP}$: grant $\mathbf{NP}$ access to $\tilde{B}$ while $\mathbf{P}$ only gets $B$.
3. **Verdict**: If the argument relies only on black-box arithmetization, sum-check, interactive proofs, or standard PCPs, it **ALGEBRIZES** and is **REJECTED**.
4. **Requirement to Pass**: Identify the exact non-algebrizing step (e.g., gate-by-gate circuit analysis, representation-theoretic multiplicities, non-black-box meta-complexity).

### Gate 4: The $\mathbf{P}$-Sanity Check
Apply the proposed lower-bound argument verbatim to three problems known to be in $\mathbf{P}$:
- $\mathrm{2\text{-}SAT}$
- $\mathrm{XOR\text{-}SAT}$ (Gaussian elimination over $\mathbb{F}_2$)
- $\mathrm{PERFECT\text{-}MATCHING}$ (Edmonds' Blossom algorithm)

**Requirement to Pass**: Quote the *exact lemma and line number* where the proof breaks down for each of the three $\mathbf{P}$ problems.

### Gate 5: Classic Fallacy Scan
Check `02-barriers-and-obstructions/fallacy-checklist.md`:
- No quantifier inversion ($\forall M \exists x$ vs $\exists x \forall M$).
- No hidden exponential parameter or bit-length blowup.
- No restriction to greedy / DP / monotone / comparison models without a universal reduction from general TMs.

## Output Artifact
Generate or update a formal audit report via:
```bash
python 05-computational-lab/tools/barrier_audit_check.py --title "<Hypothesis>"
```
If ANY gate fails, log the exact failure in `06-falsification-log/FALSIFIED_IDEAS.md`.
