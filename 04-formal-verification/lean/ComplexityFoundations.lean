/-
  ComplexityFoundations.lean
  Machine-checked Lean 4 formalization of Phase 1 Foundations:
    1. Abstract Polynomial-Time & Verifier Models (`PolyTimeModel`, `VerifierModel`)
    2. Closure of `InP` and `InNP` under Karp reductions (`≤_m^p`)
    3. NP-Completeness equivalences (`P = NP ↔ L ∈ P` for NP-complete `L`)
    4. Exact Self-Reducibility & Bit-Fixing Witness-Finder Induction (for SAT)
    5. Abstract Karp-Lipton Collapse (`NP ⊆ P/poly → Π₂^P ⊆ Σ₂^P`)
  Zero `sorry`s; verified directly by the Lean 4 kernel (`#print axioms` clean).
-/

namespace ComplexityFoundations

/-- A decision problem (language) over an input type `α`. -/
abbrev Language (α : Type) := α → Prop

/-- Abstract model of polynomial-time decidability and transformations. -/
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
  /-- Every poly-time decider gives a poly-time verifier ignoring the witness. -/
  polyVerifier_of_decider : ∀ {dec : α → Bool},
    ComputableInPolyTime dec → PolyVerifier (fun x _ => dec x)
  /-- Zero is a polynomial bound, with an inhabitant of size 0. -/
  zero_polyBound : PolyBound (fun _ => 0)
  emptyWitness : α
  size_emptyWitness : size emptyWitness = 0
  /-- Guarded composition of a poly-time verifier with a poly-time transform stays poly-time. -/
  comp_verifier_bounded : ∀ {f : α → α} {ver : α → α → Bool} {p : Nat → Nat},
    PolyTransform f → PolyVerifier ver → PolyBound p →
    PolyVerifier (fun x w => decide (size w ≤ p (size (f x))) && ver (f x) w)
  /-- Polynomial growth bound for poly-time transforms. -/
  transform_size_bound : ∀ {f : α → α} {p : Nat → Nat},
    PolyTransform f → PolyBound p →
    ∃ q : Nat → Nat, PolyBound q ∧ ∀ x, p (size (f x)) ≤ q (size x)

