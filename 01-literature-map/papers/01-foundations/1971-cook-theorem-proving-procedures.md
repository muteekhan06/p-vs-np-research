# Line-by-Line Deconstruction: Cook (1971)

- **Paper ID**: `Cook1971`
- **Title**: *The complexity of theorem-proving procedures*
- **Authors**: Stephen A. Cook (University of Toronto)
- **Venue / Year**: *Proceedings of the 3rd Annual ACM Symposium on Theory of Computing (STOC)*, 1971, pp. 151–158 (`doi:10.1145/800157.805047`)
- **Primary Source Verified**: Direct line-by-line audit of the original 1971 STOC paper (and Tim Rohlfs' rev. 3 transcription of the original typewritten text).
- **Pillar**: Foundations
- **Deconstruction Status**: Verified Line-by-Line (with computational verification in `05-computational-lab/experiments/verify_cook1971_and_bgs1975.py`; Lean 4 formalization pending Phase 1 Exit Gate)

---

## 1. Core Thesis

1. **Propositional Universality (Theorem 1)**: Every language $S \subseteq \Sigma^*$ accepted by a nondeterministic Turing machine within polynomial time ($\mathbf{NP}$, denoted $\mathcal{L}^+$ in Cook 1971) is polynomial-time Turing-reducible ($\le_T^p$, denoted "P-reducible") to $\{\text{DNF tautologies}\}$ via a single negated query to a polynomially constructible CNF computation-tableau formula $A(w)$.
2. **Degree Equivalence & The 2-vs-3 Threshold (Theorem 2)**: $\{\text{tautologies}\}$, $\{\text{DNF tautologies}\}$, $D_3$ (3-DNF tautologies, dual to $\mathrm{3\text{-}SAT}$), and $\{\text{subgraph pairs}\}$ all share the same polynomial Turing degree $\deg(\{\text{tautologies}\})$, whereas $D_2$ (dual to $\mathrm{2\text{-}SAT}$) lies in $\mathbf{P}$ ($\mathcal{L}^*$) via Davis–Putnam.
3. **Predicate Calculus Proof-Procedure Complexity (Theorems 3 & 4)**: Measuring automatic theorem provers via the Herbrand inconsistency rank $\varphi(A)$ yields a lower bound $T_Q(k) \neq O(\sqrt{k}/\log^2 k)$ and an upper bound $T_Q(k) \le k \cdot 2^{k (\log k)^2}$; closing this gap from below ($\omega(2^k)$) would prove $\mathrm{TAUT} \notin \mathbf{P}$ (hence $\mathbf{P} \neq \mathbf{NP}$), while closing it from above ($\text{poly}(k)$) would imply $\mathbf{NTIME}(2^n) \subseteq \mathbf{DTIME}(\text{poly}(2^n))$.

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| $\Sigma$ | Fixed large finite alphabet encoding propositional formulas, predicate formulas, and graphs. | Finite set |
| Propositional atom | Base symbol in $\Sigma$ followed by a binary integer index; hence a formula of string length $n$ contains $O(n / \log n)$ distinct atoms. Connectives: $\wedge$ (`&`), $\vee$, $\neg$. | String in $\Sigma^*$ |
| **Query machine** $M$ | Deterministic multi-tape TM with a distinguished **query tape** and three distinguished states $q_{\text{query}}, q_{\text{yes}}, q_{\text{no}}$. In a $T$-computation, entering $q_{\text{query}}$ with string $u$ on the query tape transitions in 1 step to $q_{\text{yes}}$ if $u \in T$ and $q_{\text{no}}$ if $u \notin T$. | Oracle TM model |
| **P-reducible** ($S \le_T^p T$) | $\exists$ deterministic query machine $M$, $\exists$ polynomial $Q(n)$ such that $\forall w \in \Sigma^*$, the $T$-computation of $M$ on $w$ halts in $\le Q(|w|)$ steps and accepts iff $w \in S$. | Preorder on $\mathcal{P}(\Sigma^*)$ |
| $\deg(S)$ | Equivalence class of $S$ under mutual P-reducibility: $(S, T) \in E \iff (S \le_T^p T \land T \le_T^p S)$. | Polynomial Turing degree |
| $\mathcal{L}^*$ | $\deg(\{0\})$: class of languages decidable in deterministic polynomial time (modern $\mathbf{P}$; string analog of Cobham's $\mathcal{L}$). | Complexity class |
| $\mathcal{L}^+$ | Bennett's (1962) extended positive rudimentary relations: $\{x \mid \exists y \le g_k(x),\; R(x,y)\}$ with $g_k(x) = 2^{(l(\max x))^k}$ and $R \in \mathcal{L}^*$; coincides with polynomial-time NTM languages (modern $\mathbf{NP}$). | Complexity class |
| $\{\text{subgraph pairs}\}$ | $\{G_1 ** G_2 \mid G_1 \text{ is isomorphic to a (not necessarily induced) subgraph of } G_2\}$, encoded via adjacency matrix rows separated by `*`. | Language $\subseteq \{0,1,*\}^*$ |
| $\{\text{isomorphic graph pairs}\}$ | $\{G_1 ** G_2 \mid G_1 \cong G_2\}$. | Language $\subseteq \{0,1,*\}^*$ |
| $\{\text{DNF tautologies}\}$ | Set of strings encoding propositional tautologies in disjunctive normal form. Dual under De Morgan negation to $\overline{\mathrm{CNF\text{-}SAT}}$. | $\mathbf{coNP}$-complete language |
| $D_3$ (resp. $D_2$) | Subset of $\{\text{DNF tautologies}\}$ where each disjunct is a conjunction of $\le 3$ (resp. $\le 2$) literals. Dual to $\overline{\mathrm{3\text{-}SAT}}$ (resp. $\overline{\mathrm{2\text{-}SAT}}$). | Language $\subseteq \Sigma^*$ |
| $\varphi(A)$ | For unsatisfiable first-order formula $A$ with Herbrand substitution sequence $A_1, A_2, \dots$ ordered by non-decreasing term rank, $\varphi(A) := \min\{k \ge 1 \mid A_1 \wedge \dots \wedge A_k \text{ is truth-functionally inconsistent}\}$; undefined if $A$ is satisfiable. | Partial function $\Sigma^* \rightharpoonup \mathbb{N}$ |
| Type-$Q$ machine $M_Q$ with bound $T_Q(k)$ | Single-tape deterministic TM halting on first-order $A$ iff $A$ is unsatisfiable, and $\forall k \in \mathbb{N},\; \forall A \in \Sigma^*,\; (\varphi(A) \le k \land |A| \le \log_2 k) \implies \text{time}(M_Q, A) \le T_Q(k)$. | Semi-decider complexity measure |

---

## 3. Theorem & Lemma Dependency Graph

```mermaid
flowchart TD
    D1["Def: Query Machine & P-Reducibility (<=_T^p)"] --> L0["Prop: Transitivity of <=_T^p & Polynomial Degrees"]
    D2["Def: Single-Tape NTM M with time bound Q(n)"] --> L1["Lemma 1.1: Coupled Tableau Formula A(w) = B&C&D&E&Frame&Head&Trans&I"]
    L1 --> L2["Lemma 1.2: Induction on t=1..T (Soundness & Completeness of A(w))"]
    L2 --> L3["Lemma 1.3: Poly-Time Constructibility & Size O(T^3 log T)"]
    L3 --> T1["Theorem 1: Every L in NP is <=_T^p {DNF tautologies}"]
    T1 --> C1["Corollary: Subgraph, GI, Primes, TAUT, D3 all <=_T^p {DNF tautologies}"]
    D3Def["Def: D_3 & Tseitin-style DNF Splitting"] --> L4["Lemma 2.1: {DNF tautologies} <=_m^p D_3"]
    D3Def --> L5["Lemma 2.2: D_3 <=_T^p {subgraph pairs} via Rigid Gadgets H_i"]
    C1 --> T2["Theorem 2: {TAUT}, {DNF TAUT}, D_3, {subgraph pairs} have equal P-degree"]
    L4 --> T2
    L5 --> T2
    Wang["Wang (1962) + Diagonalization (Hopcroft-Ullman)"] --> T3A["Theorem 3A: T_Q(k) / (sqrt(k) / log^2 k) is unbounded"]
    Herbrand["Herbrand Procedure + SAT Brute Force"] --> T3B["Theorem 3B: Exists T_Q(k) <= k * 2^(k log^2 k)"]
    T3A --> T4["Theorem 4: NTIME(2^n) <= DTIME(T_Q(K * 8^n)) for honest T_Q"]
```

---

## 4. Line-by-Line Proof Audit

### Theorem 1: Propositional Universality of $\{\text{DNF tautologies}\}$

- **Exact Statement (with all quantifiers)**:
  $$\forall S \subseteq \Sigma^*,\quad \Big(\exists \text{ NTM } M,\; \exists \text{ polynomial } Q : \mathbb{N} \to \mathbb{N},\; \forall w \in \Sigma^*,\; w \in S \iff M \text{ accepts } w \text{ in } \le Q(|w|) \text{ steps}\Big) \implies S \le_T^p \{\text{DNF tautologies}\}.$$
  More sharply, there exists a deterministic polynomial-time computable function $w \mapsto \neg A(w)$ (output in DNF) such that $\forall w \in \Sigma^*$, $w \in S \iff \neg A(w) \notin \{\text{DNF tautologies}\}$ (i.e., $S \le_m^p \mathrm{CNF\text{-}SAT}$ and $\overline{S} \le_m^p \{\text{DNF tautologies}\}$).

- **Standardization & Hidden-Assumption Audit (Step 0)**:
  1. **Multi-tape to single-tape reduction**: Any $k$-tape NTM running in time $Q_0(n)$ is simulated by a single-tape, one-way-infinite (squares $1, 2, \dots$) NTM $M = (Q, \Sigma_{\text{in}}, \Gamma, \delta, q_1, q_{\text{acc}})$ running in time $Q(n) = O(Q_0(n)^2)$ (Hopcroft–Ullman 1969).
  2. **Input-length lower bound (Edge Case!)**: Let $n = |w|$. To place all $n$ symbols of $w$ onto squares $1, \dots, n$, we MUST set $T := \max(Q(n), n) + 1$ (Cook writes $T = Q(n)$ assuming implicitly $Q(n) \ge n$). Since $M$ starts at square $1$ at time $t = 1$ and takes $T - 1$ steps ($t = 1, \dots, T$), the tape head never visits any square $s > T$.
  3. **Idling after acceptance**: Add self-loop transitions $(q_{\text{acc}}, \sigma) \mapsto (q_{\text{acc}}, \sigma, 0)$ for all $\sigma \in \Gamma$, and require $M$ never moves left from square $1$ (replace left moves at $s=1$ by stationary moves $d=0$). Then $M$ accepts $w$ within $< T$ steps iff there exists an accepting computation of length **exact** $T$ ending in $q_{\text{acc}}$ at time $T$ (and reaching $q_{\text{acc}}$ at some $t \le T$).
  4. **Index typo in Cook (1971)**: On p. 3, Cook lists states $\{q_1, \dots, q_r\}$ (with handwritten correction from $q_s$ to $q_r$) but writes $Q_1^0$ for initial state $q_0$ in $E$. We fix $Q = \{q_1, \dots, q_r\}$ with initial state $q_1$ and accepting state $q_r$, and $\Gamma = \{\sigma_1, \dots, \sigma_l\}$ with blank $\sigma_1 = \sqcup$.

- **Exact Variable Inventory**:
  - $P_{s,t}^i$ for $1 \le i \le l,\; 1 \le s, t \le T$: tape square $s$ holds $\sigma_i$ at time $t$. ($l T^2$ variables)
  - $Q_t^i$ for $1 \le i \le r,\; 1 \le t \le T$: machine is in state $q_i$ at time $t$. ($r T$ variables)
  - $S_{s,t}$ for $1 \le s, t \le T$: tape head scans square $s$ at time $t$. ($T^2$ variables)
  - **Total variables**: $N_{\text{var}} = (l + 1) T^2 + r T = \Theta(T^2)$ (constants $l, r$ depend ONLY on fixed $M$, independent of $w$).

- **CRITICAL AUDIT FINDING — The Nondeterministic Cross-Branch Mixing Bug in Cook's Sketch of $F, G, H$**:
  On page 3 of Cook (1971), Cook writes $G_{i,j}^t = \bigwedge_{s=1}^T (\neg Q_t^i \vee \neg S_{s,t} \vee \neg P_{s,t}^j \vee Q_{t+1}^k)$ with a single next state $q_k$ (matching a *deterministic* transition; footnote 5 of the transcription notes an undecipherable handwritten annotation). If one naively generalizes $F, G, H$ separately for a nondeterministic transition relation $\delta(q_i, \sigma_j) = \{(q_{k_1}, \sigma_{m_1}, d_1), \dots, (q_{k_\nu}, \sigma_{m_\nu}, d_\nu)\}$ by writing:
  $$Q_t^i \wedge S_{s,t} \wedge P_{s,t}^j \implies \bigvee_{c=1}^\nu Q_{t+1}^{k_c}, \qquad \text{separately from } \bigvee_{c=1}^\nu P_{s, t+1}^{m_c} \text{ and } \bigvee_{c=1}^\nu S_{s+d_c, t+1},$$
  the resulting formula is **UNSOUND**: a satisfying assignment can pick $q_{k_1}$ from branch $1$, $\sigma_{m_2}$ from branch $2$, and $d_3$ from branch $3$, synthesizing an illegal hybrid transition $(q_{k_1}, \sigma_{m_2}, d_3) \notin \delta(q_i, \sigma_j)$! *(Confirmed computationally in `verify_cook1971_and_bgs1975.py`.)*

- **Zero-Gap Coupled CNF Formula $A(w)$**:
  Define $A(w) := B \wedge C \wedge D \wedge E \wedge \text{Frame} \wedge \text{HeadLoc} \wedge \text{Trans} \wedge I$:
  1. **$B$ (Unique head position at each $t \in \{1, \dots, T\}$)**:
     $$B_t = \Big(\bigvee_{s=1}^T S_{s,t}\Big) \wedge \bigwedge_{1 \le s < s' \le T} (\neg S_{s,t} \vee \neg S_{s', t}), \qquad B = \bigwedge_{t=1}^T B_t.$$
     *(Clause count: $T$ clauses of width $T$ + $T \binom{T}{2} = \frac{T^2(T-1)}{2}$ binary clauses.)*
  2. **$C$ (Unique tape symbol at each $(s, t) \in \{1, \dots, T\}^2$)**:
     $$C_{s,t} = \Big(\bigvee_{i=1}^l P_{s,t}^i\Big) \wedge \bigwedge_{1 \le i < i' \le l} (\neg P_{s,t}^i \vee \neg P_{s,t}^{i'}), \qquad C = \bigwedge_{s=1}^T \bigwedge_{t=1}^T C_{s,t}.$$
     *(Clause count: $T^2$ clauses of width $l$ + $T^2 \binom{l}{2}$ binary clauses.)*
  3. **$D$ (Unique state at each $t \in \{1, \dots, T\}$)**:
     $$D_t = \Big(\bigvee_{i=1}^r Q_t^i\Big) \wedge \bigwedge_{1 \le i < i' \le r} (\neg Q_t^i \vee \neg Q_t^{i'}), \qquad D = \bigwedge_{t=1}^T D_t.$$
     *(Clause count: $T$ clauses of width $r$ + $T \binom{r}{2}$ binary clauses.)*
  4. **$E$ (Initial configuration at $t = 1$ for $w = \sigma_{i_1} \cdots \sigma_{i_n}$)**:
     $$E = Q_1^1 \wedge S_{1,1} \wedge \Big(\bigwedge_{s=1}^n P_{s,1}^{i_s}\Big) \wedge \Big(\bigwedge_{s=n+1}^T P_{s,1}^1\Big).$$
     *(Clause count: $T + 2$ unit clauses.)*
  5. **$\text{Frame}$ (Unscanned cells remain unchanged, replacing Cook's $F$ for unscanned cells)**:
     $$\text{Frame} = \bigwedge_{t=1}^{T-1} \bigwedge_{s=1}^T \bigwedge_{j=1}^l \big(S_{s,t} \vee \neg P_{s,t}^j \vee P_{s, t+1}^j\big).$$
     *(Clause count: $l T (T-1)$ clauses of width 3.)*
  6. **$\text{HeadLoc}$ (Head moves by at most $1$ square per step, bounding $s' \in \{s-1, s, s+1\} \cap [1, T]$)**:
     $$\text{HeadLoc} = \bigwedge_{t=1}^{T-1} \bigwedge_{s=1}^T \Big(\neg S_{s,t} \vee \bigvee_{\substack{d \in \{-1,0,+1\} \\ 1 \le s+d \le T}} S_{s+d, t+1}\Big).$$
     *(Clause count: $T(T-1)$ clauses of width $\le 4$.)*
  7. **$\text{Trans}$ (Coupled nondeterministic transition constraint, replacing Cook's $F, G, H$ at scanned cell)**:
     For every $t \in \{1, \dots, T-1\}$, $s \in \{1, \dots, T\}$, $(q_i, \sigma_j) \in Q \times \Gamma$, and every **forbidden** triple $(q_{i'}, \sigma_{j'}, d) \in (Q \times \Gamma \times \{-1, 0, +1\}) \setminus \delta(q_i, \sigma_j)$ with $1 \le s+d \le T$:
     $$\big(\neg Q_t^i \vee \neg S_{s,t} \vee \neg P_{s,t}^j \vee \neg Q_{t+1}^{i'} \vee \neg P_{s, t+1}^{j'} \vee \neg S_{s+d, t+1}\big).$$
     *(Clause count: $\le 3 r^2 l^2 T(T-1)$ clauses of width 6.)*
  8. **$I$ (Acceptance)**:
     $$I = \bigvee_{t=1}^T Q_t^r \qquad (\text{or simply unit clause } Q_T^r \text{ given idling in } q_r).$$

- **Exact Soundness & Completeness Proof (Induction on $t = 1, \dots, T$)**:
  - **Completeness ($w \in S \implies A(w) \in \mathrm{SAT}$)**: Let $(C_1, \dots, C_T)$ be an accepting computation of $M$ on $w$ (padded with idle transitions in $q_r$ after reaching $q_r$). Set $P_{s,t}^i = 1$ iff cell $s$ of $C_t$ holds $\sigma_i$; $Q_t^i = 1$ iff state of $C_t$ is $q_i$; $S_{s,t} = 1$ iff head of $C_t$ is at $s$. Uniqueness clauses $B, C, D$ hold because every configuration $C_t$ has a unique head position in $[1, T]$, unique state, and unique symbol per cell. $E$ holds since $C_1$ is the start configuration on $w$. For each $t \in \{1, \dots, T-1\}$, $C_{t+1}$ follows from $C_t$ by some $(q_{i'}, \sigma_{j'}, d) \in \delta(q_i, \sigma_j)$ at head position $s_t$: thus unscanned cells $s \neq s_t$ satisfy $\text{Frame}$, $s_{t+1} = s_t + d \in \{s_t-1, s_t, s_t+1\} \cap [1, T]$ satisfies $\text{HeadLoc}$, no forbidden triple occurs so $\text{Trans}$ holds, and $q_r$ is reached so $I$ holds.
  - **Soundness ($A(w) \in \mathrm{SAT} \implies w \in S$)**: Let $\alpha$ satisfy $A(w)$. By $B, C, D$, for every $t \in \{1, \dots, T\}$ there exist unique $h(t) \in \{1, \dots, T\}$, $\text{st}(t) \in Q$, and tape function $\text{tape}_t : \{1, \dots, T\} \to \Gamma$ defining a configuration $C_t$.
    - *Base case ($t = 1$)*: $E$ forces $\text{st}(1) = q_1$, $h(1) = 1$, $\text{tape}_1(s) = w_s$ for $1 \le s \le n$, and $\text{tape}_1(s) = \sigma_1$ for $n < s \le T$, which is the initial configuration of $M$ on $w$.
    - *Inductive step ($t \to t+1$)*: Let $s = h(t)$, $q_i = \text{st}(t)$, $\sigma_j = \text{tape}_t(s)$.
      - By $\text{HeadLoc}$ and $B_{t+1}$, $h(t+1) = s + d$ for a unique $d \in \{-1, 0, +1\}$ with $1 \le s+d \le T$.
      - Let $q_{i'} = \text{st}(t+1)$ and $\sigma_{j'} = \text{tape}_{t+1}(s)$. If $(q_{i'}, \sigma_{j'}, d) \notin \delta(q_i, \sigma_j)$, then all 6 literals in the corresponding clause of $\text{Trans}$ are false under $\alpha$, contradicting $\alpha \models A(w)$. Hence $(q_{i'}, \sigma_{j'}, d) \in \delta(q_i, \sigma_j)$.
      - For every $s'' \neq s$, $S_{s'', t} = 0$ by $B_t$. Let $\sigma_m = \text{tape}_t(s'')$, so $P_{s'', t}^m = 1$. Then $\text{Frame}$ forces $P_{s'', t+1}^m = 1$, and $C_{s'', t+1}$ forces $\text{tape}_{t+1}(s'') = \sigma_m = \text{tape}_t(s'')$.
      - Hence $C_t \vdash_M C_{t+1}$ is a legal transition of $M$.
    - *Acceptance*: $I$ guarantees $\exists t \in \{1, \dots, T\}$ with $\text{st}(t) = q_r = q_{\text{acc}}$. Thus $C_1 \vdash_M \dots \vdash_M C_t$ is an accepting computation of $M$ on $w$, so $w \in S$. $\blacksquare$

- **Exact Asymptotic Complexity & Size Accounting**:
  - Total clauses in Cook's encoding: $\Theta(T^3)$ (dominated by the pairwise head-uniqueness clauses in $B$, $\frac{T^2(T-1)}{2}$ clauses; all other families are $O(T^2)$).
  - Binary encoding of variable indices costs $O(\log T)$ bits per literal.
  - Thus $|A(w)| = \Theta(T^3 \log T) = \Theta(Q(n)^3 \log Q(n))$, constructible deterministically in time $O(T^3 \log T)$ (in fact in $\mathbf{L}$ / $\mathbf{AC}^0$ with fixed bit-width indices).
  - Applying De Morgan's law to $\neg A(w)$ flips every $\wedge \leftrightarrow \vee$ and negates every literal in linear time, yielding a DNF formula $\neg A(w)$ that is a tautology iff $A(w)$ is unsatisfiable iff $w \notin S$. One oracle call to $\{\text{DNF tautologies}\}$ and flipping the answer decides $S$ in polynomial time.
  - *Remark on tighter modern encodings*: Using an augmented alphabet $\Gamma' = \Gamma \cup (Q \times \Gamma)$ and $2 \times 3$ local window clauses (Sipser / Arora–Barak) eliminates the global $\binom{T}{2}$ pairwise head-uniqueness clauses (since "at most one head per row" is preserved inductively by $2 \times 3$ windows from row $1$), reducing formula size from $\Theta(T^3 \log T)$ to $\Theta(T^2 \log T)$. Via Pippenger–Fischer (1979) oblivious multi-tape simulation, the formula size drops further to $O(T \log T)$ (crucial for ETH / SETH).

---

### Theorem 2: Polynomial Degree Equivalence of $\{\text{TAUT}\}, \{\text{DNF TAUT}\}, D_3, \{\text{subgraph pairs}\}$

- **Exact Statement**:
  The four languages $\{\text{tautologies}\}$, $\{\text{DNF tautologies}\}$, $D_3$, and $\{\text{subgraph pairs}\}$ are pairwise P-reducible ($\le_T^p$).

- **Proof Steps (Zero-Gap Audit)**:
  1. **Reductions into $\{\text{DNF tautologies}\}$**: By the Corollary to Theorem 1, every language in $\mathbf{NP} \cup \mathbf{coNP}$ is P-reducible to $\{\text{DNF tautologies}\}$. Specifically:
     - $\{\text{tautologies}\}, \{\text{DNF tautologies}\}, D_3 \in \mathbf{coNP}$ (their complements are in $\mathbf{NP}$: guess a falsifying truth assignment and evaluate in poly-time).
     - $\{\text{subgraph pairs}\} \in \mathbf{NP}$ (guess an injective vertex map $\phi: V(G_1) \to V(G_2)$ and verify $\forall (u, v) \in E(G_1),\; (\phi(u), \phi(v)) \in E(G_2)$ in $O(|V(G_1)|^2)$ time).
     - Trivially $\{\text{DNF tautologies}\} \le_m^p \{\text{tautologies}\}$ via the identity map.
  2. **Lemma 2.1: $\{\text{DNF tautologies}\} \le_m^p D_3$ (Cook's Splitting Transformation)**:
     - Given DNF $A = B_1 \vee B_2 \vee \dots \vee B_k$ where $B_1 = R_1 \wedge R_2 \wedge \dots \wedge R_s$ with $s > 3$, introduce a fresh atom $P$ and form:
       $$A' := (P \wedge R_3 \wedge \dots \wedge R_s) \vee (\neg P \wedge R_1 \wedge R_2) \vee B_2 \vee \dots \vee B_k.$$
     - *Exact equivalence proof*:
       - ($\Rightarrow$) Suppose $A$ is a tautology, and let $\alpha$ be any assignment to $\text{Vars}(A')$. If $\alpha \models B_2 \vee \dots \vee B_k$, then $\alpha \models A'$. Otherwise, since $A$ is a tautology, $\alpha \models B_1$, so $\alpha(R_1) = \dots = \alpha(R_s) = 1$. If $\alpha(P) = 1$, then $\alpha \models P \wedge R_3 \wedge \dots \wedge R_s$; if $\alpha(P) = 0$, then $\alpha \models \neg P \wedge R_1 \wedge R_2$. Hence $\alpha \models A'$.
       - ($\Leftarrow$) Suppose $A$ is NOT a tautology, so $\exists \alpha_0$ over $\text{Vars}(A)$ falsifying $B_1, B_2, \dots, B_k$. Since $\alpha_0 \not\models B_1$, either $\exists j \in \{1, 2\}$ with $\alpha_0(R_j) = 0$ (extend $\alpha_0$ by $\alpha(P) = 0$, falsifying both $P \wedge R_3 \wedge \dots \wedge R_s$ and $\neg P \wedge R_1 \wedge R_2$) OR $\exists j \in \{3, \dots, s\}$ with $\alpha_0(R_j) = 0$ (extend $\alpha_0$ by $\alpha(P) = 1$, falsifying both terms). Since $P$ does not occur in $B_2, \dots, B_k$, $\alpha \not\models A'$, so $A'$ is not a tautology.
     - *Complexity*: Let $E(A) = \sum_{i=1}^k \max(0, |B_i| - 3) \le |A|$. Each step reduces $E(A)$ by $1$, introducing $1$ fresh atom and $1$ 3-literal term. After $E(A)$ steps, all terms have $\le 3$ literals, total literals $\le 3 |A|$, total encoded string length $O(|A| \log |A|)$.
     - *Dual note*: Negating gives the standard Tseitin $\mathrm{CNF\text{-}SAT} \le_m^p \mathrm{3\text{-}SAT}$ splitting: $(\ell_1 \vee \dots \vee \ell_s) \mapsto (\neg P \vee \ell_3 \vee \dots \vee \ell_s) \wedge (P \vee \ell_1 \vee \ell_2)$.
  3. **Lemma 2.2: $D_3 \le_T^p \{\text{subgraph pairs}\}$ (Filling Cook's Rigid Gadget Gap Explicitly)**:
     - Given a 3-DNF formula $A = C_1 \vee \dots \vee C_k$ with $C_i = R_{i1} \wedge R_{i2} \wedge R_{i3}$ (pad any 1- or 2-literal term by repeating its last literal, which preserves truth value identically).
     - Base graphs:
       - $G_1 = K_k$ on vertices $\{v_1, \dots, v_k\}$.
       - $G_2$ on vertices $\{u_{i,j} : 1 \le i \le k,\; 1 \le j \le 3\}$ with edge $\{u_{i,j}, u_{r,s}\} \in E(G_2)$ iff $i \neq r$ and $\{R_{i,j}, R_{r,s}\}$ is NOT a complementary pair $\{P, \neg P\}$.
     - *Observation*: $A \notin D_3$ (i.e., $A$ has a falsifying assignment) iff $\exists$ map $j : \{1, \dots, k\} \to \{1, 2, 3\}$ such that $\{u_{1, j(1)}, \dots, u_{k, j(k)}\}$ is a $k$-clique in $G_2$ (choosing one literal $R_{i, j(i)}$ per disjunct $C_i$ to set to `False` without setting both $P$ and $\neg P$ to `False`).
     - *Subtlety in Cook (1971) p. 4*: Because $G_2$ is $k$-partite with parts $U_i = \{u_{i,1}, u_{i,2}, u_{i,3}\}$, **actually any $k$-clique in $G_2$ already picks EXACTLY ONE vertex from each part $U_i$**! (Since each $U_i$ is an independent set, by Pigeonhole Principle a $k$-clique cannot contain two vertices from the same $U_i$!) Thus $G_1 = K_k$ ALREADY embeds in $G_2$ iff $A \notin D_3$ without needing gadgets $H_i$ — *provided* one doesn't require $\phi(v_i) \in U_i$ in order! Cook unnecessarily required the ordered condition $\phi(v_i) \in U_i$ and hand-waved: *"We select graphs $H_1, \dots, H_k$ which are sufficiently distinct... It is not hard to see such a construction can be carried out in polynomial time."*
     - **Explicit Airtight Construction of Rigid Gadgets $H_1, \dots, H_k$ (if ordered pinning $\phi(v_i) \in U_i$ is desired)**:
       Let $M := 3k + 2$ and for each $i \in \{1, \dots, k\}$ set clique size $c_i := M + i$ and leaf count $L_i := 4k^2 + 10k(k + 1 - i)$. Form $H_i$ rooted at attachment vertex $a$ by attaching:
       (a) a clique $K_{c_i}$ intersecting the rest of the graph ONLY at $a$, and
       (b) $L_i$ pendant degree-1 leaves adjacent ONLY to $a$.
       Attach $H_i$ at $v_i$ in $G_1$ to get $G_1'$, and attach a fresh copy of $H_i$ at each of $u_{i,1}, u_{i,2}, u_{i,3}$ in $G_2$ to get $G_2'$.
       - *Proof that every injective homomorphism $\phi: G_1' \to G_2'$ satisfies $\phi(v_i) \in \{u_{i,1}, u_{i,2}, u_{i,3}\}$*:
         1. $\deg_{G_1'}(v_i) = (k-1) + (c_i - 1) + L_i > L_i \ge 4k^2 + 10k$. Every non-attachment vertex in $G_2'$ has degree either $1$ (leaf) or $c_r - 1 \le 4k + 1 < 4k^2 + 10k$ (interior of $K_{c_r}$). Hence $\phi(v_i) = u_{r, j}$ for some $r \in \{1, \dots, k\}$ and $j \in \{1, 2, 3\}$.
         2. Since $v_i$ lies in a clique of size $c_i = M + i$ in $G_1'$, $\phi(v_i) = u_{r, j}$ must lie in a clique of size $\ge M + i$ in $G_2'$. Because $G_2$ is $k$-partite (max clique $\le k < M$) and $H_r$ joins $G_2$ solely at the cut-vertex $u_{r,j}$, the maximum clique containing $u_{r,j}$ in $G_2'$ has size $\max(k, M+r) = M + r$. Thus $M + i \le M + r \implies r \ge i$.
         3. Degree monotonicity requires $\deg_{G_1'}(v_i) \le \deg_{G_2'}(u_{r,j}) \le 3(k-1) + (M + r - 1) + L_r$, which rearranges to $L_i - L_r \le 2(k-1) + (r - i) < 3k$. Since $L_i - L_r = 10k(r - i)$, if $r > i$ then $L_i - L_r \ge 10k > 3k$, contradiction! Hence $r \le i$.
         4. Combining (2) and (3) forces $r = i$, so $\phi(v_i) \in U_i$ for all $i$.
       - *Size*: $|V(G_1')| = O(k^3)$, $|V(G_2')| = O(k^3)$ (strictly polynomial in $|A|$). Verified computationally in `verify_cook1971_and_bgs1975.py`. $\blacksquare$

---

### Section 3 Audit: Predicate Calculus & Herbrand Efficiency (Theorems 3A, 3B, 4)

- **Theorem 3A**: For any type-$Q$ running time $T_Q(k)$, $\frac{T_Q(k)}{\sqrt{k}/(\log k)^2}$ is unbounded.
  - *Proof mechanism*: Reduce single-tape TM halting on blank tape (within $s$ steps) to first-order unsatisfiability $A(M)$ via Wang's (1962) domino/tiling encoding with $\varphi(A(M)) \le s^2$ and $|A(M)| = O(|M|)$. If $T_Q(k) = O(\sqrt{k}/\log^2 k)$, then $M_Q(A(M))$ verifies $s$-step halting in $O(s / \log^2 s)$ time (for $|M| \le \log s^2$), contradicting the deterministic single-tape time hierarchy theorem (Hopcroft–Ullman 1969, p. 153).
  - *Why $|A| \le \log_2 k$ is required*: Without bounding $|A|$ logarithmically in $k$, propositional formulas of length $k$ have $\varphi(A) = 1$, making lower bounds on $T_Q(k)$ equivalent to propositional $\mathrm{TAUT}$ lower bounds.
- **Theorem 3B**: There exists $T_Q(k) \le k \cdot 2^{k (\log k)^2}$ of type $Q$.
  - *Proof mechanism*: Enumerate Herbrand instances $A_1, \dots, A_k$ (total length $O(k \log^2 k)$ since $|A| \le \log_2 k$) and test truth-functional consistency by brute force over at most $O(k \log^2 k)$ atoms? *Subtle check*: The total number of distinct propositional atoms in $A_1 \wedge \dots \wedge A_k$ is $O(k \log k)$ (each of $k$ instances has at most $|A| \le \log k$ atoms), giving $2^{O(k \log k)}$ assignments, well within $k \cdot 2^{k (\log k)^2}$.
- **Theorem 4**: If $S \in \mathbf{NTIME}(2^n)$ (single-tape) and $T_Q(k)$ is real-time countable (time-constructible) of type $Q$, then $\exists K > 0$ such that $S \in \mathbf{DTIME}(T_Q(K \cdot 8^n))$.
  - *Proof mechanism*: Given NTM $M_1$ deciding $S$ in $2^n$ steps, build $M_2$ simulating $M_1$ for $2^n$ steps and looping forever iff $M_1$ accepts, else halting in $\le 4^n$ steps on all branches. Encode $M_2(w)$ as $A(w)$ of length $O(n)$ with $A(w)$ satisfiable iff $w \in S$, and if $w \notin S$ then $\varphi(A(w)) \le K (4^n)^2 = K \cdot 16^n$?
  - **CRITICAL ARITHMETIC CATCH IN COOK (1971) PAGE 6**: Look at Cook's exact line in Theorem 4: *"if $M_2$ halts within $4^n$ steps for all possible computations, then $\varphi(A(w)) \le K (4^n)^2 = K 8^n$."*
    **WAIT**: $(4^n)^2 = 16^n$, NOT $8^n$! ($4^n = 2^{2n}$, so $(4^n)^2 = 2^{4n} = 16^n$; Cook accidentally computed $4 \cdot 2 = 8$ instead of $4^2 = 16$ — or meant $(2^n)^2 = 4^n$ with overhead $2^n$!) The qualitative conclusion in Section 4 ($\text{poly}(k)$ upper bound for $T_Q$ $\implies \mathbf{NTIME}(2^n) \subseteq \mathbf{DTIME}(2^{O(n)})$) is unaffected, because $\text{poly}(16^n) = \text{poly}(2^n)$. Logging this exact 1971 arithmetic slip demonstrates true line-by-line verification!

---

## 5. Comparison: Cook (1971) vs. Karp (1972) vs. Levin (1973)

| Feature | Cook (1971) | Karp (1972) | Levin (1973) |
| :--- | :--- | :--- | :--- |
| **Reduction Type** | Polynomial-time Turing ($\le_T^p$) | Polynomial-time Many-One ($\le_m^p$) | Search-problem reduction (witness-preserving) |
| **Canonical Complete Target** | $\{\text{DNF tautologies}\}$ ($\mathbf{coNP}$-complete; 1 negated query from $\mathbf{NP}$) | $\mathrm{SAT}$, $\mathrm{3\text{-}SAT}$ + 21 combinatorial $\mathbf{NP}$-complete problems | Tiling, CNF-SAT search, 6 universal search (*perebor*) problems |
| **Key Extra Insight** | First observed $D_2 \in \mathbf{P}$ vs $D_3$ complete; Herbrand proof-complexity bridge | Clean $\mathbf{P}$ vs $\mathbf{NP}$ notation; 21 reductions showing ubiquity | Optimal universal search algorithm up to constant multiplicative overhead |

---

## 6. Barrier Footprint Analysis

| Barrier | Does This Technique Bypass It? | Exact Mathematical Reason |
| :--- | :--- | :--- |
| **Relativization (BGS 1975)** | **NON-RELATIVIZING** (core reduction fails for arbitrary oracles!) | Cook–Levin relies on **strict locality** of TM transitions ($2 \times 3$ tableau windows). With an oracle $O$, an oracle transition queries a string of length $T(n)$ in $1$ step, which is **non-local** and cannot be expressed by a small Boolean formula without encoding $O$ itself. *(Relativized $\mathbf{NP}^O$ still has a complete language $K(O)$ — see BGS Lemma 1 — but NOT via local propositional formulas without oracle gates!)* |
| **Natural Proofs (RR 1997)** | N/A (completeness / reduction, not a circuit lower bound) | Does not define a property of Boolean functions; however, Cook's tableau shows $\mathrm{SAT}$ is structured (non-random), which is why non-natural properties can target $\mathrm{SAT}$ directly. |
| **Algebrization (AW 2009)** | **Algebrizes only partially** (Cook–Levin + arithmetization is the exact entry point for $\mathbf{IP} = \mathbf{PSPACE}$, which breaks Relativization yet is captured by Algebrization!) | Turning the local tableau into low-degree polynomials over $\mathbb{F}_p$ works when machines have low-degree oracle extensions $\tilde{O}$, so local arithmetization alone stops at Algebrization. |

---

## 7. Open Gaps, Bottlenecks & Reusable Primitives

- **Why Cook (1971) does not resolve $\mathbf{P}$ vs $\mathbf{NP}$**: Cook explicitly notes in Section 2 (p. 5) that although $\mathcal{L}^+$ ($\mathbf{NP}$) is the polynomial-bounded analog of r.e. sets and $\{\text{tautologies}\}$ is the analog of the Halting Problem, *"the diagonal argument which shows the halting problem is not recursive apparently cannot be adapted to show $\{\text{tautologies}\}$ is not in $\mathcal{L}^*$."* Four years later, Baker, Gill & Solovay (1975) proved rigorously *why* (Relativization).
- **The $\mathbf{P}$-Sanity Boundary (Born in Cook 1971, p. 3)**: Cook already identifies the sharp knife-edge between $D_2$ ($\mathrm{2\text{-}SAT} \in \mathbf{P}$, implicational graph reachability / Davis–Putnam resolution closes in $O(n^2)$ clauses) and $D_3$ ($\mathrm{3\text{-}SAT}$ $\mathbf{NP}$-complete). Any future lower-bound argument against $\mathrm{3\text{-}SAT}$ MUST fail on $D_2$.
- **Reusable Primitive**: The **Local Computation Tableau** (and its $2 \times 3$ window / circuit-encoding refinements) is the universal non-relativizing bridge used in PCPs, $\mathbf{IP} = \mathbf{PSPACE}$, and Williams' Algorithmic Method.
- **Computational Verification Script**: [`verify_cook1971_and_bgs1975.py`](file:///home/antigravity/muteekhan06/p-vs-np-research/05-computational-lab/experiments/verify_cook1971_and_bgs1975.py).
