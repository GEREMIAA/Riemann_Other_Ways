# Ce que comparent les cinq contraintes, et la borne basse de m

Rapport écrit le 20 décembre 2026 en suivant `nommer_les_cinq_comparaisons_pour_claude_code.md`, parties A et B.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/cinq_etape0.log`) :
```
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

real	1m18,598s
user	0m0,055s
sys	0m0,077s
```
- Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence Apache 2.0 (`LICENSE`, `NOTICE` : « Copyright 2026 Anthropic, PBC »). Les extraits recopiés ici en dépendent.
- Image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 de la vérification ; podman sans droits d'administrateur ; `--network none` à chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise (seules `HOME`, `ELAN_HOME`, `PATH`, `LEAN_NUM_THREADS=8` sont posées dans le conteneur) ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `taskset -c 0-7`. Rien téléchargé, aucune image tirée.
- Partie A : l'étape 0 a tourné avec le lanceur habituel. Les commandes Lean des étapes 1 et 2 ont tourné avec **le volume entier en lecture seule** (`lake env lean`, rien reconstruit). Partie B : le volume est en lecture seule, avec `<volume>/essai_chaine` monté en écriture par-dessus, comme la dernière fois.
- Lectures de sources et de journaux **hors du conteneur**, en lecture seule (programmes Python ci-dessous, `python3 -I`).
- Durées : étape 0 1 min 19 s ; Lean des étapes 1 et 2 : 10 s et 6 s ; étape 6 : 59 s (essai raté) puis 54 s ; passe 1 12 min 30 s ; passe 2 18 s ; relevé 3 s ; fiches et contrôle final 5 s chacun. La partie B a duré environ 15 minutes, sous le plafond de deux heures.

## 2. Partie A

### Étape 1 : ce que Lean compare

**Ordre des arguments, vérifié par `#check`** (début de `cinq_lean.log`). Il est conforme au rapport précédent : `P, D, F, G, l, l'` puis les deux instances et la preuve de `l < l'` pour `le_`/`lt_of_hasLogBound` ; `P, D, l, l', A, B` puis les deux instances et la preuve pour `nat_le_`/`nat_lt_of_hasLogBound`. La preuve est un `autoParam`.
```
@Data.le_of_hasLogBound : ∀ {P : Parameters} (D : Data P) {F G l l' : ℝ} [D.HasLogUpper F l] [D.HasLogLower G l'],
  autoParam (l < l') _auto_104✝ → F ≤ G
@Data.lt_of_hasLogBound : ∀ {P : Parameters} (D : Data P) {F G l l' : ℝ} [D.HasLogUpper F l] [D.HasLogLower G l'],
  autoParam (l < l') _auto_101✝ → F < G
@Data.nat_le_of_hasLogBound : ∀ {P : Parameters} (D : Data P) {l l' : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l]
  [D.HasLogLower (↑B) l'], autoParam (l < l') _auto_110✝ → A ≤ B
@Data.nat_lt_of_hasLogBound : ∀ {P : Parameters} (D : Data P) {l l' : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l]
  [D.HasLogLower (↑B) l'], autoParam (l < l') _auto_107✝ → A < B
theorem Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue : ∀ {P : Parameters} (D : Data P) {u : Bool},
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0) :=
fun {P} D {u} =>
  Data.HasLogBound.of_mem_Icc (Real.exp (D.logX / 2)) (2 * Real.exp (D.logX / 2)) D.m_mem
    (Bool.casesOn (motive := fun t =>
      u = t →
        if u = true then (if true = true then 2 else 0) + D.logX / 2 ≤ D.logX / 2 + if u = true then 2 else 0
        else (D.logX / 2 + if u = true then 2 else 0) ≤ D.logX / 2)
      u (fun h => Eq.symm h ▸ Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue._proof_1 D)
      (fun h => Eq.symm h ▸ Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue._proof_2 D) (Eq.refl u))
```
**La commande** `#comparaisons` (fichier `<volume>/appoint/cinq/Cinq.lean`, texte complet au §4). Elle part de la déclaration, puis suit de proche en proche les constantes citées dont un composant de nom commence par `_` ou par `match_` (les auxiliaires). Dans chaque terme de preuve, elle parcourt avec `Lean.Meta.transform`, qui **remplace les variables liées par des variables libres**. Aucune variable ne s'affiche sous la forme `#0` ou `#1` ; les variables liées sans nom s'affichent comme `x_0`. Pour chaque application d'une des quatre règles (au moins 8 arguments), elle affiche la règle, la déclaration ou l'auxiliaire où elle se trouve, et `F`, `G`, `l`, `l'` par `ppExpr`, chacun avec sa longueur réelle et coupé à 1 500 caractères. Elle indique aussi si l'une des deux instances **cite directement** `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (règle : `Expr.getUsedConstants` de l'argument d'instance ; une instance qui passe par une autre instance, comme celle de `k` ou de `n m`, ne compte pas).

**Comptes**, d'après les lignes `@@DECL` :

| déclaration | appel signalé | applications | avec l'instance de m (recopiées) | écartées | déclarations parcourues |
|-|-|-|-|-|-|
| `Data.weylNormSq_Bmu_le` | `LocalStatement.lean:226` | 6 | 2 | 4 | 43 |
| `Data.sum_allowedLoss_mul_log_le` | `SizeEstimates.lean:103` | 3 | 1 | 2 | 27 |
| `exists_isFitFamily` | `FitTwistsExist.lean:53` | 7 | 3 | 4 | 90 |
| `Data.heightLe_inv_ratio` | `HeckeValueHeight.lean:174` | 5 | 2 | 3 | 97 |
| `normSqAt_comparisonForm_le` | `ComparisonForms.lean:158` | 2 | 1 | 1 | 67 |
| `Data.lineMultiplier_integral_and_small` | `LineArithmetic.lean:73` | 8 | 7 | 1 | 107 |
| **total** | | 31 | 16 | 15 | |

Les applications retenues, en entier (sortie de Lean telle quelle, coupée à 1 500 caractères par grandeur ou exposant, longueur réelle entre parenthèses). Les applications écartées ne sont pas recopiées. La ligne `@@CONSTS_NEW` liste les constantes des modules `New.*` (et `Parameters.*`, qui en font partie) citées par `F` ou `G` des applications retenues.
#### Data.weylNormSq_Bmu_le
```
@@DECL Data.weylNormSq_Bmu_le : 6 applications, dont 2 avec l'instance de m ; déclarations parcourues : 43
@@APP Data.le_of_hasLogBound	dans Data.weylNormSq_Bmu_le	instance de m : oui
  F  = (64 car.) Real.log (↑(2 * D.a) + 1) - Real.log (P.bigOmega D.s / ↑D.gProd)
  G  = (4 car.) ↑D.m
  l  = (678 car.) max
    (max (99 + Real.log D.logB)
        (max
            (max ((if true = true then ↑2 else 0) + (D.logB + D.logX + if true = true then 1 else 0)) 0 +
              if true = true then 1 else 0)
            (-(max ((if false = true then ↑2 else 0) + (D.logB + D.logX + if false = true then 1 else 0)) 0 +
                if false = true then 1 else 0)) -
          99 * D.logB) +
      1)
    (max (99 + Real.log D.logB)
        (max ((if true = true then 0 else -13 * D.logX) + -((if false = true then 22 else 20) * D.logB))
            (-((if false = true then 0 else -13 * D.logX) + -((if true = true then 22 else 20) * D.logB))) -
          99 * D.logB) +
      1) +
  1
  l' = (42 car.) D.logX / 2 + if false = true then 2 else 0
@@APP Data.le_of_hasLogBound	dans Data.weylNormSq_Bmu_le	instance de m : oui
  F  = (550 car.) Real.exp (D.logX * 70) + ↑D.a * ↑(Fintype.card D.Φ) * ↑D.m * √D.b * (1 + ↑D.a)⁻¹ * 2 +
                  ↑(Fintype.card D.Φ) * D.b * Real.log ↑D.N * 2 +
                ↑(Fintype.card D.Φ) * ↑D.m ^ 2 * √D.b * ↑D.h₂ ^ 2 +
              ↑(Fintype.card D.Φ) * ↑D.m ^ 2 * ↑D.b₁ +
            ↑(Fintype.card D.Φ) * ↑D.m ^ 2 * ↑D.b₂ +
          D.b * ↑D.m * 2 +
        ↑D.m * Real.exp (D.logX * 30) * 2 -
      ↑D.m * ∑ x, Real.log ↑(D.w 0 x).factorial +
    ↑D.m * ∑ x, Real.log (P.bigOmega D.s * (↑D.gProd)⁻¹) * ↑(D.w 0 x) +
  Real.exp (D.logX * 60) * 2
  G  = (39 car.) ↑D.a * ↑(Fintype.card D.Φ) * D.logB ^ 3
  l  = (3826 car., coupé à 1500) max
    (max
        (max
            (max
                (max
                    (max
                        (max
                            (max
                                (max
                                    (max (D.logX * 70)
                                        ((D.logB + D.logX + if true = true then 1 else 0) +
                                                  (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                                                (D.logX / 2 + if true = true then 2 else 0) +
                                              D.logB / 2 +
                                            -(max 0 (D.logB + D.logX + if false = true then 1 else 0) +
                                                if false = true then 1 else 0) +
                                          if true = true then 2 else 0) +
                                      if true = true then 1 else 0)
                                    ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) + D.logB +
                                        (D.logX / 2 + Real.log D.logB + if true = true then 32 else 0) +
                                      if true = true then 2 else 0) +
                                  if true = true then 1 else 0)
                                ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                                      ↑2 * (D.logX / 2 + if true = true then 2 else 0) +
               …
  l' = (150 car.) (D.logB + D.logX + if false = true then 1 else 0) +
    (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
  ↑3 * Real.log D.logB
@@CONSTS_NEW 19 : [Data.E,
 Data.N,
 Data.a,
 Data.b,
 Data.b₁,
 Data.b₂,
 Data.gProd,
 Data.h₂,
 Data.instNumberFieldE,
 Data.logB,
 Data.logX,
 Data.m,
 Data.s,
 Data.w,
 Data.Φ,
 Parameters.E,
 Parameters.bigOmega,
 Parameters.instFieldE,
 Parameters.instNumberFieldE]
```
#### Data.sum_allowedLoss_mul_log_le
```
@@DECL Data.sum_allowedLoss_mul_log_le : 3 applications, dont 1 avec l'instance de m ; déclarations parcourues : 27
@@APP Data.le_of_hasLogBound	dans Data.sum_allowedLoss_mul_log_le	instance de m : oui
  F  = (37 car.) 4 * ↑D.m * ↑D.f * D.b * Real.log ↑D.N
  G  = (54 car.) 3 * ↑D.f * ↑D.a * D.logB ^ 2 * D.logX₁ * 2 / ↑(1, 0).1
  l  = (233 car.) (if true = true then 4 else 0) + (D.logX / 2 + if true = true then 2 else 0) +
      (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
    D.logB +
  (D.logX / 2 + Real.log D.logB + if true = true then 32 else 0)
  l' = (301 car.) ((if false = true then 3 else 0) + (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
          (D.logB + D.logX + if false = true then 1 else 0) +
        ↑2 * Real.log D.logB +
      Real.log D.logX₁ +
    if false = true then 2 else 0) +
  -if true = true then ↑(1, 0).1 else 0
@@CONSTS_NEW 8 : [Data.N, Data.a, Data.b, Data.f, Data.logB, Data.logX₁, Data.m, Data.allowedLoss._proof_2]
```
#### exists_isFitFamily
```
@@DECL exists_isFitFamily : 7 applications, dont 3 avec l'instance de m ; déclarations parcourues : 90
@@APP Data.nat_le_of_hasLogBound	dans exists_isFitFamily	instance de m : oui
  F  = (1 car.) 1
  G  = (3 car.) D.m
  l  = (29 car.) if true = true then ↑1 else 0
  l' = (42 car.) D.logX / 2 + if false = true then 2 else 0
@@APP Data.le_of_hasLogBound	dans exists_isFitFamily	instance de m : oui
  F  = (258 car.) ↑D.h₂ ^ 27 *
  (Real.log ↑Data.chosenGroupOrder + 1 / 2 / (1 / 2) ^ 2 +
    Real.log
      (2 ^ (4 * (D.cycloConductor + D.t + 3) ^ 27) *
        (2 ^ (2 * numInfPlaces D.E) * (NumberField.rootDiscr D.E ^ numInfPlaces D.E) ^ 2) ^ (2 * numInfPlaces D.E + 1)))
  G  = (8 car.) D.B₀ / 2
  l  = (2017 car., coupé à 1500) ↑27 * (40 * D.logX + if true = true then 25 else 0) +
  (max
      (max (32 * D.logX) ((0 + -if false = true then 2 else 0) + -(↑2 * (0 + -if true = true then 2 else 0))) +
        if true = true then 1 else 0)
      (max
          ((if true = true then ↑4 else 0) +
              ↑27 *
                (max
                    (max
                        ((if true = true then ↑P.N₀ else 0) +
                            (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) +
                          if true = true then ↑P.d else 0)
                        (5 * D.logX + if true = true then 8 else 0) +
                      if true = true then 1 else 0)
                    (if true = true then ↑3 else 0) +
                  if true = true then 1 else 0) +
            (max (99 + Real.log D.logB)
                (max (if true = true then 2 else 0) (-if false = true then 2 else 0) - 99 * D.logB) +
              1))
          ((max ((if true = true then ↑2 else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0))
                (if true = true then ↑1 else 0) +
              if true = true then 1 else 0) +
            (max
                ((if true = true then ↑2 else 0) +
                    (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                  (max (99 + Real.log D.logB)
                      (max (if true = true then 2 else 0) (-if false = true then 2 else 0) - 99 * D.logB) +
                    1))
             …
  l' = (292 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)) +
  -if true = true then 2 else 0
@@APP Data.le_of_hasLogBound	dans exists_isFitFamily	instance de m : oui
  F  = (206 car.) 4 *
  (↑D.f *
    (10 ^ 6 *
      (↑D.m / ↑D.k *
        (↑D.b₁ * Real.log ↑D.gProd +
          Real.log (↑(2 * D.b₁).factorial * ((↑D.b₁ + 30 * ↑D.h₂ ^ 3) ^ (30 * D.h₂ ^ 3 + 30 * D.h₂ ^ 3)) ^ D.h₂ ^ 3)))))
  G  = (8 car.) D.B₀ / 2
  l  = (2114 car., coupé à 1500) (if true = true then 4 else 0) +
  ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
    ((↑6 * if true = true then 10 else 0) +
      ((D.logX / 2 + if true = true then 2 else 0) + -(5 * D.logX + if false = true then 3 else -2) +
        (max
            ((D.logB + if true = true then 2 else -2) +
              (max (99 + Real.log D.logB)
                  (max ((if true = true then 22 else 20) * D.logB) (-((if false = true then 22 else 20) * D.logB)) -
                    99 * D.logB) +
                1))
            (max
                ((if true = true then ↑2 else 0) + (D.logB + if true = true then 2 else -2) +
                  (max (99 + Real.log D.logB)
                      (max ((if true = true then ↑2 else 0) + (D.logB + if true = true then 2 else -2))
                          (-((if false = true then ↑2 else 0) + (D.logB + if false = true then 2 else -2))) -
                        99 * D.logB) +
                    1))
                (↑3 * (40 * D.logX + if true = true then 25 else 0) +
                  ((max ((if true = true then ↑30 else 0) + ↑3 * (40 * D.logX + if true = true then 25 else 0))
                        ((if true = true then ↑30 else 0) + ↑3 * (40 * D.logX + if true = true then 25 else 0)) +
                      if true = true then 1 else 0) +
                    (max (99 + Real.log D.logB)
                        (max
                            (max (D.logB + if true = true then 2 else -2)
                             …
  l' = (292 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)) +
  -if true = true then 2 else 0
@@CONSTS_NEW 17 : [Data.B₀,
 Data.E,
 Data.b₁,
 Data.chosenGroupOrder,
 Data.cycloConductor,
 Data.f,
 Data.gProd,
 Data.h₂,
 Data.instNumberFieldE,
 Data.k,
 Data.m,
 Data.s,
 Data.t,
 Parameters.instFieldE,
 crudeUnit._proof_1,
 loss._proof_1,
 rowBudget._proof_4]
```
#### Data.heightLe_inv_ratio
```
@@DECL Data.heightLe_inv_ratio : 5 applications, dont 2 avec l'instance de m ; déclarations parcourues : 97
@@APP Data.lt_of_hasLogBound	dans Data.heightLe_inv_ratio	instance de m : oui
  F  = (61 car.) D.x ^ 34 + (D.x ^ 34 + (↑D.f * ↑D.m / ↑D.k * D.b + D.x ^ 34))
  G  = (4 car.) D.B₀
  l  = (430 car.) max (↑34 * D.logX)
    (max (↑34 * D.logX)
        (max
            ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                  (D.logX / 2 + if true = true then 2 else 0) +
                -(5 * D.logX + if false = true then 3 else -2) +
              D.logB)
            (↑34 * D.logX) +
          if true = true then 1 else 0) +
      if true = true then 1 else 0) +
  if true = true then 1 else 0
  l' = (252 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
      (D.logB + D.logX + if false = true then 1 else 0) +
    ↑3 * Real.log D.logB +
  -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2))
@@APP Data.le_of_hasLogBound	dans Data.heightLe_inv_ratio	instance de m : oui
  F  = (9 car.) D.x ^ 999
  G  = (4 car.) D.B₀
  l  = (13 car.) ↑999 * D.logX
  l' = (252 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
      (D.logB + D.logX + if false = true then 1 else 0) +
    ↑3 * Real.log D.logB +
  -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2))
@@CONSTS_NEW 6 : [Data.B₀, Data.b, Data.f, Data.k, Data.m, Data.x]
```
#### normSqAt_comparisonForm_le
```
@@DECL normSqAt_comparisonForm_le : 2 applications, dont 1 avec l'instance de m ; déclarations parcourues : 67
@@APP Data.le_of_hasLogBound	dans normSqAt_comparisonForm_le	instance de m : oui
  F  = (646 car.) 3 * (↑(Fintype.card (NumberField.InfinitePlace D.E)) * ((↑D.r + 5 * ↑D.r) * ((↑D.r + 5 * ↑D.r) * ↑D.h))) ^ 2 +
  (2 *
      (↑(Fintype.card (NumberField.InfinitePlace D.E)) *
          ((2 * ↑D.m + ↑D.m) * (↑D.b₁ + (↑D.b₂ + (↑D.h + ↑D.m * ↑D.h))) +
            (↑D.r + 5 * ↑D.r) * ((↑D.r + 5 * ↑D.r) * ↑D.h)) *
        Real.log ↑D.gProd) +
    (D.b +
      (2 * ((2 * ↑D.m + ↑D.m) * ((↑D.r + (9 * ↑D.m + 1)) * (2 * ↑(numInfPlaces (P.E D.s)) * (2 * Real.log ↑D.gProd)))) +
        (2 * D.b +
          (2 * (↑(Fintype.card D.Φ) * (↑D.h₂ * (2 * ↑D.m * (6 * ↑D.m + 1)))) +
            (2 * D.b + (2 * D.b + 2 * Real.log ↑Data.chosenGroupOrder)))))))
  G  = (11 car.) ↑D.r * D.B₀
  l  = (4694 car., coupé à 1500) max
    ((if true = true then 3 else 0) +
      ↑2 *
        ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
          ((max (5 * D.logX + if true = true then 3 else 0)
                ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
              if true = true then 1 else 0) +
            ((max (5 * D.logX + if true = true then 3 else 0)
                  ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
                if true = true then 1 else 0) +
              (40 * D.logX + if true = true then 27 else 0)))))
    (max
        ((if true = true then 2 else 0) +
          ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
              (max
                  ((max ((if true = true then 2 else 0) + (D.logX / 2 + if true = true then 2 else 0))
                        (D.logX / 2 + if true = true then 2 else 0) +
                      if true = true then 1 else 0) +
                    (max (D.logB + if true = true then 2 else -2)
                        (max (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0)
                            (max (40 * D.logX + if true = true then 27 else 0)
                                ((D.logX / 2 + if true = true then 2 else 0) +
                                  (40 * D.logX + if true = true then 27 else 0)) +
                              if true = true then 1 else 0) +
                          if true = true then 1 else 0)…
  l' = (309 car.) (5 * D.logX + if false = true then 3 else 0) +
  ((11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)))
@@CONSTS_NEW 18 : [Data.B₀,
 Data.E,
 Data.b,
 Data.b₁,
 Data.b₂,
 Data.chosenGroupOrder,
 Data.gProd,
 Data.h,
 Data.h₂,
 Data.instNumberFieldE,
 Data.m,
 Data.r,
 Data.s,
 Data.Φ,
 Parameters.E,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instNumberFieldE]
```
#### Data.lineMultiplier_integral_and_small
```
@@DECL Data.lineMultiplier_integral_and_small : 8 applications, dont 7 avec l'instance de m ; déclarations parcourues : 107
@@APP Data.nat_le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (63 car.) 31 * D.m * (Finset.univ.card * (D.b₁ + D.b₂ + D.h + D.m * D.h))
  G  = (7 car.) D.gProd
  l  = (580 car.) (if true = true then ↑31 else 0) + (D.logX / 2 + if true = true then 2 else 0) +
  ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
    (max
        (max
            (max (D.logB + if true = true then 2 else -2) (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0) +
              if true = true then 1 else 0)
            (40 * D.logX + if true = true then 27 else 0) +
          if true = true then 1 else 0)
        ((D.logX / 2 + if true = true then 2 else 0) + (40 * D.logX + if true = true then 27 else 0)) +
      if true = true then 1 else 0))
  l' = (42 car.) (if false = true then 22 else 20) * D.logB
@@APP Data.nat_le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (13 car.) 2 * D.m + D.m
  G  = (11 car.) 2 * D.n D.m
  l  = (164 car.) max ((if true = true then ↑2 else 0) + (D.logX / 2 + if true = true then 2 else 0))
    (D.logX / 2 + if true = true then 2 else 0) +
  if true = true then 1 else 0
  l' = (82 car.) (if false = true then ↑2 else 0) + (5.5 * D.logX + if false = true then 12 else 0)
@@APP Data.nat_le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (3 car.) D.m
  G  = (11 car.) 2 * D.n D.m
  l  = (41 car.) D.logX / 2 + if true = true then 2 else 0
  l' = (82 car.) (if false = true then ↑2 else 0) + (5.5 * D.logX + if false = true then 12 else 0)
@@APP Data.le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (87 car.) 6 * (↑P.N₀ * ↑(towerDeg D.s) * ↑P.d) * (↑(numInfPlaces (P.E D.s)) * (6 * ↑D.m + 1)) ^ 2
  G  = (12 car.) ↑D.gProd ^ 4
  l  = (396 car.) (if true = true then 6 else 0) +
    ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) +
      if true = true then ↑P.d else 0) +
  ↑2 *
    ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
      (max ((if true = true then 6 else 0) + (D.logX / 2 + if true = true then 2 else 0)) 0 +
        if true = true then 1 else 0))
  l' = (49 car.) ↑4 * ((if false = true then 22 else 20) * D.logB)
@@APP Data.nat_le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (13 car.) 2 * D.m + D.m
  G  = (7 car.) D.n D.m
  l  = (164 car.) max ((if true = true then ↑2 else 0) + (D.logX / 2 + if true = true then 2 else 0))
    (D.logX / 2 + if true = true then 2 else 0) +
  if true = true then 1 else 0
  l' = (45 car.) 5.5 * D.logX + if false = true then 12 else 0
@@APP Data.nat_le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (3 car.) D.m
  G  = (7 car.) D.n D.m
  l  = (41 car.) D.logX / 2 + if true = true then 2 else 0
  l' = (45 car.) 5.5 * D.logX + if false = true then 12 else 0
@@APP Data.le_of_hasLogBound	dans Data.lineMultiplier_integral_and_small	instance de m : oui
  F  = (576 car.) 2 * (Real.log ↑Data.chosenGroupOrder + Real.log ↑Data.chosenGroupOrder) +
  2 *
    (D.x ^ 30 +
      (D.x ^ 30 +
        (D.x₁ + D.x₁ +
          (D.x₁ + 2 * (2 * ↑(numInfPlaces (P.E D.s)) * (2 * ↑D.m + ↑D.m) ^ 2) * Real.log ↑D.gProd +
            (↑(31 * D.m * (Finset.univ.card * (D.b₁ + D.b₂ + D.h + D.m * D.h))) * 3 * 2 * Real.log ↑D.gProd / 2 +
              9 *
                    (31 * ↑D.m *
                      (↑(Fintype.card (NumberField.InfinitePlace D.E)) * (↑D.b₁ + ↑D.b₂ + ↑D.h + ↑D.m * ↑D.h))) *
                  Real.log ↑D.gProd /
                2)))))
  G  = (11 car.) ↑D.r * D.B₀
  l  = (4477 car., coupé à 1500) max ((if true = true then 2 else 0) + (max (32 * D.logX) (32 * D.logX) + if true = true then 1 else 0))
    ((if true = true then 2 else 0) +
      (max (↑30 * D.logX)
          (max (↑30 * D.logX)
              (max (max D.logX₁ D.logX₁ + if true = true then 1 else 0)
                  (max
                      (max D.logX₁
                          ((if true = true then 2 else 0) +
                              ((if true = true then 2 else 0) +
                                  (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                                ↑2 *
                                  (max ((if true = true then 2 else 0) + (D.logX / 2 + if true = true then 2 else 0))
                                      (D.logX / 2 + if true = true then 2 else 0) +
                                    if true = true then 1 else 0)) +
                            (max (99 + Real.log D.logB)
                                (max ((if true = true then 22 else 20) * D.logB)
                                    (-((if false = true then 22 else 20) * D.logB)) -
                                  99 * D.logB) +
                              1)) +
                        if true = true then 1 else 0)
                      (max
                          ((((if true = true then ↑31 else 0) + (D.logX / 2 + if true = true then 2 else 0) +
                                    ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                            …
  l' = (309 car.) (5 * D.logX + if false = true then 3 else 0) +
  ((11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)))
@@CONSTS_NEW 21 : [towerDeg,
 Data.B₀,
 Data.E,
 Data.b₁,
 Data.b₂,
 Data.chosenGroupOrder,
 Data.gProd,
 Data.h,
 Data.instNumberFieldE,
 Data.m,
 Data.n,
 Data.r,
 Data.s,
 Data.x,
 Data.x₁,
 Parameters.E,
 Parameters.N₀,
 Parameters.d,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instNumberFieldE]
```
Remarque, sans interprétation : à `weylNormSq_Bmu_le`, `exists_isFitFamily` et ailleurs, certaines applications retenues ont `m` du côté **droit** (`G = ↑D.m` ou `B = D.m`, avec `l' = D.logX / 2 + if false = true then 2 else 0`) : c'est la borne **basse** de m qui y sert. D'autres ont `m` dans `F`, avec la borne haute.

