# Phase 3 Pillar 4 — Line-by-Line Synthesis: Propositional Proof Complexity & Lifting Theorems

- **Papers Audited**:
  - `CookReckhow1979`: S. A. Cook & R. A. Reckhow, *The relative efficiency of propositional proof systems*, J. Symbolic Logic 44(1):36–50, 1979 (`doi:10.2307/2273702`).
  - `Haken1985`: A. Haken, *The intractability of resolution*, Theoretical Computer Science 39:297–308, 1985 (`doi:10.1016/0304-3975(85)90144-6`).
  - `GPW2018`: M. Göös, T. Pitassi & T. Watson, *Deterministic communication vs. partition number*, SIAM J. Comput. 47(6):2435–2450, 2018 (FOCS 2015) & *Query-to-communication lifting for BPP*, FOCS 2017 / SIAM J. Comput. 2020.
  - `GGKS2020`: A. Garg, M. Göös, P. Kamath & D. Sokolov, *Monotone circuit lower bounds from resolution*, Theory of Computing 16(13):1–30, 2020 (STOC 2018, `doi:10.1145/3188745.3188838`, verified).
- **Pillar**: Propositional Proof Complexity & Lifting Theorems
- **Status**: Verified Line-by-Line (Bottlenecks Extracted)

---

## 1. Core Thesis

**Cook & Reckhow (1979)** recast $\mathbf{NP} \neq \mathbf{coNP}$ (which immediately implies $\mathbf{P} \neq \mathbf{NP}$!) as a **progressive ladder of propositional proof-length lower bounds**:
$$\mathbf{NP} = \mathbf{coNP} \iff \exists \text{ a polynomially bounded propositional proof system } P.$$
Thus proving superpolynomial refutation-size lower bounds for stronger and stronger proof systems ($\text{Resolution} \to \text{Cutting Planes} \to \text{Polynomial Calculus} \to \mathbf{AC}^0\text{-Frege} \to \mathbf{TC}^0\text{-Frege} \to \text{Frege} \to \text{Extended Frege}$) marches directly toward $\mathbf{NP} \neq \mathbf{coNP}$ (hence $\mathbf{P} \neq \mathbf{NP}$!).

**Lifting Theorems (`GPW2018`, `GGKS2020`)** provide a systematic compiler converting elementary **query / Resolution width** lower bounds into **communication complexity**, **monotone circuit**, and **Cutting Planes** lower bounds!

---

## 2. Exact Technical Architecture (Dependency DAG)

```mermaid
flowchart TD
    CR["Cook-Reckhow (1979):<br/>NP = coNP <==> Exists Poly-Bounded Proof System"] --> Ladder["Proof System Hierarchy:<br/>Resolution < CP / PC / AC^0-Frege << TC^0-Frege <= Frege <= EF"]
    Haken["Haken (1985) + Ben-Sasson-Wigderson (2001):<br/>PHP_n & Tseitin Expanders Require Resolution Width Omega(n) ==> Size 2^(Omega(n))"] --> Lift["DAG-Like Query-to-Communication Lifting<br/>(GPW 2018, GGKS 2020)"]
    Lift --> Mon["Exponential Monotone Circuit LBs (even for 3XOR-SAT in NC^2!)<br/>& Cutting Planes Refutation LBs"]
    Mon --> Wall1["BOTTLENECK P-1: Monotone -> Non-Monotone Wall<br/>(Karchmer-Wigderson / Rectangle-DAGs vs General Circuits)"]
    Ladder --> Wall2["BOTTLENECK P-2: The AC^0-Frege -> TC^0-Frege Wall<br/>(Switching Lemma Dies at Counting / Majority!)"]
    Wall2 --> Wall3["BOTTLENECK P-3: Proof Complexity Meets Natural Proofs<br/>(Feasible Interpolation Fails for Frege Under Crypto!)"]
```

---

## 3. Line-by-Line Audit of the Four Pillars

