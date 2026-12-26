# La somme du troisième cas

Rapport écrit le 26 décembre 2026 en suivant `la_somme_du_troisieme_cas_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit, `Perte.lean` et la copie n'ont pas été touchés.

**En bref.**
- **Étape 1.** Les dix énoncés (K1 à K6, M, N1, N2, R1) sont **démontrés, sans aucune adaptation d'énoncé**, et sans lemme d'appoint. Neuf preuves ont été acceptées telles qu'écrites à la première lecture. Celle de K3 l'a été aussi quand le fichier est lu seul ; une ligne en a été récrite pour qu'elle passe aussi dans le second fichier, où `Main` est chargé (section 2.2).
- **Étape 2.** **P3 (`somme_du_troisieme_cas`) est démontré sans hypothèse**, tel qu'il était donné, en suivant les quatre pas de la démonstration en mots.
- **Axiomes.** Tous les énoncés démontrés dépendent seulement de `propext`, `Classical.choice` et `Quot.sound` (`borne_du_haut` : `propext` et `Quot.sound` seulement). Aucun des deux fichiers ne contient `sorry`, `axiom` ou `native_decide`.
- **Étape 3.** Le dossier vérifié est inchangé. L'empreinte de `Perte.lean` et la copie sont inchangées.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/somme3_etape0.log`). La ligne `"rev"` est celle de Mathlib dans `lake-manifest.json` :
```
14:02:00
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 137.94 s
```
Empreinte de `<volume>/appoint/perte/Perte.lean` avant la séance : `b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c`, comme attendu.

- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers ont été écrits hors du conteneur. Toutes les lectures se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la lecture des sources de Mathlib et du cœur de Lean du volume pour vérifier le nom des lemmes, la lecture de `Perte.lean`, et la taille et le `diff -rq` de la copie.
- **Licence.** Le premier fichier n'importe que Mathlib et ne contient rien du dépôt `grh-lean`. Le second recopie deux lemmes de `Perte.lean` qui citent `lambdaLoss`, et il importe `Main` : il dépend du dépôt `lsernau/grh-lean` (dossier `grh-compact`), sous licence **Apache 2.0** (`LICENSE`, `NOTICE`).

**Durées.**
- **Fichier qui ne contient que `import Mathlib`** (`<volume>/appoint/somme3/Vide.lean`) : **701,25 s**, à partir de 11:45:37, code 0. C'est plus que les deux minutes de la règle 10. Je l'ai dit et je me suis arrêté. La mémoire disponible était alors de 2 à 4 Go, occupée surtout par un navigateur et un nœud Bitcoin. **L'utilisateur m'a répondu de continuer malgré la lenteur.**
- Ensuite, les lectures sont redevenues rapides : je n'ai pas cherché pourquoi. L'étape 0 a pris 137,94 s, à partir de 14:02:00. Les lectures suivantes ont pris de 8 à 24 s :

| Lecture | Début | Durée | Code |
|---|---|---|---|
| SommePremiers.lean, 1re lecture | 14:05:06 | 10,24 s | 0 |
| Perte3.lean, 1re lecture | 14:05:58 | 23,87 s | 1 |
| SommePremiers.lean, 2e lecture | 14:06:34 | 7,74 s | 0 |
| Perte3.lean, 2e lecture | 14:06:42 | 11,54 s | 0 |
| étape 3 | 14:07:53 | 8,34 s | 0 |