### Étape 2 : les grandeurs nommées

**2.1** Constantes des modules `New.*` qui figurent dans `F` ou `G` des applications retenues : **39** (union des six listes `@@CONSTS_NEW` ; plafond 40). Pour chacune : `#fiche` (sorte, module, lignes, documentation) et `#print` coupé à 25 lignes (journal `cinq_lean2.log`, fichier `Cinq2.lean`). Quatre sont des auxiliaires fabriqués (`_proof_N`), sans position dans la source ; Lean affiche pour elles un avertissement, recopié aussi.

- `Data.B₀`
```
@@FICHE Data.B₀	def	New.Selmer.FitTwists	lignes 249-250
@@DOC The budget for congruences B₀ = f·a·(log b)³/(mk), a = `Data.a`. 
@@FINDOC
@[reducible] def Data.B₀ : {P : Parameters} → Data P → ℝ :=
fun {P} D => D.budget / (↑D.m * ↑D.k)
```
- `Data.E`
```
@@FICHE Data.E	def	New.Data.AdmissibleData	lignes 60-62
@@DOC The field E = K(ζ), ζ a primitive root of unity of order N₁ = 3^c 2^s N₀, for the exponent s
of the data. 
@@FINDOC
@[reducible] def Data.E : {P : Parameters} → Data P → Type :=
fun {P} D => P.E D.s
```
- `Data.N`
```
@@FICHE Data.N	def	New.Seesaw.IndexTypes	lignes 143-146
@@DOC The level: a chosen prime N ≡ 1 mod M_ω² with log N ∈ [λ, λ + √(log b)], where λ =
`Data.logLevelTarget` and M_ω = `Parameters.Mω`. 
@@FINDOC
def Data.N : {P : Parameters} → Data P → ℕ :=
fun {P} D => ⋯.choose
```
- `Data.a`
```
@@FICHE Data.a	def	New.Data.AdmissibleData	lignes 100-101
@@DOC The number a: the least multiple of N₁ that is at least xb, with x and b scales of the data. 
@@FINDOC
def Data.a : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.roundUp (D.x * D.b)
```
- `Data.allowedLoss._proof_2`
```
@@FICHE Data.allowedLoss._proof_2	thm	New.Columns.SizeEstimates	lignes ?-?
@@DOC (aucun)
@@FINDOC
Cinq2.lean:66:7: warning: `Data.allowedLoss._proof_2` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
theorem Data.allowedLoss._proof_2 : (3 + 1).AtLeastTwo :=
Nat.instAtLeastTwoHAddOfNat 3
Cinq2.lean:67:7: warning: `Data.allowedLoss._proof_2` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
```
- `Data.b`
```
@@FICHE Data.b	def	New.Data.AdmissibleData	lignes 57-58
@@DOC The scale b = exp(logB) of the data, which store its logarithm logB. 
@@FINDOC
@[reducible] def Data.b : {P : Parameters} → Data P → ℝ :=
fun {P} D => Real.exp D.logB
```
- `Data.b₁`
```
@@FICHE Data.b₁	def	New.Data.AdmissibleData	lignes 103-105
@@DOC The least multiple of N₁ that is at least a/x; it is the weight w₀⁻ (`Data.w` less h₂, at j = 0)
at thick places. 
@@FINDOC
def Data.b₁ : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.roundUp (↑D.a / D.x)
```
- `Data.b₂`
```
@@FICHE Data.b₂	def	New.Data.AdmissibleData	lignes 107-109
@@DOC The least multiple of N₁ that is at least a/x₁; the weight w₀⁻ (`Data.w` less h₂, at j = 0) at
places that are not thick. 
@@FINDOC
def Data.b₂ : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.roundUp (↑D.a / D.x₁)
```
- `Data.chosenGroupOrder`
```
@@FICHE Data.chosenGroupOrder	def	New.Data.ChosenPlaceLevels	lignes 34-36
@@DOC The product, over the chosen places w of E (those above g₀ and those above g₁), of the
orders of the groups GL_{rt}(𝔽_w), 𝔽_w the residue field. 
@@FINDOC
def Data.chosenGroupOrder : {P : Parameters} → {D : Data P} → ℕ :=
fun {P} {D} => Nat.card ((x : (i : Fin 2) × D.ChosenPlace i) → GL (Fin (D.r * D.t)) (ResField (D.chosen x)))
```
- `Data.cycloConductor`
```
@@FICHE Data.cycloConductor	def	New.Data.AdmissibleData	lignes 74-75
@@DOC The natural number N₁d; the field E embeds in the cyclotomic field of that order. 
@@FINDOC
@[reducible] protected def Data.cycloConductor : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.N₁ * P.d
```
- `Data.f`
```
@@FICHE Data.f	def	New.Data.AdmissibleData	lignes 71-72
@@DOC The number of infinite places of the field E attached to the data. 
@@FINDOC
@[reducible] def Data.f : {P : Parameters} → Data P → ℕ :=
fun {P} D => numInfPlaces D.E
```
- `Data.gProd`
```
@@FICHE Data.gProd	def	New.Data.AdmissibleData	lignes 123-124
@@DOC The product g = g₀g₁ of the two primes of the data. 
@@FINDOC
def Data.gProd : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.g 0 * D.g 1
```
- `Data.h`
```
@@FICHE Data.h	def	New.Data.AdmissibleData	lignes 94-95
@@DOC The gap h = 2h₂, twice the half-gap h₂ = r⁸ of the data. 
@@FINDOC
def Data.h : {P : Parameters} → Data P → ℕ :=
fun {P} D => 2 * D.h₂
```
- `Data.h₂`
```
@@FICHE Data.h₂	def	New.Data.AdmissibleData	lignes 90-92
@@DOC The natural number h₂ = r⁸, with r the rank in the data; it is half of the gap between
successive weights. 
@@FINDOC
def Data.h₂ : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.r ^ 8
```
- `Data.instNumberFieldE`
```
@@FICHE Data.instNumberFieldE	thm	New.Data.AdmissibleData	lignes 62-62
@@DOC (aucun)
@@FINDOC
theorem Data.instNumberFieldE : ∀ {P : Parameters} (D : Data P), NumberField D.E :=
fun {P} D => Data.instNumberFieldE._proof_1 D
```
- `Data.k`
```
@@FICHE Data.k	def	New.Data.AdmissibleData	lignes 80-82
@@DOC The rank k = r − m + 1 formed from the numbers r and m of the data, as a natural number: (r
+ 1) − m with truncated subtraction. 
@@FINDOC
def Data.k : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.r + 1 - D.m
```
- `Data.logB`
```
@@FICHE Data.logB	def	New.Data.AdmissibleData	lignes 25-25
@@DOC `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale. 
@@FINDOC
@[reducible] def Data.logB : {P : Parameters} → Data P → ℝ :=
fun P self => self.2
```
- `Data.logX`
```
@@FICHE Data.logX	def	New.Data.AdmissibleData	lignes 25-25
@@DOC `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale. 
@@FINDOC
@[reducible] def Data.logX : {P : Parameters} → Data P → ℝ :=
fun P self => self.1
```
- `Data.logX₁`
```
@@FICHE Data.logX₁	def	New.Data.AdmissibleData	lignes 25-25
@@DOC `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale. 
@@FINDOC
@[reducible] def Data.logX₁ : {P : Parameters} → Data P → ℝ :=
fun P self => self.3
```
- `Data.m`
```
@@FICHE Data.m	def	New.Data.AdmissibleData	lignes 25-25
@@DOC (aucun)
@@FINDOC
@[reducible] def Data.m : {P : Parameters} → Data P → ℕ :=
fun P self => self.5
```
- `Data.n`
```
@@FICHE Data.n	def	New.Data.AdmissibleData	lignes 115-116
@@DOC The rank n_j = k + j(t + 1). 
@@FINDOC
def Data.n : {P : Parameters} → Data P → ℕ → ℕ :=
fun {P} D j => D.k + j * (D.t + 1)
```
- `Data.r`
```
@@FICHE Data.r	def	New.Data.AdmissibleData	lignes 25-25
@@DOC (aucun)
@@FINDOC
@[reducible] def Data.r : {P : Parameters} → Data P → ℕ :=
fun P self => self.6
```
- `Data.s`
```
@@FICHE Data.s	def	New.Data.AdmissibleData	lignes 25-25
@@DOC (aucun)
@@FINDOC
@[reducible] def Data.s : {P : Parameters} → Data P → ℕ :=
fun P self => self.4
```
- `Data.t`
```
@@FICHE Data.t	def	New.Data.AdmissibleData	lignes 84-85
@@DOC The natural number t = 5r, where r is the rank in the data. 
@@FINDOC
def Data.t : {P : Parameters} → Data P → ℕ :=
fun {P} D => 5 * D.r
```
- `Data.w`
```
@@FICHE Data.w	def	New.Data.AdmissibleData	lignes 129-131
@@DOC The weight w_j(σ) = w_j⁻(σ) + h₂ at the infinite place σ, with h₂ half the gap h and
w_j⁻(σ) = b₁ + jh if σ is thick, b₂ + jh if not. 
@@FINDOC
def Data.w : {P : Parameters} → (D : Data P) → ℕ → D.Φ → ℕ :=
fun {P} D j σ => (if σ ∈ D.thick then D.b₁ else D.b₂) + j * D.h + D.h₂
```
- `Data.x`
```
@@FICHE Data.x	def	New.Data.AdmissibleData	lignes 51-52
@@DOC The scale x = exp(logX) of the data, which store its logarithm logX. 
@@FINDOC
@[reducible] def Data.x : {P : Parameters} → Data P → ℝ :=
fun {P} D => Real.exp D.logX
```
- `Data.x₁`
```
@@FICHE Data.x₁	def	New.Data.AdmissibleData	lignes 54-55
@@DOC The scale x₁ = exp(logX₁) of the data, which store its logarithm logX₁. 
@@FINDOC
@[reducible] def Data.x₁ : {P : Parameters} → Data P → ℝ :=
fun {P} D => Real.exp D.logX₁
```
- `Data.Φ`
```
@@FICHE Data.Φ	def	New.Data.AdmissibleData	lignes 64-66
@@DOC The set of infinite places of the field E of the data; it is a group, identified with
(ℤ/N₁)^× and with Gal(E/K). 
@@FINDOC
@[reducible] protected def Data.Φ : {P : Parameters} → Data P → Type :=
fun {P} D => NumberField.InfinitePlace D.E
```
- `Parameters.E`
```
@@FICHE Parameters.E	def	New.Data.Different	lignes 77-79
@@DOC The field E = K(ζ) obtained from K by adjoining a primitive root of unity ζ of order N₁ =
3^c 2^s N₀. 
@@FINDOC
def Parameters.E : Parameters → ℕ → Type :=
fun P s => CyclotomicField (P.N₁ s) ↥P.K
```
- `Parameters.N₀`
```
@@FICHE Parameters.N₀	def	New.Data.Different	lignes 24-24
@@DOC (aucun)
@@FINDOC
@[reducible] def Parameters.N₀ : Parameters → ℕ :=
fun self => self.1
```
- `Parameters.bigOmega`
```
@@FICHE Parameters.bigOmega	def	New.Data.Different	lignes 85-87
@@DOC The real number Ω = exp(γ − Re L′/L(1, χ_K))·2π/rd_E, with γ Euler's constant and rd_E the
root discriminant of E. 
@@FINDOC
def Parameters.bigOmega : Parameters → ℕ → ℝ :=
fun P s => Real.exp (chowlaSelbergConst P.d) * (2 * Real.pi / NumberField.rootDiscr (P.E s))
```
- `Parameters.d`
```
@@FICHE Parameters.d	def	New.Data.Different	lignes 24-24
@@DOC (aucun)
@@FINDOC
@[reducible] def Parameters.d : Parameters → ℕ :=
fun self => self.2
```
- `Parameters.instCMTypeE`
```
@@FICHE Parameters.instCMTypeE	def	New.Data.Different	lignes 144-146
@@DOC The embeddings over `K`. 
@@FINDOC
@[instance_reducible] def Parameters.instCMTypeE : (P : Parameters) → (s : ℕ) → CMType (P.E s) :=
fun P s =>
  { toNumberField := ⋯, toIsCMField := ⋯, Φ := fun v => (IsAlgClosed.lift.comp ↑((P.galOfPlace s) v)).toRingHom,
    mk_Φ := ⋯ }
