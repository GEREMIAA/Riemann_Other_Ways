import Main

namespace Dossier

/-- Aucun zéro trivial n'a une partie réelle strictement positive. -/
theorem pas_trivial (s : ℂ) (hs : 0 < s.re) : ¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1) := by
  rintro ⟨n, rfl⟩
  have h : (-2 * ((n : ℂ) + 1)).re = -2 * ((n : ℝ) + 1) := by simp
  rw [h] at hs
  have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  linarith

/-- La fonction ζ n'a aucun zéro à droite de la droite critique. -/
theorem zeta_sans_zero_a_droite (s : ℂ) (hs : 1 / 2 < s.re) : riemannZeta s ≠ 0 := by
  intro h0
  have h1 : s ≠ 1 := by
    rintro rfl
    exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
  have := riemannZeta_eq_zero_re s h0 (pas_trivial s (by linarith)) h1
  linarith

/-- Tout zéro de ζ de partie réelle strictement positive est sur la droite critique. -/
theorem zeros_de_zeta_sur_la_droite (s : ℂ) (h0 : riemannZeta s = 0) (hs : 0 < s.re) : s.re = 1 / 2 := by
  have h1 : s ≠ 1 := by
    rintro rfl
    exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
  exact riemannZeta_eq_zero_re s h0 (pas_trivial s hs) h1

/-- Les zéros de ζ sont les zéros triviaux et des points de la droite critique, rien d'autre. -/
theorem zeros_de_zeta (s : ℂ) (h0 : riemannZeta s = 0) :
    (∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) ∨ s.re = 1 / 2 := by
  by_cases ht : ∃ n : ℕ, s = -2 * ((n : ℂ) + 1)
  · exact Or.inl ht
  · have h1 : s ≠ 1 := by
      rintro rfl
      exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
    exact Or.inr (riemannZeta_eq_zero_re s h0 ht h1)

#print axioms zeta_sans_zero_a_droite
#print axioms zeros_de_zeta_sur_la_droite
#print axioms zeros_de_zeta

end Dossier
