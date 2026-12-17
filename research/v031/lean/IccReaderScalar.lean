import IccReaderNorm
import Mathlib.Data.Real.Sqrt

noncomputable section
namespace IccReaderScalar

def duration : ℝ := 27 / 500000000
def strengthCap : ℝ := (22 / 7) * 10^8
def qCap : ℝ := 9 / (5 * 10^33)
def sqrtQCap : ℝ := 43 / 10^18
def tailCap : ℝ := 12 / 10^17
def driftCap : ℝ := 4 * strengthCap * duration^2 / 2
def curvatureCap : ℝ := duration * 166 / 2
def holdingCap : ℝ := strengthCap * sqrtQCap
def errorCap : ℝ := driftCap + curvatureCap + tailCap + holdingCap
def interactionCap : ℝ := strengthCap * (sqrtQCap + errorCap)^2
def energyRadius : ℝ := (1671 / 100) * errorCap + interactionCap
def kineticLower : ℝ := -(184 / 75) - energyRadius
def kineticUpper : ℝ := -(184 / 75) + energyRadius

theorem b2_enclosure {p s : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 22 / 7)
    (hs : s ≤ 7 / 4) : s * 25 + 20 * p + 6 * p^2 < 166 := by
  have hp2 : p^2 ≤ (22 / 7 : ℝ)^2 := by nlinarith
  nlinarith

theorem tail_enclosures {q : ℝ} (hq : q ≤ qCap) :
    Real.sqrt q ≤ sqrtQCap ∧ 2 * Real.sqrt (2 * q) ≤ tailCap := by
  constructor
  · apply (Real.sqrt_le_left (by norm_num [sqrtQCap])).mpr
    unfold qCap at hq
    norm_num [sqrtQCap]
    linarith
  · have h : Real.sqrt (2 * q) ≤ tailCap / 2 := by
      apply (Real.sqrt_le_left (by norm_num [tailCap])).mpr
      unfold qCap at hq
      norm_num [tailCap]
      linarith
    linarith

/-- Analytic inputs are component estimates, not the desired total conclusion. -/
theorem total_error_enclosure {dD dK t h e : ℝ}
    (hdD : dD ≤ driftCap) (hdK : dK ≤ curvatureCap)
    (ht : t ≤ tailCap) (hh : h ≤ holdingCap) (he : e ≤ dD + dK + t + h) :
    e ≤ errorCap := by
  unfold errorCap
  linarith

def resourceError (p s q : ℝ) : ℝ :=
  4 * (p * 10^8) * duration^2 / 2 +
  duration * (s * 25 + 20 * p + 6 * p^2) / 2 +
  2 * Real.sqrt (2 * q) + (p * 10^8) * Real.sqrt q

/-- p represents pi and s represents sqrt(3); their analytic caps are explicit. -/
theorem resource_error_enclosure {p s q : ℝ}
    (hp0 : 0 ≤ p) (hp : p ≤ 22 / 7) (hs : s ≤ 7 / 4) (hq : q ≤ qCap) :
    resourceError p s q ≤ errorCap := by
  have hl : p * 10^8 ≤ strengthCap := by unfold strengthCap; linarith
  have hd : 4 * (p * 10^8) * duration^2 / 2 ≤ driftCap := by
    unfold driftCap duration strengthCap
    nlinarith
  have hk : duration * (s * 25 + 20 * p + 6 * p^2) / 2 ≤ curvatureCap := by
    have hb := b2_enclosure hp0 hp hs
    unfold curvatureCap duration
    linarith
  have ht := tail_enclosures hq
  have hh : (p * 10^8) * Real.sqrt q ≤ holdingCap :=
    mul_le_mul hl ht.1 (Real.sqrt_nonneg q) (by norm_num [strengthCap])
  exact total_error_enclosure hd hk ht.2 hh (le_refl _)

theorem exact_error : errorCap = 1107475000021 / 175000000000000000 := by
  norm_num [errorCap, driftCap, strengthCap, duration, curvatureCap, tailCap,
    holdingCap, sqrtQCap]

theorem error_small : 0 < errorCap ∧ errorCap < 633 / 10^8 := by
  rw [exact_error]
  norm_num

theorem interaction_enclosure {lam s e : ℝ}
    (hl0 : 0 ≤ lam) (hl : lam ≤ strengthCap)
    (hs0 : 0 ≤ s) (hs : s ≤ sqrtQCap)
    (he0 : 0 ≤ e) (he : e ≤ errorCap) :
    lam * (s + e)^2 ≤ interactionCap := by
  have hsum : 0 ≤ s + e := add_nonneg hs0 he0
  have hsumle : s + e ≤ sqrtQCap + errorCap := add_le_add hs he
  have hsq : (s + e)^2 ≤ (sqrtQCap + errorCap)^2 := by nlinarith
  exact (mul_le_mul_of_nonneg_left hsq hl0).trans
    (mul_le_mul_of_nonneg_right hl (sq_nonneg _))

theorem exact_energy_bounds :
    kineticLower > -(246603 / 100000 : ℝ) ∧
    kineticUpper < -(244064 / 100000 : ℝ) ∧ kineticUpper < 0 := by
  norm_num [kineticLower, kineticUpper, energyRadius, interactionCap, exact_error,
    strengthCap, sqrtQCap]

theorem negative_depletion {k internal residual e : ℝ}
    (hbalance : k + internal + residual = 0)
    (hinternal : |internal - 184 / 75| ≤ (1671 / 100) * e)
    (hresidual : |residual| ≤ interactionCap) (he : e ≤ errorCap) :
    kineticLower ≤ k ∧ k ≤ kineticUpper ∧ k < 0 := by
  have hb := IccReaderNorm.energy_balance hbalance hinternal hresidual
  have hr : |k + 184 / 75| ≤ energyRadius := by
    unfold energyRadius
    linarith
  have hi := IccReaderNorm.energy_interval hr
  have hn := exact_energy_bounds.2.2
  change kineticLower ≤ k ∧ k ≤ kineticUpper at hi
  exact ⟨hi.1, hi.2, hi.2.trans_lt hn⟩

theorem reader_energy_interval {energy e : ℝ}
    (h : |energy - 5 / 2| ≤ 4 * e) (he : e ≤ errorCap) :
    5 / 2 - 4 * errorCap ≤ energy ∧ energy ≤ 5 / 2 + 4 * errorCap := by
  have hi := abs_le.mp h
  constructor <;> linarith

end IccReaderScalar