```
- `Parameters.instFieldE`
```
@@FICHE Parameters.instFieldE	def	New.Data.Different	lignes 79-79
@@DOC (aucun)
@@FINDOC
@[instance_reducible] def Parameters.instFieldE : (P : Parameters) → (s : ℕ) → Field (P.E s) :=
fun P s =>
  { zero := Parameters.instFieldE._aux_1 P s, add := Parameters.instFieldE._aux_3 P s, add_assoc := ⋯, zero_add := ⋯,
    add_zero := ⋯, nsmul := Parameters.instFieldE._aux_8 P s, nsmul_zero := ⋯, nsmul_succ := ⋯, add_comm := ⋯,
    one := Parameters.instFieldE._aux_13 P s, mul := Parameters.instFieldE._aux_15 P s, mul_assoc := ⋯, one_mul := ⋯,
    mul_one := ⋯, npow := Parameters.instFieldE._aux_20 P s, npow_zero := ⋯, npow_succ := ⋯, zero_mul := ⋯,
    mul_zero := ⋯, left_distrib := ⋯, right_distrib := ⋯, natCast := Parameters.instFieldE._aux_28 P s,
    natCast_zero := ⋯, natCast_succ := ⋯, neg := Parameters.instFieldE._aux_32 P s,
    sub := Parameters.instFieldE._aux_34 P s, zsmul := Parameters.instFieldE._aux_36 P s, sub_eq_add_neg := ⋯,
    zsmul_zero' := ⋯, zsmul_succ' := ⋯, zsmul_neg' := ⋯, neg_add_cancel := ⋯,
    intCast := Parameters.instFieldE._aux_43 P s, intCast_ofNat := ⋯, intCast_negSucc := ⋯, mul_comm := ⋯,
    inv := Parameters.instFieldE._aux_48 P s, div := Parameters.instFieldE._aux_50 P s,
    zpow := Parameters.instFieldE._aux_52 P s, div_eq_mul_inv := ⋯, zpow_zero' := ⋯, zpow_succ' := ⋯, zpow_neg' := ⋯,
    toNontrivial := ⋯, nnratCast := Parameters.instFieldE._aux_59 P s, ratCast := Parameters.instFieldE._aux_61 P s,
    mul_inv_cancel := ⋯, inv_zero := ⋯, nnratCast_def := ⋯, nnqsmul := Parameters.instFieldE._aux_66 P s,
    nnqsmul_def := ⋯, ratCast_def := ⋯, qsmul := Parameters.instFieldE._aux_70 P s, qsmul_def := ⋯ }
```
- `Parameters.instNumberFieldE`
```
@@FICHE Parameters.instNumberFieldE	thm	New.Data.Different	lignes 79-79
@@DOC (aucun)
@@FINDOC
theorem Parameters.instNumberFieldE : ∀ (P : Parameters) (s : ℕ), NumberField (P.E s) :=
fun P s => Parameters.instNumberFieldE._proof_1 P s
```
- `crudeUnit._proof_1`
```
@@FICHE crudeUnit._proof_1	thm	New.Selmer.AptTupleDefs	lignes ?-?
@@DOC (aucun)
@@FINDOC
Cinq2.lean:159:7: warning: `crudeUnit._proof_1` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
theorem crudeUnit._proof_1 : (1 + 1).AtLeastTwo :=
Nat.instAtLeastTwoHAddOfNat 1
Cinq2.lean:160:7: warning: `crudeUnit._proof_1` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
```
- `loss._proof_1`
```
@@FICHE loss._proof_1	thm	New.Selmer.DeterminantBound	lignes ?-?
@@DOC (aucun)
@@FINDOC
Cinq2.lean:162:7: warning: `loss._proof_1` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
theorem loss._proof_1 : (9 + 1).AtLeastTwo :=
Nat.instAtLeastTwoHAddOfNat 9
Cinq2.lean:163:7: warning: `loss._proof_1` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
```
- `rowBudget._proof_4`
```
@@FICHE rowBudget._proof_4	thm	New.Selmer.RibetElement	lignes ?-?
@@DOC (aucun)
@@FINDOC
Cinq2.lean:165:7: warning: `rowBudget._proof_4` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
theorem rowBudget._proof_4 : (3 + 1).AtLeastTwo :=
Nat.instAtLeastTwoHAddOfNat 3
Cinq2.lean:166:7: warning: `rowBudget._proof_4` refers to an auto-generated auxiliary declaration. These are not stable across refactors; consider using a different approach.

Note: This linter can be disabled with `set_option linter.auxLemma false`
```
- `towerDeg`
```
@@FICHE towerDeg	def	New.Data.Different	lignes 39-41
@@DOC The natural number 3^c 2^s with c = ⌊log₃ s⌋ + 5, so that 81s < 3^c ≤ 243s for s ≥ 1; c = 5
for s = 0. 
@@FINDOC
def towerDeg : ℕ → ℕ :=
fun s => 3 ^ (Nat.log 3 s + 5) * 2 ^ s
```
**2.2** Les huit noms donnés : `#fiche`, `#print` (25 lignes au plus) et source (30 lignes au plus, documentation comprise). Les huit sont trouvés sous le nom donné.

#### Nom donné `Data.B₀` — nom trouvé `Data.B₀` (def, `New/Selmer/FitTwists.lean`, lignes 249-250)
```
@@FICHE Data.B₀	def	New.Selmer.FitTwists	lignes 249-250
@@DOC The budget for congruences B₀ = f·a·(log b)³/(mk), a = `Data.a`. 
@@FINDOC
@[reducible] def Data.B₀ : {P : Parameters} → Data P → ℝ :=
fun {P} D => D.budget / (↑D.m * ↑D.k)
```
Source `New/Selmer/FitTwists.lean`, lignes 249-250 :
```lean
  249  /-- The budget for congruences B₀ = f·a·(log b)³/(mk), a = `Data.a`. -/
  250  noncomputable abbrev Data.B₀ := D.budget / (D.m * D.k)
```
#### Nom donné `Data.budget` — nom trouvé `Data.budget` (def, `New/Data/AdmissibleData.lean`, lignes 141-143)
```
@@FICHE Data.budget	def	New.Data.AdmissibleData	lignes 141-143
@@DOC The error budget f·a·(log b)³, with f the number of infinite places of E, b a scale of the
data and a = `Data.a`. 
@@FINDOC
@[reducible] def Data.budget : {P : Parameters} → Data P → ℝ :=
fun {P} D => ↑D.f * ↑D.a * D.logB ^ 3
```
Source `New/Data/AdmissibleData.lean`, lignes 141-143 :
```lean
  141  /-- The error budget f·a·(log b)³, with f the number of infinite places of E, b a scale of the
  142  data and a = `Data.a`. -/
  143  abbrev budget := D.f * D.a * D.logB ^ 3
```
#### Nom donné `Data.allowedLoss` — nom trouvé `Data.allowedLoss` (def, `New/Columns/SizeEstimates.lean`, lignes 81-84)
```
@@FICHE Data.allowedLoss	def	New.Columns.SizeEstimates	lignes 81-84
@@DOC The allowed loss err(p): 3·loss(p) for a non-split prime p < x₁ (`Data.loss`, with the
factor m if p is short), otherwise 4mfb for p = N, and 0 for every other p. 
@@FINDOC
def Data.allowedLoss : {P : Parameters} → Data P → ℕ → ℝ :=
fun {P} D p => if p ∈ D.nonsplitPrimes then 3 * D.loss p else if p = D.N then 4 * ↑D.m * ↑D.f * D.b else 0
```
Source `New/Columns/SizeEstimates.lean`, lignes 81-84 :
```lean
   81  /-- The allowed loss err(p): 3·loss(p) for a non-split prime p < x₁ (`Data.loss`, with the
   82  factor m if p is short), otherwise 4mfb for p = N, and 0 for every other p. -/
   83  noncomputable def allowedLoss p :=
   84    ite (p ∈ D.nonsplitPrimes) (3 * D.loss p) (ite (p = D.N) (4 * D.m * D.f * D.b) 0)
```
#### Nom donné `Data.loss` — nom trouvé `Data.loss` (def, `New/Curve/LiveSum.lean`, lignes 37-39)
```
@@FICHE Data.loss	def	New.Curve.LiveSum	lignes 37-39
@@DOC The unit of allowed loss at p: fa(log b)²/p, multiplied by m if p is short, that is, p ≡ ±1
modulo m. 
@@FINDOC
def Data.loss : {P : Parameters} → Data P → ℕ → ℝ :=
fun {P} D p => ↑D.f * D.logB ^ 2 * (↑D.a / ↑p * ↑(if D.IsShortPrime p then D.m else 1))
```
Source `New/Curve/LiveSum.lean`, lignes 37-39 :
```lean
   37  /-- The unit of allowed loss at p: fa(log b)²/p, multiplied by m if p is short, that is, p ≡ ±1
   38  modulo m. -/
   39  def loss := D.f * D.logB ^ 2 * (D.a / p * ite (D.IsShortPrime p) D.m 1)
```
#### Nom donné `Data.gain` — nom trouvé `Data.gain` (def, `New/Curve/LiveSum.lean`, lignes 26-28)
```
@@FICHE Data.gain	def	New.Curve.LiveSum	lignes 26-28
@@DOC The divisibility asked of the chain of lifts at p: gain(p) = m(∑_τ ask_p(a, τ) + k·F(p)), τ
over the tops; see `Data.localAsk`, `Data.forcedPart`. 
@@FINDOC
def Data.gain : {P : Parameters} → Data P → ℕ → ℝ :=
fun {P} D p => ↑D.m * (∑ τ ∈ D.tops, D.localAsk p (↑D.a) τ + ↑D.k * D.forcedPart p)
```
Source `New/Curve/LiveSum.lean`, lignes 26-28 :
```lean
   26  /-- The divisibility asked of the chain of lifts at p: gain(p) = m(∑_τ ask_p(a, τ) + k·F(p)), τ
   27  over the tops; see `Data.localAsk`, `Data.forcedPart`. -/
   28  def gain := D.m * (∑ τ ∈ D.tops, D.localAsk p D.a τ + D.k * D.forcedPart p)
```
#### Nom donné `Data.heightPerRow` — nom trouvé `Data.heightPerRow` (def, `New/Columns/SizeEstimates.lean`, lignes 18-21)
```
@@FICHE Data.heightPerRow	def	New.Columns.SizeEstimates	lignes 18-21
@@DOC The number m(∑_τ (st(a) − Ask(a, τ)) + kU) − |𝒯|·a·log N, τ over the set 𝒯 of tops; see
`Data.jetSize`, `Data.primeSum`, U = `Data.dirCost`. 
@@FINDOC
def Data.heightPerRow : {P : Parameters} → Data P → ℝ :=
fun {P} D =>
  ↑D.m * (∑ τ ∈ D.tops, (D.jetSize D.a - D.primeSum (↑D.a) τ) + ↑D.k * D.dirCost) - ↑D.tops.card * ↑D.a * Real.log ↑D.N
```
Source `New/Columns/SizeEstimates.lean`, lignes 18-21 :
```lean
   18  /-- The number m(∑_τ (st(a) − Ask(a, τ)) + kU) − |𝒯|·a·log N, τ over the set 𝒯 of tops; see
   19  `Data.jetSize`, `Data.primeSum`, U = `Data.dirCost`. -/
   20  noncomputable def heightPerRow := D.m * (∑ τ ∈ D.tops,
   21    (D.jetSize D.a - D.primeSum D.a τ) + D.k * D.dirCost) - #D.tops * D.a * .log D.N
```
#### Nom donné `Data.mainHeight` — nom trouvé `Data.mainHeight` (def, `New/Endgame/ShortAndEnough.lean`, lignes 30-32)
```
@@FICHE Data.mainHeight	def	New.Endgame.ShortAndEnough	lignes 30-32
@@DOC The main term h_main = m·k·𝖴 of the height, with 𝖴 = `Data.dirCost` the cost of one
direction. 
@@FINDOC
def Data.mainHeight : {P : Parameters} → Data P → ℝ :=
fun {P} D => ↑D.m * ↑D.k * D.dirCost
```
Source `New/Endgame/ShortAndEnough.lean`, lignes 30-32 :
```lean
   30  /-- The main term h_main = m·k·𝖴 of the height, with 𝖴 = `Data.dirCost` the cost of one
   31  direction. -/
   32  noncomputable def Data.mainHeight := D.m * D.k * D.dirCost
```
#### Nom donné `Data.CostsSquares` — nom trouvé `Data.CostsSquares` (def, `New/Exchange/CostOfSquares.lean`, lignes 15-18)
```
@@FICHE Data.CostsSquares	def	New.Exchange.CostOfSquares	lignes 15-18
@@DOC c costs n squares: for each family θ of fit twists (`Data.IsFitFamily`), the family
|c(θ_ι)/c(1)|⁻² has height (`HeightLe`) at most 2n t x^999. 
@@FINDOC
def Data.CostsSquares : {P : Parameters} → (D : Data P) → ℕ → (D.MFoldTwist → ℂ) → Prop :=
fun {P} D n c =>
  ∀ (θ : PrimePadicIso → D.MFoldTwist),
    D.IsFitFamily θ → HeightLe (↑n * (2 * ↑D.t * D.x ^ 999)) fun ι => (↑(‖c (θ ι) / c 1‖ ^ 2))⁻¹
```
Source `New/Exchange/CostOfSquares.lean`, lignes 15-18 :
```lean
   15  /-- c costs n squares: for each family θ of fit twists (`Data.IsFitFamily`), the family
   16  |c(θ_ι)/c(1)|⁻² has height (`HeightLe`) at most 2n t x^999. -/
   17  def CostsSquares := ∀ θ, D.IsFitFamily θ → HeightLe (n * (2 * D.t * D.x ^ 999)) fun ι ↦
   18    (‖c (θ ι) / c 1‖ ^ 2 :)⁻¹
```
### Étape 3 : les six preuves

Lignes données par `findDeclarationRanges?` (journal `cinq_lean2.log`), documentation comprise ; en entier sous 90 lignes, sinon les 90 premières et le total. La ligne de l'appel signalé est marquée `>`.

