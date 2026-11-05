import IccStatistical

noncomputable section
namespace IccStatisticalControls
open IccStatistical

def coin (a : ℝ) : Fin 2 → ℝ := ![a, 1 - a]

theorem coin_isProb {a : ℝ} (ha : 0 ≤ a) (ha1 : a ≤ 1) : IsProb (coin a) := by
  constructor
  · intro i
    fin_cases i <;> simp [coin] <;> linarith
  · simp [coin, Fin.sum_univ_succ]

theorem sharp_stability_example :
    tv (coin (1/2)) (coin (5/8)) = 1/8 ∧
    tv (coin (1/2)) (coin (3/8)) = 1/8 ∧
    tv (coin 1) (coin (7/8)) = 1/8 ∧
    tv (coin 0) (coin (1/8)) = 1/8 ∧
    witness (coin (1/2)) (coin (1/2)) (coin 1) (coin 0) = 1/2 ∧
    witness (coin (5/8)) (coin (3/8)) (coin (7/8)) (coin (1/8)) = 1/4 := by
  norm_num [tv, witness, coin, Fin.sum_univ_succ]

theorem erasure_example :
    witness (erase (1/2) (coin (1/2))) (erase (1/2) (coin (1/2)))
      (erase (1/2) (coin 1)) (erase (1/2) (coin 0)) = 1/4 := by
  norm_num [witness, tv, erase, Fintype.sum_option, coin, Fin.sum_univ_succ]

/-- Unit column sums alone do not define a stochastic map. -/
def signedMap (p : Fin 2 → ℝ) : Fin 2 → ℝ :=
  ![2 * p 0 - p 1, -p 0 + 2 * p 1]

theorem signed_map_expands :
    tv (signedMap (coin 1)) (signedMap (coin 0)) = 3 ∧ tv (coin 1) (coin 0) = 1 := by
  norm_num [tv, signedMap, coin, Fin.sum_univ_succ]

end IccStatisticalControls