### A. `CookReckhow1979` — Propositional Proof Systems & $\mathbf{NP} =? \mathbf{coNP}$
- **Definition**: A **propositional proof system (pps)** is a polynomial-time computable **surjection** $f : \{0,1\}^* \twoheadrightarrow \mathrm{TAUT}$. A string $\pi$ with $f(\pi) = \phi$ is an $f$-proof of tautology $\phi$. $f$ is **polynomially bounded** iff $\exists$ polynomial $p$ such that $\forall \phi \in \mathrm{TAUT},\; \exists \pi,\; |\pi| \le p(|\phi|) \land f(\pi) = \phi$.
- **Theorem (Cook–Reckhow 1979, Prop. 1.5)**:
  $$\mathbf{NP} = \mathbf{coNP} \iff \exists \text{ a polynomially bounded propositional proof system } f.$$
  - *Proof ($\Rightarrow$)*: If $\mathbf{NP} = \mathbf{coNP}$, then $\mathrm{TAUT} \in \mathbf{NP}$, so $\exists$ poly-time verifier $V(\phi, \pi)$ accepting iff $\phi \in \mathrm{TAUT}$ for some $|\pi| \le p(|\phi|)$. Define $f(\langle \phi, \pi \rangle) := \phi$ if $V(\phi, \pi) = 1$, else a fixed trivial tautology $x_1 \vee \neg x_1$. Clearly $f$ is a poly-time surjection onto $\mathrm{TAUT}$ and polynomially bounded!
  - *Proof ($\Leftarrow$)*: If $f$ is a polynomially bounded pps, then $\phi \in \mathrm{TAUT} \iff \exists \pi \in \{0,1\}^{\le p(|\phi|)},\; f(\pi) = \phi$, putting $\mathrm{TAUT} \in \mathbf{NP} \implies \mathbf{coNP} \subseteq \mathbf{NP} \implies \mathbf{NP} = \mathbf{coNP}$. $\blacksquare$
- **p-Simulation Hierarchy**: Resolution $\le_p$ Cutting Planes / Polynomial Calculus $\le_p$ $\mathbf{AC}^0$-Frege $\le_p$ $\mathbf{TC}^0$-Frege $\le_p$ Frege (lines = $\mathbf{NC}^1$ formulas) $\le_p$ Extended Frege (lines = $\mathbf{P/poly}$ circuits, equivalent to adding Tseitin extension variables $y \leftrightarrow A \circ B$!).

### B. `Haken1985` & Ben-Sasson–Wigderson (2001) — Resolution Intractability
- **Exact Statement (`Haken1985`)**: Any Resolution refutation of the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$ ($n+1$ pigeons into $n$ holes) requires size $2^{\Omega(n)}$.
- **Unified Width–Size Engine (Ben-Sasson & Wigderson 2001)**:
  For any unsatisfiable $k$-CNF $F$ on $N$ variables, minimum Resolution size $S(F)$ and minimum clause width $w(F)$ satisfy:
  $$S(F) \ge \exp\!\left(\Omega\!\left(\frac{(w(F) - k)^2}{N}\right)\right).$$
  - *Proof idea*: Restrict variables randomly/iteratively to kill all "fat" clauses of width $> w^*$; if $S$ is small, killing all fat clauses leaves a narrow refutation of width $\le w^*$, contradicting the expansion-based width lower bound $w(F) = \Omega(n)$ (e.g., on Tseitin tautologies over 3-regular expander graphs)!
- **Crucial P-Sanity Observation**: $\mathrm{PHP}_n^{n+1}$ has **polynomial-size proofs in Cutting Planes** (just sum the linear inequalities $\sum_j x_{i,j} \ge 1$ and $\sum_i x_{i,j} \le 1$ to get $n+1 \le n$!) AND in **$\mathbf{TC}^0$-Frege** (which can count!). Thus Resolution lower bounds exploit the inability of Resolution to count!

### C. `GPW2018` & `GGKS2020` — Query-to-Communication Lifting & Monotone Circuit Lower Bounds
- **Core Lifting Paradigm (`GPW2018`)**: Take a simple query problem $f : \{0,1\}^n \to \{0,1\}$ (or CNF search problem $S_F$ for an unsatisfiable CNF $F$) and compose each coordinate $i \in [n]$ with a small 2-party **indexing gadget** $g_m : [m] \times \{0,1\}^m \to \{0,1\}$, $g_m(x_i, y_i) = (y_i)_{x_i}$ (gadget size $m = n^{\Delta}$ for a constant $\Delta$).
  - **Theorem (`GPW2018`)**: Deterministic (and randomized `BPP`) communication complexity of $f \circ g_m^n$ equals $\Theta(\text{Query}(f) \cdot \log m)$!
