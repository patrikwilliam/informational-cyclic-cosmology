import Mathlib.Tactic

noncomputable section
open scoped BigOperators
namespace IccStatistical

variable {X Y : Type*} [Fintype X] [Fintype Y]

/-- Half the finite l1 distance. Probability assumptions are separate. -/
def tv (p q : X → ℝ) : ℝ := (∑ x, |p x - q x|) / 2

def IsProb (p : X → ℝ) : Prop := (∀ x, 0 ≤ p x) ∧ ∑ x, p x = 1

/-- Columns are input labels; rows are output labels. -/
structure Kernel (X Y : Type*) [Fintype X] [Fintype Y] where
  entry : Y → X → ℝ
  nonneg : ∀ y x, 0 ≤ entry y x
  column_sum : ∀ x, ∑ y, entry y x = 1

def post (P : Kernel X Y) (p : X → ℝ) : Y → ℝ :=
  fun y => ∑ x, P.entry y x * p x

theorem tv_nonneg (p q : X → ℝ) : 0 ≤ tv p q := by
  exact div_nonneg (Finset.sum_nonneg fun _ _ => abs_nonneg _) (by norm_num)

theorem tv_self (p : X → ℝ) : tv p p = 0 := by simp [tv]

theorem tv_symm (p q : X → ℝ) : tv p q = tv q p := by
  simp only [tv, abs_sub_comm]

theorem tv_triangle (p q r : X → ℝ) : tv p r ≤ tv p q + tv q r := by
  have h : (∑ x, |p x - r x|) ≤ (∑ x, |p x - q x|) + ∑ x, |q x - r x| := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun x _ => abs_sub_le (p x) (q x) (r x)
  unfold tv
  linarith

theorem tv_le_one {p q : X → ℝ} (hp : IsProb p) (hq : IsProb q) :
    tv p q ≤ 1 := by
  have h : (∑ x, |p x - q x|) ≤ ∑ x, (p x + q x) := by
    apply Finset.sum_le_sum
    intro x _
    exact (abs_sub (p x) (q x)).trans_eq (by rw [abs_of_nonneg (hp.1 x), abs_of_nonneg (hq.1 x)])
  rw [Finset.sum_add_distrib, hp.2, hq.2] at h
  unfold tv
  linarith

theorem post_isProb (P : Kernel X Y) {p : X → ℝ} (hp : IsProb p) :
    IsProb (post P p) := by
  constructor
  · intro y
    exact Finset.sum_nonneg fun x _ => mul_nonneg (P.nonneg y x) (hp.1 x)
  · unfold post
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, P.column_sum, one_mul]
    exact hp.2

theorem tv_post_contract (P : Kernel X Y) (p q : X → ℝ) :
    tv (post P p) (post P q) ≤ tv p q := by
  have h : (∑ y, |post P p y - post P q y|) ≤ ∑ x, |p x - q x| := by
    calc
      _ = ∑ y, |∑ x, P.entry y x * (p x - q x)| := by
        simp only [post, mul_sub, Finset.sum_sub_distrib]
      _ ≤ ∑ y, ∑ x, P.entry y x * |p x - q x| := by
        apply Finset.sum_le_sum
        intro y _
        calc
          _ ≤ ∑ x, |P.entry y x * (p x - q x)| := Finset.abs_sum_le_sum_abs _ _
          _ = _ := by simp_rw [abs_mul, abs_of_nonneg (P.nonneg y _)]
      _ = _ := by
        rw [Finset.sum_comm]
        simp_rw [← Finset.sum_mul, P.column_sum, one_mul]
  unfold tv
  linarith

/-- The fixed pair is chosen before considering a simulation kernel. -/
def witness (ap am : X → ℝ) (bp bm : Y → ℝ) : ℝ :=
  max 0 ((tv bp bm - tv ap am) / 2)

theorem witness_nonneg (ap am : X → ℝ) (bp bm : Y → ℝ) :
    0 ≤ witness ap am bp bm := le_max_left _ _

theorem witness_le_error (P : Kernel X Y)
    (ap am : X → ℝ) (bp bm : Y → ℝ) {e : ℝ}
    (hp : tv bp (post P ap) ≤ e) (hm : tv bm (post P am) ≤ e) :
    witness ap am bp bm ≤ e := by
  have he : 0 ≤ e := (tv_nonneg bp (post P ap)).trans hp
  have ht1 := tv_triangle bp (post P ap) bm
  have ht2 := tv_triangle (post P ap) (post P am) bm
  have hc := tv_post_contract P ap am
  rw [tv_symm (post P am) bm] at ht2
  apply max_le he
  linarith