#### `Data.weylNormSq_Bmu_le` — `New/Columns/LocalStatement.lean`, lignes 198-226 (29 lignes) ; appel signalé ligne 226
```lean
  198  /-- Size bound. Let Ψ be good for the trivial twist, σ in Aut ℂ. If a column φ has ‖σφ‖² ≤ e^B
  199  everywhere, then ‖σB_μφ‖² ≤ exp(B + h₀ + 2∑_p gain(p) log p + fa(log b)³) everywhere, p < x₁
  200  non-split, h₀ = `Data.heightPerRow`. -/
  201  lemma Data.weylNormSq_Bmu_le (H : IsGoodDatum 1 Ψ) {σ : ℂ ≃+* ℂ} {φ B} (hB : ∀ g,
  202    weylNormSq (σ ∘ φ.1.1 g) ≤ exp B) h : weylNormSq (σ ∘ (D.Bμ .one Ψ φ).1 h) ≤
  203    exp (B + D.heightPerRow + 2 * ∑ p ∈ D.nonsplitPrimes, D.gain p * log p + D.budget) :=
  204    (D.weylNormSq_restrictToY_le σ ..).trans ((exists_chain_eq_sum H.joint_invariant (fun _ _
  205    y ↦ √(weylNormSq (σ ∘ y))) (by bound) (fun _ _ _ _ _ _ ↦ (P.norm_jet_le_of_isAdmissibleComb
  206    (.single _ ⟨⟩) ..).2 D.a.succPNat (isLiftWeight_kappa ..)) (by bound) _).elim fun f e ↦ by
  207    erw [← sq_sqrt (weylNormSq_nonneg (σ ∘ _)), ← e.2]
  208    grw [← le_branchExp, sqrt_weylNormSq_sum_le, sqrt_weylNormSq_sum_le]; simp
  209    grw [e.1 _ _ ‹_›, ← sum_mul, Fin.sum_const, nsmul_eq_mul, (id (H.size_le rfl σ) : Ψ.1.sum _ ≤ _),
  210      Nat.cast_prod, prod_range, prod_range,
  211      D.card_stdClasses_le_exp (principalLevel_le_columnLevel ..) (by simp [↓card_X, n])]
  212    simp [-sum_add_distrib, ← exp_sum, ← exp_half, ← exp_add,
  213      ← exp_nsmul, ↓card_X, ↓norm_map_star_piG_sq,
  214      ← inv_div (P.bigOmega _), -inv_div, ← sub_eq_add_neg, ← add_sub, ← jetSize.eq_1, n]
  215    grw [nonsplitPrimes, ← filter_filter, sum_filter_of_ne fun _ _ ↦
  216      mt fun h ↦ by simp [gain, forcedPart, localAsk, h],
  217      ← tsub_le_iff_left, sum_le_sum fun (j : Fin D.m) _ ↦ have := D.hasLogUpper_of_le j.2.le; by
  218      grewrite [jetSize_le_add _ (D.diagramWeight_le_by_index j.2 ..),
  219        D.diagramWeight_le_by_index j.2, show ite .. + _ ≤ 2 * D.a by grind [κ,
  220        (D.nat_le_of_hasLogBound : D.b₁ + D.b₂ + D.h₂ + D.h₂ ^ 2 ≤ D.a)], (?_ : _ - _ ≤ ↑D.m)]
  221      simp [← mul_sum, ↓apply_ite D.jetSize, jetSize, sum_ite, filter_ne', ← Nat.Ico_zero_eq_range]
  222      grw [(?_ : _ * _ + _ ≤ D.b), (?_ : D.k + _ ≤ √D.b)]
  223      repeat use D.le_of_hasLogBound]
  224    simp [heightPerRow, dirCost, jetSize, (D.le_of_hasLogBound : D.nominalWeight _ ≤ D.a), gain,
  225      forcedPart, κ, apply_ite, ← mul_sum, sum_mul, add_mul, mul_assoc, (filter ..).sum_comm,
  226>     D.primeSum_eq_sum_localAsk .refl, -tsub_le_iff_right]; ring; use D.le_of_hasLogBound)
```
#### `Data.sum_allowedLoss_mul_log_le` — `New/Columns/SizeEstimates.lean`, lignes 86-103 (18 lignes) ; appel signalé ligne 103
```lean
   86  /-- For every finite set U of natural numbers, ∑_{p∈U} err(p) log p ≤ fa(log b)³, with
   87  err = `Data.allowedLoss` the allowed loss; the bound is `Data.budget`. -/
   88  lemma sum_allowedLoss_mul_log_le U : ∑ p ∈ U, D.allowedLoss p * .log p ≤ D.budget := by
   89    obtain := (HasLogBound.pos D : 0 < D.logX₁).le, D.hasLogUpper_of_le_of_nonneg
   90      (log_exp _ ▸ harmonic_eq_sum_Icc ▸ harmonic_floor_le_one_add_log D.x₁ D.le_of_hasLogBound)
   91    grw [sum_le_sum fun p _ ↦ ?_, (Icc 1 ⌊D.x₁⌋₊ ×ˢ range 4).sum_fiberwise_eq_sum_filter _
   92      (fun (c, r) ↦ [D.N, D.m * c - 1, c, D.m * c + 1][r]!)
   93      (3 * D.f * D.a * D.logB ^ 2 * _ * 2 / ·.1), filter_subset]
   94    simp_all [sum_product, division_def, ← mul_sum]; use D.le_of_hasLogBound
   95    simp [allowedLoss, lt_ceil]; split_ifs with h h
   96    · obtain := h.2.1.two_le, le_floor h.1.le
   97      rsuffices ⟨u, a, b⟩ : ∃ u ∈ @filter .., @ite .. ≤ 2 * p / Prod.fst u
   98      grw [loss, b, ← single_le_sum (by bound) a, h.1, log_exp, cast_div_le]; simp [field]
   99      split; obtain ⟨c, _⟩ | ⟨c, _⟩ := ‹_› <;> [use (c, 3); use (c, 1)] <;>
  100        grind [c.div_lt_iff_lt_mul, mul_le_mul_left c D.le_m]
  101      use (p, 2); grind [mul_div_left]
  102    grw [h, ← single_le_sum (by bound) (a := (1, 0)) (by simpa)]
  103>   exacts [D.le_of_hasLogBound (by grind [log_nonneg, scale]), by positivity]
```
#### `exists_isFitFamily` — `New/Selmer/FitTwistsExist.lean`, lignes 20-65 (46 lignes) ; appel signalé ligne 53
```lean
   20  /-- All data D have m-fold twists ϑ_ι, one for each prime ℓ and isomorphism ι: ℂ ≅ ℚ̄_ℓ, such that
   21  the family (ϑ_ι^n) is fit (`Data.IsFitFamily`) for 1 ≤ n ≤ m.
   22  
   23  A twist with few congruences for each prime. -/
   24  lemma exists_isFitFamily {P} (D : Data P) : ∃ θ, D.IsFitFamily θ := by
   25    choose R' F' using fun {ℓ} {_ : ThePrime ℓ} {ι : PadicIso ℓ} (p : {p : D.Pair × D.LiftIndex //
   26      p.1.IsRankOne p.2}) ↦ exists_row_for_all_twists ι (isApt_rank_one 1 p.2) 1 (fun _ ↦ {0}) 1 (by
   27      have := (@isFiniteTypeAt_char ℓ _ _ D.E _ _ · 1 Unit _ _ continuous_one (by simp))
   28      simp_rw [← C_1]
   29      use! continuous_one <;> simp_all [IsTraceNondeg, Matrix.trace, ← Matrix.ext_iff, IsLabelledAt,
   30        ↓aroots_X_sub_C, isGoodAt_iff]) (by simp) (by use ?_, ?_, ⟨p.1.2, ?_⟩ <;> simp [← cons_zero,
   31           countP_cons] <;> grind [Pair.IsRankOne,
   32      Int.units_natAbs, !(D.nat_lt_of_hasLogBound : 2 * D.h₂ ^ 2 + D.t < D.w _ _)])
   33    choose R F using fun {ℓ} {_ : ThePrime ℓ} {ι} (a : _ × (D.finite_eigenPart _
   34      (D.goodForms _)).toFinset) ↦ exists_hasRow_auxPair ι ((Set.Finite.mem_toFinset _).1 a.2.2) a.1
   35    choose τ H using fun κ : PrimePadicIso ↦ @exists_mFoldTwist_selmerLengthLe _ D κ.1 ⟨⟩ ⟨κ.2⟩ _ _
   36      (·.getRight?.map 0 |> @RowBlockIndex _ 1) _
   37      (Sum.rec _ _) (Sum.rec (⟨_, F · |>.1⟩) (⟨_, F' · |>.1⟩)) ⌊D.r * rowBudget D κ.1⌋₊.succ
   38    choose s s' using fun T (hT : ∀ l ∈ T, Nat.Prime l) ↦ show ∑ l ∈ T, rowBudget D l * log l ≤ D.B₀ ∧
   39        ∑ l ∈ T, 9 * crudeUnit l D * log l ≤ D.x ^ 999 by -- the budgets, summed over the primes
   40      clear * - hT
   41      have L {a} : ∑ l ∈ T, padicValNat l a * log l ≤ log⁺ a := by grw [log_of_nat_eq_posLog,
   42        log_nat_eq_sum_factorization, Finsupp.sum_of_support_subset _ subset_union_right,
   43        ← T.subset_union_left] <;> simp_all [Nat.factorization_def]
   44      push_cast [rowBudget, _root_.loss, lambdaLoss, crudeUnit, add_mul, @mul_assoc ℝ,
   45        sum_add_distrib, ← mul_sum]
   46      grw [L, sum_le_sum fun _ _ ↦ by grw [mul_comm, log_le_self (by simp)], sum_le_hasSum _ (by simp)
   47        (hasSum_coe_mul_geometric_of_norm_lt_one (by bound)), L, (exists_length_shaOdd_le
   48        ..).choose_spec.2.1, classNumber_le, L, L, prod_le_prod' (by simp; tauto), prod_const,
   49        Nat.card_Ioc, tsub_tsub_le_tsub_add, add_tsub_cancel_left]
   50      push_cast [↓log_of_nat_eq_posLog, sub_half, Nat.cast_natAbs, abs_discr_eq_rootDiscr_pow,
   51        finrank_eq_two_mul_card_infinitePlace]
   52      any_goals exact neg_one_lt_zero.le.trans (Nat.cast_nonneg _)
   53>     exacts [⟨add_halves D.B₀ ▸ add_le_add D.le_of_hasLogBound D.le_of_hasLogBound,
   54        D.le_of_hasLogBound⟩, D.nat_le_of_hasLogBound, D.algebraMap_mem_cycloField]
   55    use τ, fun κ ↦ (@coprime_q_of_isAuxiliary _ _ _ ⟨⟩ _ (H κ ⟨1, .refl,
   56      D.nat_le_of_hasLogBound⟩).1.1).1, fun j ↦ ⟨_, s, fun κ ↦
   57      have := ThePrime.mk; ⟨denominatorLe_rowBudget _ _ (H ..).1 (D.range_goodLift_le fun q y a c k
   58        m ↦ dite (y = 0) (by simp [·]) (subset_span ⟨⟨⟨y, a.1⟩, rfl⟩,
   59        ⟨c, m, isApt_auxPair D _ j k, D.range_tupleIdem_le k⟩, _, D.lifts_auxLift _ a.2, _, _,
   60        F ⟨j, q, by simpa using mt (D.goodForms_inf_eigenPart_eq_bot (D.hasRigidLabels_spaceW j)
   61        (D.hasRigidLabels_spaceW ⟨_, D.nat_le_of_hasLogBound, .refl⟩) · |>.le a) ·⟩, by simp [auxPair,
   62        liftChar, twist_one_spec], (H ..).2.1 (.inl _)⟩)), fun p h ↦ denominatorLe_rowBudget _ _
   63        (H ..).1 (span_mono (forall_eq.2 ⟨by simp, ⟨_, trivialLift_mem_range_tupleProj_rank_one _ h,
   64        isApt_rank_one _ h, le_rfl⟩, _, LValueData.auxPair_lifts_trivialLift _, _, _, F' ⟨(p, j),
   65        h⟩, by simp [twist_one_spec], (H ..).2.1 (.inr _)⟩))⟩⟩, (.of_le s' fun _ ↦ H _ · |>.2.2 · · ·)
```
#### `Data.heightLe_inv_ratio` — `New/Rows/HeckeValueHeight.lean`, lignes 149-216 (68 lignes) ; appel signalé ligne 174
```lean
  149  /-- For m-fold twists θ(ι) satisfying `Data.IsFitFamily`, 1 ≤ j ≤ m and a pair p of rank one for j
  150  (`Data.Pair.IsRankOne`), the inverse L-value ratios 1/ρ_p(θ(ι)^j), ρ = `Data.Pair.ratio`, have
  151  height (`HeightLe`) at most 6B₀ − 𝖴, 𝖴 = `Data.dirCost`.
  152  
  153  Each ratio of Hecke values repays one direction. -/
  154  lemma heightLe_inv_ratio {θ} (o : D.IsFitFamily θ) (j : D.LiftIndex) (p : D.Pair) (hE :
  155    p.IsRankOne j) : HeightLe (6 * D.B₀ - D.dirCost) fun ι ↦ (p.ratio ((θ ι).powTwist j))⁻¹ := by
  156    obtain ⟨f, _, A, H, _⟩ := ofFinite (tameChars D.finite_isChosen.toFinset), D.le_m,
  157      D.classAut_eq_bot_of_le_chosenLevel le_rfl (card_unit.trans_le D.nat_le_of_hasLogBound), id hE
  158    choose _ c₁ H₁ using D.exists_isFlat (Fin (2 * p.z - 20))
  159    have Z := D.exists_isFlat (Fin 4)
  160    obtain ⟨⟨q₂, c₂, H₂⟩, t, t0, ht, hd⟩ := Z ⟨(D.χ, D.ω), D.chi_hasWeight, by simp_all⟩,
  161      D.depth_indicator_jet (p.c · - p.z) fun τ ↦ by
  162        grw [nominalWeight_le_w_sub _ j, ← @w_le_nominalWeight_add _ D j (by grind)]
  163        norm_cast; grind
  164    choose _ c₃ H₃ using Z
  165    obtain ⟨⟨γ, g, G⟩, V, e⟩ := o.2 j, IsAlgClosed.exists_pow_nat_eq (∏ χ, Pair.intAlgPart (H₃ χ).2
  166      .one * (Pair.intAlgPart (H₁ χ).2 .one * (t * q₂.intAlgPart H₂.2 .one))) f.card_pos
  167    let N := Nat.card (StdClasses (n := Unit) D.chosenLevel)
  168    have K (l : PrimePadicIso) [PadicPlace l.1] : let ϑ := (θ l).powTwist j; ∃ Ξ,
  169        AuxPair.IsTestForm _ l.1 Ξ ∧ ‖ιₚ V‖ *
  170        l.1 ^ (-D.forcedPart l.1) ≤ ‖ιₚ (N ^ 2 * inner ℂ Ξ (Pair.trivialLift H ϑ) / q₂.ratio ϑ)‖ := ?_
  171    have hV (σ : ℂ ≃+* ℂ) : ‖σ V‖ ≤ exp D.B₀ := by
  172      choose _ _ _ h using exists_factorisation_le (σ : ℂ →+* ℂ) e 1
  173      simp at h; grw [h, ht]; repeat grw [norm_conj_intAlgPart_le]
  174>     use D.le_of_hasLogBound D.lt_of_hasLogBound; all_goals apply_assumption
  175    refine (((heightLe_norm_trivialLift_sq hE).mul
  176      ((o.3 j q₂ 1 (by simpa [Pair.IsRamified, c₂] using D.omega_zpow_ne_one 1)).pow 2)).mul
  177      (y' := fun ι ↦ (q₂.ratio ((θ ι).powTwist j) / ‖Pair.trivialLift H ((θ ι).powTwist j)‖) ^ 2 /
  178      N ^ 3) ⟨V * star V, _, fun l ↦
  179      γ l + 2 • (D.forcedPart l * log l), by simpa [prod_eq_zero_iff, t0] using congr($e = 0), fun σ ↦
  180      exp_add .. ▸ map_mul σ .. ▸ norm_mul_le_of_le (hV σ) (hV (.trans starRingAut σ)), fun ι ↦ by
  181      choose Ξ b h using (@K ι ⟨(complexToCp ι.2).comp ·⟩)
  182      have := mul_le_mul (h 1) (h starRingAut.toRingHom) (by bound) (by bound)
  183      grw [exp_add, exp_nsmul, ← show ‖ι.2 (N * _)‖ ≤
  184        _ from ((G ι).2 p hE).rank_one_bound _ A (b 1) (b _)]
  185      simp [rpow_def_of_pos, ι.1.2.pos, exp_neg, ratio_ne_zero_and_real, field, -map_natCast, N,
  186        ← span_singleton_smul_eq (left_ne_zero_of_smul (trivialLift_ne_zero H .one)).isUnit
  187        (LValueData.trivialLift _), starProjection_singleton, ↓← Pair.trivialLift.eq_1] at this ⊢
  188      grw [this]; ring_nf; rfl, Filter.eventually_atTop.2 ⟨⌈D.x₁⌉₊, fun U hU ↦ by
  189      simp [dirCost, forcedPart, sum_mul, mul_sum, (filter ..).sum_comm, mul_assoc,
  190        D.primeSum_eq_sum_localAsk hU, (D.le_of_hasLogBound : D.nominalWeight _ ≤ D.a)]
  191      grw [g, (D.le_of_hasLogBound : D.x ^ 999 ≤ D.B₀)]; linarith; simp⟩⟩).mono (add_sub_cancel ..).le
  192      fun ι ↦ ?_
  193    have := @ratio_ne_zero_and_real
  194    have := @NeZero.ne ℕ
  195    simp [ratio_eq_intAlgPart_div H, Pair.intAlgPart, denomBound, twist_one_spec, field, *]
  196    repeat grw [norm_natCast_le_one]; simp
  197    intro ϑ; let b := (lValueData H ϑ).auxPair.b / (lValueData H₂.2 ϑ).auxPair.b
  198    obtain ⟨α, x₀, hα, hd⟩ :=
  199      hd (D.𝔪 ϑ 1 false) (pow_one D.piGBar ▸ D.ideal_untwistedModulus_eq_span) _
  200    obtain ⟨z, ψ, hr⟩ := exists_twisted_classSum_ge (D.levelPlaces ϑ).chosenPlace _
  201      (D.finite_isChosen.mem_toFinset.2 ·.2.2.1) ιₚ (modKernel (stdSpace ..) (stdSpace ..) 1 b _
  202      (Pi.single x₀ 1) (.monomial α 1) ⟨1, ·⟩ 1) le_rfl le_rfl A
  203    obtain ⟨ψ₃, ψ₁, hψ, h⟩ := exists_factorisation_le ιₚ e ψ
  204    refine (exists_test_form_inner_kernelForm (H₁ ψ₁) H₂ (H₃ ψ₃) (b := b / ψ.1.1) hE ϑ (o.1 l) x₀ hα
  205      (by simp [b, AuxPair.b, ← hψ, c₁, c₃, twist_one_spec, div_div, mul_assoc])).imp fun Ξ ⟨E, T⟩ ↦
  206      ⟨T, ?_⟩
  207    have n : stdClassSum (lValueData H ϑ).chosenLevel 1 =
  208      (N : ℂ) := show stdClassSum D.chosenLevel 1 = _ by simp [classSum, A, N]; rfl
  209    simp [MvPowerSeries.coeff_apply, Space.jetSeries_apply, modKernel, pairTheta, pairWeil, modDatum,
  210      n] at hd hr E
  211    grw [hd, hr, h, ratio_eq_intAlgPart_div H₂.2, Pair.trivialLift, inner_smul_right,
  212      ← inner_conj_symm, inner_trivialLift _ z]
  213    simp [map_classSum, hα, theta_eq_inner_kernelForm, division_def, ← mul_classSum, ← classSum_mul,
  214      α.degree_eq_sum, sum_prod_type, eq_div_of_mul_eq (by simp [N]) (E _)]
  215    field_simp [t0]
  216    ring_nf; rfl
```
#### `normSqAt_comparisonForm_le` — `New/Rows/ComparisonForms.lean`, lignes 128-163 (36 lignes) ; appel signalé ligne 158
```lean
  128  /-- At the trivial twist, for every table ζ and automorphism σ of ℂ: 𝖧·‖gl ζ‖²_σ ≤ exp(2rB₀)·∑_a
  129  ‖σζ_a‖², with 𝖧 the hook number (`hookNumber`) of the weight of the table vectors on V° and
  130  gl = `comparisonForm`. -/
  131  lemma normSqAt_comparisonForm_le ζ σ : smallHookNumber j * (comparisonForm j 1 ζ).normSqAt σ ≤
  132    exp (2 * (D.r * D.B₀)) * ∑ a, weylNormSq (σ ∘ ζ a) := by
  133    rw [two_mul, exp_add, mul_assoc]; set S := exp _ * Finset.sum ..
  134    obtain ⟨_, M, g, this⟩ := (by simp [S, exp_pos, Finset.sum_nonneg] : 0 ≤ S),
  135      NeZero.pos D.chosenGroupOrder, NeZero.pos D.gProd, rank_bounds_card_bigIndex j
  136    have hm τ i : (untwistedAuxPair j).colsMinus τ i ≤
  137      D.h := by grind [add_mul, auxPair, rowParameter]
  138    have c {n} [Fintype n] {K} (h : principalLevel n (D.piGBar ^ 2) ≤ K) hn :=
  139      (D.card_stdClasses_le_exp_mul_log (D.gProd ^ 2) hn ((principalLevel_le_of_dvd
  140      (by simp [← piGBar_mul_star])).trans h)).trans (exp_le_exp.2 (D.le_of_hasLogBound (G := D.b)))
  141    simp [comparisonForm_apply, LevelForm.normSqAt, ← mul_classSum, -classSum]
  142    grw [← exp_log (Int.cast_pos.2 hookNumber_pos), classSum_le_card_mul_sq fun _ ↦
  143      (sqrt_weylNormSq_sum_le ..).trans (sum_le_card_nsmul _ _ _ fun _ _ ↦
  144      (sqrt_weylNormSq_classSum_le σ (B := √(D.chosenGroupOrder ^ 2 * S)) fun _ ↦
  145      sqrt_le_sqrt ?_).trans (by grw [c (by
  146      with_unfolding_all use Modulus.principalLevel_le_levelOfSubgroup
  147                           (D.ideal_untwistedModulus_eq_span.ge (by simp))) (by lia)]))]
  148    simp (disch := positivity) only [card_univ, card_eq_nat_card,
  149      Nat.card_prod, Matrix, Nat.card_fun, nsmul_eq_mul, Nat.cast_mul, mul_pow, sq_sqrt, ← mul_assoc]
  150    grw [c (principalLevel_le_levelOf (Sum.rec (Ideal.pow_mem_of_mem _ ·.2.2.1 2 two_pos) nofun)),
  151      c le_rfl,
  152      c le_rfl, Modulus.card_resRing_le (levelModulus_ideal_le norm_mul_gProd_pow_mem_modulus),
  153      DividedSplitting.loss, (card_detIndex j _).elim (·.ge.trans), hm, hookNumber_le (sum_le_sum
  154      fun _ _ ↦ sum_le_sum fun _ e ↦ mul_le_mul' (mem_range_le e) (hm ..)), ← le_exp_of_log_le]
  155    simp (disch := positivity) [log_mul, this, twist_one_spec, add_assoc]
  156    grw +useKAbstract [@log_le_self (_ + _), @log_le_self (_ * _), ← sq, Nat.sub_sub, Nat.sub_sub,
  157      reducedHalfGap, Nat.sub_le, Nat.sub_le]
  158>   simpa using D.le_of_hasLogBound; any_goals first | positivity | simp [*, twist_one_spec] <;> lia
  159    simp [DividedSplitting.productForm]
  160    grw (transparency := default) [weylNormSq_deltaForm_le isOfFinOrder_level_char, map_cartanProduct
  161      (f := σ.toRingHom), weylNormSq_cartanProduct, ((lineScale j).2.2 ..).2 rfl, single_le_sum (f :=
  162      (weylNormSq <| σ ∘ ζ ·)) (by simp), Nat.le_of_dvd M (card_classAut_dvd_chosenGroupOrder ..)] <;>
  163      simp [this, (splittingV j 1).low, HasColumnsBelow]; lia
```
#### `Data.lineMultiplier_integral_and_small` — `New/Rows/LineArithmetic.lean`, lignes 25-105 (81 lignes) ; appel signalé ligne 73
```lean
   25  /-- One c ≠ 0, depending on j, makes every y = conj(c·`Data.lineMultiplier` ϑ j i h) integral at h
   26  (`weylGauge` ≤ 1) for all ι: ℂ → ℂ_p, p prime to N(Q); if Q = ∅, all Aut(ℂ)-conjugates have squared
   27  norm ≤ exp(rB₀).
   28  
   29  Twisted theta forms lie on one line. -/
   30  lemma Data.lineMultiplier_integral_and_small : ∃ c ≠ (0 : ℂ), ∀ i ϑ h, let y := star (c •
   31      lineMultiplier ϑ j i h); (∀ p [Fact p.Prime] [PadicPlace p], p.Coprime ϑ.levelNorm →
   32      weylGauge _ 0 h y ≤ 1) ∧ (ϑ.Q = ∅ → ∀ φ : ℂ ≃+* ℂ, weylNormSq (φ ∘ y) ≤ .exp (D.r * D.B₀)) := by
   33    have ⟨n, d, H, H₀, H₁, hQ⟩ := exists_denom_linePolyCoords j
   34    grw [(card_detIndex j _).2, sum_const, smul_eq_mul] at d; have g :=
   35      d.trans (D.nat_le_of_hasLogBound (B := D.gProd))
   36    obtain ⟨⟨c₀, _, K₀⟩, ⟨c₁, _, K₁⟩, ⟨c₂, _, K₂⟩, c, _, E⟩ := exists_modKernel_integral_bound
   37      (Fin D.m) D.CarrierIndex D 0, exists_modKernel_integral_bound (Fin j) (BigIndex j) D 0,
   38      exists_modKernel_integral_bound (LPlusIndex j) (BigIndex j) D n,
   39      exists_modKernel_neg_left (stdSpace D.E (Fin j)) (stdSpace _ (BigIndex j))
   40    use D.chosenGroupOrder * D.chosenGroupOrder * c₂ * H * c₀ * conj c₁ *
   41      c, by simp [ne]; grind [norm_zero]
   42    intro ⟨u, i⟩ ϑ h Y
   43    obtain ⟨⟨hL, hY⟩, e⟩ := (Space.exists_short_basis_stdSpace P.cycloConductor_mem_different
   44      i.1.out).choose_spec, let b := (@hasWeight_liftChar _ D ϑ j).mul_upsilonU1_pow (bigCharExp
   45        j); PProd.mk b (b.inv.mul_upsilonU1_pow (.card (BigIndex j)))
   46    specialize K₀ (unitModulus _) ϑ.levelNorm 1 (twistedChi_hasWeight ϑ j) .one ⟨⟩ (by simp) 1
   47    specialize K₁ _ ϑ.levelNorm (conj ∘ Pi.single (inclMatrix _ (inl ∘ inr ∘ inl)) 1 <|
   48      (D.𝔪 ϑ 2).normNegOne • ·) .one e.2 norm_mul_gProd_pow_mem_modulus (by simp [apply_ite]) 1 1
   49    specialize K₂ _ _ (lPlusDatum ϑ j u) e.1 e.1 norm_mul_gProd_pow_mem_modulus fun _ ↦
   50      ite_mem.2 ⟨fun _ ↦ sum_mem fun _ _ _ _ _ ι ↦ ((ι.compAddChar _).norm_apply _).le, by simp⟩
   51    rw [(?_ : Y = (D.chosenGroupOrder * (D.chosenGroupOrder * 1) : ℂ) • stdClassSum
   52      (Kf D.E D.CarrierIndex) fun w ↦ stdClassSum (Kf D.E (Fin D.m)) fun v ↦ star
   53      ((_ * conj _ : ℂ) • c₂ • modKernelBilin _ _ _ _ _ (1, _) (1, h) _ ∘ (H • linePolyCoords j i)))]
   54    use fun p _ _ hp ↦ ?_, fun _ φ ↦ let σ := starRingAut.trans φ; by
   55      grw (transparency := default) [weylNormSq_comp_smul, (sqrt_le_iff.1 (sqrt_weylNormSq_classSum_le
   56        φ fun u ↦ sqrt_weylNormSq_classSum_le _ fun v ↦ sqrt_weylNormSq_le_of_dual σ fun w k ↦ by
   57      simp_rw [dotProduct_smul, dotProduct, Function.comp, ← smul_eq_mul (w _), ← map_smul, ← map_sum]
   58      rw [smul_eq_mul, map_mul, map_mul]
   59      refine norm_mul_le_of_le (norm_mul_le_of_le ((K₀ v u ?_).2 ?_ ?_ ?_ ?_ _ 1 1 ?_ ?_) ((K₁ h
   60        ?_).2 ?_ ?_ ?_ ?_ (starRingAut.trans σ) 1 1 ?_ ?_)) ((K₂ _ _ _ ?_).2 ?_ ?_ g ?_ σ _ _ (fun σ
   61        _ ↦ by rw [lPlusDatum]; split; simpa using! norm_sum_le_of_le univ fun _ _ ↦
   62        ((σ.toRingHom.compAddChar _).norm_apply _).le; simp) fun z hz ↦ by
   63        specialize k ((H : ℂ) • eval z ∘ linePolyCoords j i); grw (transparency :=
   64          default) [weylNormSq_comp_smul, (weylNormSq_linePolyCoords_le j _ _ σ z).2 ⟨fun τ a b ↦
   65          (hY (.comp σ (Φ τ)) ..).trans (by simpa using D.le_of_hasLogBound), hz⟩, (card_detIndex j
   66          _).2] at k; simpa [dotProduct] using k; use D.le_of_hasLogBound) <;> simp +contextual
   67        [smul_sum, smul_comm (_ ^ n), -aeval_eq_bind₁, apply_ite, *,
   68        -zsmul_eq_mul, ↓card_rowIndex] <;> clear * - <;> grind)).2]
   69      clear * - g d H₀ H₁; repeat grw [D.card_stdClasses_le_exp principalLevel_le_Kf]
   70      grw [H₁, g, card_eq_nat_card, card_GL_le, Modulus.card_resRing_le
   71        (levelModulus_ideal_le norm_mul_gProd_pow_mem_modulus), ← le_exp_of_log_le]
   72      all_goals simp [log_mul, ne, log_sqrt, pos, sqrt_eq_zero', ← pow_mul, twist_one_spec]
   73>     grw [d]; use D.le_of_hasLogBound
   74    swap; ext l; simp [Y, -Pi.single_apply, inv_mul_cancel_comm, ← Pi.evalAlgHom_apply ℂ _ l (_ • _),
   75      lineMultiplier, bigChar, E, carrierXi, mul_classSum,
   76      map_classSum, ↓← Int.cast_smul_eq_zsmul ℂ H, modKernelI]; ac_rfl
   77    iterate 2 apply weylGauge_classSum_le_one _ (card_classAut_dvd_chosenGroupOrder (by simpa using
   78      D.nat_le_of_hasLogBound) le_rfl); intro
   79    rename_i w _; let ι := ιₚ.comp conj
   80    choose γ hγ _ using fun {n} [Fintype n] ↦ (exists_mul_mem_integralAbove p · 1 (stdSpace D.E n))
   81    erw [one_smul, star_smul, weylGauge_smul]; use mul_le_one₀ (by
   82      simpa [modKernel_embFin_mul (twistedChi_hasWeight ..) .one, by simpa using
   83        (modKernel_embFin_mul (L := Fin j) .one e.2 · · 1 1 (γ h)
   84        1)] using! norm_mul_le_of_le (@(K₀ _ _ (by simp)).1 p _ ⟨ι⟩ hp (hγ _) (hγ _)
   85      (by simp)) ((K₁ _ (by simp)).1 _ hp (by simp) (hγ h) (by simp))) (norm_nonneg _) ?_
   86    erw [← (?_ : (stdSpace ..).weightRep _ 0 _⁻¹ _ = star _), ← weylGauge_embFin,
   87      Representation.self_inv_apply, weylGauge_le_one_iff _ (hγ _)]
   88    use fun l ↦ @(K₂ _ _ _ (hQ i (D.shortRows i * (γ _).1.1ᵀ) l).1).1 p _ ⟨ι⟩ hp
   89      (sum_mem_integralAbove 1 1 (by simp) (sum_mem_integralAbove _ _ (hγ i.1.out) (hγ w))) (hγ h)
   90      ((hQ ..).2 _ fun τ x y ↦ let σ := ι.comp (Φ τ); by simpa [← Matrix.map_mul,
   91        shortRows, ← transpose_mul, mul_assoc, Function.comp_def] using! ((adeleExtension_mem_intGL σ
   92        (hγ i.1.out)).isIntMatrix.mul (N :=
   93        .map _ (adeleExtension σ)) (norm_adeleExtension_le_one _ <| hL · ·) y x))
   94    apply star_injective ((map_weightRep conj ..).trans _); ext
   95    simp [weylRep, mulVec_eq_sum, RingHom.comp, @starRingEnd_apply D.E, ← modKernelBilin_apply,
   96      -zsmul_eq_mul, mul_left_comm _ c₂, ← mul_sum, ← smul_sum, -coe_units_inv]
   97    simp_rw [← smul_eq_mul (schur ..), ← map_smul, ← map_sum]
   98    congr 2; apply (modKernel_embFin_mul e.1 e.1 ..).trans
   99    erw [twoSidedSubst_firstColsCoord _ _
  100      (.trans (congrArg _ (congrArg _ ?_)) (twoSidedSubst_stackedDetProd _ (detRows j i) ..))]
  101    simp [← modKernelBilin_apply, ← map_det, mul_pow, ← card_detIndex_add_bigCharExp,
  102      add_assoc, -card_sum, ← mapMatrix_apply]
  103    field_simp [prod_ne_zero_iff]
  104    ext τ (k | k) x (y | y | y | y) <;> simp [U.sum, detRows, mul_apply,
  105      inclMatrix] <;> split <;> simp [eq_comm]
```
### Étape 4 : le but manquant

