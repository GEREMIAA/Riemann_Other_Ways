import Mathlib

open Polynomial

namespace Dossier

/-- Pas 1 (le critère d'Euler). Pour a non nul modulo p, a^((p−1)/2) vaut 1 ou −1, et il vaut 1
exactement quand a est un carré. `p / 2` est la division entière : (p − 1)/2 quand p est impair. -/
theorem pas_un (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) :
    (a ^ (p / 2) = 1 ∨ a ^ (p / 2) = -1) ∧ (a ^ (p / 2) = 1 ↔ IsSquare a) :=
  ⟨ZMod.pow_div_two_eq_neg_one_or_one p ha, (ZMod.euler_criterion p ha).symm⟩

/-- Pas 3, début. Modulo p, la dérivée de x^(pj) est nulle. -/
theorem pas_trois_puissances (p : ℕ) [Fact p.Prime] (j : ℕ) :
    derivative ((X : (ZMod p)[X]) ^ (p * j)) = 0 := by
  rw [derivative_X_pow]
  simp

/-- Pas 3, la règle. Avec g = f^((p−1)/2), on a 2·f·g′ = −f′·g modulo p, pour p impair. -/
theorem pas_trois_regle (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (f : (ZMod p)[X]) :
    C (2 : ZMod p) * (f * derivative (f ^ (p / 2))) = -(derivative f * f ^ (p / 2)) := by
  have hpp : p.Prime := Fact.out
  have hodd : p % 2 = 1 := hpp.eq_two_or_odd.resolve_left hp
  have h2 : 2 * (p / 2) + 1 = p := by omega
  have h1 : p / 2 - 1 + 1 = p / 2 := by have := hpp.two_le; omega
  have hc : (2 : ZMod p) * ((p / 2 : ℕ) : ZMod p) = -1 := by
    have h0 : ((2 * (p / 2) + 1 : ℕ) : ZMod p) = 0 := by rw [h2]; exact ZMod.natCast_self p
    push_cast at h0
    linear_combination h0
  have hf : f * f ^ (p / 2 - 1) = f ^ (p / 2) := by
    rw [← pow_succ', h1]
  have hC : C (2 : ZMod p) * C ((p / 2 : ℕ) : ZMod p) = -1 := by
    rw [← C_mul, hc, C_neg, C_1]
  rw [derivative_pow]
  calc C (2 : ZMod p) * (f * (C ((p / 2 : ℕ) : ZMod p) * f ^ (p / 2 - 1) * derivative f))
      = (C (2 : ZMod p) * C ((p / 2 : ℕ) : ZMod p)) * (f * f ^ (p / 2 - 1)) * derivative f := by ring
    _ = -(derivative f * f ^ (p / 2)) := by rw [hC, hf]; ring

/-- Pas 4, début (le petit théorème de Fermat). Modulo p, x^p = x. -/
theorem pas_quatre_fermat (p : ℕ) [Fact p.Prime] (x : ZMod p) : x ^ p = x :=
  ZMod.pow_card x

/-- Pas 4, fin. Modulo p, si F et ses dérivées d'ordre plus petit que ℓ s'annulent en a, et si ℓ ≤ p,
alors a est une racine de F de multiplicité ℓ au moins. -/
theorem pas_quatre_multiplicite (p : ℕ) [Fact p.Prime] (F : (ZMod p)[X]) (hF : F ≠ 0) (a : ZMod p)
    (ℓ : ℕ) (hℓ : ℓ ≤ p) (h : ∀ k < ℓ, (derivative^[k] F).IsRoot a) :
    ℓ ≤ F.rootMultiplicity a := by
  rcases Nat.eq_zero_or_pos ℓ with rfl | hpos
  · exact Nat.zero_le _
  · have hpp : p.Prime := Fact.out
    have hne : ((ℓ - 1).factorial : ZMod p) ≠ 0 := by
      intro h0
      have hdvd : p ∣ (ℓ - 1).factorial := (CharP.cast_eq_zero_iff (ZMod p) p _).mp h0
      have hle : p ≤ ℓ - 1 := hpp.dvd_factorial.mp hdvd
      omega
    have hlt : ℓ - 1 < F.rootMultiplicity a :=
      lt_rootMultiplicity_of_isRoot_iterate_derivative_of_mem_nonZeroDivisors hF
        (fun m hm => h m (by omega)) (mem_nonZeroDivisors_of_ne_zero hne)
    omega

/-- Pas 7, le principe. Un polynôme qui s'annule à l'ordre ℓ au moins en chaque point de S a un degré
d'au moins ℓ fois le nombre de points de S. -/
theorem pas_sept_compte {K : Type*} [Field K] (F : K[X]) (S : Finset K) (ℓ : ℕ)
    (h : ∀ a ∈ S, ℓ ≤ F.rootMultiplicity a) : ℓ * S.card ≤ F.natDegree := by
  classical
  have h1 : ∀ a ∈ S, ℓ ≤ F.roots.count a := fun a ha => by
    rw [count_roots]; exact h a ha
  have h2 : ∑ a ∈ S, F.roots.count a ≤ Multiset.card F.roots := by
    calc ∑ a ∈ S, F.roots.count a
        ≤ ∑ a ∈ S ∪ F.roots.toFinset, F.roots.count a :=
          Finset.sum_le_sum_of_subset Finset.subset_union_left
      _ = ∑ a ∈ F.roots.toFinset, F.roots.count a := by
          symm
          apply Finset.sum_subset Finset.subset_union_right
          intro a _ ha
          exact Multiset.count_eq_zero.mpr (by simpa using ha)
      _ = Multiset.card F.roots := Multiset.toFinset_sum_count_eq F.roots
  calc ℓ * S.card = ∑ _a ∈ S, ℓ := by rw [Finset.sum_const, smul_eq_mul, mul_comm]
    _ ≤ ∑ a ∈ S, F.roots.count a := Finset.sum_le_sum h1
    _ ≤ Multiset.card F.roots := h2
    _ ≤ F.natDegree := card_roots' F

/-- Le « gain » de la méthode : la fin du pas 4 et le pas 7, assemblés. Modulo p, un polynôme non nul
dont les dérivées d'ordre plus petit que ℓ s'annulent toutes sur S, avec ℓ ≤ p, a un degré d'au moins
ℓ fois le nombre de points de S. -/
theorem gain_de_stepanov (p : ℕ) [Fact p.Prime] (F : (ZMod p)[X]) (hF : F ≠ 0) (S : Finset (ZMod p))
    (ℓ : ℕ) (hℓ : ℓ ≤ p) (h : ∀ a ∈ S, ∀ k < ℓ, (derivative^[k] F).IsRoot a) :
    ℓ * S.card ≤ F.natDegree :=
  pas_sept_compte F S ℓ fun a ha => pas_quatre_multiplicite p F hF a ℓ hℓ (h a ha)

/-- Le but lointain, écrit comme une phrase et rien de plus : la borne de Stepanov pour la courbe
y² = f(x) modulo p. Rien n'est démontré ici. On demande seulement à Lean si la phrase est bien formée. -/
def BorneDeStepanov : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ),
    p ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ + f.natDegree < p →
      |(Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ)|
        ≤ 2 * (f.natDegree : ℝ) + ((f.natDegree : ℝ) + 1) * (p : ℝ) / (ℓ : ℝ)
          + (f.natDegree : ℝ) * (ℓ : ℝ) * (p : ℝ) / ((p : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ))

#check @BorneDeStepanov

/-! ## Trois objets (tout est modulo p ; g = f^⌊p/2⌋) -/

/-- La règle du pas 3. `suite f c r k` est ce que devient `r` après k dérivations :
`suite 0 = r`, et `suite (k+1) = (c − k)·f′·suite k + f·(suite k)′`. -/
noncomputable def suite {p : ℕ} (f : (ZMod p)[X]) (c : ZMod p) (r : (ZMod p)[X]) : ℕ → (ZMod p)[X]
  | 0 => r
  | k + 1 => C (c - (k : ZMod p)) * derivative f * suite f c r k + f * derivative (suite f c r k)

/-- Le polynôme auxiliaire du pas 2 : F = Σ_{j<J} f^ℓ·(r_j + s_j·g)·x^(p·j). -/
noncomputable def polyF (p : ℕ) (f : (ZMod p)[X]) (ℓ J : ℕ) (r s : ℕ → (ZMod p)[X]) : (ZMod p)[X] :=
  ∑ j ∈ Finset.range J, f ^ ℓ * (r j + s j * f ^ (p / 2)) * X ^ (p * j)

/-- Les polynômes Q_k du pas 4 : Q_k = Σ_{j<J} (suite(r_j) + e·suite(s_j))·x^j. -/
noncomputable def polyQ (p : ℕ) (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J : ℕ)
    (r s : ℕ → (ZMod p)[X]) (k : ℕ) : (ZMod p)[X] :=
  ∑ j ∈ Finset.range J,
    (suite f (ℓ : ZMod p) (r j) k + C e * suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k) * X ^ j

/-! ## Les treize énoncés -/

/-- E1 (pas 3). La règle, appliquée k fois, à un seul terme. -/
def RegleIteree : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f r s : (ZMod p)[X]) (ℓ k : ℕ), p ≠ 2 → k ≤ ℓ →
    derivative^[k] (f ^ ℓ * (r + s * f ^ (p / 2)))
      = f ^ (ℓ - k) * (suite f (ℓ : ZMod p) r k + suite f ((ℓ : ZMod p) - 2⁻¹) s k * f ^ (p / 2))

/-- E2 (pas 3). La dérivée d'ordre k du polynôme auxiliaire. -/
def DeriveeDeF : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J : ℕ) (r s : ℕ → (ZMod p)[X]) (k : ℕ),
    p ≠ 2 → k ≤ ℓ →
    derivative^[k] (polyF p f ℓ J r s)
      = f ^ (ℓ - k) * ∑ j ∈ Finset.range J,
          (suite f (ℓ : ZMod p) (r j) k + suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k * f ^ (p / 2))
            * X ^ (p * j)

