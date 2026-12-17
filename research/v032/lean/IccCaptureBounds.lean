import IccStatistical
import Mathlib.Analysis.Complex.Exponential

/-!
Scalar and classical-statistical consequences of Appendix H's capture bounds.
The capture law, its tail estimate, and the independent-erasure representation
are supplied model inputs, not derived from a dynamical or reservoir model here.
-/

noncomputable section
open scoped BigOperators

namespace IccCaptureBounds

open IccStatistical

/-- The degree-seven positive partial sum used in the capture certificate. -/
theorem exp_four_partial_sum :
    (∑ n ∈ Finset.range 8, (4 : ℝ) ^ n / (n.factorial : ℝ)) = 16319 / 315 := by
  norm_num [Finset.sum_range_succ, Nat.factorial]

theorem fifty_lt_exp_four : (50 : ℝ) < Real.exp 4 := by
  have h := Real.sum_le_exp_of_nonneg (x := (4 : ℝ)) (by norm_num) 8
  rw [exp_four_partial_sum] at h
  linarith

theorem exp_neg_four_lt_one_fiftieth : Real.exp (-4) < (1 : ℝ) / 50 := by
  rw [show (-4 : ℝ) = -(4 : ℝ) by norm_num, Real.exp_neg]
  simpa only [one_div] using
    (one_div_lt_one_div_of_lt (by norm_num : (0 : ℝ) < 50) fifty_lt_exp_four)

theorem survival_lower : (21 : ℝ) / 25 ≤ Real.exp (-(4 / 25 : ℝ)) := by
  have h := Real.add_one_le_exp (-(4 / 25 : ℝ))
  linarith

theorem survival_bounds :
    0 ≤ Real.exp (-(4 / 25 : ℝ)) ∧ Real.exp (-(4 / 25 : ℝ)) ≤ 1 := by
  constructor
  · exact (Real.exp_pos _).le
  · exact Real.exp_le_one_iff.mpr (by norm_num)

/-- The capture-tail estimate and the upper capture bound remain premises. -/
theorem capture_gap {pminus pplus : ℝ}
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    (1 : ℝ) / 15 < pminus - pplus := by
  linarith [exp_neg_four_lt_one_fiftieth]

/-- Labels are blank and captured; no event is conditioned away. -/
def binaryLaw (p : ℝ) : Fin 2 → ℝ := ![1 - p, p]

theorem binaryLaw_isProb {p : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 1) :
    IsProb (binaryLaw p) := by
  constructor
  · intro i
    fin_cases i <;> simp [binaryLaw] <;> linarith
  · simp [binaryLaw, Fin.sum_univ_succ]

theorem tv_binaryLaw (p q : ℝ) : tv (binaryLaw p) (binaryLaw q) = |p - q| := by
  simp [tv, binaryLaw, Fin.sum_univ_succ, abs_sub_comm q p]

/-- One common, input-independent survival probability; `none` is kept. -/
theorem erased_binaryLaw_isProb {s p : ℝ}
    (hs : 0 ≤ s) (hs1 : s ≤ 1) (hp : 0 ≤ p) (hp1 : p ≤ 1) :
    IsProb (erase s (binaryLaw p)) :=
  erase_isProb hs hs1 (binaryLaw_isProb hp hp1)

theorem tv_erased_binaryLaw {s : ℝ} (hs : 0 ≤ s) (p q : ℝ) :
    tv (erase s (binaryLaw p)) (erase s (binaryLaw q)) = s * |p - q| := by
  rw [tv_erase s hs, tv_binaryLaw]

/-- A survival lower bound is essential for a retained-record margin. -/
theorem retained_binary_margin {s pminus pplus : ℝ}
    (hs : (21 : ℝ) / 25 ≤ s)
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    (7 : ℝ) / 125 < tv (erase s (binaryLaw pminus)) (erase s (binaryLaw pplus)) := by
  have hg := capture_gap hminus hplus
  have hs0 : 0 ≤ s := by linarith
  rw [tv_erased_binaryLaw hs0, abs_of_pos (by linarith : 0 < pminus - pplus)]
  nlinarith

