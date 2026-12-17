import IccReaderControls

-- False: closeness alone without an ideal zero projection.
example : IccReaderNorm.eventWeight (ContinuousLinearMap.id ℂ ℂ) 1 ≤ ‖(1 : ℂ) - 1‖^2 := by
  norm_num [IccReaderNorm.eventWeight]
