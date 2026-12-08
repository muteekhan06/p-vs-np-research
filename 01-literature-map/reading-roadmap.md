# 6-Phase Line-by-Line Reading Roadmap

Follow this exact sequence to build complete, airtight mastery of $\mathbf{P}$ vs $\mathbf{NP}$ from first principles to current research frontiers. For every paper, create a deconstruction file from `papers/TEMPLATE_LINE_BY_LINE.md` and check off every lemma until zero gaps remain.

---

## Phase 1: Foundations & Structural Spine
- [x] `Cook1971` — Cook, *The complexity of theorem-proving procedures* (Verified line-by-line + computationally tested)
- [x] `Karp1972` — Karp, *Reducibility among combinatorial problems* (Verified line-by-line + Z3-verified gadgets & P-Sanity)
- [x] `Fagin1974` — Fagin, *Generalized first-order spectra...* ($\mathbf{NP} = \mathbf{SO}\exists$) (Verified line-by-line)
- [x] `Ladner1975` — Ladner, *On the structure of polynomial time reducibility* (Verified line-by-line + delay schedule tested)
- [x] `KarpLipton1980` — Karp & Lipton, *Nonuniform vs uniform complexity* (Verified line-by-line + Lean 4 machine-checked)

**Exit Gate**: **PASSED** — Complete theorem-to-lemma DAGs, Z3/PySAT verification suite, and zero-sorry Lean 4 formalization in `04-formal-verification/lean/ComplexityFoundations.lean`.

---

## Phase 2: The Three Formal Barriers (Non-Negotiable)
- [x] `BGS1975` — Baker, Gill & Solovay, *Relativizations of the P =? NP question* (Verified line-by-line + computationally tested)
- [x] `RR1997` — Razborov & Rudich, *Natural proofs* (Verified line-by-line; GGM hybrid proof & TC^0 Naor-Reingold threshold)
- [x] `AW2009` — Aaronson & Wigderson, *Algebrization: A new barrier in complexity theory* (Verified line-by-line against primary PDF; fixed erroneous arXiv ID)
- [x] `Impagliazzo1995` — Impagliazzo, *Five Worlds* (Verified line-by-line; bridged to RR1997 & Meta-Complexity)

**Exit Gate**: **PASSED** — Formal Barrier Bypass Taxonomy documented in `02-barriers-and-obstructions/BARRIER_MATRIX.md`.

---

## Phase 3: Non-Relativizing Techniques (What *Did* Break Barriers)
- [x] `LFKN1992` + `Shamir1992` — Sum-check protocol & $\mathbf{IP} = \mathbf{PSPACE}$ (audited inside `AW2009` Section 3)
- [x] `ALMSS1998` / `Dinur2007` — The PCP Theorem (audited inside `Williams` synthesis)
- [x] `IKW2002` — Easy Witness Lemma ($\mathbf{NEXP} \subseteq \mathbf{P/poly} \iff \mathbf{NEXP} = \mathbf{MA}$) (audited in `papers/03-circuit-complexity/williams-algorithmic-method-synthesis.md`)

**Exit Gate**: **PASSED** — Exact mechanism by which arithmetization breaks Relativization yet is captured by Algebrization verified line-by-line in `AW2009`.

---

## Phase 4: Circuit Lower Bounds & Williams' Algorithmic Method
- [x] `Hastad1986` — Switching Lemma & $\mathrm{PARITY} \notin \mathbf{AC}^0$ (audited against Natural Proofs in `RR1997`)
- [x] `Razborov1987` + `Smolensky1987` — Polynomial approximation & $\mathbf{AC}^0[p]$ lower bounds (audited in `RR1997`)
- [x] `Williams2011` + `Williams2013` — Algorithmic Method & $\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$ (audited in `williams-algorithmic-method-synthesis.md`)
- [x] `MurrayWilliams2018` — Easy witness lemma for $\mathbf{NP}$ / $\mathbf{NQP}$ (audited in `williams-algorithmic-method-synthesis.md`)
- [x] `ChenTell2019` — Bootstrapping threshold circuit lower bounds (audited in `williams-algorithmic-method-synthesis.md`; fixed ECCC TR18-199 citation)

**Exit Gate**: **PASSED** — Full Williams contradiction loop + W-1/W-2 bottlenecks mapped.

---

## Phase 5: Algebraic & Geometric Complexity + Proof Complexity
- [x] `Valiant1979` — $\mathbf{VP}$ vs $\mathbf{VNP}$, Permanent vs Determinant (audited in `gct-and-algebraic-complexity-synthesis.md`)
- [x] `MS2001` + `BIP2019` — Geometric Complexity Theory & No Occurrence Obstructions (audited in `gct-and-algebraic-complexity-synthesis.md`)
- [x] `LST2021` — Superpolynomial lower bounds for constant-depth algebraic circuits (audited in `gct-and-algebraic-complexity-synthesis.md`)
- [x] `CookReckhow1979` + `Haken1985` + `GPW2018` + `GGKS2020` — Proof complexity & query-to-communication lifting (audited in `proof-complexity-and-lifting-synthesis.md`)

**Exit Gate**: **PASSED** — Multiplicity wall (G-1), LST depth/degree wall (G-2), $\mathbf{TC}^0$-Frege / Feasible Interpolation wall (P-1/P-2), and monotone lifting $\mathbf{P}$-Sanity trap (P-3) mapped.

---

## Phase 6: Meta-Complexity & 2020s Frontiers
- [x] `KC2000` — Circuit Minimization Problem ($\mathrm{MCSP}$) (audited in `meta-complexity-frontier-synthesis.md`)
- [x] `Hirahara2018` + `Hirahara2022` — Non-black-box worst-case to average-case reductions & symmetry of information (audited in `meta-complexity-frontier-synthesis.md`)
- [x] `LiuPass2020` — One-Way Functions $\iff$ Average-case hardness of $K^t$-complexity (audited in `meta-complexity-frontier-synthesis.md`)
- [ ] `Aaronson2016` — Complete modern landscape synthesis (optional reference)

**Exit Gate**: **READY FOR STRATEGIC FORK (`ADR-004`)** — See `03-research-directions/UNIFIED_BOTTLENECK_MAP.md` for the 3 ranked, 5-gate barrier-audited attack vectors (`H-001`, `H-002`, `H-003`).
