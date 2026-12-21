# Stepanov en Lean, deuxième séance : treize énoncés, du polynôme auxiliaire au théorème

Rapport écrit le 21 décembre 2026 en suivant `stepanov_en_lean_2_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

**En bref.** Lean a accepté les treize énoncés et le théorème `borne_de_stepanov : BorneDeStepanov`, sans adapter aucun énoncé.
- Chacun des quatorze dépend seulement de `propext`, `Classical.choice` et `Quot.sound`.
- Le fichier final ne contient ni `sorry`, ni `axiom`, ni `native_decide`.
- Lean lit le fichier final en 11,75 s.
- La séance a tenu en une douzaine de minutes, loin des deux heures prévues.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/stepanov2_etape0.log`) :
```
10:42:49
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
duree 102.34 s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits de l'étape 1 en dépendent. Le fichier Lean de l'étape 2 n'en contient aucun extrait.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap. Aucun des trois réglages de l'étape 4 de la vérification n'est appliqué.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/stepanov/`.
- **Lectures Lean.** Toutes se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la recherche des noms dans `graphe.tsv`, la lecture des sources du dépôt et de Mathlib (pour vérifier le nom des lemmes) et la taille et le `diff -rq` de la copie.
- **Durées**, avec les heures de début lues en tête des journaux :
  - étape 0 : 102,34 s ;
  - étape 1 : 8,95 s ;
  - étape 2 : de 10:44:51 (première lecture des énoncés seuls) à 10:56:09 (lecture du fichier final), soit environ douze minutes en tout, dont les lectures de Lean (6 à 12 s chacune) ;
  - étape 3 : 7,13 s.

Dans les sorties recopiées, le chemin `/travail/appoint/...` vu du conteneur est écrit `<volume>/appoint/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : deux énoncés de la preuve de novembre

Le fichier `<volume>/appoint/stepanov/Etape1.lean` reprend les 203 premières lignes de `Enonces.lean`, jusqu'à « -- Étape 1 » exclu, sans changement (vérifié par `cmp`). Il se termine par ces quatre commandes :
```
#fiche Data.norm_detCharAt_diagN_le
#comparaisons Data.norm_detCharAt_diagN_le
#fiche Data.name_lastColDatum_mem_raises
#comparaisons Data.name_lastColDatum_mem_raises
```
**Noms.** Les deux noms existent tels quels dans `graphe.tsv`, chacun sur une seule ligne :
- nom donné `Data.norm_detCharAt_diagN_le` / nom trouvé `Data.norm_detCharAt_diagN_le` (module `New.Columns.TwistedHeckeType`) ;
- nom donné `Data.name_lastColDatum_mem_raises` / nom trouvé `Data.name_lastColDatum_mem_raises` (même module).

Sortie de Lean, telle quelle (`<volume>/journaux/stepanov2_etape1.log`) :
```
10:44:31
@@FICHE Data.norm_detCharAt_diagN_le	thm	New.Columns.TwistedHeckeType	lignes 31-41
@@CHECK
Data.norm_detCharAt_diagN_le {P : Parameters} (D : Data P) (ϑ : D.TameChar) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N] {i : ℕ} (hi : i ≤ 2 * D.m) (k j : ℕ) (S : Finset (FinPlace D.E)) :
  ‖ιₚ ↑((IsSplitLevel.detCharAt (AutChar.baseChange (D.chainChar ϑ i)) k) (IsSplitLevel.diagN (D.InitIndex j) S))‖ ≤
    ↑D.N ^ (2 * ↑D.f * D.b)
@@DOC
(aucun)
@@FINFICHE
@@CMP Data.norm_detCharAt_diagN_le : 0 applications, dont 0 retenues ; déclarations parcourues : 14