/-- E3 (pas 4). La valeur des dérivées de F en un point a, où g vaut e. -/
def AuxPoints : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J : ℕ) (r s : ℕ → (ZMod p)[X]) (e a : ZMod p)
    (k : ℕ), p ≠ 2 → k ≤ ℓ → (f.eval a) ^ (p / 2) = e →
    (derivative^[k] (polyF p f ℓ J r s)).eval a
      = (f.eval a) ^ (ℓ - k) * (polyQ p f ℓ e J r s k).eval a

/-- E4 (pas 4). Si les Q_k sont nuls pour k < ℓ, F et ses dérivées d'ordre < ℓ s'annulent là où
g vaut e, et là où f s'annule. -/
def RacinesDeF : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J : ℕ) (r s : ℕ → (ZMod p)[X]) (e : ZMod p),
    p ≠ 2 → (∀ k < ℓ, polyQ p f ℓ e J r s k = 0) →
    ∀ a : ZMod p, (f.eval a) ^ (p / 2) = e ∨ f.eval a = 0 →
      ∀ k < ℓ, (derivative^[k] (polyF p f ℓ J r s)).IsRoot a

/-- E5 (pas 3). Le degré après k dérivations. -/
def DegreDeLaSuite : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f r : (ZMod p)[X]) (c : ZMod p) (k : ℕ), 1 ≤ f.natDegree →
    (suite f c r k).natDegree ≤ r.natDegree + k * (f.natDegree - 1)

/-- E6 (pas 4). Le degré de Q_k : c'est le nombre d'équations que « Q_k = 0 » représente. -/
def DegreDeQ : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J K : ℕ)
    (r s : ℕ → (ZMod p)[X]) (k : ℕ),
    1 ≤ f.natDegree → 1 ≤ J → 1 ≤ K → (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) →
    (polyQ p f ℓ e J r s k).natDegree < K + J - 1 + k * (f.natDegree - 1)

/-- E7 (pas 5). Plus d'inconnues que d'équations : une solution non nulle. -/
def Existence : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J K : ℕ),
    1 ≤ f.natDegree → 1 ≤ J → 1 ≤ K →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ∃ r s : ℕ → (ZMod p)[X], (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) ∧
      (∃ j < J, r j ≠ 0 ∨ s j ≠ 0) ∧ ∀ k < ℓ, polyQ p f ℓ e J r s k = 0

/-- E8 (pas 6). Le bloc dominant : le degré d'une somme Σ r_j·x^(p·j) dont les r_j sont de degré < p. -/
def BlocDominant : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (J : ℕ) (r : ℕ → (ZMod p)[X]),
    (∀ j, (r j).natDegree < p) → (∃ j < J, r j ≠ 0) →
    ∃ j < J, r j ≠ 0 ∧ ∑ i ∈ Finset.range J, r i * X ^ (p * i) ≠ 0 ∧
      (∑ i ∈ Finset.range J, r i * X ^ (p * i)).natDegree = p * j + (r j).natDegree

/-- E9 (pas 6). Le polynôme auxiliaire n'est pas nul. -/
def NonNul : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J K : ℕ) (r s : ℕ → (ZMod p)[X]),
    p ≠ 2 → Odd f.natDegree → 2 * K + f.natDegree ≤ p →
    (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) → (∃ j < J, r j ≠ 0 ∨ s j ≠ 0) →
    polyF p f ℓ J r s ≠ 0

