import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic

noncomputable section
open scoped BigOperators
namespace IccReaderMatrix

variable {N L : Type*} [Fintype N] [DecidableEq N] [Fintype L] [DecidableEq L]

def pointer (label : N → L) (l : L) : Matrix N N ℂ :=
  Matrix.diagonal fun i => if label i = l then 1 else 0

def pinch (label : N → L) (A : Matrix N N ℂ) : Matrix N N ℂ :=
  ∑ l, pointer label l * A * pointer label l

theorem pinch_apply (label : N → L) (A : Matrix N N ℂ) (i j : N) :
    pinch label A i j = if label i = label j then A i j else 0 := by
  classical
  simp only [pinch, Matrix.sum_apply, pointer, Matrix.diagonal_mul, Matrix.mul_diagonal]
  by_cases h : label i = label j
  · simp [h]
  · simp [h]

theorem pinch_add (label : N → L) (A B : Matrix N N ℂ) :
    pinch label (A + B) = pinch label A + pinch label B := by
  ext i j
  simp only [pinch_apply, Matrix.add_apply]
  split_ifs <;> simp

variable {S : Type*} [Fintype S] [DecidableEq S]

abbrev State (S : Type*) := (S × Fin 5) × Fin 5

def readerLabel (i : State S) : Fin 5 := i.2

/-- Any writer/FDR matrix tensored with the reader identity. -/
def writer (G : Matrix (S × Fin 5) (S × Fin 5) ℂ) : Matrix (State S) (State S) ℂ :=
  fun i j => if i.2 = j.2 then G i.1 j.1 else 0

/-- The literal controlled off-diagonal reader, including the blank M block. -/
def reader : Matrix (State S) (State S) ℂ := fun i j =>
  if i.1 = j.1 ∧ i.1.2 ≠ 0 ∧
      ((i.2 = i.1.2 ∧ j.2 = 0) ∨ (i.2 = 0 ∧ j.2 = i.1.2)) then 1 else 0

theorem pinch_writer (G : Matrix (S × Fin 5) (S × Fin 5) ℂ) :
    pinch readerLabel (writer G) = writer G := by
  ext i j
  simp only [pinch_apply, readerLabel, writer]
  split_ifs <;> rfl

theorem pinch_reader : pinch readerLabel (reader (S := S)) = 0 := by
  ext i j
  simp only [pinch_apply, readerLabel, reader, Matrix.zero_apply]
  split_ifs <;> simp_all
  aesop

theorem pinch_smul (label : N → L) (c : ℂ) (A : Matrix N N ℂ) :
    pinch label (c • A) = c • pinch label A := by
  ext i j
  simp only [pinch_apply, Matrix.smul_apply, smul_eq_mul]
  split_ifs <;> simp

theorem pinch_diagonal (label : N → L) (d : N → ℂ) :
    pinch label (Matrix.diagonal d) = Matrix.diagonal d := by
  ext i j
  by_cases h : i = j
  · subst j; simp [pinch_apply]
  · simp [pinch_apply, h]

theorem pinch_writer_reader (G : Matrix (S × Fin 5) (S × Fin 5) ℂ) :
    pinch readerLabel (writer G + reader) = writer G := by
  rw [pinch_add, pinch_writer, pinch_reader, add_zero]

/-- Finite observable identity; no continuum kinetic-domain assertion. -/
theorem terminal_observable_jump (G : Matrix (S × Fin 5) (S × Fin 5) ℂ) :
    pinch readerLabel (writer G + reader) - (writer G + reader) = -reader := by
  rw [pinch_writer_reader]
  abel

theorem terminal_weighted_jump
    (G : Matrix (S × Fin 5) (S × Fin 5) ℂ) (d : State S → ℂ) (w r : ℂ) :
    pinch readerLabel (Matrix.diagonal d + w • writer G + r • reader) -
      (Matrix.diagonal d + w • writer G + r • reader) = -(r • reader) := by
  rw [pinch_add, pinch_add, pinch_diagonal, pinch_smul, pinch_smul,
    pinch_writer, pinch_reader, smul_zero, add_zero]
  abel

def readerBlock (m : Fin 5) : Matrix (Fin 5) (Fin 5) ℂ := fun i j =>
  if m ≠ 0 ∧ ((i = m ∧ j = 0) ∨ (i = 0 ∧ j = m)) then 1 else 0

/-- Polynomial quarter-turn. Equality with an exponential is not asserted here. -/
def readerQuarterTurn (m : Fin 5) : Matrix (Fin 5) (Fin 5) ℂ :=
  1 - readerBlock m * readerBlock m - Complex.I • readerBlock m

theorem reader_quarter_turn_blank (m : Fin 5) (hm : m ≠ 0) (i : Fin 5) :
    readerQuarterTurn m i 0 = if i = m then -Complex.I else 0 := by
  fin_cases m <;> fin_cases i <;>
    norm_num [readerQuarterTurn, readerBlock, Matrix.mul_apply, Fin.sum_univ_succ] at *

theorem reader_blank_block : readerQuarterTurn 0 = 1 := by
  ext i j
  simp [readerQuarterTurn, readerBlock, Matrix.mul_apply]

theorem controlled_copy_phase (m : Fin 5) (hm : m ≠ 0) (c : ℂ) (i : Fin 5) :
    readerQuarterTurn m i 0 * (-Complex.I * c) = if i = m then -c else 0 := by
  rw [reader_quarter_turn_blank m hm i]
  split_ifs
  · simp only [neg_mul_neg, ← mul_assoc, Complex.I_mul_I, neg_one_mul]
  · simp

end IccReaderMatrix
