import IccReaderControls

-- False despite k + internal + residual = -1 + 0 + 1 = 0.
example : |(-1 : ℝ) + 0| ≤ |(0 : ℝ) - 0| := by
  norm_num