Dans les sorties recopiées, le chemin `/travail/...` vu du conteneur est écrit `<volume>/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : dix énoncés sur les nombres premiers

### 2.1 Tableau

Les dix preuves ont été écrites d'un seul tenant avant la première lecture, en un quart d'heure environ, recherche des noms dans Mathlib comprise. Le temps n'a pas été mesuré énoncé par énoncé. « Lectures » compte les lectures du premier fichier par Lean. Le nombre de lignes de la preuve compte de la ligne `theorem` à la fin de la preuve.

| Énoncé | Théorème | Résultat | Temps | Lectures | Lignes de la preuve |
|---|---|---|---|---|---|
| K1 `Tchebychev` | `tchebychev` | démontré | compris dans le quart d'heure | 1 | 5 |
| K2 `UnBloc` | `un_bloc` | démontré | compris dans le quart d'heure | 1 | 24 |
| K3 `DesBlocs` | `des_blocs` | démontré (une ligne de preuve récrite, énoncé inchangé) | compris dans le quart d'heure | 2 | 14 |
| K4 `InversesDansUnIntervalle` | `inverses_dans_un_intervalle` | démontré | compris dans le quart d'heure | 1 | 12 |
| K5 `LogsJusquA` | `logs_jusqu_a` | démontré | compris dans le quart d'heure | 1 | 12 |
| K6 `UnTerme` | `un_terme` | démontré | compris dans le quart d'heure | 1 | 10 |
| M `SommeSurUnIntervalle` | `somme_sur_un_intervalle` | démontré | compris dans le quart d'heure | 1 | 13 |
| N1 `DeuxBornes` | `deux_bornes` | démontré | compris dans le quart d'heure | 1 | 32 |
| N2 `BorneDuHaut` | `borne_du_haut` | démontré | compris dans le quart d'heure | 1 | 5 |
| R1 `CompteFinal` | `compte_final` | démontré | compris dans le quart d'heure | 1 | 26 |

**Aucun énoncé n'a été adapté**, et aucun n'a été trouvé faux. Aucune constante n'a été touchée. Il n'y a donc pas d'ancien et de nouveau texte à donner, et pas d'énoncé non démontré.

### 2.2 La seule correction : le cas k = 0 de K3

À la première lecture, le premier fichier seul est accepté en entier, code 0 (`somme3_essai1.log`). Mais recopié dans `Perte3.lean`, où `Main` est chargé, le cas `zero` de la récurrence de K3 échoue : là, `simp` ne simplifie plus `Ioc a a` (`somme3_p3_essai1.log`) :
```
14:05:58
<volume>/appoint/perte/Perte3.lean:56:9: error: unsolved goals
case zero
a : ℕ
ha : 1 ≤ a
⊢ ∑ x ∈ Ioc a a with Nat.Prime x, Real.log ↑x / ↑x ≤ 0
'Perte.quotient_le_lambdaLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.lambdaLoss_le_quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_du_troisieme_cas' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
code 1
duree 23.87 s
```
Le `sorryAx` de cette sortie est ce que Lean met à la place d'une preuve en erreur. Il n'est pas dans le fichier : c'est la marque de cette erreur, transmise par `des_blocs` jusqu'à P3. Je n'ai pas cherché quel lemme du dépôt change le comportement de `simp`. J'ai rendu le pas explicite dans le premier fichier, puis recopié de nouveau le bloc dans le second. Ligne d'avant :
```lean
  | zero => simp
```
Lignes d'après :
```lean
  | zero =>
    rw [pow_zero, one_mul, Finset.Ioc_self, Finset.filter_empty, Finset.sum_empty]
    simp