Programme `etape4.py` : dans les trois journaux, tous les messages dont la position est `New/Rows/LineArithmetic.lean`, ligne 73, quelle que soit la colonne, recopiés tels quels.
```
=== essai_chaine_passe1.log
total : 0 message(s)
=== essai_chaine_passe2.log
--- message 1 (lignes 2225-2225 du journal)
info: src/New/Rows/LineArithmetic.lean:73:17: COMPARAISON TENDUE (le_of_hasLogBound)
--- message 2 (lignes 2227-2303 du journal)
info: src/New/Rows/LineArithmetic.lean:73:17: P : Parameters
D : Data P
⊢ (max ((if true = true then 2 else 0) + (max (32 * D.logX) (32 * D.logX) + if true = true then 1 else 0))
        ((if true = true then 2 else 0) +
          (max (↑30 * D.logX)
              (max (↑30 * D.logX)
                  (max (max D.logX₁ D.logX₁ + if true = true then 1 else 0)
                      (max
                          (max D.logX₁
                              ((if true = true then 2 else 0) +
                                  ((if true = true then 2 else 0) +
                                      (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                    ↑2 *
                                      (max
                                          ((if true = true then 2 else 0) +
                                            if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                                          (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                        if true = true then 1 else 0)) +
                                (max (99 + log D.logB)
                                    (max ((if true = true then 22 else 20) * D.logB)
                                        (-((if false = true then 22 else 20) * D.logB)) -
                                      99 * D.logB) +
                                  1)) +
                            if true = true then 1 else 0)
                          (max
                              (((((if true = true then ↑31 else 0) +
                                          if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                        ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                          (max
                                              (max
                                                  (max (D.logB + if true = true then 2 else -2)
                                                      (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0) +
                                                    if true = true then 1 else 0)
                                                  (40 * D.logX + if true = true then 27 else 0) +
                                                if true = true then 1 else 0)
                                              ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                                (40 * D.logX + if true = true then 27 else 0)) +
                                            if true = true then 1 else 0)) +
                                      if true = true then 3 else 0) +
                                    if true = true then 2 else 0) +
                                  (max (99 + log D.logB)
                                      (max ((if true = true then 22 else 20) * D.logB)
                                          (-((if false = true then 22 else 20) * D.logB)) -
                                        99 * D.logB) +
                                    1) +
                                -if false = true then 2 else 0)
                              ((if true = true then 9 else 0) +
                                    (((if true = true then 31 else 0) +
                                        if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                      ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                        (max
                                            (max
                                                (max (D.logB + if true = true then 2 else -2)
                                                    (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0) +
                                                  if true = true then 1 else 0)
                                                (40 * D.logX + if true = true then 27 else 0) +
                                              if true = true then 1 else 0)
                                            ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                              (40 * D.logX + if true = true then 27 else 0)) +
                                          if true = true then 1 else 0))) +
                                  (max (99 + log D.logB)
                                      (max ((if true = true then 22 else 20) * D.logB)
                                          (-((if false = true then 22 else 20) * D.logB)) -
                                        99 * D.logB) +
                                    1) +
                                -if false = true then 2 else 0) +
                            if true = true then 1 else 0) +
                        if true = true then 1 else 0) +
                    if true = true then 1 else 0) +
                if true = true then 1 else 0) +
            if true = true then 1 else 0)) +
      if true = true then 1 else 0) <
    (5 * D.logX + if false = true then 3 else 0) +
      ((11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
            (D.logB + D.logX + if false = true then 1 else 0) +
          ↑3 * log D.logB +
        -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2)))
total : 2 message(s)
=== essai_chaine_releve.log
--- message 1 (lignes 1780-1780 du journal)
info: src/New/Rows/LineArithmetic.lean:73:17: COMPARAISON TENDUE (le_of_hasLogBound)
--- message 2 (lignes 1782-1858 du journal)
info: src/New/Rows/LineArithmetic.lean:73:17: P : Parameters
D : Data P
⊢ (max ((if true = true then 2 else 0) + (max (32 * D.logX) (32 * D.logX) + if true = true then 1 else 0))
        ((if true = true then 2 else 0) +
          (max (↑30 * D.logX)
              (max (↑30 * D.logX)
                  (max (max D.logX₁ D.logX₁ + if true = true then 1 else 0)
                      (max
                          (max D.logX₁
                              ((if true = true then 2 else 0) +
                                  ((if true = true then 2 else 0) +
                                      (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                    ↑2 *
                                      (max
                                          ((if true = true then 2 else 0) +
                                            if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                                          (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                        if true = true then 1 else 0)) +
                                (max (99 + log D.logB)
                                    (max ((if true = true then 22 else 20) * D.logB)
                                        (-((if false = true then 22 else 20) * D.logB)) -
                                      99 * D.logB) +
                                  1)) +
                            if true = true then 1 else 0)
                          (max
                              (((((if true = true then ↑31 else 0) +
                                          if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                        ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                          (max
                                              (max
                                                  (max (D.logB + if true = true then 2 else -2)
                                                      (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0) +
                                                    if true = true then 1 else 0)
                                                  (40 * D.logX + if true = true then 27 else 0) +
                                                if true = true then 1 else 0)
                                              ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                                (40 * D.logX + if true = true then 27 else 0)) +
                                            if true = true then 1 else 0)) +
                                      if true = true then 3 else 0) +
                                    if true = true then 2 else 0) +
                                  (max (99 + log D.logB)
                                      (max ((if true = true then 22 else 20) * D.logB)
                                          (-((if false = true then 22 else 20) * D.logB)) -
                                        99 * D.logB) +
                                    1) +
                                -if false = true then 2 else 0)
                              ((if true = true then 9 else 0) +
                                    (((if true = true then 31 else 0) +
                                        if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                      ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                        (max
                                            (max
                                                (max (D.logB + if true = true then 2 else -2)
                                                    (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0) +
                                                  if true = true then 1 else 0)
                                                (40 * D.logX + if true = true then 27 else 0) +
                                              if true = true then 1 else 0)
                                            ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                              (40 * D.logX + if true = true then 27 else 0)) +
                                          if true = true then 1 else 0))) +
                                  (max (99 + log D.logB)
                                      (max ((if true = true then 22 else 20) * D.logB)
                                          (-((if false = true then 22 else 20) * D.logB)) -
                                        99 * D.logB) +
                                    1) +
                                -if false = true then 2 else 0) +
                            if true = true then 1 else 0) +
                        if true = true then 1 else 0) +
                    if true = true then 1 else 0) +
                if true = true then 1 else 0) +
            if true = true then 1 else 0)) +
      if true = true then 1 else 0) <
    (5 * D.logX + if false = true then 3 else 0) +
      ((11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
            (D.logB + D.logX + if false = true then 1 else 0) +
          ↑3 * log D.logB +
        -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2)))
total : 2 message(s)
```
L'état de preuve existe bien (message 2 de `essai_chaine_passe2.log` et de `essai_chaine_releve.log`). Dans le journal, un avertissement (`mul_le_one₀` déprécié, ligne 81) se glisse entre la marque et l'état. L'extraction du rapport précédent prenait l'état seulement s'il suivait immédiatement la marque : c'est pour cela qu'elle l'a laissé vide. Le point 1 de l'étape 5 n'a donc pas été nécessaire.

