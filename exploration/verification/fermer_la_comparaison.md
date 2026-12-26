# Fermer la comparaison

Rapport écrit le 26 décembre 2026 en suivant `fermer_la_comparaison_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit. `Perte.lean`, `SommePremiers.lean`, `Perte3.lean` et la copie n'ont pas été touchés.

**En bref.**
- **Étape 1.** Les six énoncés S1 à S6 sont **démontrés, sans adaptation d'énoncé**. Cinq preuves ont été acceptées telles qu'écrites. Celle de S1 l'a été à la deuxième lecture : dans ce Mathlib, `x` est un argument explicite de `Real.pow_div_factorial_le_exp`.
- **Étape 2.** Les huit énoncés L0, T1, T2, T3, B1, B2, B3 et T4 sont **démontrés, sans adaptation d'énoncé et sans hypothèse**, à la deuxième lecture. La première lecture a refusé deux preuves, T3 et B1, pour des raisons de forme (section 4.2). **B2 passe avec la constante 160 000 telle quelle.** **T4 est démontré.** Le texte de `besoin` est celui de l'hypothèse `hy` de P1, à `rang` et `l` près.
- **Axiomes.** Tous les énoncés démontrés dépendent seulement de `propext`, `Classical.choice` et `Quot.sound`. Aucun des deux fichiers ne contient `sorry`, `axiom` ou `native_decide`. Les sorties finales de Lean n'ont ni erreur ni avertissement.
- **Étape 3.** Le dossier vérifié est inchangé. Les trois empreintes et la copie aussi.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/fermer_etape0.log`). La ligne `"rev"` est celle de Mathlib dans `lake-manifest.json` :
```
21:02:42
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 37.01 s
```
Empreintes, dans `<volume>/appoint/perte/`, toutes trois conformes au tableau des consignes :
```
b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c  Perte.lean
ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b  SommePremiers.lean
2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251  Perte3.lean
```
Lignes 1 à 6 de `Perte3.lean`, telles quelles :
```lean
import Main
import Mathlib

-- Partie 1 : le premier fichier, de `namespace SommePremiers` à `end SommePremiers`, recopié tel quel.
open Finset

```
Lignes 220 à 225 de `Perte3.lean`, telles quelles :
```lean

open Lift Nat Module Finset Real

namespace Perte

-- Partie 2 : lignes 198 à 246 de Perte.lean, recopiées sans y toucher.
```

- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers ont été écrits hors du conteneur. Toutes les lectures se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la lecture des sources de Mathlib et du cœur de Lean du volume pour vérifier le nom des lemmes, la lecture de `Perte.lean` et de `src/New/Selmer/DeterminantBound.lean` (la définition de `lambdaLoss`), la comparaison du texte de `besoin` à celui de `hy`, et la taille et le `diff -rq` de la copie.
- **Licence.** Le premier fichier n'importe que Mathlib et ne contient rien du dépôt `grh-lean`. Le second importe `Main`, recopie deux lemmes de `Perte.lean` et cite `lambdaLoss` : il dépend du dépôt `lsernau/grh-lean` (dossier `grh-compact`), sous licence **Apache 2.0** (`LICENSE`, `NOTICE`).

**Durées.** La lecture d'un fichier qui ne contient que `import Mathlib` (`<volume>/appoint/somme3/Vide.lean`) a pris **108,28 s**, à partir de 21:00:48, code 0. C'est sous les deux minutes de la règle 10 : j'ai continué. Les lectures :

| Lecture | Début | Durée | Code |
|---|---|---|---|
| `import Mathlib` seul | 21:00:48 | 108,28 s | 0 |
| étape 0 | 21:02:42 | 37,01 s | 0 |
| Minoration.lean, 1re lecture | 21:04:02 | 7,94 s | 1 |
| Minoration.lean, 2e lecture | 21:04:13 | 5,33 s | 0 |
| Perte4.lean, 1re lecture | 21:08:35 | 10,24 s | 1 |
| Perte4.lean, 2e lecture | 21:09:06 | 8,74 s | 0 |
| étape 3 | 21:09:28 | 5,23 s | 0 |

Toute la séance, de la première lecture au dernier contrôle, a tenu entre 21:00 et 21:10. La rédaction des preuves a eu lieu entre les lectures. Aucun énoncé n'a approché la limite de vingt minutes, ni T4 celle de quarante.

Dans les sorties recopiées, le chemin `/travail/...` vu du conteneur est écrit `<volume>/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : six énoncés d'arithmétique

### 2.1 Tableau

« Lectures » compte les lectures du premier fichier par Lean jusqu'à l'acceptation de l'énoncé. Le nombre de lignes de la preuve compte de la ligne `theorem` à la fin de la preuve.

| Énoncé | Théorème | Résultat | Lectures | Lignes de la preuve |
|---|---|---|---|---|
| S1 `StirlingBas` | `stirling_bas` | démontré | 2 | 13 |
| S2 `FactorielleHaut` | `factorielle_haut` | démontré | 1 | 7 |
| S3 `LogParValuations` | `log_par_valuations` | démontré | 1 | 6 |
| S4 `ValuationsSansPoids` | `valuations_sans_poids` | démontré | 1 | 27 |
| S5 `LogEntier` | `log_entier` | démontré | 1 | 11 |
| S6 `BorneDeC` | `borne_de_c` | démontré | 1 | 18 |

**Aucun énoncé adapté, aucun énoncé non démontré.**

**La seule correction, pour S1.** À la première lecture, Lean a refusé l'appel `Real.pow_div_factorial_le_exp hx.le n` (`fermer_min_essai1.log`) :
```
<volume>/appoint/perte/Minoration.lean:17:45: error: Application type mismatch: The argument
  LT.lt.le hx
has type
  0 ≤ ↑n
of sort `Prop` but is expected to have type
  ℝ
