# Line-by-Line Deconstruction: Karp (1972)

- **Paper ID**: `Karp1972`
- **Title**: *Reducibility among combinatorial problems*
- **Authors**: Richard M. Karp (UC Berkeley)
- **Venue / Year**: In R. E. Miller & J. W. Thatcher (eds.), *Complexity of Computer Computations*, Plenum Press, New York, 1972, pp. 85–103 (`doi:10.1007/978-1-4684-2001-2_9`)
- **Pillar**: Foundations
- **Deconstruction Status**: Verified Line-by-Line (with Z3 equivalence proofs & $\mathbf{P}$-Sanity checks in `05-computational-lab/experiments/verify_phase1_foundations.py`)

---

## 1. Core Thesis

Karp (1972) reformulates Cook (1971) using **polynomial-time many-one reductions** ($\le_m^p$, denoted $\propto$ in Karp 1972), introduces the canonical notation $\mathbf{P}$ and $\mathbf{NP}$, and proves that **21 classical combinatorial problems** across logic, integer programming, graph theory, set systems, and number partitioning are $\mathbf{NP}$-complete. Consequently, $\mathbf{P} = \mathbf{NP}$ iff *any single one* of these 21 problems lies in $\mathbf{P}$.

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| $\mathbf{P}$ | Class of languages $L \subseteq \Sigma^*$ recognized by deterministic TMs in time $O(n^k)$ for some $k \in \mathbb{N}$. | Complexity class |
| $\mathbf{NP}$ | Class of languages $L \subseteq \Sigma^*$ accepted by nondeterministic TMs in time $O(n^k)$ for some $k \in \mathbb{N}$. | Complexity class |
| $\Pi$ | Class of functions $f : \Sigma^* \to \Sigma^*$ computable by deterministic TMs in polynomial time. | Function class ($\mathbf{FP}$) |
| **Karp reducibility** ($L_1 \le_m^p L_2$) | $\exists f \in \Pi$ such that $\forall x \in \Sigma^*,\; x \in L_1 \iff f(x) \in L_2$. (Strictly stronger than Cook's $\le_T^p$: preserves $\mathbf{NP}$ and $\mathbf{coNP}$ separately!) | Preorder on $\mathcal{P}(\Sigma^*)$ |
| **Complete** ($\mathbf{NP}$-complete) | $L \in \mathbf{NP}$ and $\forall A \in \mathbf{NP},\; A \le_m^p L$. | Class of hardest $\mathbf{NP}$ sets |
| $\mathrm{3\text{-}SAT}$ | Set of satisfiable CNF formulas $\phi = \bigwedge_{j=1}^m C_j$ over $x_1, \dots, x_n$ with $|C_j| \le 3$ literals per clause. | $\mathbf{NP}$-complete language |
| $\mathrm{CLIQUE}$ | $\{(G, k) \mid G = (V, E) \text{ undirected graph with a complete subgraph of size } \ge k\}$. | $\mathbf{NP}$-complete language |
| $\mathrm{VERTEX\text{-}COVER}$ | $\{(G, k) \mid \exists S \subseteq V,\; |S| \le k \land \forall \{u, v\} \in E,\; \{u, v\} \cap S \neq \emptyset\}$. | $\mathbf{NP}$-complete language |
| $\mathrm{CHROMATIC\text{-}NUMBER}$ / $\mathrm{3\text{-}COLORING}$ | $\{(G, k) \mid \exists c : V \to \{1, \dots, k\},\; \forall \{u, v\} \in E,\; c(u) \neq c(v)\}$ (Karp 1972 uses general $k$; Garey–Johnson–Stockmeyer 1976 tighten to fixed $k=3$). | $\mathbf{NP}$-complete language |
| $\mathrm{HAM\text{-}CYCLE}$ | $\{G \mid G \text{ has a simple cycle visiting every vertex in } V \text{ exactly once}\}$ (both directed and undirected). | $\mathbf{NP}$-complete language |
| $\mathrm{SUBSET\text{-}SUM}$ (`KNAPSACK` in Karp) | $\{(a_1, \dots, a_r, B) \in \mathbb{Z}_{>0}^{r+1} \text{ (binary)} \mid \exists I \subseteq \{1, \dots, r\},\; \sum_{i \in I} a_i = B\}$. | Weakly $\mathbf{NP}$-complete language |

---

## 3. Core Reduction Tree (From Karp 1972)

```mermaid
flowchart TD
    SAT["SAT (Cook 1971)"] --> IP01["0-1 Integer Programming"]
    SAT --> CLIQUE["CLIQUE"]
    SAT --> SAT3["3-SAT"]
    CLIQUE --> SETPACK["Set Packing"]
    CLIQUE --> VC["VERTEX-COVER (Node Cover)"]
    VC --> FVS["Feedback Vertex/Arc Set"]
    VC --> DHC["Directed HAM-CYCLE"]
    DHC --> UHC["Undirected HAM-CYCLE"]
    SAT3 --> CHROM["CHROMATIC-NUMBER / 3-COLORING"]
    CHROM --> CLQCOV["Clique Cover"]
    CHROM --> EC["Exact Cover"]
    EC --> HIT["Hitting Set"]
    EC --> STEINER["Steiner Tree"]
    EC --> DM3["3-Dimensional Matching (3DM)"]
    EC --> KNAP["SUBSET-SUM (Knapsack)"]
    KNAP --> PART["Partition & Max-Cut"]
```

---

## 4. Line-by-Line Proof Audit of the Five Canonical Reductions

### Reduction 1: $\mathrm{SAT} \le_m^p \mathrm{3\text{-}SAT}$
- **Exact Statement**: $\exists f \in \mathbf{FP}$ mapping any CNF formula $\phi = \bigwedge_{j=1}^m C_j$ ($N$ total literal occurrences) to a 3-CNF formula $\phi'$ with $\le N$ variables and $\le N$ clauses such that $\phi \in \mathrm{SAT} \iff \phi' \in \mathrm{3\text{-}SAT}$.
- **Construction**: For each clause $C = (\ell_1 \vee \dots \vee \ell_s)$:
  - If $s \le 3$: copy $C$ (or pad $(\ell_1)$ to $(\ell_1 \vee \ell_1 \vee \ell_1)$ if exact width 3 is desired).
  - If $s \ge 4$: introduce $s - 3$ fresh variables $z_1, \dots, z_{s-3}$ and replace $C$ by the $s - 2$ 3-clauses:
    $$(\ell_1 \vee \ell_2 \vee z_1) \wedge (\neg z_1 \vee \ell_3 \vee z_2) \wedge \dots \wedge (\neg z_{s-3} \vee \ell_{s-1} \vee \ell_s).$$
- **Soundness & Completeness**:
  - ($\Rightarrow$) If $\alpha \models C$, let $r \in \{1, \dots, s\}$ be the least index with $\alpha(\ell_r) = 1$. Set $z_t = 0$ for all $t \ge r - 1$ and $z_t = 1$ for all $t < r - 1$ (specifically: if $r \le 2$, all $z_t = 0$; if $r \in \{3, \dots, s-1\}$, $z_1 = \dots = z_{r-2} = 1$ and $z_{r-1} = \dots = z_{s-3} = 0$; if $r = s$, all $z_t = 1$). Every split clause is satisfied.
  - ($\Leftarrow$) Suppose $\alpha \not\models C$, so $\alpha(\ell_1) = \dots = \alpha(\ell_s) = 0$. Any extension satisfying the split clauses must satisfy $z_1 = 1$ (from clause 1), then inductively $z_2 = 1, \dots, z_{s-3} = 1$ (from clauses $2, \dots, s-3$), which falsifies the final clause $(\neg z_{s-3} \vee \ell_{s-1} \vee \ell_s)$, contradiction!
- **Size**: Variables $\le n + N$, clauses $\le m + N$, bit-length $O(N \log N)$. $\blacksquare$

---

### Reduction 2: $\mathrm{3\text{-}SAT} \le_m^p \mathrm{CLIQUE} \le_m^p \mathrm{VERTEX\text{-}COVER}$
- **Exact Statement**: Given 3-CNF $\phi = \bigwedge_{j=1}^m (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ over $x_1, \dots, x_n$, construct $(G_\phi, m)$ with $|V(G_\phi)| = 3m$ in time $O(m^2 \log n)$ such that $\phi \in \mathrm{3\text{-}SAT} \iff (G_\phi, m) \in \mathrm{CLIQUE}$.
- **Construction**:
  - $V(G_\phi) := \{(j, a) : 1 \le j \le m,\; a \in \{1, 2, 3\}\}$.
  - $\{(j, a), (j', b)\} \in E(G_\phi) \iff j \neq j' \land \ell_{j, a} \neq \neg \ell_{j', b}$.
- **Proof**:
  - ($\Rightarrow$) Let $\alpha \models \phi$. For each $j \in \{1, \dots, m\}$, pick $a_j \in \{1, 2, 3\}$ with $\alpha(\ell_{j, a_j}) = 1$. Since $\alpha$ cannot set both $x_i$ and $\neg x_i$ to $1$, no pair $\{\ell_{j, a_j}, \ell_{j', a_{j'}}\}$ is complementary. Thus $\{(j, a_j) : 1 \le j \le m\}$ is an $m$-clique.
  - ($\Leftarrow$) Let $K \subseteq V(G_\phi)$ be an $m$-clique. Since each clause group $U_j = \{(j, 1), (j, 2), (j, 3)\}$ is an independent set, $|K \cap U_j| \le 1$, so by Pigeonhole Principle $|K \cap U_j| = 1$ for every $j$, giving unique $(j, a_j) \in K$. Because $K$ is a clique, $\{\ell_{j, a_j} : 1 \le j \le m\}$ contains no complementary pair $\{x_i, \neg x_i\}$. Define $\alpha(x_i) = 1$ if $x_i \in \{\ell_{j, a_j}\}$, else $0$; then $\alpha(\ell_{j, a_j}) = 1$ for every $j$, so $\alpha \models \phi$.
- **$\mathrm{CLIQUE} \le_m^p \mathrm{VERTEX\text{-}COVER}$**: Let $\overline{G} = (V, \binom{V}{2} \setminus E)$ and $k' = |V| - k$. For any $S \subseteq V$: $S$ is a $k$-clique in $G \iff S$ is a $k$-independent set in $\overline{G} \iff V \setminus S$ is a $(|V|-k)$-vertex cover in $\overline{G}$.
- **Edge Case**: If $m = 0$, empty formula is vacuously satisfiable and $(G_\emptyset, 0) \in \mathrm{CLIQUE}$. $\blacksquare$

---

### Reduction 3: $\mathrm{3\text{-}SAT} \le_m^p \mathrm{3\text{-}COLORING}$ (and Karp's $\mathrm{CHROMATIC\text{-}NUMBER}$)
- **Exact Statement**: Given 3-CNF $\phi = \bigwedge_{j=1}^m (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ over $x_1, \dots, x_n$, construct undirected graph $G_\phi$ with $|V(G_\phi)| = 3 + 2n + 6m$ vertices and $|E(G_\phi)| = 3 + 3n + 12m$ edges in $O((n+m)\log(n+m))$ time such that $\phi \in \mathrm{3\text{-}SAT} \iff G_\phi$ is 3-colorable.
- **Construction (Explicit 6-Vertex Chained OR-Gadget)**:
  1. **Palette Triangle**: 3 vertices $\{T, F, B\}$ forming $K_3$ (fixes the 3 colors up to permutation).
  2. **Variable Gadgets**: For each $i \in \{1, \dots, n\}$, vertices $v_{x_i}, v_{\neg x_i}$ with edges $\{v_{x_i}, v_{\neg x_i}\}$, $\{v_{x_i}, B\}$, $\{v_{\neg x_i}, B\}$. Forces $\{c(v_{x_i}), c(v_{\neg x_i})\} = \{T, F\}$.
  3. **Clause Gadgets**: For each clause $C_j = (\ell_1 \vee \ell_2 \vee \ell_3)$, add 6 vertices $\{u_{j,1}, u_{j,2}, w_{j,1}, u_{j,3}, u_{j,4}, w_{j,2}\}$ with 12 edges:
     - First 2-input OR-gadget: triangle $(u_{j,1}, u_{j,2}, w_{j,1})$ + edges $\{v_{\ell_1}, u_{j,1}\}$, $\{v_{\ell_2}, u_{j,2}\}$, $\{w_{j,1}, B\}$.
     - Second 2-input OR-gadget: triangle $(u_{j,3}, u_{j,4}, w_{j,2})$ + edges $\{w_{j,1}, u_{j,3}\}$, $\{v_{\ell_3}, u_{j,4}\}$, $\{w_{j,2}, B\}$, $\{w_{j,2}, F\}$.
- **Zero-Gap Proof**:
  - **2-input OR Lemma**: Given two vertices $a, b$ with $c(a), c(b) \in \{T, F\}$ and a triangle $(u_1, u_2, w)$ with $a - u_1$, $b - u_2$, $w - B$:
    - If $c(a) = c(b) = F$, then $c(u_1), c(u_2) \in \{T, B\}$ and $u_1 - u_2 \implies \{c(u_1), c(u_2)\} = \{T, B\} \implies c(w) = F$.
    - If $T \in \{c(a), c(b)\}$ (say $c(a) = T$), setting $c(u_1) = F$, $c(u_2) = B$, $c(w) = T$ is a valid 3-coloring!
  - ($\Leftarrow$ Soundness): In any valid 3-coloring $c$, rename colors so $c(T)=T, c(F)=F, c(B)=B$. Define $\alpha(x_i) = 1 \iff c(v_{x_i}) = T$; variable triangles force $\alpha(\ell) = 1 \iff c(v_\ell) = T$. For any clause $C_j$, if $\alpha(\ell_1)=\alpha(\ell_2)=\alpha(\ell_3)=0$, then by the OR Lemma twice, $c(w_{j,1}) = F$ and hence $c(w_{j,2}) = F$, contradicting edge $\{w_{j,2}, F\}$. Thus $\alpha \models \phi$.
  - ($\Rightarrow$ Completeness): Given $\alpha \models \phi$, color $v_\ell = T$ iff $\alpha(\ell)=1$ else $F$. For each clause $C_j$:
    - If $\alpha(\ell_1)=1$ or $\alpha(\ell_2)=1$: set $c(w_{j,1})=T$ (by OR Lemma), then in Gadget 2 set $c(u_{j,3})=F, c(u_{j,4})=B, c(w_{j,2})=T$.
    - If $\alpha(\ell_1)=\alpha(\ell_2)=0$ and $\alpha(\ell_3)=1$: set $c(u_{j,1})=T, c(u_{j,2})=B, c(w_{j,1})=F$, then $c(u_{j,3})=B, c(u_{j,4})=F, c(w_{j,2})=T$.
  - *(Note: Karp 1972's original `CHROMATIC-NUMBER` reduction used $k = n + 1$ colors on $3n + 1 + m$ vertices; the fixed $k=3$ reduction above sharpens it to constant palette size and is verified via Z3 `unsat` in `verify_phase1_foundations.py`.)* $\blacksquare$

---

### Reduction 4: $\mathrm{3\text{-}SAT} \le_m^p \mathrm{DIRECTED\text{-}HAM\text{-}CYCLE} \le_m^p \mathrm{UNDIRECTED\text{-}HAM\text{-}CYCLE}$
- **Exact Statement**: Given 3-CNF $\phi$ ($n$ variables, $m$ clauses), construct directed graph $D_\phi$ with $O(nm)$ vertices such that $\phi \in \mathrm{3\text{-}SAT} \iff D_\phi$ has a directed Hamiltonian cycle; then transform any directed graph $D$ into an undirected graph $U$ with $3|V(D)|$ vertices preserving Hamiltonian cycles.
- **Construction (Diamond/Ladder Variable Gadgets)**:
  - For each variable $x_i$, build a bidirectional horizontal path of $3m + 3$ nodes $v_{i, 0}, v_{i, 1}, \dots, v_{i, 3m+2}$ (edges in both directions $v_{i, r} \leftrightarrow v_{i, r+1}$).
  - Connect gadget $i$ to gadget $i+1$ (cyclic mod $n$, with a global anchor vertex $s$ between $n$ and $1$): add directed edges from both endpoints $\{v_{i, 0}, v_{i, 3m+2}\}$ to both endpoints $\{v_{i+1, 0}, v_{i+1, 3m+2}\}$. Traversing row $i$ left-to-right ($0 \to 3m+2$) encodes $x_i = 1$; right-to-left ($3m+2 \to 0$) encodes $x_i = 0$.
  - For each clause $C_j$ ($1 \le j \le m$), add one clause vertex $c_j$. Reserve nodes $v_{i, 3j-1}, v_{i, 3j}$ on row $i$ (buffered by $v_{i, 3j-2}$ and $v_{i, 3j+1}$ so no two clauses share adjacent detour nodes!):
    - If $x_i \in C_j$: add directed edges $v_{i, 3j-1} \to c_j$ and $c_j \to v_{i, 3j}$ (detourable ONLY during left-to-right traversal!).
    - If $\neg x_i \in C_j$: add directed edges $v_{i, 3j} \to c_j$ and $c_j \to v_{i, 3j-1}$ (detourable ONLY during right-to-left traversal!).
- **Crucial Soundness Check (No Cross-Row Jumping via $c_j$!)**:
  Could a Hamiltonian cycle enter $c_j$ from row $i$ (via $v_{i, 3j-1} \to c_j$) and exit onto a DIFFERENT row $i'$ (via $c_j \to v_{i', 3j}$)?
  **NO!** Look at the vertex $v_{i, 3j}$ left behind on row $i$: its ONLY incoming neighbors are $v_{i, 3j-1}$, $v_{i, 3j+1}$, and $c_j$! Since $v_{i, 3j-1}$ already exited to $c_j$ and $c_j$ exited to row $i'$, the cycle MUST enter $v_{i, 3j}$ from $v_{i, 3j+1}$ — and then where does $v_{i, 3j}$ exit? Both $v_{i, 3j-1}$ and $v_{i, 3j+1}$ are already visited, and if $v_{i, 3j}$ has no outgoing edge to another clause (guaranteed by the buffer spacing $3j-1, 3j$!), $v_{i, 3j}$ is a **dead end**! Thus any Hamiltonian cycle MUST exit $c_j$ back onto the **same** row $i$ and continue in the same consistent direction!
- **Directed $\to$ Undirected Reduction**: Replace each vertex $v \in V(D)$ by a 3-vertex path $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$; for each directed arc $(u, w) \in E(D)$, add undirected edge $\{u_{\text{out}}, w_{\text{in}}\}$. Because $\deg(v_{\text{mid}}) = 2$, every undirected Hamiltonian cycle MUST traverse every triple $v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$ consecutively, and because edges only connect `out` to `in`, orientation is globally locked (either all forward or all reversed)! $\blacksquare$

---

### Reduction 5: $\mathrm{3\text{-}SAT} \le_m^p \mathrm{SUBSET\text{-}SUM}$
- **Exact Statement**: Given 3-CNF $\phi$ ($n$ variables, $m$ clauses), construct $2n + 2m$ positive integers in base $10$ of $n + m$ digits (bit-length $O((n+m)^2)$) and target $B$ such that $\phi \in \mathrm{3\text{-}SAT} \iff$ a subset sums to $B$.
- **Construction**: Label digits $1, \dots, n$ (variables) and $n+1, \dots, n+m$ (clauses):
  - For each variable $x_i$: define $t_i = 10^{n+m-i} + \sum_{j : x_i \in C_j} 10^{m-j}$ and $f_i = 10^{n+m-i} + \sum_{j : \neg x_i \in C_j} 10^{m-j}$.
  - For each clause $C_j$: define two slack integers $s_j = 10^{m-j}$ and $s_j' = 2 \cdot 10^{m-j}$ (or two copies of $10^{m-j}$; using $1$ and $2$ covers $\{0, 1, 2, 3\}$ and specifically with target digit $4$ we can use $\{1, 2\}$ to pad $\{1, 2, 3\} \to 4$: check! $1+1+2=4$, $2+2=4$, $3+1=4$, while $0 + \{0,1,2,3\} \le 3 < 4$!!).
  - **Target $B$**: digit $1$ in positions $1 \dots n$, digit $4$ in positions $n+1 \dots n+m$.
- **Zero-Carry Invariant**:
  - In variable column $i$: at most two integers ($t_i, f_i$) have a nonzero digit ($1$), so column sum $\in \{0, 1, 2\} < 10$.
  - In clause column $j$: at most $3$ literal integers contribute $1$ each, plus slack integers $1$ and $2$, so max column sum $\le 3 + 1 + 2 = 6 < 10$.
  - **ZERO carries occur in any column!** Thus the integer sum equals $B$ iff every column sums independently to its target digit: variable column $i$ sums to $1$ $\iff$ exactly one of $t_i, f_i$ is picked; clause column $j$ sums to $4$ $\iff$ literal sum $\in \{1, 2, 3\}$ (since $0 + S \le 3 < 4$, whereas every $r \in \{1, 2, 3\}$ satisfies $4 - r \in \{1, 2, 3\} = \{1, 2, 1+2\}$)! $\blacksquare$

---

## 5. Exact $\mathbf{P}$-Sanity Boundary (Where Every Reduction Fails for $\mathbf{P}$ Problems)

| $\mathbf{P}$ Problem | Exact Structural / Algebraic Line Where Karp's Reduction / Hardness Breaks |
| :--- | :--- |
| **`2-SAT`** ($\in \mathbf{NL} \subseteq \mathbf{P}$) | Every clause $(\ell_1 \vee \ell_2)$ is an implication $\neg \ell_1 \to \ell_2$; transitive closure on $2n$ vertices decides satisfiability in $O(n+m)$. In `3-SAT -> 3-COLORING`, the OR-gadget requires combining 3 literals (a 2-literal clause needs only 1-step implication, which collapses to 2-coloring / bipartiteness). In Schaefer's Dichotomy (1978), `2-SAT` is preserved by the **majority polymorphism** $\mathrm{maj}(x, y, z)$. |
| **`XOR-SAT`** ($\in \mathbf{P}$) | Clauses are linear equations over $\mathbb{F}_2$, preserved by the **affine (Mal'tsev) polymorphism** $x \oplus y \oplus z$ and solved by Gaussian elimination in $O(n^3)$. Replacing $\vee$ by $\oplus$ destroys monotonicity of clause satisfaction (in `SUBSET-SUM`, exact parity mod 2 has carries/cancellation; in `CLIQUE`, satisfaction cannot be tested pairwise between clauses!). |
| **`PERFECT-MATCHING`** ($\in \mathbf{P}$) | Each edge covers **2** vertices (2-uniform hypergraph); symmetric difference of two matchings decomposes into disjoint alternating paths/cycles (Edmonds' Blossom algorithm, Tutte–Berge duality). Karp's `3DM` (3-uniform hypergraph matching) breaks path/cycle decomposition because symmetric difference of two 3-matchings can have arbitrary branching degree! |
| **`2-COLORING`** ($\in \mathbf{L} \subseteq \mathbf{P}$) | Fixing 1 vertex's color deterministically forces every neighbor's color (unique propagation, equivalent to bipartiteness / odd-cycle BFS). With $k = 3$ colors, coloring a vertex leaves **2** choices for each neighbor, enabling the nondeterministic OR-gadget! |
| **Unary `SUBSET-SUM`** ($\in \mathbf{P}$) | Dynamic programming solves `SUBSET-SUM` in time $O(r \cdot B)$. Karp's reduction requires $B = \Theta(10^{n+m})$ — polynomial in **binary bit-length** $O(n+m)$, but **exponential in magnitude** $B$! In unary encoding, Karp's reduction takes exponential time and ceases to be a $\le_m^p$ reduction! |

---

## 6. Barrier Footprint & Reusable Primitives

| Barrier | Does This Technique Bypass It? | Exact Mathematical Reason |
| :--- | :--- | :--- |
| **Relativization (BGS 1975)** | **Relativizes** (all Karp reductions are uniform poly-time functions without oracle access, so $\mathrm{SAT} \le_m^p L$ remains true inside $\mathbf{NP}^O$, though $L$ is no longer $\mathbf{NP}^O$-complete!) | Reductions between explicit unrelativized problems do not separate $\mathbf{P}$ from $\mathbf{NP}$; they prove conditional equivalences. |
| **Natural Proofs / Algebrization** | N/A (completeness reductions, not lower bounds) | Establishes that a lower bound for *any* of the 21 problems (e.g., $\mathrm{CLIQUE}$ or $\mathrm{3\text{-}COLORING}$) suffices for $\mathbf{P} \neq \mathbf{NP}$, provided it holds for non-monotone general TMs/circuits. |

- **Computational Verification**: [`verify_phase1_foundations.py`](file:///home/antigravity/muteekhan06/p-vs-np-research/05-computational-lab/experiments/verify_phase1_foundations.py) proves exact Z3 `unsat` equivalence of the `3-SAT -> CLIQUE`, `3-SAT -> 3-COLORING`, and `3-SAT -> SUBSET-SUM` reductions on finite instances.