## 3. Partie B : la borne basse, dans la copie

### Étape 5 : remettre la copie d'aplomb

La copie existait encore. Espace libre au départ : 337 Go.
- 5.2 : `cp -p` de `src/New/Columns/SizeEstimates.lean` du dossier vérifié vers la copie ; `cmp` : identiques.
- 5.3 : instance de m remise à l'origine (`D.logX / 2 + ite u 2 0`).
- 5.4 : sonde corrigée par une petite tactique écrite dans `Magnitudes.lean` de la copie, `echoue_si_inconnues`. Elle échoue (« inconnues dans le but ») si le but, une fois les inconnues connues remplacées, contient encore une métavariable d'expression (`Expr.hasExprMVar`). Elle est placée avant `trace` dans les deux sondes, et les deux marques sont gardées. Premier essai : le commentaire qui la précède était un commentaire de documentation `/--`, refusé devant `open … in` (« unexpected token 'open'; expected 'lemma' », journal `essai_basse_etape6.log`). Je l'ai remplacé par un commentaire `--` ordinaire.
- 5.5 : avant l'étape 7, `diff -rq` des deux `src` : seul `Magnitudes.lean` différait, et seulement par la sonde. Le `diff` de la sonde à ce moment-là :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean	2026-12-18 20:00:45.147901614 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean	2026-12-20 00:25:43.170649408 +0100
@@ -9,6 +9,11 @@
 
 open Real Set Finset Nat NeZero
 
+-- Sonde de l'essai (copie seulement) : échoue si le but contient encore des inconnues.
+open Lean Elab Tactic in
+elab "echoue_si_inconnues" : tactic => do
+  if (← instantiateMVars (← getMainTarget)).hasExprMVar then throwError "inconnues dans le but"
+
 namespace Data
 
 variable {P} (D : Data P) {F G l l' c : ℝ} {A B : ℕ} {u}
@@ -48,7 +53,8 @@
 
 lemma HasLogBound.of_mem_Icc {l} (G H := F) [D.HasLogLower G l] [D.HasLogUpper H l'] (e :
   F ∈ Icc G H := by simp) (a : ite u (l' ≤ c)
-  (c ≤ l) := by cases u <;> grind [D.scale]) : HasLogBound D u F c := by grind [=_ exp_le_exp]
+  (c ≤ l) := by cases u <;> first | grind [D.scale] |
+    (echoue_si_inconnues; trace "COMPARAISON TENDUE (of_mem_Icc)"; trace_state; sorry)) : HasLogBound D u F c := by grind [=_ exp_le_exp]
 
 instance (priority := low) hasLogBound_natCast [NeZero A] :
   HasLogBound D u A (ite u A 0) := by grind
@@ -106,7 +112,8 @@
   D.logB) + 1) := hasLogUpper_of_abs_le (F := 99 * D.logB + exp _) (by grind [exp_le_exp])
 
 variable (D) [D.HasLogUpper A l] [D.HasLogLower G l'] [D.HasLogLower B l']
-  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale])
+  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); first | grind (splits := 99) [D.scale] |
+    (echoue_si_inconnues; trace "COMPARAISON TENDUE (le_of_hasLogBound)"; trace_state; sorry))
 
 lemma hasLogUpper_of_le : B ≤ A → D.HasLogUpper B l := by grind [cast_le]
 
```
(Le commentaire est montré ici dans sa forme finale `--` ; la première forme `/-- … -/` est celle de l'essai raté décrit ci-dessus.)

### Étape 6 : la sonde à blanc

`lake --no-cache build +New.Data.Magnitudes +New.Data.Weights +New.Data.DataExist` (journal `essai_basse_etape6b.log`) : construits `Magnitudes` (11 s), `Weights`, `Seesaw.IndexTypes`, `DataExist` ; « Build completed successfully » ; **0 erreur, 0 marque**.

### Étape 7 : la borne basse

7.1 — ligne changée (ligne 138 de la copie) ; sa preuve `.of_mem_Icc _ _ D.m_mem` passe telle quelle, aucun message à cette ligne :
```lean
instance : HasLogBound D u D.m (ite u (D.logX / 2 + 2) (2 * D.logX / 5)) := .of_mem_Icc _ _ D.m_mem
```
7.2 — **Passe 1** (`essai_basse_passe1.log`, 00:27:56 → 00:40:26, 12 min 30 s, `timeout 3600`) : « build failed ». Une seule **erreur**, celle annoncée : `New/Main.lean:167:38`, dans `eventually_primeError_le_rpow`, la dernière comparaison `D'.le_of_hasLogBound (by grind)` (preuve explicite, non sondée). Vingt premières lignes :
```
error: src/New/Main.lean:167:38: `grind` failed
case grind.1.1.1.2.1.2.1.2.1.1.2.2.2.2.2.2
P : Parameters
ε : ℝ
h : 0 < ε / 6 ∧ ε < 1 / 100
D : Data P
H' : ↑(towerDeg D.s) / D.logB ≤ ↑(#D.thick)
left : D.logX₁ = rexp (D.logX * (ε / 6))
l : (1e6 * D.logX) ^ 2 ≤ D.logX₁
e : log D.logB = ε * D.logX
W :
  1e6 * D.logX ∈
    {x |
      ∀ X ∈ Set.Icc 0 (rexp x),
        ∃ u ∈ Set.Icc x (x ^ 2), primeError P.d P.N₀ (rexp u) - X * primeError P.d 1 (rexp u) ≤ rexp (-x)}
h_1 : D.HasLogLower (↑(#D.thick)) ((11 * D.logX + if false = true then log D.logB / 5 else 0) + -log D.logB)
h_2 :
  1e12 * P.c ≤ log D.logB ∧
    100 * log D.logB ≤ D.logX ∧ 1e6 * D.logX ≤ D.logX₁ ∧ 1e6 * D.logX₁ ≤ D.logB ∧ 6 * log D.logX₁ ≤ log D.logB
u : ℝ
```
Retouche dans la copie (cette preuve seule) :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Main.lean	2026-12-18 20:00:45.153901776 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Main.lean	2026-12-20 00:40:39.843810342 +0100
@@ -164,7 +164,7 @@
     _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp
       (-(1e6 * D.logX)) := by grw [star_inequality, w]
     -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`
-    _ ≤ _ := D'.le_of_hasLogBound (by grind)
+    _ ≤ _ := D'.le_of_hasLogBound (by sorry)
 
 /-- The generalised Riemann hypothesis for Dirichlet L-functions, in half-plane form: for every
 N ≥ 1 and every Dirichlet character χ mod N, L(s, χ) ≠ 0 when Re s > 1/2, the pole s = 1 of the
```
**Passe 2** (`essai_basse_passe2.log`, 18 s) : « Build completed successfully (9843 jobs) ». Il ne restait que `New.Main` et `Main`. **Une relance utilisée sur cinq.** Comme la dernière fois, `lake` avait construit en passe 1 tous les modules qui ne dépendaient pas de l'erreur.

`diff -u` final de `Magnitudes.lean` (dossier vérifié → copie) :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean	2026-12-18 20:00:45.147901614 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean	2026-12-20 00:27:56.078700971 +0100
@@ -9,6 +9,11 @@
 
 open Real Set Finset Nat NeZero
 
+-- Sonde de l'essai (copie seulement) : échoue si le but contient encore des inconnues.
+open Lean Elab Tactic in
+elab "echoue_si_inconnues" : tactic => do
+  if (← instantiateMVars (← getMainTarget)).hasExprMVar then throwError "inconnues dans le but"
+
 namespace Data
 
 variable {P} (D : Data P) {F G l l' c : ℝ} {A B : ℕ} {u}
@@ -48,7 +53,8 @@
 
 lemma HasLogBound.of_mem_Icc {l} (G H := F) [D.HasLogLower G l] [D.HasLogUpper H l'] (e :
   F ∈ Icc G H := by simp) (a : ite u (l' ≤ c)
-  (c ≤ l) := by cases u <;> grind [D.scale]) : HasLogBound D u F c := by grind [=_ exp_le_exp]
+  (c ≤ l) := by cases u <;> first | grind [D.scale] |
+    (echoue_si_inconnues; trace "COMPARAISON TENDUE (of_mem_Icc)"; trace_state; sorry)) : HasLogBound D u F c := by grind [=_ exp_le_exp]
 
 instance (priority := low) hasLogBound_natCast [NeZero A] :
   HasLogBound D u A (ite u A 0) := by grind
@@ -106,7 +112,8 @@
   D.logB) + 1) := hasLogUpper_of_abs_le (F := 99 * D.logB + exp _) (by grind [exp_le_exp])
 
 variable (D) [D.HasLogUpper A l] [D.HasLogLower G l'] [D.HasLogLower B l']
-  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale])
+  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); first | grind (splits := 99) [D.scale] |
+    (echoue_si_inconnues; trace "COMPARAISON TENDUE (le_of_hasLogBound)"; trace_state; sorry))
 
 lemma hasLogUpper_of_le : B ≤ A → D.HasLogUpper B l := by grind [cast_le]
 
@@ -128,7 +135,7 @@
 
 instance : HasLogBound D u π (ite u 4 0) := by grind [two_le_pi, pi_le_four]
 
-instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem
+instance : HasLogBound D u D.m (ite u (D.logX / 2 + 2) (2 * D.logX / 5)) := .of_mem_Icc _ _ D.m_mem
 
 instance : HasLogBound D u D.r (5 * D.logX + ite u 3 0) := .of_mem_Icc _ _ D.r_mem
 
```

### Étape 8 : le relevé

Pris dans `essai_basse_releve.log` (`lake --no-build --no-cache build`, « All targets up-to-date », messages gardés rejoués).

**8.1 / 8.2.** Marques, états et buts par position (programme `compte_buts.py` ; règle : un état est un message `info` qui commence par `P : Parameters`, `case` ou `⊢`) :
```
position                                             marques  états  buts  ?m<?m
New/Columns/JetExponentBound.lean:214:45                   1      1     1      0
New/Columns/LocalStatement.lean:240:28                     1      1     1      0
New/Columns/MarkedPrimeType.lean:67:18                     1      1     1      0
New/Curve/DepthPairs.lean:90:28                            1      1     1      0
New/Data/Magnitudes.lean:159:88                            1      1     1      0
New/Data/Magnitudes.lean:168:80                            1      1     1      0
New/Exchange/RowsReached.lean:159:26                       1      1     1      0
New/Rows/LiftVolumeHeight.lean:122:74                      1      1     1      0
New/Seesaw/IndexTypes.lean:165:2                           1      1     1      0
New/Selmer/OnePlaceDefect.lean:75:36                       1      1     1      0
New/Selmer/ThickSpacing.lean:57:46                         1      1     1      0
New/Trace/GoodIdempotent.lean:29:66                        1      1     1      0
TOTAL                                                     12     12    12      0
```
**12 marques, 12 états, 12 buts, 0 but avec inconnues** (`?m.N < ?m.M`). Aucun but vide : `releve.py` cherche aussi l'état par sa position dans tout le journal si le message qui suit la marque n'en est pas un, et ce cas ne s'est pas produit ici.

Détail (sortie de `releve.py`) : total, comptes par sonde, par sous-dossier, par déclaration (règle textuelle), puis pour chaque marque le fichier, la ligne, la colonne, la déclaration, le but en entier et huit lignes de source **de la copie** autour de l'appel. Seuls les numéros de `Magnitudes.lean` diffèrent du dossier vérifié : +5 lignes après la ligne 11, +6 après 51, +7 après 110.
```
total : 12
par sonde : {'of_mem_Icc': 4, 'le_of_hasLogBound': 8}
par sous-dossier : {'Data': 2, 'Curve': 1, 'Seesaw': 1, 'Trace': 1, 'Columns': 3, 'Exchange': 1, 'Selmer': 2, 'Rows': 1}
par déclaration : {'New/Data/Magnitudes.lean : instance (anonyme)': 2, 'New/Curve/DepthPairs.lean : lemma Data.exists_isFrobPacking': 1, 'New/Seesaw/IndexTypes.lean : instance (anonyme)': 1, 'New/Trace/GoodIdempotent.lean : instance (anonyme)': 1, 'New/Columns/JetExponentBound.lean : lemma Data.IsMarked.sum_lowColumns_le': 1, 'New/Columns/MarkedPrimeType.lean : theorem IsMarked.hasType_markOperator': 1, 'New/Columns/LocalStatement.lean : lemma Data.IsMarked.hasType_prod_markOperator_pow': 1, 'New/Exchange/RowsReached.lean : lemma Data.eq_zero_of_orthogonal_gridLevelForms': 1, 'New/Selmer/ThickSpacing.lean : lemma not_thick_of_short_arc': 1, 'New/Selmer/OnePlaceDefect.lean : lemma block_defect_le_at_place': 1, 'New/Rows/LiftVolumeHeight.lean : lemma heightLe_liftVolume_ratio': 1}

#### New/Data/Magnitudes.lean:159:88 — sonde of_mem_Icc — instance (anonyme) (ligne 158 de la copie)
but affiché :
case false
P : Parameters
D : Data P
F G l l' c : ℝ
A B : ℕ
this :
  D.HasLogUpper (↑(3 ^ Nat.log 3 D.s))
    (max (Real.log D.logX₁) (if true = true then ↑1 else 0) + if true = true then 1 else 0)
⊢ if false = true then
    (((max (Real.log D.logX₁) (if true = true then ↑1 else 0) + if true = true then 1 else 0) +
          ↑5 * if true = true then ↑3 else 0) +
        ↑22 * if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) ≤
      11 * D.logX + if false = true then Real.log D.logB / 5 else 0
  else
    (11 * D.logX + if false = true then Real.log D.logB / 5 else 0) ≤
      ((↑(Nat.log 3 D.s) * if false = true then ↑3 else 0) + ↑5 * if false = true then ↑3 else 0) +
        ↑22 * if false = true then D.logX / 2 + 2 else 2 * D.logX / 5
source (copie) :
  155: instance [HasLogBound D u (D.m ^ 22) l] :
  156:   HasLogBound D u (ofNat(2) ^ D.s) l := by cases D.m_pow; simp_all [pow_mul]
  157: 
  158: instance : HasLogBound D u (towerDeg D.s) (11 * D.logX + ite u (D.logB.log / 5) 0) := by
  159>   have := D.hasLogUpper_of_le (pow_log_le_add_one 3 D.s); rw [towerDeg, pow_add]; exact .of_mem_Icc
  160: 
  161: /-- `x¹¹ ≤ f ≤ e^c x¹¹ (log b)^{1/5}`. -/
  162: instance hasLogBound_f : HasLogBound D u D.f (11 * D.logX + ite u (D.logB.log / 5 + P.c) 0) :=

