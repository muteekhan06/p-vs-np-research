# Line-by-Line Deconstruction: Baker, Gill & Solovay (1975)

- **Paper ID**: `BGS1975`
- **Title**: *Relativizations of the $\mathcal{P} =? \mathcal{NP}$ question*
- **Authors**: Theodore Baker, John Gill, Robert Solovay
- **Venue / Year**: SIAM Journal on Computing, 4(4):431–442, 1975 (`doi:10.1137/0204037`)
- **Pillar**: Barriers (Barrier #1: Relativization)
- **Deconstruction Status**: Core Proof Mapped (Ready for Line-by-Line Expansion)

---

## 1. Core Thesis
There exist recursive oracles $A, B \subseteq \{0, 1\}^*$ such that:
$$\mathbf{P}^A = \mathbf{NP}^A \qquad \text{and} \qquad \mathbf{P}^B \neq \mathbf{NP}^B.$$
**Consequence**: Any proof technique that **relativizes** (i.e., remains valid verbatim when all Turing machines are given access to an arbitrary oracle $O$) **cannot** resolve $\mathbf{P}$ vs $\mathbf{NP}$. This immediately rules out pure diagonalization, standard simulation, and padding arguments.

---

## 2. Proof Skeleton

### Part 1: Oracle $A$ with $\mathbf{P}^A = \mathbf{NP}^A$
- Choose $A$ to be any $\mathbf{PSPACE}$-complete language (e.g., $\mathrm{TQBF}$).
- Then:
  $$\mathbf{NP}^A \subseteq \mathbf{NPSPACE}^A = \mathbf{PSPACE}^A = \mathbf{PSPACE} \subseteq \mathbf{P}^A \subseteq \mathbf{NP}^A.$$
- Therefore $\mathbf{P}^A = \mathbf{NP}^A$.

### Part 2: Oracle $B$ with $\mathbf{P}^B \neq \mathbf{NP}^B$
- Define the unary language for any oracle $B$:
  $$L(B) = \{ 1^n \mid \exists x \in \{0, 1\}^n,\; x \in B \}.$$
- Clearly $L(B) \in \mathbf{NP}^B$ for **every** oracle $B$ (nondeterministically guess $x \in \{0, 1\}^n$ and query $x \in^? B$).
- Construct $B$ in stages $i = 1, 2, \dots$ to diagonalize against an enumeration $\{M_1, M_2, \dots\}$ of all polynomial-time oracle Turing machines (with clock $p_i(n)$):
  - At stage $i$, pick $n_i$ larger than all strings previously queried or committed in stages $< i$, and large enough that $p_i(n_i) < 2^{n_i}$.
  - Simulate $M_i^{B_{i-1}}(1^{n_i})$ for at most $p_i(n_i)$ steps.
  - Record all strings queried by $M_i$ during this run; freeze their membership in $B$ as currently decided.
  - If $M_i$ accepts $1^{n_i}$, put **no** strings of length $n_i$ into $B$ (so $1^{n_i} \notin L(B)$).
  - If $M_i$ rejects $1^{n_i}$, since $M_i$ queried at most $p_i(n_i) < 2^{n_i}$ strings of length $n_i$, pick one **unqueried** string $x^* \in \{0, 1\}^{n_i}$ and add $x^*$ to $B$ (so $1^{n_i} \in L(B)$).
- By construction, no polynomial-time oracle TM $M_i^B$ decides $L(B)$. Hence $L(B) \in \mathbf{NP}^B \setminus \mathbf{P}^B$.

---

## 3. Audit Rule Extracted
> **Relativization Test**: Replace every TM $M$ in your proof with an oracle TM $M^O$. Does every step still go through? If **YES**, your proof is **DEAD** (it cannot prove $\mathbf{P} = \mathbf{NP}$ nor $\mathbf{P} \neq \mathbf{NP}$).
> **What breaks Relativization?** Arithmetization ($\mathbf{IP} = \mathbf{PSPACE}$), Cook–Levin local tableau inspection, PCPs, Williams' circuit-SAT-to-lower-bounds (via Easy Witness + PCP).
