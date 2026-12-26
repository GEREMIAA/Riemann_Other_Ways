import Mathlib

open Finset

namespace Minoration

/-- S1. La formule de Stirling, par en bas : n·log n − n ≤ log n!. -/
def StirlingBas : Prop :=
  ∀ n : ℕ, (n : ℝ) * Real.log n - n ≤ Real.log (Nat.factorial n)

theorem stirling_bas : StirlingBas := by
  intro n
  rcases Nat.eq_zero_or_pos n with h0 | hn
  · rw [h0, Nat.factorial_zero, Nat.cast_one, Real.log_one, Nat.cast_zero, zero_mul, sub_zero]
  · have hx : (0 : ℝ) < n := by exact_mod_cast hn
    have hf : (0 : ℝ) < (Nat.factorial n : ℝ) := by exact_mod_cast Nat.factorial_pos n
    have h1 := Real.pow_div_factorial_le_exp (x := (n : ℝ)) hx.le n
    have h2 : (n : ℝ) ^ n ≤ Real.exp n * (Nat.factorial n : ℝ) := by
      rw [div_le_iff₀ hf] at h1
      exact h1
    have h3 := Real.log_le_log (pow_pos hx n) h2
    rw [Real.log_pow, Real.log_mul (Real.exp_pos _).ne' hf.ne', Real.log_exp] at h3
    linarith

/-- S2. Par en haut, grossièrement : log n! ≤ n·log n. -/
def FactorielleHaut : Prop :=
  ∀ n : ℕ, Real.log (Nat.factorial n) ≤ n * Real.log n

theorem factorielle_haut : FactorielleHaut := by
  intro n
  have h : ((Nat.factorial n : ℕ) : ℝ) ≤ (n : ℝ) ^ n := by exact_mod_cast Nat.factorial_le_pow n
  have hf : (0 : ℝ) < (Nat.factorial n : ℝ) := by exact_mod_cast Nat.factorial_pos n
  have h2 := Real.log_le_log hf h
  rw [Real.log_pow] at h2
  exact h2

/-- S3. Le logarithme d'un entier est la somme de ses valuations, pondérées par log p. -/
def LogParValuations : Prop :=
  ∀ N : ℕ, N ≠ 0 → (∑ p ∈ N.primeFactors, (padicValNat p N : ℝ) * Real.log p) = Real.log N

theorem log_par_valuations : LogParValuations := by
  intro N _
  rw [Real.log_nat_eq_sum_factorization N, Finsupp.sum, Nat.support_factorization]
  apply Finset.sum_congr rfl
  intro p hp
  rw [Nat.factorization_def N (Nat.prime_of_mem_primeFactors hp)]

/-- S4. Sans les poids : sur des nombres premiers, la somme des valuations vaut au plus log N / log 2. -/
def ValuationsSansPoids : Prop :=
  ∀ (N : ℕ) (T : Finset ℕ), N ≠ 0 → (∀ p ∈ T, p.Prime) →
    (∑ p ∈ T, (padicValNat p N : ℝ)) ≤ Real.log N / Real.log 2

theorem valuations_sans_poids : ValuationsSansPoids := by
  intro N T hN hT
  have l2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have key : ∀ p ∈ T, (padicValNat p N : ℝ) ≤ (padicValNat p N : ℝ) * Real.log p / Real.log 2 := by
    intro p hp
    have hp2 : (2 : ℝ) ≤ p := by exact_mod_cast (hT p hp).two_le
    have hl : Real.log 2 ≤ Real.log p := Real.log_le_log (by norm_num) hp2
    rw [le_div_iff₀ l2]
    exact mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg _)
  calc (∑ p ∈ T, (padicValNat p N : ℝ))
      ≤ ∑ p ∈ T, (padicValNat p N : ℝ) * Real.log p / Real.log 2 := sum_le_sum key
    _ = (∑ p ∈ T, (padicValNat p N : ℝ) * Real.log p) / Real.log 2 := by rw [sum_div]
    _ ≤ (∑ p ∈ N.primeFactors, (padicValNat p N : ℝ) * Real.log p) / Real.log 2 := by
        apply div_le_div_of_nonneg_right _ l2.le
        rw [← Finset.sum_filter_of_ne (p := fun x => x ∈ N.primeFactors)]
        · apply sum_le_sum_of_subset_of_nonneg
          · intro x hx
            exact (mem_filter.1 hx).2
          · intro i _ _
            exact mul_nonneg (Nat.cast_nonneg _) (Real.log_natCast_nonneg i)
        · intro x hx hne
          rw [Nat.mem_primeFactors]
          refine ⟨hT x hx, ?_, hN⟩
          by_contra hd
          apply hne
          rw [padicValNat.eq_zero_of_not_dvd hd, Nat.cast_zero, zero_mul]
    _ = Real.log N / Real.log 2 := by rw [log_par_valuations N hN]

/-- S5. Le logarithme entier : (Nat.log l H + 1)·log l ≤ log H + log l. -/
def LogEntier : Prop :=
  ∀ l H : ℕ, 2 ≤ l → 1 ≤ H → ((Nat.log l H + 1 : ℕ) : ℝ) * Real.log l ≤ Real.log H + Real.log l

theorem log_entier : LogEntier := by
  intro l H hl hH
  have h1 : l ^ Nat.log l H ≤ H := Nat.pow_log_le_self l (by omega)
  have h2 : (l : ℝ) ^ Nat.log l H ≤ (H : ℝ) := by exact_mod_cast h1
  have hl0 : (0 : ℝ) < l := by
    have : (2 : ℝ) ≤ l := by exact_mod_cast hl
    linarith
  have h3 := Real.log_le_log (pow_pos hl0 _) h2
  rw [Real.log_pow] at h3
  push_cast
  linarith

/-- S6. La borne du haut du troisième cas, en nombres réels : au plus 12,5·b/h. -/
def BorneDeC : Prop :=
  ∀ h b : ℕ, 20 ≤ h → ((2 * b / (h / 5) : ℕ) : ℝ) ≤ 12.5 * b / h

theorem borne_de_c : BorneDeC := by
  intro h b hh
  have hq25 : 4 * h ≤ 25 * (h / 5) := by omega
  have e2 : 2 * b / (h / 5) * (h / 5) ≤ 2 * b := Nat.div_mul_le_self _ _
  generalize 2 * b / (h / 5) = C at e2 ⊢
  generalize h / 5 = q at hq25 e2
  have e1 : 4 * h * C ≤ 25 * q * C := Nat.mul_le_mul_right C hq25
  have e3 : 4 * h * C ≤ 50 * b := by
    calc 4 * h * C ≤ 25 * q * C := e1
      _ = 25 * (C * q) := by ring
      _ ≤ 25 * (2 * b) := Nat.mul_le_mul_left 25 e2
      _ = 50 * b := by ring
  have e4 : (4 : ℝ) * h * C ≤ 50 * b := by exact_mod_cast e3
  have hpos : (0 : ℝ) < h := by
    have : (20 : ℝ) ≤ h := by exact_mod_cast hh
    linarith
  rw [le_div_iff₀ hpos]
  linarith

end Minoration

#print axioms Minoration.stirling_bas
#print axioms Minoration.factorielle_haut
#print axioms Minoration.log_par_valuations
#print axioms Minoration.valuations_sans_poids
#print axioms Minoration.log_entier
#print axioms Minoration.borne_de_c