#### New/Data/Magnitudes.lean:168:80 — sonde of_mem_Icc — instance (anonyme) (ligne 168 de la copie)
but affiché :
case false
P : Parameters
D : Data P
F G l l' c : ℝ
A B : ℕ
⊢ if false = true then
    (max (5 * D.logX + if true = true then 3 else -2)
          ((if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
            (max (5 * D.logX + if true = true then 8 else 0) (if true = true then ↑1 else 0) +
              if true = true then 1 else 0)) +
        if true = true then 1 else 0) ≤
      5.5 * D.logX + if false = true then 12 else 0
  else
    (5.5 * D.logX + if false = true then 12 else 0) ≤
      max (5 * D.logX + if false = true then 3 else -2)
          ((if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
            (max (5 * D.logX + if false = true then 8 else 0) (if false = true then ↑1 else 0) +
              if false = true then 1 else 0)) +
        if false = true then 1 else 0
source (copie) :
  164: 
  165: instance {S : Finset D.Φ} [D.HasLogUpper D.f l] : D.HasLogUpper #S l :=
  166:   D.hasLogUpper_of_le (card_le_univ _)
  167: 
  168> instance : HasLogBound D u (D.n D.m) (5.5 * D.logX + ite u 12 0) := n.eq_1 .. ▸ .of_mem_Icc
  169: 
  170: instance (i) : HasLogBound D u (D.g i) (ite u 11 10 * D.logB) := .of_mem_Icc _ _ (g_mem ..)
  171: 

#### New/Curve/DepthPairs.lean:90:28 — sonde le_of_hasLogBound — lemma Data.exists_isFrobPacking (ligne 34 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (↑2 * if true = true then 2 else 0) + D.logB + (5 * D.logX + if true = true then 3 else -2) <
    (↑22 * if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
      if false = true then
        max ((if true = true then 60 else 0) + D.logB + -(5 * D.logX + if false = true then 3 else -2)) 0 +
          if true = true then 1 else 0
      else (if false = true then 60 else 0) + D.logB + -(5 * D.logX + if true = true then 3 else -2)
source (copie) :
   86:   have h1 := (@div_le_self ℝ _ _ _ · (p ^ e) _ · (by bound))
   87:   by_cases! hL : D.s ≤ e
   88:   · nth_grw 1 [← le_add_of_nonneg_left (by bound), (hn _).2, nominalWeight_add_le,
   89:       ← (by lia : 2 * 2 ≤ p), hk, cast_mul]; simp [field, mul_pow]
   90>     grw [← hL]; simpa using D.le_of_hasLogBound; simp
   91:   grind -ring [=_ @floor_div_eq_div ℝ, posPart_def, sub_one_lt_floor, nominalWeight,
   92:     ne_d_of_placeClass_eq, h1 _ (sub_nonneg.2 (hn s).1), → placeClass_of_thick]
   93: 

#### New/Seesaw/IndexTypes.lean:165:2 — sonde of_mem_Icc — instance (anonyme) (ligne 164 de la copie)
but affiché :
case false
P : Parameters
D : Data P
w : FinPlace D.E
a n j : ℕ
S T α : Type
⊢ if false = true then
    ((if true = true then 30 else 0) + if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) + Real.log D.logB ≤
      D.logX / 2 + Real.log D.logB + if false = true then 32 else 0
  else
    (D.logX / 2 + Real.log D.logB + if false = true then 32 else 0) ≤
      (if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) + Real.log D.logB
source (copie) :
  161: lemma log_N_mem_Icc : .log D.N ∈ Set.Icc (D.m * D.logB) (30 * D.m * D.logB) := by
  162:   grind [N, D.logLevelTarget_mem_Icc, (D.le_of_hasLogBound : √D.logB ≤ D.m * D.logB)]
  163: 
  164: instance {u} : D.HasLogBound u (.log D.N) (D.logX / 2 + D.logB.log + ite u 32 0) :=
  165>   .of_mem_Icc _ _ D.log_N_mem_Icc
  166: 
  167: instance : Fact D.N.Prime := ⟨D.N_prime⟩
  168: 

#### New/Trace/GoodIdempotent.lean:29:66 — sonde of_mem_Icc — instance (anonyme) (ligne 29 de la copie)
but affiché :
case false
P : Parameters
D : Data P
ϑ : D.TameChar
j : ℕ
s : D.RowIndex → ℤˣ
V : Space D.E D.RowIndex s
⊢ if false = true then
    (if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) ≤ D.logX / 2 + if false = true then 2 else -4
  else
    (D.logX / 2 + if false = true then 2 else -4) ≤
      (if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) + -if true = true then 4 else 0
source (copie) :
   25: /-- The number of lifts satisfies m = 2ϱ + 2, where ϱ = `Data.ϱ` is ⌊m/2⌋ − 1 truncated at
   26: zero; so m is even and at least 2. -/
   27: @[grind! .] lemma m_eq_two_mul_varrho_add_two : D.m = 2 * D.ϱ + 2 := by grind [ϱ]
   28: 
   29> instance {u} : D.HasLogBound u D.ϱ (D.logX / 2 + ite u 2 (-4)) := .of_mem_Icc (D.m / 4) D.m
   30:     (by simpa [field] using mod_cast by grind [le_m])
   31: 
   32: open Ideal

#### New/Columns/JetExponentBound.lean:214:45 — sonde le_of_hasLogBound — lemma Data.IsMarked.sum_lowColumns_le (ligne 208 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max
        (↑2 * (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) + Real.log D.logX₁ +
            (max (5.5 * D.logX + if true = true then 12 else 0) (Real.log D.logX₁) + if true = true then 1 else 0) +
          D.logX₁)
        ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
            (D.logB + D.logX + if true = true then 1 else 0) +
          -if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
      if true = true then 1 else 0) <
    (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
          (D.logB + D.logX + if false = true then 1 else 0) +
        ↑2 * Real.log D.logB +
      -if true = true then D.logX / 2 + 2 else 2 * D.logX / 5
source (copie) :
  210:   ∈ evenPlaces Λ, D.lowColumns j σ ≤ D.loss p / D.m + #(D.tops ∩ evenPlaces Λ) * (D.a / D.x₁) := by
  211:   rcases D.hasLogUpper_of_le_of_nonneg H.4.1.le, q.1.pos
  212:   grw [cast_sum, mul_sum, sum_le_sum (g := fun σ ↦ D.a / p / D.m + ite (σ ∈ D.tops)
  213:     (D.a / D.x₁) 0) fun σ a ↦ ?_, ← le_loss, H.card_le, deltaP]
  214>   simp [inter_comm, ← add_assoc, field]; use D.le_of_hasLogBound
  215:   simp at a; grw [(lowColumns_lowBoxes_bounds hj σ).2.1, nominalWeight,
  216:     ite_eq_right (H.notMem_thick σ (.inl a))]
  217:   obtain ⟨⟨_, _, _, e⟩, c | c⟩ := H.2 ⟨_, a⟩, le_total p D.m

#### New/Columns/MarkedPrimeType.lean:67:18 — sonde le_of_hasLogBound — theorem IsMarked.hasType_markOperator (ligne 15 de la copie)
but affiché :
P : Parameters
p : ℕ
D : Data P
⊢ (max (0 + -if false = true then D.logX / 2 + 2 else 2 * D.logX / 5)
        (↑2 * Real.log D.logX₁ + -(5 * D.logX + if false = true then 3 else -2)) +
      if true = true then 1 else 0) <
    Real.log D.logB + -if true = true then D.logX / 2 + 2 else 2 * D.logX / 5
source (copie) :
   63:     @le_exp_of_log_le ((_ ^ d) ^ _) (D.logB / 2) (by simpa using D.le_of_hasLogBound)]
   64:   use D.le_of_hasLogBound
   65:   grw (transparency := default) [← le_pow hd.pos, ← (lt_two_mul_self r0).nat_succ_le, pow_succ,
   66:     ← p.cast_pow, ← le_pow_clog h₀.1.one_lt]
   67>   field_simp; use D.le_of_hasLogBound; all_goals bound [D.le_m, h₀.1.pos]
   68: 

#### New/Columns/LocalStatement.lean:240:28 — sonde le_of_hasLogBound — lemma Data.IsMarked.hasType_prod_markOperator_pow (ligne 233 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
      (max
          (max
              ((if true = true then 128 else 0) +
                      ((D.logB + D.logX + if true = true then 1 else 0) +
                        (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0)) +
                    log D.logB +
                  ↑14 * D.logX +
                -if false = true then D.logX / 2 + 2 else 2 * D.logX / 5)
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                (max
                    (((if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
                          (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                        if true = true then 2 else 0) +
                      (D.logB + D.logX + if true = true then 1 else 0))
                    D.logX₁ +
                  if true = true then 1 else 0)) +
            if true = true then 1 else 0)
          (D.logX₁ + (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) + ↑54 * D.logX) +
        if true = true then 1 else 0) <
    ↑2 * log D.logB + (11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) + ↑14 * D.logX +
        (D.logB + D.logX + if false = true then 1 else 0) +
      if false = true then 3 else 0
source (copie) :
  236:     (List.replicate D.m Λ.attach.toList).flatten fun l _ ↦ hΛ.hasType_markOperator (D.jetCeil p) l.2
  237:   simp [← sum_mul, ← mul_assoc, ← mul_sum, ← Nat.cast_sum, sum_attach, -List.map_subtype] at h
  238:   refine ⟨h.1, h.2.imp fun _ ↦ .imp_left (le_trans' ?_)⟩; erw [← mul_sum]
  239:   grw [hΛ.card_le, sum_card_fiberwise_eq_card_filter, ← le_loss, jetCeil, Nat.ceil_lt_add_one]
  240>   gcongr ?_ * _; field; use D.le_of_hasLogBound; bound
  241: 
  242: include H hQ hv
  243: 

#### New/Exchange/RowsReached.lean:159:26 — sonde le_of_hasLogBound — lemma Data.eq_zero_of_orthogonal_gridLevelForms (ligne 142 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ ↑2 *
      (↑2 * (max (5 * D.logX + if true = true then 3 else 0) 0 + if true = true then 1 else 0) +
        ↑(2 * D.ϱ + 2 + (2 * D.ϱ + 2 + 1)) * ((if true = true then 6 else 0) + (2 + D.logB))) <
    ↑3 * ((if false = true then 22 else 20) * D.logB / 2)
source (copie) :
  155:       grw [eq_add_of_sub_eq (A s), norm_add_le, norm_mul₃_le, ← b, U.norm_inv, norm_fromBlocks, o]
  156:       simp [sq]).trans_eq congr(_ * ‖$(?_)‖)⟩) ((S _ w).exists_isTwoFactor_restriction (by grind)
  157:     (D.gridSigns_zero ▸ S ..) (D.gridSigns_zero ▸ hasGap_gridParam ..) D.le_of_hasLogBound)
  158:   any_goals simp [HCParam.laplaceIntegrand, gapThreshold, cuspConst, ↓card_rowIndex]
  159>   any_goals first | exact D.le_of_hasLogBound | rfl | fun_prop | use D.nat_lt_of_hasLogBound | grw
  160:     [(D.le_of_hasLogBound : _ + 1 ≤ √D.gProd),
  161:     (D.le_of_hasLogBound : 6 * _ ≤ √D.gProd), ← pow_add, ← pow_mul] | simp_all [← pow_mul]
  162:   repeat use o D.nat_le_of_hasLogBound

#### New/Selmer/ThickSpacing.lean:57:46 — sonde le_of_hasLogBound — lemma not_thick_of_short_arc (ligne 45 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max ((5 * D.logX + if true = true then 3 else -2) + (5 * D.logX + if true = true then 8 else 0))
          (if true = true then ↑1 else 0) +
        if true = true then 1 else 0) +
      ((if true = true then ↑27 else 0) + Real.log D.logX₁ + if true = true then ↑2 else 0) <
    ↑22 * if false = true then D.logX / 2 + 2 else 2 * D.logX / 5
source (copie) :
   53:       (by simp [D.thick_eq_neg_one_mod, *]))), @Nat.lt_pow_succ_log_self 3 out D.s]
   54:   exact (@two_pow_le_of_pow_eq_one ℓ hp.1.one_lt (i * 2) _ (by lia) (by rw [Int.cast_natCast,
   55:     pow_mul, ← A h₁ two_pow_dvd_N₁, ← map_div, D.three_term (2 * i) (2 * n) _ _ _ _ t'
   56:     _ u _ t] <;> first | lia | simp [Units.ext_iff, pow_mul, A h, A h₁, o.pow] <;> ring)).not_gt
   57>     (by grw [natAbs_natCast, hk, hn, hL]; use D.nat_le_of_hasLogBound)
   58: 
   59: omit h
   60: 

#### New/Selmer/OnePlaceDefect.lean:75:36 — sonde le_of_hasLogBound — lemma block_defect_le_at_place (ligne 15 de la copie)
but affiché :
P : Parameters
ℓ : ℕ
Γ : Type
D : Data P
⊢ ↑3 * (40 * D.logX + if true = true then 25 else 0) <
    ↑12 * (↑22 * if false = true then D.logX / 2 + 2 else 2 * D.logX / 5)
source (copie) :
   71:     rintro h _ a p b q ⟨_, c, ⟨⟩⟩ ⟨_, _, E⟩ ⟨_, v, B⟩
   72:     rcases (pow_sub_one_mul out _).trans (apply_eq_pow_of_isFrob hy (not_dvd_ordCompl hp.out out)
   73:       ((P.isPrimitiveRoot_zeta.pow_of_dvd out (ordProj_dvd ..)).map_of_injective
   74:       e.injective).1).symm,
   75>       log_mono .refl hp.out.one_lt (D.nat_le_of_hasLogBound : D.h₂ ^ 3 ≤ (2 ^ D.s) ^ 12) with X
   76:     simp [(hj.2 _).1 A, P.isPrimitiveRoot_zeta.ne_zero out, ← pow_mul 2] at *
   77:     apply not_thick_of_short_arc c v (C B _ X) (C (by rwa [E, ← pow_mul, ← pow_add]) _ X)
   78:       h <;> omega)

