import Stepanov4

/-! La réponse au second défi : les dix-sept énoncés de `DefiCourbes.lean`, redonnés mot pour mot, chacun
démontré par le théorème du même nom de `Stepanov4.lean`. Ce fichier n'importe pas `DefiCourbes.lean`.
Écrit par `fabrique_defi.py`. -/

open Polynomial

namespace DefiCourbes

/-- La borne de Stepanov pour la courbe y² = f(x) modulo p, avec une multiplicité ℓ à choisir. À l'origine un but ;
démontrée depuis dans le dossier. -/
theorem borne_de_stepanov :
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ),
    p ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ + f.natDegree < p →
      |(Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ)|
        ≤ 2 * (f.natDegree : ℝ) + ((f.natDegree : ℝ) + 1) * (p : ℝ) / (ℓ : ℝ)
          + (f.natDegree : ℝ) * (ℓ : ℝ) * (p : ℝ) / ((p : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ)) :=
  Dossier.borne_de_stepanov

/-- E8 (pas 6). Le bloc dominant : le degré d'une somme Σ r_j·x^(p·j) dont les r_j sont de degré < p. -/
theorem bloc_dominant :
  ∀ (p : ℕ) [Fact p.Prime] (J : ℕ) (r : ℕ → (ZMod p)[X]),
    (∀ j, (r j).natDegree < p) → (∃ j < J, r j ≠ 0) →
    ∃ j < J, r j ≠ 0 ∧ ∑ i ∈ Finset.range J, r i * X ^ (p * i) ≠ 0 ∧
      (∑ i ∈ Finset.range J, r i * X ^ (p * i)).natDegree = p * j + (r j).natDegree :=
  Dossier.bloc_dominant

/-- E11 (pas 2 à 7 réunis). Pour un signe e : ℓ fois le nombre de points où g vaut e, ou bien où
f s'annule, ne dépasse pas le degré de F. -/
theorem un_signe :
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J K : ℕ) (e : ZMod p),
    p ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ ≤ p → 1 ≤ J → 1 ≤ K → 2 * K + f.natDegree ≤ p →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ℓ * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = e ∨ f.eval a = 0).card
      ≤ ℓ * f.natDegree + (K - 1) + (p / 2) * f.natDegree + p * (J - 1) :=
  Dossier.un_signe

/-- E12 (pas 5 et 7). L'arithmétique : un choix de J et de K, et la borne qu'il donne. -/
theorem arithmetique :
  ∀ (p d ℓ : ℕ), p % 2 = 1 → d % 2 = 1 → 1 ≤ ℓ → ℓ + d < p →
    ∃ J K : ℕ, 1 ≤ J ∧ 1 ≤ K ∧ 2 * K + d ≤ p ∧
      ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (d - 1)) < 2 * J * K ∧
      ((ℓ * d + (K - 1) + (p / 2) * d + p * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ)
        ≤ (p : ℝ) / 2 + (d : ℝ) + ((d : ℝ) + 1) * (p : ℝ) / (2 * (ℓ : ℝ))
          + (d : ℝ) * (ℓ : ℝ) * (p : ℝ) / (2 * ((p : ℝ) - (d : ℝ) - (ℓ : ℝ))) :=
  Dossier.arithmetique

/-- E13 (pas 1). Le décompte des points de la courbe y² = f(x). -/
theorem comptage :
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]), p ≠ 2 →
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
        + (Finset.univ.filter fun a : ZMod p => f.eval a = 0).card
      = 2 * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = 1 ∨ f.eval a = 0).card ∧
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
        + 2 * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = -1 ∨ f.eval a = 0).card
      = 2 * p + (Finset.univ.filter fun a : ZMod p => f.eval a = 0).card :=
  Dossier.comptage

/-- H4. Sur un corps à q éléments, dériver à un ordre k < q ne touche pas aux puissances x^(q·j). -/
theorem puissances_de_X :
  ∀ (L : Type*) [Field L] [Fintype L] (H : L[X]) (j k : ℕ), k < Fintype.card L →
    hasseDeriv k (H * X ^ (Fintype.card L * j)) = hasseDeriv k H * X ^ (Fintype.card L * j) :=
  Dossier.puissances_de_X

/-- H6. Si F et ses dérivées de Hasse d'ordre plus petit que ℓ s'annulent en a, alors a est une
racine de F de multiplicité ℓ au moins. Aucune condition sur ℓ : c'est ce que les dérivées de Hasse
apportent. -/
theorem multiplicite_hasse :
  ∀ (L : Type*) [Field L] (F : L[X]) (a : L) (ℓ : ℕ), F ≠ 0 →
    (∀ k < ℓ, (hasseDeriv k F).eval a = 0) → ℓ ≤ F.rootMultiplicity a :=
  Dossier.multiplicite_hasse

/-- H10. Le bloc dominant, pour un entier q quelconque. -/
theorem bloc_dominant_q :
  ∀ (L : Type*) [Field L] (q J : ℕ) (r : ℕ → L[X]),
    (∀ j, (r j).natDegree < q) → (∃ j < J, r j ≠ 0) →
    ∃ j < J, r j ≠ 0 ∧ ∑ i ∈ Finset.range J, r i * X ^ (q * i) ≠ 0 ∧
      (∑ i ∈ Finset.range J, r i * X ^ (q * i)).natDegree = q * j + (r j).natDegree :=
  Dossier.bloc_dominant_q

