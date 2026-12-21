# Stepanov en Lean, troisième séance : tous les corps finis, avec les dérivées de Hasse

Rapport écrit le 21 décembre 2026 en suivant `stepanov_en_lean_3_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

**En bref.** Lean a accepté les quatorze énoncés H1 à H14, le théorème `borne_de_stepanov_corps : BorneDeStepanovCorps` et les trois phrases de plus (`exposant_un_demi`, `sur_les_extensions`, `redonne_le_cas_premier`). Aucun énoncé n'a été adapté.
- Chacun des dix-huit dépend seulement de `propext`, `Classical.choice` et `Quot.sound`.
- Le fichier final ne contient ni `sorry`, ni `axiom`, ni `native_decide`.
- Lean lit le fichier final en 13,85 s.
- L'étape 2 a tenu en environ treize minutes, sur trois heures permises.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/stepanov3_etape0.log`) :
```
14:07:50
commit: 72fead102f663d5c7a407964a13dc0cf9d977207
status:
fin status
mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 90.60 s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). L'extrait de l'étape 1 en dépend. Le fichier Lean de l'étape 2 n'en contient aucun extrait.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/stepanov/`.
- **Lectures Lean.** Toutes se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la recherche du nom dans `graphe.tsv`, la lecture des sources du dépôt et de Mathlib (pour vérifier le nom des lemmes), l'empreinte de `Stepanov2.lean`, et la taille et le `diff -rq` de la copie.
- **Durées**, avec les heures de début lues en tête des journaux :
  - étape 0 : 90,60 s, à partir de 14:07:50 ;
  - étape 1 : 10,25 s ;
  - étape 2 : de 14:09:50 (lecture des énoncés seuls) à 14:22:34 (lecture du fichier final), soit environ treize minutes, dont les lectures de Lean (12 à 14 s chacune, sauf la première du lot 1 : 86,54 s) ;
  - étape 3 : 20,26 s.

Dans les sorties recopiées, le chemin `/travail/appoint/...` vu du conteneur est écrit `<volume>/appoint/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : un énoncé de la preuve de novembre, et une empreinte

### 2.1 La fiche

Le fichier `<volume>/appoint/stepanov/Etape1_s3.lean` reprend les 203 premières lignes de `Enonces.lean` sans changement (vérifié par `cmp`). Elles vont jusqu'à « -- Étape 1 », exclu. Il se termine par ces lignes :
```
#fiche Data.w_le_two_mul_b
#comparaisons Data.w_le_two_mul_b
```
**Nom.** nom donné `Data.w_le_two_mul_b` / nom trouvé `Data.w_le_two_mul_b`. Il existe tel quel dans `graphe.tsv`, sur une seule ligne : module `New.Data.Weights`, genre `thm`.

Sortie de Lean, telle quelle (`<volume>/journaux/stepanov3_etape1.log`) :
```
14:09:21
@@FICHE Data.w_le_two_mul_b	thm	New.Data.Weights	lignes 39-41
@@CHECK
Data.w_le_two_mul_b {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) : ↑(D.w j σ) ≤ 2 * D.b
@@DOC
For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) is at most 2b. 
@@FINFICHE
@@CMP Data.w_le_two_mul_b : 0 applications, dont 0 retenues ; déclarations parcourues : 1

@@FINCMP
code 0
duree 10.25 s
```
**La source**, recopiée de `src/New/Data/Weights.lean` (Apache 2.0). Ce sont les lignes 39 à 41 données par la fiche, précédées de la ligne 38 (le commentaire `/-- … -/`) :
```lean

/-- For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) is at most 2b. -/
lemma w_le_two_mul_b :
  D.w j σ ≤ 2 * D.b := by grw [w_le_nominalWeight_add _ hj, nominalWeight_add_le]
```
**Les trois nombres** de `#comparaisons` : **0 application**, **0 retenue**, **1 déclaration parcourue**. Il n'y a donc aucune application retenue à recopier.

**À signaler.** La preuve cite deux lemmes écrits à la main, `w_le_nominalWeight_add` et `nominalWeight_add_le`. Ils figurent aussi dans la ligne de `graphe.tsv`. `#comparaisons`, tel qu'il est écrit (section 2 de `Enonces.lean`), ne suit que les auxiliaires d'une déclaration, pas les lemmes écrits à la main qu'elle cite. Il ne les a donc pas parcourus. Je le montre sans rien y changer.

### 2.2 L'empreinte

```
55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff  Stepanov2.lean
830 Stepanov2.lean
40971 Stepanov2.lean
```
Elle est égale à celle du fichier publié par le dossier : 830 lignes, 40 971 octets, `55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff`. Les deux fichiers ne diffèrent en rien.

## 3. Étape 2 : les énoncés

### 3.1 Le tableau

Les définitions et les énoncés ont d'abord été lus seuls, sans preuve (`Phrases.lean`). Lean les a acceptés comme phrases du premier coup, code 0, `.{0}` compris (`<volume>/journaux/stepanov3_phrases.log`, 14:09:50). La seule sortie, outre les avertissements de dépréciation hérités de `Stepanov2.lean`, est `BorneDeStepanov : Prop`.

Les preuves ont ensuite été écrites en quatre lots, dans l'ordre demandé :
- lot 1 : H1, H2, H3, H10, H12, H11 ;
- lot 2 : H14, H6, H4, H5, H7 ;
- lot 3 : H8, H9, H13, puis le théorème ;
- lot 4 : les trois phrases de plus.

Chaque lot a été ajouté à la fin du fichier précédent, qui se lisait sans erreur, et relu en entier par Lean jusqu'à n'avoir plus d'erreur. Le temps d'un lot va de la fin de la dernière lecture réussie à la fin de la lecture réussie qui le clôt. Il comprend l'écriture, les corrections et les lectures. Je n'ai pas pu mesurer le temps énoncé par énoncé : les énoncés d'un lot ont été écrits ensemble.

