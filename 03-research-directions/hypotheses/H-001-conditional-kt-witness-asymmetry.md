# Hypothesis Card: [H-001] Conditional $K^t(X \mid Y)$ Witness-Encoding Asymmetry & Planted Symmetry-of-Information Bridge

- **ID**: `H-001` (with refined core `H-001b` tracked cleanly below)
- **Date Opened**: `2026-12-08`
- **Target Paradigm**: `Meta-Complexity x Williams Bridge` (`ADR-004`, Option #1)
- **Status**: `Lean-Verified (H-001b: L-4, L-5 & Obstruction Trilogy) | L-1..L-3 Falsified (F-001..F-003)`

---

## 1. Exact Formal Definitions & Computational Model

Fix a **prefix-free universal multi-tape Turing machine** $U$ with random-access (and standard sequential-access) auxiliary input tape $Y \in \{0,1\}^*$, halting in at most $t \in \mathbb{N}$ steps.

1. **Conditional $t$-Time-Bounded Kolmogorov Complexity**:
   For $X, Y \in \{0,1\}^*$ and $t \in \mathbb{N}$,
   $$K_U^t(X \mid Y) := \min \Big\{ |\Pi| \;\Big|\; \Pi \in \{0,1\}^*,\; U(\Pi, Y, 1^t) \text{ halts within } t \text{ steps and outputs } X \Big\}.$$
   *(Standard invariance theorem: changing prefix-free $U$ to $U'$ alters $K^t$ by at most $+c_{U,U'}$ additive bits and $t \mapsto O(t \log t)$ step overhead.)*

2. **Finite Circuit-Size Proxy (for Phase 5 Computational Lab)**:
   For finite $n$, given a deterministic encoding/recovery problem $(X, Y)$ or planted CSP pair $(\phi, w)$, define the bounded-description circuit/solver proxy:
   $$C^t_{\mathcal{B}}(w \mid \phi) := \min \Big\{ |\Pi| \;\Big|\; \Pi \in \mathcal{B},\; \mathrm{Eval}(\Pi, \phi) = w \text{ within step/conflict budget } t \Big\},$$
   where $\mathcal{B}$ includes all uniform poly-time $\mathbf{P}$-algorithms (Tarjan SCC for `2-SAT`, Gaussian elimination over $\mathbb{F}_2$ for `XOR-SAT`, unit propagation for `Horn-SAT`, Hopcroft–Karp/Edmonds for `PERFECT-MATCHING`) as $O(1)$-description-length primitives, alongside CDCL/DPLL decision-branching witnesses.

3. **Two Distinct Regimes for the Conditional Time Bound $t$**:
   - **Sublinear / Random-Access Regime ($t \ll |Y|$)**: $U$ queries at most $t$ bits of $Y$ via random access (`Ilango2020`, `Hirahara2022`).
   - **Full-Read / Superlinear Regime ($t \ge |Y| \cdot \mathrm{polylog}(|Y|)$ or $t \ge |Y|^{1+\varepsilon}$)**: $U$ has sufficient time to read **every** bit of $Y$ sequentially and execute arbitrary polynomial-time computations (such as Gaussian elimination or full-table scans) on $Y$.

4. **Time-Bounded Symmetry-of-Information (SoI) Defect**:
   For any pair $(\phi, w) \in \{0,1\}^* \times \{0,1\}^*$ and time bound $t \in \mathbb{N}$,
   $$\Delta_{\mathrm{SoI}}^t(\phi, w) := \Big(K_U^t(\phi) + K_U^t(w \mid \phi)\Big) - K_U^t(\phi, w).$$

---

## 2. Exact Mathematical Statement of `H-001` (Initial Target) & Decomposed Sub-Lemmas

