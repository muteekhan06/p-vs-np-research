# Complexity Class Landscape

Understanding $\mathbf{P}$ vs $\mathbf{NP}$ requires seeing how $\mathbf{P}$ and $\mathbf{NP}$ sit inside the broader hierarchy of deterministic, nondeterministic, randomized, interactive, nonuniform, and algebraic complexity classes.

## 1. Inclusion Hierarchy

```mermaid
flowchart BT
    AC0["AC^0"] --> ACC0["ACC^0"]
    ACC0 --> TC0["TC^0"]
    TC0 --> NC1["NC^1"]
    NC1 --> L["L"]
    L --> NL["NL"]
    NL --> P["P"]
    P --> BPP["BPP"]
    P --> NP["NP"]
    P --> coNP["coNP"]
    BPP --> Sigma2["Sigma_2^P ∩ Pi_2^P"]
    NP --> PH["PH (Polynomial Hierarchy)"]
    coNP --> PH
    Sigma2 --> PH
    NP --> PPoly["P/poly (if NP ⊆ P/poly -> PH collapses to Sigma_2^P)"]
    P --> PPoly
    PH --> PSPACE["PSPACE = IP"]
    PSPACE --> EXP["EXP"]
    EXP --> NEXP["NEXP"]
    NEXP --> EXPSPACE["EXPSPACE"]
```

## 2. Known Unconditional Separations vs Major Open Questions

| Separation | Status | Landmark Proof |
| :--- | :--- | :--- |
| $\mathbf{P} \subsetneq \mathbf{EXP}$ | **PROVEN** | Time Hierarchy Theorem (Hartmanis–Stearns 1965) |
| $\mathbf{NP} \subsetneq \mathbf{NEXP}$ | **PROVEN** | Nondeterministic Time Hierarchy (Cook 1973; Seiferas–Fischer–Meyer 1978) |
| $\mathbf{L} \subsetneq \mathbf{PSPACE}$ | **PROVEN** | Space Hierarchy Theorem (Stearns–Hartmanis–Lewis 1965) |
| $\mathbf{AC}^0 \subsetneq \mathbf{TC}^0$ | **PROVEN** | $\mathrm{PARITY} \notin \mathbf{AC}^0$ (Furst–Saxe–Sipser 1984; Ajtai 1983; Håstad 1986) |
| $\mathbf{AC}^0[p] \subsetneq \mathbf{TC}^0$ | **PROVEN** | Razborov (1987); Smolensky (1987) |
| $\mathbf{NEXP} \not\subseteq \mathbf{ACC}^0$ | **PROVEN** | Williams (2011/2014) — Algorithmic Method |
| $\mathbf{L} \text{ vs } \mathbf{P}$ | **OPEN** | — |
| $\mathbf{P} \text{ vs } \mathbf{NP}$ | **OPEN** | Millennium Prize Problem |
| $\mathbf{NP} \text{ vs } \mathbf{coNP}$ | **OPEN** | Equivalent to super-polynomial proof systems (Cook–Reckhow 1979) |
| $\mathbf{P} \text{ vs } \mathbf{PSPACE}$ | **OPEN** | Even $\mathbf{L} \neq \mathbf{NP}$ is open! |
| $\mathbf{NP} \text{ vs } \mathbf{P/poly}$ | **OPEN** | Stronger than $\mathbf{P} \neq \mathbf{NP}$; Karp–Lipton (1980) |
| $\mathbf{EXP} \text{ vs } \mathbf{P/poly}$ | **OPEN** | Would follow from $\mathbf{NP} \not\subseteq \mathbf{P/poly}$ |
| $\mathbf{VP} \text{ vs } \mathbf{VNP}$ | **OPEN** | Valiant's algebraic analogue (Permanent vs Determinant) |

## 3. Critical Collapse Theorems (Structural Leverage)

1. **Karp–Lipton (1980)**: If $\mathbf{NP} \subseteq \mathbf{P/poly}$, then $\mathbf{PH} = \Sigma_2^P = \Pi_2^P$.
2. **Kannan (1982)**: For every $k$, $\Sigma_2^P \cap \Pi_2^P \not\subseteq \mathrm{SIZE}(n^k)$.
3. **Toda's Theorem (1991)**: $\mathbf{PH} \subseteq \mathbf{P}^{\#\mathbf{P}}$.
4. **Shamir's Theorem (1992)**: $\mathbf{IP} = \mathbf{PSPACE}$ (non-relativizing!).
5. **Impagliazzo–Kabanets–Wigderson (2002)**: $\mathbf{NEXP} \subseteq \mathbf{P/poly} \iff \mathbf{NEXP} = \mathbf{MA}$.
6. **Impagliazzo–Wigderson (1997)**: If $\mathbf{E}$ requires $2^{\Omega(n)}$-size circuits, then $\mathbf{P} = \mathbf{BPP}$.
7. **Williams (2011)**: Non-trivial $\mathcal{C}$-Circuit-SAT algorithms ($2^n / n^{\omega(1)}$) imply $\mathbf{NEXP} \not\subseteq \mathcal{C}$.