theorem witness_stability
    (ap am ap' am' : X → ℝ) (bp bm bp' bm' : Y → ℝ)
    {ea eb : ℝ} (ha : 0 ≤ ea) (hb : 0 ≤ eb)
    (hap : tv ap ap' ≤ ea) (ham : tv am am' ≤ ea)
    (hbp : tv bp bp' ≤ eb) (hbm : tv bm bm' ≤ eb) :
    witness ap am bp bm - ea - eb ≤ witness ap' am' bp' bm' := by
  have hbt1 := tv_triangle bp bp' bm
  have hbt2 := tv_triangle bp' bm' bm
  rw [tv_symm bm' bm] at hbt2
  have hat1 := tv_triangle ap' ap am'
  have hat2 := tv_triangle ap am am'
  rw [tv_symm ap' ap] at hat1
  have hraw : (tv bp bm - tv ap am) / 2 ≤
      (tv bp' bm' - tv ap' am') / 2 + ea + eb := by linarith
  have hn := witness_nonneg ap' am' bp' bm'
  have hr : (tv bp' bm' - tv ap' am') / 2 ≤ witness ap' am' bp' bm' :=
    le_max_right _ _
  unfold witness at *
  have hmax : max 0 ((tv bp bm - tv ap am) / 2) ≤
      max 0 ((tv bp' bm' - tv ap' am') / 2) + ea + eb := by
    apply max_le <;> linarith
  linarith

theorem witness_stability_uniform
    (ap am ap' am' : X → ℝ) (bp bm bp' bm' : Y → ℝ)
    {e : ℝ} (he : 0 ≤ e)
    (hap : tv ap ap' ≤ e) (ham : tv am am' ≤ e)
    (hbp : tv bp bp' ≤ e) (hbm : tv bm bm' ≤ e) :
    witness ap am bp bm - 2 * e ≤ witness ap' am' bp' bm' := by
  have h := witness_stability ap am ap' am' bp bm bp' bm' he he hap ham hbp hbm
  linarith

theorem archive_witness_stability {R : Type*} [Fintype R]
    (A : Kernel R X) (B : Kernel R Y) (rp rm rp' rm' : R → ℝ)
    {e : ℝ} (he : 0 ≤ e) (hp : tv rp rp' ≤ e) (hm : tv rm rm' ≤ e) :
    witness (post A rp) (post A rm) (post B rp) (post B rm) - 2 * e ≤
      witness (post A rp') (post A rm') (post B rp') (post B rm') := by
  apply witness_stability_uniform _ _ _ _ _ _ _ _ he
  · exact (tv_post_contract A rp rp').trans hp
  · exact (tv_post_contract A rm rm').trans hm
  · exact (tv_post_contract B rp rp').trans hp
  · exact (tv_post_contract B rm rm').trans hm

/-- `none` is one retained failure label shared by all preparations. -/
def erase (s : ℝ) (p : X → ℝ) : Option X → ℝ
  | none => 1 - s
  | some x => s * p x

theorem erase_isProb {s : ℝ} (hs : 0 ≤ s) (hs1 : s ≤ 1)
    {p : X → ℝ} (hp : IsProb p) : IsProb (erase s p) := by
  constructor
  · intro x
    cases x with
    | none => exact sub_nonneg.mpr hs1
    | some x => exact mul_nonneg hs (hp.1 x)
  · simp [erase, Fintype.sum_option, ← Finset.mul_sum, hp.2]

theorem tv_erase (s : ℝ) (hs : 0 ≤ s) (p q : X → ℝ) :
    tv (erase s p) (erase s q) = s * tv p q := by
  unfold tv
  simp only [Fintype.sum_option, erase, sub_self, abs_zero, zero_add]
  simp_rw [← mul_sub, abs_mul, abs_of_nonneg hs]
  rw [← Finset.mul_sum]
  ring

theorem witness_erase (s : ℝ) (hs : 0 ≤ s)
    (ap am : X → ℝ) (bp bm : Y → ℝ) :
    witness (erase s ap) (erase s am) (erase s bp) (erase s bm) =
      s * witness ap am bp bm := by
  unfold witness
  rw [tv_erase s hs, tv_erase s hs]
  have h : (s * tv bp bm - s * tv ap am) / 2 =
      s * ((tv bp bm - tv ap am) / 2) := by ring
  rw [h, mul_max_of_nonneg _ _ hs, mul_zero]

section Experiments

variable {Θ : Type*} [Nonempty Θ] [Nonempty Y]

def IsExperiment (A : Θ → X → ℝ) : Prop := ∀ θ, IsProb (A θ)

def worstError (P : Kernel X Y) (A : Θ → X → ℝ) (B : Θ → Y → ℝ) : ℝ :=
  sSup (Set.range fun θ => tv (B θ) (post P (A θ)))

def deficiency (A : Θ → X → ℝ) (B : Θ → Y → ℝ) : ℝ :=
  sInf (Set.range fun P : Kernel X Y => worstError P A B)

def constantKernel (y₀ : Y) : Kernel X Y := by
  classical
  exact ⟨fun y _ => if y = y₀ then 1 else 0,
    by intro y x; dsimp; split_ifs <;> norm_num,
    by intro x; simp⟩

theorem kernel_exists : Nonempty (Kernel X Y) :=
  ⟨constantKernel (Classical.choice (inferInstance : Nonempty Y))⟩

omit [Nonempty Θ] [Nonempty Y] in
theorem error_range_bdd (P : Kernel X Y) {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) :
    BddAbove (Set.range fun θ => tv (B θ) (post P (A θ))) := by
  refine ⟨1, ?_⟩
  rintro _ ⟨θ, rfl⟩
  exact tv_le_one (hb θ) (post_isProb P (ha θ))

omit [Nonempty Θ] [Nonempty Y] in
theorem error_le_worst (P : Kernel X Y) {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) (θ : Θ) :
    tv (B θ) (post P (A θ)) ≤ worstError P A B :=
  le_csSup (error_range_bdd P ha hb) (Set.mem_range_self θ)

omit [Nonempty Y] in
theorem worst_nonneg (P : Kernel X Y) {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) : 0 ≤ worstError P A B := by
  let θ : Θ := Classical.choice inferInstance
  exact (tv_nonneg _ _).trans (error_le_worst P ha hb θ)

omit [Nonempty Y] in
theorem worst_range_bdd {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) :
    BddBelow (Set.range fun P : Kernel X Y => worstError P A B) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨P, rfl⟩
  exact worst_nonneg P ha hb

omit [Nonempty Y] in
theorem deficiency_le_worst (P : Kernel X Y) {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) : deficiency A B ≤ worstError P A B :=
  csInf_le (worst_range_bdd ha hb) (Set.mem_range_self P)

omit [Nonempty Θ] in
theorem witness_le_deficiency {A : Θ → X → ℝ} {B : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B) (θp θm : Θ) :
    witness (A θp) (A θm) (B θp) (B θm) ≤ deficiency A B := by
  haveI := kernel_exists (X := X) (Y := Y)
  apply le_csInf (Set.range_nonempty _)
  rintro _ ⟨P, rfl⟩
  exact witness_le_error P _ _ _ _ (error_le_worst P ha hb θp)
    (error_le_worst P ha hb θm)

omit [Nonempty Y] in
theorem worst_stability (P : Kernel X Y)
    {A A' : Θ → X → ℝ} {B B' : Θ → Y → ℝ}
    (ha' : IsExperiment A') (hb' : IsExperiment B')
    {ea eb : ℝ} (ha : ∀ θ, tv (A θ) (A' θ) ≤ ea)
    (hb : ∀ θ, tv (B θ) (B' θ) ≤ eb) :
    worstError P A B ≤ worstError P A' B' + ea + eb := by
  apply csSup_le (Set.range_nonempty _)
  rintro _ ⟨θ, rfl⟩
  have ht1 := tv_triangle (B θ) (B' θ) (post P (A θ))
  have ht2 := tv_triangle (B' θ) (post P (A' θ)) (post P (A θ))
  have hc := tv_post_contract P (A θ) (A' θ)
  rw [tv_symm (post P (A' θ)) (post P (A θ))] at ht2
  have hw := error_le_worst P ha' hb' θ
  have hea := ha θ
  have heb := hb θ
  linarith

theorem deficiency_stability
    {A A' : Θ → X → ℝ} {B B' : Θ → Y → ℝ}
    (ha : IsExperiment A) (hb : IsExperiment B)
    (ha' : IsExperiment A') (hb' : IsExperiment B')
    {ea eb : ℝ} (hda : ∀ θ, tv (A θ) (A' θ) ≤ ea)
    (hdb : ∀ θ, tv (B θ) (B' θ) ≤ eb) :
    deficiency A B - ea - eb ≤ deficiency A' B' := by
  haveI := kernel_exists (X := X) (Y := Y)
  apply le_csInf (Set.range_nonempty _)
  rintro _ ⟨P, rfl⟩
  have hi := deficiency_le_worst P ha hb
  have hs := worst_stability P ha' hb' hda hdb
  linarith

end Experiments

end IccStatistical