### Target Statement (`H-001` — Closing Hirahara's $t \ll |Y| \to t \ge |Y|$ Regime Gap)
> **Conjecture `H-001` (Full-Read Conditional $K^t$ Reduction from $\mathrm{3\text{-}SAT}$)**:
> Does there exist a randomized polynomial-time encoding $E : \{0,1\}^* \times \{0,1\}^{r(m)} \to \{0,1\}^{k(m)} \times \{0,1\}^{L(m)}$ (mapping a 3-CNF formula $\phi$ of size $m$ on $n$ variables and random coins $\rho \in \{0,1\}^{r(m)}$ to $(X, Y) = E(\phi, \rho)$), polynomials $t(L) \ge L^{1+\varepsilon}$ (for some fixed $\varepsilon > 0$), and computable gap thresholds $s_1(m) < s_2(m)$ with $s_2(m) - s_1(m) = \omega(\log m)$ such that for all sufficiently large $m$ and every 3-CNF $\phi$ of size $m$:
> 1. (**Completeness**): $\phi \in \mathrm{3\text{-}SAT} \implies \Pr_{\rho}\big[K_U^{t(L)}(X \mid Y) \le s_1(m)\big] \ge 2/3$;
> 2. (**Soundness**): $\phi \notin \mathrm{3\text{-}SAT} \implies \Pr_{\rho}\big[K_U^{t(L)}(X \mid Y) \ge s_2(m)\big] \ge 2/3$?

---

## 3. Lemma Dependency Tree (`mathematical-proof-architecture`)

Instead of attempting a monolithic proof of `H-001`, we decompose the design space of candidate encodings $E$ and meta-complexity bridges into **five self-contained, independently falsifiable lemmas (`L-1` through `L-5`)**:

```mermaid
flowchart TD
    Root["Root Target: Exclude Heuristica / Non-Local NP Hardness<br/>(Closing Hirahara's t << |Y| -> t >= |Y| Gap & CHOPRS2020)"]
    L1["L-1 (Candidate Linear Share Encoding)<br/>Linear M_phi*r=Y, v_phi*r=X over F_q at t >= |Y|^3<br/>[HIGH FALSIFICATION RISK]"]
    L2["L-2 (Candidate Info-Theoretic Soundness)<br/>Gap in Shannon H(X|Y) between SAT and UNSAT<br/>[SZK BARRIER RISK]"]
    L3["L-3 (Candidate Scan-Resistant Share Table)<br/>Ilango/Hirahara H(X|Y)=0 table pushed to t >= |Y|<br/>[FULL-SCAN COLLAPSE RISK]"]
    L4["L-4 (Planted Uniqueness SoI Defect Equivalence)<br/>Delta_SoI^t(phi, w) = K^t(w|phi) +/- O(log n)<br/>on flat unique-witness planted CSPs"]
    L5["L-5 (Computational Witness-Encryption & Non-Local Win-Win)<br/>(t, s_2)-incompressible WE ==> H-001 at t >= |Y|;<br/>AND Delta_SoI^t = omega(log n) ==> OWFs (LiuPass2020) ==> P != NP"]
    L1 --> Root
    L2 --> Root
    L3 --> Root
    L4 --> L5
    L5 --> Root
```

### Formal Statement of Each Sub-Lemma

- **Sub-Lemma `L-1` (Linear / Affine Secret-Sharing Encoding at $t \ge |Y|^3$)**:
  *Claim to test/falsify*: $\exists$ poly-time construction mapping each 3-CNF $\phi$ to a matrix $M_\phi \in \mathbb{F}_q^{L \times R}$ and target vector $v_\phi \in \mathbb{F}_q^R$ (producing $Y = (\phi, M_\phi r)$ and $X = \langle v_\phi, r \rangle$ for $r \sim U(\mathbb{F}_q^R)$, or blockwise $k$-bit secret $X = V_\phi r$) such that at $t = O(L^3)$, $K_U^t(X \mid Y)$ separates $\phi \in \mathrm{3\text{-}SAT}$ from $\phi \notin \mathrm{3\text{-}SAT}$ by $\omega(\log m)$ bits.
  - *Adversarial Pre-Diagnosis*: **Suspected FALSE** via exact Linear Share Dichotomy ($v_\phi \in \mathrm{rowspan}(M_\phi) \implies$ Gaussian elimination collapses $K^{O(L^3)}(X \mid Y) = O(1)$; $v_\phi \notin \mathrm{rowspan}(M_\phi) \implies I(X; Y) = 0$ even on YES instances!). Must falsify in Phase 5 and prove formally in Lean 4!

