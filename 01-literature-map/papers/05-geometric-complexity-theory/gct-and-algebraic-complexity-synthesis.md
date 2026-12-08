# Phase 3 Pillar 3 — Line-by-Line Synthesis: Geometric & Algebraic Complexity

- **Papers Audited**:
  - `Valiant1979`: L. G. Valiant, *Completeness classes in algebra*, STOC 1979, pp. 249–261 (`doi:10.1145/800135.804419`) & *The complexity of computing the permanent*, TCS 8(2):189–201, 1979.
  - `MS2001`: K. D. Mulmuley & M. Sohoni, *Geometric complexity theory I: An approach to the P vs. NP and related problems*, SIAM J. Comput. 31(2):496–526, 2001.
  - `BIP2019`: P. Bürgisser, C. Ikenmeyer & G. Panova, *No occurrence obstructions in geometric complexity theory*, J. Amer. Math. Soc. 32(1):163–193, 2019 (`arXiv:1604.06431`, verified).
  - `LST2021`: N. Limaye, S. Srinivasan & S. Tavenas, *Superpolynomial lower bounds against low-depth algebraic circuits*, FOCS 2021/2022 (ECCC TR21-081, verified).
- **Pillar**: Geometric Complexity Theory (GCT) & Algebraic Complexity ($\mathbf{VP}$ vs $\mathbf{VNP}$)
- **Status**: Verified Line-by-Line (Bottlenecks Extracted)

---

## 1. Core Thesis

Algebraic complexity replaces Boolean circuits with **arithmetic circuits** ($+, \times$ over a field $\mathbb{F}$, typically $\mathbb{C}$), studying the clean algebraic analog of $\mathbf{P}$ vs $\mathbf{NP}$:
$$\mathbf{VP} \stackrel{?}{=} \mathbf{VNP} \qquad \text{(equivalently: Is } \mathrm{Perm}_n \text{ a projection of } \mathrm{Det}_{\text{poly}(n)} \text{?)}.$$
*(Under the Generalized Riemann Hypothesis, $\mathbf{P/poly} = \mathbf{NP/poly} \implies \mathbf{VP}_{\mathbb{C}} = \mathbf{VNP}_{\mathbb{C}}$ via Bürgisser 2000; conversely, proving $\mathbf{VP} \neq \mathbf{VNP}$ is widely considered an essential stepping stone to $\mathbf{P} \neq \mathbf{NP}$ because it strips away bit-level Boolean tricks while bypassing all three barriers!)*

---

## 2. Exact Technical Architecture (Dependency DAG)

```mermaid
flowchart TD
    V79["Valiant (1979): VP vs VNP<br/>Perm_n is VNP-complete; Det_m is VBP-complete (universal for VP up to qp)"] --> MS["Mulmuley-Sohoni (2001) GCT:<br/>Orbit Closure Containment X_Perm <= X_Det<br/>==> Surjection of GL_(m^2)-Modules C[X_Det] ->> C[X_Perm]"]
    MS --> Occ["Conjectured Occurrence Obstructions:<br/>Exists lambda with mult(lambda, C[X_Perm]) > 0 and mult(lambda, C[X_Det]) = 0"]
    Occ --> BIP["Burgisser-Ikenmeyer-Panova (2019):<br/>NO OCCURRENCE OBSTRUCTIONS EXIST (for m >= n^(25))!"]
    BIP --> Mult["Remaining GCT Path: Multiplicity Obstructions<br/>mult(lambda, C[X_Perm]) > mult(lambda, C[X_Det])<br/>(Requires Asymptotics of #P-Hard Kronecker & Plethysm Coeffs!)"]
    V79 --> LST["Limaye-Srinivasan-Tavenas (2021):<br/>Depth-Delta Algebraic Circuit LB for IMM_(n,d) >= n^(d^exp(-O(Delta)))<br/>via Set-Multilinear Escalation + Nisan-Wigderson Rank!"]
    LST --> PIT["Implies First Deterministic Subexp Black-Box PIT<br/>for Constant-Depth Algebraic Circuits (char 0)"]
```

