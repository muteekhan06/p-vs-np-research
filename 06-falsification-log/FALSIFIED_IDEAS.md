# Falsification Log (`06-falsification-log/FALSIFIED_IDEAS.md`)

> In mathematical research, **a fast, clean counterexample is a victory**. Every refuted lemma, failed reduction, or barrier-blocked idea is logged here permanently so we never waste time rediscovering the same dead end.

---

## Entry Format
```markdown
### [F-XXX] Short Title (YYYY-MM-DD)
- **Hypothesis**: Exact statement attempted.
- **Reason for Refutation**: [Counterexample | Relativizes | Natural Proof | Algebrizes | Fails P-Sanity Test]
- **Exact Counterexample / Proof of Failure**: ...
- **Lesson Extracted**: What structural insight did this failure reveal?
```

---

## Logged Refutations

### [F-001] Linear / Affine Secret-Sharing Encoding for Full-Read Conditional $K^t(X \mid Y)$ (`H-001 / L-1`) (2026-12-08)
- **Hypothesis**: There exists a poly-time linear encoding $M_\phi r = Y, \langle v_\phi, r \rangle = X$ over $\mathbb{F}_q$ separating $\phi \in \mathrm{3\text{-}SAT}$ from $\phi \notin \mathrm{3\text{-}SAT}$ via $K^t(X \mid Y)$ in the full-read regime $t \ge |Y|^3$.
- **Reason for Refutation**: `Counterexample` + Exact Linear-Algebraic Dichotomy Theorem (proved in Lean 4: `H001MetaComplexity.linear_share_dichotomy`).
- **Exact Counterexample / Proof of Failure**: Verified in `05-computational-lab/experiments/falsify_h001.py` (Cycle 1A):
  - *Scheme 1 (all shares in $Y$)*: On an UNSAT 3-CNF (all 8 clauses on 3 vars, `rank(M)=17`), $v_\phi \in \mathrm{rowspan}(M_\phi)$, so a fixed $O(1)$-bit $\mathbb{F}_2$ Gaussian elimination program recovers $X$ from $Y$ on **50/50 (100%)** random coins in $O(|Y|^3)$ steps ($K^{O(|Y|^3)}(X \mid Y) = O(1)$ even on UNSAT).
  - *Scheme 2 (withheld shares on SAT 3-CNF)*: $v_\phi \notin \mathrm{rowspan}(M_\phi)$ yields a kernel vector $e \in \ker(M_\phi)$ with $\langle v_\phi, e \rangle = 1$; exact $2^7 = 128$-coin enumeration + Z3 `unsat` universal proof confirm $r \mapsto r \oplus e$ preserves $Y$ while flipping $X$, forcing $\Pr[X = 1 \mid Y = y] = 1/2$ for all 64 values of $Y$ ($I(X; Y) = 0$ even on SAT).
- **Lesson Extracted**: Over ANY finite field $\mathbb{F}_q$, linear secret sharing cannot bridge Hirahara's $t \ll |Y| \to t \ge |Y|$ regime gap; full-read conditional $K^t$ hardness MUST be non-linear and computational.

### [F-002] Deterministic-Table ($H(X \mid Y) = 0$) Share Encodings at $t \ge |Y|$ (`H-001 / L-3`) (2026-12-08)
- **Hypothesis**: `Ilango2020`/`Hirahara2022`-style $H(X \mid Y) = 0$ set-cover / literal share tables preserve an $\omega(\log m)$ gap in $K^t(X \mid Y)$ when $t$ increases from $t \ll |Y|$ to $t \ge O(|Y|)$.
- **Reason for Refutation**: `Counterexample` + Exact Full-Scan Collapse Theorem (proved in Lean 4: `H001MetaComplexity.scan_collapse_of_deterministic_table`).
- **Exact Counterexample / Proof of Failure**: Verified in `05-computational-lab/experiments/falsify_h001.py` (Cycle 1B): On YES Set-Cover (min cover $= 2$, $|Y| = 16$ entries) and NO Set-Cover (min cover $= 5$, $|Y| = 12$ entries), a fixed $O(1)$-size linear-scan program `full_scan_recover(Y)` recovers $X$ with 100% accuracy in $O(|Y|)$ steps on BOTH instances.
- **Lesson Extracted**: Random-access sublinear reductions (`t << |Y|`) work ONLY because $U$ cannot afford to scan $Y$; once $t \ge |Y|$, every share embedded in the clear inside $Y$ is free to an $O(1)$-bit scanner.

