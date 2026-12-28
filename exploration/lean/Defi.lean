import Mathlib

/-! Le défi : les seize énoncés d'arithmétique du dossier, avec `sorry` à la place de leurs preuves,
pour l'outil Comparator. Ce fichier n'importe que Mathlib, et rien ne l'importe. Les preuves sont dans
`SommePremiers.lean` et `Minoration.lean` ; `Reponse.lean` fait le lien. Écrit par `fabrique_defi.py`. -/

open Finset

namespace Defi

/-- K1. Tchebychev : la somme des log p, pour p premier au plus n, vaut au plus n·log 4. -/
theorem tchebychev :
  ∀ n : ℕ, (∑ p ∈ (range (n + 1)).filter Nat.Prime, Real.log p) ≤ n * Real.log 4 := by
  sorry

/-- K2. Un bloc ]a, 2a] : la somme des log p / p y vaut au plus 2·log 4. -/
theorem un_bloc :
  ∀ a : ℕ, 1 ≤ a → (∑ p ∈ (Ioc a (2 * a)).filter Nat.Prime, Real.log p / p) ≤ 2 * Real.log 4 := by
  sorry

/-- K3. k blocs à la suite : sur ]a, 2^k·a], au plus 2·log 4·k. -/
theorem des_blocs :
  ∀ a k : ℕ, 1 ≤ a →
    (∑ p ∈ (Ioc a (2 ^ k * a)).filter Nat.Prime, Real.log p / p) ≤ 2 * Real.log 4 * k := by
  sorry

/-- K4. Un ensemble fini de nombres premiers de ]A, C], avec C ≤ 2^k·A. -/
theorem inverses_dans_un_intervalle :
  ∀ (A C k : ℕ) (T : Finset ℕ), 1 ≤ A → C ≤ 2 ^ k * A → (∀ l ∈ T, l.Prime ∧ A < l ∧ l ≤ C) →
    (∑ l ∈ T, Real.log l / l) ≤ 2 * Real.log 4 * k := by
  sorry

/-- K5. Un ensemble fini de nombres premiers au plus égaux à C. -/
theorem logs_jusqu_a :
  ∀ (C : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime ∧ l ≤ C) → (∑ l ∈ T, Real.log l) ≤ C * Real.log 4 := by
  sorry

/-- K6. Un terme de la somme : la partie entière de 2b/l est au plus 2b/l. -/
theorem un_terme :
  ∀ b l : ℕ, 1 ≤ l →
    ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l ≤ 4 * b * (Real.log l / l) + 3 * Real.log l := by
  sorry

/-- M. La somme sur un ensemble de nombres premiers de ]A, C], avec C ≤ 2^k·A. -/
theorem somme_sur_un_intervalle :
  ∀ (b A C k : ℕ) (T : Finset ℕ), 1 ≤ A → C ≤ 2 ^ k * A → (∀ l ∈ T, l.Prime ∧ A < l ∧ l ≤ C) →
    (∑ l ∈ T, ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l)
      ≤ 8 * Real.log 4 * k * b + 3 * Real.log 4 * C := by
  sorry

/-- N1. Les deux bornes de l'intervalle du troisième cas : leur rapport est au plus 2^(2n+5). -/
theorem deux_bornes :
  ∀ h b n : ℕ, 20 ≤ h → 9801 * h ^ 6 ≤ b → h < 2 ^ (n + 1) →
    2 * b / (h / 5) ≤ 2 ^ (2 * n + 5) * (2 * b / h ^ 3) := by
  sorry

/-- N2. La borne du haut est au plus b/2. -/
theorem borne_du_haut :
  ∀ h b : ℕ, 20 ≤ h → 4 * (2 * b / (h / 5)) ≤ 2 * b := by
  sorry

/-- R1. Le compte final, en nombres réels. -/
theorem compte_final :
  ∀ h b n C : ℕ, 20 ≤ h → 2 ^ n ≤ h → 4 * C ≤ 2 * b →
    8 * Real.log 4 * ((2 * n + 5 : ℕ) : ℝ) * b + 3 * Real.log 4 * C ≤ 100 * b * Real.log h := by
  sorry

/-- S1. La formule de Stirling, par en bas : n·log n − n ≤ log n!. -/
theorem stirling_bas :
  ∀ n : ℕ, (n : ℝ) * Real.log n - n ≤ Real.log (Nat.factorial n) := by
  sorry

/-- S2. Par en haut, grossièrement : log n! ≤ n·log n. -/
theorem factorielle_haut :
  ∀ n : ℕ, Real.log (Nat.factorial n) ≤ n * Real.log n := by
  sorry

/-- S3. Le logarithme d'un entier est la somme de ses valuations, pondérées par log p. -/
theorem log_par_valuations :
  ∀ N : ℕ, N ≠ 0 → (∑ p ∈ N.primeFactors, (padicValNat p N : ℝ) * Real.log p) = Real.log N := by
  sorry

/-- S4. Sans les poids : sur des nombres premiers, la somme des valuations vaut au plus log N / log 2. -/
theorem valuations_sans_poids :
  ∀ (N : ℕ) (T : Finset ℕ), N ≠ 0 → (∀ p ∈ T, p.Prime) →
    (∑ p ∈ T, (padicValNat p N : ℝ)) ≤ Real.log N / Real.log 2 := by
  sorry

/-- S5. Le logarithme entier : (Nat.log l H + 1)·log l ≤ log H + log l. -/
theorem log_entier :
  ∀ l H : ℕ, 2 ≤ l → 1 ≤ H → ((Nat.log l H + 1 : ℕ) : ℝ) * Real.log l ≤ Real.log H + Real.log l := by
  sorry

/-- S6. La borne du haut du troisième cas, en nombres réels : au plus 12,5·b/h. -/
theorem borne_de_c :
  ∀ h b : ℕ, 20 ≤ h → ((2 * b / (h / 5) : ℕ) : ℝ) ≤ 12.5 * b / h := by
  sorry

end Defi
