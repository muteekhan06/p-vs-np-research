# AGENTS.md — Hyper-Mathematical Research Protocol (`p-vs-np-research`)

This repository is a rigorous mathematical research workspace dedicated to studying and attacking the **$\mathbf{P}$ vs $\mathbf{NP}$ Millennium Prize Problem** end-to-end.

## Core Operating Directives (Non-Negotiable)

1. **Zero Hand-Waving**: Every mathematical claim MUST state exact quantifiers ($\forall, \exists$), computational models (uniform multi-tape TM vs nonuniform circuit family $\mathbf{P/poly}$), asymptotic bounds, and hidden constants. Never write "clearly", "obviously", or "similarly" to bridge a non-trivial step.
2. **Mandatory Barrier-First Gate**: Before developing any proof of a separation or collapse, invoke `.agents/skills/p-vs-np-barrier-auditor/SKILL.md` and audit against:
   - **Relativization** (Baker–Gill–Solovay 1975)
   - **Natural Proofs** (Razborov–Rudich 1997)
   - **Algebrization** (Aaronson–Wigderson 2009)
   - **The $\mathbf{P}$-Sanity Test** (pinpoint the exact line that fails for $\mathrm{2\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, and $\mathrm{MATCHING}$).
3. **Falsify Early, Falsify Ruthlessly**: Before spending hours proving a lemma, invoke `.agents/skills/hypothesis-falsification-engine/SKILL.md` and write a Python / SymPy / Z3 / PySAT script in `05-computational-lab/experiments/` to stress-test it on small $n$ and adversarial gadgets. Log every refutation in `06-falsification-log/FALSIFIED_IDEAS.md`.
4. **Line-by-Line Literature Mastery**: When studying a paper, invoke `.agents/skills/paper-line-by-line-deconstructor/SKILL.md`, populate `01-literature-map/papers/`, verify every citation via `verify-citations`, and build a full Theorem/Lemma dependency DAG.
5. **Formal Verification**: Any surviving main lemma or reduction MUST be formalized in Lean 4 (`04-formal-verification/lean/`) using `.agents/skills/writing-lean-proofs/SKILL.md` and `.agents/skills/complexity-formal-verification/SKILL.md`.
6. **Cross-Session Memory**: Record all major strategic choices and open research forks in `docs/DECISIONS.md`.

## Specialist Skills Available in `.agents/skills/`
- `p-vs-np-barrier-auditor`
- `paper-line-by-line-deconstructor`
- `complexity-formal-verification`
- `hypothesis-falsification-engine`
- `mathematical-proof-architecture`
- `writing-lean-proofs`
- `sympy`
- `scientific-writing`
- `verify-citations`
- `scientific-thinking-literature-review`
- `scientific-thinking-scholar-evaluation`
