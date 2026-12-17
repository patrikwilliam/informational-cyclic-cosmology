import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Tactic

noncomputable section
open scoped Matrix Kronecker
namespace IccCascadeMatrix

variable {N M : Type*} [Fintype N] [DecidableEq N] [Fintype M] [DecidableEq M]

def up (A : Matrix N N ℂ) : Matrix (N × M) (N × M) ℂ := A ⊗ₖ 1
def down (B : Matrix M M ℂ) : Matrix (N × M) (N × M) ℂ := 1 ⊗ₖ B

omit [DecidableEq N] in
theorem up_mul (A B : Matrix N N ℂ) :
    up (M := M) (A * B) = up A * up B := by
  simp [up, ← Matrix.mul_kronecker_mul]

omit [Fintype N] [DecidableEq N] [Fintype M] in
theorem up_star (A : Matrix N N ℂ) :
    (up (M := M) A)ᴴ = up Aᴴ := by
  simp [up, Matrix.conjTranspose_kronecker]

omit [Fintype N] [Fintype M] [DecidableEq M] in
theorem down_star (B : Matrix M M ℂ) :
    (down (N := N) B)ᴴ = down Bᴴ := by
  simp [down, Matrix.conjTranspose_kronecker]

theorem up_down_commute (A : Matrix N N ℂ) (B : Matrix M M ℂ) :
    up A * down B = down B * up A := by
  simp [up, down, ← Matrix.mul_kronecker_mul]

def dissNum (L X : Matrix N N ℂ) : Matrix N N ℂ :=
  2 • (Lᴴ * X * L) - (Lᴴ * L * X + X * (Lᴴ * L))

def dissAdj (L X : Matrix N N ℂ) : Matrix N N ℂ :=
  (1 / 2 : ℂ) • dissNum L X

def hamAdj (H X : Matrix N N ℂ) : Matrix N N ℂ :=
  Complex.I • (H * X - X * H)

def cascadeH (a b : Matrix N N ℂ) : Matrix N N ℂ :=
  (-Complex.I / 2) • (bᴴ * a - aᴴ * b)

omit [DecidableEq N] in
theorem cascade_ham (a b X : Matrix N N ℂ) :
    hamAdj (cascadeH a b) X =
      (1 / 2 : ℂ) • ((bᴴ * a - aᴴ * b) * X - X * (bᴴ * a - aᴴ * b)) := by
  unfold hamAdj cascadeH
  simp only [smul_mul_assoc, mul_smul_comm, ← smul_sub, smul_smul]
  congr 1
  simp [div_eq_mul_inv, ← mul_assoc, Complex.I_mul_I]

omit [DecidableEq N] in
theorem cascade_numerator (a b X : Matrix N N ℂ) :
    ((bᴴ * a - aᴴ * b) * X - X * (bᴴ * a - aᴴ * b)) + dissNum (a + b) X =
      dissNum a X + dissNum b X +
        2 • (aᴴ * (X * b - b * X) + (bᴴ * X - X * bᴴ) * a) := by
  unfold dissNum
  simp only [Matrix.conjTranspose_add]
  noncomm_ring

omit [DecidableEq N] in
theorem diss_commuting_zero (b X : Matrix N N ℂ)
    (h : X * b = b * X) (hs : X * bᴴ = bᴴ * X) : dissAdj b X = 0 := by
  have hnum : dissNum b X = 0 := by
    unfold dissNum
    have h1 : bᴴ * b * X = bᴴ * X * b := by rw [mul_assoc, ← h, ← mul_assoc]
    have h2 : X * (bᴴ * b) = bᴴ * X * b := by rw [← mul_assoc, hs]
    rw [h1, h2]
    noncomm_ring
  simp [dissAdj, hnum]

omit [DecidableEq N] in
theorem cascade_cancellation (a b X : Matrix N N ℂ)
    (h : X * b = b * X) (hs : X * bᴴ = bᴴ * X) :
    hamAdj (cascadeH a b) X + dissAdj (a + b) X = dissAdj a X := by
  rw [cascade_ham]
  unfold dissAdj
  rw [← smul_add, cascade_numerator, h, hs]
  simp only [sub_self, mul_zero, zero_mul, add_zero, smul_zero, smul_add]
  exact add_eq_left.mpr (diss_commuting_zero b X h hs)

omit [Fintype N] [DecidableEq N] [Fintype M] in
theorem up_add (A B : Matrix N N ℂ) : up (M := M) (A + B) = up A + up B := by
  exact Matrix.add_kronecker A B 1

omit [Fintype N] [DecidableEq N] [Fintype M] in
theorem up_sub (A B : Matrix N N ℂ) : up (M := M) (A - B) = up A - up B := by
  ext i j
  simp [up, sub_mul]

omit [Fintype N] [DecidableEq N] [Fintype M] in
theorem up_smul (c : ℂ) (A : Matrix N N ℂ) : up (M := M) (c • A) = c • up A := by
  exact Matrix.smul_kronecker c A 1