| Énoncé | Résultat | Lot (temps du lot) | Lectures du lot | Erreur sur cet énoncé | Lignes de la preuve | Se sert de |
|---|---|---|---|---|---|---|
| H1 `RegleDeHasse` (`regle_de_hasse`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | oui, dans ses deux appoints (1re lecture) | 5 (lignes 1005–1009) | aucun énoncé ; appoints `pow_dvd_hasseDeriv_pow`, `pow_dvd_hasseDeriv_pow_mul` |
| H2 `DegreDeT` (`degre_de_T`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | non | 14 (lignes 1012–1025) | H1 |
| H3 `LineariteDeT` (`linearite_de_T`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | non | 12 (lignes 1028–1039) | H1 |
| H4 `PuissancesDeX` (`puissances_de_X`) | démontré | 2 (14:18:32 → 14:19:36, 1 min 04 s) | 2 | non | 13 (lignes 1297–1309) | aucun énoncé ; appoints `hasseDeriv_X_pow_card`, `dvd_choose_mul_pow` |
| H5 `AuxPointsHasse` (`aux_points_hasse`) | démontré | 2 (14:18:32 → 14:19:36, 1 min 04 s) | 2 | non | 13 (lignes 1312–1324) | H1 (deux fois), H4 |
| H6 `MultipliciteHasse` (`multiplicite_hasse`) | démontré | 2 (14:18:32 → 14:19:36, 1 min 04 s) | 2 | oui (1re lecture) | 5 (lignes 1260–1264) | aucun |
| H7 `RacinesHasse` (`racines_hasse`) | démontré | 2 (14:18:32 → 14:19:36, 1 min 04 s) | 2 | non | 6 (lignes 1327–1332) | H5 |
| H8 `DegreDeQq` (`degre_de_Qq`) | démontré | 3 (14:19:36 → 14:20:35, 59 s) | 1 | non | 23 (lignes 1335–1357) | H2 (deux fois) |
| H9 `ExistenceHasse` (`existence_hasse`) | démontré | 3 (14:19:36 → 14:20:35, 59 s) | 1 | non | 35 (lignes 1448–1482) | H3 (par les appoints `polyQq_add`, `polyQq_C_mul`), H8 ; appoints `polyDeL`, `polyDeL_add`, `polyDeL_smul`, `polyDeL_deg`, `polyDeL_coeff`, `appliQq` |
| H10 `BlocDominantq` (`bloc_dominant_q`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | non | 47 (lignes 1042–1088) | aucun |
| H11 `NonNulq` (`non_nul_q`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | non | 66 (lignes 1114–1179) | H10 |
| H12 `DegreDeFq` (`degre_de_Fq`) | démontré | 1 (14:10:03 → 14:18:32, 8 min 29 s) | 2 | non | 21 (lignes 1091–1111) | aucun |
| H13 `UnSigneq` (`un_signe_q`) | démontré | 3 (14:19:36 → 14:20:35, 59 s) | 1 | non | 11 (lignes 1485–1495) | H6, H7, H9, H11, H12 ; `pas_sept_compte` |
| H14 `Comptageq` (`comptage_q`) | démontré | 2 (14:18:32 → 14:19:36, 1 min 04 s) | 2 | non | 34 (lignes 1224–1257) | aucun énoncé ; appoints `nb_racines_corps`, `compte_points_corps` |
| théorème `BorneDeStepanovCorps` (`borne_de_stepanov_corps`) | démontré | 3 (14:19:36 → 14:20:35, 59 s) | 1 | non | 42 (lignes 1498–1539) | H13 (deux fois, e = 1 et e = −1), H14 ; `arithmetique` (E12) |
| phrase 1 `ExposantUnDemi` (`exposant_un_demi`) | démontré | 4 (14:20:35 → 14:22:26, 1 min 51 s) | 1 | non | 47 (lignes 1593–1639) | le théorème, H14 (par l'appoint `points_le_deux_card`) ; appoint `borne_reelle` |
| phrase 2 `SurLesExtensions` (`sur_les_extensions`) | démontré | 4 (14:20:35 → 14:22:26, 1 min 51 s) | 1 | non | 10 (lignes 1642–1651) | phrase 1 |
| phrase 3 `RedonneLeCasPremier` (`redonne_le_cas_premier`) | démontré | 4 (14:20:35 → 14:22:26, 1 min 51 s) | 1 | non | 6 (lignes 1654–1659) | aucun (le théorème y est une hypothèse) |

Le nombre de lignes compte la ligne `theorem` et la preuve, sans les appoints. Les numéros sont ceux du fichier final recopié en 3.5. Les heures sont celles des journaux.

**Ce qui a été corrigé avant la lecture réussie.** Dans chaque cas, la preuve a changé ; l'énoncé, jamais.
- **Lot 1**, lecture 1 (`stepanov3_essai1.log`) : deux erreurs, dans les appoints de H1 (`pow_dvd_hasseDeriv_pow`, `pow_dvd_hasseDeriv_pow_mul`). `rw [Finset.mem_antidiagonal]` ne trouvait pas son motif. Dans ce Mathlib, l'antidiagonale de `hasseDeriv_mul` est celle de `Finset.HasAntidiagonal`. Corrigé en `simp only [Finset.HasAntidiagonal.mem_antidiagonal]` puis `dsimp only`. Lecture 2 : accepté.
- **Lot 2**, lecture 1 (`stepanov3_essai2.log`) : une erreur dans H6. `taylor_eq_zero` prend ses deux arguments (le point et le polynôme) explicitement. Corrigé en `(taylor_eq_zero a F).mp`. Lecture 2 : accepté.
- **Lot 3** : accepté à la première lecture.
- **Lot 4** : accepté à la première lecture. Il restait un avertissement de style (`letI` plutôt que `let` dans `sur_les_extensions`). J'ai écrit `let _` à la place, et ce texte a été relu dans le fichier final.

**La forme nette, `ExposantUnDemi`.** La preuve suit les deux cas de la marche à suivre, avec la coupure q ≤ 25·d·d, en entiers.
- **Premier cas** : 0 ≤ N ≤ 2q, par H14 et Z ≤ T₋ (appoint `points_le_deux_card`). Puis √q ≤ 5d.
- **Second cas** : ℓ = `Nat.sqrt q`. Les bornes intermédiaires diffèrent un peu de celles du tableau ; c'est un choix de preuve, l'énoncé est inchangé :
  - q/ℓ ≤ (6/5)·√q, car √q < ℓ + 1 ≤ (6/5)·ℓ ;
  - d·ℓ·q/(q − d − ℓ) ≤ (4/3)·d·√q, car 4·(d + ℓ) ≤ q ;
  - le second membre vaut donc au plus (2/5 + 12/5 + 4/3)·d·√q ≈ 4,13·d·√q.
- L'inégalité réelle est isolée dans l'appoint `borne_reelle`.

**`SurLesExtensions`.** Lean ne trouve pas d'instance `Fintype` pour `GaloisField p n` : Mathlib n'y donne que `Finite`, et `GaloisField.card` y est énoncé avec `Nat.card`. L'énoncé ne demande pas `Fintype`, je ne l'ai donc pas adapté. Dans la preuve, une instance est posée par `Fintype.ofFinite`, puis `Nat.card_eq_fintype_card` raccorde les deux.

### 3.2 Énoncés adaptés

**Aucun.** Les trois définitions, les quatorze énoncés, le théorème et les trois phrases sont recopiés de la marche à suivre caractère pour caractère. Le programme a vérifié par `cmp` que les lignes 815 à 963 du fichier final sont le bloc de code de la marche à suivre. L'écriture d'univers `BorneDeStepanovCorps.{0}` a été acceptée telle quelle.

### 3.3 Énoncés non démontrés

**Aucun.** Le théorème est donc `borne_de_stepanov_corps : BorneDeStepanovCorps`, sans hypothèse. `borne_de_stepanov_corps_si` n'a pas lieu d'être.

### 3.4 Les lemmes et définitions d'appoint

Ils sont dans le fichier final, avant les preuves qui s'en servent. Leur énoncé :

- `pow_dvd_hasseDeriv_pow` (lignes 968–991) :
```lean
theorem pow_dvd_hasseDeriv_pow {L : Type*} [Field L] (f : L[X]) :
    ∀ n i : ℕ, i ≤ n → f ^ (n - i) ∣ hasseDeriv i (f ^ n)
```
- `pow_dvd_hasseDeriv_pow_mul` (lignes 994–1002) :
```lean
theorem pow_dvd_hasseDeriv_pow_mul {L : Type*} [Field L] (f r : L[X]) (n k : ℕ) (hk : k ≤ n) :
    f ^ (n - k) ∣ hasseDeriv k (f ^ n * r)
```
- `nb_racines_corps` (lignes 1182–1214) :
```lean
theorem nb_racines_corps {L : Type*} [Field L] [Fintype L] [DecidableEq L] (hF : ringChar L ≠ 2)
    (c : L) :
    (Finset.univ.filter fun y : L => y ^ 2 = c).card
      = if c = 0 then 1 else if c ^ (Fintype.card L / 2) = 1 then 2 else 0
```
- `compte_points_corps` (lignes 1217–1221) :
```lean
theorem compte_points_corps {L : Type*} [Field L] [Fintype L] [DecidableEq L] (f : L[X]) :
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
      = ∑ x : L, (Finset.univ.filter fun y : L => y ^ 2 = f.eval x).card
```
- `dvd_choose_mul_pow` (lignes 1267–1282) :
```lean
theorem dvd_choose_mul_pow (p n : ℕ) (hp : p.Prime) :
    ∀ j i : ℕ, 0 < i → i < p ^ n → p ∣ (p ^ n * j).choose i
```
- `hasseDeriv_X_pow_card` (lignes 1286–1294) :
```lean
theorem hasseDeriv_X_pow_card (L : Type*) [Field L] [Fintype L] (j i : ℕ) (hi : 0 < i)
    (hiq : i < Fintype.card L) : hasseDeriv i ((X : L[X]) ^ (Fintype.card L * j)) = 0
```
- `polyQq_add` (lignes 1360–1367) :
```lean
theorem polyQq_add {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L) (J : ℕ)
    (r s r' s' : ℕ → L[X]) (k : ℕ) (hk : k ≤ ℓ) :
    polyQq q f ℓ e J (fun j => r j + r' j) (fun j => s j + s' j) k
      = polyQq q f ℓ e J r s k + polyQq q f ℓ e J r' s' k
```
- `polyQq_C_mul` (lignes 1370–1377) :
```lean
theorem polyQq_C_mul {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L)
    (J : ℕ) (r s : ℕ → L[X]) (a : L) (k : ℕ) (hk : k ≤ ℓ) :
    polyQq q f ℓ e J (fun j => C a * r j) (fun j => C a * s j) k
      = C a * polyQq q f ℓ e J r s k
```
- `polyDeL` (lignes 1381–1383) :
```lean
noncomputable def polyDeL {L : Type*} [Field L] {J K : ℕ} (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : L[X] :=
  if h : j < J then ∑ i : Fin K, C (v (t, ⟨j, h⟩, i)) * X ^ (i : ℕ) else 0
```
- `polyDeL_add` (lignes 1385–1391) :
```lean
theorem polyDeL_add {L : Type*} [Field L] {J K : ℕ} (v w : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : polyDeL (v + w) t j = polyDeL v t j + polyDeL w t j
```
- `polyDeL_smul` (lignes 1393–1399) :
```lean
theorem polyDeL_smul {L : Type*} [Field L] {J K : ℕ} (a : L) (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : polyDeL (a • v) t j = C a * polyDeL v t j
```
- `polyDeL_deg` (lignes 1401–1409) :
```lean
theorem polyDeL_deg {L : Type*} [Field L] {J K : ℕ} (hK : 1 ≤ K) (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : (polyDeL v t j).natDegree < K
```
- `polyDeL_coeff` (lignes 1411–1422) :
```lean
theorem polyDeL_coeff {L : Type*} [Field L] {J K : ℕ} (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : Fin J) (i : Fin K) : (polyDeL v t j).coeff i = v (t, j, i)
```
- `appliQq` (lignes 1425–1445) :
```lean
noncomputable def appliQq {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L)
    (J K : ℕ) :
    (Fin 2 × Fin J × Fin K → L) →ₗ[L]
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → L)
```
- `points_le_deux_card` (lignes 1542–1552) :
```lean
theorem points_le_deux_card {L : Type*} [Field L] [Fintype L] (f : L[X]) (hF : ringChar L ≠ 2) :
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} ≤ 2 * Fintype.card L
```
- `borne_reelle` (lignes 1556–1590) :
```lean
theorem borne_reelle (D Q Lr S : ℝ) (hD : 1 ≤ D) (hSS : S * S = Q) (hS0 : 0 ≤ S)
    (hLS : Lr ≤ S) (hSL : S < Lr + 1) (hL5 : 5 ≤ Lr) (hDQ : 25 * D * D < Q) :
    2 * D + (D + 1) * Q / Lr + D * Lr * Q / (Q - D - Lr) ≤ 5 * D * S
```

Deux appoints ne sont pas des énoncés mais des objets, qui servent à H9 :
- `polyDeL` fabrique les r_j et les s_j à partir d'un vecteur d'inconnues ;
- `appliQq` est l'application linéaire « inconnues ↦ coefficients des Q_k ».

Ce sont `polyDe` et `appliQ` de la dernière fois, sur un corps L. `appliQq` prend en plus la preuve de f ≠ 0, qu'exige H3.

### 3.5 Le texte final du fichier, en entier

`<volume>/appoint/stepanov/Stepanov3.lean`, 1680 lignes, 82394 octets, empreinte `d837256d8fb11ef71c92a3e9a439faea8157bfc92fa1517a58112c95147072ff`. Il se compose ainsi :
- les lignes 1 à 813 : le texte de `Stepanov2.lean` tel que Lean l'a accepté, sans ses `#print axioms` ni son `end Dossier` (vérifié par `cmp`) ;
- le texte donné (lignes 815 à 963) ;
- les preuves et les appoints ;
- un `#print axioms` par énoncé démontré ;
- `end Dossier`.

```lean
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

/-! ## Tous les corps finis. L est un corps ; q est un entier, souvent le nombre d'éléments de L -/

/-- La règle du pas 3, avec les dérivées de Hasse : le quotient de la dérivée de Hasse d'ordre k de
`f^n * r` par `f^(n-k)`. L'énoncé H1 dit que cette division tombe juste. -/
noncomputable def opT {L : Type*} [Field L] (f : L[X]) (n k : ℕ) (r : L[X]) : L[X] :=
  hasseDeriv k (f ^ n * r) / f ^ (n - k)

/-- Le polynôme auxiliaire : F = Σ_{j<J} f^ℓ·(r_j + s_j·f^⌊q/2⌋)·x^(q·j). -/
noncomputable def polyFq {L : Type*} [Field L] (q : ℕ) (f : L[X]) (ℓ J : ℕ) (r s : ℕ → L[X]) :
    L[X] :=
  ∑ j ∈ Finset.range J, f ^ ℓ * (r j + s j * f ^ (q / 2)) * X ^ (q * j)

/-- Les polynômes Q_k : Q_k = Σ_{j<J} (opT(r_j) + e·opT(s_j))·x^j. -/
noncomputable def polyQq {L : Type*} [Field L] (q : ℕ) (f : L[X]) (ℓ : ℕ) (e : L) (J : ℕ)
    (r s : ℕ → L[X]) (k : ℕ) : L[X] :=
  ∑ j ∈ Finset.range J, (opT f ℓ k (r j) + C e * opT f (ℓ + q / 2) k (s j)) * X ^ j

/-! ## Les quatorze énoncés -/

/-- H1. La règle : la dérivée de Hasse d'ordre k de f^n·r est f^(n−k) fois un polynôme. -/
def RegleDeHasse : Prop :=
  ∀ (L : Type*) [Field L] (f r : L[X]) (n k : ℕ), f ≠ 0 → k ≤ n →
    hasseDeriv k (f ^ n * r) = f ^ (n - k) * opT f n k r

/-- H2. Le degré de ce polynôme. -/
def DegreDeT : Prop :=
  ∀ (L : Type*) [Field L] (f r : L[X]) (n k : ℕ), f ≠ 0 → k ≤ n →
    (opT f n k r).natDegree ≤ r.natDegree + k * (f.natDegree - 1)

/-- H3. `opT` est linéaire en r. -/
def LineariteDeT : Prop :=
  ∀ (L : Type*) [Field L] (f : L[X]) (n k : ℕ), f ≠ 0 → k ≤ n →
    (∀ r r' : L[X], opT f n k (r + r') = opT f n k r + opT f n k r') ∧
    ∀ (a : L) (r : L[X]), opT f n k (C a * r) = C a * opT f n k r

/-- H4. Sur un corps à q éléments, dériver à un ordre k < q ne touche pas aux puissances x^(q·j). -/
def PuissancesDeX : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] (H : L[X]) (j k : ℕ), k < Fintype.card L →
    hasseDeriv k (H * X ^ (Fintype.card L * j)) = hasseDeriv k H * X ^ (Fintype.card L * j)

/-- H5. La valeur des dérivées de Hasse de F en un point a, où f^⌊q/2⌋ vaut e. -/
def AuxPointsHasse : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]) (ℓ J : ℕ) (r s : ℕ → L[X]) (e a : L) (k : ℕ),
    f ≠ 0 → k ≤ ℓ → k < Fintype.card L → (f.eval a) ^ (Fintype.card L / 2) = e →
    (hasseDeriv k (polyFq (Fintype.card L) f ℓ J r s)).eval a
      = (f.eval a) ^ (ℓ - k) * (polyQq (Fintype.card L) f ℓ e J r s k).eval a

/-- H6. Si F et ses dérivées de Hasse d'ordre plus petit que ℓ s'annulent en a, alors a est une
racine de F de multiplicité ℓ au moins. Aucune condition sur ℓ : c'est ce que les dérivées de Hasse
apportent. -/
def MultipliciteHasse : Prop :=
  ∀ (L : Type*) [Field L] (F : L[X]) (a : L) (ℓ : ℕ), F ≠ 0 →
    (∀ k < ℓ, (hasseDeriv k F).eval a = 0) → ℓ ≤ F.rootMultiplicity a

/-- H7. Si les Q_k sont nuls pour k < ℓ, avec ℓ ≤ q : les dérivées de Hasse de F d'ordre < ℓ
s'annulent là où f^⌊q/2⌋ vaut e, et là où f s'annule. -/
def RacinesHasse : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]) (ℓ J : ℕ) (r s : ℕ → L[X]) (e : L),
    f ≠ 0 → ℓ ≤ Fintype.card L → (∀ k < ℓ, polyQq (Fintype.card L) f ℓ e J r s k = 0) →
    ∀ a : L, (f.eval a) ^ (Fintype.card L / 2) = e ∨ f.eval a = 0 →
      ∀ k < ℓ, (hasseDeriv k (polyFq (Fintype.card L) f ℓ J r s)).eval a = 0

/-- H8. Le degré de Q_k. -/
def DegreDeQq : Prop :=
  ∀ (L : Type*) [Field L] (q : ℕ) (f : L[X]) (ℓ : ℕ) (e : L) (J K : ℕ) (r s : ℕ → L[X])
    (k : ℕ), 1 ≤ f.natDegree → 1 ≤ J → 1 ≤ K → k ≤ ℓ →
    (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) →
    (polyQq q f ℓ e J r s k).natDegree < K + J - 1 + k * (f.natDegree - 1)

/-- H9. Plus d'inconnues que d'équations : une solution non nulle. -/
def ExistenceHasse : Prop :=
  ∀ (L : Type*) [Field L] (q : ℕ) (f : L[X]) (ℓ : ℕ) (e : L) (J K : ℕ),
    1 ≤ f.natDegree → 1 ≤ J → 1 ≤ K →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ∃ r s : ℕ → L[X], (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) ∧
      (∃ j < J, r j ≠ 0 ∨ s j ≠ 0) ∧ ∀ k < ℓ, polyQq q f ℓ e J r s k = 0

/-- H10. Le bloc dominant, pour un entier q quelconque. -/
def BlocDominantq : Prop :=
  ∀ (L : Type*) [Field L] (q J : ℕ) (r : ℕ → L[X]),
    (∀ j, (r j).natDegree < q) → (∃ j < J, r j ≠ 0) →
    ∃ j < J, r j ≠ 0 ∧ ∑ i ∈ Finset.range J, r i * X ^ (q * i) ≠ 0 ∧
      (∑ i ∈ Finset.range J, r i * X ^ (q * i)).natDegree = q * j + (r j).natDegree

/-- H11. Le polynôme auxiliaire n'est pas nul, pour un entier q impair quelconque. -/
def NonNulq : Prop :=
  ∀ (L : Type*) [Field L] (q : ℕ) (f : L[X]) (ℓ J K : ℕ) (r s : ℕ → L[X]),
    q % 2 = 1 → Odd f.natDegree → 2 * K + f.natDegree ≤ q →
    (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) → (∃ j < J, r j ≠ 0 ∨ s j ≠ 0) →
    polyFq q f ℓ J r s ≠ 0

/-- H12. Le degré du polynôme auxiliaire. -/
def DegreDeFq : Prop :=
  ∀ (L : Type*) [Field L] (q : ℕ) (f : L[X]) (ℓ J K : ℕ) (r s : ℕ → L[X]),
    1 ≤ J → 1 ≤ K → (∀ j, (r j).natDegree < K ∧ (s j).natDegree < K) →
    (polyFq q f ℓ J r s).natDegree
      ≤ ℓ * f.natDegree + (K - 1) + (q / 2) * f.natDegree + q * (J - 1)

/-- H13. Pour un signe e, sur un corps à q éléments, q impair : ℓ fois le nombre de points où
f^⌊q/2⌋ vaut e, ou bien où f s'annule, ne dépasse pas le degré de F. -/
def UnSigneq : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]) (ℓ J K : ℕ) (e : L),
    Fintype.card L % 2 = 1 → Odd f.natDegree → 1 ≤ ℓ → ℓ ≤ Fintype.card L → 1 ≤ J → 1 ≤ K →
    2 * K + f.natDegree ≤ Fintype.card L →
    ∑ k ∈ Finset.range ℓ, (K + J - 1 + k * (f.natDegree - 1)) < 2 * J * K →
    ℓ * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = e ∨ f.eval a = 0).card
      ≤ ℓ * f.natDegree + (K - 1) + (Fintype.card L / 2) * f.natDegree + Fintype.card L * (J - 1)

/-- H14. Le décompte des points de la courbe y² = f(x), sur un corps fini de caractéristique
impaire. -/
def Comptageq : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
        + (Finset.univ.filter fun a : L => f.eval a = 0).card
      = 2 * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = 1 ∨ f.eval a = 0).card ∧
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
        + 2 * (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = -1 ∨ f.eval a = 0).card
      = 2 * Fintype.card L + (Finset.univ.filter fun a : L => f.eval a = 0).card

/-! ## Le théorème, et trois phrases de plus -/

/-- La borne de Stepanov sur tout corps fini de caractéristique impaire. -/
def BorneDeStepanovCorps : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]) (ℓ : ℕ),
    ringChar L ≠ 2 → Odd f.natDegree → 1 ≤ ℓ → ℓ + f.natDegree < Fintype.card L →
      |(Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) - (Fintype.card L : ℝ)|
        ≤ 2 * (f.natDegree : ℝ) + ((f.natDegree : ℝ) + 1) * (Fintype.card L : ℝ) / (ℓ : ℝ)
          + (f.natDegree : ℝ) * (ℓ : ℝ) * (Fintype.card L : ℝ)
              / ((Fintype.card L : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ))

/-- La forme nette : l'exposant ½, sans multiplicité à choisir. -/
def ExposantUnDemi : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] (f : L[X]),
    ringChar L ≠ 2 → Odd f.natDegree →
      |(Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) - (Fintype.card L : ℝ)|
        ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (Fintype.card L : ℝ)

/-- La même, sur les corps à pⁿ éléments que Mathlib construit. -/
def SurLesExtensions : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (n : ℕ) (f : (GaloisField p n)[X]), p ≠ 2 → n ≠ 0 → Odd f.natDegree →
    |(Nat.card {P : GaloisField p n × GaloisField p n // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ) ^ n|
      ≤ 5 * (f.natDegree : ℝ) * Real.sqrt ((p : ℝ) ^ n)

/-- Le nouveau théorème redonne l'ancien : sur `ZMod p`, c'est `BorneDeStepanov`. -/
def RedonneLeCasPremier : Prop :=
  BorneDeStepanovCorps.{0} → BorneDeStepanov

/-! ## Les preuves (troisième séance) -/

/-- Appoint. Pour i ≤ n, f^(n−i) divise la dérivée de Hasse d'ordre i de f^n. -/
theorem pow_dvd_hasseDeriv_pow {L : Type*} [Field L] (f : L[X]) :
    ∀ n i : ℕ, i ≤ n → f ^ (n - i) ∣ hasseDeriv i (f ^ n) := by
  intro n
  induction n with
  | zero => intro i _; simp
  | succ n ih =>
    intro i hi
    rcases Nat.eq_or_lt_of_le hi with h | h
    · subst h; simp
    · rw [pow_succ, hasseDeriv_mul]
      apply Finset.dvd_sum
      rintro ⟨a, b⟩ hab
      simp only [Finset.HasAntidiagonal.mem_antidiagonal] at hab
      dsimp only
      rcases Nat.eq_zero_or_pos b with h2 | h2
      · subst h2
        have ha : a = i := by omega
        subst ha
        rw [hasseDeriv_zero']
        have e : n + 1 - a = (n - a) + 1 := by omega
        rw [e, pow_succ]
        exact mul_dvd_mul (ih a (by omega)) dvd_rfl
      · exact Dvd.dvd.mul_right
          ((pow_dvd_pow f (by omega : n + 1 - i ≤ n - a)).trans (ih a (by omega))) _

/-- Appoint. Pour k ≤ n, f^(n−k) divise la dérivée de Hasse d'ordre k de f^n·r. -/
theorem pow_dvd_hasseDeriv_pow_mul {L : Type*} [Field L] (f r : L[X]) (n k : ℕ) (hk : k ≤ n) :
    f ^ (n - k) ∣ hasseDeriv k (f ^ n * r) := by
  rw [hasseDeriv_mul]
  apply Finset.dvd_sum
  rintro ⟨a, b⟩ hab
  simp only [Finset.HasAntidiagonal.mem_antidiagonal] at hab
  dsimp only
  exact Dvd.dvd.mul_right
    ((pow_dvd_pow f (by omega : n - k ≤ n - a)).trans (pow_dvd_hasseDeriv_pow f n a (by omega))) _

/-- H1. -/
theorem regle_de_hasse : RegleDeHasse := by
  intro L _ f r n k hf hk
  obtain ⟨c, hc⟩ := pow_dvd_hasseDeriv_pow_mul f r n k hk
  unfold opT
  rw [hc, mul_div_cancel_left₀ c (pow_ne_zero _ hf)]

/-- H2. -/
theorem degre_de_T : DegreDeT := by
  intro L _ f r n k hf hk
  have hD := regle_de_hasse L f r n k hf hk
  by_cases hc : opT f n k r = 0
  · rw [hc]; simp
  · have e1 := congrArg natDegree hD
    rw [natDegree_mul (pow_ne_zero _ hf) hc, natDegree_pow] at e1
    have a1 := natDegree_hasseDeriv_le (f ^ n * r) k
    have a2 := natDegree_mul_le (p := f ^ n) (q := r)
    have a3 := natDegree_pow_le (p := f) (n := n)
    have h1 : (n - k) * f.natDegree + k * f.natDegree = n * f.natDegree := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hk]
    have h2 : k * (f.natDegree - 1) = k * f.natDegree - k := Nat.mul_sub_one k _
    omega

/-- H3. -/
theorem linearite_de_T : LineariteDeT := by
  intro L _ f n k hf hk
  have hne : f ^ (n - k) ≠ 0 := pow_ne_zero _ hf
  constructor
  · intro r r'
    apply mul_left_cancel₀ hne
    rw [mul_add, ← regle_de_hasse L f _ n k hf hk, ← regle_de_hasse L f _ n k hf hk,
      ← regle_de_hasse L f _ n k hf hk, mul_add, map_add]
  · intro a r
    apply mul_left_cancel₀ hne
    rw [mul_left_comm, ← regle_de_hasse L f _ n k hf hk, ← regle_de_hasse L f _ n k hf hk,
      mul_left_comm, ← smul_eq_C_mul, map_smul, smul_eq_C_mul]

/-- H10. -/
theorem bloc_dominant_q : BlocDominantq := by
  intro L _ q J r hr hex
  have hq1 : 1 ≤ q := by have := hr 0; omega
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
      have hs : ∑ i ∈ Finset.range (J + 1), r i * X ^ (q * i)
          = ∑ i ∈ Finset.range J, r i * X ^ (q * i) := by
        rw [Finset.sum_range_succ, hJ, zero_mul, add_zero]
      exact ⟨j₀, by omega, h1, hs ▸ h2, hs ▸ h3⟩
    · refine ⟨J, by omega, hJ, ?_⟩
      rw [Finset.sum_range_succ]
      have hB : (r J * X ^ (q * J)).natDegree = q * J + (r J).natDegree := by
        rw [natDegree_mul_X_pow _ hJ]; ring
      have hBne : r J * X ^ (q * J) ≠ 0 := mul_ne_zero hJ (pow_ne_zero _ X_ne_zero)
      have hlt : (∑ i ∈ Finset.range J, r i * X ^ (q * i)).degree < (r J * X ^ (q * J)).degree := by
        rcases Nat.eq_zero_or_pos J with h0 | hpos
        · subst h0
          rw [Finset.range_zero, Finset.sum_empty, degree_zero]
          exact bot_lt_iff_ne_bot.mpr (mt degree_eq_bot.mp hBne)
        · apply degree_lt_degree
          rw [hB]
          have hA : (∑ i ∈ Finset.range J, r i * X ^ (q * i)).natDegree ≤ q * J - 1 := by
            apply natDegree_sum_le_of_forall_le
            intro i hi
            have hi' := Finset.mem_range.mp hi
            have c1 := hr i
            have c2 := natDegree_mul_le (p := r i) (q := (X : L[X]) ^ (q * i))
            have c3 := natDegree_X_pow_le (R := L) (q * i)
            have c4 : q * (i + 1) ≤ q * J := Nat.mul_le_mul_left q hi'
            rw [mul_add, mul_one] at c4
            omega
          have : q ≤ q * J := Nat.le_mul_of_pos_right q hpos
          omega
      refine ⟨?_, ?_⟩
      · intro h0
        have := degree_add_eq_right_of_degree_lt hlt
        rw [h0, degree_zero] at this
        exact hBne (degree_eq_bot.mp this.symm)
      · rw [natDegree_add_eq_right_of_degree_lt hlt, hB]

/-- H12. -/
theorem degre_de_Fq : DegreDeFq := by
  intro L _ q f ℓ J K r s hJ hK hrs
  unfold polyFq
  apply natDegree_sum_le_of_forall_le
  intro j hj
  have hj' := Finset.mem_range.mp hj
  have h1 := (hrs j).1
  have h2 := (hrs j).2
  have a1 := natDegree_mul_le (p := f ^ ℓ * (r j + s j * f ^ (q / 2))) (q := (X : L[X]) ^ (q * j))
  have a2 := natDegree_mul_le (p := f ^ ℓ) (q := r j + s j * f ^ (q / 2))
  have a3 := natDegree_pow_le (p := f) (n := ℓ)
  have a4 := natDegree_add_le (r j) (s j * f ^ (q / 2))
  have a5 := natDegree_mul_le (p := s j) (q := f ^ (q / 2))
  have a6 := natDegree_pow_le (p := f) (n := q / 2)
  have a7 := natDegree_X_pow_le (R := L) (q * j)
  have a8 : q * (j + 1) ≤ q * J := Nat.mul_le_mul_left q hj'
  have a9 : (r j + s j * f ^ (q / 2)).natDegree ≤ (K - 1) + (q / 2) * f.natDegree :=
    a4.trans (max_le (by omega) (by omega))
  have a10 : q * (J - 1) = q * J - q := by rw [Nat.mul_sub_one]
  rw [mul_add, mul_one] at a8
  omega

/-- H11. -/
theorem non_nul_q : NonNulq := by
  intro L _ q f ℓ J K r s hq hd hK hrs hex
  have hf : f ≠ 0 := by
    rintro rfl; simp at hd
  have hKq : K < q := by obtain ⟨m, hm⟩ := hd; omega
  have hrq : ∀ j, (r j).natDegree < q := fun j => by have := (hrs j).1; omega
  have hsq : ∀ j, (s j).natDegree < q := fun j => by have := (hrs j).2; omega
  have hF : polyFq q f ℓ J r s = f ^ ℓ * ((∑ j ∈ Finset.range J, r j * X ^ (q * j))
      + (∑ j ∈ Finset.range J, s j * X ^ (q * j)) * f ^ (q / 2)) := by
    simp only [polyFq, Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hF]
  intro h0
  have hAB := (mul_eq_zero.mp h0).resolve_left (pow_ne_zero _ hf)
  by_cases hB0 : (∑ j ∈ Finset.range J, s j * X ^ (q * j)) = 0
  · rw [hB0, zero_mul, add_zero] at hAB
    obtain ⟨j, hj, hj'⟩ := hex
    rcases hj' with hr | hs
    · obtain ⟨_, _, _, hne, _⟩ := bloc_dominant_q L q J r hrq ⟨j, hj, hr⟩
      exact hne hAB
    · obtain ⟨_, _, _, hne, _⟩ := bloc_dominant_q L q J s hsq ⟨j, hj, hs⟩
      exact hne hB0
  · have hA0 : (∑ j ∈ Finset.range J, r j * X ^ (q * j)) ≠ 0 := by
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
    obtain ⟨j₁, -, -, -, hdegA⟩ := bloc_dominant_q L q J r hrq hexr
    obtain ⟨j₂, -, -, -, hdegB⟩ := bloc_dominant_q L q J s hsq hexs
    have hodd : 2 * (q / 2) + 1 = q := by omega
    have hid : f * (∑ j ∈ Finset.range J, r j * X ^ (q * j)) ^ 2
        = (∑ j ∈ Finset.range J, s j * X ^ (q * j)) ^ 2 * f ^ q := by
      have hA' := eq_neg_of_add_eq_zero_left hAB
      have h1 : f * (-((∑ j ∈ Finset.range J, s j * X ^ (q * j)) * f ^ (q / 2))) ^ 2
          = (∑ j ∈ Finset.range J, s j * X ^ (q * j)) ^ 2 * f ^ (2 * (q / 2) + 1) := by ring
      rw [hodd] at h1
      rw [hA', h1]
    have hdeg := congrArg natDegree hid
    rw [natDegree_mul hf (pow_ne_zero _ hA0), natDegree_mul (pow_ne_zero _ hB0) (pow_ne_zero _ hf),
      natDegree_pow, natDegree_pow, natDegree_pow, hdegA, hdegB] at hdeg
    have ha := (hrs j₁).1
    have hb := (hrs j₂).2
    obtain ⟨m, hm⟩ := hd
    obtain ⟨T, hT⟩ : ∃ T : ℤ, T = 2 * (j₂ : ℤ) + f.natDegree - 2 * j₁ := ⟨_, rfl⟩
    have key : (f.natDegree : ℤ) + 2 * (r j₁).natDegree - 2 * (s j₂).natDegree = (q : ℤ) * T := by
      have := congrArg (fun n : ℕ => (n : ℤ)) hdeg
      push_cast at this
      rw [hT]
      linarith
    rcases lt_trichotomy T 0 with hT0 | hT0 | hT0
    · have h1 : T ≤ -1 := by omega
      have h2 : (q : ℤ) * T ≤ (q : ℤ) * (-1) := mul_le_mul_of_nonneg_left h1 (by positivity)
      have : ((r j₁).natDegree : ℤ) ≥ 0 := by positivity
      omega
    · rw [hT0, mul_zero] at key
      omega
    · have h1 : 1 ≤ T := by omega
      have h2 : (q : ℤ) * 1 ≤ (q : ℤ) * T := mul_le_mul_of_nonneg_left h1 (by positivity)
      omega

/-- Appoint. Le nombre de y tels que y² = c, sur un corps fini de caractéristique impaire. -/
theorem nb_racines_corps {L : Type*} [Field L] [Fintype L] [DecidableEq L] (hF : ringChar L ≠ 2)
    (c : L) :
    (Finset.univ.filter fun y : L => y ^ 2 = c).card
      = if c = 0 then 1 else if c ^ (Fintype.card L / 2) = 1 then 2 else 0 := by
  have h2 : (2 : L) ≠ 0 := Ring.two_ne_zero hF
  by_cases hc : c = 0
  · subst hc
    rw [if_pos rfl]
    have : (Finset.univ.filter fun y : L => y ^ 2 = 0) = {0} := by
      ext y; simp
    rw [this, Finset.card_singleton]
  · rw [if_neg hc]
    have hsq := FiniteField.isSquare_iff hF hc
    by_cases hq : c ^ (Fintype.card L / 2) = 1
    · rw [if_pos hq]
      obtain ⟨y₀, hy₀⟩ := hsq.mpr hq
      have hy0 : y₀ ≠ 0 := by
        rintro rfl; exact hc (by simpa using hy₀)
      have hne : y₀ ≠ -y₀ := by
        intro h
        have h' : (2 : L) * y₀ = 0 := by linear_combination h
        rcases mul_eq_zero.mp h' with h'' | h''
        · exact h2 h''
        · exact hy0 h''
      have : (Finset.univ.filter fun y : L => y ^ 2 = c) = {y₀, -y₀} := by
        ext y
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton]
        rw [hy₀, ← sq, sq_eq_sq_iff_eq_or_eq_neg]
      rw [this, Finset.card_pair hne]
    · rw [if_neg hq, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro y _ hy
      exact hq (hsq.mp ⟨y, by rw [← hy]; ring⟩)

/-- Appoint. Le nombre de points de la courbe, compté abscisse par abscisse, sur un corps fini. -/
theorem compte_points_corps {L : Type*} [Field L] [Fintype L] [DecidableEq L] (f : L[X]) :
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1}
      = ∑ x : L, (Finset.univ.filter fun y : L => y ^ 2 = f.eval x).card := by
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype, Finset.card_filter, Fintype.sum_prod_type]
  simp only [Finset.card_filter]

/-- H14. -/
theorem comptage_q : Comptageq := by
  intro L _ _ _ f hF
  have hodd := FiniteField.odd_card_of_char_ne_two hF
  have hone : 1 < Fintype.card L := Fintype.one_lt_card
  have hp2 : Fintype.card L / 2 ≠ 0 := by omega
  have h1ne : (1 : L) ≠ -1 := by
    intro h
    exact Ring.two_ne_zero hF (by linear_combination h)
  have hpt : ∀ c : L,
      (Finset.univ.filter fun y : L => y ^ 2 = c).card + (if c = 0 then 1 else 0)
        = 2 * (if c ^ (Fintype.card L / 2) = 1 ∨ c = 0 then 1 else 0) ∧
      (Finset.univ.filter fun y : L => y ^ 2 = c).card
          + 2 * (if c ^ (Fintype.card L / 2) = -1 ∨ c = 0 then 1 else 0)
        = 2 + (if c = 0 then 1 else 0) := by
    intro c
    rw [nb_racines_corps hF c]
    by_cases hc : c = 0
    · subst hc; simp [zero_pow hp2]
    · have h3 := FiniteField.pow_dichotomy hF hc
      by_cases hq : c ^ (Fintype.card L / 2) = 1
      · have hq' : c ^ (Fintype.card L / 2) ≠ -1 := by rw [hq]; exact h1ne
        simp [hc, hq, h1ne]
      · have hq' : c ^ (Fintype.card L / 2) = -1 := h3.resolve_left hq
        simp [hc, hq', h1ne.symm]
  rw [compte_points_corps]
  rw [Finset.card_filter (fun a : L => f.eval a = 0),
    Finset.card_filter (fun a : L => f.eval a ^ (Fintype.card L / 2) = 1 ∨ f.eval a = 0),
    Finset.card_filter (fun a : L => f.eval a ^ (Fintype.card L / 2) = -1 ∨ f.eval a = 0)]
  constructor
  · rw [← Finset.sum_add_distrib, Finset.mul_sum]
    exact Finset.sum_congr rfl fun x _ => (hpt (f.eval x)).1
  · rw [Finset.mul_sum, ← Finset.sum_add_distrib,
      Finset.sum_congr rfl fun x _ => (hpt (f.eval x)).2, Finset.sum_add_distrib,
      Finset.sum_const, Finset.card_univ, smul_eq_mul, mul_comm]

/-- H6. -/
theorem multiplicite_hasse : MultipliciteHasse := by
  intro L _ F a ℓ hF h
  rw [rootMultiplicity_eq_natTrailingDegree, ← taylor_apply]
  exact le_natTrailingDegree (fun h0 => hF ((taylor_eq_zero a F).mp h0))
    fun m hm => by rw [taylor_coeff]; exact h m hm

/-- Appoint. Pour 0 < i < pⁿ, p divise C(pⁿ·j, i). -/
theorem dvd_choose_mul_pow (p n : ℕ) (hp : p.Prime) :
    ∀ j i : ℕ, 0 < i → i < p ^ n → p ∣ (p ^ n * j).choose i := by
  intro j
  induction j with
  | zero => intro i hi _; rw [mul_zero, Nat.choose_eq_zero_of_lt hi]; exact dvd_zero p
  | succ j ih =>
    intro i hi hiq
    rw [mul_add, mul_one, Nat.add_choose_eq]
    apply Finset.dvd_sum
    rintro ⟨x, y⟩ hxy
    simp only [Finset.HasAntidiagonal.mem_antidiagonal] at hxy
    dsimp only
    rcases Nat.eq_zero_or_pos x with hx | hx
    · subst hx
      exact Dvd.dvd.mul_left (hp.dvd_choose_pow (by omega) (by omega)) _
    · exact Dvd.dvd.mul_right (ih x hx (by omega)) _

/-- Appoint. Sur un corps à q éléments, pour 0 < i < q, la dérivée de Hasse d'ordre i de x^(q·j)
est nulle. -/
theorem hasseDeriv_X_pow_card (L : Type*) [Field L] [Fintype L] (j i : ℕ) (hi : 0 < i)
    (hiq : i < Fintype.card L) : hasseDeriv i ((X : L[X]) ^ (Fintype.card L * j)) = 0 := by
  obtain ⟨n, hp, hcard⟩ := FiniteField.card L (ringChar L)
  rw [← monomial_one_right_eq_X_pow, hasseDeriv_monomial]
  have h0 : (((Fintype.card L * j).choose i : ℕ) : L) = 0 := by
    rw [CharP.cast_eq_zero_iff L (ringChar L)]
    rw [hcard] at hiq ⊢
    exact dvd_choose_mul_pow _ _ hp j i hi hiq
  rw [h0, zero_mul, monomial_zero_right]

/-- H4. -/
theorem puissances_de_X : PuissancesDeX := by
  intro L _ _ H j k hk
  rw [hasseDeriv_mul, Finset.sum_eq_single (k, 0)]
  · rw [hasseDeriv_zero']
  · rintro ⟨a, b⟩ hab hne
    simp only [Finset.HasAntidiagonal.mem_antidiagonal] at hab
    have hb : b ≠ 0 := by
      rintro rfl
      exact hne (by rw [show a = k by omega])
    dsimp only
    rw [hasseDeriv_X_pow_card L j b (by omega) (by omega), mul_zero]
  · intro h
    exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.mpr (by simp)) h

/-- H5. -/
theorem aux_points_hasse : AuxPointsHasse := by
  intro L _ _ f ℓ J r s e a k hf hk hkq he
  unfold polyFq polyQq
  rw [map_sum, eval_finsetSum, eval_finsetSum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have h1 : f ^ ℓ * (r j + s j * f ^ (Fintype.card L / 2))
      = f ^ ℓ * r j + f ^ (ℓ + Fintype.card L / 2) * s j := by ring
  have hm : ℓ + Fintype.card L / 2 - k = (ℓ - k) + Fintype.card L / 2 := by omega
  rw [h1, puissances_de_X L _ j k hkq, map_add, regle_de_hasse L f (r j) ℓ k hf hk,
    regle_de_hasse L f (s j) (ℓ + Fintype.card L / 2) k hf (by omega), hm]
  simp only [eval_mul, eval_add, eval_pow, eval_C, eval_X, pow_add, he, pow_mul,
    FiniteField.pow_card]
  ring

/-- H7. -/
theorem racines_hasse : RacinesHasse := by
  intro L _ _ f ℓ J r s e hf hℓ hQ a ha k hk
  rcases ha with ha | ha
  · rw [aux_points_hasse L f ℓ J r s e a k hf hk.le (by omega) ha, hQ k hk, eval_zero, mul_zero]
  · rw [aux_points_hasse L f ℓ J r s _ a k hf hk.le (by omega) rfl, ha, zero_pow (by omega),
      zero_mul]

/-- H8. -/
theorem degre_de_Qq : DegreDeQq := by
  intro L _ q f ℓ e J K r s k hf hJ hK hk hrs
  have hf0 : f ≠ 0 := by rintro rfl; simp at hf
  unfold polyQq
  have hb : ∀ j ∈ Finset.range J,
      ((opT f ℓ k (r j) + C e * opT f (ℓ + q / 2) k (s j)) * X ^ j).natDegree
        ≤ (K - 1) + k * (f.natDegree - 1) + (J - 1) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have a1 := degre_de_T L f (r j) ℓ k hf0 hk
    have a2 := degre_de_T L f (s j) (ℓ + q / 2) k hf0 (by omega)
    have a3 := natDegree_C_mul_le e (opT f (ℓ + q / 2) k (s j))
    have a4 := natDegree_add_le (opT f ℓ k (r j)) (C e * opT f (ℓ + q / 2) k (s j))
    have a5 := natDegree_mul_le
      (p := opT f ℓ k (r j) + C e * opT f (ℓ + q / 2) k (s j)) (q := (X : L[X]) ^ j)
    have a6 := natDegree_X_pow_le (R := L) j
    have h1 := (hrs j).1
    have h2 := (hrs j).2
    have a7 : (opT f ℓ k (r j) + C e * opT f (ℓ + q / 2) k (s j)).natDegree
        ≤ (K - 1) + k * (f.natDegree - 1) := a4.trans (max_le (by omega) (by omega))
    omega
  have := natDegree_sum_le_of_forall_le (Finset.range J) _ hb
  omega

/-- Appoint. `polyQq` est additif en (r, s). -/
theorem polyQq_add {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L) (J : ℕ)
    (r s r' s' : ℕ → L[X]) (k : ℕ) (hk : k ≤ ℓ) :
    polyQq q f ℓ e J (fun j => r j + r' j) (fun j => s j + s' j) k
      = polyQq q f ℓ e J r s k + polyQq q f ℓ e J r' s' k := by
  have h1 := (linearite_de_T L f ℓ k hf hk).1
  have h2 := (linearite_de_T L f (ℓ + q / 2) k hf (by omega)).1
  simp only [polyQq, h1, h2, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- Appoint. `polyQq` commute à la multiplication par une constante. -/
theorem polyQq_C_mul {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L)
    (J : ℕ) (r s : ℕ → L[X]) (a : L) (k : ℕ) (hk : k ≤ ℓ) :
    polyQq q f ℓ e J (fun j => C a * r j) (fun j => C a * s j) k
      = C a * polyQq q f ℓ e J r s k := by
  have h1 := (linearite_de_T L f ℓ k hf hk).2
  have h2 := (linearite_de_T L f (ℓ + q / 2) k hf (by omega)).2
  simp only [polyQq, h1, h2, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- Appoint. Les polynômes r_j (t = 0) et s_j (t = 1) dont les coefficients sont les inconnues v,
sur un corps L. -/
noncomputable def polyDeL {L : Type*} [Field L] {J K : ℕ} (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : L[X] :=
  if h : j < J then ∑ i : Fin K, C (v (t, ⟨j, h⟩, i)) * X ^ (i : ℕ) else 0

theorem polyDeL_add {L : Type*} [Field L] {J K : ℕ} (v w : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : polyDeL (v + w) t j = polyDeL v t j + polyDeL w t j := by
  unfold polyDeL
  split_ifs
  · rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by rw [Pi.add_apply, C_add, add_mul]
  · simp

theorem polyDeL_smul {L : Type*} [Field L] {J K : ℕ} (a : L) (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : polyDeL (a • v) t j = C a * polyDeL v t j := by
  unfold polyDeL
  split_ifs
  · rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Pi.smul_apply, smul_eq_mul, C_mul, mul_assoc]
  · simp

theorem polyDeL_deg {L : Type*} [Field L] {J K : ℕ} (hK : 1 ≤ K) (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : ℕ) : (polyDeL v t j).natDegree < K := by
  unfold polyDeL
  split_ifs with h
  · have : (∑ i : Fin K, C (v (t, ⟨j, h⟩, i)) * X ^ (i : ℕ)).natDegree ≤ K - 1 :=
      natDegree_sum_le_of_forall_le _ _ fun i _ =>
        (natDegree_C_mul_X_pow_le _ _).trans (by have := i.isLt; omega)
    omega
  · simp; omega

theorem polyDeL_coeff {L : Type*} [Field L] {J K : ℕ} (v : Fin 2 × Fin J × Fin K → L)
    (t : Fin 2) (j : Fin J) (i : Fin K) : (polyDeL v t j).coeff i = v (t, j, i) := by
  unfold polyDeL
  rw [dif_pos j.isLt, finsetSum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single i]
  · simp
  · intro b _ hb
    rw [if_neg]
    intro h
    exact hb (Fin.ext h.symm)
  · simp

/-- Appoint. L'application linéaire « inconnues ↦ coefficients des Q_k », sur un corps L. -/
noncomputable def appliQq {L : Type*} [Field L] (q : ℕ) (f : L[X]) (hf : f ≠ 0) (ℓ : ℕ) (e : L)
    (J K : ℕ) :
    (Fin 2 × Fin J × Fin K → L) →ₗ[L]
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → L) where
  toFun v x := (polyQq q f ℓ e J (polyDeL v 0) (polyDeL v 1) x.1).coeff x.2
  map_add' v w := by
    funext x
    have h0 : polyDeL (v + w) 0 = fun j => polyDeL v 0 j + polyDeL w 0 j :=
      funext fun j => polyDeL_add v w 0 j
    have h1 : polyDeL (v + w) 1 = fun j => polyDeL v 1 j + polyDeL w 1 j :=
      funext fun j => polyDeL_add v w 1 j
    simp only [Pi.add_apply]
    rw [h0, h1, polyQq_add q f hf ℓ e J _ _ _ _ _ x.1.isLt.le, coeff_add]
  map_smul' a v := by
    funext x
    have h0 : polyDeL (a • v) 0 = fun j => C a * polyDeL v 0 j :=
      funext fun j => polyDeL_smul a v 0 j
    have h1 : polyDeL (a • v) 1 = fun j => C a * polyDeL v 1 j :=
      funext fun j => polyDeL_smul a v 1 j
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [h0, h1, polyQq_C_mul q f hf ℓ e J _ _ _ _ x.1.isLt.le, coeff_C_mul]

/-- H9. -/
theorem existence_hasse : ExistenceHasse := by
  intro L _ q f ℓ e J K hf hJ hK hcond
  have hf0 : f ≠ 0 := by rintro rfl; simp at hf
  have hdim : Module.finrank L
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → L)
      < Module.finrank L (Fin 2 × Fin J × Fin K → L) := by
    rw [Module.finrank_fintype_fun_eq_card, Module.finrank_fintype_fun_eq_card, Fintype.card_sigma]
    simp only [Fintype.card_fin, Fintype.card_prod]
    rw [Fin.sum_univ_eq_sum_range (fun k => K + J - 1 + k * (f.natDegree - 1)) ℓ]
    calc _ < 2 * J * K := hcond
      _ = 2 * (J * K) := by ring
  obtain ⟨v, hvker, hv0⟩ :=
    Submodule.exists_mem_ne_zero_of_ne_bot
      (LinearMap.ker_ne_bot_of_finrank_lt (f := appliQq q f hf0 ℓ e J K) hdim)
  rw [LinearMap.mem_ker] at hvker
  have hrs : ∀ j, (polyDeL v 0 j).natDegree < K ∧ (polyDeL v 1 j).natDegree < K :=
    fun j => ⟨polyDeL_deg hK v 0 j, polyDeL_deg hK v 1 j⟩
  refine ⟨polyDeL v 0, polyDeL v 1, hrs, ?_, ?_⟩
  · obtain ⟨⟨t, j, i⟩, hx⟩ := Function.ne_iff.mp hv0
    refine ⟨j, j.isLt, ?_⟩
    have hc : (polyDeL v t j).coeff i ≠ 0 := by rw [polyDeL_coeff]; exact hx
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
        (lt_of_lt_of_le
          (degre_de_Qq L q f ℓ e J K (polyDeL v 0) (polyDeL v 1) k hf hJ hK hk.le hrs)
          (not_lt.mp hn))

/-- H13. -/
theorem un_signe_q : UnSigneq := by
  intro L _ _ _ f ℓ J K e hq hd hℓ hℓq hJ hK h2K hcond
  have hd1 : 1 ≤ f.natDegree := by obtain ⟨m, hm⟩ := hd; omega
  have hf : f ≠ 0 := by rintro rfl; simp at hd1
  obtain ⟨r, s, hrs, hex, hQ⟩ := existence_hasse L (Fintype.card L) f ℓ e J K hd1 hJ hK hcond
  have hF := non_nul_q L (Fintype.card L) f ℓ J K r s hq hd h2K hrs hex
  have hroots := racines_hasse L f ℓ J r s e hf hℓq hQ
  have hgain := pas_sept_compte (polyFq (Fintype.card L) f ℓ J r s)
    (Finset.univ.filter fun a : L => (f.eval a) ^ (Fintype.card L / 2) = e ∨ f.eval a = 0) ℓ
    (fun a ha => multiplicite_hasse L _ a ℓ hF (hroots a (Finset.mem_filter.mp ha).2))
  exact hgain.trans (degre_de_Fq L (Fintype.card L) f ℓ J K r s hJ hK hrs)

/-- Le théorème, sur tout corps fini de caractéristique impaire. -/
theorem borne_de_stepanov_corps : BorneDeStepanovCorps := by
  intro L _ _ f ℓ hF hd hℓ hlt
  classical
  have hp1 : Fintype.card L % 2 = 1 := FiniteField.odd_card_of_char_ne_two hF
  have hd1 : f.natDegree % 2 = 1 := Nat.odd_iff.mp hd
  obtain ⟨J, K, hJ, hK, h2K, hcond, hbound⟩ :=
    arithmetique (Fintype.card L) f.natDegree ℓ hp1 hd1 hℓ hlt
  have hℓq : ℓ ≤ Fintype.card L := by omega
  have hplus := un_signe_q L f ℓ J K 1 hp1 hd hℓ hℓq hJ hK h2K hcond
  have hmoins := un_signe_q L f ℓ J K (-1) hp1 hd hℓ hℓq hJ hK h2K hcond
  obtain ⟨c1, c2⟩ := comptage_q L f hF
  have hℓpos : (0 : ℝ) < ℓ := by exact_mod_cast hℓ
  have hTp : ((Finset.univ.filter fun a : L =>
        (f.eval a) ^ (Fintype.card L / 2) = 1 ∨ f.eval a = 0).card : ℝ)
      ≤ ((ℓ * f.natDegree + (K - 1) + (Fintype.card L / 2) * f.natDegree
          + Fintype.card L * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ) := by
    rw [le_div_iff₀ hℓpos]
    have := (Nat.cast_le (α := ℝ)).mpr hplus
    rw [Nat.cast_mul] at this
    linarith
  have hTm : ((Finset.univ.filter fun a : L =>
        (f.eval a) ^ (Fintype.card L / 2) = -1 ∨ f.eval a = 0).card : ℝ)
      ≤ ((ℓ * f.natDegree + (K - 1) + (Fintype.card L / 2) * f.natDegree
          + Fintype.card L * (J - 1) : ℕ) : ℝ) / (ℓ : ℝ) := by
    rw [le_div_iff₀ hℓpos]
    have := (Nat.cast_le (α := ℝ)).mpr hmoins
    rw [Nat.cast_mul] at this
    linarith
  have hN1 := congrArg (fun n : ℕ => (n : ℝ)) c1
  have hN2 := congrArg (fun n : ℕ => (n : ℝ)) c2
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat] at hN1 hN2
  have hZ : (0 : ℝ) ≤ ((Finset.univ.filter fun a : L => f.eval a = 0).card : ℝ) :=
    Nat.cast_nonneg _
  have hx1 : ((f.natDegree : ℝ) + 1) * (Fintype.card L : ℝ) / (ℓ : ℝ)
      = 2 * (((f.natDegree : ℝ) + 1) * (Fintype.card L : ℝ) / (2 * (ℓ : ℝ))) := by ring
  have hx2 : (f.natDegree : ℝ) * (ℓ : ℝ) * (Fintype.card L : ℝ)
        / ((Fintype.card L : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ))
      = 2 * ((f.natDegree : ℝ) * (ℓ : ℝ) * (Fintype.card L : ℝ)
        / (2 * ((Fintype.card L : ℝ) - (f.natDegree : ℝ) - (ℓ : ℝ)))) := by
    rw [← mul_div_assoc, mul_div_mul_left _ _ (two_ne_zero : (2 : ℝ) ≠ 0)]
  rw [abs_sub_le_iff]
  constructor <;> linarith

/-- Appoint. Sur un corps fini de caractéristique impaire, la courbe a au plus 2q points. -/
theorem points_le_deux_card {L : Type*} [Field L] [Fintype L] (f : L[X]) (hF : ringChar L ≠ 2) :
    Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} ≤ 2 * Fintype.card L := by
  classical
  obtain ⟨-, c2⟩ := comptage_q L f hF
  have hZT : (Finset.univ.filter fun a : L => f.eval a = 0).card
      ≤ (Finset.univ.filter fun a : L =>
          (f.eval a) ^ (Fintype.card L / 2) = -1 ∨ f.eval a = 0).card :=
    Finset.card_le_card fun a ha => by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha ⊢
      exact Or.inr ha
  omega

/-- Appoint. L'inégalité réelle de la forme nette : avec S = √Q, ℓ ≤ S < ℓ + 1, ℓ ≥ 5 et
25·D² < Q, le second membre du théorème vaut au plus 5·D·S. -/
theorem borne_reelle (D Q Lr S : ℝ) (hD : 1 ≤ D) (hSS : S * S = Q) (hS0 : 0 ≤ S)
    (hLS : Lr ≤ S) (hSL : S < Lr + 1) (hL5 : 5 ≤ Lr) (hDQ : 25 * D * D < Q) :
    2 * D + (D + 1) * Q / Lr + D * Lr * Q / (Q - D - Lr) ≤ 5 * D * S := by
  have hLpos : 0 < Lr := by linarith
  have hS5 : 5 ≤ S := le_trans hL5 hLS
  have hDS : 5 * D < S := by
    by_contra h
    push Not at h
    have := mul_self_le_mul_self hS0 h
    nlinarith
  have hDS0 : 0 ≤ D * S := mul_nonneg (by linarith) hS0
  have hT1 : 2 * D ≤ 2 / 5 * D * S := by
    have := mul_le_mul_of_nonneg_left hS5 (by linarith : (0 : ℝ) ≤ D)
    linarith
  have hS65 : S ≤ 6 / 5 * Lr := by linarith
  have hT2 : (D + 1) * Q / Lr ≤ 12 / 5 * D * S := by
    rw [div_le_iff₀ hLpos]
    have h1 : S * S ≤ 6 / 5 * Lr * S := mul_le_mul_of_nonneg_right hS65 hS0
    have h2 : D + 1 ≤ 2 * D := by linarith
    have h3 : (D + 1) * (S * S) ≤ (2 * D) * (6 / 5 * Lr * S) :=
      mul_le_mul h2 h1 (mul_self_nonneg S) (by linarith)
    rw [← hSS]
    linarith
  have hsum : D + Lr ≤ 6 / 5 * S := by linarith
  have h5S : 5 * S ≤ S * S := mul_le_mul_of_nonneg_right hS5 hS0
  have h4 : 4 * (D + Lr) ≤ Q := by linarith
  have hden : 0 < Q - D - Lr := by linarith
  have hT3 : D * Lr * Q / (Q - D - Lr) ≤ 4 / 3 * D * S := by
    rw [div_le_iff₀ hden]
    have hQ0 : 0 ≤ Q := by rw [← hSS]; exact mul_self_nonneg S
    have h5 : D * Lr * Q ≤ D * S * Q :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hLS (by linarith)) hQ0
    have h6 : 0 ≤ D * S * (Q - 4 * (D + Lr)) := mul_nonneg hDS0 (by linarith)
    nlinarith
  linarith

/-- La forme nette : |N − q| ≤ 5·d·√q. -/
theorem exposant_un_demi : ExposantUnDemi := by
  intro L _ _ f hF hd
  have hd1 : 1 ≤ f.natDegree := by obtain ⟨m, hm⟩ := hd; omega
  have hN2 := points_le_deux_card f hF
  have hQ0 : (0 : ℝ) ≤ (Fintype.card L : ℝ) := Nat.cast_nonneg _
  have hS0 : 0 ≤ Real.sqrt (Fintype.card L : ℝ) := Real.sqrt_nonneg _
  have hSS : Real.sqrt (Fintype.card L : ℝ) * Real.sqrt (Fintype.card L : ℝ)
      = (Fintype.card L : ℝ) := Real.mul_self_sqrt hQ0
  have hD1 : (1 : ℝ) ≤ (f.natDegree : ℝ) := by exact_mod_cast hd1
  by_cases hpetit : Fintype.card L ≤ 25 * f.natDegree * f.natDegree
  · have hN : (Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) ≤ 2 * (Fintype.card L : ℝ) := by
      exact_mod_cast hN2
    have hN0 : (0 : ℝ) ≤ (Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) := Nat.cast_nonneg _
    have hpr : (Fintype.card L : ℝ) ≤ 25 * (f.natDegree : ℝ) * (f.natDegree : ℝ) := by
      exact_mod_cast hpetit
    have hS : Real.sqrt (Fintype.card L : ℝ) ≤ 5 * (f.natDegree : ℝ) := by
      have h1 := Real.sqrt_le_sqrt hpr
      have h2 : (25 : ℝ) * (f.natDegree : ℝ) * (f.natDegree : ℝ)
          = (5 * (f.natDegree : ℝ)) * (5 * (f.natDegree : ℝ)) := by ring
      rw [h2, Real.sqrt_mul_self (by linarith)] at h1
      exact h1
    have hq : (Fintype.card L : ℝ) ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (Fintype.card L : ℝ) := by
      have := mul_le_mul_of_nonneg_right hS hS0
      linarith
    rw [abs_sub_le_iff]
    constructor <;> linarith
  · push Not at hpetit
    obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ, ℓ = Nat.sqrt (Fintype.card L) := ⟨_, rfl⟩
    have hsq1 : ℓ * ℓ ≤ Fintype.card L := by rw [hℓdef]; exact Nat.sqrt_le _
    have hsq2 : Fintype.card L < (ℓ + 1) * (ℓ + 1) := by rw [hℓdef]; exact Nat.lt_succ_sqrt _
    have h25 : 25 ≤ Fintype.card L := by nlinarith
    have hℓ5 : 5 ≤ ℓ := by rw [hℓdef]; exact Nat.le_sqrt.mpr (by omega)
    have hdℓ : f.natDegree ≤ ℓ := by
      by_contra h
      push Not at h
      have h' := Nat.mul_le_mul (Nat.succ_le_of_lt h) (Nat.succ_le_of_lt h)
      nlinarith
    have hlt : ℓ + f.natDegree < Fintype.card L := by nlinarith
    have hB := borne_de_stepanov_corps L f ℓ hF hd (by omega) hlt
    have hLS : (ℓ : ℝ) ≤ Real.sqrt (Fintype.card L : ℝ) := by
      rw [hℓdef]; exact Real.nat_sqrt_le_real_sqrt
    have hSL : Real.sqrt (Fintype.card L : ℝ) < (ℓ : ℝ) + 1 := by
      rw [hℓdef]; exact Real.real_sqrt_lt_nat_sqrt_succ
    have hR := borne_reelle (f.natDegree : ℝ) (Fintype.card L : ℝ) (ℓ : ℝ)
      (Real.sqrt (Fintype.card L : ℝ)) hD1 hSS hS0 hLS hSL (by exact_mod_cast hℓ5)
      (by exact_mod_cast hpetit)
    exact hB.trans hR

/-- La même, sur les corps `GaloisField p n`. -/
theorem sur_les_extensions : SurLesExtensions := by
  intro p _ n f hp hn hd
  let _ : Fintype (GaloisField p n) := Fintype.ofFinite _
  have hchar : ringChar (GaloisField p n) = p := ringChar.eq (GaloisField p n) p
  have hcard : Fintype.card (GaloisField p n) = p ^ n := by
    rw [← Nat.card_eq_fintype_card]; exact GaloisField.card p n hn
  have h := exposant_un_demi (GaloisField p n) f (by rw [hchar]; exact hp) hd
  rw [hcard] at h
  push_cast at h
  exact h

/-- Le nouveau théorème redonne l'ancien. -/
theorem redonne_le_cas_premier : RedonneLeCasPremier := by
  intro h p _ f ℓ hp hd hℓ hlt
  have hc : ringChar (ZMod p) ≠ 2 := by rw [ZMod.ringChar_zmod_n]; exact hp
  have := h (ZMod p) f ℓ hc hd hℓ (by rw [ZMod.card]; exact hlt)
  rw [ZMod.card] at this
  exact this

#print axioms regle_de_hasse
#print axioms degre_de_T
#print axioms linearite_de_T
#print axioms puissances_de_X
#print axioms aux_points_hasse
#print axioms multiplicite_hasse
#print axioms racines_hasse
#print axioms degre_de_Qq
#print axioms existence_hasse
#print axioms bloc_dominant_q
#print axioms non_nul_q
#print axioms degre_de_Fq
#print axioms un_signe_q
#print axioms comptage_q
#print axioms borne_de_stepanov_corps
#print axioms exposant_un_demi
#print axioms sur_les_extensions
#print axioms redonne_le_cas_premier

end Dossier
```

Sortie de Lean sur ce texte, en entier (`<volume>/journaux/stepanov3_final.log`) :
```
14:22:34
BorneDeStepanov : Prop
<volume>/appoint/stepanov/Stepanov3.lean:430:8: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:434:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:437:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:453:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:699:6: warning: `dif_pos` has been deprecated: Use `dite_eq_left` instead

Hint: Replace the deprecated name:
  d̵i̵f̵_̵p̵o̵s̵d̲i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:704:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1189:8: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1193:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1196:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1212:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1414:6: warning: `dif_pos` has been deprecated: Use `dite_eq_left` instead

Hint: Replace the deprecated name:
  d̵i̵f̵_̵p̵o̵s̵d̲i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov3.lean:1419:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
'Dossier.regle_de_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_T' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.linearite_de_T' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.puissances_de_X' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.aux_points_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.multiplicite_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.racines_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_Qq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.existence_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.bloc_dominant_q' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.non_nul_q' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_Fq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.un_signe_q' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.comptage_q' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.borne_de_stepanov_corps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.exposant_un_demi' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.sur_les_extensions' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.redonne_le_cas_premier' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 13.85 s
```
Les douze avertissements de dépréciation (`if_pos`, `if_neg`, `dif_pos`) ne sont pas des erreurs : Lean a accepté le fichier, code 0. Six viennent du texte de `Stepanov2.lean`, les six autres de `nb_racines_corps` et `polyDeL_coeff`, qui le recopient.

## 4. Étape 3 : pour finir

Dossier vérifié (`<volume>/journaux/stepanov3_etape3.log`) :
```
14:22:55
commit: 72fead102f663d5c7a407964a13dc0cf9d977207
status:
fin status
mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 20.26 s
```
Copie, mesurée hors du conteneur sans rien y changer :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
C'est la taille des fois précédentes (15 078 128 659 octets). Seul `New/Data/Magnitudes.lean` diffère, comme attendu.

## 5. Programmes et fichiers d'appoint

- `<volume>/appoint/stepanov/Etape1_s3.lean` : préambule de `Enonces.lean` et les deux commandes de l'étape 1.
- `<volume>/appoint/stepanov/Phrases.lean` : le texte de `Stepanov2.lean` et les énoncés, sans preuve.
- `<volume>/appoint/stepanov/Essai1.lean` à `Essai4.lean` : les fichiers des lots, dans leur dernière version, chacune acceptée.
- `<volume>/appoint/stepanov/Stepanov3.lean` : le fichier final.
- `<travail>/stepanov3/` :
  - les morceaux assemblés : `base.lean` (les 813 premières lignes de `Stepanov2.lean`), `enonces.lean` (extrait du bloc de code de la marche à suivre), `preuves1.lean` à `preuves4.lean`, `axiomes.lean` ;
  - `run.sh`, qui copie un fichier dans `<volume>/appoint/stepanov/` puis le fait lire par Lean avec `verifie_ro.sh` ;
  - `temps.txt`, les heures de début et de fin des lectures ;
  - `ecrire_rapport.py`, qui écrit ce rapport ;
  - `empreinte.txt`, `empreinte3.txt`, `sortie_etape3_copie.txt`.
- Journaux `<volume>/journaux/stepanov3_*.log` :
  - `etape0`, `etape1`, `phrases`, `etape3`, `final` ;
  - un par lecture d'essai : `essai1`, `essai1b`, `essai2`, `essai2b`, `essai3`, `essai4`.

## 6. Ce qui n'a pas été fait, écarts, surprises

- **Rien n'est resté non fait.**
- **Écart 1 : le temps n'est pas mesuré énoncé par énoncé.** Les preuves ont été écrites par lots, dans l'ordre demandé. Le tableau donne le temps du lot, avec ses heures.
- **Écart 2 : des brouillons avec erreurs.** Pendant les lots 1 et 2, le brouillon a eu des erreurs. Le dernier fichier qui se lisait sans erreur est resté intact à côté : `Phrases.lean`, puis `Essai1.lean`.
- **Écart 3 : un nouveau nom de fichier.** Le fichier de l'étape 1 s'appelle `Etape1_s3.lean`, pour ne pas écraser `Etape1.lean` de la dernière séance.
- **Surprise : `#comparaisons` n'a rien parcouru d'autre que l'énoncé lui-même** (section 2.1). C'est la façon dont la commande est écrite, mais le résultat (0 application) ne dit rien des deux lemmes que la preuve cite.
- **Surprise : la première lecture du lot 1 a duré 86,54 s**, contre 12 à 14 s pour toutes les autres. Je n'en connais pas la cause.
- **Surprise : presque tout est passé à la première lecture.** Seuls deux énoncés ont rencontré une erreur, H1 par ses appoints et H6, et toutes deux venaient de noms ou d'arguments de Mathlib. Aucune difficulté mathématique n'est apparue. H4, annoncé avec une récurrence de Vandermonde, est passé du premier coup sous cette forme.
- **Dans la sortie finale :** douze avertissements de dépréciation et la ligne `BorneDeStepanov : Prop` du `#check` hérité. Ils sont laissés tels quels.

Ce rapport dit lesquels des énoncés du plan sur les corps finis Lean a acceptés, et avec quelles preuves. Il ne démontre rien sur ζ, et il ne dit pas pourquoi le ½ est le bon exposant dans la preuve de novembre.
