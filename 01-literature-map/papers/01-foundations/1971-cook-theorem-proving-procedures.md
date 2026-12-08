# Line-by-Line Deconstruction: Cook (1971)

- **Paper ID**: `Cook1971`
- **Title**: *The complexity of theorem-proving procedures*
- **Authors**: Stephen A. Cook
- **Venue / Year**: STOC 1971, pp. 151–158 (`doi:10.1145/800157.805047`)
- **Pillar**: Foundations
- **Deconstruction Status**: Starter Skeleton (Ready for Full Line-by-Line Expansion)

---

## 1. Core Thesis
Every language $L \in \mathbf{NP}$ is polynomial-time reducible to propositional satisfiability ($\mathrm{SAT}$, and in Cook's original formulation $\mathrm{TAUT}$ via Turing reductions, later refined to Karp many-one reductions to $\mathrm{3\text{-}SAT}$). Thus, solving $\mathrm{SAT}$ in polynomial time is **both necessary and sufficient** for $\mathbf{P} = \mathbf{NP}$.

---

## 2. Exact Mathematical Engine: The Computation Tableau

Let $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{acc}}, q_{\text{rej}})$ be a nondeterministic single-tape Turing machine deciding $L \in \mathbf{NP}$ in time $T(n) = n^k$. Given input $x \in \Sigma^n$:

- Construct a $(T(n)+1) \times (T(n)+1)$ grid (**tableau**) where row $t \in \{0, \dots, T(n)\}$ encodes the tape contents, head position, and machine state at step $t$.
- Boolean variables:
  - $P_{i, t, a}$: tape cell $i$ holds symbol $a \in \Gamma$ at time $t$.
  - $Q_{t, q}$: machine is in state $q \in Q$ at time $t$.
  - $S_{i, t}$: tape head is at cell $i$ at time $t$.
- Total variables: $O(T(n)^2) = O(n^{2k})$ (polynomial in $n$!).

### The Four Clause Families of $\Phi_{M, x}$
1. **Start Configuration ($\Phi_{\text{start}}$)**: At $t=0$, state is $q_0$, head is at cell $1$, cells $1 \dots n$ contain $x_1 \dots x_n$, remaining cells contain blank $\sqcup$.
2. **Cell Uniqueness ($\Phi_{\text{unique}}$)**: At every $(i, t)$, exactly one symbol occupies cell $i$; at every $t$, machine is in exactly one state and head is at exactly one cell.
3. **Local Transition Consistency ($\Phi_{\text{move}}$)**: Every $2 \times 3$ window across rows $t$ and $t+1$ is legal according to $\delta$. *(Key insight: Turing machine transitions are **strictly local**!)*
4. **Acceptance ($\Phi_{\text{acc}}$)**: At $t = T(n)$, state is $q_{\text{acc}}$.

### Main Claim
$$x \in L(M) \iff \Phi_{M, x} \in \mathrm{SAT}.$$
Furthermore, $\Phi_{M, x}$ is computable in deterministic time $O(n^{2k} \log n)$ (and in fact in $\mathbf{AC}^0$ / logspace with standard encodings), and can be converted to $\mathrm{3\text{-}SAT}$ with only linear blowup via Tseitin variables.

---

## 3. Barrier Footprint
- **Relativization**: Cook–Levin relies on the **locality** of Turing machine computation. With an arbitrary oracle $O$, an oracle query of length $n^k$ is *non-local* unless the oracle itself is encoded into the formula — which is precisely why **oracles** can separate or equate $\mathbf{P}^O$ and $\mathbf{NP}^O$!
- **Key Takeaway for Proof Design**: Any proof of $\mathbf{P} \neq \mathbf{NP}$ must exploit *non-black-box* properties of computation (such as the local tableau structure / circuit gate structure of $\mathbf{P}$ machines), not merely treat TMs as black-box input/output maps.

---

## 4. Next Line-by-Line Expansion Tasks
- [ ] Verify exact variable count and clause count for 3-CNF Tseitin transformation.
- [ ] Compare Cook (1971) Turing reduction to $\mathrm{DNF\text{-}TAUT}$ vs Karp (1972) many-one reduction to $\mathrm{3\text{-}SAT}$ vs Levin (1973) search-problem universality.
- [ ] Formalize the tableau locality lemma in `04-formal-verification/lean/`.