omit [DecidableEq N] in
theorem up_diss (a X : Matrix N N ℂ) :
    dissAdj (up (M := M) a) (up X) = up (dissAdj a X) := by
  simp only [dissAdj, dissNum, up_smul, up_sub, up_add, two_smul, up_mul, up_star]

omit [DecidableEq N] in
theorem up_ham (H X : Matrix N N ℂ) :
    hamAdj (up (M := M) H) (up X) = up (hamAdj H X) := by
  simp only [hamAdj, up_smul, up_sub, up_mul]

omit [DecidableEq N] in
theorem ham_add (H K X : Matrix N N ℂ) :
    hamAdj (H + K) X = hamAdj H X + hamAdj K X := by
  unfold hamAdj
  rw [← smul_add]
  congr 1
  noncomm_ring

theorem down_ham_zero (H : Matrix M M ℂ) (X : Matrix N N ℂ) :
    hamAdj (down H) (up X) = 0 := by
  simp [hamAdj, up_down_commute]

theorem down_diss_zero (b : Matrix M M ℂ) (X : Matrix N N ℂ) :
    dissAdj (down b) (up X) = 0 := by
  apply diss_commuting_zero
  · exact up_down_commute X b
  · rw [down_star]
    exact up_down_commute X bᴴ

theorem local_cascade (a X : Matrix N N ℂ) (b : Matrix M M ℂ) :
    hamAdj (cascadeH (up a) (down b)) (up X) +
      dissAdj (up a + down b) (up X) = up (dissAdj a X) := by
  rw [cascade_cancellation _ _ _ (up_down_commute X b)]
  · exact up_diss a X
  · rw [down_star]
    exact up_down_commute X bᴴ

omit [Fintype N] [DecidableEq N] [Fintype M] in
theorem up_sum {J : Type*} [Fintype J] (f : J → Matrix N N ℂ) :
    up (M := M) (∑ j, f j) = ∑ j, up (f j) := by
  ext i k
  rcases i with ⟨i, j⟩
  rcases k with ⟨k, l⟩
  simp only [up, Matrix.sum_apply, Matrix.kronecker_apply, Finset.sum_mul]

def networkAdj {J K : Type*} [Fintype J] [Fintype K]
    (HA a : Matrix N N ℂ) (HB b : Matrix M M ℂ)
    (u : J → Matrix N N ℂ) (v : K → Matrix M M ℂ)
    (X : Matrix (N × M) (N × M) ℂ) : Matrix (N × M) (N × M) ℂ :=
  hamAdj (up HA + down HB + cascadeH (up a) (down b)) X +
    dissAdj (up a + down b) X +
    (∑ j, dissAdj (up (u j)) X) + (∑ k, dissAdj (down (v k)) X)

theorem upstream_generator_closed {J K : Type*} [Fintype J] [Fintype K]
    (HA a X : Matrix N N ℂ) (HB b : Matrix M M ℂ)
    (u : J → Matrix N N ℂ) (v : K → Matrix M M ℂ) :
    networkAdj HA a HB b u v (up X) =
      up (hamAdj HA X + dissAdj a X + ∑ j, dissAdj (u j) X) := by
  unfold networkAdj
  simp only [ham_add, down_ham_zero, add_zero, down_diss_zero, Finset.sum_const_zero]
  rw [add_assoc (hamAdj (up HA) (up X)), local_cascade, up_ham]
  simp only [up_diss, up_add, up_sum]

omit [DecidableEq N] in
theorem dissipator_standard_form (L X : Matrix N N ℂ) :
    dissAdj L X = Lᴴ * X * L - (1 / 2 : ℂ) • (Lᴴ * L * X + X * (Lᴴ * L)) := by
  unfold dissAdj dissNum
  rw [smul_sub, two_smul, smul_add, ← add_smul]
  norm_num

def lowering : Matrix (Fin 2) (Fin 2) ℂ := fun i j => if i = 0 ∧ j = 1 then 1 else 0
def excited : Matrix (Fin 2) (Fin 2) ℂ := fun i j => if i = 1 ∧ j = 1 then 1 else 0

theorem removed_cascade_entry :
    ((dissAdj (up lowering + down lowering) (up excited) -
      up (M := Fin 2) (dissAdj lowering excited)) :
      Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) (0, 1) (1, 0) = -(1 / 2 : ℂ) := by
  norm_num [dissAdj, dissNum, up, down, lowering, excited, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Matrix.kronecker_apply, Fintype.sum_prod_type,
    Fin.sum_univ_succ]

theorem reversed_cascade_entry :
    ((-hamAdj (cascadeH (up lowering) (down lowering)) (up excited) +
      dissAdj (up lowering + down lowering) (up excited) -
      up (M := Fin 2) (dissAdj lowering excited)) :
      Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) (0, 1) (1, 0) = -1 := by
  rw [cascade_ham]
  norm_num [dissAdj, dissNum, up, down, lowering, excited, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Matrix.kronecker_apply, Fintype.sum_prod_type,
    Fin.sum_univ_succ]

end IccCascadeMatrix