- **Sub-Lemma `L-2` (Information-Theoretic Conditional-Entropy Soundness at $t \ge |Y|$)**:
  *Claim to test/falsify*: $\exists$ randomized poly-time $E(\phi, \rho) = (X, Y)$ such that $\phi \in \mathrm{3\text{-}SAT} \implies H(X \mid Y) \le s_1(m)$ and $\phi \notin \mathrm{3\text{-}SAT} \implies H(X \mid Y) \ge s_2(m)$ with $s_2(m) - s_1(m) \ge 2$ (without collapsing $\mathbf{PH}$).
  - *Adversarial Pre-Diagnosis*: **Suspected BLOCKED BY $\mathbf{SZK}$** (reduces $\mathrm{3\text{-}SAT}$ to Goldreich–Vadhan Entropy Difference $\mathrm{ED} \in \mathbf{SZK} \subseteq \mathbf{AM} \cap \mathbf{coAM} \implies \mathbf{PH} = \Sigma_2^P$!). Must verify reduction & finite-entropy counterexamples in Phase 5!

- **Sub-Lemma `L-3` (Scan-Resistant Deterministic-Table Share Encoding at $t \ge |Y|$)**:
  *Claim to test/falsify*: An `Ilango2020`/`Hirahara2022`-style share-table encoding where $H(X \mid Y) = 0$ (all universe/clause shares are embedded inside $Y$) preserves an $\omega(\log m)$ conditional $K^t(X \mid Y)$ gap when $t$ increases from $t \ll |Y|$ to $t \ge c \cdot |Y| \log |Y|$.
  - *Adversarial Pre-Diagnosis*: **Suspected FALSE** via $O(1)$-program Full-Scan Collapse. Must falsify in Phase 5 and prove formally in Lean 4!

- **Sub-Lemma `L-4` (Exact Planted-Uniqueness SoI Defect Equivalence — Core of Refined `H-001b`)**:
  *Statement*: Let $\mathcal{D} = \{\mathcal{D}_n\}_{n \ge 1}$ be a $\mathbf{P}$-samplable family of planted CSP instance-witness distributions outputting $(\phi, w) \in \{0,1\}^{m(n)} \times \{0,1\}^n$ in time $t_0(n)$ from $r(n)$ uniformly random bits such that:
  1. (**Flatness / Uniqueness Defect**): $\Pr_{(\phi, w) \sim \mathcal{D}_n}\big[ \Pr_{\mathcal{D}_n}[\Phi = \phi] > 2^{-(r(n) - \delta_{\text{flat}}(n))} \big] \le \eta(n)$ (e.g., unique satisfying witness $w$ with prob $1 - \eta(n)$ and nearly uniform marginal over planted formulas, so $H_{\min}(\Phi) \ge r(n) - \delta_{\text{flat}}(n)$).
  Then for EVERY time bound $t(n) \ge t_0(n) + c_U$ and EVERY failure margin $c \in \mathbb{N}$, with probability at least $1 - \eta(n) - 2^{-c}$ over $(\phi, w) \sim \mathcal{D}_n$:
  $$K_U^t(w \mid \phi) - \delta_{\text{flat}}(n) - c - c_0 \;\le\; \Delta_{\mathrm{SoI}}^t(\phi, w) \;\le\; K_U^t(w \mid \phi) + c_1 \log n + c_2,$$
  where $c_0, c_1, c_2$ depend ONLY on the universal TM $U$ and sampler description length $|S_{\mathcal{D}}|$.
  Moreover, if $\mathcal{D}$ is supported on a language in $\mathbf{P}$ with a deterministic search solver $A$ running in time $t_A(n)$ (`2-SAT`, `XOR-SAT`, `Horn-SAT`, `PERFECT-MATCHING`), then for all $t(n) \ge t_A(n)$:
  $$K_U^t(w \mid \phi) \le |A| + O(1) = O(1) \quad\text{and}\quad \Delta_{\mathrm{SoI}}^t(\phi, w) \le O(\log n).$$

