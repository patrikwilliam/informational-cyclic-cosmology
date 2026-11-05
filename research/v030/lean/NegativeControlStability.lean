import IccStatisticalControls
open IccStatistical IccStatisticalControls

-- False: replacing the proven 2e loss by e fails even for binary probabilities.
example : witness (coin (1/2)) (coin (1/2)) (coin 1) (coin 0) - 1/8 ≤
    witness (coin (5/8)) (coin (3/8)) (coin (7/8)) (coin (1/8)) := by
  norm_num [witness, tv, coin, Fin.sum_univ_succ]
