import IccReaderControls

-- False: discarding the rare-outcome denominator.
example : (1 / 100 : ℝ) / (1 / 100) ≤ (1 / 10)^2 := by
  norm_num