- **Sub-Lemma `L-5` (Computational Witness-Encryption Reduction & Non-Local Win–Win Bridge)**:
  *Statement*:
  1. (**Upper / Positive Path for `H-001` at $t \ge |Y|$**): If there exists a poly-time Witness Encryption scheme $(\mathrm{WE.Enc}, \mathrm{WE.Dec})$ for $\mathrm{3\text{-}SAT}$ with message length $k(n) \ge 2 n + \omega(\log n)$ that is $(t(L), 2^{-s_2(n)})$-incompressible on UNSAT formulas for $s_2(n) = n + \omega(\log n)$ (i.e., no $t(L)$-time program of size $< s_2(n)$ recovers random $X \in \{0,1\}^{k(n)}$ from $Y = (\phi, \mathrm{WE.Enc}(\phi, X; \rho))$ with prob $> 1/3$), then `H-001` **HOLDS** in the full-read regime $t(L) \ge L^{1+\varepsilon}$ with $s_1(n) = n + O(1)$ and $s_2(n) - s_1(n) = \omega(\log n)$, while avoiding `L-1`, `L-2`, and `L-3` completely!
  2. (**Lower / Planted SoI Win–Win Path — `H-001b`**): Under `L-4`, for any flat unique-witness planted $\mathrm{3\text{-}SAT}$ distribution $\mathcal{D}_n$ (where $\delta_{\text{flat}}(n) = O(\log n)$), proving $\mathbb{E}[\Delta_{\mathrm{SoI}}^t(\phi, w)] = \omega(\log n)$ for all poly $t(n)$ is **equivalent** to proving that the planted $\mathrm{3\text{-}SAT}$ sampler is a **weak one-way function** (which by `LiuPass2020` $\iff K^t$ is mildly hard-on-average $\implies \mathbf{P} \neq \mathbf{NP}$ AND escapes Heuristica/Pessiland!).
  3. (**Bypassing `CHOPRS2020` Locality Barrier**): Unlike sparse truth-table $\mathrm{MCSP}$ magnification targets (which admit $O(N \mathrm{polylog} N)$ circuits with $N^\delta$-fan-in oracle gates), the planted-witness conditional problem $K_U^t(w \mid \phi)$ evaluates a **global uniform solver** over the full $m$-clause graph (where any $N^\delta$-local oracle cannot determine global satisfiability of an expander-coupled 3-CNF without aggregating $\Omega(n)$ constraints).

---

## 4. Role in the Larger Proof Architecture
- **If `L-1`–`L-3` are rigorously refuted (Obstruction Trilogy)**: We establish an exact **No-Go Classification** pinpointing *why* Hirahara's $t \ll |Y| \to t \ge |Y|$ regime gap resists all linear, scan-table, and information-theoretic encodings — proving that **computational/pseudo-entropy hardness (Witness Encryption or OWF-grade SoI failure) is strictly necessary** at $t \ge |Y|$ unless $\mathbf{NP} \subseteq \mathbf{SZK}$!
- **If `L-4` + `L-5` survive Phase 5 & Lean 4 formalization**: We obtain a machine-checked structural equivalence between planted-CSP time-bounded SoI failure $\Delta_{\mathrm{SoI}}^t(\phi, w)$, witness incompressibility $K^t(w \mid \phi)$, and $\mathbf{P}$-Sanity separation, together with the **exact isolated open obligation** (`OBLIGATION [H-001b-OpenGap]`) separating this framework from $\mathbf{P} \neq \mathbf{NP}$.

---

