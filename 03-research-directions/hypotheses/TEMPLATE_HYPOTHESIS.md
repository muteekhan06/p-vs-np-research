# Hypothesis Card: [H-XXX] [Short Descriptive Title]

- **ID**: `H-XXX`
- **Date Opened**: `YYYY-MM-DD`
- **Target Paradigm**: `[Williams | Meta-Complexity | GCT | Proof Complexity | Descriptive | Other]`
- **Status**: `[Draft | Barrier-Audited | Testing in Lab | Falsified | Proof-in-Progress | Lean-Verified]`

---

## 1. Exact Mathematical Statement
> Write the conjecture/lemma with **100% explicit quantifiers**, domains, uniformity conditions, and asymptotic parameters.

$$\forall \dots, \exists \dots : \dots$$

## 2. Role in the Larger Proof Architecture
- **What does this lemma imply if true?**
- **What known theorems does it rely on?**

## 3. Mandatory Three-Barrier Audit
- **Relativization**: Exact line/mechanism that breaks under an arbitrary oracle $O$:
- **Natural Proofs**: Does it break Largeness or Constructivity? Exact reason:
- **Algebrization**: Exact line/mechanism that breaks under an algebraic oracle extension $\tilde{A}$:
- **$\mathbf{P}$-Sanity Check**: Exact line where the argument fails for $\mathrm{2\text{-}SAT}$, $\mathrm{XOR\text{-}SAT}$, and $\mathrm{MATCHING}$:

## 4. Computational Falsification Plan
- **Script Path**: `05-computational-lab/experiments/h_xxx_test.py`
- **Small-$n$ Exhaustive / Adversarial Test**:
- **Observed Result**: `[Not Run | Passed up to n=X | FALSIFIED with counterexample]`

## 5. Proof Skeleton / Scratchpad
1. ...
2. ...
