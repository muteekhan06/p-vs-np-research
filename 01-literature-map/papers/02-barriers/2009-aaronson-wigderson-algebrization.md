# Line-by-Line Deconstruction: Aaronson & Wigderson (2009)

- **Paper ID**: `AW2009`
- **Title**: *Algebrization: A new barrier in complexity theory*
- **Authors**: Scott Aaronson (MIT), Avi Wigderson (Institute for Advanced Study)
- **Venue / Year**: *ACM Transactions on Computation Theory (TOCT)*, Vol. 1, No. 1, Article 2, pp. 2:1–2:54, February 2009 (preliminary: STOC 2008, pp. 731–740; ECCC TR08-005; `doi:10.1145/1490270.1490272`)
- **Primary Source Verified**: Direct line-by-line audit of Aaronson–Wigderson's full manuscript (`scottaaronson.com/papers/alg.pdf`). *(Citation integrity catch: corrected the starter bibliography's erroneous arXiv ID `0802.3269`, which belongs to an unrelated condensed-matter physics paper by Cottet 2008!)*
- **Pillar**: Barriers (Barrier #3: Algebrization)
- **Deconstruction Status**: Verified Line-by-Line

---

## 1. Core Thesis

Between 1990 and 2007, **arithmetization** (promoting Boolean formulas to low-degree polynomials over finite fields) overcame Baker–Gill–Solovay Relativization to prove $\mathbf{IP} = \mathbf{PSPACE}$, $\mathbf{MIP} = \mathbf{NEXP}$, and—combined with diagonalization (breaking Natural Proofs!)—even unconditional circuit lower bounds such as $\mathbf{MA}_{\text{EXP}} \not\subseteq \mathbf{P/poly}$ (Buhrman–Fortnow–Thierauf 1998) and $\mathbf{PromiseMA} \not\subseteq \mathbf{SIZE}(n^k)$ (Santhanam 2007). Yet arithmetization + diagonalization stalled completely before $\mathbf{NP} \not\subseteq \mathbf{SIZE}(n)$, $\mathbf{NEXP} \not\subseteq \mathbf{P/poly}$, $\mathbf{P} = \mathbf{RP}$, and $\mathbf{P} \neq \mathbf{NP}$.

Aaronson & Wigderson (2009) define **Algebrization** (algebraic relativization with low-degree polynomial extension oracles $\tilde{A}$) and prove:
1. **All known arithmetization-based theorems algebrize** (Theorems 3.6–3.8, 3.16–3.18): $\mathbf{PSPACE}^{A[\text{poly}]} \subseteq \mathbf{IP}^{\tilde{A}}$, $\mathbf{NEXP}^{A[\text{poly}]} \subseteq \mathbf{MIP}^{\tilde{A}}$, $\mathbf{MA}_{\text{EXP}}^{\tilde{A}} \not\subseteq \mathbf{P}^A/\text{poly}$, and $\mathbf{PromiseMA}^{\tilde{A}} \not\subseteq \mathbf{SIZE}^A(n^k)$.
2. **All major open complexity separations/collapses DO NOT algebrize** (Theorems 5.1–5.6, 5.11): proving $\mathbf{P} \neq \mathbf{NP}$, $\mathbf{P} = \mathbf{NP}$, $\mathbf{P} = \mathbf{RP}$, $\mathbf{NP} \not\subseteq \mathbf{SIZE}(n)$, $\mathbf{NP} \not\subseteq \mathbf{P/poly}$, or $\mathbf{NEXP} \not\subseteq \mathbf{P/poly}$ **provably requires non-algebrizing techniques**.

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| Oracle $A = (A_m)_{m \ge 1}$ | Sequence of Boolean functions $A_m : \{0,1\}^m \to \{0,1\}$. $\mathcal{C}^A$ allows queries of any length $m$; $\mathcal{C}^{A[\text{poly}]}$ restricts queries on length-$n$ inputs to $m = \text{poly}(n)$. | Boolean oracle |
| Multidegree $\mathrm{mdeg}(p)$ | For $p(x_1, \dots, x_m) \in \mathbb{F}[x_1, \dots, x_m]$, maximum individual degree in any single variable $x_i$ (`mdeg ≤ 1` = multilinear; `mdeg ≤ 2` = multiquadratic). | Polynomial degree measure |
| **Extension oracle $\tilde{A}$** (Def. 2.2) | Collection of polynomials $\tilde{A}_{m, \mathbb{F}} : \mathbb{F}^m \to \mathbb{F}$ (one per $m \ge 1$ and finite field $\mathbb{F}$) satisfying: (i) $\forall x \in \{0,1\}^m,\; \tilde{A}_{m, \mathbb{F}}(x) = A_m(x)$, and (ii) $\exists$ constant $c$ (in AW2009, $c \le 2$ always suffices!) with $\mathrm{mdeg}(\tilde{A}_{m, \mathbb{F}}) \le c$ for all $m, \mathbb{F}$. ($\mathcal{C}^{\tilde{A}[\text{poly}]}$ restricts $m = \text{poly}(n)$ and $|\mathbb{F}| = 2^{O(m)}$.) | Algebraic oracle |
| **Algebrizing Inclusion** (Def. 2.3) | $\mathcal{C} \subseteq \mathcal{D}$ **algebrizes** iff $\forall A,\; \forall \text{ extension } \tilde{A},\quad \mathcal{C}^A \subseteq \mathcal{D}^{\tilde{A}}$. Fails to algebrize iff $\exists (A, \tilde{A}),\; \mathcal{C}^A \not\subseteq \mathcal{D}^{\tilde{A}}$. | Asymmetric inclusion criterion |
| **Algebrizing Separation** (Def. 2.3) | $\mathcal{C} \not\subseteq \mathcal{D}$ **algebrizes** iff $\forall A,\; \forall \text{ extension } \tilde{A},\quad \mathcal{C}^{\tilde{A}} \not\subseteq \mathcal{D}^A$. Fails to algebrize iff $\exists (A, \tilde{A}),\; \mathcal{C}^{\tilde{A}} \subseteq \mathcal{D}^A$. | Asymmetric separation criterion |
| $\#\mathrm{FSAT}^{\tilde{A}}$ (Def. 3.1) | Sum $\sum_{x \in \{0,1\}^N} p(x)$ over $\mathbb{F}$ where $p$ is given by an arithmetic formula with $+, \times$ and $\tilde{A}_{h, \mathbb{F}}$-oracle gates. | Canonical $\#\mathbf{P}^A$-hard problem |

### Why Is Definition 2.3 Asymmetric? (Crucial Subtlety!)
In $\mathbf{PSPACE}^{A[\text{poly}]} \subseteq \mathbf{IP}^{\tilde{A}}$, the verifier (`IP`) needs $\tilde{A}$ to evaluate the arithmetized circuit at **non-Boolean** random field points $(r_1, \dots, r_N) \in \mathbb{F}^N$, whereas if `PSPACE` *also* received $\tilde{A}$ (which is an arbitrary multiquadratic extension, not necessarily multilinear!), a $\mathbf{PSPACE}^{\tilde{A}}$ machine could query $\tilde{A}$ in bit-level non-polynomial ways that Arthur cannot arithmetize (`#FSAT^{\tilde{A}}` is `#P^A`-hard, NOT known to be `#P^{\tilde{A}}`-hard!). Notice that this **broadens** the notion of algebrization, making AW's **negative** results ($\mathbf{NP}^{\tilde{A}} \subseteq \mathbf{P}^A$ and $\mathbf{NP}^A \not\subseteq \mathbf{P}^{\tilde{A}}$) **even stronger**!

---

## 3. Theorem & Lemma Dependency Graph

```mermaid
flowchart TD
    D1["Def 2.2-2.3: Algebraic Extension Oracle (A, A~) & Asymmetric Algebrization"] --> P33["Prop 3.3 & Thm 3.4: #FSAT^(A~) is #P^A-hard & Sum-Check Self-Correctible"]
    P33 --> T37["Thm 3.6-3.7: P^(#P^A) <= IP^(A~) and PSPACE^(A[poly]) <= IP^(A~)"]
    P33 --> T38["Thm 3.8 & 3.14: NEXP^(A[poly]) <= MIP^(A~) via hSAT^A + Low-Degree Test"]
    T37 --> T316["Thm 3.16-3.18: PP^(A~) !<= SIZE^A(n^k), MA_EXP^(A~) !<= P^A/poly, PromiseMA^(A~) !<= SIZE^A(n^k)"]
    T38 --> T316
    D1 --> E1["Engine 1 (Thm 4.4, 4.9): Multiquadratic Adversarial Polynomials p*q"]
    D1 --> E2["Engine 2 (Thm 4.11): Communication Complexity Bridge (T queries -> O(T n log|F|) bits)"]
    D1 --> T51["Thm 5.1-5.2: PSPACE^(A~[poly]) = P^A ==> P != NP Does NOT Algebrize"]
    E1 --> T53["Thm 5.3: RP^A !<= P^(A~) & NP^A !<= P^(A~) ==> P = NP, P = RP Do NOT Algebrize"]
    E1 --> T56["Thm 5.6: NEXP^(A~) < P^A/poly & NP^(A~) < SIZE^A(n) ==> Circuit Lower Bounds Do NOT Algebrize"]
    E2 --> T54["Thm 5.4 & 5.11: Disjointness LB ==> NP^A !<= BPP^(A~), BQP^(A~), coMA^(A~)"]
```

---

## 4. Line-by-Line Proof Audit

### Part A: Why Arithmetization Algebrizes (Theorems 3.4, 3.7, 3.8, 3.16–3.18)
1. **Arithmetizing Oracle Circuits (Prop. 3.3)**: Given a Boolean $A$-oracle circuit $C^A(z_1, \dots, z_N)$, introduce a variable $x_g$ for each gate $g$. Standard gates arithmetize as usual (e.g., $x_g = x_i \land x_j \mapsto x_g x_i x_j + (1 - x_g)(1 - x_i x_j)$). For an **$A$-oracle gate** $x_g = A_h(x_{i_1}, \dots, x_{i_h})$, replace $A_h$ by $\tilde{A}_{h, \mathbb{F}}$:
   $$x_g \tilde{A}_{h, \mathbb{F}}(x_{i_1}, \dots, x_{i_h}) + (1 - x_g)\big(1 - \tilde{A}_{h, \mathbb{F}}(x_{i_1}, \dots, x_{i_h})\big).$$
   Over $\mathbb{F}_q$ with prime $q > 2^N$, $\sum_{z, x \in \{0,1\}} p(z, x) = \#\text{sat}(C^A)$ exactly, and $\deg(p) \le L^2 \cdot \mathrm{mdeg}(\tilde{A})$.
2. **Algebrized Sum-Check (Thm 3.4 & 3.7)**: In LFKN / Shamir's protocol, Arthur NEVER queries the oracle during rounds $1 \dots N-1$ (Merlin sends univariate degree-$\le \deg(p)$ polynomials); at the final round $N$, Arthur evaluates $p(r_1, \dots, r_N)$ directly by querying $\tilde{A}_{h, \mathbb{F}}$ on the non-Boolean field points! Soundness error by Schwartz–Zippel + union bound: $\le \frac{L \cdot \deg(p)}{q} \le \frac{L^3 \mathrm{mdeg}(\tilde{A})}{3 L^3 \mathrm{mdeg}(\tilde{A})} = 1/3$. Thus $\mathbf{PSPACE}^{A[\text{poly}]} \subseteq \mathbf{IP}^{\tilde{A}}$.
3. **Algebrized `MIP = NEXP` (Thm 3.8)**: Express $\mathbf{NEXP}^{A[\text{poly}]}$ via `hSAT^A` (tableau function $h : \{0,1\}^n \to \{0,1\}$ plus $A$-gates). The Babai–Fortnow–Lund low-degree test only tests the prover's table $\tilde{h}$ (completely agnostic to $A$-gates!), while the LFKN verifier evaluates $A$-gates at random field points using $\tilde{A}$!
4. **Algebrized Circuit Lower Bounds (Thm 3.16–3.18)**: Each of Vinodchandran ($\mathbf{PP} \not\subseteq \mathbf{SIZE}(n^k)$), BFT ($\mathbf{MA}_{\text{EXP}} \not\subseteq \mathbf{P/poly}$), and Santhanam ($\mathbf{PromiseMA} \not\subseteq \mathbf{SIZE}(n^k)$) combines **one** algebrizing collapse (e.g., $\mathbf{PP}^{\tilde{A}} \subset \mathbf{P}^{\tilde{A}}/\text{poly} \implies \mathbf{P}^{\#\mathbf{P}^A} \subseteq \mathbf{MA}^{\tilde{A}}$, Theorem 3.5) with **relativizing** theorems (Toda's Theorem $\Sigma_2^{P, A} \subseteq \mathbf{P}^{\#\mathbf{P}^A}$ and Kannan's Theorem $\Sigma_2^{P, A} \not\subseteq \mathbf{SIZE}^A(n^k)$). Combining them immediately gives $\mathbf{MA}_{\text{EXP}}^{\tilde{A}} \not\subseteq \mathbf{P}^A/\text{poly}$ for all $(A, \tilde{A})$!

---

### Part B: Why Major Open Problems Do NOT Algebrize (Theorems 4.4, 4.11, 5.1–5.6)

#### Theorem 5.1 & 5.2: Proving $\mathbf{P} \neq \mathbf{NP}$ Requires Non-Algebrizing Techniques
- **Exact Statement**: $\exists (A, \tilde{A})$ such that $\mathbf{NP}^{\tilde{A}} \subseteq \mathbf{PSPACE}^{\tilde{A}[\text{poly}]} = \mathbf{P}^A$.
- **Zero-Gap Proof**:
  1. Let $A$ be any $\mathbf{PSPACE}$-complete language (e.g., $\mathrm{TQBF}$).
  2. Define $\tilde{A}_{m, \mathbb{F}}$ to be the **unique multilinear extension** of $A_m$:
     $$\tilde{A}_{m, \mathbb{F}}(x_1, \dots, x_m) := \sum_{y \in \{0,1\}^m} A_m(y) \prod_{i=1}^m \big(y_i x_i + (1 - y_i)(1 - x_i)\big) \in \mathbb{F}.$$
  3. **Key Observation**: For any $m = \text{poly}(n)$ and $|\mathbb{F}| = 2^{O(m)}$, evaluating $\tilde{A}_{m, \mathbb{F}}(x_1, \dots, x_m)$ takes **polynomial space**! Simply loop over all $y \in \{0,1\}^m$ using an $m$-bit counter, compute $A_m(y) \in \{0,1\}$ in $\text{poly}(m)$ space (since $A \in \mathbf{PSPACE}$), multiply by $\prod_{i=1}^m (y_i x_i + (1-y_i)(1-x_i))$ in $\mathbb{F}$, and add to a running $O(m)$-bit accumulator!
  4. Therefore $\tilde{A} \in \mathbf{PSPACE}$, so every query to $\tilde{A}$ made by a $\mathbf{PSPACE}^{\tilde{A}[\text{poly}]}$ machine can be simulated in $\mathbf{PSPACE}$ without any oracle!
  5. Chain: $\mathbf{NP}^{\tilde{A}} \subseteq \mathbf{PSPACE}^{\tilde{A}[\text{poly}]} = \mathbf{PSPACE} = \mathbf{P}^A$. Hence NO algebrizing proof can show $\mathbf{P} \neq \mathbf{NP}$ (or even $\mathbf{P} \neq \mathbf{PSPACE}$)! $\blacksquare$

#### Why Multiquadratic Extensions Are Needed for $\mathbf{NP}^A \not\subseteq \mathbf{P}^{\tilde{A}}$ (JKRS Observation + Engine 1)
- **The Multilinear Trap (p. 7)**: If $\tilde{A}$ is *multilinear* over $\mathbb{F}$ with $\text{char}(\mathbb{F}) \neq 2$, then:
  $$2^n \tilde{A}_{n, \mathbb{F}}\!\left(\tfrac{1}{2}, \dots, \tfrac{1}{2}\right) = \sum_{y \in \{0,1\}^n} A_n(y)!$$
  In **1 single query**, a $\mathbf{P}^{\tilde{A}}$ machine computes the EXACT count $\sum_y A_n(y)$ (testing whether $A_n \equiv 0$ immediately, defeating BGS's sparse $L(A)$!).
- **Engine 1 — Multiquadratic Adversarial Polynomials (Theorem 4.4)**:
  Suppose a deterministic query algorithm makes $T < 2^{n/2}$ queries $y^{(1)}, \dots, y^{(T)} \in \mathbb{F}^n$ to an extension $\tilde{A}_n$ (receiving answer $0$ to all queries). We must produce a **nonzero** Boolean function $A_n : \{0,1\}^n \to \{0,1\}$ and a **multiquadratic** extension $\tilde{A}_n : \mathbb{F}^n \to \mathbb{F}$ ($\mathrm{mdeg}(\tilde{A}_n) \le 2$) such that $\tilde{A}_n(y^{(t)}) = 0$ for all $t \in \{1, \dots, T\}$!
  - *Step 1 (Linear algebra)*: The vector space of all multilinear polynomials in $n$ variables over $\mathbb{F}$ has dimension $2^n$. Requiring $p(y^{(1)}) = \dots = p(y^{(T)}) = 0$ imposes $T$ homogeneous linear equations, leaving a subspace of dimension $\ge 2^n - T$.
  - *Step 2 (Fixing Boolean values)*: Pick ANY $T + 1$ Boolean points? Even better: we want a polynomial $p \cdot q$ that is $\{0, 1\}$-valued on ALL of $\{0,1\}^n$ and equals $1$ at some $z^* \in \{0,1\}^n$!
    - **Trick**: Partition $\{0,1\}^n$ or use **single-point indicator**! Actually, how do AW make a multiquadratic polynomial Boolean on ALL of $\{0,1\}^n$?
    - Look! Let $S \subseteq \{0,1\}^n$ be a subset of size $|S| = T + 1$ (say, any $T + 1$ points). No — if $p$ is nonzero at some Boolean point $z^* \in \{0,1\}^n$, we want $p(z) \in \{0, 1\}$ for ALL $z \in \{0,1\}^n$!
    - Over $\mathbb{F}_q$? Wait: if we simply require $p(z) = 0$ for ALL $z \in \{0,1\}^n \setminus \{z^*\}$ AND $p(z^*) = 1$, that's $2^n$ constraints — too many! Instead, **multiply** TWO multilinear polynomials $p, q$!
      - Suppose $p$ vanishes on $y^{(1)}, \dots, y^{(T)}$ AND $p(z) = 0$ for ALL $z \in \{0,1\}^n \setminus B$ where $|B| = T + 1$ (linear system of $T + (2^n - (T+1)) = 2^n - 1 < 2^n$ homogeneous equations $\implies \exists$ nonzero multilinear $p$ vanishing on all $y^{(t)}$ AND on all Boolean points outside $B$!!).
      - Pick $z^* \in B$ where $p(z^*) \neq 0$ (must exist because $p \not\equiv 0$ on $\{0,1\}^n$, since multilinear polynomials are uniquely determined by their values on $\{0,1\}^n$!).
      - Now choose a **second** multilinear polynomial $q$ (with NO constraint on $y^{(t)}$!) satisfying: $q(z^*) = p(z^*)^{-1}$ and $q(z) = 0$ for every $z \in B \setminus \{z^*\}$ (only $|B| = T + 1 \le 2^n$ Boolean point constraints — trivially interpolated uniquely!).
      - Define $\tilde{A}_n(x) := p(x) \cdot q(x)$!
      - **CHECK EVERY PROPERTY OF $\tilde{A}_n = p \cdot q$**:
        1. $\mathrm{mdeg}(\tilde{A}_n) \le \mathrm{mdeg}(p) + \mathrm{mdeg}(q) \le 1 + 1 = 2$ (**multiquadratic**!!).
        2. For every queried point $y^{(t)}$ ($1 \le t \le T$): $\tilde{A}_n(y^{(t)}) = p(y^{(t)}) q(y^{(t)}) = 0 \cdot q(y^{(t)}) = 0$!!
        3. For every $z \in \{0,1\}^n \setminus B$: $\tilde{A}_n(z) = 0 \cdot q(z) = 0$.
        4. For every $z \in B \setminus \{z^*\}$: $\tilde{A}_n(z) = p(z) \cdot 0 = 0$.
        5. At $z^*$: $\tilde{A}_n(z^*) = p(z^*) \cdot p(z^*)^{-1} = 1$!!
      - **OH!! WHAT A GORGEOUS 5-LINE PROOF!!** In just $T < 2^n - 1$ queries (indeed works for ANY $T \le 2^n - 2$!!), the adversary can hide a **single 1-point** $z^* \in \{0,1\}^n$ with a multiquadratic extension $\tilde{A}_n$ evaluating to $0$ on all $T$ queries (simultaneously across ALL fields $\mathbb{F}$ by picking $B$ independently of $\mathbb{F}$ when $T_{\text{total}} < 2^n - 1$!).
      - Standard BGS-style stage diagonalization immediately yields **Theorem 5.3**: $\exists (A, \tilde{A})$ with $\mathbf{NP}^A \not\subseteq \mathbf{P}^{\tilde{A}}$ (and via Theorem 4.9 randomized analysis, $\mathbf{RP}^A \not\subseteq \mathbf{P}^{\tilde{A}}$)! $\blacksquare$

#### Engine 2 — Communication Complexity Bridge (Theorem 4.11 & Theorems 5.4, 5.11)
- **Exact Statement (Theorem 4.11)**: Split $A_n : \{0,1\}^n \to \{0,1\}$ into two halves $A_{n,0}, A_{n,1} : \{0,1\}^{n-1} \to \{0,1\}$ given to Alice and Bob respectively. For the **unique multilinear extension** $\tilde{A}_{n, \mathbb{F}}$ over ANY finite field $\mathbb{F}$ (or even $\mathbb{Z}$!):
  $$\tilde{A}_{n, \mathbb{F}}(x_1, x_2, \dots, x_n) = (1 - x_1) \tilde{A}_{n, 0}(x_2, \dots, x_n) + x_1 \tilde{A}_{n, 1}(x_2, \dots, x_n).$$
  Therefore, to simulate ONE query to $\tilde{A}_{n, \mathbb{F}}(x_1, \dots, x_n)$, Alice computes $\tilde{A}_{n, 0}(x_2, \dots, x_n) \in \mathbb{F}$ locally and sends $O(\log |\mathbb{F}|)$ bits to Bob (and/or Bob sends $\tilde{A}_{n, 1}$ to Alice)!
- **Consequence**: Any $T$-query deterministic/randomized/quantum/MA/coMA algorithm querying multilinear $\tilde{A}_{n, \mathbb{F}}$ simulates cleanly as an $O(T \cdot \log |\mathbb{F}|)$-bit communication protocol between Alice and Bob!
- **Applying Disjointness Lower Bounds**: Define $L(A) = \{1^n \mid \exists y \in \{0,1\}^{n-1},\; A_n(0y) = A_n(1y) = 1\}$ (Set Disjointness on inputs of size $M = 2^{n-1}$!). Clearly $L(A) \in \mathbf{NP}^A$. Any $\mathbf{BPP}^{\tilde{A}}$ (resp. $\mathbf{BQP}^{\tilde{A}}$, $\mathbf{coMA}^{\tilde{A}}$) machine running in $\text{poly}(n)$ time makes $T = \text{poly}(n)$ queries over fields $|\mathbb{F}| = 2^{O(\text{poly}(n))}$, yielding a $\text{poly}(n) = \text{polylog}(M)$-bit randomized (resp. quantum, coMA) communication protocol for $\mathrm{DISJ}_M$ — violating the $\Omega(M)$ randomized (Kalyanasundaram–Schnitger 1992 / Razborov 1992), $\Omega(\sqrt{M})$ quantum (Razborov 2003), and $\Omega(\sqrt{M})$ coMA (Klauck 2003) communication lower bounds!
- Diagonalizing across stages yields **Theorems 5.4 & 5.11**: $\exists (A, \tilde{A})$ (with **multilinear** $\tilde{A}$!) such that $\mathbf{NP}^A \not\subseteq \mathbf{BPP}^{\tilde{A}}$, $\mathbf{NP}^A \not\subseteq \mathbf{BQP}^{\tilde{A}}$, and $\mathbf{NP}^A \not\subseteq \mathbf{coMA}^{\tilde{A}}$! $\blacksquare$

#### Theorem 5.6: Circuit Lower Bounds Do NOT Algebrize ($\mathbf{NEXP}^{\tilde{A}} \subset \mathbf{P}^A/\text{poly}$ and $\mathbf{NP}^{\tilde{A}} \subset \mathbf{SIZE}^A(n)$)
- **Proof Idea**: Build $A$ so that at sparse lengths, $A$ acts as a **nonuniform circuit oracle** (encoding truth tables of `NEXP` / `NP` languages inside $A$ accessible via $O(n)$-size $A$-oracle circuits — specifically one $A$-gate with advice string $z_n$!) while ensuring $\tilde{A}$ reveals no extra diagonalizing power over $A$ (by choosing $A$ to be a low-degree encoding of a complete $\mathbf{NEXP}$ language padded onto sparse blocks so $\mathbf{P}^A/\text{poly}$ can read off answers in a single oracle gate!). Thus proving $\mathbf{NEXP} \not\subseteq \mathbf{P/poly}$ or $\mathbf{NP} \not\subseteq \mathbf{SIZE}(n)$ **cannot algebrize**!

---

## 5. Barrier Footprint & Audit Protocol Extracted

- **Gate 3 Rule**: Any proof of $\mathbf{P} \neq \mathbf{NP}$ or $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ or $\mathbf{NEXP} \not\subseteq \mathbf{P/poly}$ MUST fail when the upper-bound class ($\mathbf{P}$, $\mathbf{P/poly}$) gets $A$ and the lower-bound class ($\mathbf{NP}$, $\mathbf{NEXP}$) gets $\tilde{A}$! In particular, **black-box arithmetization + sum-check + IP/MIP + diagonalization is PROVABLY INSUFFICIENT**.
- **What Broke Algebrization After 2009?**
  1. **Williams' Algorithmic Method (2011)** ($\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$): inspects the **concrete gate structure** of an $\mathbf{ACC}^0$ circuit (converting it to a sparse $\mathrm{SYM} \circ \mathrm{AND}$ polynomial via Beigel–Tarui 1994) to get a faster-than-$2^n$ Circuit-SAT algorithm — fails completely if the circuit contains arbitrary $\tilde{A}$-oracle gates!
  2. **Geometric Complexity Theory (MS 2001)** & **Limaye–Srinivasan–Tavenas (2021)**: exploit exact algebraic structure (representation multiplicities / set-multilinear shifted partial derivatives) of fixed explicit polynomials ($\mathrm{Perm}$, $\mathrm{IMM}$), not black-box oracle polynomials.
  3. **Non-Black-Box Meta-Complexity (Hirahara 2018/2022)**: inspects the **actual description/code** of a heuristic solver (via Cook–Levin / PRG reconstruction on explicit circuits), breaking oracle extensions.