```
L'énoncé `DesBlocs` est inchangé. Les deux fichiers ont ensuite été acceptés tels quels (section 3 et section 4).

### 2.3 Lemmes d'appoint, noms de Mathlib

- **Lemmes d'appoint ajoutés :** aucun.
- **K1.** Je ne suis pas passé par `Nat.primorial_le_4_pow`. Mathlib a bien l'énoncé, comme vous le pensiez : `Chebyshev.theta_le_log4_mul_x` (θ x ≤ log 4 · x pour x ≥ 0). Je l'ai combiné avec `Chebyshev.theta_eq_sum_primesLE_log` (θ n = somme des log p sur `Nat.primesLE n`) et `Nat.primesLE_eq_filter_range` (`primesLE n = filter Nat.Prime (range (n + 1))`).
- **Noms donnés et trouvés tels quels :** `Nat.cast_div_le`, `Finset.sum_le_sum_of_subset_of_nonneg`, `Real.log_two_lt_d9`, `Real.exp_one_lt_d9`, `Nat.lt_pow_succ_log_self`, `Nat.pow_log_le_self`, `Real.log_pow`, `Real.log_le_log`, `Finset.sum_congr`.
- **Autres noms utilisés :**
  - Mathlib : `Finset.Ioc_union_Ioc_eq_Ioc`, `Finset.Ioc_disjoint_Ioc_of_le`, `Finset.disjoint_filter_filter`, `Finset.filter_union`, `Finset.sum_union`, `Real.log_natCast_nonneg`, `Real.le_log_iff_exp_le`, `div_le_div_of_nonneg_left`, `div_le_div_of_nonneg_right`.
  - Cœur de Lean : `Nat.div_mul_le_self`, `Nat.lt_mul_div_succ`, `Nat.le_div_iff_mul_le`, `Nat.div_lt_iff_lt_mul`, `Nat.mul_div_le`, `Nat.lt_of_mul_lt_mul_right`, `Nat.pow_le_pow_left`, `Nat.pow_le_pow_right`.
- **Démonstrations.** Elles suivent celles du tableau des consignes, à deux détails près :
  - **N1.** Je compare tout à 100·C·q : 100·C·q ≤ 200·b < 100·h³·(A + 1) ≤ 125·h³·A ≤ 128·h³·A ≤ 800·(2^(n+1))²·A·q, puis je simplifie par q.
  - **R1.** Les sommes sont majorées par `linarith`, après avoir posé les quatre produits utiles.

## 3. Le premier fichier final, en entier

`<volume>/appoint/perte/SommePremiers.lean` : **228 lignes, 9992 octets**, sha256 `ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b`.

Il n'importe que Mathlib : sa seule ligne `import` est `import Mathlib`. Il ne cite aucun nom du dépôt `grh-lean`, et Lean le confirme : lu avec `import Mathlib` seul, tout nom du dépôt y serait inconnu. Je n'y ai rien recopié du dépôt.

```lean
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
```

Sortie de Lean sur le fichier entier (`<volume>/journaux/somme3_essai2.log`), sans erreur ni avertissement :
```
14:06:34
'SommePremiers.tchebychev' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.un_bloc' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.des_blocs' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.inverses_dans_un_intervalle' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.logs_jusqu_a' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.un_terme' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.somme_sur_un_intervalle' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.deux_bornes' depends on axioms: [propext, Classical.choice, Quot.sound]
'SommePremiers.borne_du_haut' depends on axioms: [propext, Quot.sound]
'SommePremiers.compte_final' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 7.74 s
```

## 4. Étape 2 : P3

**Résultat : P3 est démontré, sans hypothèse.** Il dépend seulement des trois axiomes ordinaires. L'énoncé `SommeDuTroisiemeCas` est recopié tel qu'il était donné.

`<volume>/appoint/perte/Perte3.lean` : **324 lignes, 14798 octets**, sha256 `2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251`. Il importe `Main` et `Mathlib`.

**D'où viennent les lignes :**
- Lignes 1 à 6 : les deux `import`, un commentaire et `open Finset`, comme en tête du premier fichier.
- **Lignes 7 à 219 : le premier fichier, de `namespace SommePremiers` à `end SommePremiers`** (ses lignes 5 à 217). La copie est identique à l'octet, vérifiée par `diff`.
- Lignes 220 à 225 : `open Lift Nat Module Finset Real` (comme dans `Perte.lean`), `namespace Perte` et un commentaire.
- **Lignes 226 à 274 : les lignes 198 à 246 de `Perte.lean`, recopiées sans y toucher**, avec les lemmes `quotient_le_lambdaLoss` et `lambdaLoss_le_quotient`.
- **Lignes 275 à 324 : la partie neuve**, donnée en entier ci-dessous.

```lean
-- Partie 3 : P3.
/-- P3. Le besoin du troisième cas, additionné sur des nombres premiers : au plus 100·b·log h. -/
def SommeDuTroisiemeCas : Prop :=
  ∀ (h b : ℕ) (T : Finset ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b →
    (∀ l ∈ T, l.Prime ∧ h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3) →
    ∑ l ∈ T, ((2 * lambdaLoss h b l + 3 : ℕ) : ℝ) * Real.log l ≤ 100 * b * Real.log h

theorem somme_du_troisieme_cas : SommeDuTroisiemeCas := by
  intro h b T hh hb hT
  have hq0 : 0 < h / 5 := by omega
  have hh3 : 0 < h ^ 3 := by positivity
  -- Pas 1 : lambdaLoss h b l = 2b/l sur T.
  have heq : ∀ l ∈ T, lambdaLoss h b l = 2 * b / l := fun l hl =>
    le_antisymm (lambdaLoss_le_quotient h b l (hT l hl).1 (by omega) hb (hT l hl).2.2)
      (quotient_le_lambdaLoss h b l (hT l hl).1)
  have hs : ∑ l ∈ T, ((2 * lambdaLoss h b l + 3 : ℕ) : ℝ) * Real.log l
      = ∑ l ∈ T, ((2 * (2 * b / l) + 3 : ℕ) : ℝ) * Real.log l :=
    Finset.sum_congr rfl (fun l hl => by rw [heq l hl])
  rw [hs]
  -- Pas 2 : T est dans ]2b/h³, 2b/(h/5)].
  have hT' : ∀ l ∈ T, l.Prime ∧ 2 * b / h ^ 3 < l ∧ l ≤ 2 * b / (h / 5) := by
    intro l hl
    obtain ⟨hp, h1, h2⟩ := hT l hl
    rw [heq l hl] at h1 h2
    refine ⟨hp, ?_, ?_⟩
    · have h2' : 2 * b < h ^ 3 * l := (Nat.div_lt_iff_lt_mul hp.pos).1 h2
      rw [Nat.div_lt_iff_lt_mul hh3, Nat.mul_comm l]
      exact h2'
    · rw [Nat.le_div_iff_mul_le hp.pos] at h1
      rw [Nat.le_div_iff_mul_le hq0, Nat.mul_comm]
      exact h1
  -- Pas 3 : M, avec A = 2b/h³, C = 2b/(h/5), k = 2·log₂ h + 5.
  have hA : 1 ≤ 2 * b / h ^ 3 := by
    rw [Nat.le_div_iff_mul_le hh3]
    have : h ^ 3 ≤ h ^ 6 := Nat.pow_le_pow_right (by omega) (by norm_num)
    linarith
  have hn1 : h < 2 ^ (Nat.log 2 h + 1) := Nat.lt_pow_succ_log_self (by norm_num) h
  have hn0 : 2 ^ Nat.log 2 h ≤ h := Nat.pow_log_le_self 2 (by omega)
  have hC := SommePremiers.deux_bornes h b (Nat.log 2 h) hh hb hn1
  have hM := SommePremiers.somme_sur_un_intervalle b _ _ (2 * Nat.log 2 h + 5) T hA hC hT'
  -- Pas 4 : R1, avec N2.
  have hR := SommePremiers.compte_final h b (Nat.log 2 h) (2 * b / (h / 5)) hh hn0
    (SommePremiers.borne_du_haut h b hh)
  exact hM.trans hR

