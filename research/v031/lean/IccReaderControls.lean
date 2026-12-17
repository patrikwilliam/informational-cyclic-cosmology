import IccReaderNorm
import IccReaderMatrix
import IccReaderScalar

noncomputable section
namespace IccReaderControls

theorem rare_conditioning : (1 / 100 : ℝ) / (1 / 100) = 1 ∧
    (1 / 100 : ℝ) / (1 / 100) > (1 / 10)^2 := by norm_num

theorem nonzero_ideal_counterexample :
    IccReaderNorm.eventWeight (ContinuousLinearMap.id ℂ ℂ) 1 = 1 ∧
    ‖(1 : ℂ) - 1‖ = 0 := by
  norm_num [IccReaderNorm.eventWeight]

theorem reader_offdiagonal_entry :
    IccReaderMatrix.reader (S := Unit) (((), 1), 1) (((), 1), 0) = 1 ∧
    IccReaderMatrix.pinch IccReaderMatrix.readerLabel
      (IccReaderMatrix.reader (S := Unit)) (((), 1), 1) (((), 1), 0) = 0 := by
  norm_num [IccReaderMatrix.reader, IccReaderMatrix.pinch_apply, IccReaderMatrix.readerLabel]

theorem residual_cannot_be_dropped :
    (-1 : ℝ) + 0 + 1 = 0 ∧ |(0 : ℝ) - 0| = 0 ∧ |(-1 : ℝ) + 0| > 0 := by
  norm_num

theorem old_error_cap_fails : IccReaderScalar.errorCap > 2 / 10^6 := by
  rw [IccReaderScalar.exact_error]
  norm_num

theorem ordered_copy_minus_sign :
    IccReaderMatrix.readerQuarterTurn 1 1 0 * (-Complex.I * 1) = -1 := by
  simpa using IccReaderMatrix.controlled_copy_phase 1 (by decide) 1 1

end IccReaderControls