### [F-003] Information-Theoretic Conditional-Entropy Soundness for Full-Read Conditional $K^t$ (`H-001 / L-2`) (2026-12-08)
- **Hypothesis**: There exists a randomized poly-time reduction $R(\phi, \rho) = (X, Y)$ from $\mathrm{3\text{-}SAT}$ achieving a Shannon conditional-entropy gap $H(X \mid Y) \le s_1$ (SAT) vs. $H(X \mid Y) \ge s_2$ (UNSAT) with $s_2 - s_1 \ge 2$ without collapsing $\mathbf{PH}$.
- **Reason for Refutation**: `SZK Barrier Obstruction` (Reduction to Goldreich–Vadhan 1999 Entropy Difference $\mathrm{ED} \in \mathbf{SZK}$).
- **Exact Counterexample / Proof of Failure**: Verified in `05-computational-lab/experiments/falsify_h001.py` (Cycle 2): Setting $D_1 = (X, Y)$ and $D_2 = (Y, U_{s_{\mathrm{mid}}})$ yields $H(D_1) - H(D_2) = H(X \mid Y) - s_{\mathrm{mid}}$, mapping SAT $\mapsto \le -1.0$ ($-2.00$ in test) and UNSAT $\mapsto \ge +1.0$ ($+2.00$ in test). Hence $\mathrm{3\text{-}SAT} \le_m^p \mathrm{ED} \in \mathbf{SZK} \subseteq \mathbf{AM} \cap \mathbf{coAM} \implies \mathbf{PH} = \Sigma_2^P = \Pi_2^P$.
- **Lesson Extracted**: Combining `[F-001]`, `[F-002]`, and `[F-003]` proves a sharp **Necessity Theorem**: any `3-SAT -> GapMK^tP_cond` reduction at $t \ge |Y|$ MUST rely on **computational pseudo-entropy / Witness Encryption** (where $H(X \mid Y)$ does not separate YES/NO, or only computational recovery fails), rather than linear or information-theoretic secret sharing!

### [F-004] Naive CDCL/Resolution Conflict Proxy for $K^t(w \mid \phi)$ Fails $\mathbf{P}$-Sanity on Tseitin 3-Regular Expanders (2026-12-08)
- **Hypothesis**: Approximating $K^t(w \mid \phi)$ via CDCL/Resolution solver conflicts faithfully separates hard $\mathbf{NP}$ instances from $\mathbf{P}$ instances.
- **Reason for Refutation**: `Fails P-Sanity Test` (specifically `XOR-SAT` $\in \mathbf{P}$!).
- **Exact Counterexample / Proof of Failure**: Verified in `05-computational-lab/experiments/falsify_h001.py` (Cycle 3c2): On UNSAT Tseitin formulas over random 3-regular expander graphs, `Glucose3` CDCL conflicts blow up exponentially ($95$ at $n=16 \to 481$ at $n=24 \to 1747$ at $n=32$), whereas fixed $O(1)$-description $\mathbb{F}_2$ Gaussian elimination decides every SAT and UNSAT Tseitin instance in $O(n^3)$ time with **0 branching decisions**.
- **Lesson Extracted**: Any empirical or theoretical lower bound on $K^t(w \mid \phi)$ MUST admit linear-algebraic ($\mathbb{F}_2$ Gauss), graph-theoretic (Tarjan SCC, Hopcroft–Karp/Edmonds), and Horn primitives as $O(1)$-size programs; Resolution/CDCL hardness alone is strictly blind to $\mathbf{P}$-Sanity!

