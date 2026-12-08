# Formal Problem Statement: $\mathbf{P}$ vs $\mathbf{NP}$

> Reference: Stephen Cook, *The P versus NP Problem*, Official Problem Description for the Clay Mathematics Institute Millennium Prize Problems (2000).

---

## 1. Computational Model

Let $\Sigma = \{0, 1\}$ be a finite alphabet, and $\Sigma^*$ the set of all finite binary strings. For $x \in \Sigma^*$, let $|x| \in \mathbb{N}$ denote its length. A **language** (or decision problem) is a subset $L \subseteq \Sigma^*$.

A **deterministic multi-tape Turing machine** $M$ computes a language $L(M) \subseteq \Sigma^*$ if for every $x \in \Sigma^*$, $M$ halts on input $x$ in an accepting state iff $x \in L$. Let $T_M(x)$ be the number of steps $M$ executes on input $x$. $M$ runs in **time $t(n)$** if for every $n \in \mathbb{N}$ and every $x \in \Sigma^n$, $T_M(x) \le t(n)$.

---

## 2. Exact Definitions of $\mathbf{P}$ and $\mathbf{NP}$

### Class $\mathbf{P}$ (Deterministic Polynomial Time)
$$\mathbf{P} = \bigcup_{k \ge 1} \mathbf{DTIME}(n^k)$$
Formally, $L \in \mathbf{P}$ iff there exists a deterministic Turing machine $M$ and a constant $k \in \mathbb{N}$ such that:
1. $L = L(M)$, and
2. $\forall x \in \Sigma^*,\; T_M(x) \le |x|^k + k$.

### Class $\mathbf{NP}$ (Nondeterministic Polynomial Time — Verifier Definition)
$L \in \mathbf{NP}$ iff there exists a polynomial $p(n)$ and a deterministic polynomial-time Turing machine $V$ (the **verifier**) such that for all $x \in \Sigma^*$:
$$x \in L \iff \exists y \in \Sigma^{\le p(|x|)},\; V(x, y) = 1.$$
Equivalently, $\mathbf{NP} = \bigcup_{k \ge 1} \mathbf{NTIME}(n^k)$, where $M$ is a nondeterministic Turing machine.

---

## 3. Polynomial-Time Reductions & $\mathbf{NP}$-Completeness

A language $A \subseteq \Sigma^*$ is **polynomial-time many-one (Karp) reducible** to $B \subseteq \Sigma^*$, written $A \le_p B$, iff there exists a polynomial-time computable function $f : \Sigma^* \to \Sigma^*$ such that:
$$\forall x \in \Sigma^*,\quad x \in A \iff f(x) \in B.$$

A language $L$ is:
- **$\mathbf{NP}$-hard** if $\forall A \in \mathbf{NP},\; A \le_p L$.
- **$\mathbf{NP}$-complete** if $L \in \mathbf{NP}$ and $L$ is $\mathbf{NP}$-hard.

### Cook-Levin Theorem (Cook 1971; Levin 1973)
$\mathrm{SAT}$ (and $\mathrm{3\text{-}SAT}$) is $\mathbf{NP}$-complete. Consequently:
$$\mathbf{P} = \mathbf{NP} \iff \mathrm{SAT} \in \mathbf{P} \iff \mathrm{3\text{-}SAT} \in \mathbf{P}.$$

---

## 4. The Millennium Prize Question

Determine, with a rigorous mathematical proof, whether:
$$\mathbf{P} = \mathbf{NP} \qquad \text{or} \qquad \mathbf{P} \neq \mathbf{NP}.$$

### Subtlety: Independence from Weak Formal Systems?
- It is logically conceivable (though widely believed unlikely for ZFC) that $\mathbf{P} \neq \mathbf{NP}$ is independent of $\mathrm{PA}$ or $\mathrm{ZFC}$, or unprovable in bounded arithmetic theories like $S_2^1$ or $\mathrm{PV}_1$.
- Any proof in $\mathrm{ZFC}$ settles the Millennium Prize Problem.

---

## 5. What Counts as a Proof?

| Outcome | Required Proof Object |
| :--- | :--- |
| **$\mathbf{P} = \mathbf{NP}$** | Exhibit an explicit deterministic algorithm $A$ deciding $\mathrm{SAT}$ (or any $\mathbf{NP}$-complete problem), prove total correctness ($\forall \phi,\; A(\phi) = 1 \iff \phi \in \mathrm{SAT}$), and prove a worst-case polynomial upper bound $\exists c, k,\; \forall \phi,\; T_A(\phi) \le c|\phi|^k + c$. |
| **$\mathbf{P} \neq \mathbf{NP}$** | Exhibit a language $L \in \mathbf{NP}$ (e.g., $\mathrm{SAT}$, $\mathrm{CLIQUE}$, etc.) and prove that for **every** deterministic TM $M$ and **every** polynomial $p(n)$, there exists an input $x \in \Sigma^*$ such that either $M(x) \neq \mathbf{1}_L(x)$ or $T_M(x) > p(|x|)$. |