#### New/Rows/LiftVolumeHeight.lean:122:74 — sonde le_of_hasLogBound — lemma heightLe_liftVolume_ratio (ligne 103 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max
        (max
            ((if true = true then 2 else 0) +
              ((5 * D.logX + if true = true then 3 else 0) +
                ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                      (D.logB + D.logX + if true = true then 1 else 0) +
                    ↑3 * log D.logB +
                  -((if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
                      (5 * D.logX + if false = true then 3 else -2)))))
            ((5 * D.logX + if true = true then 3 else 0) +
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                    (D.logB + D.logX + if true = true then 1 else 0) +
                  ↑3 * log D.logB +
                -((if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
                    (5 * D.logX + if false = true then 3 else -2)))) +
          if true = true then 1 else 0)
        (max
            (((if true = true then 10 else 0) + if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) + ↑999 * D.logX)
            ((5 * D.logX + if true = true then 3 else -2) +
              ((if true = true then 6 else 0) +
                ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                      (D.logB + D.logX + if true = true then 1 else 0) +
                    ↑3 * log D.logB +
                  -((if false = true then D.logX / 2 + 2 else 2 * D.logX / 5) +
                      (5 * D.logX + if false = true then 3 else -2))))) +
          if true = true then 1 else 0) +
      if true = true then 1 else 0) <
    (5 * D.logX + if false = true then 3 else -2) +
      (log D.logB +
        ((11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
              (D.logB + D.logX + if false = true then 1 else 0) +
            ↑3 * log D.logB +
          -((if true = true then D.logX / 2 + 2 else 2 * D.logX / 5) + (5 * D.logX + if true = true then 3 else -2))))
source (copie) :
  118:   refine O.heightLe_of_eq_zpow_mul (.mul (y := fun ι ↦ u ((θ ι).powTwist j) / u 1) ⟨_, _,
  119:     (_ : ℕ) * (D.r * β), T 1, d _ ▸ norm_det_compressedGramOp_arch_le (sep 1)
  120:     (fun | ⟨_, y, rfl⟩ => tst 1 y) rfl S, fun ι ↦ ?_, .of_forall
  121:     fun _ ↦ by simp [← mul_sum]; grw [g]; simp⟩ ((heightLe_inv_heckeValueProd_div O j).pow _))
  122>     (by rw [← mul_add, ← mul_add]; gcongr; simpa [mul_sub, add_sub] using D.le_of_hasLogBound) fun ι
  123:     n ↦ ⟨0, by
  124:     have := div_ne_zero_iff.1 n; simp [← (H _).2, field, div_pow, V 1, *]
  125:     erw [V ((θ ι).powTwist j)]; simp; ring⟩
```
Positions communes aux deux essais (fait, sans interprétation) : 9 positions sont dans les deux relevés, borne haute et borne basse : les instances de `towerDeg s`, de `n m`, de `log N` et de `ϱ`, et `JetExponentBound:214`, `LocalStatement:240`, `MarkedPrimeType:67`, `RowsReached:159:26` et `LiftVolumeHeight:122`. Les 3 positions nouvelles sont `Curve/DepthPairs.lean:90`, `Selmer/ThickSpacing.lean:57` et `Selmer/OnePlaceDefect.lean:75`. Les 5 déclarations de l'étape 1 qui ne sont plus marquées : `weylNormSq_Bmu_le`, `exists_isFitFamily`, `heightLe_inv_ratio`, `normSqAt_comparisonForm_le` et `lineMultiplier_integral_and_small`. `sum_allowedLoss_mul_log_le` n'a pas cassé cette fois.

**8.3** `#check` et documentation des déclarations touchées, pris dans le dossier vérifié (volume en lecture seule ; `Cinq3.lean`, journal `essai_basse_fiches.log`) :
```
@@FICHE Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB	thm	New.Data.Magnitudes	lignes 151-152
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB {P : Parameters} (D : Data P)
  {u : Bool} : D.HasLogBound u (↑(towerDeg D.s)) (11 * D.logX + if u = true then Real.log D.logB / 5 else 0)
@@FICHE Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat	thm	New.Data.Magnitudes	lignes 161-161
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑(D.n D.m)) (5.5 * D.logX + if u = true then 12 else 0)
@@FICHE Data.exists_isFrobPacking	thm	New.Curve.DepthPairs	lignes 31-92
@@DOC Let w(σ) ≤ n_σ ≤ w(σ) + x^42, p prime, (p/d) ≠ 1, L = F(p) + ∑v_p(`Data.depthLossInt`). Some i,
y, admissible (`IsFrobPacking`, partners −p^jσ, y = 0 unless p is inert), have (p/d) = −1, i = 1,
∑(v_p(n_σ!) − y_σ) ≤ L, or else ∑((1/(p−1) − ρ_p)n_σ + 4b₂ − y_σ) ≤ L. 
@@FINDOC
Data.exists_isFrobPacking {P : Parameters} (D : Data P) {p : ℕ} {n : D.Φ → ℕ}
  (hn : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(n σ) ∧ ↑(n σ) ≤ D.nominalWeight σ + D.x ^ 42) (hp : Nat.Prime p)
  (h : (chiK P.d) ↑p ≠ 1) :
  ∃ i y,
    IsFrobPacking p n i y ∧
      have L := D.forcedPart p + ∑ s, ↑(padicValNat p (D.depthLossInt (n s)));
      (chiK P.d) ↑p = -1 ∧ i = 1 ∧ ∑ s, (↑(padicValNat p (n s).factorial) - ↑(y s)) ≤ L ∨
        ∑ s, ((1 / (↑p - 1) - nonsplitWeight P.d p) * ↑(n s) + ↑D.b₂ * 4 - ↑(y s)) ≤ L
@@FICHE Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue	thm	New.Seesaw.IndexTypes	lignes 164-165
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (Real.log ↑D.N) (D.logX / 2 + Real.log D.logB + if u = true then 32 else 0)
@@FICHE Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg	thm	New.Trace.GoodIdempotent	lignes 29-30
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.ϱ) (D.logX / 2 + if u = true then 2 else -4)
@@FICHE Data.IsMarked.sum_lowColumns_le	thm	New.Columns.JetExponentBound	lignes 206-221
@@DOC For marked Λ and j < m: #Λ·δ_p + 𝔯·∑_σ `Data.lowColumns` j σ ≤ loss(p)/m + #(even tops)·a/x₁,
the sum over the even places σ (those inducing a prime in Λ), with δ_p = `Data.deltaP` p. 
@@FINDOC
Data.IsMarked.sum_lowColumns_le {P : Parameters} {D : Data P} {Λ : Finset (FinPlace D.E)} {p : ℕ}
  [q : Fact (Nat.Prime p)] {j : ℕ} (hj : j < D.m) [PadicPlace p] (H : Data.IsMarked Λ) :
  ↑Λ.card * ↑(D.deltaP p) + ↑(D.ceilLogM p) * ↑(∑ σ ∈ Data.evenPlaces Λ, Data.lowColumns j σ) ≤
    D.loss p / ↑D.m + ↑(D.tops ∩ Data.evenPlaces Λ).card * (↑D.a / D.x₁)
@@FICHE Data.IsMarked.hasType_markOperator	thm	New.Columns.MarkedPrimeType	lignes 12-67
@@DOC For Λ marked at p, l in Λ and any s, the operator p^{A_l}T_{l,𝔯} (`Data.IsMarked.markOperator`)
keeps the integral columns and is onto modulo p^s up to an index of exponent at most (128A_l log
b/(mp) + s/x^14 + x^40)·dim(columns) (`HasType`). 
@@FINDOC
Data.IsMarked.hasType_markOperator {P : Parameters} {p : ℕ} {D : Data P} [h₀ : Fact (Nat.Prime p)] [PadicPlace p]
  {Λ : Finset (FinPlace D.E)} (hΛ : Data.IsMarked Λ) (s : ℕ) {l : FinPlace D.E} (hl : l ∈ Λ) :
  HasType (↑p) Data.integralColumns s (hΛ.markOperator ⟨l, hl⟩)
    ((128 * ↑(Data.markExponent l) * (D.logB / (↑D.m * ↑p)) + 1 / D.x ^ 14 * ↑s + D.x ^ 40) *
      ↑(Module.finrank ℂ (SubmoduleElem D.Column)))
@@FICHE Data.IsMarked.hasType_prod_markOperator_pow	thm	New.Columns.LocalStatement	lignes 230-240
@@DOC For marked Λ, Y = ∏_{l∈Λ} `Data.IsMarked.markOperator` l and M the integral columns: Y^m keeps
M, and [M : Y^m M + p^{j_p} M] divides p^c (`IndexDvd`) for some natural
c ≤ 3·loss(p)·dim(columns). 
@@FINDOC
Data.IsMarked.hasType_prod_markOperator_pow {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)]
  [PadicPlace p] {Λ : Finset (FinPlace D.E)} (hΛ : Data.IsMarked Λ) :
  HasType (↑p) Data.integralColumns (D.jetCeil p) ((List.map hΛ.markOperator Λ.attach.toList).prod ^ D.m)
    (3 * D.loss p * ↑(Module.finrank ℂ (SubmoduleElem D.Column)))
@@FICHE Data.eq_zero_of_orthogonal_gridLevelForms	thm	New.Exchange.RowsReached	lignes 137-162
@@DOC There is a real point g of U(Z_{0,0}) such that a form y of level g₀g₁ on Y₀ vanishes if it is
orthogonal to x ↦ φ((x ⊕ 1)g) for all forms φ of principal level `Data.gridLevelGen` on
Z_{0,0} = Y₀ ⊕ ⟨1⟩.

Every row pairs with a restriction of explicit level. 
@@FINDOC
Data.eq_zero_of_orthogonal_gridLevelForms {P : Parameters} (D : Data P) :
  ∃ g,
    ∀ y ∈ D.principalForms (D.spaceY 0),
      (∀ φ ∈ Data.gridLevelForms 0,
          ((D.spaceY 0).petersson ↑y fun x => ↑φ ((G.reindex (Equiv.refl (D.Y 0 ⊕ Unit)) ⋯) (G.sum (x, 1)) * (g, 1))) =
            0) →
        ↑y = 0
@@FICHE not_thick_of_short_arc	thm	New.Selmer.ThickSpacing	lignes 43-57
@@DOC Spacing: let ℓ ≤ kt, 0 < i < n ≤ 27s, and g'g⁻¹, g'g₁⁻¹ raise e(ζ)^{ℓ^a} to the powers ℓ^n,
ℓ^i. If the embeddings read by g and g' are thick, that read by g₁ is not. 
@@FINDOC
not_thick_of_short_arc {P : Parameters} {D : Data P} {ℓ : ℕ} [hp : Fact (Nat.Prime ℓ)] {e : D.E →+* PadicAlgCl ℓ}
  {g g' g₁ : Gp ℓ} [PadicIso ℓ] {a i n : ℕ} (t : NumberField.InfinitePlace.mk (complexEmbOf e g) ∈ D.thick)
  (t' : NumberField.InfinitePlace.mk (complexEmbOf e g') ∈ D.thick)
  (h : (g' * g⁻¹) (e (P.ζ D.s) ^ ℓ ^ a) = (e (P.ζ D.s) ^ ℓ ^ a) ^ ℓ ^ n)
  (h₁ : (g' * g₁⁻¹) (e (P.ζ D.s) ^ ℓ ^ a) = (e (P.ζ D.s) ^ ℓ ^ a) ^ ℓ ^ i) (hk : ℓ ≤ D.k * D.t) (hi : 0 < i)
  (hn : i < n) (hL : n ≤ 27 * D.s) : NumberField.InfinitePlace.mk (complexEmbOf e g₁) ∉ D.thick
@@FICHE block_defect_le_at_place	thm	New.Selmer.OnePlaceDefect	lignes 9-84
@@DOC Local loss at one place above ℓ. For O large take lattices: one of rank r with row jumps J,
others with single jump c ∈ [0, t); and a class `Lift.InClass` with jumps among theirs, crystalline,
or tame for ℓ ∣ g. For L among them and in the class, Z_f(L^∨(1)) modulo `Lift.cupOrthogonal` has
normalised length ≤ [G_ℓ : j(Γ)]·rk L·loss/x, x = 1 for the row, else D.t.

Crystalline losses above ℓ are affordable. 
@@FINDOC
block_defect_le_at_place {P : Parameters} {ℓ : ℕ} {Γ : Type} {D : Data P} [hp : ThePrime ℓ] [PadicIso ℓ] [Group Γ]
  [𝒥 : OverGp Γ ℓ] [TopologicalSpace Γ] {e : D.E →+* PadicAlgCl ℓ} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ}
  (hJ : IsRowType D r t J) (hj : IsCompletionGroup e toGp) :
  ∀ᶠ (O : CoeffRing ℓ) in Filter.atTop,
    ∀ {L : Option (Fin t) → Lift.GalLattice (↥↑O) Γ} {F : Filter Γ} {K : Γ → Polynomial ↥↑O → Prop}
      {U : (↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]) → Finset ℤ},
      (∃ n, ℓ = D.g n ∧ ∀ (s : Γ), IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) ∨
          F = ⊤ ∧ K = ⊥ →
        (∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]), ∀ a ∈ U g, ∃ i, jump (L i).ρ g a ≠ 0) →
          (∀ (i : Option (Fin t)) (g : Gp ℓ),
              HasJumps (L i).ρ (coeffEmb O g) (i.elim (J (complexEmbOf e g)) fun c => {↑↑c})) →
            Module.finrank (↥↑O) (L none).Carrier = r →
              ∀ (c : Option (Fin t)),
                have x := if c = none then 1 else D.t;
                InClass F K U (L c) →
                  CoeffRing.normLength
                      (relLength (crysCocycles (L c).tateDual.ρ) (Lift.cupOrthogonal (InClass F K U) (L c).tateDual)) ≤
                    ↑toGp.range.index * ↑(↑(Module.finrank (↥↑O) (L c).Carrier) * (loss D ℓ / ↑x))
@@FICHE Data.heightLe_liftVolume_ratio	thm	New.Rows.LiftVolumeHeight	lignes 97-127
@@DOC For m-fold twists θ(ι) satisfying `Data.IsFitFamily` and 1 ≤ j ≤ m, the volume ratios
λ_j(1)/λ_j(θ(ι)^j) (`Data.liftVolume`) have height (`HeightLe`) at most d·k·(B₀·log b − 𝖴), with d
the dimension of `Data.rows` and 𝖴 = `Data.dirCost` (size of a jet less its forced divisibility), B₀
= fa(log b)³/(mk) = `Data.B₀`.

The rows repay the cost of the idle directions. 
@@FINDOC
Data.heightLe_liftVolume_ratio {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist} (O : D.IsFitFamily θ)
  (j : ↑D.LiftIndex) :
  HeightLe (↑D.rowDim * (↑D.k * (D.logB * D.B₀ - D.dirCost))) fun ι => D.liftVolume 1 ↑j / D.liftVolume (θ ι) ↑j
@@FICHE eventually_primeError_le_rpow	thm	New.Main	lignes 147-167
@@DOC One-sided bound: for parameters N₀, d as in `Parameters` and 0 < ε < 1/100, the remainder
R_{N₀}(x) (`primeError`) is at most x^{8ε − 1/2} for all large x. 
@@FINDOC
eventually_primeError_le_rpow (P : Parameters) {ε : ℝ} (h : 0 < ε / 6 ∧ ε < 1 / 100) :
  ∀ᶠ (x : ℝ) in Filter.atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1)
code 0

real	1m2,057s
user	0m0,063s
sys	0m0,052s
```
**8.4** Preuves remplacées à la main par `sorry` : une seule, `eventually_primeError_le_rpow` (`New/Main.lean:167`), avec son erreur ci-dessus. Avertissements « declaration uses `sorry` » : **13** (les 12 déclarations où la sonde a mis `sorry`, plus `eventually_primeError_le_rpow`) :
```
warning: src/New/Data/Magnitudes.lean:158:0: declaration uses `sorry`
warning: src/New/Data/Magnitudes.lean:168:0: declaration uses `sorry`
warning: src/New/Curve/DepthPairs.lean:34:6: declaration uses `sorry`
warning: src/New/Seesaw/IndexTypes.lean:164:0: declaration uses `sorry`
warning: src/New/Trace/GoodIdempotent.lean:29:0: declaration uses `sorry`
warning: src/New/Columns/JetExponentBound.lean:208:6: declaration uses `sorry`
warning: src/New/Columns/MarkedPrimeType.lean:15:8: declaration uses `sorry`
warning: src/New/Columns/LocalStatement.lean:233:6: declaration uses `sorry`
warning: src/New/Exchange/RowsReached.lean:142:6: declaration uses `sorry`
warning: src/New/Selmer/ThickSpacing.lean:45:6: declaration uses `sorry`
warning: src/New/Selmer/OnePlaceDefect.lean:15:6: declaration uses `sorry`
warning: src/New/Rows/LiftVolumeHeight.lean:103:6: declaration uses `sorry`
warning: src/New/Main.lean:149:6: declaration uses `sorry`
```
**8.5** Modules non construits : aucun (« All targets up-to-date (9843 jobs) »).

### Étape 9 : pour finir

Dossier vérifié (volume en lecture seule ; `essai_basse_etape9.log`) : identique à l'étape 0.
```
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

real	0m5,439s
user	0m0,035s
sys	0m0,043s
```
Taille de `<volume>/essai_chaine/` : 15 077 664 650 octets (15 Go). **Pas supprimé.** Dans sa `src`, deux fichiers diffèrent du dossier vérifié : `New/Data/Magnitudes.lean` (sonde et borne basse) et `New/Main.lean` (le `sorry` de l'étape 7).

## 4. Programmes et fichiers d'appoint

- Dans le volume, `<volume>/appoint/cinq/` : `Cinq.lean` (commande `#comparaisons`, étape 1), `Cinq2.lean` (`#fiche` et `#print`, étapes 2 et 3 ; la commande `#fiche` est reprise du rapport sur le plan), `Cinq3.lean` (étape 8.3).
- Hors du conteneur, lecture seule : `etape4.py` (étape 4), `releve.py` (copie de celui de l'essai précédent, avec recherche de l'état par position), `compte_buts.py` (repris de l'essai précédent), `ecrire_rapport.py` (ce rapport). Lanceurs : `verifie_ro.sh` (dossier vérifié, volume en lecture seule), `essai.sh` (copie en écriture), et celui des fois précédentes (étape 0).
- Journaux `<volume>/journaux/` : `cinq_etape0.log`, `cinq_lean.log`, `cinq_lean2.log`, `essai_basse_etape6.log` (essai raté), `essai_basse_etape6b.log`, `essai_basse_passe1.log`, `essai_basse_passe2.log`, `essai_basse_releve.log`, `essai_basse_fiches.log`, `essai_basse_etape9.log`.

Texte de `Cinq.lean` :
```lean
import Main
open Lean Meta Elab Command

set_option maxHeartbeats 0

/-- Les quatre règles de comparaison et, pour chacune, les positions des arguments
(grandeur gauche, grandeur droite, exposant gauche, exposant droit, instance 1, instance 2),
d'après leur `#check` (affiché plus bas). -/
def regles : List (Name × Array Nat) :=
  [(``Data.le_of_hasLogBound, #[2, 3, 4, 5, 6, 7]), (``Data.lt_of_hasLogBound, #[2, 3, 4, 5, 6, 7]),
   (``Data.nat_le_of_hasLogBound, #[4, 5, 2, 3, 6, 7]), (``Data.nat_lt_of_hasLogBound, #[4, 5, 2, 3, 6, 7])]

def instM : Name := `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue

/-- Auxiliaire : un composant de nom qui commence par `_` (`_proof_1`, `_simp_1`, `_auxLemma`…)
ou par `match_`. -/
def estAux (n : Name) : Bool :=
  n.components.any fun c => match c with
    | .str _ s => s.startsWith "_" || s.startsWith "match_"
    | _ => false

def coupe (s : String) (k : Nat := 1500) : String :=
  if s.length ≤ k then s!"({s.length} car.) {s}" else s!"({s.length} car., coupé à {k}) {s.take k}…"

def uneLigne (s : String) : String := s.replace "\n" "⏎"

/-- `#comparaisons n` : parcourt le terme de preuve de n et de ses auxiliaires (constantes citées
dont le nom est auxiliaire, de proche en proche) avec `Meta.transform`, qui remplace les variables
liées par des variables libres ; pour chaque application d'une des quatre règles (au moins 8
arguments), affiche la règle, la déclaration où elle se trouve, F, G, l, l' (ppExpr) et si l'une
des deux instances cite directement l'instance de m. -/
elab "#comparaisons " id:ident : command => liftTermElabM do
  let env ← getEnv
  let n ← realizeGlobalConstNoOverloadWithInfo id
  let mut todo := #[n]; let mut vus : NameSet := {}
  let res ← IO.mkRef (#[] : Array String)
  let consts ← IO.mkRef (#[] : Array Name)
  let mut total := 0; let mut gardees := 0
  let cnt ← IO.mkRef ((0 : Nat), (0 : Nat))
  while h : todo.size > 0 do
    let d := todo.back; todo := todo.pop
    if vus.contains d then continue
    vus := vus.insert d
    let some ci := env.find? d | continue
    let some v := ci.value? (allowOpaque := true) | continue
    for c in v.getUsedConstants do
      if estAux c && !vus.contains c then todo := todo.push c
    discard <| Meta.transform v (pre := fun x => do
      if let some f := x.getAppFn.constName? then
        if let some (_, pos) := regles.find? (·.1 == f) then
          let a := x.getAppArgs
          if a.size ≥ 8 then
            let garde := a[pos[4]!]!.getUsedConstants.contains instM || a[pos[5]!]!.getUsedConstants.contains instM
            cnt.modify fun (t, g) => (t + 1, if garde then g + 1 else g)
            let pp (i : Nat) : MetaM String := do return coupe (toString (← ppExpr a[pos[i]!]!))
            let s := s!"@@APP {f}\tdans {d}\tinstance de m : {if garde then "oui" else "non"}\n" ++
              s!"  F  = {← pp 0}\n  G  = {← pp 1}\n  l  = {← pp 2}\n  l' = {← pp 3}"
            res.modify (·.push s)
            if garde then
              for i in [0, 1] do
                for c in a[pos[i]!]!.getUsedConstants do consts.modify (·.push c)
      return .continue)
  let (t, g) ← cnt.get
  let cs := ((← consts.get).toList.eraseDups.filter fun c =>
    match (env.getModuleIdxFor? c).map (fun i => env.header.moduleNames[i.toNat]!) with
    | some m => m.getRoot == `New | none => false).toArray.qsort Name.lt
  logInfo m!"@@DECL {n} : {t} applications, dont {g} avec l'instance de m ; déclarations parcourues : {vus.size}\n{"\n".intercalate (← res.get).toList}\n@@CONSTS_NEW {cs.size} : {cs.toList}"

#check @Data.le_of_hasLogBound
#check @Data.lt_of_hasLogBound
#check @Data.nat_le_of_hasLogBound
#check @Data.nat_lt_of_hasLogBound
#print Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue

#comparaisons Data.weylNormSq_Bmu_le
#comparaisons Data.sum_allowedLoss_mul_log_le
#comparaisons exists_isFitFamily
#comparaisons Data.heightLe_inv_ratio
#comparaisons normSqAt_comparisonForm_le
#comparaisons Data.lineMultiplier_integral_and_small
```

## 5. Ce qui n'a pas été fait, écarts, surprises

- Étape 1 : la règle « l'instance cite celle de m » est directe (`getUsedConstants` de l'argument d'instance). Les comparaisons où m n'intervient que par une autre instance (`k`, `n m`, `ϱ`, `log N`…) sont comptées parmi les écartées.
- Étape 1, point 4, et étape 5.1 : non faits, parce que non nécessaires (la commande marche, le but manquant est dans les journaux).
- Étape 2.1 : 4 des 39 constantes sont des auxiliaires fabriqués (`_proof_N`), sans position dans la source.
- Étape 6 : un premier essai raté par ma faute (commentaire `/--` devant `open … in`) ; corrigé, puis 0 erreur et 0 marque.
- Surprise : avec la sonde corrigée, `RowsReached.lean:159:26` est encore marqué, mais avec un seul but, sans inconnue.
- Surprise : `sum_allowedLoss_mul_log_le`, qui avait cassé avec la borne haute, passe avec la borne basse ; à l'inverse, la dernière comparaison de `eventually_primeError_le_rpow` casse, comme la consigne l'annonçait.
- Rappel : une comparaison prouvée autrement que par les deux preuves par défaut sondées ne laisse pas de marque. Elle ne se voit que si elle casse (ici `Main.lean:167`).
- Rien n'a été supprimé ; rien de la copie n'est publié.

Ce rapport recopie ce que Lean compare aux endroits relevés, et ce qui ne se prouve plus quand on affaiblit la borne basse de m dans une copie. Il ne dit pas pourquoi le ½ est le bon exposant.