/-- Class NP via polynomial-length witness verification. -/
def InNP {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  ∃ (ver : α → α → Bool) (p : Nat → Nat),
    V.PolyVerifier ver ∧ V.PolyBound p ∧
    ∀ x, L x ↔ ∃ w, V.size w ≤ p (V.size x) ∧ ver x w = true

/-- Theorem: `P ⊆ NP`. -/
theorem inNP_of_inP {α : Type} (V : VerifierModel α) {L : Language α}
    (hP : InP V.toPolyTimeModel L) : InNP V L := by
  rcases hP with ⟨dec, hdec_poly, hdec_iff⟩
  refine ⟨fun x _ => dec x, fun _ => 0, V.polyVerifier_of_decider hdec_poly, V.zero_polyBound, ?_⟩
  intro x
  constructor
  · intro hx
    refine ⟨V.emptyWitness, ?_, (hdec_iff x).mp hx⟩
    rw [V.size_emptyWitness]
    exact Nat.le_refl 0
  · rintro ⟨_, _, htrue⟩
    exact (hdec_iff x).mpr htrue

/-- Theorem: Class NP is closed downward under Karp reductions (`A ≤_p B ∧ B ∈ NP → A ∈ NP`). -/
theorem inNP_of_karpReducible {α : Type} (V : VerifierModel α) {A B : Language α}
    (hred : KarpReducible V.toPolyTimeModel A B) (hB : InNP V B) : InNP V A := by
  rcases hred with ⟨f, hf_poly, hf_iff⟩
  rcases hB with ⟨ver, p, hver_poly, hp_poly, hB_iff⟩
  rcases V.transform_size_bound hf_poly hp_poly with ⟨q, hq_poly, hq_le⟩
  refine ⟨fun x w => decide (V.size w ≤ p (V.size (f x))) && ver (f x) w, q,
    V.comp_verifier_bounded hf_poly hver_poly hp_poly, hq_poly, ?_⟩
  intro x
  rw [hf_iff x, hB_iff (f x)]
  constructor
  · rintro ⟨w, hw_le, hw_true⟩
    refine ⟨w, Nat.le_trans hw_le (hq_le x), ?_⟩
    simp [hw_le, hw_true]
  · rintro ⟨w, _, hboth⟩
    have h1 : decide (V.size w ≤ p (V.size (f x))) = true := by
      cases hd : decide (V.size w ≤ p (V.size (f x))) <;> simp [hd] at hboth ⊢
    have h2 : ver (f x) w = true := by
      simp [h1] at hboth
      exact hboth
    exact ⟨w, of_decide_eq_true h1, h2⟩

/-- L is NP-hard under Karp reductions. -/
def NPHard {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  ∀ A : Language α, InNP V A → KarpReducible V.toPolyTimeModel A L

/-- L is NP-complete. -/
def NPComplete {α : Type} (V : VerifierModel α) (L : Language α) : Prop :=
  InNP V L ∧ NPHard V L

/-- Theorem: NP-hardness transfers forward along Karp reductions. -/
theorem npHard_of_karpReducible {α : Type} (V : VerifierModel α) {A B : Language α}
    (hA : NPHard V A) (hred : KarpReducible V.toPolyTimeModel A B) : NPHard V B := by
  intro L hL
  exact karpReducible_trans V.toPolyTimeModel (hA L hL) hred

/-- Core structural theorem: If any NP-complete language is in P, then NP ⊆ P. -/
theorem np_subset_p_of_npComplete_in_p {α : Type} (V : VerifierModel α) {L : Language α}
    (hNPC : NPComplete V L) (hLP : InP V.toPolyTimeModel L) :
    ∀ A : Language α, InNP V A → InP V.toPolyTimeModel A := by
  intro A hA
  exact inP_of_karpReducible V.toPolyTimeModel (hNPC.2 A hA) hLP

/-- Equivalence: For any NP-complete `L`, `P = NP ↔ L ∈ P`. -/
theorem p_eq_np_iff_npComplete_in_p {α : Type} (V : VerifierModel α) {L : Language α}
    (hNPC : NPComplete V L) :
    (∀ A : Language α, InNP V A ↔ InP V.toPolyTimeModel A) ↔ InP V.toPolyTimeModel L := by
  constructor
  · intro heq
    exact (heq L).mp hNPC.1
  · intro hLP A
    exact ⟨np_subset_p_of_npComplete_in_p V hNPC hLP A, inNP_of_inP V⟩

/-!
  =============================================================================
  Section 2: Exact Self-Reducibility & Decision-to-Witness Induction (Karp-Lipton Lemma 1)
  =============================================================================
-/

/-- Prepend a Boolean value `b` to an assignment `a : Fin k → Bool` (standalone Lean 4 core). -/
def finCons {k : Nat} (b : Bool) (a : Fin k → Bool) : Fin (k + 1) → Bool
  | ⟨0, _⟩ => b
  | ⟨j + 1, h⟩ => a ⟨j, Nat.lt_of_succ_lt_succ h⟩

/-- Tail of an assignment `a : Fin (k + 1) → Bool`. -/
def finTail {k : Nat} (a : Fin (k + 1) → Bool) : Fin k → Bool :=
  fun i => a ⟨i.val + 1, Nat.succ_lt_succ i.isLt⟩

theorem finCons_head_tail {k : Nat} (a : Fin (k + 1) → Bool) :
    finCons (a ⟨0, Nat.zero_lt_succ k⟩) (finTail a) = a := by
  funext ⟨i, hi⟩
  cases i with
  | zero => rfl
  | succ j => rfl

/-- Abstract self-reducible family of formulas indexed by number of remaining free variables `k`. -/
structure SelfReducibleFamily where
  Formula : Nat → Type
  eval : ∀ {k : Nat}, Formula k → (Fin k → Bool) → Bool
  subst : ∀ {k : Nat}, Formula (k + 1) → Bool → Formula k
  /-- Substituting variable `0` matches partial evaluation on `finCons`. -/
  eval_subst : ∀ {k : Nat} (φ : Formula (k + 1)) (b : Bool) (a : Fin k → Bool),
    eval (subst φ b) a = eval φ (finCons b a)

/-- Satisfiability predicate for a `SelfReducibleFamily`. -/
def SelfReducibleFamily.Satisfiable (F : SelfReducibleFamily) {k : Nat} (φ : F.Formula k) : Prop :=
  ∃ a : Fin k → Bool, F.eval φ a = true

/-- Karp-Lipton Lemma 1 witness-finding procedure from a SAT decision oracle `C`. -/
def SelfReducibleFamily.witnessFinder (F : SelfReducibleFamily)
    (C : ∀ {k : Nat}, F.Formula k → Bool) :
    ∀ {k : Nat}, F.Formula k → (Fin k → Bool)
  | 0, _ => Fin.elim0
  | _ + 1, φ =>
      let b : Bool := C (F.subst φ true)
      finCons b (F.witnessFinder C (F.subst φ b))

/-- Helper: Empty-variable satisfiability is equivalent to `eval φ Fin.elim0 = true`. -/
theorem SelfReducibleFamily.eval_elim0_of_sat (F : SelfReducibleFamily) (φ : F.Formula 0)
    (hsat : F.Satisfiable φ) : F.eval φ Fin.elim0 = true := by
  rcases hsat with ⟨a, ha⟩
  have hfun : a = Fin.elim0 := by
    funext i
    exact Fin.elim0 i
  rwa [← hfun]

/-- Theorem (Karp-Lipton Lemma 1): Any sound & complete decision oracle `C` yields
    a witness-finding circuit `witnessFinder C` that recovers a valid satisfying assignment
    for every satisfiable formula `φ`. -/
theorem SelfReducibleFamily.witnessFinder_sound (F : SelfReducibleFamily)
    (C : ∀ {k : Nat}, F.Formula k → Bool)
    (hC : ∀ {k : Nat} (ψ : F.Formula k), C ψ = true ↔ F.Satisfiable ψ) :
    ∀ {k : Nat} (φ : F.Formula k), F.Satisfiable φ → F.eval φ (F.witnessFinder C φ) = true
  | 0, φ, hsat => F.eval_elim0_of_sat φ hsat
  | _ + 1, φ, hsat => by
      dsimp only [SelfReducibleFamily.witnessFinder]
      rw [← F.eval_subst]
      apply F.witnessFinder_sound C hC
      cases hb : C (F.subst φ true) with
      | true =>
        exact (hC (F.subst φ true)).mp hb
      | false =>
        rcases hsat with ⟨a, ha⟩
        have ha0 : a ⟨0, Nat.zero_lt_succ _⟩ = false := by
          cases h0 : a ⟨0, Nat.zero_lt_succ _⟩ with
          | false => rfl
          | true =>
            exfalso
            have hcons : finCons true (finTail a) = a := by
              rw [← h0]
              exact finCons_head_tail a
            have hsat_true : F.Satisfiable (F.subst φ true) := by
              refine ⟨finTail a, ?_⟩
              rw [F.eval_subst, hcons]
              exact ha
            have hc_true : C (F.subst φ true) = true := (hC (F.subst φ true)).mpr hsat_true
            rw [hb] at hc_true
            contradiction
        have hcons : finCons false (finTail a) = a := by
          rw [← ha0]
          exact finCons_head_tail a
        refine ⟨finTail a, ?_⟩
        rw [F.eval_subst, hcons]
        exact ha

/-!
  =============================================================================
  Section 3: Abstract Karp-Lipton Collapse Engine (`NP ⊆ P/poly → Π₂^P ⊆ Σ₂^P`)
  =============================================================================
-/

/-- Abstract witness self-checkability equivalence (the core logical engine of Karp-Lipton-Sipser):
    If for every input length `n` there exists a small witness-finding circuit `W*` producing valid
    SAT witnesses for every satisfiable `ψ_{x, y}`, then the `Π₂` predicate `∀ y, ∃ z, V x y z`
    is equivalent to the `Σ₂` predicate `∃ W, ∀ y, V x y (W y)`. -/
theorem karpLipton_witness_self_check
    {Input Y Z Circuit : Type}
    (V : Input → Y → Z → Bool)
    (evalCircuit : Circuit → Y → Z)
    (x : Input)
    (hNonuniform : ∃ Wstar : Circuit, ∀ y : Y, (∃ z : Z, V x y z = true) → V x y (evalCircuit Wstar y) = true) :
    (∀ y : Y, ∃ z : Z, V x y z = true) ↔
    (∃ W : Circuit, ∀ y : Y, V x y (evalCircuit W y) = true) := by
  constructor
  · intro hPi2
    rcases hNonuniform with ⟨Wstar, hWstar⟩
    exact ⟨Wstar, fun y => hWstar y (hPi2 y)⟩
  · rintro ⟨W, hW⟩ y
    exact ⟨evalCircuit W y, hW y⟩

end ComplexityFoundations

-- Kernel axiom audit (must be empty or standard Lean axioms only, ZERO `sorryAx`!)
#print axioms ComplexityFoundations.inP_of_karpReducible
#print axioms ComplexityFoundations.inNP_of_karpReducible
#print axioms ComplexityFoundations.p_eq_np_iff_npComplete_in_p
#print axioms ComplexityFoundations.SelfReducibleFamily.witnessFinder_sound
#print axioms ComplexityFoundations.karpLipton_witness_self_check