/-- H13. Pour un signe e, sur un corps à q éléments, q impair : ℓ fois le nombre de points où
f^⌊q/2⌋ vaut e, ou bien où f s'annule, ne dépasse pas le degré de F. -/
theorem un_signe_q :
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]) (ℓ J K : ℕ) (e : L),
    Fintype.card L % 2 = 1 → Odd f.natDegree → 1 ≤ ℓ → ℓ ≤ Fintype.card L → 1 ≤ J → 1 ≤ K →
    2 * K + f.natDegree ≤ Fintype.card L →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ℓ * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = e ∨ f.eval a = 0).card
      ≤ ℓ * f.natDegree + (K - 1) + (Fintype.card L / 2) * f.natDegree + Fintype.card L * (J - 1) :=
  Dossier.un_signe_q

/-- H14. Le décompte des points de la courbe y² = f(x), sur un corps fini de caractéristique
impaire. -/
theorem comptage_q :
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
        + (Finset.univ.filter fun a : L => f.eval a = 0).card
      = 2 * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = 1 ∨ f.eval a = 0).card ∧
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
        + 2 * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = -1 ∨ f.eval a = 0).card
      = 2 * Fintype.card L + (Finset.univ.filter fun a : L => f.eval a = 0).card :=
  Dossier.comptage_q

/-- La borne de Stepanov sur tout corps fini de caractéristique impaire. -/
theorem borne_de_stepanov_corps :
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]) (ℓ : ℕ),
    ringChar L ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ + f.natDegree < Fintype.card L →
      |(Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) - (Fintype.card L : ℝ)|
        ≤ 2 * (f.natDegree : ℝ) + ((f.natDegree : ℝ) + 1) * (Fintype.card L : ℝ) / (ℓ : ℝ)
          + (f.natDegree : ℝ) * (ℓ : ℝ) * (Fintype.card L : ℝ)
              / ((Fintype.card L : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ)) :=
  Dossier.borne_de_stepanov_corps

/-- La forme nette : l'exposant ½, sans multiplicité à choisir. -/
theorem exposant_un_demi :
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]),
    ringChar L ≠ 2 → Odd f.natDegree →
      |(Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) - (Fintype.card L : ℝ)|
        ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (Fintype.card L : ℝ) :=
  Dossier.exposant_un_demi

/-- La même, sur les corps à pⁿ éléments que Mathlib construit. -/
theorem sur_les_extensions :
  ∀ (p : ℕ) [Fact p.Prime] (n : ℕ) (f : (GaloisField p n)[X]), p ≠ 2 → n ≠ 0 → Odd f.natDegree →
    |(Nat.card {P : GaloisField p n × GaloisField p n // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ) ^ n|
      ≤ 5 * (f.natDegree : ℝ) * Real.sqrt ((p : ℝ) ^ n) :=
  Dossier.sur_les_extensions

/-- C1. Le nombre de points, par le caractère quadratique χ de Mathlib : N = q + Σ χ(f(x)). -/
theorem points_et_caractere :
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    (Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℤ)
      = (Fintype.card L : ℤ) + ∑ x : L, quadraticChar L (f.eval x) :=
  Dossier.points_et_caractere

/-- C2. La borne des sommes du caractère quadratique : celle de Weil, avec une constante plus
grande. -/
theorem somme_de_caracteres :
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    Odd f.natDegree →
      |((∑ x : L, quadraticChar L (f.eval x) : ℤ) : ℝ)|
        ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (Fintype.card L : ℝ) :=
  Dossier.somme_de_caracteres

/-- C3. La forme nette sur le corps à p éléments. -/
theorem exposant_un_demi_premier :
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]), p ≠ 2 → Odd f.natDegree →
    |(Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ)|
      ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (p : ℝ) :=
  Dossier.exposant_un_demi_premier

/-- C4. Si les sommes de puissances d'une famille finie de nombres complexes sont bornées par
C·R^n pour tout n ≥ 1, chacun de ces nombres est de module au plus R. -/
theorem sommes_de_puissances :
  ∀ (m : ℕ) (ω : Fin m → ℂ) (C R : ℝ), 0 < R →
    (∀ n : ℕ, 1 ≤ n → ‖∑ i, ω i ^ n‖ ≤ C * R ^ n) → ∀ i, ‖ω i‖ ≤ R :=
  Dossier.sommes_de_puissances

end DefiCourbes

#print axioms DefiCourbes.borne_de_stepanov
#print axioms DefiCourbes.bloc_dominant
#print axioms DefiCourbes.un_signe
#print axioms DefiCourbes.arithmetique
#print axioms DefiCourbes.comptage
#print axioms DefiCourbes.puissances_de_X
#print axioms DefiCourbes.multiplicite_hasse
#print axioms DefiCourbes.bloc_dominant_q
#print axioms DefiCourbes.un_signe_q
#print axioms DefiCourbes.comptage_q
#print axioms DefiCourbes.borne_de_stepanov_corps
#print axioms DefiCourbes.exposant_un_demi
#print axioms DefiCourbes.sur_les_extensions
#print axioms DefiCourbes.points_et_caractere
#print axioms DefiCourbes.somme_de_caracteres
#print axioms DefiCourbes.exposant_un_demi_premier
#print axioms DefiCourbes.sommes_de_puissances
