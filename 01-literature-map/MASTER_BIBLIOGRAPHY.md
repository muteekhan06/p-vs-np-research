# Master Bibliography: The $\mathbf{P}$ vs $\mathbf{NP}$ Canon (1971–2026)

> Curated, high-signal canon of exact foundational, barrier, and frontier research papers.
> Use `python 05-computational-lab/tools/fetch_arxiv_paper.py <arxiv_id>` to pull papers with arXiv IDs directly into this workspace for line-by-line deconstruction.

---

## Pillar 1: Foundations & $\mathbf{NP}$-Completeness (1971–1980)

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Cook1971` | 1971 | S. A. Cook | *The complexity of theorem-proving procedures* | STOC 1971, pp. 151–158 | Verified Line-by-Line in `papers/01-foundations/` |
| `Karp1972` | 1972 | R. M. Karp | *Reducibility among combinatorial problems* | Complexity of Computer Computations, 1972 | Verified Line-by-Line + Z3 in `papers/01-foundations/` |
| `Levin1973` | 1973 | L. A. Levin | *Universal sequential search problems* | Probl. Peredachi Inf. 9(3), 1973 | Audited in `Cook1971` & `Impagliazzo1995` |
| `Fagin1974` | 1974 | R. Fagin | *Generalized first-order spectra and polynomial-time recognizable sets* | SIAM-AMS Proc. 7, 1974 | Verified Line-by-Line in `papers/01-foundations/` |
| `Ladner1975` | 1975 | R. E. Ladner | *On the structure of polynomial time reducibility* | JACM 22(1), 1975 | Verified Line-by-Line in `papers/01-foundations/` |
| `Valiant1979` | 1979 | L. G. Valiant | *Completeness classes in algebra* | STOC 1979, pp. 249–261 | Synthesized in `papers/05-geometric-complexity-theory/` |
| `KarpLipton1980` | 1980 | R. M. Karp, R. J. Lipton | *Some connections between nonuniform and uniform complexity classes* | STOC 1980, pp. 302–309 | Verified Line-by-Line + Lean 4 in `papers/01-foundations/` |
| `Cook2000` | 2000 | S. A. Cook | *The P versus NP Problem* | Clay Mathematics Institute Official Description | Mapped in `00-problem-statement/` |

---

## Pillar 2: The Three Formal Barriers (MANDATORY READING)

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `BGS1975` | 1975 | T. Baker, J. Gill, R. Solovay | *Relativizations of the $\mathcal{P} =? \mathcal{NP}$ question* | SIAM J. Comput. 4(4), 1975 | Verified Line-by-Line in `papers/02-barriers/` |
| `RR1997` | 1997 | A. A. Razborov, S. Rudich | *Natural proofs* | JCSS 55(1), 1997 (STOC 1994) | Verified Line-by-Line in `papers/02-barriers/` |
| `AW2009` | 2009 | S. Aaronson, A. Wigderson | *Algebrization: A new barrier in complexity theory* | TOCT 1(1), 2009 / ECCC TR08-005 (`doi:10.1145/1490270.1490272`) | Verified Line-by-Line in `papers/02-barriers/` |
| `Impagliazzo1995` | 1995 | R. Impagliazzo | *A personal view of average-case complexity* | Structures 1995 (Five Worlds) | Verified Line-by-Line in `papers/02-barriers/` |

---

## Pillar 3: Non-Relativizing & Interactive Proofs

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `LFKN1992` | 1992 | C. Lund, L. Fortnow, H. Karloff, N. Nisan | *Algebraic methods for interactive proof systems* | JACM 39(4), 1992 | Queued |
| `Shamir1992` | 1992 | A. Shamir | *IP = PSPACE* | JACM 39(4), 1992 | Queued |
| `BFL1991` | 1991 | L. Babai, L. Fortnow, C. Lund | *Non-deterministic exponential time has two-prover interactive protocols* | Comput. Complex. 1, 1991 | Queued |
| `ALMSS1998` | 1998 | S. Arora, C. Lund, R. Motwani, M. Sudan, M. Szegedy | *Proof verification and the hardness of approximation problems* (PCP Theorem) | JACM 45(3), 1998 | Queued |
| `Dinur2007` | 2007 | I. Dinur | *The PCP theorem by gap amplification* | JACM 54(3), 2007 / ECCC TR05-046 | Queued |

---

## Pillar 4: Boolean Circuit Complexity & Williams' Algorithmic Method

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `FSS1984` | 1984 | M. Furst, J. B. Saxe, M. Sipser | *Parity, circuits, and the polynomial-time hierarchy* | Math. Systems Theory 17, 1984 | Queued |
| `Razborov1985` | 1985 | A. A. Razborov | *Lower bounds on the monotone complexity of some Boolean functions* | Dokl. Akad. Nauk SSSR, 1985 | Queued |
| `Hastad1986` | 1986 | J. Håstad | *Almost optimal lower bounds for small depth circuits* (Switching Lemma) | STOC 1986 | Queued |
| `Razborov1987` | 1987 | A. A. Razborov | *Lower bounds on the size of bounded depth circuits over a complete basis with logical addition* | Math. Notes 41, 1987 | Queued |
| `Smolensky1987` | 1987 | R. Smolensky | *Algebraic methods in the theory of lower bounds for Boolean circuit complexity* | STOC 1987 | Queued |
| `IKW2002` | 2002 | R. Impagliazzo, V. Kabanets, A. Wigderson | *In search of an easy witness: Exponential time vs. probabilistic polynomial time* | JCSS 65(4), 2002 | Synthesized in `papers/03-circuit-complexity/` |
| `Williams2011` | 2011 | R. Williams | *Nonuniform ACC circuit lower bounds* | JACM 61(1), 2014 (CCC 2011) | Synthesized in `papers/03-circuit-complexity/` |
| `Williams2013` | 2013 | R. Williams | *Improving exhaustive search implies superpolynomial lower bounds* | SIAM J. Comput. 42(3), 2013 | Synthesized in `papers/03-circuit-complexity/` |
| `MurrayWilliams2018` | 2018 | C. Murray, R. Williams | *Circuit lower bounds for nondeterministic quasi-polytime: an easy witness lemma for NP and NQP* | STOC 2018 / SICOMP 2020 / ECCC TR17-188 | Synthesized in `papers/03-circuit-complexity/` |
| `ChenTell2019` | 2019 | L. Chen, R. Tell | *Bootstrapping results for threshold circuits "just beyond" known lower bounds* | STOC 2019 / ECCC TR18-199 | Synthesized in `papers/03-circuit-complexity/` |

---

## Pillar 5: Propositional Proof Complexity & Lifting Theorems

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CookReckhow1979` | 1979 | S. A. Cook, R. A. Reckhow | *The relative efficiency of propositional proof systems* | J. Symbolic Logic 44(1), 1979 | Synthesized in `papers/04-proof-complexity/` |
| `Haken1985` | 1985 | A. Haken | *The intractability of resolution* | TCS 39, 1985 | Synthesized in `papers/04-proof-complexity/` |
| `Krajicek1997` | 1997 | J. Krajíček | *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic* | JSL 62(2), 1997 | Audited in `papers/04-proof-complexity/` |
| `Pudlak1997` | 1997 | P. Pudlák | *Lower bounds for resolution and cutting plane proofs and monotone computations* | JSL 62(3), 1997 | Audited in `papers/04-proof-complexity/` |
| `GPW2018` | 2018 | M. Göös, T. Pitassi, T. Watson | *Query-to-communication lifting for BPP* / *Deterministic communication vs. partition number* | FOCS 2017 / SIAM J. Comput. | Synthesized in `papers/04-proof-complexity/` |
| `GGKS2020` | 2020 | A. Garg, M. Göös, P. Kamath, D. Sokolov | *Monotone circuit lower bounds from resolution* | Theory of Computing 16(13), 2020 (STOC 2018) | Synthesized in `papers/04-proof-complexity/` |

