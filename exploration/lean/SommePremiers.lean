import Mathlib

open Finset

namespace SommePremiers

/-- K1. Tchebychev : la somme des log p, pour p premier au plus n, vaut au plus n·log 4. -/
def Tchebychev : Prop :=
  ∀ n : ℕ, (∑ p ∈ (range (n + 1)).filter Nat.Prime, Real.log p) ≤ n * Real.log 4

theorem tchebychev : Tchebychev := by
  intro n
  have h := Chebyshev.theta_le_log4_mul_x (x := (n : ℝ)) (Nat.cast_nonneg n)
  rw [Chebyshev.theta_eq_sum_primesLE_log, Nat.primesLE_eq_filter_range] at h
  linarith

/-- K2. Un bloc ]a, 2a] : la somme des log p / p y vaut au plus 2·log 4. -/
def UnBloc : Prop :=
  ∀ a : ℕ, 1 ≤ a → (∑ p ∈ (Ioc a (2 * a)).filter Nat.Prime, Real.log p / p) ≤ 2 * Real.log 4

theorem un_bloc : UnBloc := by
  intro a ha
  have hA : (0 : ℝ) < a := by exact_mod_cast ha
  have hT := tchebychev (2 * a)
  push_cast at hT
  calc (∑ p ∈ (Ioc a (2 * a)).filter Nat.Prime, Real.log p / p)
      ≤ ∑ p ∈ (Ioc a (2 * a)).filter Nat.Prime, Real.log p / a := by
        apply sum_le_sum
        intro p hp
        rw [mem_filter, mem_Ioc] at hp
        exact div_le_div_of_nonneg_left (Real.log_natCast_nonneg p) hA
          (by exact_mod_cast hp.1.1.le)
    _ = (∑ p ∈ (Ioc a (2 * a)).filter Nat.Prime, Real.log p) / a := by rw [sum_div]
    _ ≤ (∑ p ∈ (range (2 * a + 1)).filter Nat.Prime, Real.log p) / a := by
        apply div_le_div_of_nonneg_right _ hA.le
        apply sum_le_sum_of_subset_of_nonneg
        · intro p hp
          rw [mem_filter, mem_Ioc] at hp
          rw [mem_filter, mem_range]
          exact ⟨by omega, hp.2⟩
        · intro i _ _
          exact Real.log_natCast_nonneg i
    _ ≤ (2 * a * Real.log 4) / a := div_le_div_of_nonneg_right hT hA.le
    _ = 2 * Real.log 4 := by field_simp

/-- K3. k blocs à la suite : sur ]a, 2^k·a], au plus 2·log 4·k. -/
def DesBlocs : Prop :=
  ∀ a k : ℕ, 1 ≤ a →
    (∑ p ∈ (Ioc a (2 ^ k * a)).filter Nat.Prime, Real.log p / p) ≤ 2 * Real.log 4 * k

theorem des_blocs : DesBlocs := by
  intro a k ha
  induction k with
  | zero =>
    rw [pow_zero, one_mul, Finset.Ioc_self, Finset.filter_empty, Finset.sum_empty]
    simp
  | succ k ih =>
    have h1 : a ≤ 2 ^ k * a := Nat.le_mul_of_pos_left a (by positivity)
    have h2 : 2 ^ k * a ≤ 2 * (2 ^ k * a) := by omega
    have hb := un_bloc (2 ^ k * a) (by have := Nat.mul_le_mul_right a (Nat.one_le_two_pow (n := k)); omega)
    rw [show 2 ^ (k + 1) * a = 2 * (2 ^ k * a) by ring, ← Ioc_union_Ioc_eq_Ioc h1 h2,
      filter_union, sum_union (disjoint_filter_filter (Ioc_disjoint_Ioc_of_le le_rfl))]
    push_cast
    linarith

/-- K4. Un ensemble fini de nombres premiers de ]A, C], avec C ≤ 2^k·A. -/
def InversesDansUnIntervalle : Prop :=
  ∀ (A C k : ℕ) (T : Finset ℕ), 1 ≤ A → C ≤ 2 ^ k * A → (∀ l ∈ T, l.Prime ∧ A < l ∧ l ≤ C) →
    (∑ l ∈ T, Real.log l / l) ≤ 2 * Real.log 4 * k

theorem inverses_dans_un_intervalle : InversesDansUnIntervalle := by
  intro A C k T hA hC hT
  calc (∑ l ∈ T, Real.log l / l)
      ≤ ∑ p ∈ (Ioc A (2 ^ k * A)).filter Nat.Prime, Real.log p / p := by
        apply sum_le_sum_of_subset_of_nonneg
        · intro l hl
          obtain ⟨h1, h2, h3⟩ := hT l hl
          rw [mem_filter, mem_Ioc]
          exact ⟨⟨h2, h3.trans hC⟩, h1⟩
        · intro i _ _
          exact div_nonneg (Real.log_natCast_nonneg i) (Nat.cast_nonneg i)
    _ ≤ 2 * Real.log 4 * k := des_blocs A k hA