- **DAG-Like Lifting (`GGKS2020`, Theory of Computing 2020, STOC 2018)**:
  - **Exact Correspondence**: A monotone circuit computing a function $h$ is *literally equivalent* (via Karchmer–Wigderson 1990 / Razborov 1995) to a **DAG-like communication protocol** (rectangle-DAG) solving the monotone KW relation! Similarly, a Cutting Planes refutation corresponds to a **triangle-DAG** (monotone real circuit)!
  - **Main Theorem (`GGKS2020`, Theorem 3.1)**: For ANY unsatisfiable CNF $F$ on $n$ variables with Resolution width lower bound $w(F)$, the gadget-lifted search problem $S_F \circ g_m^n$ ($m = n^\Delta$) requires **rectangle-DAG (and triangle-DAG) size $n^{\Omega(w(F))}$**!
  - **Striking Corollary (`GGKS2020`, Corollary 3.2)**: Applying DAG-lifting to Tseitin / `3XOR-SAT` (which is in $\mathbf{NC}^2 \subseteq \mathbf{P}$, yet has Resolution width $\Omega(n)$!) immediately proves an **exponential monotone circuit lower bound** $2^{N^\varepsilon}$ for a problem in $\mathbf{NC}^2$ — AND exponential Cutting Planes lower bounds!
  - **CRITICAL $\mathbf{P}$-SANITY LESSON**: Look at `Corollary 3.2`! `3XOR-SAT` is IN $\mathbf{P}$ (indeed $\mathbf{NC}^2$), yet requires **exponential monotone circuits**! Any lifting theorem targeting monotone circuits / rectangle-DAGs CANNOT distinguish $\mathbf{NP}$-complete problems from $\mathbf{P}$ problems like `XOR-SAT` or `PERFECT-MATCHING` (Razborov 1985 proved $\mathrm{MATCHING}$ requires superpolynomial monotone circuits!)!

---

## 4. Exact Technical Bottlenecks Extracted

1. **Bottleneck P-1 (The $\mathbf{AC}^0$-Frege $\to \mathbf{TC}^0$-Frege Wall)**:
   - Exponential lower bounds exist for $\mathbf{AC}^0$-Frege (Ajtai 1988, Pitassi–Beame–Impagliazzo 1993, Krajíček–Pudlák–Woods 1995) using **Håstad's Switching Lemma** — which is blocked at $\mathbf{TC}^0$ for the **exact same reason** as Boolean circuit complexity (counting / majority gates destroy random restrictions!).
   - We have **ZERO** superpolynomial proof-length lower bounds for $\mathbf{TC}^0$-Frege, Frege, or Extended Frege on *any* tautology family!
2. **Bottleneck P-2 (The Feasible Interpolation Barrier — Krajíček 1997 / Bonet–Pitassi–Raz 2000)**:
   - Weak proof systems (Resolution, Cutting Planes) satisfy **Feasible Interpolation** (short refutations of $A(x, y) \wedge B(x, z)$ yield small circuits separating $A$ from $B$), which is how monotone/general circuit bounds give proof bounds.
   - **HOWEVER**, Bonet–Pitassi–Raz (2000) proved that **$\mathbf{TC}^0$-Frege and Frege DO NOT have feasible interpolation** assuming Blum integers / factoring / Diffie–Hellman are hard! Thus feasible interpolation dies at $\mathbf{TC}^0$-Frege — mirroring the exact Naor–Reingold $\mathbf{TC}^0$ Natural Proofs wall!
3. **Bottleneck P-3 (Lifting Stuck at Monotone / 2-Party Models — `GGKS2020` Section 9–10)**:
   - `GGKS2020` explicitly notes two open barriers:
     (a) **Block-diagonal / Intersection of 2 triangles**: DAG-lifting works for rectangles (monotone circuits) and triangles (Cutting Planes), but fails even for **intersections of 2 triangles** (let alone general non-monotone circuits or $\mathbf{TC}^0$-Frege lines!).
     (b) **Number-On-Forehead (NOF) multiparty lifting**: Reaching $\mathbf{ACC}^0$ or $\mathbf{TC}^0$ via communication complexity requires $\omega(\log n)$-party NOF lower bounds, where NO general lifting theorem is known even in the tree-like setting!
   - **P-Sanity Trap**: Monotone lifting separates `3XOR-SAT` ($\in \mathbf{NC}^2$) and `MATCHING` ($\in \mathbf{P}$) from monotone circuits — proving it **fails Gate 4 ($\mathbf{P}$-Sanity)** unless fundamentally transformed into a non-monotone / uniform proof-complexity argument!