#print axioms quotient_le_lambdaLoss
#print axioms lambdaLoss_le_quotient
#print axioms somme_du_troisieme_cas

end Perte
```

La preuve suit les quatre pas de la démonstration en mots :
1. `heq` : `lambdaLoss h b l = 2 * b / l` par les deux lemmes d'appoint ; la somme est récrite par `Finset.sum_congr`.
2. `hT'` : les deux inégalités de T, par `Nat.div_lt_iff_lt_mul` et `Nat.le_div_iff_mul_le`.
3. M avec A = `2 * b / h ^ 3`, C = `2 * b / (h / 5)` et k = `2 * Nat.log 2 h + 5`. On a 1 ≤ A par b ≥ 9801·h⁶ et C ≤ 2^k·A par N1, avec n = `Nat.log 2 h` et `Nat.lt_pow_succ_log_self`.
4. R1, avec `Nat.pow_log_le_self` et N2.

Sortie de Lean sur le fichier entier (`<volume>/journaux/somme3_p3_essai2.log`), sans erreur ni avertissement :
```
14:06:42
'Perte.quotient_le_lambdaLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.lambdaLoss_le_quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_du_troisieme_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 11.54 s
```

## 5. Étape 3

Dans le dossier vérifié (`<volume>/journaux/somme3_etape3.log`) :
```
14:07:53
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 8.34 s
```
Empreinte de `Perte.lean` après la séance : `b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c`, inchangée.