/-- E10 (pas 7). Le degré du polynôme auxiliaire. -/
def DegreDeF : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J K : ℕ) (r s : ℕ → (ZMod p)[X]),
    1 ≤ J → 1 ≤ K → (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) →
    (polyF p f ℓ J r s).natDegree
      ≤ ℓ * f.natDegree + (K - 1) + (p / 2) * f.natDegree + p * (J - 1)

/-- E11 (pas 2 à 7 réunis). Pour un signe e : ℓ fois le nombre de points où g vaut e, ou bien où
f s'annule, ne dépasse pas le degré de F. -/
def UnSigne : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ J K : ℕ) (e : ZMod p),
    p ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ ≤ p → 1 ≤ J → 1 ≤ K → 2 * K + f.natDegree ≤ p →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ℓ * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = e ∨ f.eval a = 0).card
      ≤ ℓ * f.natDegree + (K - 1) + (p / 2) * f.natDegree + p * (J - 1)

/-- E12 (pas 5 et 7). L'arithmétique : un choix de J et de K, et la borne qu'il donne. -/
def Arithmetique : Prop :=
  ∀ (p d ℓ : ℕ), p % 2 = 1 → d % 2 = 1 → 1 ≤ ℓ → ℓ + d < p →
    ∃ J K : ℕ, 1 ≤ J ∧ 1 ≤ K ∧ 2 * K + d ≤ p ∧
      ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (d - 1)) < 2 * J * K ∧
      ((ℓ * d + (K - 1) + (p / 2) * d + p * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ)
        ≤ (p : ℝ) / 2 + (d : ℝ) + ((d : ℝ) + 1) * (p : ℝ) / (2 * (ℓ : ℝ))
          + (d : ℝ) * (ℓ : ℝ) * (p : ℝ) / (2 * ((p : ℝ) - (d : ℝ) - (ℓ : ℝ)))

/-- E13 (pas 1). Le décompte des points de la courbe y² = f(x). -/
def Comptage : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]), p ≠ 2 →
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
        + (Finset.univ.filter fun a : ZMod p => f.eval a = 0).card
      = 2 * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = 1 ∨ f.eval a = 0).card ∧
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
        + 2 * (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = -1 ∨ f.eval a = 0).card
      = 2 * p + (Finset.univ.filter fun a : ZMod p => f.eval a = 0).card

/-! ## Les preuves -/

/-- Appoint. Modulo un nombre premier impair, 2 n'est pas nul. -/
theorem deux_ne_zero (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) : (2 : ZMod p) ≠ 0 := by
  intro h
  have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  have hd : p ∣ 2 := (CharP.cast_eq_zero_iff (ZMod p) p 2).mp h'
  have hpp : p.Prime := Fact.out
  have := Nat.le_of_dvd (by norm_num) hd
  have := hpp.two_le
  omega

/-- E5. -/
theorem degre_de_la_suite : DegreDeLaSuite := by
  intro p _ f r c k hf
  induction k with
  | zero => simp [suite]
  | succ k ih =>
    simp only [suite]
    have a1 := natDegree_mul_le (p := C (c - (k : ZMod p)) * derivative f) (q := suite f c r k)
    have a2 := natDegree_mul_le (p := C (c - (k : ZMod p))) (q := derivative f)
    have a3 := natDegree_derivative_le f
    rw [natDegree_C] at a2
    have h1 : (C (c - (k : ZMod p)) * derivative f * suite f c r k).natDegree
        ≤ (f.natDegree - 1) + (suite f c r k).natDegree := by omega
    have h2 : (f * derivative (suite f c r k)).natDegree
        ≤ (f.natDegree - 1) + (suite f c r k).natDegree := by
      rcases Nat.eq_zero_or_pos (suite f c r k).natDegree with h0 | h0
      · rw [derivative_of_natDegree_zero h0]; simp
      · have b1 := natDegree_mul_le (p := f) (q := derivative (suite f c r k))
        have b2 := natDegree_derivative_le (suite f c r k)
        omega
    have h3 := natDegree_add_le (C (c - (k : ZMod p)) * derivative f * suite f c r k)
      (f * derivative (suite f c r k))
    have h4 : max (C (c - (k : ZMod p)) * derivative f * suite f c r k).natDegree
        (f * derivative (suite f c r k)).natDegree
        ≤ (f.natDegree - 1) + (suite f c r k).natDegree := max_le h1 h2
    rw [Nat.succ_mul]
    omega