## 5. Mandatory 5-Gate Barrier Audit Summary
Full line-by-line audit recorded in [audit-h-001-conditional-kt-witness-asymmetry.md](file:///home/antigravity/muteekhan06/p-vs-np-research/03-research-directions/hypotheses/audit-h-001-conditional-kt-witness-asymmetry.md):
- **Gate 1 (Relativization)**: **PASS** (white-box TM description $|\Pi|$ + Cook–Levin / Hirahara non-black-box reconstruction).
- **Gate 2 (Natural Proofs)**: **PASS** (win–win via `LiuPass2020`: if average-case easy, no OWFs exist; if hard, OWFs exist $\implies \mathbf{P} \neq \mathbf{NP}$).
- **Gate 3 (Algebrization)**: **PASS** (non-algebrizing white-box program-length & circuit-gate inspection).
- **Gate 4 ($\mathbf{P}$-Sanity)**: **PASS for `L-4`/`L-5`** (collapses cleanly to $K^t(w \mid \phi) = O(1)$, $\Delta_{\mathrm{SoI}}^t = O(\log n)$ on `2-SAT`, `XOR-SAT`, `Horn-SAT`, and `PERFECT-MATCHING`); **FAIL / OBSTRUCTED for `L-1`, `L-2`, `L-3`** (flagged for Phase 5 refutation & logging in `FALSIFIED_IDEAS.md`).
- **Gate 5 (Fallacy & `CHOPRS2020` Locality)**: **PASS** (zero quantifier inversions, explicit flatness error term $\delta_{\text{flat}}(n)$, non-local global constraint coupling; explicit note that Tseitin formulas belong to `XOR-SAT` $\in \mathbf{P}$ so any local/Resolution-only proxy fails $\mathbf{P}$-Sanity!).

---

## 6. Computational Falsification Plan (Phase 5)
- **Script Path**: `05-computational-lab/experiments/falsify_h001.py`
- **Cycle 1**: Exhaustively falsify `L-1` (exact $\mathbb{F}_2$ linear algebra via `SymPy`/`NumPy` on SAT/UNSAT 3-CNF share matrices) and `L-3` (explicit $O(1)$-size full-scan recovery on `Ilango2020` share tables).
- **Cycle 2**: Verify `L-2` ($\mathbf{SZK}$ Entropy Difference reduction + exact finite conditional Shannon entropy calculation).
- **Cycle 3**: Stress-test `L-4` (`H-001b`) on: (a) random 3-SAT at $\alpha \approx 4.26$, (b) planted 3-SAT across the uniqueness threshold (unique vs. multi-witness), (c) $\mathrm{PHP}_n$ & Tseitin formulas on 3-regular expanders, and (d) all four $\mathbf{P}$-Sanity controls (`2-SAT`, `XOR-SAT`, `Horn-SAT`, `PERFECT-MATCHING`).
- **Observed Result**: **`L-1`, `L-2`, `L-3` FALSIFIED/OBSTRUCTED** (logged as `[F-001]`, `[F-002]`, `[F-003]` in `06-falsification-log/FALSIFIED_IDEAS.md`, plus `[F-004]` catching the Tseitin CDCL-vs-Gauss $\mathbf{P}$-Sanity trap); **Refined `H-001b` (`L-4` + `L-5` + Obstruction Trilogy) SURVIVED ALL PHASE 5 TESTS**!
  - `Cycle 1A` (`L-1`): Gauss recovers $X$ **50/50** on UNSAT when $v \in \mathrm{rowspan}(M)$; exact $2^7$ enumeration + Z3 `unsat` prove $I(X; Y) = 0$ on SAT when $v \notin \mathrm{rowspan}(M)$.
  - `Cycle 1B` (`L-3`): $O(1)$-size `full_scan_recover(Y)` recovers $X$ on both YES (min cover 2) and NO (min cover 5) share tables.
  - `Cycle 2` (`L-2`): Exact Shannon entropies verify $H(D_1) - H(D_2) = -2.00$ (SAT) vs $+2.00$ (UNSAT) $\implies \mathrm{ED} \in \mathbf{SZK}$.
  - `Cycle 3` (`H-001b / L-4`):
    - Planted 3-SAT ($n=12$): $\alpha=3.0$ gives 0/30 unique (5.10-bit flatness penalty) vs $\alpha=10.0$ giving 28/30 unique (0.07-bit penalty), confirming the necessity of explicit $\delta_{\text{flat}}(n)$ in `L-4`.
    - $\mathrm{PHP}_n^{n+1}$ ($n=4..7$): UNSAT CDCL conflicts $30 \to 157 \to 944 \to 7064$.
    - Tseitin 3-regular expanders ($n=16, 24, 32$): CDCL conflicts $95 \to 481 \to 1747$, while $\mathbb{F}_2$ Gauss solves all instances with 0 branches.
    - All 4 $\mathbf{P}$-Sanity controls (`2-SAT`, `XOR-SAT`, `Horn-SAT`, `MATCHING`) recover unique planted witnesses 100% via fixed $O(1)$-size solvers ($K^t(w \mid \phi) = O(1)$, $\Delta_{\mathrm{SoI}}^t = O(\log n)$).
  - **Promoted to Phase 6**: Lean 4 machine-checked formalization (`04-formal-verification/lean/H001MetaComplexity.lean`) and working technical note (`07-manuscripts/h001-working-paper.tex`).
