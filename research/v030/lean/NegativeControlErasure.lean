import IccStatisticalControls
open IccStatistical IccStatisticalControls

-- False: dropping the survival factor would preserve the original margin.
example : witness (erase (1/2) (coin (1/2))) (erase (1/2) (coin (1/2)))
    (erase (1/2) (coin 1)) (erase (1/2) (coin 0)) = 1/2 := by
  rw [erasure_example]
  norm_num