of sort `Type` in the application
  Real.pow_div_factorial_le_exp (LT.lt.le hx)
```
Dans ce Mathlib, `x` est explicite. J'ai écrit `Real.pow_div_factorial_le_exp (x := (n : ℝ)) hx.le n`, et le fichier a été accepté en entier à la deuxième lecture.

### 2.2 Lemmes d'appoint, noms de Mathlib

- **Lemmes d'appoint :** aucun dans le premier fichier.
- **Pas de `simp` nu**, comme le demande la règle 7. Le premier fichier n'a aucun `simp` ; les pas sont des `rw`, `exact`, `linarith` et `omega`.
- **S1.** `Real.pow_div_factorial_le_exp` existe, avec `x` explicite. La preuve multiplie par n!, prend le logarithme (`Real.log_le_log`, `Real.log_pow`, `Real.log_mul`, `Real.log_exp`), et traite n = 0 à part.
- **S2.** `Nat.factorial_le_pow`, tel que donné.
- **S3.** Mathlib a l'énoncé presque tel quel : `Real.log_nat_eq_sum_factorization` (log n = somme sur le support de `n.factorization` des t·log p). Je l'ai combiné avec `Finsupp.sum`, `Nat.support_factorization` et `Nat.factorization_def`. Je n'ai pas eu besoin de `Nat.factorization_prod_pow_eq_self` ni de `Real.log_prod`.
- **S4.** La preuve suit la démonstration en mots. Elle emploie `Finset.sum_filter_of_ne` pour ne garder que les p de T qui divisent N, `padicValNat.eq_zero_of_not_dvd`, `Nat.mem_primeFactors`, `Finset.sum_le_sum_of_subset_of_nonneg` et `le_div_iff₀`.
- **S5.** `Nat.pow_log_le_self`, tel que donné.
- **S6.** `Nat.div_mul_le_self`, tel que donné, puis `le_div_iff₀`.

## 3. Le premier fichier final, en entier

`<volume>/appoint/perte/Minoration.lean` : **127 lignes, 5363 octets**, sha256 `a426265d5ebe50ac64c8a103403d8693c9d02cf0a7deea2f6b16b0e060f8c84b`.

Il n'importe que Mathlib : sa seule ligne `import` est `import Mathlib`. Il ne cite aucun nom du dépôt `grh-lean` : lu avec `import Mathlib` seul, tout nom du dépôt y serait inconnu, et Lean l'a accepté. Je n'y ai rien recopié du dépôt.

```lean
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
```

Sortie de Lean sur le fichier entier (`<volume>/journaux/fermer_min_essai2.log`), sans erreur ni avertissement :
```
21:04:13
'Minoration.stirling_bas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Minoration.factorielle_haut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Minoration.log_par_valuations' depends on axioms: [propext, Classical.choice, Quot.sound]
'Minoration.valuations_sans_poids' depends on axioms: [propext, Classical.choice, Quot.sound]
'Minoration.log_entier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Minoration.borne_de_c' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 5.33 s
```

## 4. Étape 2 : huit énoncés sur `lambdaLoss`

### 4.1 Tableau

| Énoncé | Théorème | Résultat | Lectures | Lignes de la preuve |
|---|---|---|---|---|
| L0 `ValuationDuGrandProduit` | `valuation_du_grand_produit` | démontré | 1 | 4 |
| T1 `SommePermise` | `somme_permise` | démontré | 1 | 6 |
| T2 `PermisMinore` | `permis_minore` | démontré | 1 | 15 |
| T3 `PermisMajore` | `permis_majore` | démontré | 2 | 39 |
| B1 `PremierAuPlus2b` | `premier_au_plus_2b` | démontré | 2 | 16 |
| B2 `TermeDesDeuxPremiersCas` | `terme_des_deux_premiers_cas` | démontré | 2 (*) | 56 |
| B3 `UnTermeDuBesoin` | `un_terme_du_besoin` | démontré | 2 (*) | 33 |
| T4 `BesoinTotal` | `besoin_total` | démontré | 2 (*) | 85 |

(*) À la première lecture, B2, B3 et T4 n'avaient aucune erreur propre. Ils étaient marqués `sorryAx` parce qu'ils s'appuient sur B1 et, pour T4, sur T3. Leur preuve n'a pas changé à la seconde lecture, sauf B2 : retrait d'une hypothèse inutile de son lemme d'appoint, de deux arguments de `simp only` inutilisés, et remplacement de `if_pos` et `if_neg`, que ce Lean déclare périmés, par `ite_eq_left` et `ite_eq_right`, de même signature. Ces trois points n'étaient que des avertissements.

**Aucun énoncé adapté, aucune hypothèse ajoutée.** P3 (`somme_du_troisieme_cas`) est employé comme théorème, pas comme hypothèse.

### 4.2 Les deux preuves refusées à la première lecture

Sortie de la première lecture (`<volume>/journaux/fermer_p4_essai1.log`), jusqu'à la première ligne d'avertissement :
```
21:08:35
<volume>/appoint/perte/Perte4.lean:557:2: error: linarith failed to find a contradiction
h b : ℕ
hh : 1 ≤ h
hb : 9801 * h ^ 6 ≤ b
h36 : h ^ 3 ≤ h ^ 6
h30 : 30 * h ^ 3 ≤ b
hP : ∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k ≠ 0
hcard : #(Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3)) = 60 * h ^ 3
hPle : ∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k ≤ (2 * b) ^ (60 * h ^ 3)
hPr : ↑(∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≤ ↑(2 * b) ^ (60 * h ^ 3)
hP0 : 0 < ↑(∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k)
hlp : Real.log ↑(∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≤ ↑(60 * h ^ 3) * Real.log ↑(2 * b)
hL : 0 ≤ Real.log ↑(2 * b)
k1 :
  ↑(h ^ 3) * Real.log ↑(∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≤ ↑(h ^ 3) * (↑(60 * h ^ 3) * Real.log ↑(2 * b))
k2n : h ^ 3 * (60 * h ^ 3) ≤ b
k2 : ↑(h ^ 3) * ↑(60 * h ^ 3) ≤ ↑b
k3 : ↑(h ^ 3) * (60 * ↑(h ^ 3) * Real.log ↑(2 * b)) ≤ ↑b * Real.log ↑(2 * b)
s2 : Real.log ↑(2 * b)! ≤ 2 * ↑b * Real.log (2 * ↑b)
a✝ :
  3 * ↑b * Real.log (2 * ↑b) <
    Real.log ↑(2 * b)! + ↑(h ^ 3) * Real.log ↑(∏ k ∈ Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k)
⊢ False
failed
<volume>/appoint/perte/Perte4.lean:571:12: error: Ambiguous term
  Prime
Possible interpretations:
  _root_.Prime l : Prop
  
  Nat.Prime l : Prop
<volume>/appoint/perte/Perte4.lean:572:30: error: Tactic `rcases` failed: `x✝ : ?m.49` is not an inductive datatype
```
- **T3.** J'avais écrit `rw [Nat.cast_mul, Nat.cast_ofNat] at s2 k3` pour récrire `↑(2 * b)` en `2 * ↑b`. Dans `k3`, la réécriture a porté sur le premier produit trouvé, `↑(60 * h ^ 3)`, et non sur `↑(2 * b)`. J'ai posé l'égalité `e2 : ((2 * b : ℕ) : ℝ) = 2 * (b : ℝ)` et récrit par elle dans `s2`, `k1` et `k3`.
- **B1.** Avec `open Nat`, `Prime l` est ambigu entre `_root_.Prime` et `Nat.Prime`. J'ai écrit `_root_.Prime l`. L'erreur sur `rcases` qui suit en découlait.

### 4.3 Lemmes d'appoint ajoutés au second fichier

Tous trois sont démontrés. Ils ne sont pas parmi les énoncés demandés et n'ont pas de `#print axioms` à eux, mais les `#print axioms` des énoncés qui les emploient les couvrent.
```lean
/-- Appoint : le grand produit n'est pas nul. -/
theorem grandProduit_ne_zero (h b : ℕ) : grandProduit h b ≠ 0 := by
```
```lean
/-- Appoint : le logarithme du grand produit, séparé en deux. -/
theorem log_grandProduit (h b : ℕ) : Real.log (grandProduit h b)
    = Real.log ((2 * b).factorial) + ((h ^ 3 : ℕ) : ℝ)
      * Real.log ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ) := by
```
```lean
/-- Appoint : la forme commune des deux premiers cas. -/
theorem borne_produit (c rang Q X K v l : ℕ) (L : ℝ) (hQ : 1 ≤ Q)
    (hX : (X : ℝ) ≤ 2 * (v : ℝ) / Q) (hY : ((K : ℝ) + 1) * Real.log l ≤ 2 * L) :
    ((c * (rang * (X * (K + 1))) : ℕ) : ℝ) * Real.log l ≤ 4 * c * ((rang : ℝ) / Q) * L * v := by
```
- `grandProduit_ne_zero` : le grand produit n'est pas nul, comme `hne` dans `quotient_le_lambdaLoss`. Il sert à T1, B1 et T4.
- `log_grandProduit` : le logarithme du grand produit, séparé en log (2b)! + h³·log du produit de la fenêtre. Il sert à T2 et T3.
- `borne_produit` : la forme commune des deux premiers cas de B2, c·rang·⌊2v/Q⌋·(K + 1)·log l ≤ 4·c·(rang/Q)·L·v. Elle est appliquée avec c = 2·10⁴, qui donne 80 000, et c = 4·10⁴, qui donne exactement 160 000.

**Noms de Mathlib qui n'étaient pas ceux donnés :**
- `Prime.dvd_finset_prod_iff` existe encore, mais comme alias périmé de `Prime.dvd_finsetProd_iff` : j'ai employé ce dernier.
- `if_pos` et `if_neg` sont périmés au profit de `ite_eq_left` et `ite_eq_right`.
- Les autres noms donnés existent tels quels : `Nat.Prime.dvd_factorial`, `Real.log_two_gt_d9`, `Finset.sum_filter`, `Nat.cast_div_le`.

**Autres noms employés :**
- Mathlib : `Nat.card_Ioc`, `Finset.prod_le_pow_card`, `Nat.prime_iff`, `Prime.dvd_mul`, `Prime.dvd_of_dvd_pow`, `padicValNat.eq_zero_of_not_dvd`, `div_le_iff₀`, `Real.log_two_lt_d9`.
- Cœur de Lean : `Nat.le_div_iff_mul_le`.

**Le texte de `besoin`.** C'est celui de l'hypothèse `hy` de P1 dans `Perte.lean` (lignes 81 à 86), à deux remplacements près : `finrank O L` devient `rang` et `ℓ` devient `l`. Je l'ai vérifié par programme, mot pour mot, aux blancs près (`comparaison_besoin_hy.txt`) :
```
hy (Perte.lean, lignes 81 à 86, finrank O L -> rang, ℓ -> l) :
if l ≤ Q then 2 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b l then
    4 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b l then
    11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1))
  else 0

besoin :
  if l ≤ Q then 2 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b l then
    4 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b l then
    11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1))
  else 0

mêmes mots, aux blancs près : True
```

**Les démonstrations** suivent celles des consignes. Les deux bornes de T4 :
- **Première somme.** 160 000·(rang/Q)·log(2b)·Σv ≤ 160 000·(rang/Q)·log(2b)·3b·log(2b)/log 2, qui vaut (480 000/log 2)·(rang/Q)·b·log(2b)². Elle est au plus 700 000·(rang/Q)·b·log(2b)², car log 2 > 0,69.
- **Seconde somme.** Par `Finset.sum_filter`, elle se ramène aux l de T du troisième cas. La part en μ est bornée par `somme_du_troisieme_cas`. Pour la part en rang : `SommePremiers.logs_jusqu_a` avec C = 2b/(h/5), puis S6, puis 11·12,5·log 4 ≤ 137,5·1,4 = 192,5 ≤ 200.

### 4.4 La partie neuve du second fichier, en entier

`<volume>/appoint/perte/Perte4.lean` : **812 lignes, 38084 octets**, sha256 `170a88b828ac938fdd8f26a5dddc60d85c8b8195c37accbd2861573f0a8db5ee`. Il importe `Main` et `Mathlib`.

**D'où viennent les lignes :**
- Lignes 1 à 219 : les lignes 1 à 219 de `Perte3.lean`, identiques (imports, `open Finset`, le bloc `SommePremiers`).
- Lignes 220 à 221 : une ligne vide et un commentaire.
- **Lignes 222 à 337 : le premier fichier, de `namespace Minoration` à `end Minoration`** (ses lignes 5 à 120). La copie est identique, vérifiée par `diff`.
- Lignes 338 à 437 : les lignes 220 à 319 de `Perte3.lean`, identiques (la dernière est une ligne vide). On y trouve `open Lift Nat Module Finset Real`, `namespace Perte`, les deux lemmes d'appoint du 24 décembre (lignes 198 à 246 de `Perte.lean`), l'énoncé P3 et sa preuve.
- **Lignes 438 à 799 : la partie neuve.**
- Lignes 800 à 812 : les trois `#print axioms` de `Perte3.lean`, les huit nouveaux et `end Perte`.

Ci-dessous, tout ce qui suit la preuve de `somme_du_troisieme_cas`, jusqu'à la fin du fichier :

```lean
-- Partie neuve : fermer la comparaison.

/-- Le grand produit dont `lambdaLoss` prend les valuations. -/
def grandProduit (h b : ℕ) : ℕ :=
  (2 * b).factorial * (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3

/-- Le besoin du lemme récrit cas par cas : c'est l'hypothèse `hy` de
`defaut_cristallin_cas_par_cas`, où `rang` remplace `finrank O L` et `l` remplace `ℓ`. -/
def besoin (Q h μ rang W b l : ℕ) : ℕ :=
  if l ≤ Q then 2 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b l then
    4 * 10 ^ 4 * (rang * (2 * lambdaLoss h b l / Q * (l.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b l then
    11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1))
  else 0

/-- Appoint : le grand produit n'est pas nul. -/
theorem grandProduit_ne_zero (h b : ℕ) : grandProduit h b ≠ 0 := by
  unfold grandProduit
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by
      rw [Finset.mem_Ioc] at hk
      omega
  exact mul_ne_zero (Nat.factorial_ne_zero _) (pow_ne_zero _ hP)

/-- L0. `lambdaLoss` est la valuation du grand produit. -/
def ValuationDuGrandProduit : Prop :=
  ∀ h b l : ℕ, lambdaLoss h b l = padicValNat l (grandProduit h b)

theorem valuation_du_grand_produit : ValuationDuGrandProduit := by
  intro h b l
  rw [lambdaLoss.eq_1]
  rfl

/-- T1. La perte permise, additionnée sur les nombres premiers : le logarithme du grand produit. -/
def SommePermise : Prop :=
  ∀ h b : ℕ, (∑ l ∈ (grandProduit h b).primeFactors, (lambdaLoss h b l : ℝ) * Real.log l)
    = Real.log (grandProduit h b)

theorem somme_permise : SommePermise := by
  intro h b
  rw [← Minoration.log_par_valuations _ (grandProduit_ne_zero h b)]
  apply Finset.sum_congr rfl
  intro l _
  rw [valuation_du_grand_produit h b l]

/-- Appoint : le logarithme du grand produit, séparé en deux. -/
theorem log_grandProduit (h b : ℕ) : Real.log (grandProduit h b)
    = Real.log ((2 * b).factorial) + ((h ^ 3 : ℕ) : ℝ)
      * Real.log ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ) := by
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by
      rw [Finset.mem_Ioc] at hk
      omega
  unfold grandProduit
  rw [Nat.cast_mul, Nat.cast_pow,
    Real.log_mul (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero _))
      (pow_ne_zero _ (Nat.cast_ne_zero.mpr hP)), Real.log_pow]

/-- T2. Ce logarithme vaut au moins 2b·log(2b) − 2b. -/
def PermisMinore : Prop :=
  ∀ h b : ℕ, 2 * (b : ℝ) * Real.log (2 * b) - 2 * b ≤ Real.log (grandProduit h b)

theorem permis_minore : PermisMinore := by
  intro h b
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by
      rw [Finset.mem_Ioc] at hk
      omega
  have hP1 : (1 : ℝ) ≤ ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ) := by
    exact_mod_cast Nat.one_le_iff_ne_zero.mpr hP
  have h0 : 0 ≤ ((h ^ 3 : ℕ) : ℝ)
      * Real.log ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ) :=
    mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg hP1)
  have s1 := Minoration.stirling_bas (2 * b)
  rw [Nat.cast_mul, Nat.cast_ofNat] at s1
  rw [log_grandProduit h b]
  linarith

/-- T3. Et au plus 3b·log(2b). -/
def PermisMajore : Prop :=
  ∀ h b : ℕ, 1 ≤ h → 9801 * h ^ 6 ≤ b → Real.log (grandProduit h b) ≤ 3 * b * Real.log (2 * b)

theorem permis_majore : PermisMajore := by
  intro h b hh hb
  have h36 : h ^ 3 ≤ h ^ 6 := Nat.pow_le_pow_right (by omega) (by norm_num)
  have h30 : 30 * h ^ 3 ≤ b := by omega
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by
      rw [Finset.mem_Ioc] at hk
      omega
  have hcard : (Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3)).card = 60 * h ^ 3 := by
    rw [Nat.card_Ioc]
    omega
  have hPle : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≤ (2 * b) ^ (60 * h ^ 3) := by
    rw [← hcard]
    apply Finset.prod_le_pow_card
    intro x hx
    rw [Finset.mem_Ioc] at hx
    omega
  have hPr : ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ)
      ≤ ((2 * b : ℕ) : ℝ) ^ (60 * h ^ 3) := by exact_mod_cast hPle
  have hP0 : (0 : ℝ) < ((∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k : ℕ) : ℝ) :=
    Nat.cast_pos.mpr (Nat.pos_of_ne_zero hP)
  have hlp := Real.log_le_log hP0 hPr
  rw [Real.log_pow] at hlp
  have hL : 0 ≤ Real.log ((2 * b : ℕ) : ℝ) := Real.log_natCast_nonneg _
  have k1 := mul_le_mul_of_nonneg_left hlp (Nat.cast_nonneg (α := ℝ) (h ^ 3))
  have k2n : h ^ 3 * (60 * h ^ 3) ≤ b := by
    have : h ^ 3 * (60 * h ^ 3) = 60 * h ^ 6 := by ring
    omega
  have k2 : ((h ^ 3 : ℕ) : ℝ) * ((60 * h ^ 3 : ℕ) : ℝ) ≤ (b : ℝ) := by exact_mod_cast k2n
  have k3 : ((h ^ 3 : ℕ) : ℝ) * (((60 * h ^ 3 : ℕ) : ℝ) * Real.log ((2 * b : ℕ) : ℝ))
      ≤ (b : ℝ) * Real.log ((2 * b : ℕ) : ℝ) := by
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right k2 hL
  have s2 := Minoration.factorielle_haut (2 * b)
  have e2 : ((2 * b : ℕ) : ℝ) = 2 * (b : ℝ) := by
    rw [Nat.cast_mul, Nat.cast_ofNat]
  rw [e2] at s2 k1 k3
  rw [log_grandProduit h b]
  linarith

/-- B1. Un nombre premier de valuation non nulle vaut au plus 2b. -/
def PremierAuPlus2b : Prop :=
  ∀ h b l : ℕ, l.Prime → 30 * h ^ 3 ≤ b → 0 < lambdaLoss h b l → l ≤ 2 * b

theorem premier_au_plus_2b : PremierAuPlus2b := by
  intro h b l hl h30 hv
  rw [valuation_du_grand_produit h b l] at hv
  have hd : l ∣ grandProduit h b := by
    by_contra hnd
    rw [padicValNat.eq_zero_of_not_dvd hnd] at hv
    exact absurd hv (lt_irrefl 0)
  unfold grandProduit at hd
  have pp : _root_.Prime l := Nat.prime_iff.mp hl
  rcases pp.dvd_mul.1 hd with h1 | h2
  · exact (Nat.Prime.dvd_factorial hl).1 h1
  · have h3 := pp.dvd_of_dvd_pow h2
    obtain ⟨k, hk, hlk⟩ := (pp.dvd_finsetProd_iff _).1 h3
    rw [Finset.mem_Ioc] at hk
    have hkl : l ≤ k := Nat.le_of_dvd (by omega) hlk
    omega

/-- Appoint : la forme commune des deux premiers cas. -/
theorem borne_produit (c rang Q X K v l : ℕ) (L : ℝ) (hQ : 1 ≤ Q)
    (hX : (X : ℝ) ≤ 2 * (v : ℝ) / Q) (hY : ((K : ℝ) + 1) * Real.log l ≤ 2 * L) :
    ((c * (rang * (X * (K + 1))) : ℕ) : ℝ) * Real.log l ≤ 4 * c * ((rang : ℝ) / Q) * L * v := by
  have hlog : 0 ≤ Real.log (l : ℝ) := Real.log_natCast_nonneg l
  have e : ((c * (rang * (X * (K + 1))) : ℕ) : ℝ) * Real.log l
      = ((c : ℝ) * rang) * X * (((K : ℝ) + 1) * Real.log l) := by
    push_cast
    ring
  rw [e]
  have h1 : ((c : ℝ) * rang) * X ≤ ((c : ℝ) * rang) * (2 * (v : ℝ) / Q) :=
    mul_le_mul_of_nonneg_left hX (by positivity)
  have h2 : 0 ≤ ((K : ℝ) + 1) * Real.log l := mul_nonneg (by positivity) hlog
  have h3 : 0 ≤ ((c : ℝ) * rang) * (2 * (v : ℝ) / Q) := by positivity
  calc ((c : ℝ) * rang) * X * (((K : ℝ) + 1) * Real.log l)
      ≤ ((c : ℝ) * rang) * (2 * (v : ℝ) / Q) * (2 * L) := mul_le_mul h1 hY h2 h3
    _ = 4 * c * ((rang : ℝ) / Q) * L * v := by ring

/-- B2. Un terme des deux premiers cas. -/
def TermeDesDeuxPremiersCas : Prop :=
  ∀ (Q h μ rang W b l : ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b → 1 ≤ Q → l.Prime →
    (l ≤ Q ∨ h ^ 3 ≤ lambdaLoss h b l) →
    (besoin Q h μ rang W b l : ℝ) * Real.log l
      ≤ 160000 * ((rang : ℝ) / Q) * Real.log (2 * b) * lambdaLoss h b l

theorem terme_des_deux_premiers_cas : TermeDesDeuxPremiersCas := by
  intro Q h μ rang W b l hh hb hQ hl hcas
  have h36 : h ^ 3 ≤ h ^ 6 := Nat.pow_le_pow_right (by omega) (by norm_num)
  have h31 : 1 ≤ h ^ 3 := Nat.one_le_pow _ _ (by omega)
  have h30 : 30 * h ^ 3 ≤ b := by omega
  have h3b : h ^ 3 ≤ 2 * b := by omega
  have hb1 : 1 ≤ b := by omega
  have hL0 : 0 ≤ Real.log (2 * (b : ℝ)) := by
    apply Real.log_nonneg
    have : (1 : ℝ) ≤ b := by exact_mod_cast hb1
    linarith
  unfold besoin
  rcases Nat.eq_zero_or_pos (lambdaLoss h b l) with hv0 | hvpos
  · have hlQ : l ≤ Q := by
      rcases hcas with h1 | h1
      · exact h1
      · omega
    rw [ite_eq_left hlQ, hv0]
    simp only [Nat.zero_div, Nat.cast_zero, zero_mul, mul_zero, le_refl]
  · have hl2b := premier_au_plus_2b h b l hl h30 hvpos
    have hl2 : 2 ≤ l := hl.two_le
    have hlogl : Real.log l ≤ Real.log (2 * (b : ℝ)) :=
      Real.log_le_log (Nat.cast_pos.mpr hl.pos) (by exact_mod_cast hl2b)
    have hX : ((2 * lambdaLoss h b l / Q : ℕ) : ℝ) ≤ 2 * (lambdaLoss h b l : ℝ) / Q := by
      have := Nat.cast_div_le (α := ℝ) (m := 2 * lambdaLoss h b l) (n := Q)
      rw [Nat.cast_mul, Nat.cast_ofNat] at this
      exact this
    have hZ : 0 ≤ ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * (lambdaLoss h b l : ℝ) :=
      mul_nonneg (mul_nonneg (by positivity) hL0) (Nat.cast_nonneg _)
    by_cases hlQ : l ≤ Q
    · rw [ite_eq_left hlQ]
      have hY : (((Nat.log l (h ^ 3) : ℕ) : ℝ) + 1) * Real.log l ≤ 2 * Real.log (2 * (b : ℝ)) := by
        have s5 := Minoration.log_entier l (h ^ 3) hl2 h31
        have hH : Real.log ((h ^ 3 : ℕ) : ℝ) ≤ Real.log (2 * (b : ℝ)) :=
          Real.log_le_log (Nat.cast_pos.mpr (by omega)) (by exact_mod_cast h3b)
        rw [Nat.cast_add, Nat.cast_one] at s5
        linarith
      have hb2 := borne_produit (2 * 10 ^ 4) rang Q (2 * lambdaLoss h b l / Q) (Nat.log l (h ^ 3))
        (lambdaLoss h b l) l (Real.log (2 * (b : ℝ))) hQ hX hY
      have hc : ((2 * 10 ^ 4 : ℕ) : ℝ) = 20000 := by norm_num
      rw [hc] at hb2
      linarith
    · have h2 : h ^ 3 ≤ lambdaLoss h b l := by
        rcases hcas with h1 | h1
        · exact absurd h1 hlQ
        · exact h1
      rw [ite_eq_right hlQ, ite_eq_left h2]
      have hY : (((Nat.log l (2 * b) : ℕ) : ℝ) + 1) * Real.log l ≤ 2 * Real.log (2 * (b : ℝ)) := by
        have s5 := Minoration.log_entier l (2 * b) hl2 (by omega)
        rw [Nat.cast_add, Nat.cast_one, Nat.cast_mul, Nat.cast_ofNat] at s5
        linarith
      have hb2 := borne_produit (4 * 10 ^ 4) rang Q (2 * lambdaLoss h b l / Q) (Nat.log l (2 * b))
        (lambdaLoss h b l) l (Real.log (2 * (b : ℝ))) hQ hX hY
      have hc : ((4 * 10 ^ 4 : ℕ) : ℝ) = 40000 := by norm_num
      rw [hc] at hb2
      linarith

/-- B3. Un terme quelconque : la part des deux premiers cas, plus celle du troisième. -/
def UnTermeDuBesoin : Prop :=
  ∀ (Q h μ rang W b l : ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b → 1 ≤ Q → l.Prime →
    (besoin Q h μ rang W b l : ℝ) * Real.log l
      ≤ 160000 * ((rang : ℝ) / Q) * Real.log (2 * b) * lambdaLoss h b l
        + (if h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3 then
            ((11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1)) : ℕ) : ℝ) * Real.log l
          else 0)

theorem un_terme_du_besoin : UnTermeDuBesoin := by
  intro Q h μ rang W b l hh hb hQ hl
  have hB2 := terme_des_deux_premiers_cas Q h μ rang W b l hh hb hQ hl
  have hlog : 0 ≤ Real.log (l : ℝ) := Real.log_natCast_nonneg l
  have hb1 : 1 ≤ b := by
    have : 1 ≤ h ^ 6 := Nat.one_le_pow _ _ (by omega)
    omega
  have hL0 : 0 ≤ Real.log (2 * (b : ℝ)) := by
    apply Real.log_nonneg
    have : (1 : ℝ) ≤ b := by exact_mod_cast hb1
    linarith
  have hA : 0 ≤ 160000 * ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * (lambdaLoss h b l : ℝ) :=
    mul_nonneg (mul_nonneg (by positivity) hL0) (Nat.cast_nonneg _)
  have hT0 : 0 ≤ (if h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3 then
      ((11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1)) : ℕ) : ℝ) * Real.log l else 0) := by
    split_ifs
    · exact mul_nonneg (Nat.cast_nonneg _) hlog
    · exact le_refl 0
  by_cases h1 : l ≤ Q
  · have := hB2 (Or.inl h1)
    linarith
  by_cases h2 : h ^ 3 ≤ lambdaLoss h b l
  · have := hB2 (Or.inr h2)
    linarith
  by_cases h3 : h / 5 ≤ lambdaLoss h b l
  · have hc : h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3 := ⟨h3, Nat.lt_of_not_le h2⟩
    unfold besoin
    rw [ite_eq_right h1, ite_eq_right h2, ite_eq_left h3, ite_eq_left hc]
    linarith
  · have hc : ¬ (h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3) := fun hc => h3 hc.1
    unfold besoin
    rw [ite_eq_right h1, ite_eq_right h2, ite_eq_right h3, ite_eq_right hc, Nat.cast_zero, zero_mul, add_zero]
    exact hA

/-- T4. Le besoin entier, additionné sur un ensemble fini de nombres premiers. -/
def BesoinTotal : Prop :=
  ∀ (Q h μ rang W b : ℕ) (T : Finset ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b → 1 ≤ Q → (∀ l ∈ T, l.Prime) →
    ∑ l ∈ T, (besoin Q h μ rang W b l : ℝ) * Real.log l
      ≤ 1100 * μ * b * Real.log h + 200 * rang * (W + 1) * ((b : ℝ) / h)
        + 700000 * ((rang : ℝ) / Q) * b * Real.log (2 * b) ^ 2

theorem besoin_total : BesoinTotal := by
  intro Q h μ rang W b T hh hb hQ hT
  have hb1 : 1 ≤ b := by
    have : 1 ≤ h ^ 6 := Nat.one_le_pow _ _ (by omega)
    omega
  have hL0 : 0 ≤ Real.log (2 * (b : ℝ)) := by
    apply Real.log_nonneg
    have : (1 : ℝ) ≤ b := by exact_mod_cast hb1
    linarith
  have hl2 : 0.69 < Real.log 2 := lt_trans (by norm_num) Real.log_two_gt_d9
  have l4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
  have hl4 : Real.log 4 < 1.4 := by
    have := Real.log_two_lt_d9
    linarith
  have hl40 : 0 ≤ Real.log 4 := by linarith
  -- Chaque terme par B3, puis la somme en deux.
  have step1 := Finset.sum_le_sum (fun l hl => un_terme_du_besoin Q h μ rang W b l hh hb hQ (hT l hl))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at step1
  -- Première somme : les valuations.
  have sv : ∑ l ∈ T, (lambdaLoss h b l : ℝ) ≤ 3 * b * Real.log (2 * b) / Real.log 2 := by
    have e : ∑ l ∈ T, (lambdaLoss h b l : ℝ) = ∑ l ∈ T, (padicValNat l (grandProduit h b) : ℝ) :=
      Finset.sum_congr rfl (fun l _ => by rw [valuation_du_grand_produit h b l])
    rw [e]
    calc ∑ l ∈ T, (padicValNat l (grandProduit h b) : ℝ)
        ≤ Real.log (grandProduit h b) / Real.log 2 :=
          Minoration.valuations_sans_poids _ T (grandProduit_ne_zero h b) hT
      _ ≤ 3 * b * Real.log (2 * b) / Real.log 2 :=
          div_le_div_of_nonneg_right (permis_majore h b (by omega) hb) (by linarith)
  have pA : 160000 * ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * ∑ l ∈ T, (lambdaLoss h b l : ℝ)
      ≤ 160000 * ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * (3 * b * Real.log (2 * b) / Real.log 2) :=
    mul_le_mul_of_nonneg_left sv (mul_nonneg (by positivity) hL0)
  have hA : 160000 * ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * (3 * b * Real.log (2 * b) / Real.log 2)
      ≤ 700000 * ((rang : ℝ) / Q) * b * Real.log (2 * b) ^ 2 := by
    have hK : 0 ≤ ((rang : ℝ) / Q) * b * Real.log (2 * (b : ℝ)) ^ 2 := by positivity
    rw [show 160000 * ((rang : ℝ) / Q) * Real.log (2 * (b : ℝ)) * (3 * b * Real.log (2 * b) / Real.log 2)
        = (480000 / Real.log 2) * (((rang : ℝ) / Q) * b * Real.log (2 * (b : ℝ)) ^ 2) by ring,
      show 700000 * ((rang : ℝ) / Q) * b * Real.log (2 * (b : ℝ)) ^ 2
        = 700000 * (((rang : ℝ) / Q) * b * Real.log (2 * (b : ℝ)) ^ 2) by ring]
    apply mul_le_mul_of_nonneg_right _ hK
    rw [div_le_iff₀ (by linarith)]
    linarith
  -- Seconde somme : le troisième cas.
  rw [← Finset.sum_filter] at step1
  have e3 : ∀ l, ((11 * (μ * (2 * lambdaLoss h b l + 3) + rang * (W + 1)) : ℕ) : ℝ) * Real.log l
      = 11 * μ * (((2 * lambdaLoss h b l + 3 : ℕ) : ℝ) * Real.log l)
        + 11 * rang * ((W : ℝ) + 1) * Real.log l := by
    intro l
    push_cast
    ring
  rw [Finset.sum_congr rfl (fun l _ => e3 l), Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum] at step1
  have hT3 : ∀ l ∈ T.filter (fun l => h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3),
      l.Prime ∧ h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3 := by
    intro l hl
    rw [Finset.mem_filter] at hl
    exact ⟨hT l hl.1, hl.2.1, hl.2.2⟩
  have hmu := somme_du_troisieme_cas h b _ hh hb hT3
  have hq0 : 0 < h / 5 := by omega
  have hC : ∀ l ∈ T.filter (fun l => h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3),
      l.Prime ∧ l ≤ 2 * b / (h / 5) := by
    intro l hl
    obtain ⟨hp, h1, h2⟩ := hT3 l hl
    have heq : lambdaLoss h b l = 2 * b / l :=
      le_antisymm (lambdaLoss_le_quotient h b l hp (by omega) hb h2) (quotient_le_lambdaLoss h b l hp)
    rw [heq, Nat.le_div_iff_mul_le hp.pos] at h1
    refine ⟨hp, ?_⟩
    rw [Nat.le_div_iff_mul_le hq0, Nat.mul_comm]
    exact h1
  have hlogs := SommePremiers.logs_jusqu_a _ _ hC
  have hS6 := mul_le_mul_of_nonneg_right (Minoration.borne_de_c h b hh) hl40
  have hRW : 0 ≤ 11 * (rang : ℝ) * ((W : ℝ) + 1) := by positivity
  have p2 := mul_le_mul_of_nonneg_left (hlogs.trans hS6) hRW
  have q2 : 11 * (rang : ℝ) * ((W : ℝ) + 1) * (12.5 * b / h * Real.log 4)
      ≤ 200 * rang * ((W : ℝ) + 1) * ((b : ℝ) / h) := by
    have hM : 0 ≤ (rang : ℝ) * ((W : ℝ) + 1) * ((b : ℝ) / h) := by positivity
    rw [show 11 * (rang : ℝ) * ((W : ℝ) + 1) * (12.5 * b / h * Real.log 4)
        = (137.5 * Real.log 4) * ((rang : ℝ) * ((W : ℝ) + 1) * ((b : ℝ) / h)) by ring,
      show 200 * (rang : ℝ) * ((W : ℝ) + 1) * ((b : ℝ) / h)
        = 200 * ((rang : ℝ) * ((W : ℝ) + 1) * ((b : ℝ) / h)) by ring]
    apply mul_le_mul_of_nonneg_right _ hM
    linarith
  have p1 := mul_le_mul_of_nonneg_left hmu (by positivity : (0 : ℝ) ≤ 11 * μ)
  linarith

#print axioms quotient_le_lambdaLoss
#print axioms lambdaLoss_le_quotient
#print axioms somme_du_troisieme_cas
#print axioms valuation_du_grand_produit
#print axioms somme_permise
#print axioms permis_minore
#print axioms permis_majore
#print axioms premier_au_plus_2b
#print axioms terme_des_deux_premiers_cas
#print axioms un_terme_du_besoin
#print axioms besoin_total

end Perte
```

Sortie de Lean sur le fichier entier (`<volume>/journaux/fermer_p4_essai2.log`), sans erreur ni avertissement :
```
21:09:06
'Perte.quotient_le_lambdaLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.lambdaLoss_le_quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_du_troisieme_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.valuation_du_grand_produit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_permise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.permis_minore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.permis_majore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.premier_au_plus_2b' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.terme_des_deux_premiers_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.un_terme_du_besoin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.besoin_total' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 8.74 s
```

## 5. Étape 3

Dans le dossier vérifié (`<volume>/journaux/fermer_etape3.log`) :
```
21:09:28
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 5.23 s
```
Les trois empreintes, après la séance, sont identiques à celles de l'étape 0 :
```
b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c  Perte.lean
ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b  SommePremiers.lean
2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251  Perte3.lean
```
La copie `<volume>/essai_chaine/` : taille en octets, taille lisible, puis `diff -rq` de sa `src` avec celle du dossier vérifié. Seul `New/Data/Magnitudes.lean` diffère, comme attendu ; je n'ai rien changé.
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```

## 6. Programmes et fichiers d'appoint

- Dans `<volume>/appoint/perte/` (écrits hors du conteneur) : `Minoration.lean` et `Perte4.lean`, les deux fichiers finals. Les fichiers des séances précédentes y sont laissés tels quels.
- Dans `<volume>/appoint/somme3/` : `Vide.lean` (`import Mathlib` seul), le même que le 26 au matin, recopié à l'identique pour la mesure de la règle 10.
- Dans `<volume>/journaux/` : `fermer_vide.log`, `fermer_etape0.log`, `fermer_min_essai1.log`, `fermer_min_essai2.log`, `fermer_p4_essai1.log`, `fermer_p4_essai2.log` et `fermer_etape3.log`.
- Dans `<travail>/fermer/` :
  - `run.sh` copie un fichier dans le volume et le fait lire par `lake env lean`, via `verifie_ro.sh`.
  - `partie_neuve.lean` contient la partie neuve, insérée dans `Perte4.lean` par un petit programme Python.
  - `Minoration_essai1.lean`, `Perte4_essai1.lean` et `partie_neuve_essai1.lean` sont les premiers essais.
  - `empreintes_avant.txt`, `empreintes_apres.txt`, `lignes_perte3.txt`, `comparaison_besoin_hy.txt` et `sortie_etape3_copie.txt` gardent les contrôles.
  - `ecrire_rapport.py` écrit ce rapport à partir des fichiers et des journaux.

## 7. Ce qui n'a pas été fait, les écarts, les surprises

- **Rien n'est resté non démontré.** Aucun énoncé n'a été adapté et aucune constante n'a manqué. B2 passe avec 160 000 exactement, comme prévu, sans marge dans le deuxième cas.
- **Trois lemmes d'appoint** ont été ajoutés dans le second fichier (section 4.3). Les consignes les permettaient pour le premier fichier, sans en parler pour le second.
- **Surprises de forme :**
  - `x` est explicite dans `Real.pow_div_factorial_le_exp` ;
  - `Prime` est ambigu sous `open Nat` ;
  - un `rw` a pris le premier produit venu ;
  - `if_pos` et `if_neg` sont périmés dans ce Lean.
- **Le second fichier.** Il emploie un `simp only` (cas v = 0 de B2), avec la liste de ses lemmes, et un `split_ifs` (B3). Aucun `simp` nu, dans aucun des deux fichiers.
- **Durées.** La machine était peu chargée : `import Mathlib` seul a pris 108 s, puis chaque lecture de 5 à 37 s.
- **Rien d'autre.** Le dépôt `Riemann_Other_Ways` n'a pas été touché, et rien n'a été supprimé.

Ce rapport dit si Lean accepte une minoration de la perte permise et une majoration du besoin entier du défaut cristallin. Il ne démontre rien sur ζ, il ne récrit pas la preuve de novembre, et il ne dit pas que sa chaîne pouvait être plus longue : deux autres comparaisons la tiennent au même endroit.
