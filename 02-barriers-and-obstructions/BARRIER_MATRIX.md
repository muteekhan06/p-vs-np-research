# Formal Barrier Matrix & Bypass Taxonomy for $\mathbf{P}$ vs $\mathbf{NP}$

Every serious attempt at $\mathbf{P}$ vs $\mathbf{NP}$ MUST simultaneously bypass **all three** formal barriers below (plus the $\mathbf{P}$-Sanity Test). Use this matrix to audit any proposed technique before investing proof effort.

---

## 1. The Three Barriers at a Glance

| Barrier | Authors & Year | Formal Obstruction | What It Kills | How to Bypass |
| :--- | :--- | :--- | :--- | :--- |
| **1. Relativization** | Baker, Gill, Solovay (1975) | $\exists A,\; \mathbf{P}^A = \mathbf{NP}^A$ and $\exists B,\; \mathbf{P}^B \neq \mathbf{NP}^B$ (all 4 consistent Venn configs of $\mathbf{P}, \mathbf{NP}, \mathbf{coNP}$ realized!) | Pure diagonalization, black-box TM simulation, padding, Savitch recursion, Ladner/Karp–Lipton standalone | Inspect *internal structure* of computation (Cook–Levin local tableaux, gate-by-gate circuits, arithmetization, PCPs) |
| **2. Natural Proofs** | Razborov, Rudich (1997) | If $\mathbf{P/poly}$ (or $\mathbf{TC}^0$, via Naor–Reingold 1997) has $2^{k^\varepsilon}$-hard PRGs/PRFs, no property $C_n^*$ that is **Constructive** ($\mathbf{P/poly}$ in $2^n$), **Large** ($\ge 2^{-O(n)}$), and **Useful** can prove $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ (or $\mathbf{NP} \not\subseteq \mathbf{TC}^0$) | Random restrictions ($\mathbf{AC}^0$), polynomial approximation ($\mathbf{AC}^0[p]$), monotone approximation, most combinatorial truth-table lower bounds | Violate **Largeness** (target measure-zero structured/symmetric/complete objects like $\mathrm{Perm}$/$\mathrm{SAT}$) **OR** violate **Constructivity** (indirect contradiction / win–win / diagonalization) |
| **3. Algebrization** | Aaronson, Wigderson (2009) | $\exists (A, \tilde{A}),\; \mathbf{PSPACE}^{\tilde{A}[\text{poly}]} = \mathbf{P}^A$ (so $\mathbf{P} \neq \mathbf{NP}$ doesn't algebrize); $\exists (B, \tilde{B}),\; \mathbf{NP}^B \not\subseteq \mathbf{P}^{\tilde{B}}$ (so $\mathbf{P} = \mathbf{NP}$ doesn't algebrize); $\exists (C, \tilde{C}),\; \mathbf{NEXP}^{\tilde{C}} \subset \mathbf{P}^C/\text{poly}$ & $\mathbf{NP}^{\tilde{C}} \subset \mathbf{SIZE}^C(n)$ | Black-box arithmetization, LFKN/Shamir sum-check, $\mathbf{IP} = \mathbf{PSPACE}$, $\mathbf{MIP} = \mathbf{NEXP}$, standard PCPs, BFT/Vinodchandran/Santhanam algebrizing circuit bounds | Exploit **gate-level circuit structure** (Williams' Circuit-SAT), **representation-theoretic multiplicities** (GCT), **non-black-box code inspection** (Hirahara meta-complexity), or **proof-system-specific tautologies** |

---

## 2. Formal Barrier Bypass Taxonomy (Exact Mechanisms Defeating All 3 Simultaneously)

Every known technique that provably bypasses **Relativization + Natural Proofs + Algebrization** simultaneously uses one of four concrete mathematical engines:

| Bypass Mechanism | Canonical Exemplar | Exact Line Breaking Relativization | Exact Line Breaking Natural Proofs | Exact Line Breaking Algebrization |
| :--- | :--- | :--- | :--- | :--- |
| **M1. Algorithmic Contradiction Loop** (Circuit-SAT + Easy Witness + PCP + NTH) | Williams (2011, 2014): $\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$; Murray–Williams (2018): $\mathbf{NQP} \not\subseteq \mathbf{ACC}^0$ | Uses PCP / succinct $\mathrm{3\text{-}SAT}$ + gate-level Circuit-SAT evaluation | **Indirect contradiction** (violates both Constructivity & Largeness: produces no $2^{O(n)}$-testable dense truth-table property) | Gate-by-gate transformation of $\mathbf{ACC}^0$ into $\mathrm{SYM} \circ \mathrm{AND}$ (Beigel–Tarui) fails if circuit contains arbitrary $\tilde{A}$-oracle gates! |
| **M2. Non-Black-Box Meta-Complexity Win–Win** (Natural Proofs as Weapon!) | Hirahara (2018, 2022); Liu–Pass (2020); Oliveira–Santhanam (2018) | Cook–Levin / PRG reconstruction inspects explicit circuit/TM code of heuristic solver | **Turns RR1997 upside down**: an errorless heuristic for $\mathrm{MCSP}$ *IS* a natural property, which yields learning/derandomization in one branch and hardness in the other! | Reconstructing a circuit from an explicit solver for $\mathrm{MCSP}/\mathrm{MK}^t\mathrm{P}$ requires white-box access to the solver's code, failing for algebraic oracles $\tilde{A}$ |
| **M3. Symmetry & Representation-Theoretic / Algebraic Structure** | Mulmuley–Sohoni (2001); Limaye–Srinivasan–Tavenas (2021): $\mathrm{IMM} \notin \text{const-depth }\mathbf{VP}$ | Targets explicit polynomials ($\mathrm{Perm}, \mathrm{Det}, \mathrm{IMM}$) over $\mathbb{C}/\mathbb{F}$, no oracle gates | **Violates Largeness**: $\mathrm{GL}_n$-orbit closures and set-multilinear shifted partial-derivative ranks are measure-zero on generic functions | Operates directly on algebraic circuit decomposition / $\mathrm{GL}_n$ representation multiplicities, not low-degree oracle extensions $\tilde{A}$ |
| **M4. Proof Complexity + Query-to-Communication Lifting** | Cook–Reckhow (1979); Haken (1985); GPW (2018); GGKS (2020) | Propositional proof systems inspect syntactic inference steps of explicit tautologies ($\mathrm{PHP}_n$, Tseitin) | **Violates Largeness** when proving lower bounds for specific structured unsatisfiable formulas (though feasible interpolation itself can look natural for weak systems!) | Proof systems manipulate syntactic Boolean/algebraic derivations line-by-line, not black-box evaluations of $\tilde{A}$ |

---

## 3. How Leading Modern Frameworks Score Against the Three Barriers

| Research Paradigm | Non-Relativizing? | Non-Naturalizing? | Non-Algebrizing? | Exact Current Bottleneck |
| :--- | :---: | :---: | :---: | :--- |
| **Williams' Algorithmic Method** | Yes | Yes (indirect contradiction) | Yes (gate-by-gate Circuit-SAT) | (a) Faster-than-$2^n$ Circuit-SAT / CAPP beyond $\mathbf{ACC}^0 \circ \mathrm{THR}$ to $\mathbf{TC}^0 / \mathbf{NC}^1 / \mathbf{P/poly}$; (b) bringing $\mathbf{NQP}$ down to $\mathbf{NP}$ |
| **Meta-Complexity ($\mathrm{MCSP}$, $\mathrm{MK}^t\mathrm{P}$)** | Yes | Yes (non-black-box win–win) | Yes | Deterministic poly-time $\mathbf{NP}$-hardness of $\mathrm{MCSP}/\mathrm{MK}^t\mathrm{P}$; eliminating Pessiland/Heuristica unconditionally |
| **Geometric & Algebraic Complexity (GCT / $\mathbf{VP}$ vs $\mathbf{VNP}$)** | Yes | Yes (measure-zero symmetry) | Yes (representation theory / set-multilinear rank) | Occurrence obstructions dead (BIP 2019); multiplicity obstructions require `#P`-hard Kronecker/plethysm asymptotics; bridging $\mathbf{VP} \neq \mathbf{VNP}$ to Boolean $\mathbf{P} \neq \mathbf{NP}$ |
| **Propositional Proof Complexity & Lifting** | Yes | Avoids Largeness on explicit tautologies | Yes (for strong systems) | No superpolynomial lower bounds for $\mathbf{TC}^0$-Frege or Frege; extending lifting from monotone to non-monotone circuits hits Natural Proofs unless paired with uniformity |

---

## 4. Mandatory Pre-Proof Audit Protocol

Before writing a proof of any theorem claiming a separation (or collapse) related to $\mathbf{P}$ vs $\mathbf{NP}$, run:
```bash
.venv/bin/python 05-computational-lab/tools/barrier_audit_check.py --title "<Hypothesis Name>"
```
and document the exact step where the proof **fails to relativize**, **fails to be natural**, **fails to algebrize**, and **fails the $\mathbf{P}$-Sanity Test** (`2-SAT`, `XOR-SAT`, `PERFECT-MATCHING`). If ANY gate fails, **stop immediately** and log the exact failure in `06-falsification-log/FALSIFIED_IDEAS.md`.