---

## Pillar 6: Geometric Complexity Theory (GCT) & Algebraic Complexity

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MS2001` | 2001 | K. D. Mulmuley, M. Sohoni | *Geometric complexity theory I: An approach to the P vs. NP and related problems* | SIAM J. Comput. 31(2), 2001 | Synthesized in `papers/05-geometric-complexity-theory/` |
| `MS2008` | 2008 | K. D. Mulmuley, M. Sohoni | *Geometric complexity theory II: Towards explicit obstructions for embeddings among class varieties* | SIAM J. Comput. 38(3), 2008 | Audited in `papers/05-geometric-complexity-theory/` |
| `BIP2019` | 2019 | P. Bürgisser, C. Ikenmeyer, G. Panova | *No occurrence obstructions in geometric complexity theory* | JAMS 32(1), 2019 / `arXiv:1604.06431` | Synthesized in `papers/05-geometric-complexity-theory/` |
| `LST2021` | 2021 | N. Limaye, S. Srinivasan, S. Tavenas | *Superpolynomial lower bounds against low-depth algebraic circuits* | FOCS 2021/2022 / ECCC TR21-081 | Synthesized in `papers/05-geometric-complexity-theory/` |

---

## Pillar 7: Meta-Complexity, Kolmogorov Complexity & Modern Frontiers (2018–2026)

| ID | Year | Authors | Title | Venue / Identifier | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `KC2000` | 2000 | V. Kabanets, J.-Y. Cai | *Circuit minimization problem* | STOC 2000 / ECCC TR99-045 | Synthesized in `papers/06-meta-complexity-and-frontiers/` |
| `Hirahara2018` | 2018 | S. Hirahara | *Non-black-box worst-case to average-case reductions within NP* | FOCS 2018 / ECCC TR18-137 | Synthesized in `papers/06-meta-complexity-and-frontiers/` |
| `Ilango2020` | 2020 | R. Ilango | *Approaching MCSP from above and below: Hardness for a conditional variant and AC^0[p]* | ITCS 2020 / ECCC TR19-165 | Queued |
| `LiuPass2020` | 2020 | Y. Liu, R. Pass | *On one-way functions and Kolmogorov complexity* | FOCS 2020 / `arXiv:2009.11514` | Synthesized in `papers/06-meta-complexity-and-frontiers/` |
| `Hirahara2022` | 2022 | S. Hirahara | *Symmetry of information from meta-complexity* | CCC 2022 (LIPIcs 234) / ECCC TR22-054 | Synthesized in `papers/06-meta-complexity-and-frontiers/` |
| `Santhanam2020` | 2020 | R. Santhanam | *Pseudorandomness and the Minimum Circuit Size Problem* | ITCS 2020 | Queued |
| `Aaronson2016` | 2016 | S. Aaronson | *P =? NP* (Comprehensive Modern Survey) | Open Problems in Mathematics (Nash & Rassias eds.), Springer 2016 | Reference |
| `Wigderson2019` | 2019 | A. Wigderson | *Mathematics and Computation: A Theory Revolutionizing Technology and Science* | Princeton University Press, 2019 | Reference |