/-- Appoint. Avec g = f^⌊p/2⌋ : f·g′ = −½·f′·g. -/
theorem f_fois_derivee_g (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (f : (ZMod p)[X]) :
    f * derivative (f ^ (p / 2)) = C (-(2 : ZMod p)⁻¹) * (derivative f * f ^ (p / 2)) := by
  have h := pas_trois_regle p hp f
  have hinv : C ((2 : ZMod p)⁻¹) * C 2 = 1 := by
    rw [← C_mul, inv_mul_cancel₀ (deux_ne_zero p hp), C_1]
  calc f * derivative (f ^ (p / 2))
      = C ((2 : ZMod p)⁻¹) * (C 2 * (f * derivative (f ^ (p / 2)))) := by
        rw [← mul_assoc, hinv, one_mul]
    _ = _ := by rw [h, C_neg]; ring

/-- E1. -/
theorem regle_iteree : RegleIteree := by
  intro p _ f r s ℓ k hp hk
  induction k with
  | zero => simp [suite]
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨m, hm⟩ : ∃ m, ℓ - k = m + 1 := ⟨ℓ - (k + 1), by omega⟩
    have hm' : ℓ - (k + 1) = m := by omega
    have hcast : ((m : ZMod p) + 1) = (ℓ : ZMod p) - (k : ZMod p) := by
      have : ℓ = m + 1 + k := by omega
      rw [this]; push_cast; ring
    have hg := f_fois_derivee_g p hp f
    rw [hm, hm']
    simp only [suite, derivative_mul, derivative_add, derivative_pow_succ, hcast]
    simp only [map_sub, map_neg, map_natCast] at hg ⊢
    linear_combination (f ^ m * suite f ((ℓ : ZMod p) - 2⁻¹) s k) * hg

/-- Appoint. La dérivée k-ième de H·x^(p·j) est (dérivée k-ième de H)·x^(p·j). -/
theorem iteree_fois_puissance (p : ℕ) [Fact p.Prime] (H : (ZMod p)[X]) (j k : ℕ) :
    derivative^[k] (H * X ^ (p * j)) = derivative^[k] H * X ^ (p * j) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih, derivative_mul, pas_trois_puissances, mul_zero, add_zero,
      Function.iterate_succ_apply']

/-- E2. -/
theorem derivee_de_F : DeriveeDeF := by
  intro p _ f ℓ J r s k hp hk
  unfold polyF
  rw [iterate_derivative_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [iteree_fois_puissance, regle_iteree p f (r j) (s j) ℓ k hp hk, mul_assoc]

/-- E3. -/
theorem aux_points : AuxPoints := by
  intro p _ f ℓ J r s e a k hp hk he
  rw [derivee_de_F p f ℓ J r s k hp hk]
  unfold polyQ
  simp only [eval_mul, eval_pow, eval_finsetSum, eval_add, eval_C, eval_X, he, pow_mul,
    pas_quatre_fermat]
  congr 1
  exact Finset.sum_congr rfl fun j _ => by ring

/-- E4. -/
theorem racines_de_F : RacinesDeF := by
  intro p _ f ℓ J r s e hp hQ a ha k hk
  rw [IsRoot.def]
  rcases ha with ha | ha
  · rw [aux_points p f ℓ J r s e a k hp hk.le ha, hQ k hk, eval_zero, mul_zero]
  · rw [aux_points p f ℓ J r s _ a k hp hk.le rfl, ha, zero_pow (by omega), zero_mul]

/-- E6. -/
theorem degre_de_Q : DegreDeQ := by
  intro p _ f ℓ e J K r s k hf hJ hK hrs
  unfold polyQ
  have hb : ∀ j ∈ Finset.range J,
      ((suite f (ℓ : ZMod p) (r j) k + C e * suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k) * X ^ j).natDegree
        ≤ (K - 1) + k * (f.natDegree - 1) + (J - 1) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have a1 := degre_de_la_suite p f (r j) (ℓ : ZMod p) k hf
    have a2 := degre_de_la_suite p f (s j) ((ℓ : ZMod p) - 2⁻¹) k hf
    have a3 := natDegree_C_mul_le e (suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k)
    have a4 := natDegree_add_le (suite f (ℓ : ZMod p) (r j) k)
      (C e * suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k)
    have a5 := natDegree_mul_le
      (p := suite f (ℓ : ZMod p) (r j) k + C e * suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k)
      (q := (X : (ZMod p)[X]) ^ j)
    have a6 := natDegree_X_pow_le (R := ZMod p) j
    have h1 := (hrs j).1
    have h2 := (hrs j).2
    have a7 : (suite f (ℓ : ZMod p) (r j) k + C e * suite f ((ℓ : ZMod p) - 2⁻¹) (s j) k).natDegree
        ≤ (K - 1) + k * (f.natDegree - 1) := a4.trans (max_le (by omega) (by omega))
    omega
  have := natDegree_sum_le_of_forall_le (Finset.range J) _ hb
  omega

/-- E8. -/
theorem bloc_dominant : BlocDominant := by
  intro p _ J r hr hex
  have hpp : p.Prime := Fact.out
  have hp2 := hpp.two_le
  induction J with
  | zero => obtain ⟨j, hj, _⟩ := hex; omega
  | succ J ih =>
    by_cases hJ : r J = 0
    · obtain ⟨j, hj, hrj⟩ := hex
      have hjJ : j < J := by
        rcases Nat.lt_succ_iff_lt_or_eq.mp hj with h | h
        · exact h
        · subst h; exact absurd hJ hrj
      obtain ⟨j₀, hj₀, h1, h2, h3⟩ := ih ⟨j, hjJ, hrj⟩
      have hs : ∑ i ∈ Finset.range (J + 1), r i * X ^ (p * i)
          = ∑ i ∈ Finset.range J, r i * X ^ (p * i) := by
        rw [Finset.sum_range_succ, hJ, zero_mul, add_zero]
      exact ⟨j₀, by omega, h1, hs ▸ h2, hs ▸ h3⟩
    · refine ⟨J, by omega, hJ, ?_⟩
      rw [Finset.sum_range_succ]
      have hB : (r J * X ^ (p * J)).natDegree = p * J + (r J).natDegree := by
        rw [natDegree_mul_X_pow _ hJ]; ring
      have hBne : r J * X ^ (p * J) ≠ 0 := mul_ne_zero hJ (pow_ne_zero _ X_ne_zero)
      have hlt : (∑ i ∈ Finset.range J, r i * X ^ (p * i)).degree < (r J * X ^ (p * J)).degree := by
        rcases Nat.eq_zero_or_pos J with h0 | hpos
        · subst h0
          rw [Finset.range_zero, Finset.sum_empty, degree_zero]
          exact bot_lt_iff_ne_bot.mpr (mt degree_eq_bot.mp hBne)
        · apply degree_lt_degree
          rw [hB]
          have hA : (∑ i ∈ Finset.range J, r i * X ^ (p * i)).natDegree ≤ p * J - 1 := by
            apply natDegree_sum_le_of_forall_le
            intro i hi
            have hi' := Finset.mem_range.mp hi
            have c1 := hr i
            have c2 := natDegree_mul_le (p := r i) (q := (X : (ZMod p)[X]) ^ (p * i))
            have c3 := natDegree_X_pow_le (R := ZMod p) (p * i)
            have c4 : p * (i + 1) ≤ p * J := Nat.mul_le_mul_left p hi'
            rw [mul_add, mul_one] at c4
            omega
          have : p ≤ p * J := Nat.le_mul_of_pos_right p hpos
          omega
      refine ⟨?_, ?_⟩
      · intro h0
        have := degree_add_eq_right_of_degree_lt hlt
        rw [h0, degree_zero] at this
        exact hBne (degree_eq_bot.mp this.symm)
      · rw [natDegree_add_eq_right_of_degree_lt hlt, hB]

/-- E10. -/
theorem degre_de_F : DegreDeF := by
  intro p _ f ℓ J K r s hJ hK hrs
  unfold polyF
  apply natDegree_sum_le_of_forall_le
  intro j hj
  have hj' := Finset.mem_range.mp hj
  have h1 := (hrs j).1
  have h2 := (hrs j).2
  have a1 := natDegree_mul_le (p := f ^ ℓ * (r j + s j * f ^ (p / 2))) (q := (X : (ZMod p)[X]) ^ (p * j))
  have a2 := natDegree_mul_le (p := f ^ ℓ) (q := r j + s j * f ^ (p / 2))
  have a3 := natDegree_pow_le (p := f) (n := ℓ)
  have a4 := natDegree_add_le (r j) (s j * f ^ (p / 2))
  have a5 := natDegree_mul_le (p := s j) (q := f ^ (p / 2))
  have a6 := natDegree_pow_le (p := f) (n := p / 2)
  have a7 := natDegree_X_pow_le (R := ZMod p) (p * j)
  have a8 : p * (j + 1) ≤ p * J := Nat.mul_le_mul_left p hj'
  have a9 : (r j + s j * f ^ (p / 2)).natDegree ≤ (K - 1) + (p / 2) * f.natDegree :=
    a4.trans (max_le (by omega) (by omega))
  have a10 : p * (J - 1) = p * J - p := by rw [Nat.mul_sub_one]
  rw [mul_add, mul_one] at a8
  omega

/-- Appoint. Le nombre de y tels que y² = c, modulo un nombre premier impair. -/
theorem nb_racines (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (c : ZMod p) :
    (Finset.univ.filter fun y : ZMod p => y ^ 2 = c).card
      = if c = 0 then 1 else if c ^ (p / 2) = 1 then 2 else 0 := by
  by_cases hc : c = 0
  · subst hc
    rw [if_pos rfl]
    have : (Finset.univ.filter fun y : ZMod p => y ^ 2 = 0) = {0} := by
      ext y; simp
    rw [this, Finset.card_singleton]
  · rw [if_neg hc]
    obtain ⟨_, h2⟩ := pas_un p c hc
    by_cases hq : c ^ (p / 2) = 1
    · rw [if_pos hq]
      obtain ⟨y₀, hy₀⟩ := h2.mp hq
      have hy0 : y₀ ≠ 0 := by
        rintro rfl; exact hc (by simpa using hy₀)
      have hne : y₀ ≠ -y₀ := by
        intro h
        have h' : (2 : ZMod p) * y₀ = 0 := by linear_combination h
        rcases mul_eq_zero.mp h' with h'' | h''
        · exact deux_ne_zero p hp h''
        · exact hy0 h''
      have : (Finset.univ.filter fun y : ZMod p => y ^ 2 = c) = {y₀, -y₀} := by
        ext y
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        rw [hy₀, ← sq, sq_eq_sq_iff_eq_or_eq_neg]
      rw [this, Finset.card_pair hne]
    · rw [if_neg hq, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro y _ hy
      exact hq (h2.mpr ⟨y, by rw [← hy]; ring⟩)

/-- Appoint. Le nombre de points de la courbe, compté abscisse par abscisse. -/
theorem compte_points (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) :
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
      = ∑ x : ZMod p, (Finset.univ.filter fun y : ZMod p => y ^ 2 = f.eval x).card := by
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype, Finset.card_filter, Fintype.sum_prod_type]
  simp only [Finset.card_filter]

/-- E13. -/
theorem comptage : Comptage := by
  intro p _ f hp
  have hpp : p.Prime := Fact.out
  have hp2 : p / 2 ≠ 0 := by have := hpp.two_le; omega
  have h1ne : (1 : ZMod p) ≠ -1 := by
    intro h
    exact deux_ne_zero p hp (by linear_combination h)
  have hpt : ∀ c : ZMod p,
      (Finset.univ.filter fun y : ZMod p => y ^ 2 = c).card + (if c = 0 then 1 else 0)
        = 2 * (if c ^ (p / 2) = 1 ∨ c = 0 then 1 else 0) ∧
      (Finset.univ.filter fun y : ZMod p => y ^ 2 = c).card
          + 2 * (if c ^ (p / 2) = -1 ∨ c = 0 then 1 else 0)
        = 2 + (if c = 0 then 1 else 0) := by
    intro c
    rw [nb_racines p hp c]
    by_cases hc : c = 0
    · subst hc; simp [zero_pow hp2]
    · have h3 := (pas_un p c hc).1
      by_cases hq : c ^ (p / 2) = 1
      · have hq' : c ^ (p / 2) ≠ -1 := by rw [hq]; exact h1ne
        simp [hc, hq, h1ne]
      · have hq' : c ^ (p / 2) = -1 := h3.resolve_left hq
        simp [hc, hq', h1ne.symm]
  rw [compte_points]
  rw [Finset.card_filter (fun a : ZMod p => f.eval a = 0),
    Finset.card_filter (fun a : ZMod p => f.eval a ^ (p / 2) = 1 ∨ f.eval a = 0),
    Finset.card_filter (fun a : ZMod p => f.eval a ^ (p / 2) = -1 ∨ f.eval a = 0)]
  constructor
  · rw [← Finset.sum_add_distrib, Finset.mul_sum]
    exact Finset.sum_congr rfl fun x _ => (hpt (f.eval x)).1
  · rw [Finset.mul_sum, ← Finset.sum_add_distrib,
      Finset.sum_congr rfl fun x _ => (hpt (f.eval x)).2, Finset.sum_add_distrib,
      Finset.sum_const, Finset.card_univ, ZMod.card, smul_eq_mul, mul_comm]

/-- E12. -/
theorem arithmetique : Arithmetique := by
  intro p d ℓ hp hd hℓ hlt
  obtain ⟨e, rfl⟩ : ∃ e, d = 2 * e + 1 := ⟨d / 2, by omega⟩
  obtain ⟨l, rfl⟩ : ∃ l, ℓ = l + 1 := ⟨ℓ - 1, by omega⟩
  obtain ⟨c, rfl⟩ : ∃ c, p = 2 * e + 1 + 2 * (c + 1) := ⟨(p - (2 * e + 1)) / 2 - 1, by omega⟩
  obtain ⟨D, hD⟩ : ∃ D, 2 * (c + 1) = l + 1 + D := ⟨2 * (c + 1) - (l + 1), by omega⟩
  have hD1 : 1 ≤ D := by omega
  obtain ⟨M, hM⟩ : ∃ M, M = 2 * (l + 1) * c + 2 * e * (l + 1) * l := ⟨_, rfl⟩
  obtain ⟨q, hq⟩ : ∃ q, q = M / (2 * D) := ⟨_, rfl⟩
  have hq1 : 2 * D * q ≤ M := by rw [hq]; exact Nat.mul_div_le M (2 * D)
  have hq2 : M < 2 * D * q + 2 * D := by
    have h1 := Nat.div_add_mod M (2 * D)
    have h2 := Nat.mod_lt M (show 2 * D > 0 by omega)
    rw [← hq] at h1
    omega
  refine ⟨q + 1, c + 1, by omega, by omega, by omega, ?_, ?_⟩
  · have hs : ∑ k ∈ Finset.range (l + 1), (c + 1 + (q + 1) - 1 + k * (2 * e + 1 - 1))
        = (l + 1) * (c + 1 + q) + e * ((∑ k ∈ Finset.range (l + 1), k) * 2) := by
      have h1 : c + 1 + (q + 1) - 1 = c + 1 + q := by omega
      have h2 : 2 * e + 1 - 1 = 2 * e := by omega
      rw [h1, h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, smul_eq_mul,
        ← Finset.sum_mul]
      ring
    rw [hs, Finset.sum_range_id_mul_two, Nat.add_sub_cancel]
    have hDq : 2 * (c + 1) * (q + 1) = (l + 1 + D) * (q + 1) := by rw [hD]
    nlinarith [hq2, hDq, hM]
  · have e1 : c + 1 - 1 = c := by omega
    have e2 : (2 * e + 1 + 2 * (c + 1)) / 2 = e + c + 1 := by omega
    have e3 : q + 1 - 1 = q := by omega
    rw [e1, e2, e3]
    have hDr : (2 * ((c : ℝ) + 1)) = (l : ℝ) + 1 + D := by exact_mod_cast hD
    have hq1r : 2 * (D : ℝ) * q ≤ 2 * ((l : ℝ) + 1) * c + 2 * e * ((l : ℝ) + 1) * l := by
      rw [hM] at hq1; exact_mod_cast hq1
    have hDpos : (0 : ℝ) < D := by exact_mod_cast hD1
    have hLpos : (0 : ℝ) < (l : ℝ) + 1 := by positivity
    have hDsub : ((2 * e + 1 + 2 * (c + 1) : ℕ) : ℝ) - ((2 * e + 1 : ℕ) : ℝ) - ((l + 1 : ℕ) : ℝ)
        = (D : ℝ) := by push_cast; linarith
    rw [hDsub]
    push_cast
    -- p·q ≤ (l+1)·(p/2 + d(l+1)p/(2D))
    have hq' : (q : ℝ) * (2 * D) ≤ ((l : ℝ) + 1) * (D + (2 * e + 1) * ((l : ℝ) + 1)) := by
      have h' : ((l : ℝ) + 1) * (2 * ((c : ℝ) + 1)) = ((l : ℝ) + 1) * ((l : ℝ) + 1 + D) := by
        rw [hDr]
      have h0 : (0 : ℝ) ≤ ((l : ℝ) + 1) * ((e : ℝ) + 1) := by positivity
      nlinarith [hq1r, h', h0]
    have hB : (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) * q
        ≤ ((l : ℝ) + 1) * ((2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) / 2
          + (2 * (e : ℝ) + 1) * ((l : ℝ) + 1) * (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) / (2 * D)) := by
      have hP : (0 : ℝ) ≤ 2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1) := by positivity
      have hq'' : (q : ℝ) ≤ ((l : ℝ) + 1) * (D + (2 * e + 1) * ((l : ℝ) + 1)) / (2 * D) := by
        rw [le_div_iff₀ (by positivity)]; exact hq'
      calc (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) * q
          ≤ (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1))
            * (((l : ℝ) + 1) * (D + (2 * e + 1) * ((l : ℝ) + 1)) / (2 * D)) :=
            mul_le_mul_of_nonneg_left hq'' hP
        _ = _ := by field_simp
    have hA : (c : ℝ) + ((e : ℝ) + c + 1) * (2 * e + 1)
        ≤ (2 * (e : ℝ) + 1 + 1) * (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) / 2 := by
      nlinarith
    rw [div_le_iff₀ hLpos]
    have k1 : (2 * (e : ℝ) + 1 + 1) * (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) / (2 * ((l : ℝ) + 1))
        * ((l : ℝ) + 1)
        = (2 * (e : ℝ) + 1 + 1) * (2 * (e : ℝ) + 1 + 2 * ((c : ℝ) + 1)) / 2 := by
      field_simp
    nlinarith [hA, hB, k1]

/-- E9. -/
theorem non_nul : NonNul := by
  intro p _ f ℓ J K r s hp hd hK hrs hex
  have hpp : p.Prime := Fact.out
  have hf : f ≠ 0 := by
    rintro rfl; simp at hd
  have hKp : K < p := by obtain ⟨m, hm⟩ := hd; omega
  have hrp : ∀ j, (r j).natDegree < p := fun j => by have := (hrs j).1; omega
  have hsp : ∀ j, (s j).natDegree < p := fun j => by have := (hrs j).2; omega
  have hF : polyF p f ℓ J r s = f ^ ℓ * ((∑ j ∈ Finset.range J, r j * X ^ (p * j))
      + (∑ j ∈ Finset.range J, s j * X ^ (p * j)) * f ^ (p / 2)) := by
    simp only [polyF, Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hF]
  intro h0
  have hAB := (mul_eq_zero.mp h0).resolve_left (pow_ne_zero _ hf)
  by_cases hB0 : (∑ j ∈ Finset.range J, s j * X ^ (p * j)) = 0
  · rw [hB0, zero_mul, add_zero] at hAB
    obtain ⟨j, hj, hj'⟩ := hex
    rcases hj' with hr | hs
    · obtain ⟨_, _, _, hne, _⟩ := bloc_dominant p J r hrp ⟨j, hj, hr⟩
      exact hne hAB
    · obtain ⟨_, _, _, hne, _⟩ := bloc_dominant p J s hsp ⟨j, hj, hs⟩
      exact hne hB0
  · have hA0 : (∑ j ∈ Finset.range J, r j * X ^ (p * j)) ≠ 0 := by
      intro hA0
      rw [hA0, zero_add] at hAB
      exact (mul_ne_zero hB0 (pow_ne_zero _ hf)) hAB
    have hexr : ∃ j < J, r j ≠ 0 := by
      by_contra hc
      push Not at hc
      exact hA0 (Finset.sum_eq_zero fun j hj => by rw [hc j (Finset.mem_range.mp hj), zero_mul])
    have hexs : ∃ j < J, s j ≠ 0 := by
      by_contra hc
      push Not at hc
      exact hB0 (Finset.sum_eq_zero fun j hj => by rw [hc j (Finset.mem_range.mp hj), zero_mul])
    obtain ⟨j₁, -, -, -, hdegA⟩ := bloc_dominant p J r hrp hexr
    obtain ⟨j₂, -, -, -, hdegB⟩ := bloc_dominant p J s hsp hexs
    have hodd : 2 * (p / 2) + 1 = p := by
      have := hpp.eq_two_or_odd.resolve_left hp; omega
    have hid : f * (∑ j ∈ Finset.range J, r j * X ^ (p * j)) ^ 2
        = (∑ j ∈ Finset.range J, s j * X ^ (p * j)) ^ 2 * f ^ p := by
      have hA' := eq_neg_of_add_eq_zero_left hAB
      have h1 : f * (-((∑ j ∈ Finset.range J, s j * X ^ (p * j)) * f ^ (p / 2))) ^ 2
          = (∑ j ∈ Finset.range J, s j * X ^ (p * j)) ^ 2 * f ^ (2 * (p / 2) + 1) := by ring
      rw [hodd] at h1
      rw [hA', h1]
    have hdeg := congrArg natDegree hid
    rw [natDegree_mul hf (pow_ne_zero _ hA0), natDegree_mul (pow_ne_zero _ hB0) (pow_ne_zero _ hf),
      natDegree_pow, natDegree_pow, natDegree_pow, hdegA, hdegB] at hdeg
    have ha := (hrs j₁).1
    have hb := (hrs j₂).2
    obtain ⟨m, hm⟩ := hd
    obtain ⟨T, hT⟩ : ∃ T : ℤ, T = 2 * (j₂ : ℤ) + f.natDegree - 2 * j₁ := ⟨_, rfl⟩
    have key : (f.natDegree : ℤ) + 2 * (r j₁).natDegree - 2 * (s j₂).natDegree = (p : ℤ) * T := by
      have := congrArg (fun n : ℕ => (n : ℤ)) hdeg
      push_cast at this
      rw [hT]
      linarith
    rcases lt_trichotomy T 0 with hT0 | hT0 | hT0
    · have h1 : T ≤ -1 := by omega
      have h2 : (p : ℤ) * T ≤ (p : ℤ) * (-1) := mul_le_mul_of_nonneg_left h1 (by positivity)
      have : ((r j₁).natDegree : ℤ) ≥ 0 := by positivity
      omega
    · rw [hT0, mul_zero] at key
      omega
    · have h1 : 1 ≤ T := by omega
      have h2 : (p : ℤ) * 1 ≤ (p : ℤ) * T := mul_le_mul_of_nonneg_left h1 (by positivity)
      omega

/-- Appoint. `suite` est additive en r. -/
theorem suite_add {p : ℕ} (f : (ZMod p)[X]) (c : ZMod p) (r r' : (ZMod p)[X]) (k : ℕ) :
    suite f c (r + r') k = suite f c r k + suite f c r' k := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [suite, ih, derivative_add]; ring

/-- Appoint. `suite` commute à la multiplication par une constante. -/
theorem suite_C_mul {p : ℕ} (f : (ZMod p)[X]) (c a : ZMod p) (r : (ZMod p)[X]) (k : ℕ) :
    suite f c (C a * r) k = C a * suite f c r k := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [suite, ih, derivative_C_mul]; ring

/-- Appoint. `polyQ` est additif en (r, s). -/
theorem polyQ_add (p : ℕ) (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J : ℕ)
    (r s r' s' : ℕ → (ZMod p)[X]) (k : ℕ) :
    polyQ p f ℓ e J (fun j => r j + r' j) (fun j => s j + s' j) k
      = polyQ p f ℓ e J r s k + polyQ p f ℓ e J r' s' k := by
  simp only [polyQ, suite_add, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- Appoint. `polyQ` commute à la multiplication par une constante. -/
theorem polyQ_C_mul (p : ℕ) (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J : ℕ)
    (r s : ℕ → (ZMod p)[X]) (a : ZMod p) (k : ℕ) :
    polyQ p f ℓ e J (fun j => C a * r j) (fun j => C a * s j) k = C a * polyQ p f ℓ e J r s k := by
  simp only [polyQ, suite_C_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- Appoint. Les polynômes r_j (t = 0) et s_j (t = 1) dont les coefficients sont les inconnues v. -/
noncomputable def polyDe {p J K : ℕ} (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : ℕ) :
    (ZMod p)[X] :=
  if h : j < J then ∑ i : Fin K, C (v (t, ⟨j, h⟩, i)) * X ^ (i : ℕ) else 0

theorem polyDe_add {p J K : ℕ} (v w : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : ℕ) :
    polyDe (v + w) t j = polyDe v t j + polyDe w t j := by
  unfold polyDe
  split_ifs
  · rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by rw [Pi.add_apply, C_add, add_mul]
  · simp

theorem polyDe_smul {p J K : ℕ} (a : ZMod p) (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2)
    (j : ℕ) : polyDe (a • v) t j = C a * polyDe v t j := by
  unfold polyDe
  split_ifs
  · rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Pi.smul_apply, smul_eq_mul, C_mul, mul_assoc]
  · simp

theorem polyDe_deg {p J K : ℕ} (hK : 1 ≤ K) (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2)
    (j : ℕ) : (polyDe v t j).natDegree < K := by
  unfold polyDe
  split_ifs with h
  · have : (∑ i : Fin K, C (v (t, ⟨j, h⟩, i)) * X ^ (i : ℕ)).natDegree ≤ K - 1 :=
      natDegree_sum_le_of_forall_le _ _ fun i _ =>
        (natDegree_C_mul_X_pow_le _ _).trans (by have := i.isLt; omega)
    omega
  · simp; omega

theorem polyDe_coeff {p J K : ℕ} (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : Fin J)
    (i : Fin K) : (polyDe v t j).coeff i = v (t, j, i) := by
  unfold polyDe
  rw [dif_pos j.isLt, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single i]
  · simp
  · intro b _ hb
    rw [if_neg]
    intro h
    exact hb (Fin.ext h.symm)
  · simp

/-- Appoint. L'application linéaire « inconnues ↦ coefficients des Q_k ». -/
noncomputable def appliQ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J K : ℕ) :
    (Fin 2 × Fin J × Fin K → ZMod p) →ₗ[ZMod p]
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → ZMod p) where
  toFun v x := (polyQ p f ℓ e J (polyDe v 0) (polyDe v 1) x.1).coeff x.2
  map_add' v w := by
    funext x
    have h0 : polyDe (v + w) 0 = fun j => polyDe v 0 j + polyDe w 0 j :=
      funext fun j => polyDe_add v w 0 j
    have h1 : polyDe (v + w) 1 = fun j => polyDe v 1 j + polyDe w 1 j :=
      funext fun j => polyDe_add v w 1 j
    simp only [Pi.add_apply]
    rw [h0, h1, polyQ_add, coeff_add]
  map_smul' a v := by
    funext x
    have h0 : polyDe (a • v) 0 = fun j => C a * polyDe v 0 j :=
      funext fun j => polyDe_smul a v 0 j
    have h1 : polyDe (a • v) 1 = fun j => C a * polyDe v 1 j :=
      funext fun j => polyDe_smul a v 1 j
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [h0, h1, polyQ_C_mul, coeff_C_mul]

/-- E7. -/
theorem existence : Existence := by
  intro p _ f ℓ e J K hf hJ hK hcond
  have hdim : Module.finrank (ZMod p)
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → ZMod p)
      < Module.finrank (ZMod p) (Fin 2 × Fin J × Fin K → ZMod p) := by
    rw [Module.finrank_fintype_fun_eq_card, Module.finrank_fintype_fun_eq_card, Fintype.card_sigma]
    simp only [Fintype.card_fin, Fintype.card_prod]
    rw [Fin.sum_univ_eq_sum_range (fun k => K + J - 1 + k * (f.natDegree - 1)) ℓ]
    calc _ < 2 * J * K := hcond
      _ = 2 * (J * K) := by ring
  obtain ⟨v, hvker, hv0⟩ :=
    Submodule.exists_mem_ne_zero_of_ne_bot
      (LinearMap.ker_ne_bot_of_finrank_lt (f := appliQ p f ℓ e J K) hdim)
  rw [LinearMap.mem_ker] at hvker
  have hrs : ∀ j, (polyDe v 0 j).natDegree < K ∧ (polyDe v 1 j).natDegree < K :=
    fun j => ⟨polyDe_deg hK v 0 j, polyDe_deg hK v 1 j⟩
  refine ⟨polyDe v 0, polyDe v 1, hrs, ?_, ?_⟩
  · obtain ⟨⟨t, j, i⟩, hx⟩ := Function.ne_iff.mp hv0
    refine ⟨j, j.isLt, ?_⟩
    have hc : (polyDe v t j).coeff i ≠ 0 := by rw [polyDe_coeff]; exact hx
    have ht : t = 0 ∨ t = 1 := by fin_cases t <;> simp
    rcases ht with rfl | rfl
    · left; intro h; rw [h, coeff_zero] at hc; exact hc rfl
    · right; intro h; rw [h, coeff_zero] at hc; exact hc rfl
  · intro k hk
    ext n
    rw [coeff_zero]
    by_cases hn : n < K + J - 1 + k * (f.natDegree - 1)
    · have := congrFun hvker ⟨⟨k, hk⟩, ⟨n, hn⟩⟩
      exact this
    · exact coeff_eq_zero_of_natDegree_lt
        (lt_of_lt_of_le (degre_de_Q p f ℓ e J K (polyDe v 0) (polyDe v 1) k hf hJ hK hrs)
          (not_lt.mp hn))

/-- E11. -/
theorem un_signe : UnSigne := by
  intro p _ f ℓ J K e hp hd hℓ hℓp hJ hK h2K hcond
  have hd1 : 1 ≤ f.natDegree := by obtain ⟨m, hm⟩ := hd; omega
  obtain ⟨r, s, hrs, hex, hQ⟩ := existence p f ℓ e J K hd1 hJ hK hcond
  have hF := non_nul p f ℓ J K r s hp hd h2K hrs hex
  have hroots := racines_de_F p f ℓ J r s e hp hQ
  have hgain := gain_de_stepanov p (polyF p f ℓ J r s) hF
    (Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = e ∨ f.eval a = 0) ℓ hℓp
    (fun a ha => hroots a (Finset.mem_filter.mp ha).2)
  exact hgain.trans (degre_de_F p f ℓ J K r s hJ hK hrs)

/-- Le théorème. -/
theorem borne_de_stepanov : BorneDeStepanov := by
  intro p _ f ℓ hp hd hℓ hlt
  have hpp : p.Prime := Fact.out
  have hp1 : p % 2 = 1 := hpp.eq_two_or_odd.resolve_left hp
  have hd1 : f.natDegree % 2 = 1 := Nat.odd_iff.mp hd
  obtain ⟨J, K, hJ, hK, h2K, hcond, hbound⟩ := arithmetique p f.natDegree ℓ hp1 hd1 hℓ hlt
  have hℓp : ℓ ≤ p := by omega
  have hplus := un_signe p f ℓ J K 1 hp hd hℓ hℓp hJ hK h2K hcond
  have hmoins := un_signe p f ℓ J K (-1) hp hd hℓ hℓp hJ hK h2K hcond
  obtain ⟨c1, c2⟩ := comptage p f hp
  have hℓpos : (0 : ℝ) < ℓ := by exact_mod_cast hℓ
  have hTp : ((Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = 1 ∨ f.eval a = 0).card : ℝ)
      ≤ ((ℓ * f.natDegree + (K - 1) + (p / 2) * f.natDegree + p * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ) := by
    rw [le_div_iff₀ hℓpos]
    have := (Nat.cast_le (α := ℝ)).mpr hplus
    rw [Nat.cast_mul] at this
    linarith
  have hTm : ((Finset.univ.filter fun a : ZMod p => (f.eval a) ^ (p / 2) = -1 ∨ f.eval a = 0).card : ℝ)
      ≤ ((ℓ * f.natDegree + (K - 1) + (p / 2) * f.natDegree + p * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ) := by
    rw [le_div_iff₀ hℓpos]
    have := (Nat.cast_le (α := ℝ)).mpr hmoins
    rw [Nat.cast_mul] at this
    linarith
  have hN1 := congrArg (fun n : ℕ => (n : ℝ)) c1
  have hN2 := congrArg (fun n : ℕ => (n : ℝ)) c2
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat] at hN1 hN2
  have hZ : (0 : ℝ) ≤ ((Finset.univ.filter fun a : ZMod p => f.eval a = 0).card : ℝ) :=
    Nat.cast_nonneg _
  have hx1 : ((f.natDegree : ℝ) + 1) * (p : ℝ) / (ℓ : ℝ)
      = 2 * (((f.natDegree : ℝ) + 1) * (p : ℝ) / (2 * (ℓ : ℝ))) := by ring
  have hx2 : (f.natDegree : ℝ) * (ℓ : ℝ) * (p : ℝ) / ((p : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ))
      = 2 * ((f.natDegree : ℝ) * (ℓ : ℝ) * (p : ℝ) / (2 * ((p : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ)))) := by
    rw [← mul_div_assoc, mul_div_mul_left _ _ (two_ne_zero : (2 : ℝ) ≠ 0)]
  rw [abs_sub_le_iff]
  constructor <;> linarith

#print axioms regle_iteree
#print axioms derivee_de_F
#print axioms aux_points
#print axioms racines_de_F
#print axioms degre_de_la_suite
#print axioms degre_de_Q
#print axioms existence
#print axioms bloc_dominant
#print axioms non_nul
#print axioms degre_de_F
#print axioms un_signe
#print axioms arithmetique
#print axioms comptage
#print axioms borne_de_stepanov

end Dossier