/-- The analysis point is T = 8 and mu = 1/50, hence survival exp(-4/25). -/
theorem retained_binary_margin_at_eight {pminus pplus : ℝ}
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    (7 : ℝ) / 125 <
      tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus))
        (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) :=
  retained_binary_margin survival_lower hminus hplus

/-- Normalization and the retained TV certificate for the two output laws. -/
theorem normalized_retained_binary_margin {pminus pplus : ℝ}
    (hm0 : 0 ≤ pminus) (hm1 : pminus ≤ 1)
    (hp0 : 0 ≤ pplus) (hp1 : pplus ≤ 1)
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus)) ∧
    IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) ∧
    (7 : ℝ) / 125 <
      tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus))
        (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) := by
  exact ⟨erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2 hm0 hm1,
    erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2 hp0 hp1,
    retained_binary_margin_at_eight hminus hplus⟩

/-- Any postprocessing of an input-independent first law has two-input error
at least half the distance between the second laws. -/
theorem constant_first_half_tv_le_max_error
    {X Y : Type*} [Fintype X] [Fintype Y]
    (P : Kernel X Y) (a : X → ℝ) (bminus bplus : Y → ℝ) :
    tv bminus bplus / 2 ≤
      max (tv bminus (post P a)) (tv bplus (post P a)) := by
  have h := witness_le_error P a a bminus bplus
    (le_max_left (tv bminus (post P a)) (tv bplus (post P a)))
    (le_max_right (tv bminus (post P a)) (tv bplus (post P a)))
  have hw : tv bminus bplus / 2 ≤ witness a a bminus bplus := by
    simpa only [witness, tv_self, sub_zero] using
      (le_max_right 0 (tv bminus bplus / 2))
  exact hw.trans h

/-- Classical first-to-second postprocessing, not a quantum-channel claim. -/
theorem constant_first_max_error {X : Type*} [Fintype X]
    (P : Kernel X (Option (Fin 2))) (a : X → ℝ)
    {pminus pplus : ℝ}
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    (7 : ℝ) / 250 <
      max (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus)) (post P a))
        (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) (post P a)) := by
  have hm := retained_binary_margin_at_eight hminus hplus
  have he := constant_first_half_tv_le_max_error P a
    (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus))
    (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus))
  linarith

/-- The end-to-end statement also certifies all laws being compared as
probability laws, including the postprocessed constant first record. -/
theorem normalized_constant_first_certificate {X : Type*} [Fintype X]
    (P : Kernel X (Option (Fin 2))) {a : X → ℝ} (ha : IsProb a)
    {pminus pplus : ℝ}
    (hm0 : 0 ≤ pminus) (hm1 : pminus ≤ 1)
    (hp0 : 0 ≤ pplus) (hp1 : pplus ≤ 1)
    (hminus : 3 / 5 - 10 * Real.exp (-4) ≤ pminus)
    (hplus : pplus ≤ 1 / 3) :
    IsProb (post P a) ∧
    IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus)) ∧
    IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) ∧
    (7 : ℝ) / 250 <
      max (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pminus)) (post P a))
        (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw pplus)) (post P a)) := by
  exact ⟨post_isProb P ha,
    erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2 hm0 hm1,
    erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2 hp0 hp1,
    constant_first_max_error P a hminus hplus⟩

