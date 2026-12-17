import IccReaderControls

-- False: dropping the ordered two-stage minus sign.
example : IccReaderMatrix.readerQuarterTurn 1 1 0 * (-Complex.I * 1) = 1 := by
  rw [IccReaderControls.ordered_copy_minus_sign]
  norm_num
