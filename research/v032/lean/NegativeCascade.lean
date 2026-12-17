import IccCascadeMatrix

open IccCascadeMatrix

-- This deliberately false claim must fail with an unsolved False goal.
theorem rejected_unmatched_cascade :
    ((dissAdj (up lowering + down lowering) (up excited) -
      up (M := Fin 2) (dissAdj lowering excited)) :
      Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) (0, 1) (1, 0) = 0 := by
  rw [removed_cascade_entry]
  norm_num
