# Line-by-Line Deconstruction: Aaronson & Wigderson (2009)

- **Paper ID**: `AW2009`
- **Title**: *Algebrization: A new barrier in complexity theory*
- **Authors**: Scott Aaronson, Avi Wigderson
- **Venue / Year / arXiv**: TOCT 1(1), 2009 / `arXiv:0802.3269` (STOC 2008)
- **Pillar**: Barriers (Barrier #3: Algebrization)
- **Deconstruction Status**: Core Proof Mapped (Ready for Line-by-Line Expansion)

---

## 1. Core Thesis
Arithmetization (extending Boolean functions to low-degree polynomials over a finite field $\mathbb{F}$) broke the Relativization barrier to prove $\mathbf{IP} = \mathbf{PSPACE}$ and $\mathbf{MIP} = \mathbf{NEXP}$. Yet arithmetization failed to separate $\mathbf{P}$ from $\mathbf{NP}$.

Aaronson & Wigderson formalize **Algebrization**: give machines access not only to an oracle $A$, but also to a **low-degree multilinear polynomial extension** $\tilde{A}$ of $A$ over a finite field.

**Main Theorems**:
1. Almost all known non-relativizing results ($\mathbf{IP} = \mathbf{PSPACE}$, $\mathbf{MIP} = \mathbf{NEXP}$, $\mathbf{MA}_{\text{EXP}} \not\subseteq \mathbf{P/poly}$, $\mathrm{PCP}$) **algebrize**.
2. Any proof of $\mathbf{P} \neq \mathbf{NP}$ (or $\mathbf{NP} \not\subseteq \mathbf{P/poly}$, or $\mathbf{P} = \mathbf{BPP}$) **MUST be non-algebrizing**:
   - There exists an oracle $A$ and algebraic extension $\tilde{A}$ such that $\mathbf{NP}^A \subseteq \mathbf{P}^{\tilde{A}}$ (so no algebrizing proof can show $\mathbf{P} \neq \mathbf{NP}$!).
   - There exists an oracle $B$ such that $\mathbf{NP}^{\tilde{B}} \not\subseteq \mathbf{P}^B$ (so no algebrizing proof can show $\mathbf{P} = \mathbf{NP}$!).

---

## 2. Exact Definition of Algebrizing Separation vs Inclusion

For an oracle $A : \{0,1\}^* \to \{0,1\}$, let $\tilde{A} = \{\tilde{A}_{n, \mathbb{F}}\}$ be a collection of low-degree (multilinear) polynomial extensions of $A_n$ over finite fields $\mathbb{F}$.
- An **inclusion** $\mathcal{C}_1 \subseteq \mathcal{C}_2$ **algebrizes** if for every oracle $A$ and every algebraic extension $\tilde{A}$, $\mathcal{C}_1^A \subseteq \mathcal{C}_2^{\tilde{A}}$.
- A **separation** $\mathcal{C}_1 \not\subseteq \mathcal{C}_2$ **algebrizes** if for every oracle $A$ and every algebraic extension $\tilde{A}$, $\mathcal{C}_1^{\tilde{A}} \not\subseteq \mathcal{C}_2^A$.

Notice the **asymmetry**! The stronger side gets $\tilde{A}$ (the algebraic extension) while the weaker side gets only $A$.

---

## 3. Audit Rule Extracted
> **Algebrization Test**: Suppose your proof uses arithmetization (sum-check, low-degree extensions, interactive proofs, PCPs).
> - If trying to prove $\mathbf{P} \neq \mathbf{NP}$: does your proof still work when $\mathbf{P}$ is given access to $\tilde{A}$ and $\mathbf{NP}$ only gets $A$? If **YES**, it **algebrizes** and **CANNOT** prove $\mathbf{P} \neq \mathbf{NP}$!
> - **What breaks Algebrization?** Gate-by-gate inspection of circuits (Williams' Algorithmic Method), algebraic/representation-theoretic structure of specific polynomials (GCT), non-black-box meta-complexity reductions (Hirahara), and proof complexity lower bounds for explicit tautologies.
