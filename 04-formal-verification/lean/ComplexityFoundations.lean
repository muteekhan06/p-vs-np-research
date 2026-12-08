/-
  ComplexityFoundations.lean
  Abstract, machine-checked Lean 4 scaffolding for P, NP, Polynomial-Time Reductions,
  and NP-Completeness. Designed to be instantiated with a concrete Turing machine
  or Boolean circuit model (e.g., Mathlib's `Computability.TM2` / `Primrec`).
-/

namespace ComplexityFoundations

/-- A decision problem (language) over an input type `α`. -/
abbrev Language (α : Type) := α → Prop

/-- Abstract model of a polynomial-time computable function `f : α → β`
    parameterized by a size function and an abstract computation cost predicate. -/
structure PolyTimeModel (α : Type) where
  size : α → Nat
  ComputableInPolyTime : (α → Bool) → Prop
  PolyTransform : (α → α) → Prop
  comp_poly : ∀ {f : α → α} {g : α → Bool},
    PolyTransform f → ComputableInPolyTime g → ComputableInPolyTime (fun x => g (f x))
  id_poly : PolyTransform id
  trans_poly : ∀ {f g : α → α}, PolyTransform f → PolyTransform g → PolyTransform (g ∘ f)

/-- Class P relative to a `PolyTimeModel`. -/
def InP {α : Type} (M : PolyTimeModel α) (L : Language α) : Prop :=
  ∃ dec : α → Bool, M.ComputableInPolyTime dec ∧ ∀ x, L x ↔ dec x = true

/-- Polynomial-time many-one (Karp) reduction `A ≤_p B`. -/
def KarpReducible {α : Type} (M : PolyTimeModel α) (A B : Language α) : Prop :=
  ∃ f : α → α, M.PolyTransform f ∧ ∀ x, A x ↔ B (f x)

/-- Theorem: Class P is closed downward under Karp reductions. -/
theorem inP_of_karpReducible {α : Type} (M : PolyTimeModel α) {A B : Language α}
    (hred : KarpReducible M A B) (hB : InP M B) : InP M A := by
  rcases hred with ⟨f, hf_poly, hf_iff⟩
  rcases hB with ⟨decB, hdecB_poly, hdecB_iff⟩
  refine ⟨fun x => decB (f x), M.comp_poly hf_poly hdecB_poly, ?_⟩
  intro x
  rw [hf_iff x, hdecB_iff (f x)]

/-- Theorem: Karp reducibility is reflexive. -/
theorem karpReducible_refl {α : Type} (M : PolyTimeModel α) (A : Language α) :
    KarpReducible M A A :=
  ⟨id, M.id_poly, fun _ => Iff.rfl⟩

/-- Theorem: Karp reducibility is transitive. -/
theorem karpReducible_trans {α : Type} (M : PolyTimeModel α) {A B C : Language α}
    (hAB : KarpReducible M A B) (hBC : KarpReducible M B C) :
    KarpReducible M A C := by
  rcases hAB with ⟨f, hf_poly, hf_iff⟩
  rcases hBC with ⟨g, hg_poly, hg_iff⟩
  refine ⟨g ∘ f, M.trans_poly hf_poly hg_poly, ?_⟩
  intro x
  exact (hf_iff x).trans (hg_iff (f x))

/-- Abstract NP definition parameterized by a verifier model over pairs `(x, w)`. -/
structure VerifierModel (α : Type) extends PolyTimeModel α where
  PolyVerifier : (α → α → Bool) → Prop
  PolyBound : (Nat → Nat) → Prop

/-- Class NP via polynomial-length witness verification. -/
def InNP {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  ∃ (ver : α → α → Bool) (p : Nat → Nat),
    V.PolyVerifier ver ∧ V.PolyBound p ∧
    ∀ x, L x ↔ ∃ w, V.size w ≤ p (V.size x) ∧ ver x w = true

/-- L is NP-hard under Karp reductions. -/
def NPHard {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  ∀ A : Language α, InNP V A → KarpReducible V.toPolyTimeModel A L

/-- L is NP-complete. -/
def NPComplete {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  InNP V L ∧ NPHard V L

/-- Core structural theorem: If any NP-complete language is in P, then NP ⊆ P. -/
theorem np_subset_p_of_npComplete_in_p {α : Type} (V : VerifierModel α) {L : Language α}
    (hNPC : NPComplete V L) (hLP : InP V.toPolyTimeModel L) :
    ∀ A : Language α, InNP V A → InP V.toPolyTimeModel A := by
  intro A hA
  exact inP_of_karpReducible V.toPolyTimeModel (hNPC.2 A hA) hLP

end ComplexityFoundations
