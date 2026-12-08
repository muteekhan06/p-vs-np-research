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
- [ ] `LFKN1992` + `Shamir1992` — Sum-check protocol & $\mathbf{IP} = \mathbf{PSPACE}$ (breaks Relativization, blocked by Algebrization)
- [ ] `ALMSS1998` / `Dinur2007` — The PCP Theorem (locally checkable proofs, gap amplification)
- [ ] `IKW2002` — Easy Witness Lemma ($\mathbf{NEXP} \subseteq \mathbf{P/poly} \iff \mathbf{NEXP} = \mathbf{MA}$)

**Exit Gate**: You understand *exactly* why arithmetization breaks Relativization yet fails Algebrization.

---

## Phase 4: Circuit Lower Bounds & Williams' Algorithmic Method
- [ ] `Hastad1986` — Switching Lemma & $\mathrm{PARITY} \notin \mathbf{AC}^0$
- [ ] `Razborov1987` + `Smolensky1987` — Polynomial approximation & $\mathbf{AC}^0[p]$ lower bounds
- [ ] `Williams2011` + `Williams2013` — Algorithmic Method & $\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$ (simultaneously non-relativizing, non-naturalizing, non-algebrizing!)
- [ ] `MurrayWilliams2018` — Easy witness lemma for $\mathbf{NP}$ / $\mathbf{NQP}$
- [ ] `ChenTell2019` — Bootstrapping threshold circuit lower bounds

**Exit Gate**: You can trace Williams' full contradiction loop: Circuit-SAT algorithm + Easy Witness + PCP + Nondeterministic Time Hierarchy $\implies$ Circuit Lower Bound.

---

## Phase 5: Algebraic & Geometric Complexity + Proof Complexity
- [ ] `Valiant1979` — $\mathbf{VP}$ vs $\mathbf{VNP}$, Permanent vs Determinant
- [ ] `MS2001` + `BIP2019` — Geometric Complexity Theory & No Occurrence Obstructions
- [ ] `LST2021` — Superpolynomial lower bounds for constant-depth algebraic circuits
- [ ] `CookReckhow1979` + `Haken1985` + `GPW2018` — Proof complexity & query-to-communication lifting

**Exit Gate**: You understand why occurrence obstructions failed in GCT (multiplicity obstructions remain open) and how lifting translates query lower bounds to communication/monotone circuit lower bounds.

---

## Phase 6: Meta-Complexity & 2020s Frontiers
- [ ] `KC2000` — Circuit Minimization Problem ($\mathrm{MCSP}$)
- [ ] `Hirahara2018` + `Hirahara2022` — Non-black-box worst-case to average-case reductions & symmetry of information
- [ ] `LiuPass2020` — One-Way Functions $\iff$ Average-case hardness of $K^t$-complexity
- [ ] `Aaronson2016` — Complete modern landscape synthesis

**Exit Gate**: Select primary research hypothesis in `docs/DECISIONS.md` (`ADR-004`) and begin original research in `03-research-directions/hypotheses/`.
