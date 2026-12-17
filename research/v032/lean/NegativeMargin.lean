import IccCaptureBounds

namespace IccCaptureBounds

open IccStatistical

/- Expected failure: the stronger claim without a survival lower bound has a
certified counterexample. This file must fail with the remaining goal False,
not with a syntax, import, or unknown-identifier error. -/
theorem rejected_unconditional_retained_margin :
    (7 : ℝ) / 125 <
      tv (erase 0 (binaryLaw (3 / 5))) (erase 0 (binaryLaw (1 / 3))) := by
  rw [zero_survival_counterexample.2.2.2.2.2.2]
  norm_num

end IccCaptureBounds