@@FINCMP
@@FICHE Data.name_lastColDatum_mem_raises	thm	New.Columns.TwistedHeckeType	lignes 43-74
@@CHECK
Data.name_lastColDatum_mem_raises {P : Parameters} (D : Data P) (ϑ : D.TameChar) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N] (x : Data.Translations) {j : ℕ} (hj : j < D.m) :
  (IsSplitLevel.name (IsSplitLevel.lastColDatum IsSplitLevel.lastBasisVector)) (Data.translateDatum x j) ∈
    (Data.liftKernel ϑ j).raises 1 1 (↑D.N ^ (↑D.f * D.b))
@@DOC
For ι : ℂ → ℂ_N and j < m, cut the j-th datum of x by the indicator of integral matrices
with last column ≡ the last basis vector at the primes `Data.nonInducedPlaces`. Its kernel
multiplies ι-gauges by at most N^{fb}. 
@@FINFICHE
@@CMP Data.name_lastColDatum_mem_raises : 1 applications, dont 1 retenues ; déclarations parcourues : 57
@@APP Data.le_of_hasLogBound	dans Data.name_lastColDatum_mem_raises	retenue : oui	instance de m : non	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (57 car.) 2 * ↑(numInfPlaces (P.E D.s)) * (↑(D.n D.m) * ↑(D.n D.m))
  G  = (10 car.) ↑D.f * D.b
  l  = (203 car.) (if true = true then 2 else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
  ((5.5 * D.logX + if true = true then 12 else 0) + (5.5 * D.logX + if true = true then 12 else 0))
  l' = (78 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) + D.logB
@@FINCMP
code 0
duree 8.95 s
```
**Les sources**, recopiées de `src/New/Columns/TwistedHeckeType.lean` (Apache 2.0).

Lignes 31 à 41, `Data.norm_detCharAt_diagN_le` :
```lean
lemma Data.norm_detCharAt_diagN_le {i} (hi : i ≤ 2 * D.m) k j S : ‖ιₚ (detCharAt
  (D.chainChar ϑ i).baseChange k (l.diagN (D.InitIndex j) S))‖ ≤ D.N ^ (2 * D.f * D.b) := by
  grw [norm_detCharAt_diagN_anti (n' := InitIndex _ j) bot_le, ← atPlaces_embedGL (diagN ..)]
  simp [detCharAt, -atPlaces_embedGL]
  erw [D.hasWeight_liftChar.norm_padic_eq_prod ιₚ _ (unitary _).one_mem.2,
    ← G.det_of_supportedOn (s := 1) disjoint_star
    (embedGL_mem_supportedOn _), mul_right_comm, rpow_mul_natCast (by simp), ← Finset.prod_const]
  gcongr
  erw [G.det_snd, ← star_star (det _), adeleExtension_star, ← det_conjTranspose,
    ← U.inv_val_eq_conjTranspose, RingHom.map_det, congr($(adeleExtension_map_diagN ..)⁻¹.1.det)]
  split <;> grw [← D.w_le_two_mul_b hi τ] <;> simp [norm_p_eq_inv, NeZero.one_le, one_le_pow₀]
```
Lignes 43 à 74, `Data.name_lastColDatum_mem_raises`, avec son commentaire `/-- … -/` (lignes 43 à 45), compris dans les lignes données par la fiche :
```lean
/-- For ι : ℂ → ℂ_N and j < m, cut the j-th datum of x by the indicator of integral matrices
with last column ≡ the last basis vector at the primes `Data.nonInducedPlaces`. Its kernel
multiplies ι-gauges by at most N^{fb}. -/
lemma Data.name_lastColDatum_mem_raises x {j} (hj : j < D.m) :
  l.name (lastColDatum lastBasisVector) (translateDatum x j) ∈ (liftKernel ϑ j).raises 1 1
  (D.N ^ (D.f * D.b)) := let q := algebraMap (𝓞 P.K) (_ ⧸ (D.inducedPlace 1).1)
  have z x : q x = 0 ↔ ‖ιₚ x‖ < 1 := phi_algebraMap .. ▸ eq_zero_iff_mem.trans (mem_placeOfEmb ..)
  have ⟨c, _⟩ := mem_multiples_of_prime_card (g' :=
    q (c₀ _)) (by apply q_eq_of_modEq_one D.N_modEq_one (p_mem_inducedPlace ..)) one_ne_zero
  let a := c₀ P.d - c
  have o : 1 ≤ ‖ιₚ (star ↑a * P.d)‖ := by simpa using (z (star a * P.d)).2.mt (by simp [a]; grind
    [two_mul, map_sqrtNegDInt_sq q, (FinPlace.charP_quotient _ (D.p_mem_inducedPlace 1)).1,
    not_dvd_N₁_mul_d_of_modEq_one D.N_modEq_one])
  have ⟨𝔪, hS, hm⟩ :=
    exists_modulus_places_eq (ι := D.nonInducedPlaces) (w := (↑)) (by simp [star_notMem])
  have := (congrArg _ (by simp [IsSplitLevel.name, lastColDatum,
    IsSplitLevel.liftFn_eq_residueDatum, ← _root_.liftFn_eq_residueDatum hS, *]; rfl)).subst
    ((isAdmissibleComb_name _ 𝔪 (q := 1) (B := 0) (hm (by simpa using IsSplitLevel.natCast_mem)) (by
    grind [one_mem, zero_mem]) id rfl ⟨algebraMap (𝓞 D.E) _ (star (algebraMap _ _ a)), by
    simpa [eq_zero_iff_mem] using hm (by
      simp; simp [nonInducedPlaces, inducedPlace]; intro; erw [phi_algebraMap]; grind [map_natCast])
    ⟩).smul_mem (by simp) fun _ e ↦
    finHeisOp_mem_standardData (fun i w _ ↦ by simpa [one_notMem] using! e i w) (by
    erw [hS, Space.projOn_finHeisOp _ (by simp [intVacuum]), boxIndicator_apply]; split <;> simp
    use Submodule.subset_span ⟨_, fun i w _ ↦ mul_mem (w.coe_algebraMap_mem _ _
      (algebraMap _ _ a)) (idem_mul_mem_Ô.1 (by tauto) w (by simp_all [l.4])), rfl⟩))
  (inv_smul_smul₀ (by simp [NeZero.ne]) _).subst
    (Kernel.smul_mem_raises _ (mem_raises_of_standardData (by norm_num [·, a] at o) this) (by
  grw [norm_star_piG_le_one, ← o, absNorm_span_natCast, RingOfIntegers.rank,
    finrank_eq_two_mul_card_infinitePlace, ← pow_mul]
  simp [norm_p_eq_inv, ← rpow_natCast, ↓card_X, D.N_prime.one_lt]
  grw [D.n_mono hj, n_mono _ hj.le]; use D.le_of_hasLogBound))
```
**Comptes.**
- `Data.norm_detCharAt_diagN_le` : **0 application**, donc 0 retenue ; 14 déclarations parcourues.
- `Data.name_lastColDatum_mem_raises` : **1 application, 1 retenue** ; 57 déclarations parcourues.
  - C'est `Data.le_of_hasLogBound`, retenue par l'indicateur « F ou G cite m » (instance de m : non ; ϱ : non).
  - F = 2·numInfPlaces·(n m · n m) et G = f·b. l et l' sont recopiés plus haut.
  - Dans la source, elle sert à la dernière ligne (74), `use D.le_of_hasLogBound`.

## 3. Étape 2 : les treize énoncés

### 3.1 Le tableau

Les énoncés ont d'abord été lus seuls, sans preuve (`Phrases.lean` : les sept briques, `BorneDeStepanov`, les trois définitions et les treize énoncés). Lean les a acceptés comme phrases du premier coup, code 0 et aucun message (`<volume>/journaux/stepanov2_phrases.log`).

Les preuves ont ensuite été écrites en trois lots, dans l'ordre demandé :
- lot 1 : E5, E1, E2, E3, E4, E6, E8, E10 ;
- lot 2 : E13, E12 ;
- lot 3 : E9, E7, E11, puis le théorème.

Chaque lot a été ajouté à la fin du fichier précédent, qui se lisait sans erreur, et relu en entier par Lean jusqu'à n'avoir plus d'erreur. Le temps d'un lot va de la dernière lecture réussie à la lecture réussie qui le clôt. Il comprend l'écriture, les corrections et les lectures.

| Énoncé | Résultat | Lot (temps du lot) | Lectures par Lean | Lignes de la preuve | Se sert de |
|---|---|---|---|---|---|
| E1 `RegleIteree` (`regle_iteree`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 16 (lignes 273–288 du fichier final) | `pas_trois_regle` (par les appoints `f_fois_derivee_g` et `deux_ne_zero`) |
| E2 `DeriveeDeF` (`derivee_de_F`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 6 (lignes 300–305 du fichier final) | E1 ; `pas_trois_puissances` (par l'appoint `iteree_fois_puissance`) |
| E3 `AuxPoints` (`aux_points`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 8 (lignes 308–315 du fichier final) | E2 ; `pas_quatre_fermat` |
| E4 `RacinesDeF` (`racines_de_F`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 6 (lignes 318–323 du fichier final) | E3 |
| E5 `DegreDeLaSuite` (`degre_de_la_suite`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 26 (lignes 234–259 du fichier final) | aucun |
| E6 `DegreDeQ` (`degre_de_Q`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 24 (lignes 326–349 du fichier final) | E5 |
| E7 `Existence` (`existence`) | démontré | 3 (10:52:34 → 10:55:45, environ 3 min) | 2 | 33 (lignes 732–764 du fichier final) | E6 ; appoints `suite_add`, `suite_C_mul`, `polyQ_add`, `polyQ_C_mul`, `polyDe`, `polyDe_add`, `polyDe_smul`, `polyDe_deg`, `polyDe_coeff`, `appliQ` |
| E8 `BlocDominant` (`bloc_dominant`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 2 | 48 (lignes 352–399 du fichier final) | aucun |
| E9 `NonNul` (`non_nul`) | démontré | 3 (10:52:34 → 10:55:45, environ 3 min) | 1 | 68 (lignes 567–634 du fichier final) | E8 |
| E10 `DegreDeF` (`degre_de_F`) | démontré | 1 (10:44:51 → 10:49:59, environ 5 min) | 1 | 21 (lignes 402–422 du fichier final) | aucun |
| E11 `UnSigne` (`un_signe`) | démontré | 3 (10:52:34 → 10:55:45, environ 3 min) | 1 | 10 (lignes 767–776 du fichier final) | E4, E7, E9, E10 ; `gain_de_stepanov` |
| E12 `Arithmetique` (`arithmetique`) | démontré | 2 (10:50:09 → 10:52:34, environ 2 min 30 s) | 2 | 65 (lignes 500–564 du fichier final) | aucun |
| E13 `Comptage` (`comptage`) | démontré | 2 (10:50:09 → 10:52:34, environ 2 min 30 s) | 2 | 33 (lignes 465–497 du fichier final) | `pas_un` ; appoints `deux_ne_zero`, `nb_racines`, `compte_points` |
| théorème `BorneDeStepanov` (`borne_de_stepanov`) | démontré | 3 (10:52:34 → 10:55:45, environ 3 min) | 3 | 35 (lignes 779–813 du fichier final) | E11 (deux fois, e = 1 et e = −1), E12, E13 |

Le nombre de lignes compte la ligne `theorem` et la preuve. Les numéros sont ceux du fichier final recopié en 3.5. Les heures sont celles des journaux.

**Ce qui a été corrigé avant la lecture réussie.** Dans chaque cas, la preuve a changé ; l'énoncé, jamais.
- **E8**, essai 1 : `natDegree_mul_X_pow hJ` est refusé, car à ce commit de Mathlib l'exposant est un argument explicite. Corrigé en `natDegree_mul_X_pow _ hJ`.
- **E3**, essai 1 : un avertissement seulement. `eval_finset_sum` est déprécié et remplacé par `eval_finsetSum`.
- **E13**, essai 1 : deux `simp` laissaient les buts `¬1 = -1` et `¬-1 = 1`. Je leur ai donné le fait `1 ≠ -1`, déjà démontré dans la preuve.
- **E12**, essai 1 : « No goals ». `field_simp` fermait déjà le but, et le `ring` qui suivait a été retiré.
- **E7**, essai 1 : Lean ne devinait pas l'application linéaire dans `LinearMap.ker_ne_bot_of_finrank_lt`. Je l'ai donnée : `(f := appliQ p f ℓ e J K)`.
- **Théorème** :
  - essai 1 : `linarith` échoue. Il lui manque les égalités entre (d + 1)·p/ℓ et 2·((d + 1)·p/(2ℓ)), et entre d·ℓ·p/(p − d − ℓ) et 2·(d·ℓ·p/(2(p − d − ℓ))). Je les ai ajoutées (`hx1`, `hx2`) ;
  - essai 2 : `ring` démontre `hx1` mais pas `hx2`. `hx2` est réécrite avec `mul_div_assoc` et `mul_div_mul_left` ;
  - essai 3 : accepté.
- J'ai aussi remplacé `push_neg`, que ce Lean signale comme remplacé, par `push Not` (E9).

### 3.2 Énoncés adaptés

**Aucun.** Les trois définitions et les treize énoncés sont recopiés de la marche à suivre caractère pour caractère. Le programme l'a vérifié : le bloc de code de la marche à suivre figure tel quel dans le fichier final.

### 3.3 Énoncés non démontrés

**Aucun.** Le théorème est donc `borne_de_stepanov : BorneDeStepanov`, sans hypothèse. `borne_de_stepanov_si` n'a pas lieu d'être.

### 3.4 Les lemmes et définitions d'appoint

Ils sont dans le fichier final, entre les énoncés et les preuves qui s'en servent. Leur énoncé :

- `deux_ne_zero` (lignes 224–231) :
```lean
theorem deux_ne_zero (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) : (2 : ZMod p) ≠ 0
```
- `f_fois_derivee_g` (lignes 262–270) :
```lean
theorem f_fois_derivee_g (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (f : (ZMod p)[X]) :
    f * derivative (f ^ (p / 2)) = C (-(2 : ZMod p)⁻¹) * (derivative f * f ^ (p / 2))
```
- `iteree_fois_puissance` (lignes 291–297) :
```lean
theorem iteree_fois_puissance (p : ℕ) [Fact p.Prime] (H : (ZMod p)[X]) (j k : ℕ) :
    derivative^[k] (H * X ^ (p * j)) = derivative^[k] H * X ^ (p * j)
```
- `nb_racines` (lignes 425–455) :
```lean
theorem nb_racines (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (c : ZMod p) :
    (Finset.univ.filter fun y : ZMod p => y ^ 2 = c).card
      = if c = 0 then 1 else if c ^ (p / 2) = 1 then 2 else 0
```
- `compte_points` (lignes 458–462) :
```lean
theorem compte_points (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) :
    Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1}
      = ∑ x : ZMod p, (Finset.univ.filter fun y : ZMod p => y ^ 2 = f.eval x).card
```
- `suite_add` (lignes 637–641) :
```lean
theorem suite_add {p : ℕ} (f : (ZMod p)[X]) (c : ZMod p) (r r' : (ZMod p)[X]) (k : ℕ) :
    suite f c (r + r') k = suite f c r k + suite f c r' k
```
- `suite_C_mul` (lignes 644–648) :
```lean
theorem suite_C_mul {p : ℕ} (f : (ZMod p)[X]) (c a : ZMod p) (r : (ZMod p)[X]) (k : ℕ) :
    suite f c (C a * r) k = C a * suite f c r k
```
- `polyQ_add` (lignes 651–656) :
```lean
theorem polyQ_add (p : ℕ) (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J : ℕ)
    (r s r' s' : ℕ → (ZMod p)[X]) (k : ℕ) :
    polyQ p f ℓ e J (fun j => r j + r' j) (fun j => s j + s' j) k
      = polyQ p f ℓ e J r s k + polyQ p f ℓ e J r' s' k
```
- `polyQ_C_mul` (lignes 659–663) :
```lean
theorem polyQ_C_mul (p : ℕ) (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J : ℕ)
    (r s : ℕ → (ZMod p)[X]) (a : ZMod p) (k : ℕ) :
    polyQ p f ℓ e J (fun j => C a * r j) (fun j => C a * s j) k = C a * polyQ p f ℓ e J r s k
```
- `polyDe` (lignes 666–668) :
```lean
noncomputable def polyDe {p J K : ℕ} (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : ℕ) :
    (ZMod p)[X]
```
- `polyDe_add` (lignes 670–676) :
```lean
theorem polyDe_add {p J K : ℕ} (v w : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : ℕ) :
    polyDe (v + w) t j = polyDe v t j + polyDe w t j
```
- `polyDe_smul` (lignes 678–684) :
```lean
theorem polyDe_smul {p J K : ℕ} (a : ZMod p) (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2)
    (j : ℕ) : polyDe (a • v) t j = C a * polyDe v t j
```
- `polyDe_deg` (lignes 686–694) :
```lean
theorem polyDe_deg {p J K : ℕ} (hK : 1 ≤ K) (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2)
    (j : ℕ) : (polyDe v t j).natDegree < K
```
- `polyDe_coeff` (lignes 696–707) :
```lean
theorem polyDe_coeff {p J K : ℕ} (v : Fin 2 × Fin J × Fin K → ZMod p) (t : Fin 2) (j : Fin J)
    (i : Fin K) : (polyDe v t j).coeff i = v (t, j, i)
```
- `appliQ` (lignes 710–729) :
```lean
noncomputable def appliQ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]) (ℓ : ℕ) (e : ZMod p) (J K : ℕ) :
    (Fin 2 × Fin J × Fin K → ZMod p) →ₗ[ZMod p]
      ((Σ k : Fin ℓ, Fin (K + J - 1 + (k : ℕ) * (f.natDegree - 1))) → ZMod p)
```

Deux appoints ne sont pas des énoncés mais des objets, qui servent à E7 :
- `polyDe` fabrique les r_j et les s_j à partir d'un vecteur d'inconnues ;
- `appliQ` est l'application linéaire « inconnues ↦ coefficients des Q_k d'indice < K + J − 1 + k·(d − 1) ».

### 3.5 Le texte final du fichier, en entier

`<volume>/appoint/stepanov/Stepanov2.lean`, 830 lignes. Il se compose ainsi :
- le texte de `Stepanov.lean` accepté la dernière fois, sans ses `#print axioms` ni son `end Dossier` (vérifié par `cmp`). Il garde son `#check @BorneDeStepanov` ;
- le texte donné ;
- les preuves ;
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
```

Sortie de Lean sur ce texte, en entier (`<volume>/journaux/stepanov2_final.log`) :
```
10:56:09
BorneDeStepanov : Prop
<volume>/appoint/stepanov/Stepanov2.lean:430:8: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov2.lean:434:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov2.lean:437:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov2.lean:453:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov2.lean:699:6: warning: `dif_pos` has been deprecated: Use `dite_eq_left` instead

Hint: Replace the deprecated name:
  d̵i̵f̵_̵p̵o̵s̵d̲i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov2.lean:704:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
'Dossier.regle_iteree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.derivee_de_F' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.aux_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.racines_de_F' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_la_suite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_Q' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.existence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.bloc_dominant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.non_nul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.degre_de_F' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.un_signe' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.arithmetique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.comptage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.borne_de_stepanov' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 11.75 s
```
Les six avertissements de dépréciation (`if_pos`, `if_neg`, `dif_pos`) ne sont pas des erreurs : Lean a accepté le fichier, code 0.

## 4. Étape 3 : pour finir

Dossier vérifié (`<volume>/journaux/stepanov2_etape3.log`) :
```
10:56:33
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
duree 7.13 s
```
Copie, mesurée hors du conteneur sans rien y changer :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
C'est la taille des fois précédentes (15 078 128 659 octets). Seul `New/Data/Magnitudes.lean` diffère, comme attendu.

## 5. Programmes et fichiers d'appoint

- `<volume>/appoint/stepanov/Etape1.lean` : préambule de `Enonces.lean` et les quatre commandes de l'étape 1.
- `<volume>/appoint/stepanov/Phrases.lean` : les énoncés seuls, sans preuve.
- `<volume>/appoint/stepanov/Essai1.lean`, `Essai2.lean`, `Essai3.lean` : les fichiers des lots, dans leur dernière version, chacune acceptée.
- `<volume>/appoint/stepanov/Stepanov2.lean` : le fichier final.
- `<travail>/stepanov2/` :
  - les morceaux assemblés : `base.lean`, `base_final.lean`, `enonces.lean` (extrait du bloc de code de la marche à suivre), `preuves1.lean`, `preuves2.lean`, `preuves3.lean` ;
  - `run.sh`, qui copie un fichier dans `<volume>/appoint/stepanov/` puis le fait lire par Lean avec `verifie_ro.sh` ;
  - `ecrire_rapport.py`, qui écrit ce rapport ;
  - `sortie_etape3_copie.txt`.
- Journaux `<volume>/journaux/stepanov2_*.log` :
  - `etape0`, `etape1`, `phrases`, `etape3`, `final` ;
  - un par lecture d'essai : `essai1`, `essai1b`, `essai1c`, `essai2`, `essai2b`, `essai3`, `essai3b`, `essai3c`.

## 6. Ce qui n'a pas été fait, écarts, surprises

- **Rien n'est resté non fait.**
- **Écart 1 : des lots plutôt qu'un énoncé à la fois.** Les preuves ont été écrites par lots. L'ordre demandé est respecté dans chaque lot et d'un lot à l'autre.
- **Écart 2 : des brouillons qui ne se lisaient pas sans erreur.** Pendant chaque lot, le brouillon a eu des erreurs. Le dernier fichier qui se lisait sans erreur est resté intact à côté : `Phrases.lean`, puis `Essai1.lean`, puis `Essai2.lean`.
- **Écart 3 : le temps n'est pas mesuré énoncé par énoncé.** Le tableau donne le temps du lot.
- **Surprise : presque tout est passé à la première lecture.** Neuf sur quatorze (les treize énoncés et le théorème) sont passés à la première lecture de leur lot, et aucune difficulté mathématique n'est apparue. Les corrections portaient toutes sur des noms ou des arguments de Mathlib, ou sur des tactiques.
- **Surprise : E7 a été parmi les plus simples à faire accepter.** La marche à suivre l'annonçait comme le plus long. Sa preuve fait bien partie des longues, mais elle n'a demandé qu'une correction.
- **Dans la sortie finale :** six avertissements de dépréciation (`if_pos`, `if_neg`, `dif_pos`) et la ligne `BorneDeStepanov : Prop` du `#check` hérité. Ils sont laissés tels quels.
- **Ce que le rapport ne dit pas.** Il dit seulement que Lean accepte ces preuves de ces énoncés à ce commit de Mathlib. Il ne dit pas si `BorneDeStepanov`, telle qu'elle est écrite, est la meilleure forme de la borne. Il ne dit pas non plus si elle est celle dont la suite du dossier a besoin.

Ce rapport dit lesquels des treize énoncés du plan de Stepanov Lean a acceptés, et avec quelles preuves. Il ne démontre rien sur ζ, et il ne dit pas pourquoi le ½ est le bon exposant dans la preuve de novembre.
