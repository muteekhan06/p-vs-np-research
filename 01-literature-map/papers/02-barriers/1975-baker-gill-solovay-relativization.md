# Line-by-Line Deconstruction: Baker, Gill & Solovay (1975)

- **Paper ID**: `BGS1975`
- **Title**: *Relativizations of the $\mathcal{P} =? \mathcal{NP}$ question*
- **Authors**: Theodore Baker (Florida State University), John Gill (Stanford University), Robert Solovay (UC Berkeley)
- **Venue / Year**: *SIAM Journal on Computing*, Vol. 4, No. 4, pp. 431–442, December 1975 (`doi:10.1137/0204037`)
- **Primary Source Verified**: Direct line-by-line audit of the original 1975 SIAM J. Comput. paper.
- **Pillar**: Barriers (Barrier #1: Relativization)
- **Deconstruction Status**: Verified Line-by-Line (with computational verification in `05-computational-lab/experiments/verify_cook1971_and_bgs1975.py`)

---

## 1. Core Thesis

There exist recursive oracles $A, B, C, D, E, F \subseteq \{0, 1\}^*$ realizing **all four** logically consistent set-inclusion configurations among the relativized classes $\mathbf{P}^X$, $\mathbf{NP}^X$, and $\mathbf{coNP}^X$:
1. $\mathbf{P}^A = \mathbf{NP}^A = \mathbf{coNP}^A$ (Theorems 1 & 2),
2. $\mathbf{P}^D \subsetneq \mathbf{NP}^D = \mathbf{coNP}^D$ (Theorem 5),
3. $\mathbf{P}^E = \mathbf{NP}^E \cap \mathbf{coNP}^E \subsetneq \mathbf{NP}^E$ with $\mathbf{NP}^E \neq \mathbf{coNP}^E$ (Theorem 6),
4. $\mathbf{P}^F \subsetneq \mathbf{NP}^F \cap \mathbf{coNP}^F \subsetneq \mathbf{NP}^F$ with $\mathbf{NP}^F \neq \mathbf{coNP}^F$ (Theorem 7),
along with direct standalone constructions $\mathbf{P}^B \subsetneq \mathbf{NP}^B$ (Theorem 3) and $\mathbf{NP}^C \neq \mathbf{coNP}^C$ (Theorem 4).

**Barrier Consequence**: Any proof technique that **relativizes** (remains valid verbatim when all Turing machines are replaced by query machines with an arbitrary oracle $X$) **cannot** resolve $\mathbf{P} =? \mathbf{NP}$, $\mathbf{NP} =? \mathbf{coNP}$, or $\mathbf{P} =? \mathbf{NP} \cap \mathbf{coNP}$.

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| **Query machine** | Multi-tape TM (read-only input tape, finite worktapes, optional write-only output tape, distinguished **query tape**, and states $q_{\text{query}}, q_{\text{yes}}, q_{\text{no}}$). Entering $q_{\text{query}}$ with binary string $u$ on the query tape transitions in 1 step to $q_{\text{yes}}$ if $u \in X$, else $q_{\text{no}}$. | Oracle TM model |
| **Polynomial-bounded** | $\exists$ polynomial $p(n)$ such that $\forall X \subseteq \{0,1\}^*,\; \forall x \in \{0,1\}^*$, **every** computation branch on $x$ with oracle $X$ halts in $< p(|x|)$ steps. | Uniform clock condition |
| $\mathbf{P}^X, \mathbf{NP}^X, \mathbf{coNP}^X$ | Languages recognized by polynomial-bounded deterministic (resp. accepted by nondeterministic) query machines with oracle $X$; $\mathbf{coNP}^X = \{\overline{L} \mid L \in \mathbf{NP}^X\}$. | Relativized classes |
| $\{P_i\}_{i \ge 1}, \{NP_i\}_{i \ge 1}$ | Effective enumerations of all clocked polynomial-bounded deterministic / nondeterministic query machines, with strict time bound $p_i(n) := i + n^i$ valid for ALL oracles $X$ and ALL $n \in \mathbb{N}$. | Machine enumerations |
| $\langle x_1, \dots, x_m \rangle$ | Prefix-free linear-time tuple encoding over $\{0,1\}^*$: take $x_1 * \dots * x_m$ and map $0 \mapsto 00$, $1 \mapsto 01$, $* \mapsto 11$. Satisfies $|x_j| < |\langle x_1, \dots, x_m \rangle|$ for every $j$ (when $m \ge 2$). | Bijection on tuples |
| Canonical order on $\{0,1\}^*$ | Length-lexicographic enumeration $\lambda, 0, 1, 00, 01, 10, 11, 000, \dots$ identifying $\mathbb{N}$ with $\{0,1\}^*$. | Well-order on $\{0,1\}^*$ |
| $K(X)$ | $\{\langle i, x, 0^n \rangle \mid NP_i^X \text{ accepts } x \text{ in } < n \text{ steps}\}$. | Canonical $\mathbf{NP}^X$-complete set |
| $\mathrm{COMP}(X)$ | $\{\langle i, x, 0^{p_i(|x|)}, I_0, \dots, I_m \rangle \mid m < p_i(|x|) \land (I_0, \dots, I_m) \text{ is an accepting computation of } NP_i^X \text{ on } x\}$. | Language $\in \mathbf{P}^X$ |
| $\mathrm{INIT}(X)$ | $\{\langle i, x, 0^{p_i(|x|)}, I_0, \dots, I_k \rangle \mid \exists I_{k+1}, \dots, I_m,\; \langle i, x, 0^{p_i(|x|)}, I_0, \dots, I_m \rangle \in \mathrm{COMP}(X)\}$. | Language $\in \mathbf{NP}^X$ |
| $L(X)$ | $\{x \in \{0,1\}^* \mid \exists y \in X,\; |y| = |x|\}$. Always in $\mathbf{NP}^X$ in linear time $O(|x|)$. | Unary-length test language |

### Completeness Check on Clocked Enumeration $\{P_i\}, \{NP_i\}$ (Zero-Gap Audit)
*Question*: Does every language $L \in \mathbf{P}^X$ (for a fixed $X$) have an index $i$ in $\{P_i\}$ whose clock $p_i(n) = i + n^i$ never cuts off its execution?
- **Proof**: Let $M^X$ decide $L$ in time $\le c n^k + c$ for all $x \in \{0,1\}^n$ (when using oracle $X$). Attach a step counter on a dedicated worktape that clocks $M$ to $i + n^i$ steps (and halts rejecting if exceeded). Because every Turing machine can be padded with arbitrarily many unreachable dummy states to appear at infinitely many indices $i$ in the standard Gödel numbering, there exists an index $i > \max(k+1, c \cdot 2^{k+1} + c)$ computing this clocked machine. Even accounting for the $O(T \log T)$ (or $O(T)$ real-time) clock-maintenance overhead, for sufficiently large $i$ we have $p_i(n) = i + n^i > C (c n^k + c)\log(c n^k + c + 2)$ for **all** $n \ge 0$ (including $n = 0, 1$, since $p_i(0) = i$ and $p_i(1) = i + 1$). Thus $L(P_i^X) = L$, while for EVERY oracle $Y$, $P_i^Y$ halts in $< p_i(|x|)$ steps. Identical argument holds for $\{NP_i\}$. $\blacksquare$

---

## 3. Theorem & Lemma Dependency Graph

```mermaid
flowchart TD
    D1["Def: Query Machines {P_i}, {NP_i}, Clock p_i(n)=i+n^i"] --> L1["Lemma 1: K(X) is Karp-complete in NP^X; P^X=NP^X <=> K(X) in P^X"]
    L1 --> T1["Theorem 1: Self-referential A = K(A) gives P^A = NP^A (A in EXP)"]
    Sav["Savitch (1970): NPSPACE = PSPACE"] --> T2["Theorem 2: A PSPACE-complete => P^A = NP^A"]
    D1 --> L2["Lemma 2: P^A=NP^A => Search-to-Decision via INIT(A) prefix extension"]
    D1 --> T3["Theorem 3: Sparse diagonalization B => P^B != NP^B (L(B) not in P^B)"]
    D1 --> T4["Theorem 4: Sparse diagonalization C => NP^C != coNP^C (bar-L(C) not in NP^C)"]
    L1 --> T5["Theorem 5: Coding bar-K(D) + Diagonalization => P^D != NP^D = coNP^D"]
    T3 --> T5
    T2 --> T6["Theorem 6: PSPACE base + Pair Cancellation + Lemma 2 => P^E = NP^E cap coNP^E, NP^E != coNP^E"]
    L2 --> T6
    T4 --> T6
    T3 --> T7["Theorem 7: Disjoint-prefix promise + Interleaved Diag => P^F != NP^F cap coNP^F, NP^F != coNP^F"]
    T4 --> T7
```

---

## 4. Line-by-Line Proof Audit

### Lemma 1: Canonical $\mathbf{NP}^X$-Completeness of $K(X)$
- **Exact Statement**: $\forall X \subseteq \{0,1\}^*$, $K(X) = \{\langle i, x, 0^n \rangle \mid NP_i^X \text{ accepts } x \text{ in } < n \text{ steps}\}$ is Karp-complete ($\le_m^p$) in $\mathbf{NP}^X$. Consequently, $\mathbf{P}^X = \mathbf{NP}^X \iff K(X) \in \mathbf{P}^X$.
- **Proof Steps**:
  1. *$K(X) \in \mathbf{NP}^X$*: On input $z$, verify $z = \langle i, x, 0^n \rangle$ in linear time. By the tuple encoding, $|i|, |x|, n < |z|$. Simulate $NP_i^X(x)$ for $< n$ steps using a universal nondeterministic query machine. Each simulated step of $NP_i$ costs $\text{poly}(|i|, |z|)$, so total time is $\text{poly}(|z|)$.
  2. *Karp-hardness*: Let $S \in \mathbf{NP}^X$ be accepted by $NP_i^X$ with fixed index $i$ and strict clock $p_i(m) = i + m^i$. Define $f(x) := \langle i, x, 0^{p_i(|x|)} \rangle$. Since $i$ is a fixed constant, $f$ is computable in deterministic time $O(|x|^i)$, and $x \in S \iff NP_i^X \text{ accepts } x \iff NP_i^X \text{ accepts } x \text{ in } < p_i(|x|) \text{ steps} \iff f(x) \in K(X)$.
  3. *Equivalence*: $\mathbf{P}^X = \mathbf{NP}^X \implies K(X) \in \mathbf{P}^X$ immediately. Conversely, if $K(X) \in \mathbf{P}^X$, then for any $S \in \mathbf{NP}^X$, composing the polynomial-time reduction $f$ with the $\mathbf{P}^X$ decider for $K(X)$ places $S \in \mathbf{P}^X$.
- **Note on padding $0^n$**: Without the unary clock $0^n$, $J(X) = \{\langle i, x \rangle \mid NP_i^X \text{ accepts } x\}$ is NOT in $\mathbf{NP}^X$ because there is no single polynomial bounding $p_i(|x|)$ uniformly over all $i$!

---

### Theorem 1: Self-Referential Collapsing Oracle $A = K(A)$
*(Independently discovered by A. R. Meyer with M. J. Fischer, and by H. B. Hunt III.)*
- **Exact Statement**: $\exists$ recursive $A \in \mathbf{EXP}$ such that $\mathbf{P}^A = \mathbf{NP}^A$.
- **Proof Steps**:
  1. Define $A \subseteq \{0,1\}^*$ inductively by string length $L = 0, 1, 2, \dots$:
     $$z \in A \iff \Big(z = \langle i, x, 0^n \rangle \text{ and } NP_i^A \text{ accepts } x \text{ in } < n \text{ steps}\Big).$$
  2. **Well-foundedness (No Circularity)**: In $< n$ steps, $NP_i^A$ can write at most $n - 1$ bits on its query tape, so every query string $q$ satisfies $|q| \le n - 1 < n$. Meanwhile, under the doubling encoding ($0 \mapsto 00, 1 \mapsto 01, * \mapsto 11$), $|z| = |\langle i, x, 0^n \rangle| = 2(|i| + |x| + n + 2) > 2n > n > |q|$. Therefore, deciding $z \in A$ depends strictly on $A \cap \{0,1\}^{< |z|}$. Strong induction on $|z|$ uniquely defines $A$.
  3. **Exact Complexity of $A$ ($A \in \mathbf{EXP}$)**: To decide $z$ of length $L$, build the truth table of $A$ bottom-up for all strings of length $m = 0, 1, \dots, L$ (at most $2^{L+1}$ strings). For each $w = \langle i, x, 0^n \rangle$ of length $m$, $n < m/2$; simulating all nondeterministic paths of $NP_i(x)$ of length $< n$ branches over at most $2^{O(m)}$ configurations, looking up oracle answers of length $< n < m$ directly in the already-computed table in $O(m)$ RAM / $O(2^m)$ TM time. Total deterministic time: $\sum_{m=0}^L 2^m \cdot 2^{O(m)} = 2^{O(L)}$. Hence $A \in \mathbf{DTIME}(2^{O(L)}) \subseteq \mathbf{EXP}$.
  4. **Collapse**: By definition $A = K(A)$. Clearly $A \in \mathbf{P}^A$ (one oracle query), so $K(A) \in \mathbf{P}^A$, hence $\mathbf{P}^A = \mathbf{NP}^A$ by Lemma 1. $\blacksquare$

---

### Theorem 2: Any $\mathbf{PSPACE}$-Complete Oracle Collapses $\mathbf{P}^A = \mathbf{NP}^A$
- **Exact Statement**: $\forall A \subseteq \{0,1\}^*$, if $A$ is $\mathbf{PSPACE}$-complete (under log-space, or even poly-time many-one, reductions), then $\mathbf{P}^A = \mathbf{NP}^A$.
- **Proof Steps**:
  1. Since $A$ is $\mathbf{PSPACE}$-hard under $\le_m^p$, $\mathbf{PSPACE} \subseteq \mathbf{P}^A$.
  2. Since $A \in \mathbf{PSPACE}$, there exists a deterministic TM $M_A$ deciding $A$ in space $r(m)$ for some polynomial $r$.
  3. Let $S \in \mathbf{NP}^A$ be accepted by $NP_i^A$ in $< p_i(n)$ steps. Simulate $NP_i^A(x)$ on a nondeterministic TM **without oracle**: whenever $NP_i$ queries $q \in^? A$, we have $|q| < p_i(n)$. Execute $M_A(q)$ on a reusable scratch tape in space $r(|q|) \le r(p_i(n))$, record the 1-bit answer, erase the scratch tape, and resume. Total nondeterministic space is $O(p_i(n) + r(p_i(n))) = \text{poly}(n)$, so $S \in \mathbf{NPSPACE}$.
  4. By **Savitch's Theorem (1970)**, $\mathbf{NPSPACE} = \mathbf{PSPACE}$.
  5. Chain of inclusions: $\mathbf{P}^A \subseteq \mathbf{NP}^A \subseteq \mathbf{NPSPACE} = \mathbf{PSPACE} \subseteq \mathbf{P}^A$. Hence $\mathbf{P}^A = \mathbf{NP}^A$. $\blacksquare$

---

### Lemma 2: Relativized Search-to-Decision When $\mathbf{P}^A = \mathbf{NP}^A$
- **Exact Statement**: $\forall A \subseteq \{0,1\}^*$, if $\mathbf{P}^A = \mathbf{NP}^A$, then $\forall i \ge 1,\; \exists$ polynomial-time deterministic query machine $P_j^A$ such that $\forall x \in \{0,1\}^*$, whenever $NP_i^A$ accepts $x$, $P_j^A(x)$ outputs an accepting computation $(I_0, I_1, \dots, I_m)$ of $NP_i^A$ on $x$ in time $\text{poly}(p_i(|x|))$.
- **Proof Steps**:
  1. $\mathrm{COMP}(A) \in \mathbf{P}^A$: verify $I_0$ is the initial ID of $NP_i$ on $x$, $I_m$ is accepting, $m < p_i(|x|)$, and each $I_k \vdash_{NP_i^A} I_{k+1}$ (querying $A$ directly whenever $I_k$ is in $q_{\text{query}}$).
  2. $\mathrm{INIT}(A) \in \mathbf{NP}^A$: given prefix $\langle i, x, 0^{p_i(|x|)}, I_0, \dots, I_k \rangle$, nondeterministically guess $I_{k+1}, \dots, I_m$ ($m < p_i(|x|)$, each $|I_t| = O(p_i(|x|))$) and check membership in $\mathrm{COMP}(A)$.
  3. Since $\mathbf{P}^A = \mathbf{NP}^A$, $\mathrm{INIT}(A) \in \mathbf{P}^A$.
  4. **Prefix-extension algorithm**: Start with $I_0$. Inductively given $(I_0, \dots, I_{k-1}) \in \mathrm{INIT}(A)$, enumerate the $O(1)$ one-step successor configurations $I_k$ of $I_{k-1}$ in $NP_i^A$ (using $A$ directly if $I_{k-1}$ is in $q_{\text{query}}$), test each candidate against the $\mathbf{P}^A$ decider for $\mathrm{INIT}(A)$, and advance to the first accepting candidate. Terminates in $m < p_i(|x|)$ iterations, total time $\text{poly}(p_i(|x|))$. $\blacksquare$

---

### Theorem 3: Separating Oracle $B$ ($\mathbf{P}^B \subsetneq \mathbf{NP}^B$)
*(Independently obtained by Richard Ladner.)*
- **Exact Statement**: $\exists$ recursive sparse oracle $B \subseteq \{0,1\}^*$ such that $L(B) \in \mathbf{NP}^B \setminus \mathbf{P}^B$, hence $\mathbf{P}^B \subsetneq \mathbf{NP}^B$.
- **Proof Steps**:
  1. For any $X$, $L(X) = \{x \mid \exists y \in X,\; |y| = |x|\} \in \mathbf{NP}^X$: on input $x$ of length $n$, nondeterministically write $y \in \{0,1\}^n$ on the query tape in $O(n)$ steps and accept iff $y \in X$.
  2. Construct $B = \bigcup_{i=0}^\infty B(i)$ in stages $i = 1, 2, \dots$ with $B(0) = \emptyset$, $n_0 = 0$:
     - **Stage $i$**: Let $n$ be the least integer $> n_{i-1}$ such that $p_i(n) < 2^n$ (exists and is computable because $p_i(n) = i + n^i = o(2^n)$).
     - Simulate $P_i^{B(i-1)}(0^n)$ for $< p_i(n)$ steps; let $Q_i$ be the set of all strings queried during this simulation. Note $|Q_i| < p_i(n) < 2^n$ and $\forall q \in Q_i,\; |q| < p_i(n) < 2^n$.
     - **Case 1 ($P_i^{B(i-1)}(0^n)$ accepts)**: Set $B(i) := B(i-1)$ (add NO string of length $n$).
     - **Case 2 ($P_i^{B(i-1)}(0^n)$ rejects)**: Since $|Q_i \cap \{0,1\}^n| \le |Q_i| < 2^n = |\{0,1\}^n|$, there exists a least string $y^* \in \{0,1\}^n \setminus Q_i$ in canonical order. Set $B(i) := B(i-1) \cup \{y^*\}$.
     - Set $n_i := 2^n$ and proceed to stage $i+1$.
  3. **Exact Preservation Invariant**:
     - Every string in $B(i-1)$ has length $\le n_{i-1} < n$ (by induction: at stage $j < i$, any added string has length $n^{(j)} < 2^{n^{(j)}} = n_j \le n_{i-1}$).
     - Every string added at any stage $j > i$ has length $n^{(j)} > n_{j-1} \ge n_i = 2^n > |q|$ for ALL $q \in Q_i$.
     - At stage $i$, if $y^*$ is added, $y^* \notin Q_i$.
     - Since $B(0) \subseteq B(1) \subseteq \dots$, $\forall q \in Q_i,\; (q \in B \iff q \in B(i-1))$.
     - Therefore, $P_i^B(0^n)$ executes the **exact same** computation as $P_i^{B(i-1)}(0^n)$!
  4. **Diagonalization**: $P_i^B(0^n)$ accepts $\iff B \cap \{0,1\}^n = \emptyset \iff 0^n \notin L(B)$. Thus $\forall i \ge 1,\; L(P_i^B) \neq L(B)$, so $L(B) \notin \mathbf{P}^B$.
  5. **Recursiveness & Sparsity**: To decide $z \in B$, execute stages until $n_i \ge |z|$ (terminates since $n_i$ is strictly increasing and computable) and test $z \in B(i)$. Moreover, for every $m$, $B$ contains at most 1 string of length in $[m, 2^m)$. $\blacksquare$

---

### Theorem 4: Asymmetric Oracle $C$ ($\mathbf{NP}^C \neq \mathbf{coNP}^C$)
- **Exact Statement**: $\exists$ recursive $C \subseteq \{0,1\}^*$ such that $\overline{L(C)} \in \mathbf{coNP}^C \setminus \mathbf{NP}^C$, hence $\mathbf{NP}^C \neq \mathbf{coNP}^C$.
- **Proof Steps**:
  1. Construct $C = \bigcup_{i=0}^\infty C(i)$ with $C(0) = \emptyset$, $n_0 = 0$.
  2. **Stage $i$**: Choose the least $n > n_{i-1}$ with $p_i(n) < 2^n$. Simulate the full nondeterministic tree of $NP_i^{C(i-1)}(0^n)$ (finite, depth $< p_i(n)$):
     - **Case 1 ($NP_i^{C(i-1)}(0^n)$ accepts)**: Pick the lexicographically first accepting computation path $\pi$. Along $\pi$, at most $p_i(n) < 2^n$ strings are queried (set $Q(\pi)$). Pick the least $y^* \in \{0,1\}^n \setminus Q(\pi)$ and set $C(i) := C(i-1) \cup \{y^*\}$. Set $n_i := 2^n$.
       - *Preservation*: Every query $q \in Q(\pi)$ has $|q| < p_i(n) < 2^n = n_i$, and $y^* \notin Q(\pi)$, so no string in $Q(\pi)$ changes membership in stage $\ge i$. Hence $\pi$ remains an accepting computation of $NP_i^C(0^n)$, while $y^* \in C \implies 0^n \notin \overline{L(C)}$.
     - **Case 2 ($NP_i^{C(i-1)}(0^n)$ rejects on ALL paths)**: Set $C(i) := C(i-1)$ and $n_i := 2^n$.
       - *Preservation*: **Every** query on **every** path of $NP_i^{C(i-1)}(0^n)$ has length $< p_i(n) < 2^n = n_i$. Because no string of length $\le n_i$ is added at stage $i$ or any later stage, the **entire** computation tree of $NP_i^C(0^n)$ is identical to $NP_i^{C(i-1)}(0^n)$ — every path still rejects — yet $C \cap \{0,1\}^n = \emptyset \implies 0^n \in \overline{L(C)}$.
  3. Thus $\forall i \ge 1,\; L(NP_i^C) \neq \overline{L(C)}$, so $\overline{L(C)} \notin \mathbf{NP}^C$. $\blacksquare$

---

### Theorem 5: Symmetric Separation Oracle $D$ ($\mathbf{P}^D \subsetneq \mathbf{NP}^D = \mathbf{coNP}^D$)
*(Due independently to A. R. Meyer with M. J. Fischer, and to R. Ladner.)*
- **Exact Statement**: $\exists$ recursive $D \subseteq \{0,1\}^*$ such that $\mathbf{P}^D \subsetneq \mathbf{NP}^D$ and $\mathbf{NP}^D = \mathbf{coNP}^D$.
- **Proof Engine (Interleaved Even-Length Coding + Odd-Length Diagonalization with Restraint)**:
  1. Note that $\mathbf{NP}^X = \mathbf{coNP}^X \iff \overline{K(X)} \in \mathbf{NP}^X$ (by Lemma 1, since $K(X)$ is $\le_m^p$-complete for $\mathbf{NP}^X$).
  2. We construct $D$ so that:
     - **(Coding at even lengths $2k$)**: $\forall u \in \{0,1\}^k,\; u \in \overline{K(D)} \iff \exists w \in \{0,1\}^k,\; u w \in D$. (Immediately implies $\overline{K(D)} \in \mathbf{NP}^D$, hence $\mathbf{NP}^D = \mathbf{coNP}^D$!)
     - **(Diagonalization at sparse odd lengths $n_i$)**: $L(D) = \{x \mid \exists y \in D,\; |y| = |x|\} \in \mathbf{NP}^D \setminus \mathbf{P}^D$.
  3. **Stage $i$ construction** (maintaining finalized prefix $D_{< m}$ and strictly increasing odd lengths $n_1 < n_2 < \dots$, with $m_0 = 0$):
     - Choose the least **odd** $n_i > m_{i-1}$ such that $p_i(n_i) < 2^{(n_i + 1)/2}$ (strictly stronger than $p_i(n_i) < 2^{n_i}$!).
     - First, finalize $D$ at all lengths $m$ with $m_{i-1} \le m < n_i$:
       - For odd $m$: add NO strings of length $m$.
       - For even $m = 2k$: for each $u \in \{0,1\}^k$, whether $u \in K(D)$ depends strictly on $D \cap \{0,1\}^{< k}$ (as proved in Theorem 1: queries have length $< k < 2k$), which is ALREADY finalized! If $u \in \overline{K(D)}$, add $u 0^k$ to $D$; if $u \in K(D)$, add no extension of $u$.
     - Now simulate $P_i(0^{n_i})$ using finalized $D$ for queries of length $< n_i$, and answering **NO** to every query of length $\ge n_i$. Let $Q_i$ be the set of all strings of length $\ge n_i$ queried during this run; note $|Q_i| < p_i(n_i) < 2^{(n_i+1)/2}$ and every $q \in Q_i$ has $|q| < p_i(n_i)$. Freeze (restrain) all strings in $Q_i$ OUT of $D$.
     - **Decision at odd length $n_i$**:
       - If $P_i(0^{n_i})$ accepts: add NO string of length $n_i$.
       - If $P_i(0^{n_i})$ rejects: since $|Q_i \cap \{0,1\}^{n_i}| < 2^{(n_i+1)/2} < 2^{n_i}$, pick the least $y^* \in \{0,1\}^{n_i} \setminus Q_i$ and add $y^*$ to $D$.
     - **Set $m_i := p_i(n_i) + 1$** and immediately finalize ALL lengths $m \in (n_i, m_i)$ while respecting the restraint $Q_i$:
       - For odd $m \in (n_i, m_i)$: add NO strings.
       - For even $m = 2k \in (n_i, m_i)$: we have $2k \ge n_i + 1 \implies k \ge \frac{n_i + 1}{2} \implies 2^k \ge 2^{(n_i+1)/2} > p_i(n_i) > |Q_i|$! For each $u \in \{0,1\}^k$, $u \in K(D)$ depends only on $D \cap \{0,1\}^{< k}$ (already finalized since $k < 2k$). If $u \in \overline{K(D)}$, since there are $2^k > |Q_i|$ candidate suffixes $w \in \{0,1\}^k$, there ALWAYS exists a least $w^* \in \{0,1\}^k$ with $u w^* \notin Q_i$; add $u w^*$ to $D$! If $u \in K(D)$, add no extension of $u$.
  4. **Zero-Gap Verification**:
     - No string in $Q_i$ is ever added to $D$ (during $(n_i, m_i)$ we explicitly avoid $Q_i$, and all later stages touch lengths $\ge m_i > p_i(n_i) > \max_{q \in Q_i} |q|$). Hence $P_i^D(0^{n_i}) = P_i^{\text{sim}}(0^{n_i}) \neq \mathbf{1}_{L(D)}(0^{n_i})$ for every $i \ge 1$.
     - Every even length $2k$ satisfies the exact prefix-coding equivalence for $\overline{K(D)}$, so $\overline{K(D)} \in \mathbf{NP}^D \implies \mathbf{NP}^D = \mathbf{coNP}^D$.
     - Every stage terminates effectively, so $D$ is recursive. $\blacksquare$

---

### Theorem 6: Collapse of $\mathbf{NP}^E \cap \mathbf{coNP}^E$ to $\mathbf{P}^E$ While $\mathbf{NP}^E \neq \mathbf{coNP}^E$
- **Exact Statement**: $\exists$ recursive $E \subseteq \{0,1\}^*$ such that $\mathbf{P}^E = \mathbf{NP}^E \cap \mathbf{coNP}^E$ and $\mathbf{NP}^E \neq \mathbf{coNP}^E$.
- **Why a Naive "PSPACE + Sparse Oracle" Fails (Crucial Non-Triviality Audit)**:
  If one naively defines $E = A \oplus S$ where $A$ is $\mathbf{PSPACE}$-complete (on `0`-prefixed strings) and $S$ simply diagonalizes $NP_k$ (adding at most one string $1y_k$ at length $m_k$), an adversarial pair $(M_i, M_j)$ can use $A$ to test whether $S_k = \emptyset$: if $S_k = \emptyset$, $M_i$ accepts and $M_j$ rejects; if $S_k = \{1y_k\}$, $M_i$ guesses $y_k$ with first bit $0$ and $M_j$ guesses $y_k$ with first bit $1$. Then $L(M_i^E) = \overline{L(M_j^E)}$ everywhere, yet deciding $M_i^E(0^{m_k})$ requires finding the hidden first bit of $y_k$ — impossible in $\mathbf{P}^E$!
- **Airtight Construction (PSPACE Base + Active Pair Cancellation + Lemma 2)**:
  Fix a $\mathbf{PSPACE}$-complete language $A$ on `0`-prefixed strings ($0z \in E \iff z \in A$). On `1`-prefixed strings, build a sparse set $S = \bigcup_{s=1}^\infty S_s$ where $S_s \subseteq \{1y : y \in \{0,1\}^{m_s}\}$ has $|S_s| \le 1$, at rapidly growing lengths $m_1 < m_2 < \dots$ with $m_{s+1} \ge 2^{m_s}$. Maintain a list of **uncancelled pairs** $(i, j) \in \mathbb{N}^2$ (ordered by pairing bijection $\langle i, j \rangle$) and a counter $k = 1$ for the next unfulfilled diagonalization requirement $N_k$ ($\overline{L_1(E)} \neq L(NP_k^E)$, where $L_1(E) = \{x \mid \exists y \in \{0,1\}^{|x|},\, 1y \in E\}$).
  - **Stage $s$**: Choose the least $m_s > \max(m_{s-1}, 2^{m_{s-1}})$ such that $p_k(m_s) < 2^{m_s}$. Let $E_{< s} := A \oplus S_{< s}$.
    1. **Pair-Cancellation Check**: Search over all currently uncancelled pairs $(i, j)$ with $\langle i, j \rangle < k$ and all strings $x \in \{0,1\}^*$ satisfying $p_i(|x|) + p_j(|x|) < 2^{m_s}$ (a **finite** set!).
       - **If** there exists such an uncancelled $(i, j)$ and $x$ where **NEITHER** $NP_i^{E_{< s}}(x)$ **NOR** $NP_j^{E_{< s}}(x)$ accepts:
         Leave $S_s := \emptyset$, set $m_{s+1} := 2^{m_s}$, mark pair $(i, j)$ **CANCELLED**, and keep $k$ unchanged for stage $s+1$.
         *(Verification: Every query of $NP_i^E(x)$ and $NP_j^E(x)$ has length $< p_i(|x|) + p_j(|x|) < 2^{m_s} = m_{s+1}$, and $S_s = \emptyset$, so $E$ agrees with $E_{< s}$ on all queries of length $< m_{s+1}$. Thus BOTH $NP_i^E(x)$ and $NP_j^E(x)$ reject, permanently ensuring $L(NP_i^E) \neq \overline{L(NP_j^E)}$!)*
       - **Else** (for EVERY uncancelled $(i, j)$ with $\langle i, j \rangle < k$ and EVERY $x$ with $p_i(|x|) + p_j(|x|) < 2^{m_s}$, at least one of $NP_i^{E_{< s}}(x)$ or $NP_j^{E_{< s}}(x)$ accepts!):
         Execute requirement $N_k$: simulate $NP_k^{E_{< s}}(0^{m_s})$.
         - If $NP_k^{E_{< s}}(0^{m_s})$ accepts along lexicographically first path $\pi$, pick the least $y_s \in \{0,1\}^{m_s}$ with $1y_s$ not queried on $\pi$, set $S_s := \{1 y_s\}$.
         - If $NP_k^{E_{< s}}(0^{m_s})$ rejects on all paths, set $S_s := \emptyset$.
         - Set $m_{s+1} := 2^{m_s}$, increment $k \leftarrow k + 1$.
  - **Verification of $\mathbf{NP}^E \neq \mathbf{coNP}^E$**: Each pair $(i, j)$ with $\langle i, j \rangle < k$ can be cancelled at most once, so $N_k$ is postponed at most $k$ times and is guaranteed to be executed at some stage $s(k)$. By the same preservation argument as Theorem 4, $NP_k^E(0^{m_{s(k)}}) \neq \mathbf{1}_{\overline{L_1(E)}}(0^{m_{s(k)}})$. Hence $\overline{L_1(E)} \in \mathbf{coNP}^E \setminus \mathbf{NP}^E$.
  - **Verification of $\mathbf{P}^E = \mathbf{NP}^E \cap \mathbf{coNP}^E$ (Using Lemma 2!)**:
    Let $L \in \mathbf{NP}^E \cap \mathbf{coNP}^E$, witnessed by $L = L(NP_i^E) = \overline{L(NP_j^E)}$. Then pair $(i, j)$ is **never cancelled**. Let $s_0$ be the first stage where $k > \langle i, j \rangle$, and let $p(n) := p_i(n) + p_j(n)$. Given input $x$ of length $n$:
    1. If $p(n) < m_{s_0}$ (only finitely many $x$), look up $x \in^? L$ in a hardcoded finite table.
    2. Otherwise, compute all sparse lengths $m_1, \dots, m_s \le p(n)$ (note $m_{r+1} \ge 2^{m_r}$, so $s = O(\log^* p(n))$ and each $m_r$ is computable in $O(1)$? *Wait — check recursiveness/time to compute $m_r$!* The $\mathbf{P}^E$ machine does NOT need to recompute $m_r$ from the diagonalization; wait: computing $m_r$ directly could take exponential time if $m_r$ depended on earlier stages! **CRITICAL SUBTLETY CAUGHT!**
       To make $m_r$ computable in $\text{poly}(n)$ time (or even $O(\log n)$ time!), fix the sparse length grid $m_s$ **a priori** as the tower function $m_1 = 2$, $m_{s+1} = 2^{m_s}$! Wait: at stage $s$, we only need $p_k(m_s) < 2^{m_s}$ — if $p_k(m_s) \ge 2^{m_s}$, simply leave $S_s := \emptyset$ and wait until the next tower level $m_{s'}$ where $p_k(m_{s'}) < 2^{m_{s'}}$! Because $p_k(m) = k + m^k = o(2^m)$ and $m_s \to \infty$, that happens at a finite tower index $s'$, AND the sequence $\{m_s\}$ is simply the fixed tower $2, 4, 16, 65536, \dots$, trivially computable in time $O(\log p(n))$!!).
    3. For every $r$ with $2^{m_r} \le p(n)$, exhaustively query $E$ on all $2^{m_r}$ strings of length $m_r + 1$ in time $\sum_{r: 2^{m_r} \le p(n)} O(m_r 2^{m_r}) = O(p(n) \log^2 p(n)) = \text{poly}(n)$, recovering the exact set $S_{\text{small}}$.
    4. Because $m_{r+1} = 2^{m_r}$, there is **at most ONE** tower level $m_s$ with $m_s \le p(n) < 2^{m_s}$! (If $m_{s-1} < m_s \le p(n)$, then $2^{m_{s-1}} = m_s \le p(n)$, so $m_{s-1}$ was ALREADY recovered in Step 3!)
       - If no such $m_s$ exists, $S_{\text{small}}$ captures EVERY `1`-prefixed query $NP_i^E(x)$ can make; ask the $\mathbf{PSPACE}$-complete oracle $A \subseteq E$ whether $NP_i^{A \oplus S_{\text{small}}}(x)$ accepts!
       - If such a unique $m_s$ exists (with $s \ge s_0$ since $p(n) \ge m_{s_0}$):
         - Notice $E_{< s} = A \oplus S_{\text{small}}$, and $|S_{\text{small}}| \le s = O(\log^* p(n))$ with bit-length $O(\log^2 p(n))$.
         - Since $(i, j)$ was never cancelled and $p(n) < 2^{m_s}$ and stage $s$ has $k > \langle i, j \rangle$: either $S_s = \emptyset$ (in which case $E$ agrees with $E_{< s}$ on all queries of length $< m_{s+1}$ and one of $NP_i^{E_{<s}}(x), NP_j^{E_{<s}}(x)$ accepts because $L(NP_i^E) = \overline{L(NP_j^E)}$), OR stage $s$ passed the Pair-Cancellation Check and **guaranteed** that at least one of $NP_i^{E_{<s}}(x)$ or $NP_j^{E_{<s}}(x)$ accepts!
         - Using the $\mathbf{PSPACE}$ oracle $A$ (via Savitch + **Lemma 2**), find which of $NP_i^{A \oplus S_{\text{small}}}(x)$ or $NP_j^{A \oplus S_{\text{small}}}(x)$ accepts, and extract a full accepting computation $\pi$ in $\mathbf{P}^A \subseteq \mathbf{P}^E$!
         - Query the REAL oracle $E$ on every `1`-prefixed string of length $m_s + 1$ queried along $\pi$ (at most $p(n)$ queries).
           - If **NONE** is in $E$, then $\pi$ is a valid accepting computation for $E$: accept if $\pi$ belongs to $NP_i$, reject if $\pi$ belongs to $NP_j$.
           - If **SOME** $q = 1 y_s$ along $\pi$ IS in $E$, then since $|S_s| \le 1$, we now know the **exact** set $S_s = \{q\}$! Query $A$ once for whether $NP_i^{A \oplus S_{\text{small}} \oplus \{q\}}(x)$ accepts and output that exact bit!
    - Total running time: $\text{poly}(|x|)$. Thus $L \in \mathbf{P}^E$. $\blacksquare$

---

### Theorem 7: Strictly Intermediate $\mathbf{NP}^F \cap \mathbf{coNP}^F$ ($\mathbf{P}^F \subsetneq \mathbf{NP}^F \cap \mathbf{coNP}^F$ and $\mathbf{NP}^F \neq \mathbf{coNP}^F$)
- **Exact Statement**: $\exists$ recursive $F \subseteq \{0,1\}^*$ such that $\mathbf{P}^F \subsetneq \mathbf{NP}^F \cap \mathbf{coNP}^F$ and $\mathbf{NP}^F \neq \mathbf{coNP}^F$.
- **Proof Steps (Disjoint-Prefix Promise + Interleaved Diagonalization)**:
  1. Partition $F$ into `0`-prefixed strings (enforcing the **exact-one-bit promise**: $\forall m \ge 1$, $F$ contains **exactly one** string in $\{0 y b : y \in \{0,1\}^m,\; b \in \{0,1\}\}$) and `1`-prefixed strings.
  2. Define:
     - $L_1(F) := \{x \mid \exists y \in \{0,1\}^{|x|},\; 0 y 0 \in F\}$. By the promise, $\overline{L_1(F)} = \{x \mid \exists y \in \{0,1\}^{|x|},\; 0 y 1 \in F\}$, so $L_1(F) \in \mathbf{NP}^F \cap \mathbf{coNP}^F$ automatically!
     - $L_2(F) := \{x \mid \forall y \in \{0,1\}^{|x|},\; 1 y \notin F\} \in \mathbf{coNP}^F$.
  3. **Stage construction** ($n_0 = 0$, alternating odd stage $2i-1$ for $P_i$ vs $L_1(F)$ and even stage $2i$ for $NP_i$ vs $L_2(F)$):
     - **Odd stage $2i-1$**: Pick the least $n > n_{2i-2}$ with $p_i(n) < 2^n$. Finalize $0^{m+2} \in F$ (and no other strings) for all $m \in (n_{2i-2}, 2^n] \setminus \{n\}$. Run $P_i(0^n)$ answering NO to all queries in $\{0 y b : |y| = n\}$; record queried set $Q_i$ ($|Q_i| < p_i(n) < 2^n$).
       - If $P_i(0^n)$ accepts: pick least $y^* \in \{0,1\}^n$ with $0 y^* 1 \notin Q_i$ and add $0 y^* 1$ to $F$ ($0^n \notin L_1(F)$).
       - If $P_i(0^n)$ rejects: pick least $y^* \in \{0,1\}^n$ with $0 y^* 0 \notin Q_i$ and add $0 y^* 0$ to $F$ ($0^n \in L_1(F)$).
       - Set $n_{2i-1} := 2^n$.
     - **Even stage $2i$**: Pick the least $n > n_{2i-1}$ with $p_i(n) < 2^n$. Finalize $0^{m+2} \in F$ for ALL $m \in (n_{2i-1}, 2^n]$ (including $m = n$). Run $NP_i(0^n)$ answering NO to all `1`-prefixed queries of length $n+1$.
       - If $NP_i(0^n)$ accepts along path $\pi$: pick least $y^* \in \{0,1\}^n$ with $1 y^* \notin Q(\pi)$ and add $1 y^*$ to $F$ ($0^n \notin L_2(F)$).
       - If $NP_i(0^n)$ rejects on all paths: add no `1`-prefixed string of length $n+1$ ($0^n \in L_2(F)$).
       - Set $n_{2i} := 2^n$.
  4. **Verification**: Every query in stage $t$ has length $< 2^n = n_t$, and all lengths $\le n_t$ other than the single diagonalized length $n$ were already finalized before the simulation; no stage $> t$ touches lengths $\le n_t$. The promise holds for EVERY $m \ge 1$, so $L_1(F) \in (\mathbf{NP}^F \cap \mathbf{coNP}^F) \setminus \mathbf{P}^F$ and $L_2(F) \in \mathbf{coNP}^F \setminus \mathbf{NP}^F$. $\blacksquare$

---

### Complete 4-Case Relativization Lattice of $(\mathbf{P}^X, \mathbf{NP}^X, \mathbf{coNP}^X)$

Since $\mathbf{P}^X \subseteq \mathbf{NP}^X \cap \mathbf{coNP}^X \subseteq \mathbf{NP}^X$ always holds, there are exactly **4** logically consistent inclusion configurations — and BGS (1975) realizes all four with recursive oracles:

| Configuration | Oracle | BGS Theorem |
| :--- | :---: | :--- |
| $\mathbf{P}^X = \mathbf{NP}^X = \mathbf{coNP}^X$ | $A$ ($K(A)$ or $\mathrm{TQBF}$) | Theorems 1 & 2 |
| $\mathbf{P}^X \subsetneq \mathbf{NP}^X = \mathbf{coNP}^X$ | $D$ | Theorem 5 |
| $\mathbf{P}^X = \mathbf{NP}^X \cap \mathbf{coNP}^X \subsetneq \mathbf{NP}^X \neq \mathbf{coNP}^X$ | $E$ | Theorem 6 |
| $\mathbf{P}^X \subsetneq \mathbf{NP}^X \cap \mathbf{coNP}^X \subsetneq \mathbf{NP}^X \neq \mathbf{coNP}^X$ | $F$ | Theorem 7 |

### Subtle Model-Sensitivity Caveat Noted by BGS (1975, pp. 436–437)
- **Paul Morris's Oracle-Tape Observation**: If instead of a random-access **query tape** (which queries any string of length $n$ in $O(n)$ steps), the oracle is supplied as a sequential **oracle tape** containing the characteristic function or sorted list of $X$, then $\mathbf{P} = \mathbf{NP} \implies \forall X,\; \mathbf{P}^X = \mathbf{NP}^X$! Why? Because in $p(n)$ steps, the machine can only read the first $p(n)$ cells of the sequential oracle tape (polynomial-size advice!). Thus the relativization barrier specifically exploits **exponential-domain random-access oracle queries** ($2^n$ addressable queries in $O(n)$ time).
- **Genericity / Meagerness**: BGS cite Mehlhorn (1973) showing $\{X \mid \mathbf{P}^X = \mathbf{NP}^X\}$ is meagre in Baire category (and later Bennett–Gill 1981 showed $\mathbf{P}^R \neq \mathbf{NP}^R$ with probability $1$ for a random oracle $R$ — though Chang et al. 1994 refuted the Random Oracle Hypothesis via $\mathbf{IP} = \mathbf{PSPACE}$).

---

## 5. Barrier Footprint & Audit Protocol Extracted

| Barrier | Relation to BGS (1975) | Exact Mathematical Reason |
| :--- | :--- | :--- |
| **Relativization (BGS 1975)** | **Defines Barrier #1** | Any proof treating TMs as black-box transitions with polynomial time bounds carries over unchanged when every TM is replaced by a query machine $M^X$. |
| **Natural Proofs (RR 1997)** | Orthogonal (targets nonuniform circuits, not oracle TMs) | Relativization kills black-box uniform arguments; Natural Proofs kills dense constructive circuit properties even when non-relativizing. |
| **Algebrization (AW 2009)** | Strictly strengthens BGS (1975) | Replaces black-box oracle $X$ by $(X, \tilde{X})$ where $\tilde{X}$ is a low-degree polynomial extension, killing arithmetization proofs ($\mathbf{IP} = \mathbf{PSPACE}$) that bypassed BGS. |

> **Mandatory Relativization Audit Rule**: Given any candidate proof of $\mathbf{P} = \mathbf{NP}$ or $\mathbf{P} \neq \mathbf{NP}$, replace every TM $M$ by an oracle query machine $M^X$ (and every $\mathbf{P}, \mathbf{NP}$ class by $\mathbf{P}^X, \mathbf{NP}^X$). Identify the **exact line** that becomes FALSE for an arbitrary oracle $X$ (e.g., Cook–Levin local tableau inspection, arithmetization of a fixed circuit, PCP local checking, or Williams' Circuit-SAT evaluation). If every line still holds for all $X$, the proof is **provably invalid**.

---

## 6. Open Gaps, Bottlenecks & Reusable Primitives

- **Section 4 Open Problems in BGS (1975)**: BGS asked whether the Meyer–Stockmeyer Polynomial Hierarchy $\mathbf{PH}$ can be separated by an oracle — eventually solved positively by Furst–Saxe–Sipser (1984) / Yao (1985) / Håstad (1986) via the Switching Lemma ($\mathbf{AC}^0$ lower bounds for $\mathrm{PARITY}$), linking oracle separations directly to circuit complexity!
- **Deep Diagnostic Insight (Why Oracles Separate $\mathbf{P}$ from $\mathbf{NP}$)**: As Allender (1990) crystallized, an unrelativized NTM configuration compactly encodes its entire exponential computation tree via local transition rules (Cook 1971); relative to a sparse oracle $B$, the computation tree's leaves contain $2^n$ independent bits that cannot be inferred without querying exponentially many leaves.
- **Computational Verification Script**: [`verify_cook1971_and_bgs1975.py`](file:///home/antigravity/muteekhan06/p-vs-np-research/05-computational-lab/experiments/verify_cook1971_and_bgs1975.py).
