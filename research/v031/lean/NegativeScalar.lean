import IccReaderControls

-- False: reuse of the old single-writer error cap.
example : IccReaderScalar.errorCap ≤ 2 / 10^6 := by
  rw [IccReaderScalar.exact_error]
  norm_num