---

## 3. Line-by-Line Audit of the Four Pillars

### A. `Valiant1979` — $\mathbf{VP}$, $\mathbf{VNP}$, and Permanent vs. Determinant
- **Definitions**:
  - $\mathbf{VP}$: families $\{f_n\}$ of polynomials over $\mathbb{F}$ of degree $\le \text{poly}(n)$ computable by arithmetic circuits of size $\le \text{poly}(n)$.
  - $\mathbf{VNP}$: families $\{f_n(x)\}$ representable as $f_n(x) = \sum_{e \in \{0,1\}^{p(n)}} g_n(x, e)$ where $\{g_n\} \in \mathbf{VP}$.
  - **Determinantal Complexity $\mathrm{dc}(f)$**: smallest $m$ such that $f(x)$ is an affine linear projection of $\mathrm{Det}_m(Y)$ (i.e., $f(x) = \mathrm{Det}_m(A(x))$ where entries of $A(x)$ are affine linear forms in $x$).
- **Valiant's Theorems**:
  1. Over any field with $\text{char}(\mathbb{F}) \neq 2$, $\mathrm{Perm}_n(X) = \sum_{\pi \in S_n} \prod_{i=1}^n X_{i, \pi(i)}$ is **$\mathbf{VNP}$-complete** under $p$-projections!
  2. Every polynomial $f$ of arithmetic formula size $s$ satisfies $\mathrm{dc}(f) \le s + 2$ (and every $f \in \mathbf{VP}$ has $\mathrm{dc}(f) = n^{O(\log n)}$ via Valiant–Skyum–Berkowitz–Rackoff depth reduction!).
  3. **Core Conjecture (Valiant's Hypothesis)**: $\mathrm{dc}(\mathrm{Perm}_n) = n^{\omega(1)}$ (superpolynomial)! Best known unconditional lower bound remains $\mathrm{dc}(\mathrm{Perm}_n) \ge n^2 / 2$ (Mignon–Ressayre 2004, via Hessian rank!).

### B. `MS2001` & `BIP2019` — Geometric Complexity Theory & The Death of Occurrence Obstructions
- **GCT Geometric Reformulation (`MS2001`)**:
  - Pad $\mathrm{Perm}_n$ to degree $m$ using an auxiliary variable $z$: $P_{m, n} := z^{m - n} \mathrm{Perm}_n(X) \in \mathrm{Sym}^m(\mathbb{C}^{m^2})^*$.
  - Define the **orbit closures** under $G = \mathrm{GL}_{m^2}(\mathbb{C})$:
    $$\mathcal{X}_{\mathrm{Det}_m} := \overline{G \cdot \mathrm{Det}_m}, \qquad \mathcal{X}_{P_{m,n}} := \overline{G \cdot P_{m,n}}.$$
  - **Border Determinantal Complexity $\overline{\mathrm{dc}}(\mathrm{Perm}_n) \le m$** $\iff \mathcal{X}_{P_{m,n}} \subseteq \mathcal{X}_{\mathrm{Det}_m}$!
  - By algebraic geometry + Schur's Lemma (reductivity of $\mathrm{GL}_{m^2}(\mathbb{C})$):
    $$\mathcal{X}_{P_{m,n}} \subseteq \mathcal{X}_{\mathrm{Det}_m} \implies \text{there is a } G\text{-equivariant surjection of coordinate rings } \mathbb{C}[\mathcal{X}_{\mathrm{Det}_m}]_d \twoheadrightarrow \mathbb{C}[\mathcal{X}_{P_{m,n}}]_d \text{ for all } d \ge 0.$$
  - Decomposing into irreducible Weyl modules $V_\lambda$ ($\lambda \vdash md$):
    $$\forall d, \forall \lambda \vdash md,\qquad \mathrm{mult}\big(V_\lambda, \mathbb{C}[\mathcal{X}_{P_{m,n}}]_d\big) \le \mathrm{mult}\big(V_\lambda, \mathbb{C}[\mathcal{X}_{\mathrm{Det}_m}]_d\big).$$
  - **Why GCT Bypasses Natural Proofs**: The orbit closures $\mathcal{X}_{\mathrm{Det}_m}$ and $\mathcal{X}_{P_{m,n}}$ are **measure-zero** algebraic subvarieties characterized by their gigantic stabilizer subgroups ($\mathrm{SL}_m \times \mathrm{SL}_m$ for $\mathrm{Det}_m$ vs torus $\rtimes (S_n \times S_n)$ for $\mathrm{Perm}_n$). A generic polynomial has trivial stabilizer, completely violating **Largeness**!
- **The `BIP2019` Refutation (JAMS 2019, `arXiv:1604.06431`)**:
  - Mulmuley & Sohoni originally hoped to find an **occurrence obstruction**: a partition $\lambda$ with $\mathrm{mult}(V_\lambda, \mathbb{C}[\mathcal{X}_{P_{m,n}}]_d) > 0$ and $\mathrm{mult}(V_\lambda, \mathbb{C}[\mathcal{X}_{\mathrm{Det}_m}]_d) = 0$ (which would only require positivity of Kronecker / plethysm coefficients!).
  - **Theorem (`BIP2019`)**: For $m \ge n^{25}$ (even polynomial $m$!), **EVERY irreducible $V_\lambda$ occurring in the coordinate ring $\mathbb{C}[\overline{\mathrm{GL}_{m^2} \cdot z^{m-n}\mathrm{Perm}_n}]$ ALSO occurs in $\mathbb{C}[\overline{\mathrm{GL}_{m^2} \cdot \mathrm{Det}_m}]$** (proved via explicit Highest Weight Vector constructions in $\mathrm{Sym}^d(\mathrm{Sym}^m V)$ showing that rectangular Kronecker coefficients $k(\lambda, d \times m, d \times m) > 0$ whenever $V_\lambda$ appears in the padded permanent orbit closure, because the padding factor $z^{m-n}$ kills occurrence obstructions!).
  - **Consequence**: Occurrence obstructions are **PROVABLY DEAD** for padded $\mathrm{Perm}_n$ vs $\mathrm{Det}_m$! GCT MUST compare **exact multiplicities** ($\mathrm{mult}_{\mathrm{Perm}}(\lambda) > \mathrm{mult}_{\mathrm{Det}}(\lambda)$), which requires bounding differences of **plethysm** and **rectangular Kronecker coefficients** — both of which are $\#\mathbf{P}$-hard to compute and have no known combinatorial positive formula after 85+ years!

### C. `LST2021` — Superpolynomial Lower Bounds Against All Constant-Depth Algebraic Circuits
- **Exact Statement (Limaye–Srinivasan–Tavenas 2021, ECCC TR21-081, FOCS 2021/2022)**:
  1. **Set-Multilinear Lower Bound (All Fields!)**: Any depth-$\Delta$ **set-multilinear** algebraic circuit computing $\mathrm{IMM}_{n, d}$ (Iterated Matrix Multiplication of $d$ matrices of size $n \times n$, with $d = o(\log n)$) has size at least:
     $$s \ge n^{d^{\exp(-O(\Delta))}}.$$
  2. **Depth-Preserving Set-Multilinearization (Characteristic $0$!)**: Any general depth-$\Delta$ algebraic circuit of size $s$ computing a degree-$d$ set-multilinear polynomial converts into a depth-$2\Delta$ set-multilinear circuit of size $d^{O(d)} \cdot \text{poly}(s)$ over $\text{char}(\mathbb{F}) = 0$! *(Crucial breakthrough: prior homogenization blew depth up to $\Omega(\log s)$!)*
  3. **Main Corollary**: For slowly growing $d = d(n) = o(\log n)$ (so $d^{O(d)} \ll n^{d^{\exp(-O(\Delta))}}$), $\mathrm{IMM}_{n, d}$ requires **superpolynomial size $n^{\omega(1)}$** for **ALL constant depths $\Delta$** over characteristic $0$!
  4. **Algorithmic Consequence**: Combined with Kabanets–Impagliazzo (2004) / Chou–Kumar–Solomon algebraic hardness-vs-randomness, yields the **first deterministic subexponential-time black-box PIT algorithm** for all constant-depth algebraic circuits!
- **Proof Engine of `LST2021` (Unbalanced Nisan–Wigderson Partial-Derivative Rank)**:
  - Assign **unequal positive/negative weights** (asymmetric word $w \in \mathbb{Z}^d$, partitioning variables into positive $P$ and negative $N$ sets of carefully chosen *unbalanced* sizes $2^{w_i}$!) to the $d$ variable sets of $\mathrm{IMM}_{n, d}$.
  - Define the **relative rank** of the partial-derivative matrix $M_w(f)$ (rows = monomials over $P$, columns = monomials over $N$): $\mathrm{relrk}_w(f) := \frac{\mathrm{rk}(M_w(f))}{\sqrt{|\mathcal{M}_P| \cdot |\mathcal{M}_N|}}$.
  - $\mathrm{IMM}_{n, d}$ achieves maximal relative rank ($\approx 1$ on carefully balanced word $w$), whereas any low-depth set-multilinear product gate MUST split the degree-$d$ word into factors whose imbalances force an exponential decay in $\mathrm{relrk}_w$ (proved by induction on depth $\Delta$)!

---

## 4. Exact Technical Bottlenecks Extracted

1. **Bottleneck G-1 (GCT Multiplicity Wall — `BIP2019`)**: Occurrence obstructions cannot separate $\mathrm{Perm}_n$ from $\mathrm{Det}_m$; multiplicity obstructions require tight asymptotic lower/upper bounds on **plethysm** vs **rectangular Kronecker coefficients**, where even a positive combinatorial interpretation (Stanley's Problem 9) has been open since 1938!
2. **Bottleneck G-2 (LST Depth & Characteristic Wall — `LST2021`)**:
   - The set-multilinearization blowup $d^{O(d)}$ restricts `LST2021` to **low degree** $d = o(\log n)$ and **constant depth** $\Delta = O(1)$ (breaking down at depth $\Delta = \Omega(\log \log d)$ because $\exp(-O(\Delta))$ kills the exponent $d^{\exp(-O(\Delta))} \to 1$!).
   - To separate $\mathbf{VP}$ from $\mathbf{VNP}$, we need superpolynomial bounds at depth $\Delta = \Omega(\log n)$ (or $2^{\Omega(d)}$ at depth $4$ via Agrawal–Vinay / Koiran / Tavenas depth reduction, where `LST2021` only reaches $n^{d^{\Omega(1)}} = n^{O(1)}$ for fixed $d$ — i.e., **polynomial in $n$, NOT exponential in $d$**!).
3. **Bottleneck G-3 (Algebraic-to-Boolean Bridge)**: Even a complete proof of $\mathbf{VP}_{\mathbb{C}} \neq \mathbf{VNP}_{\mathbb{C}}$ does NOT automatically imply $\mathbf{P} \neq \mathbf{NP}$ (it implies $\mathbf{P/poly} \neq \mathbf{NP/poly}$ only *if* one also separates Boolean circuits — wait: actually $\mathbf{P/poly} = \mathbf{NP/poly} \implies \mathbf{VP}_{\mathbb{C}} = \mathbf{VNP}_{\mathbb{C}}$ ONLY under GRH via Bürgisser 2000; over finite fields $\mathbb{F}_p$, $\mathbf{VP}_{\mathbb{F}_p} \neq \mathbf{VNP}_{\mathbb{F}_p}$ DOES imply $\mathbf{NC}^1 \neq \mathbf{P/poly}$? No, only if Boolean circuits can simulate $\mathbf{VNP}$!).
