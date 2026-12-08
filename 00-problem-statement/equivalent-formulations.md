# Equivalent & Related Mathematical Formulations of $\mathbf{P}$ vs $\mathbf{NP}$

One of the deepest features of $\mathbf{P}$ vs $\mathbf{NP}$ is that it reappears identically across logic, circuit theory, proof complexity, algebra, and Kolmogorov complexity. Mapping these equivalences lets us transfer tools across fields.

---

## 1. Decision / Turing Machine Formulation (Cook 1971; Levin 1973)
$$\mathbf{P} = \mathbf{NP} \iff \mathrm{SAT} \in \mathbf{P} \iff \mathrm{3\text{-}SAT} \in \mathbf{P} \iff \mathrm{CLIQUE} \in \mathbf{P}.$$

## 2. Descriptive Complexity — Finite Model Theory (Fagin 1974; Immerman 1986; Vardi 1982)
Over ordered finite structures:
- $\mathbf{P} = \mathbf{FO}(\mathrm{LFP})$ (First-Order Logic with Least Fixed Point).
- $\mathbf{NP} = \mathbf{SO}\exists$ (Existential Second-Order Logic, Fagin's Theorem).

Thus:
$$\mathbf{P} = \mathbf{NP} \iff \mathbf{FO}(\mathrm{LFP}) = \mathbf{SO}\exists \text{ on finite ordered structures.}$$
*Significance*: Completely machine-independent! No Turing machines, tapes, or time clocks appear.

## 3. Nonuniform Circuit Complexity (Stronger Target)
$$\mathbf{NP} \not\subseteq \mathbf{P/poly} \implies \mathbf{P} \neq \mathbf{NP}.$$
- Every language in $\mathbf{P}$ has polynomial-size Boolean circuits ($\mathbf{P} \subseteq \mathbf{P/poly}$).
- Showing $\mathrm{SAT}$ (or $\mathrm{CLIQUE}$) requires super-polynomial Boolean circuits proves $\mathbf{P} \neq \mathbf{NP}$ (and is immune to uniform-algorithm subtleties, though subject to the **Natural Proofs** barrier).

## 4. Propositional Proof Complexity (Cook–Reckhow 1979)
$$\mathbf{NP} = \mathbf{coNP} \iff \text{there exists a polynomially bounded propositional proof system for } \mathrm{TAUT}.$$
- Since $\mathbf{P} = \mathbf{NP} \implies \mathbf{NP} = \mathbf{coNP}$, proving super-polynomial lower bounds on proof lengths for **all** propositional proof systems proves $\mathbf{NP} \neq \mathbf{coNP}$ and hence $\mathbf{P} \neq \mathbf{NP}$.

## 5. Algebraic Complexity — Valiant's Conjecture (Valiant 1979; Mulmuley–Sohoni 2001)
Over a field $\mathbb{F}$ (e.g., $\mathbb{C}$):
- $\mathbf{VP}$: Polynomial families of polynomial degree computable by polynomial-size arithmetic circuits.
- $\mathbf{VNP}$: Algebraic analogue of $\mathbf{NP}$ ($\mathrm{Permanent}_n$ is $\mathbf{VNP}$-complete for $\mathrm{char}(\mathbb{F}) \neq 2$).
- **Conjecture**: $\mathbf{VP} \neq \mathbf{VNP}$, or stronger: $\mathrm{Perm}_n$ cannot be expressed as a projection of $\mathrm{Det}_{m(n)}$ for any $m(n) = \mathrm{poly}(n)$.
- **Relation**: Over finite fields / under GRH, $\mathbf{P} = \mathbf{NP}$ would collapse $\mathbf{VP}$ and $\mathbf{VNP}$ (up to nonuniformity); $\mathbf{VP} \neq \mathbf{VNP}$ is widely viewed as a cleaner algebraic stepping stone to $\mathbf{P} \neq \mathbf{NP}$.

## 6. Meta-Complexity & Time-Bounded Kolmogorov Complexity (Hirahara 2018–2024; Liu–Pass 2020)
- **MCSP** (Minimum Circuit Size Problem): Given truth table $f \in \{0,1\}^{2^n}$ and parameter $s$, does $f$ have a circuit of size $\le s$?
- **$\mathrm{MK}^t\mathrm{P}$** (Minimum $t$-time-bounded Kolmogorov Complexity): Given $x \in \{0,1\}^n$ and $k$, is $K^t(x) \le k$?
- **Recent Breakthroughs**:
  - Liu & Pass (2020): Average-case hardness of $K^t$-complexity $\iff$ Existence of One-Way Functions (OWFs)!
  - Hirahara (2018, 2022): Worst-case-to-average-case reductions for $\mathbf{NP}$ via meta-complexity and symmetry of information!

## 7. Optimization / Polytope Extension Complexity (Yannakakis 1991; Fiorini et al. 2012; Rothvoß 2014)
- Can $\mathrm{TSP}$ or $\mathrm{MATCHING}$ polytopes be written as linear projections of polynomial-facet polytopes (extended formulations)?
- Fiorini et al. (2012) proved exponential lower bounds for $\mathrm{TSP}$/$\mathrm{CUT}$ polytopes; Rothvoß (2014) proved exponential lower bounds even for $\mathrm{MATCHING} \in \mathbf{P}$ (showing LP extension complexity alone does not separate $\mathbf{P}$ from $\mathbf{NP}$).

## 8. Fine-Grained & Satisfiability Algorithms (Impagliazzo–Paturi 2001; Williams 2011)
- **ETH** (Exponential Time Hypothesis): $\mathrm{3\text{-}SAT}$ cannot be solved in $2^{o(n)}$ time.
- **SETH** (Strong ETH): For every $\varepsilon > 0$, $\exists k$ such that $k$-SAT requires $(2 - \varepsilon)^n$ time.
- **Williams' Paradigm**: *Faster-than-brute-force algorithms for Circuit-SAT* yield *super-polynomial circuit lower bounds* for $\mathbf{NEXP}$ / $\mathbf{E}^{\mathbf{NP}}$.
