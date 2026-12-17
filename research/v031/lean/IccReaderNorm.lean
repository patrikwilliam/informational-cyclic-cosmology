import Mathlib.Analysis.Normed.Operator.Basic
import Mathlib.Tactic

noncomputable section
namespace IccReaderNorm

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F]

/-- Squared projected norm; its Born-rule interpretation is external. -/
def eventWeight (P : E →L[ℂ] F) (x : E) : ℝ := ‖P x‖ ^ 2

theorem zero_ideal_event (P : E →L[ℂ] F) (x y : E) {e : ℝ}
    (hP : ‖P‖ ≤ 1) (hy : P y = 0) (hxy : ‖x - y‖ ≤ e) :
    eventWeight P x ≤ e ^ 2 := by
  have he : 0 ≤ e := (norm_nonneg _).trans hxy
  have hnorm : ‖P x‖ ≤ e := by
    calc
      ‖P x‖ = ‖P (x - y)‖ := by rw [map_sub, hy, sub_zero]
      _ ≤ ‖P‖ * ‖x - y‖ := P.le_opNorm _
      _ ≤ 1 * ‖x - y‖ := mul_le_mul_of_nonneg_right hP (norm_nonneg _)
      _ ≤ e := by simpa using hxy
  unfold eventWeight
  nlinarith [norm_nonneg (P x)]

theorem conditional_zero_ideal_event (P : E →L[ℂ] F) (x y : E) {e p : ℝ}
    (hP : ‖P‖ ≤ 1) (hy : P y = 0) (hxy : ‖x - y‖ ≤ e)
    (hp : 0 < p) (hjoint : eventWeight P x ≤ p) :
    eventWeight P x / p ≤ min 1 (e ^ 2 / p) := by
  apply le_min
  · exact (div_le_one hp).mpr hjoint
  · exact div_le_div_of_nonneg_right (zero_ideal_event P x y hP hy hxy) hp.le

theorem support_event (P : E →L[ℂ] F) (x y : E) {s e : ℝ}
    (hP : ‖P‖ ≤ 1) (hy : ‖P y‖ ≤ s) (hxy : ‖x - y‖ ≤ e) :
    eventWeight P x ≤ (s + e) ^ 2 := by
  have hs : 0 ≤ s := (norm_nonneg _).trans hy
  have he : 0 ≤ e := (norm_nonneg _).trans hxy
  have hd : ‖P (x - y)‖ ≤ e :=
    (P.le_opNorm _).trans ((mul_le_mul_of_nonneg_right hP (norm_nonneg _)).trans
      (by simpa using hxy))
  have ht := norm_add_le (P (x - y)) (P y)
  rw [map_sub, sub_add_cancel] at ht
  rw [map_sub] at hd
  unfold eventWeight
  nlinarith [norm_nonneg (P x)]

/-- Conservation is supplied, but the residual interaction term is retained. -/
theorem energy_balance {k internal residual target radius cap : ℝ}
    (hbalance : k + internal + residual = 0)
    (hinternal : |internal - target| ≤ radius) (hresidual : |residual| ≤ cap) :
    |k + target| ≤ radius + cap := by
  have hi := abs_le.mp hinternal
  have hv := abs_le.mp hresidual
  apply abs_le.mpr
  constructor <;> linarith

theorem energy_interval {k target radius : ℝ} (h : |k + target| ≤ radius) :
    -target - radius ≤ k ∧ k ≤ -target + radius := by
  have ha := abs_le.mp h
  constructor <;> linarith

end IccReaderNorm
