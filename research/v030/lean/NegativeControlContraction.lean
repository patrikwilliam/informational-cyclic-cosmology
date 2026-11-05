import IccStatisticalControls
open IccStatistical IccStatisticalControls

-- False: a column-normalized map with negative entries need not contract TV.
example : tv (signedMap (coin 1)) (signedMap (coin 0)) ≤ tv (coin 1) (coin 0) := by
  rw [signed_map_expands.1, signed_map_expands.2]
  norm_num