/-- K5. Un ensemble fini de nombres premiers au plus égaux à C. -/
def LogsJusquA : Prop :=
  ∀ (C : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime ∧ l ≤ C) → (∑ l ∈ T, Real.log l) ≤ C * Real.log 4

theorem logs_jusqu_a : LogsJusquA := by
  intro C T hT
  calc (∑ l ∈ T, Real.log l)
      ≤ ∑ p ∈ (range (C + 1)).filter Nat.Prime, Real.log p := by
        apply sum_le_sum_of_subset_of_nonneg
        · intro l hl
          obtain ⟨h1, h2⟩ := hT l hl
          rw [mem_filter, mem_range]
          exact ⟨by omega, h1⟩
        · intro i _ _
          exact Real.log_natCast_nonneg i
    _ ≤ C * Real.log 4 := tchebychev C

/-- K6. Un terme de la somme : la partie entière de 2b/l est au plus 2b/l. -/
def UnTerme : Prop :=
  ∀ b l : ℕ, 1 ≤ l →
    ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l ≤ 4 * b * (Real.log l / l) + 3 * Real.log l

theorem un_terme : UnTerme := by
  intro b l _
  have hlog := Real.log_natCast_nonneg l
  have key : 2 * ((2 * b / l : ℕ) : ℝ) * Real.log l ≤ 4 * b * (Real.log l / l) := by
    calc 2 * ((2 * b / l : ℕ) : ℝ) * Real.log l
        ≤ 2 * (((2 * b : ℕ) : ℝ) / (l : ℝ)) * Real.log l :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left Nat.cast_div_le (by norm_num)) hlog
      _ = 4 * b * (Real.log l / l) := by push_cast; ring
  push_cast
  linarith

/-- M. La somme sur un ensemble de nombres premiers de ]A, C], avec C ≤ 2^k·A. -/
def SommeSurUnIntervalle : Prop :=
  ∀ (b A C k : ℕ) (T : Finset ℕ), 1 ≤ A → C ≤ 2 ^ k * A → (∀ l ∈ T, l.Prime ∧ A < l ∧ l ≤ C) →
    (∑ l ∈ T, ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l)
      ≤ 8 * Real.log 4 * k * b + 3 * Real.log 4 * C

theorem somme_sur_un_intervalle : SommeSurUnIntervalle := by
  intro b A C k T hA hC hT
  have hI := inverses_dans_un_intervalle A C k T hA hC hT
  have hL := logs_jusqu_a C T (fun l hl => ⟨(hT l hl).1, (hT l hl).2.2⟩)
  calc (∑ l ∈ T, ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l)
      ≤ ∑ l ∈ T, (4 * b * (Real.log l / l) + 3 * Real.log l) :=
        sum_le_sum (fun l hl => un_terme b l (hT l hl).1.one_lt.le)
    _ = 4 * b * (∑ l ∈ T, Real.log l / l) + 3 * (∑ l ∈ T, Real.log l) := by
        rw [sum_add_distrib, ← mul_sum, ← mul_sum]
    _ ≤ 4 * b * (2 * Real.log 4 * k) + 3 * (C * Real.log 4) :=
        add_le_add (mul_le_mul_of_nonneg_left hI (by positivity))
          (mul_le_mul_of_nonneg_left hL (by norm_num))
    _ = 8 * Real.log 4 * k * b + 3 * Real.log 4 * C := by ring

/-- N1. Les deux bornes de l'intervalle du troisième cas : leur rapport est au plus 2^(2n+5). -/
def DeuxBornes : Prop :=
  ∀ h b n : ℕ, 20 ≤ h → 9801 * h ^ 6 ≤ b → h < 2 ^ (n + 1) →
    2 * b / (h / 5) ≤ 2 ^ (2 * n + 5) * (2 * b / h ^ 3)