La copie `<volume>/essai_chaine/` : taille en octets, taille lisible, puis `diff -rq` de sa `src` avec celle du dossier vérifié. Seul `New/Data/Magnitudes.lean` diffère, comme attendu ; je n'ai rien changé.
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```

## 6. Programmes et fichiers d'appoint

- Dans `<volume>/appoint/perte/` (écrits hors du conteneur) :
  - `SommePremiers.lean` et `Perte3.lean`, les deux fichiers finals.
  - `Perte.lean`, `Etape1_perte.lean`, `Etats.lean` et `Essai_P3.lean` sont ceux de la séance précédente, laissés tels quels.
- Dans `<volume>/appoint/somme3/` : `Vide.lean` (`import Mathlib` seul), pour la mesure de la règle 10.
- Dans `<volume>/journaux/` : `somme3_vide.log`, `somme3_etape0.log`, `somme3_essai1.log`, `somme3_essai2.log`, `somme3_p3_essai1.log`, `somme3_p3_essai2.log` et `somme3_etape3.log`.
- Dans `<travail>/somme3/` :
  - `run.sh` copie un fichier dans le volume, puis le fait lire par `lake env lean` par `verifie_ro.sh`, avec le journal.
  - `SommePremiers_essai1.lean` et `Perte3_essai1.lean` sont les premiers essais.
  - `empreinte_perte_avant.txt` et `sortie_etape3_copie.txt` gardent les contrôles.
  - `ecrire_rapport.py` écrit ce rapport à partir des fichiers et des journaux.

## 7. Ce qui n'a pas été fait, les écarts, les surprises

- **Règle 10.** La lecture de `import Mathlib` seul a pris 701 s. Je me suis arrêté et je l'ai dit. La suite a été faite sur la consigne de l'utilisateur de continuer. Ensuite, les lectures ont pris de 8 à 24 s, sans que je sache pourquoi : sans doute la mémoire s'est-elle libérée.
- **Un dossier de plus.** Le fichier de mesure `Vide.lean` est dans `<volume>/appoint/somme3/`, et non dans `appoint/perte/`, pour n'y laisser que les deux fichiers demandés et ceux de la séance précédente.
- **K3.** Seule surprise : un `simp` qui marchait avec Mathlib seul ne marche plus quand `Main` est chargé (section 2.2). Je n'en ai pas cherché la cause.
- **Constantes.** Elles avaient de la marge. R1 donne 90,1·b·log h au plus, pour 100 dans l'énoncé.
- **`theorem`.** Tous les énoncés sont démontrés par des `theorem`, comme demandé.
- **Rien d'autre.** Le dépôt `Riemann_Other_Ways` n'a pas été touché, et rien n'a été supprimé.

Ce rapport dit si Lean accepte une borne de la somme du troisième cas du défaut cristallin. Il ne démontre rien sur ζ, et il ne dit pas que la chaîne de la preuve de novembre pouvait être plus longue : deux autres comparaisons la tiennent au même endroit.
