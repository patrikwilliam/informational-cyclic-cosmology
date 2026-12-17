import IccReaderControls

-- False: the terminal pointer channel preserves the off-diagonal reader.
example : IccReaderMatrix.pinch IccReaderMatrix.readerLabel
    (IccReaderMatrix.reader (S := Unit)) (((), 1), 1) (((), 1), 0) =
    IccReaderMatrix.reader (S := Unit) (((), 1), 1) (((), 1), 0) := by
  norm_num [IccReaderMatrix.pinch_apply, IccReaderMatrix.readerLabel, IccReaderMatrix.reader]
