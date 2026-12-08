# Classic $\mathbf{P}$ vs $\mathbf{NP}$ Proof Fallacy Checklist

> Informed by Gerhard Woeginger's catalog of 100+ flawed $\mathbf{P}$ vs $\mathbf{NP}$ papers and Scott Aaronson's *Eight Signs a Claimed P != NP Proof Is Wrong*.

Run every proposed lemma, reduction, or algorithm against this checklist before celebrating.

---

## Fallacies in Claimed $\mathbf{P} = \mathbf{NP}$ Proofs (Algorithms)
1. **Hidden Exponential Parameter / Pseudo-Polynomial Time**: Algorithm runs in time $\mathrm{poly}(n, W)$ where $W$ is a numeric value encoded in $\log W$ bits (e.g., Subset Sum, Knapsack), or $\mathrm{poly}(n, |\text{state space}|)$ where the state space is exponential.
2. **Incomplete Case Analysis / Missing Backtracking**: Greedy, dynamic programming, or local-consistency (e.g., $k$-consistency / LP relaxation) algorithm works on 99.9% of random instances but fails on carefully constructed adversarial gadgets (e.g., Tseitin formulas, pigeonhole principle, XOR-SAT + 3-SAT hybrids).
3. **Bit-Length / Precision Blowup**: Algebraic/LP/SDP/interior-point/real-RAM algorithm performs polynomially many arithmetic operations, but intermediate rational numbers require exponentially many bits!
4. **Average-Case $\neq$ Worst-Case**: Solving random 3-SAT quickly says nothing about worst-case $\mathrm{3\text{-}SAT}$.
5. **Fixed-$k$ vs Arbitrary-$k$**: Solving $\mathrm{2\text{-}SAT}$ or bounded-treewidth SAT in polynomial time does not solve general $\mathrm{3\text{-}SAT}$.

## Fallacies in Claimed $\mathbf{P} \neq \mathbf{NP}$ Proofs (Lower Bounds)
6. **Model Restriction Fallacy**: Proving lower bounds only for a restricted class of algorithms (e.g., "every algorithm must inspect all cliques", "every DP table must store $2^n$ states", "myopic/greedy/comparison/monotone algorithms") without proving that *every* Turing machine / Boolean circuit must behave that way.
7. **Failing the Three Barriers**: Proof relativizes, is a natural proof, or algebrizes (see `BARRIER_MATRIX.md`).
8. **Quantifier Inversion**: Confusing $\forall M \exists x$ with $\exists x \forall M$, or confusing fixed-size polynomial $n^c$ with arbitrary polynomial $n^k$ (forgetting that the exponent $k$ can depend on the algorithm $M$).
9. **Asymptotic / Non-Uniformity Confusion**: Proving a lower bound for a specific finite $n$ or assuming a single algorithm cannot hardcode finite lookup tables.
10. **Circular Assumptions**: Implicitly assuming $\mathrm{OWFs}$ exist, $\mathrm{ETH}$, $\mathbf{NP} \neq \mathbf{coNP}$, or that $\mathrm{SAT}$ cannot be compressed.
11. **Ignoring Known $\mathbf{P}$ Algorithms**: If your lower-bound argument for $\mathrm{3\text{-}SAT}$ or $\mathrm{HAMILTONIAN\text{-}CYCLE}$ also applies verbatim to $\mathrm{2\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, or $\mathrm{PERFECT\text{-}MATCHING}$ (all in $\mathbf{P}$!), your proof is **immediately refuted**.

> **Golden Sanity Test**: Always apply your lower-bound argument to $\mathrm{2\text{-}SAT}$, $\mathrm{HORN\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, and $\mathrm{MATCHING}$. Identify the **exact line** where your proof breaks for those $\mathbf{P}$ problems!
