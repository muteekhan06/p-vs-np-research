---
trigger: always_on
---

# Mathematical Rigor & Anti-Fallacy Rule

When analyzing, proposing, or reviewing any mathematical statement in this repository:

1. **Explicit Quantifier Hygiene**: Write every theorem/lemma with explicit universal ($\forall$) and existential ($\exists$) quantifiers, specifying exact dependency order (e.g., $\forall M \exists x$ vs $\exists x \forall M$; whether polynomial exponent $k$ depends on $M$).
2. **Model Precision**: Explicitly distinguish uniform $\mathbf{P}$ (multi-tape TM) from nonuniform $\mathbf{P/poly}$ (circuit families), worst-case from average-case, and decision from search/counting.
3. **No Barrier Blindness**: Every lower-bound or separation proposal MUST explicitly state the exact step where it breaks Relativization (BGS 1975), Natural Proofs (RR 1997), and Algebrization (AW 2009).
4. **$\mathbf{P}$-Sanity Check**: Every lower-bound argument for $\mathrm{3\text{-}SAT}$ or $\mathrm{CLIQUE}$ MUST identify the exact line where the argument fails if applied to $\mathrm{2\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, and $\mathrm{PERFECT\text{-}MATCHING}$.
5. **Adversarial Refutation First**: Before trying to *prove* a new conjecture, spend at least one pass trying to *disprove* it via counterexample, small-$n$ exhaustive check, or reduction to a known impossibility.
