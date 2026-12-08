# End-to-End Comparison of Active Research Directions

This document maps the **five serious, mathematically live attack vectors** toward $\mathbf{P} \neq \mathbf{NP}$ (plus structural connections between them), their exact technical engines, what they have already achieved unconditionally, and the exact open bottlenecks where breakthroughs are needed.

---

## 1. Williams' Algorithmic Method (Algorithms $\implies$ Lower Bounds)
- **Core Idea**: Show that a *slightly faster than brute-force* algorithm (running in time $2^n / n^{\omega(1)}$) for $\mathcal{C}$-Circuit-SAT implies $\mathbf{NEXP} \not\subseteq \mathcal{C}$ (and via Murray–Williams 2018, $\mathbf{NQP} \not\subseteq \mathcal{C}$).
- **Unconditional Achievements**: $\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$, $\mathbf{NQP} \not\subseteq \mathbf{ACC}^0 \circ \mathrm{THR}$.
- **Why It's Promising**: Simultaneously bypasses Relativization, Natural Proofs, and Algebrization!
- **Key Open Bottlenecks**:
  1. Designing non-trivial Circuit-SAT / CAPP algorithms for $\mathbf{TC}^0$ (depth-2/depth-3 threshold circuits) and $\mathbf{NC}^1$.
  2. Strengthening the Easy Witness Lemma so the lower bound applies to $\mathbf{NP}$ rather than $\mathbf{NQP}$ / $\mathbf{NEXP}$.

## 2. Meta-Complexity ($\mathrm{MCSP}$, $\mathrm{MK}^t\mathrm{P}$, Kolmogorov Complexity)
- **Core Idea**: Study the complexity of *computing complexity itself* (e.g., given a string $x$, what is its minimum circuit size or time-bounded Kolmogorov complexity $K^t(x)$?).
- **Unconditional Achievements**:
  - Liu & Pass (2020): Average-case hardness of $\mathrm{MK}^t\mathrm{P}$ $\iff$ Existence of One-Way Functions!
  - Hirahara (2018, 2022): Non-black-box worst-case-to-average-case reductions inside $\mathbf{NP}$ using symmetry of information.
- **Why It's Promising**: Connects $\mathbf{P}$ vs $\mathbf{NP}$ directly to cryptography (Impagliazzo's Worlds: ruling out Heuristica and Pessiland) via non-black-box techniques.
- **Key Open Bottlenecks**:
  1. Proving $\mathrm{MCSP}$ or $\mathrm{MK}^t\mathrm{P}$ is $\mathbf{NP}$-hard under polynomial-time reductions.
  2. Establishing worst-case-to-average-case reductions for $\mathbf{NP}$ unconditionally.

## 3. Geometric Complexity Theory (GCT) & Algebraic Complexity ($\mathbf{VP}$ vs $\mathbf{VNP}$)
- **Core Idea**: Separate the orbit closure of the Determinant $\overline{\mathrm{GL}_{m^2} \cdot \mathrm{Det}_m}$ from the padded Permanent $\mathrm{Perm}_n$ using algebraic geometry and representation theory of $\mathrm{GL}_N(\mathbb{C})$.
- **Unconditional Achievements**:
  - Limaye–Srinivasan–Tavenas (2021): First super-polynomial lower bounds for constant-depth algebraic circuits over characteristic 0!
- **Key Open Bottlenecks**:
  1. Bürgisser–Ikenmeyer–Panova (2019) proved **occurrence obstructions** cannot separate $\mathrm{Perm}$ from $\mathrm{Det}$.
  2. Must use **multiplicity obstructions** (comparing Kronecker vs plethysm coefficients), which are themselves $\#\mathbf{P}$-hard to compute in general.

## 4. Propositional Proof Complexity & Lifting Theorems
- **Core Idea**: Prove super-polynomial proof-length lower bounds for progressively stronger propositional proof systems: Resolution $\to$ Cutting Planes $\to$ Polynomial Calculus $\to$ $\mathbf{AC}^0$-Frege $\to$ $\mathbf{TC}^0$-Frege $\to$ Frege $\to$ Extended Frege ($\mathbf{NP} \neq \mathbf{coNP}$).
- **Unconditional Achievements**: Exponential lower bounds for Resolution, Cutting Planes, Polynomial Calculus, $\mathbf{AC}^0$-Frege, plus query-to-communication lifting (Göös–Pitassi–Watson).
- **Key Open Bottlenecks**:
  1. Super-polynomial lower bounds for $\mathbf{TC}^0$-Frege or general Frege.
  2. Connecting feasible interpolation / proof complexity generators to non-monotone circuit lower bounds.

## 5. Descriptive Complexity & Structural / Fine-Grained Complexity
- **Core Idea**: Separate $\mathbf{FO}(\mathrm{LFP})$ from $\mathbf{SO}\exists$ on finite ordered structures (e.g., via Ehrenfeucht–Fraïssé / pebble games, Rossman's homomorphism preservation), or establish tight reductions under ETH/SETH.
- **Key Open Bottlenecks**: Extending pebble-game / finite-model-theoretic lower bounds in the presence of a linear order `<` (without order, $\mathbf{FO}(\mathrm{LFP}) \neq \mathbf{P}$ is easy via parity/counting).