theorem deux_bornes : DeuxBornes := by
  intro h b n hh hb hn
  have hq4 : 4 ≤ h / 5 := by omega
  have hq25 : 4 * h ≤ 25 * (h / 5) := by omega
  have hh3 : 0 < h ^ 3 := by positivity
  have hCq : 2 * b / (h / 5) * (h / 5) ≤ 2 * b := Nat.div_mul_le_self _ _
  have hA1 : 2 * b < h ^ 3 * (2 * b / h ^ 3 + 1) := Nat.lt_mul_div_succ _ hh3
  have h36 : h ^ 3 ≤ h ^ 6 := Nat.pow_le_pow_right (by omega) (by norm_num)
  have hA4 : 4 ≤ 2 * b / h ^ 3 := by
    rw [Nat.le_div_iff_mul_le hh3]
    linarith
  have hP : h ^ 2 ≤ (2 ^ (n + 1)) ^ 2 := Nat.pow_le_pow_left hn.le 2
  have hpow : 2 ^ (2 * n + 5) = 8 * (2 ^ (n + 1)) ^ 2 := by
    rw [← pow_mul, show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_add]
    congr 1
    ring
  rw [hpow]
  generalize 2 * b / (h / 5) = C at hCq ⊢
  generalize 2 * b / h ^ 3 = A at hA1 hA4 ⊢
  generalize h / 5 = q at hq4 hq25 hCq
  generalize 2 ^ (n + 1) = P at hP ⊢
  have s1 : 100 * h ^ 3 ≤ 25 * h ^ 3 * A := by
    calc 100 * h ^ 3 = 25 * h ^ 3 * 4 := by ring
      _ ≤ 25 * h ^ 3 * A := Nat.mul_le_mul_left _ hA4
  have s2 : 125 * h ^ 3 * A ≤ 128 * h ^ 3 * A :=
    Nat.mul_le_mul_right A (Nat.mul_le_mul_right (h ^ 3) (by norm_num))
  have s3 : 128 * h ^ 3 * A ≤ 800 * P ^ 2 * A * q := by
    calc 128 * h ^ 3 * A = 32 * h ^ 2 * A * (4 * h) := by ring
      _ ≤ 32 * P ^ 2 * A * (25 * q) := by gcongr
      _ = 800 * P ^ 2 * A * q := by ring
  have key : C * q < 8 * P ^ 2 * A * q := by nlinarith
  exact (Nat.lt_of_mul_lt_mul_right key).le

/-- N2. La borne du haut est au plus b/2. -/
def BorneDuHaut : Prop :=
  ∀ h b : ℕ, 20 ≤ h → 4 * (2 * b / (h / 5)) ≤ 2 * b

theorem borne_du_haut : BorneDuHaut := by
  intro h b hh
  have hq : 4 ≤ h / 5 := by omega
  calc 4 * (2 * b / (h / 5)) ≤ (h / 5) * (2 * b / (h / 5)) := Nat.mul_le_mul_right _ hq
    _ ≤ 2 * b := Nat.mul_div_le (2 * b) (h / 5)

/-- R1. Le compte final, en nombres réels. -/
def CompteFinal : Prop :=
  ∀ h b n C : ℕ, 20 ≤ h → 2 ^ n ≤ h → 4 * C ≤ 2 * b →
    8 * Real.log 4 * ((2 * n + 5 : ℕ) : ℝ) * b + 3 * Real.log 4 * C ≤ 100 * b * Real.log h

theorem compte_final : CompteFinal := by
  intro h b n C hh hn hC
  have h20 : (20 : ℝ) ≤ h := by exact_mod_cast hh
  have hpos : (0 : ℝ) < h := by linarith
  have l4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
  have l2 : Real.log 2 < 0.7 := lt_trans Real.log_two_lt_d9 (by norm_num)
  have hnl : (n : ℝ) * Real.log 2 ≤ Real.log h := by
    have h2n : (2 : ℝ) ^ n ≤ (h : ℝ) := by exact_mod_cast hn
    have := Real.log_le_log (by positivity) h2n
    rwa [Real.log_pow] at this
  have hlogh : 1 ≤ Real.log h := by
    rw [Real.le_log_iff_exp_le hpos]
    have := Real.exp_one_lt_d9
    linarith
  have hb : (0 : ℝ) ≤ b := Nat.cast_nonneg b
  have hc : (0 : ℝ) ≤ C := Nat.cast_nonneg C
  have hC' : (4 : ℝ) * C ≤ 2 * b := by exact_mod_cast hC
  have p1 : (n * Real.log 2) * b ≤ Real.log h * b := mul_le_mul_of_nonneg_right hnl hb
  have p2 : Real.log 2 * b ≤ 0.7 * b := mul_le_mul_of_nonneg_right l2.le hb
  have p3 : (b : ℝ) ≤ Real.log h * b := le_mul_of_one_le_left hb hlogh
  have p4 : Real.log 2 * C ≤ 0.7 * C := mul_le_mul_of_nonneg_right l2.le hc
  rw [l4]
  push_cast
  linarith

end SommePremiers

#print axioms SommePremiers.tchebychev
#print axioms SommePremiers.un_bloc
#print axioms SommePremiers.des_blocs
#print axioms SommePremiers.inverses_dans_un_intervalle
#print axioms SommePremiers.logs_jusqu_a
#print axioms SommePremiers.un_terme
#print axioms SommePremiers.somme_sur_un_intervalle
#print axioms SommePremiers.deux_bornes
#print axioms SommePremiers.borne_du_haut
#print axioms SommePremiers.compte_final