/-- The factor 1/2 in the two-input error bound is sharp, even for normalized
laws at the specified survival probability and captures satisfying the tails.
The constant simulator outputs the midpoint law. -/
theorem full_tv_error_bound_counterexample :
    ∃ (a : Fin 1 → ℝ) (P : Kernel (Fin 1) (Option (Fin 2))),
      IsProb a ∧
      IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 1)) ∧
      IsProb (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 0)) ∧
      3 / 5 - 10 * Real.exp (-4) ≤ (1 : ℝ) ∧ (0 : ℝ) ≤ 1 / 3 ∧
      max (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 1)) (post P a))
        (tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 0)) (post P a)) =
        Real.exp (-(4 / 25 : ℝ)) / 2 ∧
      Real.exp (-(4 / 25 : ℝ)) / 2 <
        tv (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 1))
          (erase (Real.exp (-(4 / 25 : ℝ))) (binaryLaw 0)) := by
  let s := Real.exp (-(4 / 25 : ℝ))
  let a : Fin 1 → ℝ := fun _ => 1
  let q := erase s (binaryLaw (1 / 2))
  have hq : IsProb q :=
    erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2 (by norm_num) (by norm_num)
  let P : Kernel (Fin 1) (Option (Fin 2)) :=
    ⟨fun y _ => q y, fun y _ => hq.1 y, fun _ => hq.2⟩
  have hpost : post P a = q := by
    funext y
    simp [post, P, a]
  refine ⟨a, P, ?_, ?_, ?_, ?_, by norm_num, ?_, ?_⟩
  · constructor
    · intro x
      norm_num [a]
    · norm_num [a, Fin.sum_univ_succ]
  · exact erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2
      (by norm_num) (by norm_num)
  · exact erased_binaryLaw_isProb survival_bounds.1 survival_bounds.2
      (by norm_num) (by norm_num)
  · have h := Real.exp_pos (-4)
    linarith
  · rw [hpost]
    change max (tv (erase s (binaryLaw 1)) (erase s (binaryLaw (1 / 2))))
      (tv (erase s (binaryLaw 0)) (erase s (binaryLaw (1 / 2)))) = s / 2
    rw [tv_erased_binaryLaw survival_bounds.1, tv_erased_binaryLaw survival_bounds.1]
    norm_num
    ring
  · rw [tv_erased_binaryLaw survival_bounds.1]
    norm_num
    exact Real.exp_pos _

/-- A sound counterexample: normalized capture laws obey the capture bounds,
but total erasure destroys the margin. Survival cannot be omitted. -/
theorem zero_survival_counterexample :
    IsProb (binaryLaw (3 / 5)) ∧ IsProb (binaryLaw (1 / 3)) ∧
    3 / 5 - 10 * Real.exp (-4) ≤ (3 : ℝ) / 5 ∧
    ((1 : ℝ) / 3 ≤ 1 / 3) ∧
    IsProb (erase 0 (binaryLaw (3 / 5))) ∧
    IsProb (erase 0 (binaryLaw (1 / 3))) ∧
    tv (erase 0 (binaryLaw (3 / 5))) (erase 0 (binaryLaw (1 / 3))) = 0 := by
  refine ⟨binaryLaw_isProb (by norm_num) (by norm_num),
    binaryLaw_isProb (by norm_num) (by norm_num), ?_, le_rfl,
    erased_binaryLaw_isProb (by norm_num) (by norm_num) (by norm_num) (by norm_num),
    erased_binaryLaw_isProb (by norm_num) (by norm_num) (by norm_num) (by norm_num), ?_⟩
  · have h := Real.exp_pos (-4)
    linarith
  · rw [tv_erased_binaryLaw (by norm_num : (0 : ℝ) ≤ 0), zero_mul]

theorem no_margin_without_survival :
    ¬ ∀ s pminus pplus : ℝ,
      0 ≤ s → s ≤ 1 →
      0 ≤ pminus → pminus ≤ 1 → 0 ≤ pplus → pplus ≤ 1 →
      3 / 5 - 10 * Real.exp (-4) ≤ pminus → pplus ≤ 1 / 3 →
      (7 : ℝ) / 125 < tv (erase s (binaryLaw pminus)) (erase s (binaryLaw pplus)) := by
  intro h
  have hc := zero_survival_counterexample
  have hf := h 0 (3 / 5) (1 / 3) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hc.2.2.1 le_rfl
  rw [hc.2.2.2.2.2.2] at hf
  norm_num at hf

end IccCaptureBounds
