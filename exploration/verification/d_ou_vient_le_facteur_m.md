# D'où vient le facteur m dans les cinq comparaisons

Rapport écrit le 20 décembre 2026 en suivant `chercher_le_facteur_m_pour_claude_code.md`, parties A et B.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/facteur_etape0.log`) :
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

real	1m25,539s
user	0m0,069s
sys	0m0,110s
```
- Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici en dépendent.
- Image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 de la vérification ; podman sans droits d'administrateur ; `--network none` à chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise (seules `HOME`, `ELAN_HOME`, `PATH`, `LEAN_NUM_THREADS=8` sont posées dans le conteneur) ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `taskset -c 0-7`. Rien téléchargé, aucune image tirée.
- Partie A : étape 0 et commandes Lean avec **le volume entier en lecture seule** (`lake env lean`, rien reconstruit). Partie B : volume en lecture seule, `<volume>/essai_chaine` monté en écriture par-dessus.
- **Hors du conteneur**, en lecture seule : la recherche des noms et les listes dans `<volume>/appoint/neuf/graphe.tsv`, le `grep` de `allowedLoss`, la lecture des sources pour les extraits, et le relevé des journaux (programmes Python au §4). Les modifications de la copie (une ligne de `Main.lean`, remise de `Main.lean` par `cp -p`, remise de l'instance de m) ont aussi été faites depuis l'hôte, dans `<volume>/essai_chaine` seulement.
- Durées : étape 0 : 1 min 26 s ; étape 1 (Lean) : 13 s ; étapes 2 et 3 (Lean) : 7 s ; étape 4 (`+New.Main`) : 1 min 4 s ; étape 5 (construction entière) : 13 min 15 s ; étape 6 : 1 min 8 s. Partie B : environ 16 minutes de calcul, sous le plafond d'une heure ; une seule construction entière, sans relance.

## 2. Partie A

### Étape 1 : les appuis dont l'énoncé cite m

Commande `#appuis` (fichier `<volume>/appoint/facteur/Facteur.lean`, texte complet au §4), journal `<volume>/journaux/facteur_etape1.log`. Règles :

- **Appui direct** : constante citée par le terme de preuve (`ConstantInfo.value?`, `Expr.getUsedConstants`) de la déclaration ou de ses auxiliaires, traversés de proche en proche. Auxiliaire : un composant du nom commence par `_` ou par `match_` (même règle que `#comparaisons`).
- **Écrite à la main** (règle des rapports précédents) : module du dépôt (`Lib`, `New`, `Main`, `Statements`), `findDeclarationRanges?` donne une position, dernier composant hors de `rec`, `recOn`, `casesOn`, `noConfusion`, `noConfusionType`, `below`, `brecOn`, `binductionOn`, `ibelow`, et pas auxiliaire. Les déclarations de Mathlib ne sont donc pas comptées. La déclaration elle-même est exclue.
- **Gardé** : le type (l'énoncé) de l'appui cite directement (`getUsedConstants`) au moins une des huit constantes `Data.m`, `Data.ϱ`, `Data.n`, `Data.LiftIndex`, `Data.B₀`, `Data.N`, `Data.allowedLoss`, `Data.loss`. Les huit existent sous ces noms (lignes `@@CIBLE` du journal, toutes `true`). Une instance qui cite une autre instance qui cite `Data.m` ne compte pas.
- `#check` = `PrettyPrinter.ppSignature`, coupé à trente lignes.

| déclaration | fichier | appuis directs écrits à la main | gardés | déclarations parcourues (elle et ses auxiliaires) |
|-|-|-|-|-|
| `Data.sum_allowedLoss_mul_log_le` | `New/Columns/SizeEstimates.lean` | 48 | 3 | 27 |
| `exists_isFitFamily` | `New/Selmer/FitTwistsExist.lean` | 338 | 17 | 90 |
| `Data.heightLe_inv_ratio` | `New/Rows/HeckeValueHeight.lean` | 293 | 15 | 97 |
| `normSqAt_comparisonForm_le` | `New/Rows/ComparisonForms.lean` | 286 | 24 | 67 |
| `Data.lineMultiplier_integral_and_small` | `New/Rows/LineArithmetic.lean` | 270 | 26 | 107 |

Liste des constantes gardées par déclaration (et constantes citées dans l'énoncé) :

- `Data.sum_allowedLoss_mul_log_le` : `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (Data.m) ; `Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue` (Data.N) ; `Data.le_m` (Data.m)
- `exists_isFitFamily` : `coprime_q_of_isAuxiliary` (Data.N) ; `exists_hasRow_auxPair` (Data.m, Data.LiftIndex) ; `exists_mFoldTwist_selmerLengthLe` (Data.LiftIndex) ; `isApt_auxPair` (Data.LiftIndex) ; `isApt_rank_one` (Data.m, Data.LiftIndex) ; `trivialLift_mem_range_tupleProj_rank_one` (Data.m, Data.LiftIndex) ; `Data.hasRigidLabels_spaceW` (Data.LiftIndex) ; `Data.hundred_mul_m_le_k` (Data.m) ; `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (Data.m) ; `Data.levelNorm_mem_and_notMem_of_mem_Q` (Data.N) ; `Data.lifts_auxLift` (Data.LiftIndex) ; `Data.m_eq_two_mul_varrho_add_two` (Data.m, Data.ϱ) ; `Data.r_add` (Data.m) ; `Data.range_goodLift_le` (Data.LiftIndex) ; `IsRowType.mk` (Data.m) ; `Data.IsFitFamily.mk` (Data.m, Data.LiftIndex, Data.B₀) ; `Data.MFoldTwist.powTwist` (Data.LiftIndex)
- `Data.heightLe_inv_ratio` : `Data.classAut_eq_bot_of_le_chosenLevel` (Data.m, Data.n) ; `Data.depth_indicator_jet` (Data.m) ; `Data.exists_test_form_inner_kernelForm` (Data.m, Data.LiftIndex) ; `Data.heightLe_norm_trivialLift_sq` (Data.m, Data.LiftIndex, Data.B₀) ; `Data.hundred_mul_m_le_k` (Data.m) ; `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (Data.m) ; `Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat` (Data.m, Data.n) ; `Data.le_m` (Data.m) ; `Data.m_eq_two_mul_varrho_add_two` (Data.m, Data.ϱ) ; `Data.omega_zpow_ne_one` (Data.m) ; `Data.r_add` (Data.m) ; `Data.w_le_nominalWeight_add` (Data.m) ; `Data.IsFitFamily.denominator_le` (Data.m, Data.LiftIndex, Data.B₀) ; `Data.IsFitFamily.height_le` (Data.LiftIndex) ; `Data.MFoldTwist.powTwist` (Data.LiftIndex)
- `normSqAt_comparisonForm_le` : `SmallFormValues` (Data.LiftIndex) ; `comparisonForm` (Data.LiftIndex) ; `comparisonForm_apply` (Data.m, Data.LiftIndex, Data.B₀) ; `glueLattice` (Data.m, Data.LiftIndex) ; `instInnerProductSpaceComplexSmallFormValues` (Data.LiftIndex) ; `instNormedAddCommGroupSmallFormValues` (Data.LiftIndex) ; `lineScale` (Data.m, Data.LiftIndex, Data.B₀) ; `smallHookNumber` (Data.LiftIndex) ; `splittingV` (Data.m, Data.LiftIndex) ; `Data.BigIndex` (Data.LiftIndex) ; `Data.DetIndex` (Data.LiftIndex) ; `Data.MemberIndex` (Data.LiftIndex) ; `Data.PadIndex` (Data.LiftIndex) ; `Data.Tables` (Data.LiftIndex) ; `Data.card_classAut_dvd_chosenGroupOrder` (Data.m, Data.n) ; `Data.card_detIndex` (Data.m, Data.LiftIndex) ; `Data.card_stdClasses_le_exp_mul_log` (Data.m, Data.n) ; `Data.hundred_mul_m_le_k` (Data.m) ; `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (Data.m) ; `Data.levelNorm_mem_and_notMem_of_mem_Q` (Data.N) ; `Data.lineMultiplier` (Data.m, Data.LiftIndex) ; `Data.m_eq_two_mul_varrho_add_two` (Data.m, Data.ϱ) ; `Data.rank_bounds_card_bigIndex` (Data.m, Data.n, Data.LiftIndex) ; `Data.untwistedAuxPair` (Data.LiftIndex)
- `Data.lineMultiplier_integral_and_small` : `Data.BigIndex` (Data.LiftIndex) ; `Data.DetIndex` (Data.LiftIndex) ; `Data.LPlusIndex` (Data.LiftIndex) ; `Data.MemberIndex` (Data.LiftIndex) ; `Data.PadIndex` (Data.LiftIndex) ; `Data.bigChar` (Data.LiftIndex) ; `Data.bigCharExp` (Data.LiftIndex) ; `Data.card_classAut_dvd_chosenGroupOrder` (Data.m, Data.n) ; `Data.card_detIndex` (Data.m, Data.LiftIndex) ; `Data.card_detIndex_add_bigCharExp` (Data.LiftIndex) ; `Data.card_stdClasses_le_exp` (Data.m, Data.n) ; `Data.detRows` (Data.m, Data.LiftIndex) ; `Data.exists_denom_linePolyCoords` (Data.m, Data.LiftIndex) ; `Data.hundred_mul_m_le_k` (Data.m) ; `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` (Data.m) ; `Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat` (Data.m, Data.n) ; `Data.lPlusDatum` (Data.LiftIndex) ; `Data.lineMultiplier` (Data.m, Data.LiftIndex) ; `Data.linePolyCoords` (Data.m, Data.LiftIndex) ; `Data.m_eq_two_mul_varrho_add_two` (Data.m, Data.ϱ) ; `Data.posEquiv` (Data.m, Data.LiftIndex) ; `Data.r_add` (Data.m) ; `Data.twistedChi` (Data.LiftIndex) ; `Data.twistedChi_hasWeight` (Data.LiftIndex) ; `Data.untwistedAuxPair` (Data.LiftIndex) ; `Data.weylNormSq_linePolyCoords_le` (Data.m, Data.LiftIndex)

#### Data.sum_allowedLoss_mul_log_le

48 appuis directs écrits à la main, 3 gardés (ordre : `Name.lt`).

<details><summary>Les 48 appuis directs (noms seulement)</summary>

```
Data,
 Parameters,
 chiK,
 Data.E,
 Data.HasLogUpper,
 Data.IsShortPrime,
 Data.N,
 Data.a,
 Data.allowedLoss,
 Data.b,
 Data.budget,
 Data.c_ge,
 Data.f,
 Data.hasLogBound_add,
 Data.hasLogBound_f,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.hasLogUpper_of_le_of_nonneg,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundLogBLog,
 Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue,
 Data.instHasLogBoundLogX₁Log,
 Data.instHasLogBoundOfNatReal,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.instNumberFieldE,
 Data.le_m,
 Data.le_of_hasLogBound,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.loss,
 Data.m,
 Data.nonsplitPrimes,
 Data.s,
 Data.scale,
 Data.x₁,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instFieldE,
 Parameters.instHeegD,
 PrimeSevenModEight.toFact,
 Data.HasLogBound.pos
```
</details>

1. énoncé cite : Data.m

**`Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 131–131.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Commentaire de documentation :
```
(aucun)
```

2. énoncé cite : Data.N

**`Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue`** — sorte `thm`, module `New.Seesaw.IndexTypes`, fichier `src/New/Seesaw/IndexTypes.lean`, lignes 164–165.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (Real.log ↑D.N) (D.logX / 2 + Real.log D.logB + if u = true then 32 else 0)
```
Commentaire de documentation :
```
(aucun)
```

3. énoncé cite : Data.m

**`Data.le_m`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 137–137.

`#check` (coupé à trente lignes) :
```lean
Data.le_m {P : Parameters} (D : Data P) : 10000 ≤ D.m
```
Commentaire de documentation :
```
(aucun)
```

#### exists_isFitFamily

338 appuis directs écrits à la main, 17 gardés (ordre : `Name.lt`).

<details><summary>Les 338 appuis directs (noms seulement)</summary>

```
AbsGal,
 Attached,
 AutChar,
 AuxPair,
 CMType,
 ClosurePlace,
 Data,
 DenominatorLe,
 EmbeddedNumberField,
 FinPlace,
 FrobeniusDatum,
 GalRep,
 Gf,
 HasJumpsAt,
 HasRow,
 IsApt,
 IsAuxTwist,
 IsAuxiliary,
 IsEigenform,
 IsFiniteTypeAt,
 IsFromU1,
 IsGoodAt,
 IsLabelledColumn,
 IsNewPlaces,
 IsPlaceOver,
 IsRow,
 IsTameExponent,
 LevelPlaces,
 PadicIntegerRing,
 PadicIso,
 Parameters,
 PolyKillsAt,
 PrimePadicIso,
 QuadField,
 QuotSpan,
 ResField,
 RowBlockIndex,
 SelmerLengthLe,
 SmoothForm,
 Space,
 SubmoduleElem,
 ThePrime,
 U,
 WeylIndex,
 abs_discr_eq_rootDiscr_pow,
 algFormRep,
 auxLevel,
 badPlaces,
 charsTrivialOnRat,
 classNumber_le,
 cmSign,
 cmSign_star,
 conjGal,
 coprime_q_of_isAuxiliary,
 crudeUnit,
 cycInv,
 denominatorLe_rowBudget,
 ellVal,
 exists_hasRow_auxPair,
 exists_length_shaOdd_le,
 exists_mFoldTwist_selmerLengthLe,
 exists_row_for_all_twists,
 faithfulChar,
 finrank_eq_two_mul_card_infinitePlace,
 inertiaGroup,
 instEmbeddedNumberFieldOfNumberFieldOfAlgebraΩ,
 instFactPrimeValNat_lib,
 instFieldResField,
 instFieldΩ,
 instFiniteResField,
 instFintypeRowBlockIndex,
 instGroupGf,
 instInvolutiveStarFinPlace,
 instIsTopologicalGroupGf,
 instMulOneClassSubtypeMemSubgroup_lib,
 instNeBotFrobeniusDatumMostFrobeniiAt,
 instStarRingRingOfIntegers_lib,
 instStarRing𝔸f,
 instTopologicalSpaceGf,
 instUnramCMFieldE,
 intQpBar,
 isApt_auxPair,
 isApt_rank_one,
 isFiniteTypeAt_char,
 isGoodAt_iff,
 lambdaLoss,
 levelOf,
 levelSpace,
 loss,
 mem_levelSpace,
 mostFrobeniiAt,
 normalisedRep,
 numInfPlaces,
 one_classical,
 placesAboveG,
 placesDividing,
 rowBudget,
 shaOdd,
 stdSpace,
 towerDeg,
 trivialLift_mem_range_tupleProj_rank_one,
 tupleIdem,
 tupleProj,
 typeKernel,
 Ω,
 𝔸,
 𝔸f,
 AutChar.HasWeight,
 AuxPair.FormV,
 AuxPair.Lifts,
 AuxPair.auxLevelChar,
 AuxPair.detExp,
 AuxPair.formAction,
 AuxPair.groupAlgAction,
 AuxPair.incl,
 AuxPair.mk,
 AuxPair.rankDiff,
 AuxPair.toLevelPlaces,
 AuxPair.weight,
 AuxPair.κ,
 AuxPair.μ,
 CMType.toIsCMField,
 CMType.toNumberField,
 CMType.toPlaceEmbedding,
 DVR.toIsDiscreteValuationRing,
 DVR.toIsDomain,
 Data.B₀,
 Data.ChosenPlace,
 Data.E,
 Data.InitIndex,
 Data.IsChosen,
 Data.IsFitFamily,
 Data.LiftIndex,
 Data.MFoldTwist,
 Data.N,
 Data.N₁,
 Data.Pair,
 Data.RankOneIndex,
 Data.RowIndex,
 Data.TameChar,
 Data.Twist,
 Data.a,
 Data.algebraMap_mem_cycloField,
 Data.auxLift,
 Data.auxPair,
 Data.basisNumber,
 Data.budget,
 Data.b₁,
 Data.b₂,
 Data.c_ge,
 Data.chosen,
 Data.chosenGroupOrder,
 Data.cycloConductor,
 Data.eigenPart,
 Data.e₀,
 Data.f,
 Data.finite_eigenPart,
 Data.finite_pair,
 Data.g,
 Data.gProd,
 Data.goodForms,
 Data.goodForms_inf_eigenPart_eq_bot,
 Data.goodLift,
 Data.goodTupleFamilies,
 Data.h,
 Data.hasGap_paramW,
 Data.hasLogBound_add,
 Data.hasLogBound_f,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.hasLogBound_rootDisc,
 Data.hasRigidLabels_spaceW,
 Data.hasWeight_liftChar,
 Data.hundred_mul_m_le_k,
 Data.h₂,
 Data.instCharZeroE,
 Data.instFiniteComplexSubmoduleElemFormERowIndexTypeKernelParamWPrincipalForms,
 Data.instFintypeChosenPlace,
 Data.instFintypeRowIndex,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealB₁HAddLogBIteEqBoolTrueOfNatNeg,
 Data.instHasLogBoundCastRealGProdHMulIteEqBoolTrueOfNatLogB,
 Data.instHasLogBoundCastRealHAddNat,
 Data.instHasLogBoundCastRealHMulNat,
 Data.instHasLogBoundCastRealHPowNat,
 Data.instHasLogBoundCastRealH₂HAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealTHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundLogBLog,
 Data.instHasLogBoundNominalWeightHAddRealLogBIteEqBoolTrueOfNatNegLogX₁,
 Data.instHasLogBoundOfNatReal,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instHasLogLowerCastRealWOfNominalWeight,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.instHasLogUpperAbsReal,
 Data.instHasLogUpperInvRealNegOfHasLogLower,
 Data.instHasLogUpperLogCastRealChosenGroupOrderHMulOfNatLogX,
 Data.instHasLogUpperLogCastRealFactorialOfHMul,
 Data.instHasLogUpperLogHAddRealMaxOfNatLogBHSubNegHMul,
 Data.instHasLogUpperLogHMulRealOfHAddAbs,
 Data.instHasLogUpperLogHPowRealNatOfHMulCast,
 Data.instIsCMFieldE,
 Data.instNumberFieldE,
 Data.instOneTwist,
 Data.isConjApart_chosen,
 Data.k,
 Data.k_add_t_add_one_le_h₂,
 Data.k_even,
 Data.k_le_r,
 Data.le_of_hasLogBound,
 Data.levelNorm_mem_and_notMem_of_mem_Q,
 Data.levelPlaces,
 Data.liftChar,
 Data.liftTamePart,
 Data.lifts_auxLift,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.m,
 Data.m_eq_two_mul_varrho_add_two,
 Data.n,
 Data.nat_le_of_hasLogBound,
 Data.nat_lt_of_hasLogBound,
 Data.omega_eq_one_of_not_isChosen,
 Data.paramW,
 Data.piG,
 Data.piGBar,
 Data.principalForms,
 Data.r,
 Data.r_add,
 Data.range_chosen,
 Data.range_goodLift_le,
 Data.range_tupleIdem_le,
 Data.rowParameter,
 Data.s,
 Data.scale,
 Data.shape,
 Data.signsW,
 Data.spaceW,
 Data.t,
 Data.t_odd,
 Data.thick,
 Data.twist_one_spec,
 Data.w,
 Data.x,
 Data.Φ,
 Data.μ₀,
 Data.ω,
 Data.ϱ,
 EmbeddedNumberField.toAlgebra,
 EmbeddedNumberField.toNumberField,
 FinPlace.q,
 FrobeniusDatum.w,
 HeightLe.of_le,
 IsColumn.mk,
 IsConjApart.injective,
 IsConjApart.mk,
 IsConjApart.star_ne,
 IsConjSelfDual.mk,
 IsLabelledColumn.mk,
 IsRowType.mk,
 LValueData.auxPair,
 LValueData.auxPair_lifts_trivialLift,
 LValueData.jetDeg,
 LValueData.trivialLift,
 LevelPlaces.ChosenGL,
 LevelPlaces.ChosenIndex,
 LevelPlaces.TwistIndex,
 LevelPlaces.chosenPlace,
 LevelPlaces.fintypeChosen,
 LevelPlaces.instAddCommGroupLevelForm,
 LevelPlaces.instInnerProductSpaceComplexLevelForm,
 LevelPlaces.instModuleComplexLevelForm,
 LevelPlaces.instNormedAddCommGroupLevelForm,
 LevelPlaces.mk,
 LevelPlaces.placeAt,
 LevelPlaces.places,
 LevelPlaces.twistPlace,
 PadicIntegerRing.toAlgebra,
 PadicIntegerRing.toDVR,
 PadicIso.mk,
 PadicIso.ιℓ,
 Parameters.E,
 Parameters.K,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instAlgebraSubtypeComplexMemIntermediateFieldRatKE,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instHeegD,
 Parameters.instIsTotallyComplexE,
 Parameters.instNeZeroNatN₀,
 Parameters.instNeZeroNatTowerDeg,
 Parameters.instWeilDataE,
 Parameters.Φ,
 QuadField.instFactEqNatHModOfNatOfPrimeSevenModEight,
 QuadField.instNeZeroNat,
 Shape.MiddleIndex,
 Shape.κ,
 Shape.ϱ,
 Space.Form,
 Space.J,
 Space.embFin,
 Space.formRep,
 Space.instAddCommGroupForm,
 Space.instModuleComplexForm,
 Space.weightRep,
 ThePrime.mk,
 ThePrime.toFact,
 UnramCMField.toEmbeddedNumberField,
 UnramCMField.toIsCMField,
 levelOf.reduction,
 Data.IsFitFamily.mk,
 Data.MFoldTwist.powTwist,
 Data.Pair.HasLiftRank,
 Data.Pair.IsRamified,
 Data.Pair.IsRankOne,
 Data.Pair.c,
 Data.Pair.lValueData,
 Data.Pair.ratio,
 Data.Pair.z,
 Data.Pair.ν,
 Data.Pair.ψ,
 Data.TameChar.Q,
 Data.TameChar.invAvatar,
 Data.TameChar.levelNorm,
 Data.TameChar.one,
 Data.TameChar.star_notMem,
 Data.TameChar.toAutChar,
 Data.TameChar.ψ,
 Data.TameChar.ψ_eq_one,
 Data.Twist.toTameChar
```
</details>

1. énoncé cite : Data.N

**`coprime_q_of_isAuxiliary`** — sorte `thm`, module `New.Selmer.ValueFamilies`, fichier `src/New/Selmer/ValueFamilies.lean`, lignes 82–85.

`#check` (coupé à trente lignes) :
```lean
coprime_q_of_isAuxiliary {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] {I : Finset (FinPlace D.E)}
  (c : IsAuxiliary (badPlaces D ℓ) I) : ℓ.Coprime (∏ w ∈ I, w.q) ∧ (D.gProd * D.N).Coprime (∏ w ∈ I, w.q)
```
Commentaire de documentation :
```
(aucun)
```

2. énoncé cite : Data.m, Data.LiftIndex

**`exists_hasRow_auxPair`** — sorte `thm`, module `New.Selmer.RowsExist`, fichier `src/New/Selmer/RowsExist.lean`, lignes 57–89.

`#check` (coupé à trente lignes) :
```lean
exists_hasRow_auxPair {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] (ι : PadicIso ℓ) {p : FinPlace D.E × ℕ → ℂ}
  (H : D.goodForms (D.spaceW D.m) ⊓ D.eigenPart (D.spaceW D.m) p ≠ ⊥) (j : ↑D.LiftIndex) :
  ∃ T, HasRow (D.auxPair Data.TameChar.one ↑j) (fun x1 x2 => p (x1, x2)) T
```
Commentaire de documentation :
```
If the system p of Hecke eigenvalues occurs in a nonzero good form on W_m, then for 1 ≤ j ≤ m
some T is a row for the untwisted j-th auxiliary pair and p, serving all twists (`HasRow`).

Galois representations of theta lifts: irreducible block plus string. 
```

3. énoncé cite : Data.LiftIndex

**`exists_mFoldTwist_selmerLengthLe`** — sorte `thm`, module `New.Selmer.TwistForRows`, fichier `src/New/Selmer/TwistForRows.lean`, lignes 8–59.

`#check` (coupé à trente lignes) :
```lean
exists_mFoldTwist_selmerLengthLe {P : Parameters} (D : Data P) (ℓ : ℕ) [ThePrime ℓ] (ι : PadicIso ℓ) {I : Type}
  [Finite I] {r : I → Type} [(i : I) → Fintype (r i)] {R : (i : I) → Gal(Ω/D.E) →* GL (r i) (PadicAlgCl ℓ)}
  (h : ∀ (i : I), ∃ t J, IsRow D t J (R i)) (M : ℕ) :
  ∃ τ,
    ∀ (n : ↑D.LiftIndex),
      have ϑ := τ.powTwist n;
      IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar ↑(crudeUnit ℓ D) ∧
        (∀ (i : I), ∃ γ y, SelmerLengthLe ϑ.invAvatar (R i) (↑ϑ.Q) M γ y) ∧
          ∀ (p : D.Pair) (s : ℤˣ),
            p.IsRamified → ‖ιℓ (p.ratio ϑ.toTameChar s)⁻¹‖ ≤ Real.exp (9 * ↑(crudeUnit ℓ D) * Real.log ↑ℓ)
```
Commentaire de documentation :
```
For finitely many rows R_i and M, some m-fold twist has, for its first m powers ϑ, ψ the avatar
of ϑ⁻¹: Q auxiliary, ψ anticyclotomic, Σ v(ψ(γ) − 1) ≤ cr_ℓ over tame generators γ at Q,
Selmer length of ψR_i mod ℓ^M ≤ (10f·rank + 1)cr_ℓ, v(ιρ_p(ϑ^{±1})) ≤ 9cr_ℓ for ramified p.
Here cr_ℓ = `crudeUnit` and ρ_p = `Data.Pair.ratio` p.

One anticyclotomic twist makes all Selmer groups short. 
```

4. énoncé cite : Data.LiftIndex

**`isApt_auxPair`** — sorte `thm`, module `New.Selmer.HeckeStableSubspaces`, fichier `src/New/Selmer/HeckeStableSubspaces.lean`, lignes 20–30.

`#check` (coupé à trente lignes) :
```lean
isApt_auxPair {P : Parameters} (D' : Data P) (ϑ' : D'.Twist) (j : ↑D'.LiftIndex)
  {c : (x : (i : Fin 2) × D'.ChosenPlace i) → Polynomial (ResField (D'.chosen ⟨x.fst, x.snd⟩))}
  (h : c ∈ D'.goodTupleFamilies) : IsApt (D'.auxPair ϑ'.toTameChar ↑j) c ϑ'
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m every good family of labels is apt (`IsApt`) for the j-th auxiliary pair of a
twist. 
```

5. énoncé cite : Data.m, Data.LiftIndex

**`isApt_rank_one`** — sorte `thm`, module `New.Selmer.HeckeStableSubspaces`, fichier `src/New/Selmer/HeckeStableSubspaces.lean`, lignes 32–38.

`#check` (coupé à trente lignes) :
```lean
isApt_rank_one {P : Parameters} {D : Data P} (ϑ : D.Twist) {p : D.Pair} {j : ℕ} (H : p.IsRankOne j) :
  IsApt (Data.Pair.lValueData ⋯ ϑ.toTameChar).auxPair (fun x => Polynomial.X - 1) ϑ
```
Commentaire de documentation :
```
For a pair p = (ν, z) of rank one and a twist ϑ, the auxiliary pair of the lift of νϑ from
U(1) to U(2z), with every label equal to X − 1, is apt for ϑ (`IsApt`). 
```

6. énoncé cite : Data.m, Data.LiftIndex

**`trivialLift_mem_range_tupleProj_rank_one`** — sorte `thm`, module `New.Selmer.HeckeStableSubspaces`, fichier `src/New/Selmer/HeckeStableSubspaces.lean`, lignes 40–54.

`#check` (coupé à trente lignes) :
```lean
trivialLift_mem_range_tupleProj_rank_one {P : Parameters} {D : Data P} (ϑ : D.Twist) {p : D.Pair} {j : ℕ}
  (H : p.IsRankOne j) :
  (Data.Pair.lValueData ⋯ ϑ.toTameChar).trivialLift ∈
    LinearMap.range (tupleProj (Data.Pair.lValueData ⋯ ϑ.toTameChar).auxPair fun x => Polynomial.X - 1)
```
Commentaire de documentation :
```
For a pair p = (ν, z) satisfying `Data.Pair.IsRankOne` with z ≥ 2 and a twist ϑ, the lift Ξ_p
from U(1) to U(2z) lies in the image of the idempotent with all labels X − 1. 
```

7. énoncé cite : Data.LiftIndex

**`Data.hasRigidLabels_spaceW`** — sorte `thm`, module `New.Trace.LabelRigidity`, fichier `src/New/Trace/LabelRigidity.lean`, lignes 32–38.

`#check` (coupé à trente lignes) :
```lean
Data.hasRigidLabels_spaceW {P : Parameters} (D : Data P) (j : ↑D.LiftIndex) : D.HasRigidLabels (D.spaceW ↑j)
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m, the space W_j satisfies `Data.HasRigidLabels`: at each chosen place over g, at
most one primitive label of degree r occurs in each p-part of the forms on W_j. 
```

8. énoncé cite : Data.m

**`Data.hundred_mul_m_le_k`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 195–195.

`#check` (coupé à trente lignes) :
```lean
Data.hundred_mul_m_le_k {P : Parameters} (D : Data P) : 100 * D.m ≤ D.k
```
Commentaire de documentation :
```
(aucun)
```

9. énoncé cite : Data.m

**`Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 131–131.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Commentaire de documentation :
```
(aucun)
```

10. énoncé cite : Data.N

**`Data.levelNorm_mem_and_notMem_of_mem_Q`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 34–36.

`#check` (coupé à trente lignes) :
```lean
Data.levelNorm_mem_and_notMem_of_mem_Q {P : Parameters} (D : Data P) (ϑ : D.TameChar) {w : FinPlace D.E} :
  w ∈ ϑ.Q ∨ star w ∈ ϑ.Q → ↑ϑ.levelNorm ∈ w.asIdeal ∧ D.piGBar ∉ w.asIdeal ∧ ↑D.N ∉ w.asIdeal
```
Commentaire de documentation :
```
(aucun)
```

11. énoncé cite : Data.LiftIndex

**`Data.lifts_auxLift`** — sorte `thm`, module `New.Exchange.CharacterLiftNorm`, fichier `src/New/Exchange/CharacterLiftNorm.lean`, lignes 134–143.

`#check` (coupé à trente lignes) :
```lean
Data.lifts_auxLift {P : Parameters} (D : Data P) (ϑ : D.TameChar) {j : ↑D.LiftIndex} {p : FinPlace D.E × ℕ → ℂ}
  {y : SubmoduleElem (D.principalForms (D.spaceW ↑j))} (hy : y ∈ D.eigenPart (D.spaceW ↑j) p) :
  (D.auxPair ϑ ↑j).Lifts ((D.auxLift ϑ ↑j) y) fun x1 x2 => p (x1, x2)
```
Commentaire de documentation :
```
Let 1 ≤ j ≤ m, w split, w, w̄ off the chosen places above g and Q, y on W_j of eigensystem
p, with Hecke polynomial P at w. Then θ_j^*y is spherical at w, eigenvalue ∏_{l<n−r}(1 −
q^{l+r/2}χ_W(w)X)·P(q^{(n−r)/2}χ_Wχ_V⁻¹(w)X); r, n ranks of W_j, V_j. 
```

12. énoncé cite : Data.m, Data.ϱ

**`Data.m_eq_two_mul_varrho_add_two`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 25–27.

`#check` (coupé à trente lignes) :
```lean
Data.m_eq_two_mul_varrho_add_two {P : Parameters} (D : Data P) : D.m = 2 * D.ϱ + 2
```
Commentaire de documentation :
```
The number of lifts satisfies m = 2ϱ + 2, where ϱ = `Data.ϱ` is ⌊m/2⌋ − 1 truncated at
zero; so m is even and at least 2. 
```

13. énoncé cite : Data.m

**`Data.r_add`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 139–139.

`#check` (coupé à trente lignes) :
```lean
Data.r_add {P : Parameters} (D : Data P) : D.r + 1 = D.k + D.m
```
Commentaire de documentation :
```
(aucun)
```

14. énoncé cite : Data.LiftIndex

**`Data.range_goodLift_le`** — sorte `thm`, module `New.Rows.RowVolume`, fichier `src/New/Rows/RowVolume.lean`, lignes 72–82.

`#check` (coupé à trente lignes) :
```lean
Data.range_goodLift_le {P : Parameters} (D : Data P) {ϑ : D.TameChar} {j : ↑D.LiftIndex}
  {N : Submodule ℂ (D.auxPair ϑ ↑j).FormV}
  (h :
    ∀ (p : FinPlace D.E × ℕ → ℂ),
      ∀ y ∈ D.goodForms (D.spaceW ↑j) ⊓ D.eigenPart (D.spaceW ↑j) p,
        ∀ c ∈ D.goodTupleFamilies,
          (D.auxLift ϑ ↑j) y ∈ LinearMap.range ((D.auxPair ϑ ↑j).groupAlgAction (tupleIdem D.RowIndex c)) →
            (D.auxLift ϑ ↑j) y ∈ N) :
  (D.goodLift ϑ ↑j).range ≤ N
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m, a subspace N that contains θ_{j,ϑ}^* y for every good form y on U(W_j) with a
Hecke eigensystem whose lift lies in the image of the idempotent of one good tuple contains all
lifts of good forms (the range of `Data.goodLift`). 
```

15. énoncé cite : Data.m

**`IsRowType.mk`** — sorte `ctor`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 64–64.

`#check` (coupé à trente lignes) :
```lean
IsRowType.mk {P : Parameters} {D : Data P} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} (rank_mem : r ∈ Set.Icc 1 D.r)
  (t_le : t ≤ D.t)
  (low_or_high :
    ∃ j ≤ D.m,
      ∀ (σ : D.E →+* ℂ),
        ∀ u ∈ J σ,
          D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨
            |↑(cmSign σ) * u + ↑(D.w j (NumberField.InfinitePlace.mk σ))| ≤ ↑D.t)
  (card_low_le : ∀ (σ : D.E →+* ℂ), Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ r * D.m)
  (card_neg_le :
    ∀ (σ : D.E →+* ℂ), Multiset.countP (fun x => x < 0) (J σ) + Multiset.countP (fun x => x < 0) (J (star σ)) ≤ r) :
  IsRowType D r t J
```
Commentaire de documentation :
```
(aucun)
```

16. énoncé cite : Data.m, Data.LiftIndex, Data.B₀

**`Data.IsFitFamily.mk`** — sorte `ctor`, module `New.Selmer.FitTwists`, fichier `src/New/Selmer/FitTwists.lean`, lignes 256–256.

`#check` (coupé à trente lignes) :
```lean
Data.IsFitFamily.mk {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist}
  (coprime : ∀ (ι : PrimePadicIso), (↑ι.fst).Coprime (θ ι).levelNorm)
  (denominator_le :
    ∀ (j : ↑D.LiftIndex),
      ∃ γ,
        (∀ (T : Finset ℕ), (∀ l ∈ T, Nat.Prime l) → T.sum γ ≤ D.B₀) ∧
          ∀ (ι : PrimePadicIso),
            DenominatorLe ι.snd (D.auxPair ((θ ι).powTwist j).toTameChar ↑j) D.e₀
                (D.goodLift ((θ ι).powTwist j).toTameChar ↑j).range (γ ↑ι.fst) ∧
              ∀ (p : D.Pair) (H : p.IsRankOne ↑j),
                DenominatorLe ι.snd (Data.Pair.lValueData ⋯ ((θ ι).powTwist j).toTameChar).auxPair
                  (tupleIdem Unit fun x => Polynomial.X - 1)
                  (ℂ ∙ (Data.Pair.lValueData ⋯ ((θ ι).powTwist j).toTameChar).trivialLift) (γ ↑ι.fst))
  (height_le :
    ∀ (j : ↑D.LiftIndex) (p : D.Pair) (s : ℤˣ),
      p.IsRamified → HeightLe (D.x ^ 999) fun ι => (p.ratio ((θ ι).powTwist j).toTameChar s)⁻¹) :
  D.IsFitFamily θ
```
Commentaire de documentation :
```
(aucun)
```

17. énoncé cite : Data.LiftIndex

**`Data.MFoldTwist.powTwist`** — sorte `def`, module `New.Exchange.LValueRatio`, fichier `src/New/Exchange/LValueRatio.lean`, lignes 38–40.

`#check` (coupé à trente lignes) :
```lean
Data.MFoldTwist.powTwist {P : Parameters} {D : Data P} (ϑ : D.MFoldTwist) (n : ↑D.LiftIndex) : D.Twist
```
Commentaire de documentation :
```
For an m-fold twist ϑ and 1 ≤ n ≤ m, the power ϑⁿ as a twist. 
```

#### Data.heightLe_inv_ratio

293 appuis directs écrits à la main, 15 gardés (ordre : `Name.lt`).

<details><summary>Les 293 appuis directs (noms seulement)</summary>

```
AutChar,
 CMType,
 Data,
 DenominatorLe,
 FinPlace,
 G,
 GInf,
 Gf,
 HasFiniteType,
 HeightLe,
 LValueData,
 Modulus,
 PadicPlace,
 Parameters,
 PrimePadicIso,
 ResField,
 Space,
 StdClasses,
 SubmoduleElem,
 U,
 USign,
 WeilData,
 auxLevel,
 charsTrivialOnRat,
 chosenIndexEmb,
 classAut,
 classSum,
 classSum_mul,
 complexToCp,
 detFin,
 exists_twisted_classSum_ge,
 fockSpace,
 homSigns,
 instFactPrimeValNat_lib,
 instFieldResField,
 instFiniteResField,
 instFintypeStdClasses,
 instGroupGf,
 instIsAICLocal,
 instIsLevelLevelOf,
 instIsMulCommutativeGfUnit,
 instMulOneClassSubtypeMemSubgroup_lib,
 instNormedAddCommGroup𝒮,
 instNormedSpaceComplex𝒮,
 instSecondCountableTopologyComplex_lib,
 instSecondCountableTopologyForallComplexOfFintype_lib,
 instStarRing𝔸f,
 instTopologicalSpaceGf,
 isVacuum_realVac,
 levelOf,
 map_classSum,
 modDatum,
 modDatum_vacVector,
 modKernel,
 mul_classSum,
 pairChar,
 pairChar_apply,
 pairWeil,
 polyVector,
 rankTwist,
 realHeis,
 realMeasure,
 realSigns,
 realVac,
 stdClassSum,
 stdRatPoints,
 stdSpace,
 tupleIdem,
 typeKernel,
 vacVector,
 vecToMat,
 𝒮,
 𝔸,
 𝔸f,
 AutChar.HasWeight,
 AutChar.finite_tameChars,
 AutChar.tameChars,
 AuxPair.FormV,
 AuxPair.IsTestForm,
 AuxPair.auxLevelChar,
 AuxPair.b,
 AuxPair.detExp,
 AuxPair.incl,
 AuxPair.signs,
 AuxPair.toLevelPlaces,
 AuxPair.θ,
 AuxPair.κ,
 AuxPair.μ,
 CMType.toIsCMField,
 CMType.toNumberField,
 Data.B₀,
 Data.ChosenPlace,
 Data.E,
 Data.IsChosen,
 Data.IsFitFamily,
 Data.LiftIndex,
 Data.MFoldTwist,
 Data.Pair,
 Data.RankOneIndex,
 Data.RowIndex,
 Data.TameChar,
 Data.Twist,
 Data.a,
 Data.auxPair,
 Data.b,
 Data.budget,
 Data.b₁,
 Data.b₂,
 Data.c_ge,
 Data.chi_hasWeight,
 Data.chosen,
 Data.chosenGroupOrder,
 Data.chosenLevel,
 Data.classAut_eq_bot_of_le_chosenLevel,
 Data.depth_indicator_jet,
 Data.dirCost,
 Data.exists_factorisation_le,
 Data.exists_isFlat,
 Data.exists_test_form_inner_kernelForm,
 Data.e₀,
 Data.f,
 Data.finite_isChosen,
 Data.forcedPart,
 Data.g,
 Data.gProd,
 Data.goodForms,
 Data.goodLift,
 Data.h,
 Data.hasLogBound_add,
 Data.hasLogBound_f,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.heightLe_norm_trivialLift_sq,
 Data.hundred_mul_m_le_k,
 Data.h₂,
 Data.ideal_untwistedModulus_eq_span,
 Data.instFintypeChosenPlace,
 Data.instFintypeRowIndex,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealHMulNat,
 Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundLogBLog,
 Data.instHasLogBoundNominalWeightHAddRealLogBIteEqBoolTrueOfNatNegLogX₁,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.instHasLogUpperInvRealNegOfHasLogLower,
 Data.instIsCMFieldE,
 Data.instNeZeroNatChosenGroupOrder,
 Data.instNeZeroNatGProd,
 Data.instNumberFieldE,
 Data.jetSize,
 Data.k,
 Data.k_add_t_add_one_le_h₂,
 Data.le_m,
 Data.le_of_hasLogBound,
 Data.levelPlaces,
 Data.localAsk,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.lt_of_hasLogBound,
 Data.m,
 Data.m_eq_two_mul_varrho_add_two,
 Data.n,
 Data.nat_le_of_hasLogBound,
 Data.nominalWeight,
 Data.nominalWeight_le_w_sub,
 Data.omega_eq_one_of_not_isChosen,
 Data.omega_zpow_ne_one,
 Data.paramW,
 Data.piG,
 Data.piGBar,
 Data.primeSum,
 Data.primeSum_eq_sum_localAsk,
 Data.principalForms,
 Data.r,
 Data.r_add,
 Data.r_add_six_le_t,
 Data.r_odd,
 Data.s,
 Data.scale,
 Data.signsW,
 Data.spaceW,
 Data.t,
 Data.thick,
 Data.twist_one_spec,
 Data.w,
 Data.w_le_nominalWeight_add,
 Data.x,
 Data.x₁,
 Data.Φ,
 Data.χ,
 Data.ω,
 Data.ϱ,
 Data.𝔪,
 DenominatorLe.rank_one_bound,
 FinPlace.q,
 G.det,
 G.onHom,
 HeightLe.mono,
 HeightLe.mul,
 HeightLe.pow,
 Heisenberg.instAddCommGroupModel,
 Heisenberg.instModuleComplexModel,
 Heisenberg.instNormedAddCommGroupModel,
 IsAICLocal.toIsLocalRing,
 LValueData.auxPair,
 LValueData.chosenLevel,
 LValueData.inner_trivialLift,
 LValueData.jetDeg,
 LValueData.kernelForm,
 LValueData.one_lt_card,
 LValueData.theta_eq_inner_kernelForm,
 LValueData.toLevelPlaces,
 LValueData.trivialLift,
 LevelPlaces.ChosenIndex,
 LevelPlaces.LevelForm,
 LevelPlaces.chosenPlace,
 LevelPlaces.fintypeChosen,
 LevelPlaces.instAddCommGroupLevelForm,
 LevelPlaces.instInnerProductSpaceComplexLevelForm,
 LevelPlaces.instModuleComplexLevelForm,
 LevelPlaces.instNormedAddCommGroupLevelForm,
 LevelPlaces.levelModulus,
 Modulus.ResRing,
 Modulus.ideal,
 Modulus.liftFn,
 Modulus.places,
 PadicPlace.mk,
 PadicPlace.ιₚ,
 Parameters.E,
 Parameters.K,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instHeegD,
 Parameters.instWeilDataE,
 Parameters.jetScale,
 Parameters.kappa₀_ne_zero,
 Parameters.vacuumScale,
 Parameters.Φ,
 QuadField.instFactEqNatHModOfNatOfPrimeSevenModEight,
 QuadField.instNeZeroNat,
 Space.Form,
 Space.J,
 Space.embFin,
 Space.hasFiniteType_of_isLevel,
 Space.hom,
 Space.instAddCommGroupForm,
 Space.instFunLike𝒮Forall𝔸Complex,
 Space.instModuleComplexForm,
 Space.integrated,
 Space.jetSeries,
 Space.jetSeries_apply,
 Space.name,
 Space.vacElem,
 Space.Γf,
 Space.θ,
 Space.ω,
 Data.IsFitFamily.coprime,
 Data.IsFitFamily.denominator_le,
 Data.IsFitFamily.height_le,
 Data.MFoldTwist.powTwist,
 Data.Pair.HasLiftRank,
 Data.Pair.IsFlat,
 Data.Pair.IsRamified,
 Data.Pair.IsRankOne,
 Data.Pair.c,
 Data.Pair.denomBound,
 Data.Pair.intAlgPart,
 Data.Pair.intAlgPart_ne_zero,
 Data.Pair.lValueData,
 Data.Pair.norm_conj_intAlgPart_le,
 Data.Pair.ratio,
 Data.Pair.ratio_eq_intAlgPart_div,
 Data.Pair.ratio_ne_zero_and_real,
 Data.Pair.trivialLift,
 Data.Pair.trivialLift_ne_zero,
 Data.Pair.z,
 Data.Pair.ν,
 Data.Pair.ψ,
 Data.TameChar.Q,
 Data.TameChar.levelNorm,
 Data.TameChar.one,
 Data.TameChar.toAutChar,
 Data.Twist.toTameChar,
 Heisenberg.IsVacuum.Model
```
</details>

1. énoncé cite : Data.m, Data.n

**`Data.classAut_eq_bot_of_le_chosenLevel`** — sorte `thm`, module `New.Data.ChosenPlaceLevels`, fichier `src/New/Data/ChosenPlaceLevels.lean`, lignes 65–70.

`#check` (coupé à trente lignes) :
```lean
Data.classAut_eq_bot_of_le_chosenLevel {P : Parameters} {D : Data P} {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (hK : K ≤ Data.chosenLevel) (h : Fintype.card n ≤ 2 * D.n D.m) (g : Gf D.E n) : classAut stdRatPoints K g = ⊥
```
Commentaire de documentation :
```
If n has at most 2𝗇_m elements, every subgroup K of the level `Data.chosenLevel` is a free level
for I_n: the stabiliser of each point gK in the rational unitary group is trivial. 
```

2. énoncé cite : Data.m

**`Data.depth_indicator_jet`** — sorte `thm`, module `New.Rows.GluedFormTheta`, fichier `src/New/Rows/GluedFormTheta.lean`, lignes 27–143.

`#check` (coupé à trente lignes) :
```lean
Data.depth_indicator_jet {P : Parameters} (D : Data P) (m : D.Φ → ℕ)
  (hm : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(m σ) ∧ ↑(m σ) ≤ D.nominalWeight σ + D.x ^ 42) :
  ∃ t,
    t ≠ 0 ∧
      (∀ (σ : ℂ ≃+* ℂ), ‖σ t‖ ≤ Real.exp (↑D.f * ↑D.m / ↑D.k * D.b)) ∧
        ∀ (𝔪 : Modulus D.E),
          𝔪.ideal = Ideal.span {D.piGBar} →
            ∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p],
              ∃ α x₀,
                (∀ (σ : D.Φ), ∑ i, α (σ, i, ()) = m σ) ∧
                  ↑p ^ (-D.forcedPart p) ≤
                    ‖ιₚ
                        (P.vacuumScale D.s ^ 12 / t * ↑(∏ σ, (m σ).factorial) *
                          (MvPowerSeries.coeff α)
                            ((((stdSpace D.E Unit).hom (stdSpace D.E (Fin 12))).jetSeries
                                ((starRingEnd ℂ) ↑↑D.piG * P.jetScale D.s))
                              (modDatum (stdSpace D.E Unit) (stdSpace D.E (Fin 12)) 𝔪 (Pi.single x₀ 1) vacVector)))‖
```
Commentaire de documentation :
```
Let w(σ) ≤ m_σ ≤ w(σ) + x^42. Some t ≠ 0, with conjugates at most exp(fmb/k), works for all
moduli (ϖ) and ι: ℂ → ℂ_p: some indicator datum on Hom(I_1, I_12) has a scaled Taylor coefficient a
of degrees m_σ with |ι(κ₀^12·∏m_σ!·a/t)| ≥ p^{−F(p)}. Here w = `Data.nominalWeight`, F =
`Data.forcedPart`, κ₀ = `Parameters.vacuumScale`, ϖ = `Data.piGBar`; x, f, m, b, k are the data's.

Some jet is no more divisible than predicted. 
```

3. énoncé cite : Data.m, Data.LiftIndex

**`Data.exists_test_form_inner_kernelForm`** — sorte `thm`, module `New.Rows.HeckeValueHeight`, fichier `src/New/Rows/HeckeValueHeight.lean`, lignes 84–146.

`#check` (coupé à trente lignes) :
```lean
Data.exists_test_form_inner_kernelForm {P : Parameters} {D : Data P} {l : ℕ} [Fact (Nat.Prime l)] {q p q₂ q₃ : D.Pair}
  (H : q.IsFlat (Fin (2 * p.z - 20))) (H₂ : q₂.IsFlat (Fin 4)) (H₃ : q₃.IsFlat (Fin 4)) {j : ℕ}
  {α : NumberField.InfinitePlace D.E × Fin 12 × Unit →₀ ℕ} {b : AutChar D.E} [PadicPlace l] (hE : p.IsRankOne j)
  (ϑ : D.Twist) (hl : l.Coprime ϑ.levelNorm)
  (x₀ : Matrix (Fin 12) Unit ((Data.Pair.lValueData ⋯ ϑ.toTameChar).levelModulus 1 false).ResRing) :
  let X := Data.Pair.lValueData ⋯ ϑ.toTameChar;
  have u := Data.TameChar.one;
  (∀ (τ : NumberField.InfinitePlace D.E), ∑ i, α (τ, i, ()) = X.jetDeg τ) →
    b * ((Data.Pair.lValueData ⋯ ϑ.toTameChar).auxPair.b * (Data.Pair.lValueData ⋯ u).auxPair.b) *
          (Data.Pair.lValueData ⋯ u).auxPair.b =
        X.auxPair.b →
      ∃ Ξ,
        (∀ (g : Gf D.E Unit),
            inner ℂ Ξ (X.kernelForm g) * (stdClassSum X.chosenLevel 1 ^ 3 * P.vacuumScale D.s ^ (2 * p.z - 20 + 8)) =
              (↑(∏ τ, (X.jetDeg τ).factorial) / α.prod fun x k => ↑k.factorial) * Data.Pair.intAlgPart ⋯ u *
                    Data.Pair.intAlgPart ⋯ u *
                  Data.Pair.intAlgPart ⋯ ϑ.toTameChar *
                modKernel (stdSpace D.E Unit) (stdSpace D.E (Fin 12)) 1 b (X.levelModulus 1 false) (Pi.single x₀ 1)
                  ((MvPolynomial.monomial α) 1) (1, g) (1, 1)) ∧
          X.auxPair.IsTestForm l Ξ
```
Commentaire de documentation :
```
Let p have rank one, blocks of ranks 12, 4, 4 and 2z − 20, ϑ a twist prime to l, degrees and
characters matching. Some integral test form at l pairs with the theta kernel to explicit constants
times three norms `Data.Pair.intAlgPart` times the rank-12 kernel of monomial α. 
```

4. énoncé cite : Data.m, Data.LiftIndex, Data.B₀

**`Data.heightLe_norm_trivialLift_sq`** — sorte `thm`, module `New.Rows.Separation`, fichier `src/New/Rows/Separation.lean`, lignes 80–95.

`#check` (coupé à trente lignes) :
```lean
Data.heightLe_norm_trivialLift_sq {P : Parameters} {D : Data P} {j : ℕ} {p : D.Pair} (H : p.IsRankOne j) :
  HeightLe (D.B₀ - ∑ τ, D.jetSize (D.w 0 τ)) fun x => ↑‖Data.Pair.trivialLift ⋯ Data.TameChar.one‖ ^ 2
```
Commentaire de documentation :
```
For a pair p of rank one for j (`Data.Pair.IsRankOne`), the squared norm of the untwisted form
`Data.Pair.trivialLift`, as a constant family, has height (`HeightLe`) at most B₀ − ∑_τ st(w₀(τ)),
st = `Data.jetSize`. 
```

5. énoncé cite : Data.m

**`Data.hundred_mul_m_le_k`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 195–195.

`#check` (coupé à trente lignes) :
```lean
Data.hundred_mul_m_le_k {P : Parameters} (D : Data P) : 100 * D.m ≤ D.k
```
Commentaire de documentation :
```
(aucun)
```

6. énoncé cite : Data.m

**`Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 131–131.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Commentaire de documentation :
```
(aucun)
```

7. énoncé cite : Data.m, Data.n

**`Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 161–161.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑(D.n D.m)) (5.5 * D.logX + if u = true then 12 else 0)
```
Commentaire de documentation :
```
(aucun)
```

8. énoncé cite : Data.m

**`Data.le_m`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 137–137.

`#check` (coupé à trente lignes) :
```lean
Data.le_m {P : Parameters} (D : Data P) : 10000 ≤ D.m
```
Commentaire de documentation :
```
(aucun)
```

9. énoncé cite : Data.m, Data.ϱ

**`Data.m_eq_two_mul_varrho_add_two`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 25–27.

`#check` (coupé à trente lignes) :
```lean
Data.m_eq_two_mul_varrho_add_two {P : Parameters} (D : Data P) : D.m = 2 * D.ϱ + 2
```
Commentaire de documentation :
```
The number of lifts satisfies m = 2ϱ + 2, where ϱ = `Data.ϱ` is ⌊m/2⌋ − 1 truncated at
zero; so m is even and at least 2. 
```

10. énoncé cite : Data.m

**`Data.omega_zpow_ne_one`** — sorte `thm`, module `New.Data.ChosenPlaceLevels`, fichier `src/New/Data/ChosenPlaceLevels.lean`, lignes 84–90.

`#check` (coupé à trente lignes) :
```lean
Data.omega_zpow_ne_one {P : Parameters} {D : Data P} (n : ℤ) (h : n ≠ 0 ∧ n.natAbs ≤ 8 * D.m := by omega)
  (w : FinPlace D.E) : (D.ω ^ n) w ≠ 1 ↔ D.IsChosen w
```
Commentaire de documentation :
```
For an integer n with 0 < |n| ≤ 8m and a finite place w of E, the residue character ω_w^n is
non-trivial if and only if w is a chosen place (`Data.IsChosen`). 
```

11. énoncé cite : Data.m

**`Data.r_add`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 139–139.

`#check` (coupé à trente lignes) :
```lean
Data.r_add {P : Parameters} (D : Data P) : D.r + 1 = D.k + D.m
```
Commentaire de documentation :
```
(aucun)
```

12. énoncé cite : Data.m

**`Data.w_le_nominalWeight_add`** — sorte `thm`, module `New.Data.Weights`, fichier `src/New/Data/Weights.lean`, lignes 34–37.

`#check` (coupé à trente lignes) :
```lean
Data.w_le_nominalWeight_add {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) :
  ↑(D.w j σ) ≤ D.nominalWeight σ + D.x ^ 42
```
Commentaire de documentation :
```
For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight
w(σ) by at most x^42. 
```

13. énoncé cite : Data.m, Data.LiftIndex, Data.B₀

**`Data.IsFitFamily.denominator_le`** — sorte `thm`, module `New.Selmer.FitTwists`, fichier `src/New/Selmer/FitTwists.lean`, lignes 258–258.

`#check` (coupé à trente lignes) :
```lean
Data.IsFitFamily.denominator_le {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist}
  (self : D.IsFitFamily θ) (j : ↑D.LiftIndex) :
  ∃ γ,
    (∀ (T : Finset ℕ), (∀ l ∈ T, Nat.Prime l) → T.sum γ ≤ D.B₀) ∧
      ∀ (ι : PrimePadicIso),
        DenominatorLe ι.snd (D.auxPair ((θ ι).powTwist j).toTameChar ↑j) D.e₀
            (D.goodLift ((θ ι).powTwist j).toTameChar ↑j).range (γ ↑ι.fst) ∧
          ∀ (p : D.Pair) (H : p.IsRankOne ↑j),
            DenominatorLe ι.snd (Data.Pair.lValueData ⋯ ((θ ι).powTwist j).toTameChar).auxPair
              (tupleIdem Unit fun x => Polynomial.X - 1)
              (ℂ ∙ (Data.Pair.lValueData ⋯ ((θ ι).powTwist j).toTameChar).trivialLift) (γ ↑ι.fst)
```
Commentaire de documentation :
```
(aucun)
```

14. énoncé cite : Data.LiftIndex

**`Data.IsFitFamily.height_le`** — sorte `thm`, module `New.Selmer.FitTwists`, fichier `src/New/Selmer/FitTwists.lean`, lignes 262–262.

`#check` (coupé à trente lignes) :
```lean
Data.IsFitFamily.height_le {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist} (self : D.IsFitFamily θ)
  (j : ↑D.LiftIndex) (p : D.Pair) (s : ℤˣ) :
  p.IsRamified → HeightLe (D.x ^ 999) fun ι => (p.ratio ((θ ι).powTwist j).toTameChar s)⁻¹
```
Commentaire de documentation :
```
(aucun)
```

15. énoncé cite : Data.LiftIndex

**`Data.MFoldTwist.powTwist`** — sorte `def`, module `New.Exchange.LValueRatio`, fichier `src/New/Exchange/LValueRatio.lean`, lignes 38–40.

`#check` (coupé à trente lignes) :
```lean
Data.MFoldTwist.powTwist {P : Parameters} {D : Data P} (ϑ : D.MFoldTwist) (n : ↑D.LiftIndex) : D.Twist
```
Commentaire de documentation :
```
For an m-fold twist ϑ and 1 ≤ n ≤ m, the power ϑⁿ as a twist. 
```

#### normSqAt_comparisonForm_le

286 appuis directs écrits à la main, 24 gardés (ordre : `Name.lt`).

<details><summary>Les 286 appuis directs (noms seulement)</summary>

```
AutChar,
 AuxPair,
 CMType,
 Data,
 DividedLattice,
 DoubleCosets,
 FinPlace,
 FitsRanks,
 Gf,
 HasColumnsBelow,
 HasFiniteType,
 Kf,
 LevelPlaces,
 PadicPlace,
 Parameters,
 QuadField,
 ResField,
 SmallFormValues,
 SmoothForm,
 Space,
 StablyUnram,
 StdClasses,
 U,
 WeylIndex,
 WeylIndexFam,
 algFormRep,
 auxLevel,
 cartanProduct,
 classAut,
 classSum,
 classSum_le_card_mul_sq,
 comparisonForm,
 comparisonForm_apply,
 evalForm,
 exists_reduceAt_mul_incl_eq,
 glueLattice,
 hookNumber,
 hookNumber_le,
 hookNumber_pos,
 inclMatrix,
 inclMatrix_mulVecLin_injective,
 instFieldResField,
 instFintypeStdClasses,
 instGroupGf,
 instInnerProductSpaceComplexSmallFormValues,
 instInvolutiveStarFinPlace,
 instIsLevelLevelOf,
 instIsLevelLevelOfSubgroup,
 instIsLevelPrincipalLevelOfFactNeRingOfIntegersOfNat,
 instIsTopologicalGroupGf,
 instMulOneClassSubtypeMemSubgroup_lib,
 instNormedAddCommGroupSmallFormValues,
 instStarRingRingOfIntegers_lib,
 instStarRing𝔸f,
 instTopologicalSpaceGf,
 levelModulus_ideal_le,
 levelOf,
 levelOf_le_Kf,
 levelSpace,
 lineScale,
 map_cartanProduct,
 map_classSum,
 mixedWeight,
 mul_classSum,
 numInfPlaces,
 pointForm,
 principalLevel,
 principalLevel_le_levelOf,
 principalLevel_le_of_dvd,
 rankAt,
 reduceToR₀,
 rowFixingLevel,
 rowStabilizer,
 schurDetExp,
 signedSpace,
 smallHookNumber,
 splittingV,
 sqrt_weylNormSq_classSum_le,
 sqrt_weylNormSq_sum_le,
 stdClassSum,
 stdEmbFin,
 stdRatPoints,
 stdSpace,
 weylGauge,
 weylNormSq,
 weylNormSq_cartanProduct,
 weylNormSq_comp_smul,
 weylNormSq_deltaForm_le,
 weylNormSq_nonneg,
 𝔸f,
 AutChar.HasWeight,
 AuxPair.FormV,
 AuxPair.auxLevelChar,
 AuxPair.colsMinus,
 AuxPair.colsPlus,
 AuxPair.detExp,
 AuxPair.incl,
 AuxPair.mk,
 AuxPair.toLevelPlaces,
 AuxPair.κ,
 CMType.toIsCMField,
 CMType.toNumberField,
 Data.BigIndex,
 Data.B₀,
 Data.CarrierIndex,
 Data.ChosenPlace,
 Data.DetIndex,
 Data.E,
 Data.FlatIndex,
 Data.InitIndex,
 Data.IsChosen,
 Data.LiftIndex,
 Data.LineChoice,
 Data.MemberIndex,
 Data.N,
 Data.PadIndex,
 Data.RowIndex,
 Data.SmallClasses,
 Data.SmallIndex,
 Data.Tables,
 Data.TameChar,
 Data.Twist,
 Data.a,
 Data.auxPair,
 Data.b,
 Data.basisNumber,
 Data.budget,
 Data.b₁,
 Data.b₂,
 Data.c_ge,
 Data.card_classAut_dvd_chosenGroupOrder,
 Data.card_detIndex,
 Data.card_stdClasses_le_exp_mul_log,
 Data.chosen,
 Data.chosenGroupOrder,
 Data.f,
 Data.g,
 Data.gProd,
 Data.h,
 Data.hasLogBound_add,
 Data.hasLogBound_f,
 Data.hasLogBound_mul,
 Data.hasWeight_liftChar,
 Data.hundred_mul_m_le_k,
 Data.h₂,
 Data.ideal_untwistedModulus_eq_span,
 Data.instCharZeroE,
 Data.instFactNeRingOfIntegersEHPowGbOfNat,
 Data.instFintypeChosenPlace,
 Data.instFintypeRowIndex,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealB₁HAddLogBIteEqBoolTrueOfNatNeg,
 Data.instHasLogBoundCastRealB₂HAddHSubLogBLogX₁LogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealGProdHMulIteEqBoolTrueOfNatLogB,
 Data.instHasLogBoundCastRealHHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealHPowNat,
 Data.instHasLogBoundCastRealH₂HAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealRHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundLogBLog,
 Data.instHasLogBoundOfNatReal,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.instHasLogUpperLogCastRealChosenGroupOrderHMulOfNatLogX,
 Data.instHasLogUpperLogHAddRealMaxOfNatLogBHSubNegHMul,
 Data.instIsCMFieldE,
 Data.instNeZeroNatChosenGroupOrder,
 Data.instNeZeroNatGProd,
 Data.instNumberFieldE,
 Data.instOneTwist,
 Data.isConjApart_chosen,
 Data.k,
 Data.k_even,
 Data.k_pos,
 Data.le_of_hasLogBound,
 Data.levelNorm_mem_and_notMem_of_mem_Q,
 Data.levelPlaces,
 Data.liftChar,
 Data.liftTamePart,
 Data.lineMultiplier,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.m,
 Data.m_eq_two_mul_varrho_add_two,
 Data.n,
 Data.norm_mul_gProd_pow_mem_modulus,
 Data.omega_eq_one_of_not_isChosen,
 Data.piG,
 Data.piGBar,
 Data.piGBar_mul_star,
 Data.posRank,
 Data.r,
 Data.range_chosen,
 Data.rank_bounds_card_bigIndex,
 Data.reducedHalfGap,
 Data.rowParameter,
 Data.s,
 Data.scale,
 Data.shape,
 Data.signsW,
 Data.spaceW,
 Data.t,
 Data.t_odd,
 Data.thick,
 Data.twist_one_spec,
 Data.untwistedAuxPair,
 Data.untwistedModulus,
 Data.varsigma_add_w_gap,
 Data.w,
 Data.x,
 Data.Φ,
 Data.ω,
 Data.ϱ,
 DividedLattice.γ,
 DividedSplitting.IsGlued,
 DividedSplitting.dividedEmb,
 DividedSplitting.fixedEmb,
 DividedSplitting.loss,
 DividedSplitting.low,
 DividedSplitting.productForm,
 DividedSplitting.stackOverGenScalar,
 DividedSplitting.ε,
 FinPlace.q,
 FinPlace.q_bounds,
 Gf.supportedOn,
 IsConjApart.injective,
 IsConjApart.mk,
 IsConjApart.star_ne,
 Kf.reduceAt,
 LevelPlaces.ChosenIndex,
 LevelPlaces.LevelForm,
 LevelPlaces.TwistIndex,
 LevelPlaces.chosenModulusSq,
 LevelPlaces.chosenPlace,
 LevelPlaces.fintypeChosen,
 LevelPlaces.fintypeTwist,
 LevelPlaces.instAddCommGroupLevelForm,
 LevelPlaces.instFactEventuallyEqSubtypeGfMemSubgroupLevelOfSumChosenIndexTwistIndexPlaceAtComplexNhdsOfNatCoeMonoidHomCompForallGeneralLinearGroupResFieldReductionForall,
 LevelPlaces.instModuleComplexLevelForm,
 LevelPlaces.instModuleRatLevelForm,
 LevelPlaces.isOfFinOrder_level_char,
 LevelPlaces.levelModulus,
 LevelPlaces.mk,
 LevelPlaces.placeAt,
 LevelPlaces.places,
 LevelPlaces.twistPlace,
 Modulus.ResRing,
 Modulus.card_resRing_le,
 Modulus.ideal,
 Modulus.instFintypeResRing,
 Modulus.principalLevel_le_levelOfSubgroup,
 Parameters.E,
 Parameters.K,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instAlgebraSubtypeComplexMemIntermediateFieldRatKE,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instNumberFieldE,
 Parameters.instStablyUnramE,
 Parameters.Φ,
 Shape.MiddleIndex,
 Shape.mk,
 Shape.κ,
 Shape.ϱ,
 Space.J,
 Space.embFin,
 Space.hasFiniteType_of_isLevel,
 Space.weightRep,
 Space.Γf,
 U.block,
 levelOf.reduction,
 Data.TameChar.Q,
 Data.TameChar.levelNorm,
 Data.TameChar.one,
 Data.TameChar.star_notMem,
 Data.TameChar.ψ,
 Data.TameChar.ψ_eq_one,
 Data.Twist.toTameChar,
 LevelPlaces.LevelForm.normSqAt
```
</details>

1. énoncé cite : Data.LiftIndex

**`SmallFormValues`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 19–22.

`#check` (coupé à trente lignes) :
```lean
SmallFormValues {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The value space of forms on V°: complex functions on the chosen standard fillings of shape
k⁻ of the j-th auxiliary pair, later normed by their Gram matrix. 
```

2. énoncé cite : Data.LiftIndex

**`comparisonForm`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 65–75.

`#check` (coupé à trente lignes) :
```lean
comparisonForm {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) :
  Data.Tables j →ₗ[ℂ] (D.auxPair ϑ.toTameChar ↑j).FormV
```
Commentaire de documentation :
```
The linear map sending a table ζ to g^loss ∑_{(i,c)} of the class sum over h, level
`rowFixingLevel`, of the point forms `DividedSplitting.productForm` of conj(β₁·yQ_i(h))·ζ(i, c)
(β₁ = `lineScale`, yQ_i = `Data.lineMultiplier` ϑ j i, g = `Data.gProd`, loss =
`DividedSplitting.loss`) at
(h, c). 
```

3. énoncé cite : Data.m, Data.LiftIndex, Data.B₀

**`comparisonForm_apply`** — sorte `thm`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 70–70.

`#check` (coupé à trente lignes) :
```lean
comparisonForm_apply {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) (ζ : Data.Tables j) :
  (comparisonForm j ϑ) ζ =
    ↑D.gProd ^ (splittingV j ϑ).loss •
      ∑ b,
        stdClassSum
          (rowFixingLevel (D.auxPair ϑ.toTameChar ↑j).toLevelPlaces ((splittingV j ϑ).stackOverGenScalar b.1.1)
            (splittingV j ϑ).fixedEmb)
          fun h =>
          ((splittingV j ϑ).productForm ↑(glueLattice j ϑ b.1) (h, Quotient.out b.2)
              (star (↑(lineScale j) • Data.lineMultiplier ϑ.toTameChar j b.1 h)))
            (ζ.ofLp b)
```
Commentaire de documentation :
```
(aucun)
```

4. énoncé cite : Data.m, Data.LiftIndex

**`glueLattice`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 51–54.

`#check` (coupé à trente lignes) :
```lean
glueLattice {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) (i : Data.MemberIndex j) :
  { L // (splittingV j ϑ).IsGlued i.1 L }
```
Commentaire de documentation :
```
For a choice i, a chosen lattice satisfying `DividedSplitting.IsGlued` for the untwisted
splitting and the matrix of i, read as a lattice for ϑ; its point γ is independent of ϑ. 
```

5. énoncé cite : Data.LiftIndex

**`instInnerProductSpaceComplexSmallFormValues`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 26–26.

`#check` (coupé à trente lignes) :
```lean
instInnerProductSpaceComplexSmallFormValues {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  InnerProductSpace ℂ (SmallFormValues j)
```
Commentaire de documentation :
```
(aucun)
```

6. énoncé cite : Data.LiftIndex

**`instNormedAddCommGroupSmallFormValues`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 24–24.

`#check` (coupé à trente lignes) :
```lean
instNormedAddCommGroupSmallFormValues {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  NormedAddCommGroup (SmallFormValues j)
```
Commentaire de documentation :
```
(aucun)
```

7. énoncé cite : Data.m, Data.LiftIndex, Data.B₀

**`lineScale`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 56–59.

`#check` (coupé à trente lignes) :
```lean
lineScale {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  { x //
    x ≠ 0 ∧
      ∀ (i : Data.MemberIndex j) (ϑ : D.TameChar)
        (h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex)),
        have y := star (x • Data.lineMultiplier ϑ j i h);
        (∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p],
            p.Coprime ϑ.levelNorm → weylGauge (Data.untwistedAuxPair j).colsPlus 0 h y ≤ 1) ∧
          (ϑ.Q = ∅ → ∀ (φ : ℂ ≃+* ℂ), weylNormSq (⇑φ ∘ y) ≤ Real.exp (↑D.r * D.B₀)) }
```
Commentaire de documentation :
```
A chosen nonzero c such that the complex conjugates of the vectors c·`Data.lineMultiplier` have
gauge ≤ 1 at primes coprime to the twist, and squared norm ≤ exp(rB₀) under each automorphism of ℂ
when Q is empty. 
```

8. énoncé cite : Data.LiftIndex

**`smallHookNumber`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 15–17.

`#check` (coupé à trente lignes) :
```lean
smallHookNumber {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : ℤ
```
Commentaire de documentation :
```
The hook number (`hookNumber`) of the weight k⁻ of the auxiliary pair `Data.untwistedAuxPair`,
taken in the rank of V° at every infinite place. 
```

9. énoncé cite : Data.m, Data.LiftIndex

**`splittingV`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 36–42.

`#check` (coupé à trente lignes) :
```lean
splittingV {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) :
  DividedSplitting (Data.BigIndex j) D.SmallIndex D.CarrierIndex (D.auxPair ϑ.toTameChar ↑j) Function.Embedding.inl
```
Commentaire de documentation :
```
The splitting V_j = V″ ⊕ V° as a datum `DividedSplitting` for the pair (W_j, V_j) twisted by ϑ,
with 3m chosen coordinates of V″. 
```

10. énoncé cite : Data.LiftIndex

**`Data.BigIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 76–77.

`#check` (coupé à trente lignes) :
```lean
Data.BigIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of V″: the r indices of W_j, the padding `Data.PadIndex` and the indices of I♭. 
```

11. énoncé cite : Data.LiftIndex

**`Data.DetIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 96–99.

`#check` (coupé à trente lignes) :
```lean
Data.DetIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) : Type
```
Commentaire de documentation :
```
The index set of determinants at τ: one for each column of length h < k+j−1 of the weight k⁺
of `Data.untwistedAuxPair`, and h′ (`Data.reducedHalfGap`) further ones. 
```

12. énoncé cite : Data.LiftIndex

**`Data.MemberIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 123–126.

`#check` (coupé à trente lignes) :
```lean
Data.MemberIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The choices indexing the functions F♮: a matrix modulo M² with 3m rows and columns
`Data.BigIndex`, M the product of the places `Data.chosen`, and an element of `Data.LineChoice`. 
```

13. énoncé cite : Data.LiftIndex

**`Data.PadIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 72–74.

`#check` (coupé à trente lignes) :
```lean
Data.PadIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of the padding I_j⁻ ⊕ I_{3m−j} of W_j: a block of j elements and a block of 2m
+ (m − j) elements. 
```

14. énoncé cite : Data.LiftIndex

**`Data.Tables`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 30–32.

`#check` (coupé à trente lignes) :
```lean
Data.Tables {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The space of tables: families of coordinate vectors of weight k⁻ on V°, indexed by a choice
in `Data.MemberIndex` and a class of the principal level ϖ². 
```

15. énoncé cite : Data.m, Data.n

**`Data.card_classAut_dvd_chosenGroupOrder`** — sorte `thm`, module `New.Data.ChosenPlaceLevels`, fichier `src/New/Data/ChosenPlaceLevels.lean`, lignes 72–79.

`#check` (coupé à trente lignes) :
```lean
Data.card_classAut_dvd_chosenGroupOrder {P : Parameters} {D : Data P} {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (hn : Fintype.card n ≤ 2 * D.n D.m) (hK : K ≤ Kf D.E n) (g : Gf D.E n) :
  Nat.card ↥(classAut stdRatPoints K g) ∣ Data.chosenGroupOrder
```
Commentaire de documentation :
```
Minkowski's lemma: for the standard definite hermitian space of rank at most 2n_m, a
subgroup K of the stabiliser of the standard lattice and any finite adelic g, the stabiliser
of gK in the rational unitary group has order dividing `Data.chosenGroupOrder`. 
```

16. énoncé cite : Data.m, Data.LiftIndex

**`Data.card_detIndex`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 189–192.

`#check` (coupé à trente lignes) :
```lean
Data.card_detIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) =
      (Finset.range (Fintype.card (Data.BigIndex j))).sum ((Data.untwistedAuxPair j).colsPlus τ) ∧
    Fintype.card (Data.DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h
```
Commentaire de documentation :
```
(aucun)
```

17. énoncé cite : Data.m, Data.n

**`Data.card_stdClasses_le_exp_mul_log`** — sorte `thm`, module `New.Columns.SizeEstimates`, fichier `src/New/Columns/SizeEstimates.lean`, lignes 62–73.

`#check` (coupé à trente lignes) :
```lean
Data.card_stdClasses_le_exp_mul_log {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (G : ℕ) [NeZero G] (hn : Fintype.card n ≤ 2 * D.n D.m) (h : principalLevel n ↑G ≤ K) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 29 * (1 + Real.log ↑G))
```
Commentaire de documentation :
```
Let G ≥ 1 be an integer and n an index set of size at most 2𝗇_m. If K contains the principal
level K(G), then I_n has at most exp(x^29(1 + log G)) classes at level K. 
```

18. énoncé cite : Data.m

**`Data.hundred_mul_m_le_k`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 195–195.

`#check` (coupé à trente lignes) :
```lean
Data.hundred_mul_m_le_k {P : Parameters} (D : Data P) : 100 * D.m ≤ D.k
```
Commentaire de documentation :
```
(aucun)
```

19. énoncé cite : Data.m

**`Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 131–131.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Commentaire de documentation :
```
(aucun)
```

20. énoncé cite : Data.N

**`Data.levelNorm_mem_and_notMem_of_mem_Q`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 34–36.

`#check` (coupé à trente lignes) :
```lean
Data.levelNorm_mem_and_notMem_of_mem_Q {P : Parameters} (D : Data P) (ϑ : D.TameChar) {w : FinPlace D.E} :
  w ∈ ϑ.Q ∨ star w ∈ ϑ.Q → ↑ϑ.levelNorm ∈ w.asIdeal ∧ D.piGBar ∉ w.asIdeal ∧ ↑D.N ∉ w.asIdeal
```
Commentaire de documentation :
```
(aucun)
```

21. énoncé cite : Data.m, Data.LiftIndex

**`Data.lineMultiplier`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 176–183.

`#check` (coupé à trente lignes) :
```lean
Data.lineMultiplier {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) (i : Data.MemberIndex j)
  (h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex))
  (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus) : ℂ
```
Commentaire de documentation :
```
Coordinate l at h: the theta constant of (I_j⁻, V″) times the class sum over c in U(I_{3m}) of
Ξ°(c)·θ^{L⁺,V″}[Φ_L, Q_l]((1, h♭, c), h), h♭ the class in i;
Ξ° = `carrierXi`, Φ_L = `lPlusDatum`, Q_l = coordinate l of `linePolyCoords`. 
```

22. énoncé cite : Data.m, Data.ϱ

**`Data.m_eq_two_mul_varrho_add_two`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 25–27.

`#check` (coupé à trente lignes) :
```lean
Data.m_eq_two_mul_varrho_add_two {P : Parameters} (D : Data P) : D.m = 2 * D.ϱ + 2
```
Commentaire de documentation :
```
The number of lifts satisfies m = 2ϱ + 2, where ϱ = `Data.ϱ` is ⌊m/2⌋ − 1 truncated at
zero; so m is even and at least 2. 
```

23. énoncé cite : Data.m, Data.n, Data.LiftIndex

**`Data.rank_bounds_card_bigIndex`** — sorte `thm`, module `New.Exchange.GridModuli`, fichier `src/New/Exchange/GridModuli.lean`, lignes 59–61.

`#check` (coupé à trente lignes) :
```lean
Data.rank_bounds_card_bigIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  6 * D.r ≤ D.n D.m ∧
    100 * D.m + 9 < D.k ∧
      D.r + 1 = D.k + D.m ∧
        D.t = 5 * D.r ∧ Fintype.card D.RowIndex = D.r ∧ Fintype.card (Data.BigIndex j) = D.r + 9 * D.m + 1
```
Commentaire de documentation :
```
(aucun)
```

24. énoncé cite : Data.LiftIndex

**`Data.untwistedAuxPair`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 93–94.

`#check` (coupé à trente lignes) :
```lean
Data.untwistedAuxPair {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : AuxPair D.E D.RowIndex (D.RowIndex ⊕ Fin D.t)
```
Commentaire de documentation :
```
The j-th auxiliary pair `Data.auxPair` at the trivial twist. 
```

#### Data.lineMultiplier_integral_and_small

270 appuis directs écrits à la main, 26 gardés ; les vingt-cinq premiers sont recopiés (ordre : `Name.lt`).

<details><summary>Les 270 appuis directs (noms seulement)</summary>

```
AutChar,
 CMType,
 Data,
 DoubleCosets,
 FinPlace,
 FitsRanks,
 G,
 GInf,
 Gf,
 IsIntMatrix,
 Kf,
 MatrixPoly,
 Modulus,
 PadicPlace,
 Parameters,
 ResField,
 StdClasses,
 StdTableau,
 U,
 USign,
 WeylIndex,
 WeylIndexFam,
 adeleExtension,
 adeleExtension_algebraMap,
 adeleExtension_mem_intGL,
 blockGL,
 card_GL_le,
 carrierXi,
 charsTrivialOnRat,
 classSum,
 classSum_mul,
 det_fromBlocks_zero₂₁',
 embValRing,
 exists_modKernel_integral_bound,
 exists_modKernel_neg_left,
 exists_mul_mem_integralAbove,
 firstColsCoord,
 fromBlocks_one',
 inFirstCols,
 inclMatrix,
 instDivisionMonoidSubtypeMemSubgroup_lib,
 instFieldResField,
 instFintypeStdTableau,
 instGroupGf,
 instIsLevelKf,
 instMonoidSubtypeMemSubgroup_lib,
 instMulOneClassSubtypeMemSubgroup_lib,
 instPadicFieldPadicComplex,
 instStarRing𝔸f,
 instTopologicalSpaceGf,
 integralAbove,
 integralAway,
 levelModulus_ideal_le,
 map_classSum,
 map_star_complex,
 map_weightRep,
 mem_U,
 modKernel,
 modKernelBilin,
 modKernelI,
 modKernel_embFin_mul,
 mul_classSum,
 norm_adeleExtension_le_one,
 numInfPlaces,
 one_classical,
 principalLevel,
 principalLevel_le_Kf,
 rankAt,
 schur,
 schur_mul_left,
 schur_one,
 sqrt_weylNormSq_classSum_le,
 sqrt_weylNormSq_le_of_dual,
 stackedDetProd,
 stdClassSum,
 stdEmbFin,
 stdRatPoints,
 stdSpace,
 stdSpace_embFin,
 sum_mem_integralAbove,
 toPoly,
 towerDeg,
 traceChar,
 twoSidedSubst,
 twoSidedSubst_firstColsCoord,
 twoSidedSubst_stackedDetProd,
 unitModulus,
 val_blockGL_apply,
 weightEmbedding,
 weylGauge,
 weylGauge_classSum_le_one,
 weylGauge_embFin,
 weylGauge_le_one_iff,
 weylGauge_smul,
 weylNormSq,
 weylNormSq_comp_smul,
 weylRep,
 Ô,
 𝔸,
 𝔸f,
 AutChar.HasWeight,
 AuxPair.colsPlus,
 CMType.toIsCMField,
 CMType.toNumberField,
 CMType.toPlaceEmbedding,
 Data.BigIndex,
 Data.B₀,
 Data.CarrierIndex,
 Data.DetIndex,
 Data.E,
 Data.FlatIndex,
 Data.InitIndex,
 Data.LPlusIndex,
 Data.LiftIndex,
 Data.LineChoice,
 Data.MemberIndex,
 Data.PadIndex,
 Data.RowIndex,
 Data.TameChar,
 Data.X,
 Data.a,
 Data.bigChar,
 Data.bigCharExp,
 Data.budget,
 Data.b₁,
 Data.b₂,
 Data.c_ge,
 Data.card_classAut_dvd_chosenGroupOrder,
 Data.card_detIndex,
 Data.card_detIndex_add_bigCharExp,
 Data.card_rowIndex,
 Data.card_stdClasses_le_exp,
 Data.chosenGroupOrder,
 Data.detRows,
 Data.exists_denom_linePolyCoords,
 Data.f,
 Data.forgetTwist,
 Data.gProd,
 Data.h,
 Data.hasLogBound_add,
 Data.hasLogBound_f,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.hasWeight_liftChar,
 Data.hundred_mul_m_le_k,
 Data.instCharZeroE,
 Data.instFintypeRowIndex,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealB₁HAddLogBIteEqBoolTrueOfNatNeg,
 Data.instHasLogBoundCastRealB₂HAddHSubLogBLogX₁LogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealGProdHMulIteEqBoolTrueOfNatLogB,
 Data.instHasLogBoundCastRealHAddNat,
 Data.instHasLogBoundCastRealHHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealHMulNat,
 Data.instHasLogBoundCastRealHPowNat,
 Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat,
 Data.instHasLogBoundCastRealRHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundLogBLog,
 Data.instHasLogBoundOfNatReal,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.instHasLogUpperCastRealCardΦOfF,
 Data.instHasLogUpperInvRealNegOfHasLogLower,
 Data.instHasLogUpperLogCastRealChosenGroupOrderHMulOfNatLogX,
 Data.instHasLogUpperLogHAddRealMaxOfNatLogBHSubNegHMul,
 Data.instIsCMFieldE,
 Data.instNeZeroNatChosenGroupOrder,
 Data.instNeZeroNatGProd,
 Data.instNumberFieldE,
 Data.k,
 Data.k_pos,
 Data.lPlusDatum,
 Data.le_of_hasLogBound,
 Data.levelPlaces,
 Data.liftChar,
 Data.liftTamePart,
 Data.lineMultiplier,
 Data.linePolyCoords,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.m,
 Data.m_eq_two_mul_varrho_add_two,
 Data.n,
 Data.nat_le_of_hasLogBound,
 Data.norm_mul_gProd_pow_mem_modulus,
 Data.piGBar,
 Data.posEquiv,
 Data.posRank,
 Data.r,
 Data.r_add,
 Data.reducedHalfGap,
 Data.s,
 Data.scale,
 Data.shape,
 Data.shortRows,
 Data.t,
 Data.twist_one_spec,
 Data.twistedChi,
 Data.twistedChi_hasWeight,
 Data.untwistedAuxPair,
 Data.untwistedModulus,
 Data.w,
 Data.weylNormSq_linePolyCoords_le,
 Data.x,
 Data.x₁,
 Data.Φ,
 Data.π,
 Data.ϱ,
 Data.𝔪,
 FinPlace.q,
 FinPlace.q_bounds,
 FitsRanks.refl,
 G.neg,
 IsIntMatrix.mul,
 LevelPlaces.chosenModulusSq,
 LevelPlaces.levelModulus,
 Modulus.ResRing,
 Modulus.card_resRing_le,
 Modulus.ideal,
 Modulus.instFintypeResRing,
 Modulus.normNegOne,
 Modulus.primAddChar,
 PadicPlace.mk,
 PadicPlace.ιₚ,
 Parameters.E,
 Parameters.N₀,
 Parameters.N₁,
 Parameters.c,
 Parameters.cycloConductor_mem_different,
 Parameters.d,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instHeegD,
 Parameters.instNeZeroNatN₀,
 Parameters.instNeZeroNatTowerDeg,
 Parameters.instNumberFieldE,
 Parameters.instStablyUnramE,
 Parameters.instWeilDataE,
 PlaceEmbedding.Φ,
 QuadField.instFactEqNatHModOfNatOfPrimeSevenModEight,
 QuadField.instNeZeroNat,
 Shape.MiddleIndex,
 Shape.mk,
 Shape.κ,
 Shape.ϱ,
 Space.J,
 Space.embFin,
 Space.exists_short_basis_stdSpace,
 Space.hasFiniteType_of_isLevel,
 Space.neg,
 Space.shortBasisConst,
 Space.weightRep,
 Space.Γf,
 U.blockSumOne,
 WeilData.toStablyUnram,
 WeilData.upsilonU1,
 AutChar.HasWeight.inv,
 AutChar.HasWeight.mul_upsilonU1_pow,
 AutChar.HasWeight.one,
 Data.TameChar.Q,
 Data.TameChar.levelNorm,
 Data.TameChar.one,
 Membership.mem.isIntMatrix
```
</details>

1. énoncé cite : Data.LiftIndex

**`Data.BigIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 76–77.

`#check` (coupé à trente lignes) :
```lean
Data.BigIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of V″: the r indices of W_j, the padding `Data.PadIndex` and the indices of I♭. 
```

2. énoncé cite : Data.LiftIndex

**`Data.DetIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 96–99.

`#check` (coupé à trente lignes) :
```lean
Data.DetIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) : Type
```
Commentaire de documentation :
```
The index set of determinants at τ: one for each column of length h < k+j−1 of the weight k⁺
of `Data.untwistedAuxPair`, and h′ (`Data.reducedHalfGap`) further ones. 
```

3. énoncé cite : Data.LiftIndex

**`Data.LPlusIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 140–141.

`#check` (coupé à trente lignes) :
```lean
Data.LPlusIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of the definite space L⁺ = I_{3m−j} ⊕ I_{6m+1} ⊕ I_{3m}. 
```

4. énoncé cite : Data.LiftIndex

**`Data.MemberIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 123–126.

`#check` (coupé à trente lignes) :
```lean
Data.MemberIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The choices indexing the functions F♮: a matrix modulo M² with 3m rows and columns
`Data.BigIndex`, M the product of the places `Data.chosen`, and an element of `Data.LineChoice`. 
```

5. énoncé cite : Data.LiftIndex

**`Data.PadIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 72–74.

`#check` (coupé à trente lignes) :
```lean
Data.PadIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of the padding I_j⁻ ⊕ I_{3m−j} of W_j: a block of j elements and a block of 2m
+ (m − j) elements. 
```

6. énoncé cite : Data.LiftIndex

**`Data.bigChar`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 120–121.

`#check` (coupé à trente lignes) :
```lean
Data.bigChar {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) : AutChar D.E
```
Commentaire de documentation :
```
The character μ_j⁰ϑ·υ^{j + ⌊(t+k−1)/2⌋} of [U(1)], with μ_j⁰ϑ = `Data.liftChar` ϑ j. 
```

7. énoncé cite : Data.LiftIndex

**`Data.bigCharExp`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 108–111.

`#check` (coupé à trente lignes) :
```lean
Data.bigCharExp {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : ℕ
```
Commentaire de documentation :
```
The natural number j + ⌊(t + k − 1)/2⌋, the exponent of υ = `upsilonU1` in the character on V″
for the
j-th lift. 
```

8. énoncé cite : Data.m, Data.n

**`Data.card_classAut_dvd_chosenGroupOrder`** — sorte `thm`, module `New.Data.ChosenPlaceLevels`, fichier `src/New/Data/ChosenPlaceLevels.lean`, lignes 72–79.

`#check` (coupé à trente lignes) :
```lean
Data.card_classAut_dvd_chosenGroupOrder {P : Parameters} {D : Data P} {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (hn : Fintype.card n ≤ 2 * D.n D.m) (hK : K ≤ Kf D.E n) (g : Gf D.E n) :
  Nat.card ↥(classAut stdRatPoints K g) ∣ Data.chosenGroupOrder
```
Commentaire de documentation :
```
Minkowski's lemma: for the standard definite hermitian space of rank at most 2n_m, a
subgroup K of the stabiliser of the standard lattice and any finite adelic g, the stabiliser
of gK in the rational unitary group has order dividing `Data.chosenGroupOrder`. 
```

9. énoncé cite : Data.m, Data.LiftIndex

**`Data.card_detIndex`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 189–192.

`#check` (coupé à trente lignes) :
```lean
Data.card_detIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) =
      (Finset.range (Fintype.card (Data.BigIndex j))).sum ((Data.untwistedAuxPair j).colsPlus τ) ∧
    Fintype.card (Data.DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h
```
Commentaire de documentation :
```
(aucun)
```

10. énoncé cite : Data.LiftIndex

**`Data.card_detIndex_add_bigCharExp`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 136–138.

`#check` (coupé à trente lignes) :
```lean
Data.card_detIndex_add_bigCharExp {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) + Data.bigCharExp j = D.w (↑j) τ
```
Commentaire de documentation :
```
(aucun)
```

11. énoncé cite : Data.m, Data.n

**`Data.card_stdClasses_le_exp`** — sorte `thm`, module `New.Columns.SizeEstimates`, fichier `src/New/Columns/SizeEstimates.lean`, lignes 75–79.

`#check` (coupé à trente lignes) :
```lean
Data.card_stdClasses_le_exp {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (h : principalLevel n (D.piGBar * D.π) ≤ K)
  (hn : Fintype.card n ≤ D.n D.m := by simpa using D.nat_le_of_hasLogBound) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 30)
```
Commentaire de documentation :
```
(aucun)
```

12. énoncé cite : Data.m, Data.LiftIndex

**`Data.detRows`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 153–158.

`#check` (coupé à trente lignes) :
```lean
Data.detRows {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (i : D.LineChoice)
  (Y : Matrix D.FlatIndex D.FlatIndex (P.E D.s) := D.shortRows i) (τ : NumberField.InfinitePlace D.E) :
  Data.DetIndex j τ → Matrix (Fin (2 * D.m)) (Fin (D.posRank ↑j) ⊕ Data.LPlusIndex j) ℂ
```
Commentaire de documentation :
```
The 2m-row matrices at τ: for length h < k+j−1, row a is vector h+a of W_{j,+}, or a of
I_{3m−j} on overflow; otherwise the chosen rows of τ(Y), on I_{6m+1}. 
```

13. énoncé cite : Data.m, Data.LiftIndex

**`Data.exists_denom_linePolyCoords`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 245–272.

`#check` (coupé à trente lignes) :
```lean
Data.exists_denom_linePolyCoords {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  ∃ d ≤ 31 * D.m * ∑ τ, Fintype.card (Data.DetIndex j τ),
    ∃ H,
      0 < H ∧
        H ≤ (↑d ^ d) ^ 3 ∧
          ∀ (i : D.LineChoice) (Y : Matrix D.FlatIndex D.FlatIndex (P.E D.s))
            (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus),
            have Q := H • Data.linePolyCoords j i Y l;
            (∀ (c : ℂ), c ≠ 0 → (MvPolynomial.aeval fun x => c • MvPolynomial.X x) Q = c ^ d • Q) ∧
              ∀ (A : Subring ℂ),
                (∀ (τ : NumberField.InfinitePlace (P.E D.s)) (a b : D.FlatIndex), (Φ τ) (Y a b) ∈ A) →
                  Q ∈ (MvPolynomial.map A.subtype).range
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m there are d ≤ 31m·∑_τ |`Data.DetIndex` j τ| and an integer 0 < H ≤ d^{3d} such
that every H·`Data.linePolyCoords` is homogeneous of degree d, with coefficients in any subring of ℂ
containing all τ(Y_ab). 
```

14. énoncé cite : Data.m

**`Data.hundred_mul_m_le_k`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 195–195.

`#check` (coupé à trente lignes) :
```lean
Data.hundred_mul_m_le_k {P : Parameters} (D : Data P) : 100 * D.m ≤ D.k
```
Commentaire de documentation :
```
(aucun)
```

15. énoncé cite : Data.m

**`Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 131–131.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Commentaire de documentation :
```
(aucun)
```

16. énoncé cite : Data.m, Data.n

**`Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 161–161.

`#check` (coupé à trente lignes) :
```lean
Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑(D.n D.m)) (5.5 * D.logX + if u = true then 12 else 0)
```
Commentaire de documentation :
```
(aucun)
```

17. énoncé cite : Data.LiftIndex

**`Data.lPlusDatum`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 170–174.

`#check` (coupé à trente lignes) :
```lean
Data.lPlusDatum {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex)
  (u : Matrix D.CarrierIndex (Data.BigIndex j) (D.untwistedModulus 2).ResRing)
  (z : Matrix (Data.BigIndex j) (Data.LPlusIndex j) (D.𝔪 ϑ 2).ResRing) : ℂ
```
Commentaire de documentation :
```
The function of z modulo ϖ²Q equal to Σ_g ψ′(tr(z′gu)), g in GL_{3m}(O_E/ϖ²), z′ the last 3m
columns, if the other columns are the standard inclusion; else 0. 
```

18. énoncé cite : Data.m, Data.LiftIndex

**`Data.lineMultiplier`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 176–183.

`#check` (coupé à trente lignes) :
```lean
Data.lineMultiplier {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) (i : Data.MemberIndex j)
  (h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex))
  (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus) : ℂ
```
Commentaire de documentation :
```
Coordinate l at h: the theta constant of (I_j⁻, V″) times the class sum over c in U(I_{3m}) of
Ξ°(c)·θ^{L⁺,V″}[Φ_L, Q_l]((1, h♭, c), h), h♭ the class in i;
Ξ° = `carrierXi`, Φ_L = `lPlusDatum`, Q_l = coordinate l of `linePolyCoords`. 
```

19. énoncé cite : Data.m, Data.LiftIndex

**`Data.linePolyCoords`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 160–164.

`#check` (coupé à trente lignes) :
```lean
Data.linePolyCoords {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (i : D.LineChoice)
  (Y : Matrix D.FlatIndex D.FlatIndex (P.E D.s) := D.shortRows i)
  (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus) :
  MvPolynomial (NumberField.InfinitePlace D.E × Data.BigIndex j × Data.LPlusIndex j) ℂ
```
Commentaire de documentation :
```
The coordinates (`firstColsCoord`), in the weight k⁺ of `Data.untwistedAuxPair` on V″, of the
product of the determinants det(η; x), η from `Data.detRows`; each is a polynomial in the L⁺
variables. 
```

20. énoncé cite : Data.m, Data.ϱ

**`Data.m_eq_two_mul_varrho_add_two`** — sorte `thm`, module `New.Trace.GoodIdempotent`, fichier `src/New/Trace/GoodIdempotent.lean`, lignes 25–27.

`#check` (coupé à trente lignes) :
```lean
Data.m_eq_two_mul_varrho_add_two {P : Parameters} (D : Data P) : D.m = 2 * D.ϱ + 2
```
Commentaire de documentation :
```
The number of lifts satisfies m = 2ϱ + 2, where ϱ = `Data.ϱ` is ⌊m/2⌋ − 1 truncated at
zero; so m is even and at least 2. 
```

21. énoncé cite : Data.m, Data.LiftIndex

**`Data.posEquiv`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 148–151.

`#check` (coupé à trente lignes) :
```lean
Data.posEquiv {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  Fin (2 * D.m) ⊕ Data.BigIndex j ≃ Fin (D.posRank ↑j) ⊕ Data.LPlusIndex j
```
Commentaire de documentation :
```
For j ≤ m, a bijection, chosen from equality of cardinalities, from 2m indices together with
those of V″ to k + j − 1 indices together with those of L⁺. 
```

22. énoncé cite : Data.m

**`Data.r_add`** — sorte `thm`, module `New.Data.Magnitudes`, fichier `src/New/Data/Magnitudes.lean`, lignes 139–139.

`#check` (coupé à trente lignes) :
```lean
Data.r_add {P : Parameters} (D : Data P) : D.r + 1 = D.k + D.m
```
Commentaire de documentation :
```
(aucun)
```

23. énoncé cite : Data.LiftIndex

**`Data.twistedChi`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 65–67.

`#check` (coupé à trente lignes) :
```lean
Data.twistedChi {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) : AutChar D.E
```
Commentaire de documentation :
```
The character χ^j·ϑ of [U(1)], for the fixed weight-zero character χ of tame part ω and a
tame character ϑ. 
```

24. énoncé cite : Data.LiftIndex

**`Data.twistedChi_hasWeight`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 69–70.

`#check` (coupé à trente lignes) :
```lean
Data.twistedChi_hasWeight {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) :
  (Data.twistedChi ϑ j).HasWeight 0 (D.liftTamePart ϑ ↑j)
```
Commentaire de documentation :
```
(aucun)
```

25. énoncé cite : Data.LiftIndex

**`Data.untwistedAuxPair`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 93–94.

`#check` (coupé à trente lignes) :
```lean
Data.untwistedAuxPair {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : AuxPair D.E D.RowIndex (D.RowIndex ⊕ Fin D.t)
```
Commentaire de documentation :
```
The j-th auxiliary pair `Data.auxPair` at the trivial twist. 
```

(1 appui(s) gardé(s) non recopié(s) : `Data.weylNormSq_linePolyCoords_le`.)

### Étape 2 : les noms que les preuves citent

Fiches : commande `#fiche` (`<volume>/appoint/facteur/Facteur2.lean`, journal `<volume>/journaux/facteur_etape23.log`). Noms cherchés dans `graphe.tsv` d'abord tels quels, puis par leur dernier composant (`chercher_noms.py`, sorties `sortie_noms.txt` et `sortie_noms_ambigus.txt`). Source : lignes données par `findDeclarationRanges?` dans le fichier du dossier vérifié, lues hors du conteneur ; en entier jusqu'à quarante lignes, sinon les quarante premières et le total.

#### 2.1 Pertes permises

Règle : lignes `D` de `graphe.tsv` écrites à la main (même règle) dont la liste des constantes citées (type et corps, sans traverser les auxiliaires) contient `Data.allowedLoss`. Total : **3**.

**`Data.exists_indexDvd_Bmu_divisible`** — sorte `thm`, module `New.Columns.LocalStatement`, fichier `src/New/Columns/LocalStatement.lean`, lignes 280–307.

`#check` (coupé à trente lignes) :
```lean
Data.exists_indexDvd_Bmu_divisible {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p]
  {β : ℤ} (hc : ↑β < (if p ∈ D.nonsplitPrimes then D.gain p else 0) - D.allowedLoss p + 1) :
  ∃ l,
    ↑l ≤ D.allowedLoss p * ↑(Module.finrank ℂ (SubmoduleElem D.Column)) ∧
      ∃ S,
        IndexDvd Data.integralColumns S (↑p ^ l) ∧
          ∀ (ϑ : D.Twist) (Ψ : Data.Translations →₀ ℂ),
            Data.IsGoodDatum ϑ Ψ →
              p.Coprime ϑ.levelNorm →
                ∀ φ ∈ S, φ ∈ D.ramifiedColumns → ↑p ^ (-β) • (Data.Bμ ϑ.toTameChar Ψ) φ ∈ integralFormsAt ⊤ 1
```
Commentaire de documentation :
```
For an integer β < gain(p) − err(p) + 1 (err = `Data.allowedLoss`; gain omitted unless p < x₁ is
non-split), some O_ι-module S of columns has index (`IndexDvd`) dividing p^l, l ≤ err(p)·dim, in the
ι-integral columns, and v(B_μφ) ≥ β for ramified φ ∈ S, all twists with Q prime to p, all good Ψ.

Divisibility of the chain of theta lifts at each prime. 
```

**`Data.short_forms`** — sorte `thm`, module `New.Endgame.ShortAndEnough`, fichier `src/New/Endgame/ShortAndEnough.lean`, lignes 134–168.

`#check` (coupé à trente lignes) :
```lean
Data.short_forms {P : Parameters} (D : Data P) :
  ∃ q > 0,
    ∃ B,
      B = ↑q • D.projectedPoincare ∧
        (∃ S ⊆ D.integralRamified,
            Submodule.span ℂ S = ⊤ ∧
              ∀ φ ∈ S,
                ∀ (s : D.G) (σ : ℂ ≃+* ℂ),
                  ((D.Θ 1) ((B s) φ)).normSqAt σ ≤ Real.exp (D.mainHeight - ↑D.m * D.remainder + D.logB * D.budget)) ∧
          ∀ (t : Finset D.G) (n : ℕ) (y : Fin n → SubmoduleElem D.rows),
            (∀ (i : Fin n), y i ∈ Set.image2 (fun x => ⇑(B x)) (↑t) D.integralRamified) →
              D.IndexLe y (↑t.card * ↑(Module.finrank ℂ (SubmoduleElem D.Column)) * D.budget)
```
Commentaire de documentation :
```
Short forms: for some rational q > 0 and B_s = q·`Data.projectedPoincare` s, (a) the φ in
`Data.integralRamified` with ‖Θ₁B_sφ‖²_σ ≤ exp(h_main − m·rem + 𝓑 log b) for all s, σ span the
ramified columns; (b) for t ⊆ 𝖦, every finite family in ⋃_{s∈t} B_s(`Data.integralRamified`) has
index (`Data.IndexLe`) at most |t|·dim(columns)·𝓑, where 𝓑 = `Data.budget`. 
```

**`Data.sum_allowedLoss_mul_log_le`** — sorte `thm`, module `New.Columns.SizeEstimates`, fichier `src/New/Columns/SizeEstimates.lean`, lignes 86–103.

`#check` (coupé à trente lignes) :
```lean
Data.sum_allowedLoss_mul_log_le {P : Parameters} (D : Data P) (U : Finset ℕ) :
  ∑ p ∈ U, D.allowedLoss p * Real.log ↑p ≤ D.budget
```
Commentaire de documentation :
```
For every finite set U of natural numbers, ∑_{p∈U} err(p) log p ≤ fa(log b)³, with
err = `Data.allowedLoss` the allowed loss; the bound is `Data.budget`. 
```

Toutes les occurrences de la chaîne `allowedLoss` dans `grh-compact/src` (`grep -rn -B3 -A3 'allowedLoss' src`, sans limite de mot, donc `sum_allowedLoss_mul_log_le` compte ; 11 lignes, dont 9 pour le mot seul avec `-w`) :
```
src/New/Endgame/ShortAndEnough.lean-141-  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
src/New/Endgame/ShortAndEnough.lean-142-  -- `q` divides out the gains, less the allowed losses
src/New/Endgame/ShortAndEnough.lean-143-  obtain ⟨q, q0, e, v⟩ := exists_rat_log_eq_and_padic_norm_eq (D.nonsplitPrimes ∪ {D.N})
src/New/Endgame/ShortAndEnough.lean:144:    (fun l ↦ ⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes)
src/New/Endgame/ShortAndEnough.lean:145:    (D.gain l) 0⌋) (by grind [N_prime]) (by grind [allowedLoss, Int.floor_zero])
src/New/Endgame/ShortAndEnough.lean-146-  choose Ψ G S using D.seesaw.choose_spec
src/New/Endgame/ShortAndEnough.lean-147-  refine ⟨q, q0, _, rfl, ⟨_, fun φ k l _ _ ↦ ⟨φ.1.2, k.1 l⟩, D.span_short_ramifiedColumns,
src/New/Endgame/ShortAndEnough.lean-148-    fun φ k s σ ↦ (map_smul (D.projectedPoincare s) .. ▸ normSqAt_goodProjTranslate_le
--
src/New/Endgame/ShortAndEnough.lean-150-    (G 1) (by simpa [two_mul, exp_add, exp_log, q0, sq] using k.2 σ ·) ·)).trans (by
src/New/Endgame/ShortAndEnough.lean-151-    grw [e, heightPerRow_le, Int.floor_le]
src/New/Endgame/ShortAndEnough.lean-152-    simp [sub_mul, -mem_filter, -union_singleton]
src/New/Endgame/ShortAndEnough.lean:153:    grw [sum_allowedLoss_mul_log_le]; ring; simpa using D.le_of_hasLogBound)⟩, fun t n y h ↦
src/New/Endgame/ShortAndEnough.lean-154-    ⟨fun l ↦ #t * finrank ℂ D.Column * (_ * log l),
src/New/Endgame/ShortAndEnough.lean:155:    fun U ↦ by grw [← mul_sum, sum_allowedLoss_mul_log_le], fun l _ ι ϑ c ↦
src/New/Endgame/ShortAndEnough.lean-156-    (exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _)).elim fun n a ↦ a.2.elim fun _ b ↦
src/New/Endgame/ShortAndEnough.lean-157-    (IndexDvd.sup (N' := (integralForms ι).comap ((D.Θ ϑ).restrictScalars embValRing)) (f :=
src/New/Endgame/ShortAndEnough.lean-158-    ((q : ℂ) • D.projectedPoincare · |>.restrictScalars embValRing)) (fun s ↦ b.1.comap
src/New/Columns/LocalStatement.lean-277-
src/New/Columns/LocalStatement.lean-278-omit H hQ hv
src/New/Columns/LocalStatement.lean-279-
src/New/Columns/LocalStatement.lean:280:/-- For an integer β < gain(p) − err(p) + 1 (err = `Data.allowedLoss`; gain omitted unless p < x₁ is
src/New/Columns/LocalStatement.lean-281-non-split), some O_ι-module S of columns has index (`IndexDvd`) dividing p^l, l ≤ err(p)·dim, in the
src/New/Columns/LocalStatement.lean-282-ι-integral columns, and v(B_μφ) ≥ β for ramified φ ∈ S, all twists with Q prime to p, all good Ψ.
src/New/Columns/LocalStatement.lean-283-
src/New/Columns/LocalStatement.lean-284-Divisibility of the chain of theta lifts at each prime. -/
src/New/Columns/LocalStatement.lean-285-lemma Data.exists_indexDvd_Bmu_divisible {β : ℤ} (hc : β < ite (p ∈ D.nonsplitPrimes) (D.gain p) 0 -
src/New/Columns/LocalStatement.lean:286:  D.allowedLoss p + 1) : ∃ l : ℕ, l ≤ D.allowedLoss p * finrank ℂ D.Column ∧ ∃ S,
src/New/Columns/LocalStatement.lean-287-  IndexDvd integralColumns S (p ^ l) ∧ ∀ ϑ Ψ, IsGoodDatum ϑ Ψ → p.Coprime ϑ.levelNorm → ∀ φ
src/New/Columns/LocalStatement.lean-288-  ∈ S, φ ∈ D.ramifiedColumns → (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := by
src/New/Columns/LocalStatement.lean-289-  have k {ϑ Ψ φ} {c : ℝ} (h : GaugeLe 1 (p ^ c) (D.Bμ ϑ Ψ φ)) (e : c ≤ -β := by linarith) :
src/New/Columns/LocalStatement.lean-290-      (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := ⟨⟨⟩, fun g ↦ by
src/New/Columns/LocalStatement.lean-291-    erw [weylGauge_smul]; grw [h g, e] <;> simp [norm_p_eq_inv, rpow_neg, NeZero.one_le, NeZero.ne]⟩
src/New/Columns/LocalStatement.lean:292:  unfold allowedLoss at *; split_ifs at * with h hN <;> simp [Nat.lt_ceil, hp.1] at h; swap
src/New/Columns/LocalStatement.lean-293-  · subst hN; have : 1 ≤ D.m * D.f * D.b :=
src/New/Columns/LocalStatement.lean-294-      D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow
src/New/Columns/LocalStatement.lean-295-    exact ⟨_, this.comap _ le_rfl fun _ _ ↦ mem_comap.2, fun _ _ G _ _ c r ↦
src/New/Columns/SizeEstimates.lean-80-
src/New/Columns/SizeEstimates.lean-81-/-- The allowed loss err(p): 3·loss(p) for a non-split prime p < x₁ (`Data.loss`, with the
src/New/Columns/SizeEstimates.lean-82-factor m if p is short), otherwise 4mfb for p = N, and 0 for every other p. -/
src/New/Columns/SizeEstimates.lean:83:noncomputable def allowedLoss p :=
src/New/Columns/SizeEstimates.lean-84-  ite (p ∈ D.nonsplitPrimes) (3 * D.loss p) (ite (p = D.N) (4 * D.m * D.f * D.b) 0)
src/New/Columns/SizeEstimates.lean-85-
src/New/Columns/SizeEstimates.lean-86-/-- For every finite set U of natural numbers, ∑_{p∈U} err(p) log p ≤ fa(log b)³, with
src/New/Columns/SizeEstimates.lean:87:err = `Data.allowedLoss` the allowed loss; the bound is `Data.budget`. -/
src/New/Columns/SizeEstimates.lean:88:lemma sum_allowedLoss_mul_log_le U : ∑ p ∈ U, D.allowedLoss p * .log p ≤ D.budget := by
src/New/Columns/SizeEstimates.lean-89-  obtain := (HasLogBound.pos D : 0 < D.logX₁).le, D.hasLogUpper_of_le_of_nonneg
src/New/Columns/SizeEstimates.lean-90-    (log_exp _ ▸ harmonic_eq_sum_Icc ▸ harmonic_floor_le_one_add_log D.x₁ D.le_of_hasLogBound)
src/New/Columns/SizeEstimates.lean-91-  grw [sum_le_sum fun p _ ↦ ?_, (Icc 1 ⌊D.x₁⌋₊ ×ˢ range 4).sum_fiberwise_eq_sum_filter _
src/New/Columns/SizeEstimates.lean-92-    (fun (c, r) ↦ [D.N, D.m * c - 1, c, D.m * c + 1][r]!)
src/New/Columns/SizeEstimates.lean-93-    (3 * D.f * D.a * D.logB ^ 2 * _ * 2 / ·.1), filter_subset]
src/New/Columns/SizeEstimates.lean-94-  simp_all [sum_product, division_def, ← mul_sum]; use D.le_of_hasLogBound
src/New/Columns/SizeEstimates.lean:95:  simp [allowedLoss, lt_ceil]; split_ifs with h h
src/New/Columns/SizeEstimates.lean-96-  · obtain := h.2.1.two_le, le_floor h.1.le
src/New/Columns/SizeEstimates.lean-97-    rsuffices ⟨u, a, b⟩ : ∃ u ∈ @filter .., @ite .. ≤ 2 * p / Prod.fst u
src/New/Columns/SizeEstimates.lean-98-    grw [loss, b, ← single_le_sum (by bound) a, h.1, log_exp, cast_div_le]; simp [field]
```

Récapitulatif « nom donné / nom trouvé » :

| nom donné | nom trouvé | sorte | module |
|-|-|-|-|
| `rowBudget` | `rowBudget` | def | `New.Selmer.RibetElement` |
| `loss (de New/Selmer/DeterminantBound.lean)` | `loss` | def | `New.Selmer.DeterminantBound` |
| `lambdaLoss` | `lambdaLoss` | def | `New.Selmer.DeterminantBound` |
| `crudeUnit` | `crudeUnit` | def | `New.Selmer.AptTupleDefs` |
| `denominatorLe_rowBudget` | `denominatorLe_rowBudget` | thm | `New.Selmer.DenominatorBound` |
| `exists_mFoldTwist_selmerLengthLe` | `exists_mFoldTwist_selmerLengthLe` | thm | `New.Selmer.TwistForRows` |
| `exists_length_shaOdd_le` | `exists_length_shaOdd_le` | thm | `Lib.Cyclotomic.OddSha.OddShaBound` |
| `norm_conj_intAlgPart_le` | `Data.Pair.norm_conj_intAlgPart_le` | thm | `New.Rows.MonomialCoefficientVector` |
| `exists_factorisation_le` | `Data.exists_factorisation_le` | thm | `New.Rows.HeckeValueHeight` |
| `Data.depth_indicator_jet` | `Data.depth_indicator_jet` | thm | `New.Rows.GluedFormTheta` |
| `intAlgPart` | `Data.Pair.intAlgPart` | def | `New.Exchange.AlgebraicPartDefs` |
| `Data.exists_isFlat` | `Data.exists_isFlat` | thm | `New.Rows.Separation` |
| `ratio (celui de Data.Pair)` | `Data.Pair.ratio` | def | `New.Exchange.LValueRatio` |
| `rank_bounds_card_bigIndex` | `Data.rank_bounds_card_bigIndex` | thm | `New.Exchange.GridModuli` |
| `card_detIndex` | `Data.card_detIndex` | thm | `New.Rows.LineCoordinates` |
| `hookNumber_le` | `hookNumber_le` | thm | `Lib.GLn.SchurModule.Hook` |
| `smallHookNumber` | `smallHookNumber` | def | `New.Rows.ComparisonForms` |
| `Data.card_stdClasses_le_exp_mul_log` | `Data.card_stdClasses_le_exp_mul_log` | thm | `New.Columns.SizeEstimates` |
| `DividedSplitting.loss` | `DividedSplitting.loss` | def | `New.Rows.CartanIntegrality` |
| `untwistedAuxPair` | `Data.untwistedAuxPair` | def | `New.Rows.LineCoordinates` |
| `comparisonForm` | `comparisonForm` | def | `New.Rows.ComparisonForms` |
| `exists_denom_linePolyCoords` | `Data.exists_denom_linePolyCoords` | thm | `New.Rows.LineCoordinates` |
| `weylNormSq_linePolyCoords_le` | `Data.weylNormSq_linePolyCoords_le` | thm | `New.Rows.LineCoordinates` |
| `exists_modKernel_integral_bound` | `exists_modKernel_integral_bound` | thm | `New.Rows.MemberKernels` |
| `Data.card_stdClasses_le_exp` | `Data.card_stdClasses_le_exp` | thm | `New.Columns.SizeEstimates` |
| `card_GL_le` | `card_GL_le` | thm | `Lib.Adelic.Unitary.CongruenceLevel` |
| `lineMultiplier` | `Data.lineMultiplier` | def | `New.Rows.LineCoordinates` |

#### 2.2 Budgets de ligne

Nom donné : `rowBudget` ; nom trouvé : `rowBudget`.

**`rowBudget`** — sorte `def`, module `New.Selmer.RibetElement`, fichier `src/New/Selmer/RibetElement.lean`, lignes 34–37.

`#check` (coupé à trente lignes) :
```lean
rowBudget {P : Parameters} (D : Data P) (ℓ : ℕ) : NNReal
```
Commentaire de documentation :
```
The budget at ℓ per unit of rank: h₂²⁷(cr_ℓ + v_ℓ(X)) + 4f·loss_ℓ, with X the integer of
`exists_length_shaOdd_le` for E and t. 
```
Source (énoncé et preuve, 4 lignes) :
```lean
   34  /-- The budget at ℓ per unit of rank: h₂²⁷(cr_ℓ + v_ℓ(X)) + 4f·loss_ℓ, with X the integer of
   35  `exists_length_shaOdd_le` for E and t. -/
   36  noncomputable def rowBudget {P} (D : Data P) ℓ := D.h₂ ^ 27 * (crudeUnit ℓ D + padicValNat ℓ
   37    (exists_length_shaOdd_le _ D.t _ D.algebraMap_mem_cycloField).choose) + 4 * D.f * loss D ℓ
```

Nom donné : `loss (de New/Selmer/DeterminantBound.lean)` ; nom trouvé : `loss`. 3 candidats par le dernier composant, tous écrits à la main : `Data.loss` (`New.Curve.LiveSum`), `DividedSplitting.loss` (`New.Rows.CartanIntegrality`), `loss` (`New.Selmer.DeterminantBound`). Retenu, d'après la consigne : `loss`.

**`loss`** — sorte `def`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 77–79.

`#check` (coupé à trente lignes) :
```lean
loss {P : Parameters} (D : Data P) (l : ℕ) : NNReal
```
Commentaire de documentation :
```
The local loss at l: 10⁶(m/k)(b₁·v_l(g) + lam), with lam = `lambdaLoss` at h₂, b₁ and l. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
   77  /-- The local loss at l: 10⁶(m/k)(b₁·v_l(g) + lam), with lam = `lambdaLoss` at h₂, b₁ and l. -/
   78  def loss (l : ℕ) :
   79    NNReal := 10 ^ 6 * (D.m / D.k * (D.b₁ * padicValNat l D.gProd + lambdaLoss D.h₂ D.b₁ l))
```

Nom donné : `lambdaLoss` ; nom trouvé : `lambdaLoss`.

**`lambdaLoss`** — sorte `def`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 72–75.

`#check` (coupé à trente lignes) :
```lean
lambdaLoss (h b l : ℕ) : ℕ
```
Commentaire de documentation :
```
The l-adic valuation of (2b)! times the h³-th power of the product of the natural numbers k
with max(b − 30h³, 0) < k ≤ b + 30h³. 
```
Source (énoncé et preuve, 4 lignes) :
```lean
   72  /-- The l-adic valuation of (2b)! times the h³-th power of the product of the natural numbers k
   73  with max(b − 30h³, 0) < k ≤ b + 30h³. -/
   74  @[irreducible] def lambdaLoss (h b l : ℕ) := padicValNat l
   75      ((2 * b).factorial * (∏ k ∈ .Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3)
```

Nom donné : `crudeUnit` ; nom trouvé : `crudeUnit`.

**`crudeUnit`** — sorte `def`, module `New.Selmer.AptTupleDefs`, fichier `src/New/Selmer/AptTupleDefs.lean`, lignes 26–27.

`#check` (coupé à trente lignes) :
```lean
crudeUnit (ℓ : ℕ) {P : Parameters} (D : Data P) : NNReal
```
Commentaire de documentation :
```
The real number cr_ℓ = v_ℓ(Mk) + 2^{−ℓ}, where Mk is the integer `Data.chosenGroupOrder`. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   26  /-- The real number cr_ℓ = v_ℓ(Mk) + 2^{−ℓ}, where Mk is the integer `Data.chosenGroupOrder`. -/
   27  def crudeUnit (ℓ : ℕ) {P} (D : Data P) : NNReal := padicValNat ℓ D.chosenGroupOrder + (1 / 2) ^ ℓ
```

Nom donné : `denominatorLe_rowBudget` ; nom trouvé : `denominatorLe_rowBudget`.

**`denominatorLe_rowBudget`** — sorte `thm`, module `New.Selmer.DenominatorBound`, fichier `src/New/Selmer/DenominatorBound.lean`, lignes 42–166.

`#check` (coupé à trente lignes) :
```lean
denominatorLe_rowBudget {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] (ι : PadicIso ℓ) (ϑ : D.Twist)
  (hq : IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar ↑(crudeUnit ℓ D)) {r n : Type} [Fintype r] [Fintype n]
  {O : AuxPair D.E r n} {E : MonoidAlgebra ℂ (O.ChosenGL r)} {Z : Submodule ℂ O.FormV}
  (hw :
    Z ≤
      Submodule.span ℂ
        {y |
          y ∈ Z ∧
            (∃ c,
                y ∈ LinearMap.range (tupleProj O c) ∧
                  IsApt O c ϑ ∧ LinearMap.range (tupleProj O c) ≤ LinearMap.range (O.groupAlgAction E)) ∧
              ∃ z,
                O.Lifts y z ∧
                  ∃ R V,
                    HasRow V z R ∧
                      O.μ = V.μ * ϑ.toAutChar ∧
                        ∃ γ s, SelmerLengthLe ϑ.invAvatar R (↑ϑ.Q) (⌊↑D.r * rowBudget D ℓ⌋₊ + 1) γ s}) :
  DenominatorLe ιℓ O E Z (↑(rowBudget D ℓ) * Real.log ↑ℓ)
```
Commentaire de documentation :
```
Let Q be auxiliary, the avatar ψ of ϑ⁻¹ anticyclotomic, Σ_Q v(ψ(γ) − 1) ≤ cr for tame generators
γ, β = `rowBudget`. A cut spanned by lifts whose rows T have Sel_M(Tψ) of length ≤ (10fr + 1)cr,
M = ⌊D.r·β⌋ + 1, has denominator ≤ rβ log ℓ.

Denominator of projection to lifts, without the even part. 
```
Source (énoncé et preuve, 125 lignes, quarante premières) :
```lean
   42  /-- Let Q be auxiliary, the avatar ψ of ϑ⁻¹ anticyclotomic, Σ_Q v(ψ(γ) − 1) ≤ cr for tame generators
   43  γ, β = `rowBudget`. A cut spanned by lifts whose rows T have Sel_M(Tψ) of length ≤ (10fr + 1)cr,
   44  M = ⌊D.r·β⌋ + 1, has denominator ≤ rβ log ℓ.
   45  
   46  Denominator of projection to lifts, without the even part. -/
   47  theorem denominatorLe_rowBudget {P} {D : Data P} {ℓ} [ThePrime ℓ] (ι : PadicIso ℓ) (ϑ :
   48    D.Twist) (hq : IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar (crudeUnit ℓ D)) {r n} [Fintype r]
   49    [Fintype n] {O : AuxPair _ r n} {E Z} (hw : Z ≤ span ℂ {y ∈ Z | (∃ c, y ∈ (tupleProj O c).range ∧
   50    IsApt O c ϑ ∧ (tupleProj O c).range ≤ range (O.groupAlgAction E)) ∧ ∃ z, O.Lifts y z ∧ ∃ R, ∃ V :
   51    AuxPair _ r n, HasRow V z R ∧ O.μ = V.μ * ϑ.toAutChar ∧ ∃ γ s, SelmerLengthLe ϑ.invAvatar R ϑ.Q
   52    (⌊D.r * rowBudget D ℓ⌋₊ + 1) γ s}) : DenominatorLe ιℓ O E Z (rowBudget D ℓ * log ℓ) := by
   53    refine let A := _; have hZ : span ℂ A = Z := span_eq_of_le _ inf_le_left hw; fun _ e ↦ e ▸ fun
   54      Ξ Ξ' hl hΞ ↦ norm_gram_det_le_of_operators hZ toSmoothForm (innerₛₗ ℂ ∘ Ξ) (by simp)
   55          (D.chosenGroupOrder ^ 3) fun _ m₀ o ↦ ?_
   56    have T {S} (k : S ⊆ A) w h s X : span ℂ S ∈ (O.heckePolyOnForms h s X).invtSubmodule :=
   57      span_le.2 fun y m ↦ (O.heckePolyOnForms_eq_smul h s ((k m).2.2.choose_spec.1 w h s)
   58      X).symm.subst (smul_mem _ _ (subset_span m))
   59    have hT := hZ ▸ T le_rfl
   60    let N (x : Isotypic (stdSpace _ n) (O.κ, O.detExp)) := normalisedRep O x.galRep
   61    let 𝓧 (x : Isotypic ..) := ∃ v ∈ A, v.toSmoothForm ∈ x.1 ∧ v.toSmoothForm ≠ 0
   62    choose c m₁ hc le using m₀.2.1
   63    -- a lift has another label, or it has the label `c` and lies in an isotypic space
   64    have z {v} (m : v ∈ A) : tupleProj O c v = 0 ∨ v ∈ (tupleProj O c).range ∧ ∃ x : Isotypic ..,
   65      v.toSmoothForm ∈ x.1 ∧ _ := or_iff_not_imp_left.2 fun h ↦ ⟨m.2.1.elim fun b k ↦
   66      (by_contra (h <| tupleProj_eq_self_of_mem_range k.1 ▸ by simp [← End.mul_apply, ← map_mul,
   67      tupleIdem_orthogonal.ortho ·]) : c = b) ▸ k.1, by_contra fun H ↦ h <| mem_ker.1 <|
   68      le_of_isotypic_mem (T (by simpa)) (by simpa [mem_span_singleton] using fun x _ m a b ↦
   69      (H ⟨x, (smul_mem_iff _ a).1 m, b⟩).elim) (mem_span_singleton_self v)⟩
   70    choose x₀ m₂ using ((z m₀).resolve_left ((tupleProj_eq_self_of_mem_range m₁).trans_ne o)).2
   71    have h𝓧 : 𝓧 x₀ := ⟨_, m₀, m₂⟩
   72    have := card_pos_iff.1 O.rank_lt.pos
   73    choose! _ R hR hL γ₀ y₀ hS₀ using fun {x} (m : 𝓧 x) ↦ (m.elim fun _ k ↦ k.1.2.2.elim fun _ L ↦
   74      L.2.elim fun R V ↦ V.elim fun _ e ↦ e.1.1.imp fun _ r ↦ ⟨R, r, e.1.2 e.2.1 L.1 (k.2.elim
   75      isEigenform) (k.2.elim attached_galRep), e.2.2⟩ : ∃ τ R, IsRow D O.rankDiff τ R ∧ _ ∧ _)
   76    choose γ hγ y h₀ hy using (hR h𝓧).exists_scalar_inertia
   77    choose _ B sp j co using exists_baseLevel hc hq.1
   78    have cp (x : B.Eigensystem ![]) g i : ‖(N x g).1.charpoly.coeff
   79      i‖ ≤ 1 := by simp [(eventually_exists_isLatticeIn (r :=
   80      N x) (co _ _ (by simp) _ x.2).1.continuous).exists.choose_spec.choose_spec.charpoly_eq_map]
   81    choose h hh hℓ g₁ hC using exists_cycChar_pow_sub_one_dvd D ℓ
… (125 lignes en tout, 40 premières recopiées)
```

Nom donné : `exists_mFoldTwist_selmerLengthLe` ; nom trouvé : `exists_mFoldTwist_selmerLengthLe`.

**`exists_mFoldTwist_selmerLengthLe`** — sorte `thm`, module `New.Selmer.TwistForRows`, fichier `src/New/Selmer/TwistForRows.lean`, lignes 8–59.

`#check` (coupé à trente lignes) :
```lean
exists_mFoldTwist_selmerLengthLe {P : Parameters} (D : Data P) (ℓ : ℕ) [ThePrime ℓ] (ι : PadicIso ℓ) {I : Type}
  [Finite I] {r : I → Type} [(i : I) → Fintype (r i)] {R : (i : I) → Gal(Ω/D.E) →* GL (r i) (PadicAlgCl ℓ)}
  (h : ∀ (i : I), ∃ t J, IsRow D t J (R i)) (M : ℕ) :
  ∃ τ,
    ∀ (n : ↑D.LiftIndex),
      have ϑ := τ.powTwist n;
      IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar ↑(crudeUnit ℓ D) ∧
        (∀ (i : I), ∃ γ y, SelmerLengthLe ϑ.invAvatar (R i) (↑ϑ.Q) M γ y) ∧
          ∀ (p : D.Pair) (s : ℤˣ),
            p.IsRamified → ‖ιℓ (p.ratio ϑ.toTameChar s)⁻¹‖ ≤ Real.exp (9 * ↑(crudeUnit ℓ D) * Real.log ↑ℓ)
```
Commentaire de documentation :
```
For finitely many rows R_i and M, some m-fold twist has, for its first m powers ϑ, ψ the avatar
of ϑ⁻¹: Q auxiliary, ψ anticyclotomic, Σ v(ψ(γ) − 1) ≤ cr_ℓ over tame generators γ at Q,
Selmer length of ψR_i mod ℓ^M ≤ (10f·rank + 1)cr_ℓ, v(ιρ_p(ϑ^{±1})) ≤ 9cr_ℓ for ramified p.
Here cr_ℓ = `crudeUnit` and ρ_p = `Data.Pair.ratio` p.

One anticyclotomic twist makes all Selmer groups short. 
```
Source (énoncé et preuve, 52 lignes, quarante premières) :
```lean
    8  /-- For finitely many rows R_i and M, some m-fold twist has, for its first m powers ϑ, ψ the avatar
    9  of ϑ⁻¹: Q auxiliary, ψ anticyclotomic, Σ v(ψ(γ) − 1) ≤ cr_ℓ over tame generators γ at Q,
   10  Selmer length of ψR_i mod ℓ^M ≤ (10f·rank + 1)cr_ℓ, v(ιρ_p(ϑ^{±1})) ≤ 9cr_ℓ for ramified p.
   11  Here cr_ℓ = `crudeUnit` and ρ_p = `Data.Pair.ratio` p.
   12  
   13  One anticyclotomic twist makes all Selmer groups short. -/
   14  lemma exists_mFoldTwist_selmerLengthLe {P} (D : Data P) ℓ [ThePrime ℓ] (ι : PadicIso ℓ) {I : Type}
   15      [Finite I] {r : I → Type} [∀ i, Fintype (r i)] {R : ∀ i, _ →* GL (r i)
   16      _} (h : ∀ i, ∃ t J, IsRow D t J (R i)) M : ∃ τ : D.MFoldTwist, ∀ n, let ϑ := τ.powTwist n
   17    IsAuxTwist (badPlaces D ℓ) ϑ.Q ϑ.invAvatar (crudeUnit ℓ D) ∧
   18      (∀ i, ∃ γ y, SelmerLengthLe ϑ.invAvatar (R i) ϑ.Q M γ y) ∧
   19      ∀ (p : D.Pair) s, p.IsRamified → ‖ιℓ (p.ratio ϑ s)⁻¹‖ ≤ exp (9 * crudeUnit ℓ D * log ℓ) := by
   20    choose w _ hw hℓ hi using exists_chosen_notMem_placesDividing D ℓ
   21    choose μ V f₁ f₃ f using fun k : Subtype _ × _ ↦ exists_isFamily hw hℓ.2 _ k.2 k.1.2
   22    choose O u γ β hu hβ hρ using
   23      (eventually_all.2 (h · |>.choose_spec.choose_spec.eventually_isBalanced hw hℓ M)).exists
   24    choose Q ψ a j c using exists_anticyclotomic_twist (by simp; grind) ⟨w, by grind, _,
   25      w.isPlaceOver_placeOver, w.isPlaceOver_placeOver.tameGenerator.2⟩
   26      hρ f₁ (by finiteness) hβ (fun _ _ ↦ by grw [f₃, hi, ← ellVal_le_crudeUnit D ℓ _ ⟨.refl,
   27      D.nat_le_of_hasLogBound⟩, pow_one]) (η := crudeUnit ℓ D) (by simp [crudeUnit]) D.m
   28    obtain ⟨τ, rfl, rfl⟩ :=
   29      (j 1 ⟨.refl, D.nat_le_of_hasLogBound⟩).elim (exists_tameChar_invAvatar_eq · <| pow_one ψ ▸ ·.1)
   30    simp_rw [show ∀ n, τ.invAvatar ^ n = (τ.pow n).invAvatar by simp [MonoidHom.ext_iff,
   31      Data.TameChar.pow, invAvatar_eq_of_artinMap_eq (artinMap_surjective ..).choose_spec]] at *
   32    have N n hn w c (e : τ.ψ w ^ n = 1) : False := have ⟨σ, hw, H⟩ := (j n hn).2.2
   33      (hw ⟨w, c⟩).2.2.elim fun B ⟨b,
   34        k⟩ ↦ have ⟨x, hx, j⟩ := b.exists_localArtin_eq (inv_mem b.tameGenerator.2) 0
   35        by simpa [ellVal, ← k, invAvatar_eq_of_artinMap_eq (b.artinAt_eq_of_localArtin_eq j ▸
   36          artinMap_locIdele ..), (τ.pow n).4.charUnramifiedAt e ((τ.pow n).5 _
   37          (τ.6 w c)) x hx] using (single_le_sum (by simp) (mem_univ ⟨w, c⟩)).trans H
   38    use ⟨⟨τ, by simpa using N 1 ⟨.refl, D.nat_le_of_hasLogBound⟩⟩, N⟩,
   39      fun ⟨n, hn⟩ ↦ have s@⟨s₁, s₂, _⟩ := j n hn
   40      ⟨s, fun i ↦ have ⟨⟨v, o, z⟩, y, e', _, hs⟩ := (hρ i).4
   41        ⟨γ i, ⟨_, norm_le_one y⟩, (c n hn i).mono ?_⟩, fun p s hp ↦ le_exp_of_log_le (by
   42        simpa using! neg_le_neg (le_log_of_rpow_le (by simp [NeZero.pos]) (ellVal_le_iff.1
   43          (f (⟨p, hp⟩, s) ⟨τ.pow n, N n hn⟩ s₁ (9 * _) ((a n hn _).trans_eq (by simp; ring))))))⟩
   44    rintro O' ⟨hO, ψ', k, s₇⟩; let e := (inclusion hO).1
   45    refine ⟨e.mapMatrix.1.comp (u i), _, e y, rfl, hu i, k, by simp [twistRep, map_smul', e', by
   46        simpa [← k] using s₂.eq_one_of_mem_inertiaAbove _ ⟨v, by clear * - s₁ o; simp at *; grind,
   47          z⟩], by simpa using hs.map e, cycChar_eq_one_of_mem_inertiaAbove ⟨v, o.2, z⟩,
… (52 lignes en tout, 40 premières recopiées)
```

Nom donné : `exists_length_shaOdd_le` ; nom trouvé : `exists_length_shaOdd_le`.

**`exists_length_shaOdd_le`** — sorte `thm`, module `Lib.Cyclotomic.OddSha.OddShaBound`, fichier `src/Lib/Cyclotomic/OddSha/OddShaBound.lean`, lignes 63–134.

`#check` (coupé à trente lignes) :
```lean
exists_length_shaOdd_le (N t : ℕ) [NeZero N] (E : Type) [Field E] [NumberField E] [NumberField.IsCMField E]
  [Algebra E Ω] (h : ∀ (x : E), (algebraMap E Ω) x ∈ cycloField N) :
  ∃ X,
    X ≠ 0 ∧
      X ≤ 2 ^ (4 * (N + t + 3) ^ 27) * NumberField.classNumber E ∧
        ∀ (l : ℕ) [_L : ThePrime l] (O : Type) [inst : CommRing O] [inst_1 : PadicIntegerRing O l],
          HasEnoughRootsOfUnity O (Monoid.exponent (ZMod N)ˣ) →
            ∀ e < t,
              ∀ (n : ℕ), Module.length O (SubmoduleElem (shaOdd l E O e n)) ≤ (IsDiscreteValuationRing.addVal O) ↑X
```
Commentaire de documentation :
```
For a CM field E in ℚ(ζ_N), some integer 1 ≤ X ≤ 2^{4(N+t+3)^27}·h_E, h_E the class number,
has length of `shaOdd` in O/lⁿ(−e) at most v(X), for all primes l, 0 ≤ e < t, n,
and characteristic zero discrete valuation rings (O, v) over ℤ_l with all O/l^m finite,
containing a primitive root of unity of order the exponent of (ℤ/N)^×.

Known result: Bound for the odd part of a twisted Tate–Shafarevich group of an abelian CM field. 
```
Source (énoncé et preuve, 72 lignes, quarante premières) :
```lean
   63  /-- For a CM field E in ℚ(ζ_N), some integer 1 ≤ X ≤ 2^{4(N+t+3)^27}·h_E, h_E the class number,
   64  has length of `shaOdd` in O/lⁿ(−e) at most v(X), for all primes l, 0 ≤ e < t, n,
   65  and characteristic zero discrete valuation rings (O, v) over ℤ_l with all O/l^m finite,
   66  containing a primitive root of unity of order the exponent of (ℤ/N)^×.
   67  
   68  Known result: Bound for the odd part of a twisted Tate–Shafarevich group of an abelian CM field. -/
   69  lemma exists_length_shaOdd_le N t [NeZero N] E [Field E] [NumberField E] [IsCMField E] [Algebra E Ω]
   70    (h : ∀ x, algebraMap E Ω x ∈ cycloField N) : ∃ X ≠ 0, X ≤ 2 ^ (4 * (N + t + 3) ^ 27) * classNumber
   71    E ∧ ∀ l [_L : ThePrime l] O [CommRing O] [PadicIntegerRing O l], HasEnoughRootsOfUnity O
   72    (Monoid.exponent (ZMod N)ˣ) → ∀ e < t, ∀ n, Module.length O (shaOdd l E O e n) ≤ addVal O X := by
   73    choose! X hX hk hS using exists_isStickelbergerBound N
   74    generalize hy : _ + 3 = y
   75    let Y e := 4 * φ N * (4 * X e * X e)
   76    use (Ioo 0 t).prod Y ^ y ^ 20 * classNumber E, by simp [Y, ne, prod_eq_zero_iff]; grind, by
   77      simp_rw [Y, ← mul_assoc]
   78      grw [hk, show _ + _ ≤ y by grind, (?_ : _ * 4 ≤ 2 ^ (2 * y ^ 6)), prod_const, card_Ioo,
   79        (?_ : _ - 1 ≤ y)] <;> ring_nf <;> grind [Nat.lt_two_pow_self, totient_le]
   80    introv _ _; obtain rfl | he := eq_or_ne e 0
   81    · choose _ _ _ _ _ d R using exists_detecting_points_hom Gal(Ω/E) ∅ 0 (by simp [iInf_of_isEmpty])
   82      refine .trans (And.elim (length_le_of_detecting_points (.funUnique ..)) (forall₂_and.1 fun z h ↦
   83        R ?_ ?_ ?_ ?_)) (addVal_le_iff_dvd.2 (d.trans (by simp)).natCast) <;> simp [shaOdd,
   84        mem_selmerModule_iff, shaLocalSet, inertiaAbove, placesDividing] at h <;> grind
   85        [FinPlace.isPlaceOver_placeOver, IsPlaceOver.valuation_natCast_lt_one_iff]
   86    let ι := MulSemiringAction.toAlgAut Gal(Ω/E) ℚ Ω
   87    obtain ⟨hS, ⟨j, -⟩, hN, hE, p, hp, H⟩ := hS e he, isClosedEmbedding_galois_restrict ι, (fun g k ↦
   88        ⟨⟨_, g.2, g.3, (h · ⟨g, k⟩)⟩, rfl⟩ : _ ≤ ι.range), (by tauto : cycChar Ω l = (cycChar Ω
   89      l).comp ι ∧ ∀ g, ι (conjGal g) = cmConj * ι g * cmConj), exists_detecting_points_cocycles h l
   90    choose S hs using cycCharMod_surjective N
   91    let s := (S · / S 1)
   92    choose b hb using fun u g ↦ hN («conj» u («conj» cmConj g * g⁻¹)) (by simp [mul_left_comm])
   93    choose hZ hΦ using fun {x} (m : x ∈ shaOdd l E O e n) ↦ have a := mem_selmerModule_iff.1 m.2
   94      have hA u g k w (e : ι (b u g * k) = ι w := by simp [*]) : x (b u g) = x w - x k := by
   95        simp [*, ← j.1.2 e]
   96      let T ψ u g := (cycPowDirichlet (N := N) l e ψ u).1 • x (b u g) ()
   97      let z ψ := ∑ t, T ψ (s t)
   98      have hZ ψ : z ψ ∈ component l e ψ _ := ⟨_root_.sum_mem fun _ _ ↦ .comp (m.2.2.comp_continuous
   99        (by simp [j.continuous_iff, Function.comp_def, *]; fun_prop)) (_ • · _), fun g k ↦ by
  100        have hT {v} w (h : w / v ∈ cycloGalGroup N) : T ψ w k = T ψ v k := by
  101          obtain ⟨u, rfl⟩ := by simpa [eq_div_iff_mul_eq'] using hN _ h
  102          simp_all [T, cycPowDirichlet, hA v k u⁻¹ (u⁻¹ * b (ι u * v) k)]; ring_nf
… (72 lignes en tout, 40 premières recopiées)
```

#### 2.3 Rapports de valeurs de Hecke

Nom donné : `norm_conj_intAlgPart_le` ; nom trouvé : `Data.Pair.norm_conj_intAlgPart_le` (cherché par le dernier composant).

**`Data.Pair.norm_conj_intAlgPart_le`** — sorte `thm`, module `New.Rows.MonomialCoefficientVector`, fichier `src/New/Rows/MonomialCoefficientVector.lean`, lignes 18–36.

`#check` (coupé à trente lignes) :
```lean
Data.Pair.norm_conj_intAlgPart_le {P : Parameters} {D : Data P} {p : D.Pair} {n : Type} [Fintype n] (H : p.IsFlat n)
  (σ : ℂ ≃+* ℂ) : ‖σ (Data.Pair.intAlgPart ⋯ Data.TameChar.one)‖ ≤ Real.exp (D.x ^ 34)
```
Commentaire de documentation :
```
Let all c_τ = z and |n| = 2z ≥ 4 (`Data.Pair.IsFlat`). Then every conjugate under Aut ℂ of the
normalised value `Data.Pair.intAlgPart` at the trivial twist has modulus at most exp(x^34). 
```
Source (énoncé et preuve, 19 lignes) :
```lean
   18  /-- Let all c_τ = z and |n| = 2z ≥ 4 (`Data.Pair.IsFlat`). Then every conjugate under Aut ℂ of the
   19  normalised value `Data.Pair.intAlgPart` at the trivial twist has modulus at most exp(x^34). -/
   20  lemma Data.Pair.norm_conj_intAlgPart_le {P} {D} {p : @Pair P D} {n} [Fintype n] (H :
   21    p.IsFlat n) (σ : ℂ ≃+* ℂ) : ‖σ (intAlgPart H.2 .one)‖ ≤ exp (D.x ^ 34) := by
   22    let X := trivialLift H.2 .one
   23    have k σ : X.normSqAt σ ≤ _ :=
   24      classSum_le_card_mul_sq fun _ ↦ by grw (transparency := default) [trivialLift_apply,
   25      sqrt_weylNormSq_sum_le, (P.norm_jet_le_of_isAdmissibleComb (hb := b_hasWeight _)
   26      (P.isAdmissibleComb_vacuumDatum 1 (by grind [levelIndicator, norm_one, norm_zero])) ..).2 1
   27      (LValueData.isLiftWeight _), Fintype.card_fun, card_levelModulus_resRing, prod_q_chosenPlace,
   28      prod_eq_one _ nofun, (by aesop : AuxPair.κ _ = 0), (congrArg _ (by simp [_root_.funext_iff,
   29      weylEval, nablaBasis_eq_one])).trans (weylNormSq_weylEval_permArray (rowPos _))]
   30    have := X.norm_map_inner_le X
   31    simp [intAlgPart, twist_one_spec, diagramWeight, ← card_eq_fintype_card, Nat.card_pi] at *
   32    grw [this, k, k, mul_self_sqrt (by bound),
   33      D.card_stdClasses_le_exp (D.principalLevel_le_chosenLevel ⟨_, rfl⟩), prod_eq_one _ nofun,
   34      D.card_stdClasses_le_exp (principalLevel_le_levelOf (·.rec (mul_mem_right _ _ ·.2.2.1) nofun))
   35      (H.2.1 ▸ D.nat_le_of_hasLogBound), ← le_exp_of_log_le]
   36    simpa [denomBound, H, log_mul, NeZero.ne] using D.le_of_hasLogBound
```

Nom donné : `exists_factorisation_le` ; nom trouvé : `Data.exists_factorisation_le` (cherché par le dernier composant).

**`Data.exists_factorisation_le`** — sorte `thm`, module `New.Rows.HeckeValueHeight`, fichier `src/New/Rows/HeckeValueHeight.lean`, lignes 49–56.

`#check` (coupé à trente lignes) :
```lean
Data.exists_factorisation_le.{u_1, u_2} {G : Type u_1} {F : Type u_2} [Group G] [Fintype G] [NormedField F]
  (ι : ℂ →+* F) {a b : G → ℂ} {V : ℂ} (e : V ^ Fintype.card G = ∏ χ, a χ * b χ) (ψ : G) :
  ∃ φ χ, φ * χ = ψ ∧ ‖ι V‖ ≤ ‖ι (a φ * b χ)‖
```
Commentaire de documentation :
```
Multiplicative pigeonhole: let G be a finite group, ι: ℂ → F a ring homomorphism to a normed
field, and V^|G| = ∏_χ a(χ)b(χ). Then every ψ in G is a product φχ with ‖ι V‖ ≤
‖ι(a(φ)b(χ))‖. 
```
Source (énoncé et preuve, 8 lignes) :
```lean
   49  /-- Multiplicative pigeonhole: let G be a finite group, ι: ℂ → F a ring homomorphism to a normed
   50  field, and V^|G| = ∏_χ a(χ)b(χ). Then every ψ in G is a product φχ with ‖ι V‖ ≤
   51  ‖ι(a(φ)b(χ))‖. -/
   52  lemma exists_factorisation_le {G F} [Group G] [Fintype G] [NormedField F] (ι : ℂ →+* F) {a b :
   53    G → ℂ} {V} (e : V ^ card G = ∏ χ, a χ * b χ) ψ : ∃ φ χ, φ * χ = ψ ∧ ‖ι V‖ ≤ ‖ι (a φ * b χ)‖ :=
   54    (exists_max_image _ _ univ_nonempty).elim fun χ h ↦ ⟨_, χ, div_mul_cancel ..,
   55    le_of_pow_le_pow_left₀ card_ne_zero (by bound) (((prod_le_prod₀ (by bound) h.2).trans_eq
   56    (prod_const _)).trans' (by simp [← norm_pow, ← map_pow, e, ← (Equiv.divLeft ψ).prod_comp a]))⟩
```

Nom donné : `Data.depth_indicator_jet` ; nom trouvé : `Data.depth_indicator_jet`.

**`Data.depth_indicator_jet`** — sorte `thm`, module `New.Rows.GluedFormTheta`, fichier `src/New/Rows/GluedFormTheta.lean`, lignes 27–143.

`#check` (coupé à trente lignes) :
```lean
Data.depth_indicator_jet {P : Parameters} (D : Data P) (m : D.Φ → ℕ)
  (hm : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(m σ) ∧ ↑(m σ) ≤ D.nominalWeight σ + D.x ^ 42) :
  ∃ t,
    t ≠ 0 ∧
      (∀ (σ : ℂ ≃+* ℂ), ‖σ t‖ ≤ Real.exp (↑D.f * ↑D.m / ↑D.k * D.b)) ∧
        ∀ (𝔪 : Modulus D.E),
          𝔪.ideal = Ideal.span {D.piGBar} →
            ∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p],
              ∃ α x₀,
                (∀ (σ : D.Φ), ∑ i, α (σ, i, ()) = m σ) ∧
                  ↑p ^ (-D.forcedPart p) ≤
                    ‖ιₚ
                        (P.vacuumScale D.s ^ 12 / t * ↑(∏ σ, (m σ).factorial) *
                          (MvPowerSeries.coeff α)
                            ((((stdSpace D.E Unit).hom (stdSpace D.E (Fin 12))).jetSeries
                                ((starRingEnd ℂ) ↑↑D.piG * P.jetScale D.s))
                              (modDatum (stdSpace D.E Unit) (stdSpace D.E (Fin 12)) 𝔪 (Pi.single x₀ 1) vacVector)))‖
```
Commentaire de documentation :
```
Let w(σ) ≤ m_σ ≤ w(σ) + x^42. Some t ≠ 0, with conjugates at most exp(fmb/k), works for all
moduli (ϖ) and ι: ℂ → ℂ_p: some indicator datum on Hom(I_1, I_12) has a scaled Taylor coefficient a
of degrees m_σ with |ι(κ₀^12·∏m_σ!·a/t)| ≥ p^{−F(p)}. Here w = `Data.nominalWeight`, F =
`Data.forcedPart`, κ₀ = `Parameters.vacuumScale`, ϖ = `Data.piGBar`; x, f, m, b, k are the data's.

Some jet is no more divisible than predicted. 
```
Source (énoncé et preuve, 117 lignes, quarante premières) :
```lean
   27  /-- Let w(σ) ≤ m_σ ≤ w(σ) + x^42. Some t ≠ 0, with conjugates at most exp(fmb/k), works for all
   28  moduli (ϖ) and ι: ℂ → ℂ_p: some indicator datum on Hom(I_1, I_12) has a scaled Taylor coefficient a
   29  of degrees m_σ with |ι(κ₀^12·∏m_σ!·a/t)| ≥ p^{−F(p)}. Here w = `Data.nominalWeight`, F =
   30  `Data.forcedPart`, κ₀ = `Parameters.vacuumScale`, ϖ = `Data.piGBar`; x, f, m, b, k are the data's.
   31  
   32  Some jet is no more divisible than predicted. -/
   33  lemma Data.depth_indicator_jet {P} (D : Data P) (m : _ → ℕ) (hm : ∀ σ, D.nominalWeight σ ≤ m σ ∧
   34    m σ ≤ D.nominalWeight σ + D.x ^ 42) : ∃ t ≠ 0, (∀ σ : ℂ ≃+* ℂ, ‖σ t‖ ≤ exp (D.f * D.m / D.k *
   35    D.b)) ∧ ∀ 𝔪, 𝔪.ideal = .span {D.piGBar} → ∀ p [Fact p.Prime] [PadicPlace p], ∃ α x₀,
   36    (∀ σ, ∑ i, α (σ, i, ()) = m σ) ∧ p ^ (-D.forcedPart p) ≤ ‖ιₚ (P.vacuumScale D.s ^ 12 / t * (∏ σ,
   37    (m σ)!) * coeff α (Space.jetSeries _ (conj ↑D.piG * P.jetScale D.s)
   38    (modDatum (stdSpace _ _) (stdSpace _ (Fin 12)) 𝔪 (Pi.single x₀ 1) vacVector)))‖ := by
   39    let V := (stdSpace D.E Unit).hom (stdSpace _ (Fin 12))
   40    obtain ⟨g0, y, t0⟩ := NeZero.ne D.gProd, exists_intVacuum_ne_zero (V := V)
   41    let Q := D.gProd ^ (2 * (D.f * 12)) * ∏ σ, D.depthLossInt (m σ)
   42    have Q0 : Q ≠ 0 := by unfold Q depthLossInt; positivity
   43    refine ⟨Q * _, by positivity, fun σ ↦ by
   44      grw [(P.exists_algEquiv_norm_eq σ).choose_spec, map_mul, norm_mul, norm_intVacuum_le,
   45        ← exp_nat_mul, ((le_add_of_nonneg_right (by positivity)).trans (add_assoc ..).ge : _ ≤ P.c)]
   46      simp [Q, depthLossInt]; grw [ascFactorial_le_pow_add, tsub_le_self, le_floor (hm _).2,
   47        nominalWeight_add_le, floor_le_ceil, le_exp_log (_ ^ _ * _), ← exp_add]
   48      simpa using D.le_of_hasLogBound, fun 𝔪 hS p o _ ↦ ?_⟩
   49    obtain ⟨a, rfl⟩ : ∃ a : _ × _ →₀ _, (a ⟨·, ()⟩) = m := ⟨Finsupp.equivFunOnFinite.2 (m ·.1), rfl⟩
   50    obtain ⟨q, hp1, J, _, w, c, hw, hc, i, h⟩ := o.1.pos, o.1.one_lt, @exists_isTightFrame P D.s p _ _
   51      D.gProd (a.degree * 3)
   52      (by rify [Finsupp.degree_eq_sum]; grw [(hm _).2, nominalWeight_add_le]; simpa using
   53      D.le_of_hasLogBound)
   54    set S := P.periodFactor _
   55    let μ i := fun (x, ()) ↦ ιₚ (S * conj (Φ x (w i)))
   56    let Θ := ∏ i, (taylorVia ιₚ P.cmCurve.θ).subst (linearSeries (μ i)) ^ c i
   57    choose e he hN' using exists_monomial_max_norm_coeff (P.cmCurve.multiPhiRing μ) rfl Θ
   58    let Φ α :=
   59      (∏ i, (taylorVia ιₚ P.cmCurve.translatedWpDeriv).subst (linearSeries (μ i)) ^ e α i) * Θ
   60    let N α := ‖coeff α (Φ α)‖₊
   61    have hΘ H h : IsCarriedBy N 1 (H * Θ) := (⟨![·], by simpa using! hN' _ _ h⟩)
   62    have r : IsCarriedBy N 5 Θ⁻¹
   63    obtain ⟨⟨_, _, H⟩, j, hj⟩ := P.cmCurve.exists_log_theta, isClosed_property denseRange_natCast
   64      (isCompact_range (f := (∑ b, · b ^ 2)) (by fun_prop)).isClosed (·.sum_four_squares.elim
   65      fun a ⟨b, c, d, e⟩ ↦ ⟨![(a : ℤ_[p]), b, c, d], by simp [← e]⟩) (-1 + -1)
   66    have r b {k H} (h : IsCarriedBy N k H) := h.mul (H' := Θ.rescale fun _ ↦ (j b).1 • 1)
… (117 lignes en tout, 40 premières recopiées)
```

Nom donné : `intAlgPart` ; nom trouvé : `Data.Pair.intAlgPart` (cherché par le dernier composant).

**`Data.Pair.intAlgPart`** — sorte `def`, module `New.Exchange.AlgebraicPartDefs`, fichier `src/New/Exchange/AlgebraicPartDefs.lean`, lignes 252–255.

`#check` (coupé à trente lignes) :
```lean
Data.Pair.intAlgPart {P : Parameters} {D : Data P} {p : D.Pair} {n : Type} [Fintype n] (H : p.HasLiftRank n)
  (ϑ : D.TameChar) : ℂ
```
Commentaire de documentation :
```
The normalised value Mk · den² · ‖Ξ_ϑ‖² / Nm(Q)^(|n|−1), with Q the set of places of ϑ and
Mk = `Data.chosenGroupOrder`, den = `Data.Pair.denomBound`. 
```
Source (énoncé et preuve, 4 lignes) :
```lean
  252  /-- The normalised value Mk · den² · ‖Ξ_ϑ‖² / Nm(Q)^(|n|−1), with Q the set of places of ϑ and
  253  Mk = `Data.chosenGroupOrder`, den = `Data.Pair.denomBound`. -/
  254  noncomputable def intAlgPart : ℂ := ↑(D.chosenGroupOrder * p.denomBound ^ 2) * ‖trivialLift H
  255    ϑ‖ ^ 2 / ϑ.levelNorm ^ (Fintype.card n - 1)
```

Nom donné : `Data.exists_isFlat` ; nom trouvé : `Data.exists_isFlat`.

**`Data.exists_isFlat`** — sorte `thm`, module `New.Rows.Separation`, fichier `src/New/Rows/Separation.lean`, lignes 71–78.

`#check` (coupé à trente lignes) :
```lean
Data.exists_isFlat {P : Parameters} {D : Data P} (n : Type) [Fintype n]
  (hn : 4 ≤ Fintype.card n ∧ Fintype.card n ≤ D.t ∧ 2 ∣ Fintype.card n := by simp; grind)
  (χ : ↥(AutChar.tameChars ⋯.toFinset)) : ∃ p, (rankTwist p.ν n = (↑χ).1 ∧ p.ψ = (↑χ).2) ∧ p.IsFlat n
```
Commentaire de documentation :
```
Let n have even size 2z, 4 ≤ 2z ≤ t. A weight-0 character χ of U(1)(𝔸), tame at the chosen
places, equals ν·υ^z for a pair (ν, z) of parallel weight −z with the same tame part. 
```
Source (énoncé et preuve, 8 lignes) :
```lean
   71  /-- Let n have even size 2z, 4 ≤ 2z ≤ t. A weight-0 character χ of U(1)(𝔸), tame at the chosen
   72  places, equals ν·υ^z for a pair (ν, z) of parallel weight −z with the same tame part. -/
   73  lemma exists_isFlat n [Fintype n] (hn : 4 ≤ Fintype.card n ∧ Fintype.card n ≤
   74    D.t ∧ 2 ∣ Fintype.card n := by simp; grind) (χ : AutChar.tameChars D.finite_isChosen.toFinset) :
   75    ∃ p : D.Pair, (rankTwist p.ν n = χ.1.1 ∧ p.ψ = χ.1.2) ∧ p.IsFlat n := ⟨⟨_, _, _, Fintype.card
   76    n / 2, by simpa using! χ.2.1.mul (hasWeight_upsilonU1_pow _).inv, by simp_all [χ.2.2], by
   77      grind, fun _ ↦ le_rfl, fun _ ↦
   78    .trans (mod_cast by lia) (D.le_of_hasLogBound : ↑D.t ≤ _)⟩, by simp [rankTwist]; lia⟩
```

Nom donné : `ratio (celui de Data.Pair)` ; nom trouvé : `Data.Pair.ratio` (cherché par le dernier composant). 1 seul candidat par le dernier composant `ratio`.

**`Data.Pair.ratio`** — sorte `def`, module `New.Exchange.LValueRatio`, fichier `src/New/Exchange/LValueRatio.lean`, lignes 45–48.

`#check` (coupé à trente lignes) :
```lean
Data.Pair.ratio {P : Parameters} {D : Data P} (p : D.Pair) (ϑ : D.TameChar) (s : ℤˣ := 1) : ℂ
```
Commentaire de documentation :
```
The ratio |L(z, (νϑ^s)⁻¹)| / |L(z, ν⁻¹)|, Euler factors removed at the chosen places above g in
both, and at Q in the numerator. 
```
Source (énoncé et preuve, 4 lignes) :
```lean
   45  /-- The ratio |L(z, (νϑ^s)⁻¹)| / |L(z, ν⁻¹)|, Euler factors removed at the chosen places above g in
   46  both, and at Q in the numerator. -/
   47  noncomputable def Data.Pair.ratio (p : D.Pair) (ϑ : D.TameChar) (s : ℤˣ := 1) := (‖(p.ν *
   48    ϑ.toAutChar ^ s.1)⁻¹.L ({w | D.IsChosen w} ∪ ϑ.Q) p.z‖ / ‖p.ν⁻¹.L {w | D.IsChosen w} p.z‖ : ℂ)
```

#### 2.4 Formes de comparaison

Nom donné : `rank_bounds_card_bigIndex` ; nom trouvé : `Data.rank_bounds_card_bigIndex` (cherché par le dernier composant).

**`Data.rank_bounds_card_bigIndex`** — sorte `thm`, module `New.Exchange.GridModuli`, fichier `src/New/Exchange/GridModuli.lean`, lignes 59–61.

`#check` (coupé à trente lignes) :
```lean
Data.rank_bounds_card_bigIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  6 * D.r ≤ D.n D.m ∧
    100 * D.m + 9 < D.k ∧
      D.r + 1 = D.k + D.m ∧
        D.t = 5 * D.r ∧ Fintype.card D.RowIndex = D.r ∧ Fintype.card (Data.BigIndex j) = D.r + 9 * D.m + 1
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 3 lignes) :
```lean
   59  lemma rank_bounds_card_bigIndex : 6 * D.r ≤ D.n D.m ∧ 100 * D.m + 9 < D.k ∧ D.r + 1 = D.k + D.m ∧
   60    D.t = 5 * D.r ∧ Fintype.card D.RowIndex = D.r ∧ Fintype.card (BigIndex j) = D.r + 9 * D.m + 1 :=
   61    ⟨D.nat_le_of_hasLogBound, D.nat_lt_of_hasLogBound, by grind⟩
```

Nom donné : `card_detIndex` ; nom trouvé : `Data.card_detIndex` (cherché par le dernier composant).

**`Data.card_detIndex`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 189–192.

`#check` (coupé à trente lignes) :
```lean
Data.card_detIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) =
      (Finset.range (Fintype.card (Data.BigIndex j))).sum ((Data.untwistedAuxPair j).colsPlus τ) ∧
    Fintype.card (Data.DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 4 lignes) :
```lean
  189  lemma card_detIndex τ : card (DetIndex j τ) = (range (card (BigIndex j))).sum
  190    ((untwistedAuxPair j).colsPlus τ) ∧ card (DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h :=
  191    ⟨by simp [← sum_range]; rw [eq_comm, eventually_constant_sum (N := D.posRank j + 1),
  192    sum_range_succ] <;> grind, by grind [card_detIndex_add_bigCharExp j τ, mul_le_mul_left j.2.2 D.h]⟩
```

Nom donné : `hookNumber_le` ; nom trouvé : `hookNumber_le`.

**`hookNumber_le`** — sorte `thm`, module `Lib.GLn.SchurModule.Hook`, fichier `src/Lib/GLn/SchurModule/Hook.lean`, lignes 111–119.

`#check` (coupé à trente lignes) :
```lean
hookNumber_le {Φ : Type} [Fintype Φ] {κ : Φ → ℕ → ℕ} {N : Φ → ℕ} {L : ℕ}
  (h : ∑ τ, ∑ h ∈ Finset.range (N τ), h * κ τ h ≤ L) : hookNumber κ N ≤ (↑L ^ L) ^ 3
```
Commentaire de documentation :
```
If Σ_τ Σ_{h<N_τ} h·κ_τ(h) ≤ L, then the hook number attached to κ and N is at most L^{3L}. 
```
Source (énoncé et preuve, 9 lignes) :
```lean
  111  /-- If Σ_τ Σ_{h<N_τ} h·κ_τ(h) ≤ L, then the hook number attached to κ and N is at most L^{3L}. -/
  112  lemma hookNumber_le (h : ∑ τ, ∑ h ∈ range (N τ), h * κ τ h ≤ L) : hookNumber κ N ≤ (L ^ L) ^ 3 := by
  113    have k := (le_of_dvd (by grind) <| @prod_factorial_dvd_factorial_sum · · ·)
  114    simp_rw [hookNumber, highestPoly, tableauPoly, minor, det_apply, prod_univ_sum, prod_smul,
  115      of_apply, X, ← monomial_sum_one, LinearMap.map_sum₂, map_sum, smul_monomial,
  116      fockPairing_monomial, coeff_monomial, prod, mul_ite_zero]
  117    grw [ite_le_sup, le_abs_self (_ • _ * _), k]; simp [↓← degree_apply, -prod_const, -cast_prod,
  118      Fintype.card_perm, Units.smul_def, abs_prod]; repeat grw [k]
  119    grw [← cast_pow, ← factorial_le_pow, ← h]; simp [sum_range, pow_succ, mul_comm]
```

Nom donné : `smallHookNumber` ; nom trouvé : `smallHookNumber`.

**`smallHookNumber`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 15–17.

`#check` (coupé à trente lignes) :
```lean
smallHookNumber {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : ℤ
```
Commentaire de documentation :
```
The hook number (`hookNumber`) of the weight k⁻ of the auxiliary pair `Data.untwistedAuxPair`,
taken in the rank of V° at every infinite place. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
   15  /-- The hook number (`hookNumber`) of the weight k⁻ of the auxiliary pair `Data.untwistedAuxPair`,
   16  taken in the rank of V° at every infinite place. -/
   17  abbrev smallHookNumber := hookNumber (untwistedAuxPair j).colsMinus (rankAt D.SmallIndex)
```

Nom donné : `Data.card_stdClasses_le_exp_mul_log` ; nom trouvé : `Data.card_stdClasses_le_exp_mul_log`.

**`Data.card_stdClasses_le_exp_mul_log`** — sorte `thm`, module `New.Columns.SizeEstimates`, fichier `src/New/Columns/SizeEstimates.lean`, lignes 62–73.

`#check` (coupé à trente lignes) :
```lean
Data.card_stdClasses_le_exp_mul_log {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (G : ℕ) [NeZero G] (hn : Fintype.card n ≤ 2 * D.n D.m) (h : principalLevel n ↑G ≤ K) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 29 * (1 + Real.log ↑G))
```
Commentaire de documentation :
```
Let G ≥ 1 be an integer and n an index set of size at most 2𝗇_m. If K contains the principal
level K(G), then I_n has at most exp(x^29(1 + log G)) classes at level K. 
```
Source (énoncé et preuve, 12 lignes) :
```lean
   62  /-- Let G ≥ 1 be an integer and n an index set of size at most 2𝗇_m. If K contains the principal
   63  level K(G), then I_n has at most exp(x^29(1 + log G)) classes at level K. -/
   64  lemma card_stdClasses_le_exp_mul_log (G : ℕ) [NeZero G] (hn : Fintype.card n ≤ 2 * D.n D.m) (h :
   65    principalLevel n G ≤ K) : Nat.card (StdClasses K) ≤ exp (D.x ^ 29 * (1 + .log G)) := by
   66    have : Fact ((G : 𝓞 D.E) ≠ 0) := ⟨out⟩
   67    have := FiniteIndex.mk (relIndex_ne_zero_of_isLevel _ ∘ relIndex_eq_zero_of_le_left h)
   68    grw [card_le_card_of_surjective _ (surjective_doubleCoset_mk_mul _ (Kf ..) K), card_prod, ← index,
   69      ← relIndex, relIndex_le_of_le_left h, relIndex_principalLevel_le, Ideal.absNorm_span_natCast,
   70      RingOfIntegers.rank, finrank_eq_two_mul_card_infinitePlace,
   71      card_classes_le P.cycloConductor_mem_different, shortBasisConst, hn, hn, ← le_exp_of_log_le] <;>
   72      simp [-cast_add, NeZero.one_le, NeZero.pos, ne, log_mul, mul_add, ← mul_assoc]
   73    gcongr <;> use D.le_of_hasLogBound
```

Nom donné : `DividedSplitting.loss` ; nom trouvé : `DividedSplitting.loss`. trouvé tel quel ; même trois candidats par le dernier composant que `loss` ci-dessus.

**`DividedSplitting.loss`** — sorte `def`, module `New.Rows.CartanIntegrality`, fichier `src/New/Rows/CartanIntegrality.lean`, lignes 17–20.

`#check` (coupé à trente lignes) :
```lean
DividedSplitting.loss {E r n N m a : Type} [Field E] [CMType E] [Fintype r] [Fintype n] [Fintype N] [Fintype m]
  [Fintype a] {O : AuxPair E r n} {z : r ↪ m} (V : DividedSplitting N m a O z) : ℕ
```
Commentaire de documentation :
```
The exponent ∑_τ (|a|·∑_{h<|N|} k⁺(τ, h) + |m|·∑_{h<|m|} k⁻(τ, h)), for the index sets a, N,
m of the splitting and the weights k⁺, k⁻ of O. 
```
Source (énoncé et preuve, 4 lignes) :
```lean
   17  /-- The exponent ∑_τ (|a|·∑_{h<|N|} k⁺(τ, h) + |m|·∑_{h<|m|} k⁻(τ, h)), for the index sets a, N,
   18  m of the splitting and the weights k⁺, k⁻ of O. -/
   19  noncomputable def loss := ∑ τ, (#(univ.map V.dividedEmb) * (range (card N)).sum (O.colsPlus τ) +
   20    card m * (range (card m)).sum (O.colsMinus τ ·))
```

Nom donné : `untwistedAuxPair` ; nom trouvé : `Data.untwistedAuxPair` (cherché par le dernier composant).

**`Data.untwistedAuxPair`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 93–94.

`#check` (coupé à trente lignes) :
```lean
Data.untwistedAuxPair {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : AuxPair D.E D.RowIndex (D.RowIndex ⊕ Fin D.t)
```
Commentaire de documentation :
```
The j-th auxiliary pair `Data.auxPair` at the trivial twist. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   93  /-- The j-th auxiliary pair `Data.auxPair` at the trivial twist. -/
   94  abbrev untwistedAuxPair := D.auxPair .one j
```

Nom donné : `comparisonForm` ; nom trouvé : `comparisonForm`.

**`comparisonForm`** — sorte `def`, module `New.Rows.ComparisonForms`, fichier `src/New/Rows/ComparisonForms.lean`, lignes 65–75.

`#check` (coupé à trente lignes) :
```lean
comparisonForm {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) :
  Data.Tables j →ₗ[ℂ] (D.auxPair ϑ.toTameChar ↑j).FormV
```
Commentaire de documentation :
```
The linear map sending a table ζ to g^loss ∑_{(i,c)} of the class sum over h, level
`rowFixingLevel`, of the point forms `DividedSplitting.productForm` of conj(β₁·yQ_i(h))·ζ(i, c)
(β₁ = `lineScale`, yQ_i = `Data.lineMultiplier` ϑ j i, g = `Data.gProd`, loss =
`DividedSplitting.loss`) at
(h, c). 
```
Source (énoncé et preuve, 11 lignes) :
```lean
   65  /-- The linear map sending a table ζ to g^loss ∑_{(i,c)} of the class sum over h, level
   66  `rowFixingLevel`, of the point forms `DividedSplitting.productForm` of conj(β₁·yQ_i(h))·ζ(i, c)
   67  (β₁ = `lineScale`, yQ_i = `Data.lineMultiplier` ϑ j i, g = `Data.gProd`, loss =
   68  `DividedSplitting.loss`) at
   69  (h, c). -/
   70  @[simps -isSimp] def comparisonForm : Tables j →ₗ[ℂ] (D.auxPair ϑ j).FormV where
   71    toFun ζ := (D.gProd ^ (splittingV j ϑ).loss : ℂ) • ∑ b, stdClassSum (rowFixingLevel _ ((splittingV
   72      j ϑ).stackOverGenScalar b.1.1) (splittingV j ϑ).fixedEmb) fun h ↦ (splittingV j ϑ).productForm
   73      (glueLattice j ϑ b.1) (h, b.2.out) (star ((lineScale j).1 • lineMultiplier ϑ j b.1 h)) (ζ b)
   74    map_add' := by simp [↓classAut_rowFixingLevel_eq_bot]
   75    map_smul' a := by simp [↓classAut_rowFixingLevel_eq_bot, smul_comm a, ← smul_sum]
```

#### 2.5 Multiplicateurs de ligne

Nom donné : `exists_denom_linePolyCoords` ; nom trouvé : `Data.exists_denom_linePolyCoords` (cherché par le dernier composant).

**`Data.exists_denom_linePolyCoords`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 245–272.

`#check` (coupé à trente lignes) :
```lean
Data.exists_denom_linePolyCoords {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  ∃ d ≤ 31 * D.m * ∑ τ, Fintype.card (Data.DetIndex j τ),
    ∃ H,
      0 < H ∧
        H ≤ (↑d ^ d) ^ 3 ∧
          ∀ (i : D.LineChoice) (Y : Matrix D.FlatIndex D.FlatIndex (P.E D.s))
            (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus),
            have Q := H • Data.linePolyCoords j i Y l;
            (∀ (c : ℂ), c ≠ 0 → (MvPolynomial.aeval fun x => c • MvPolynomial.X x) Q = c ^ d • Q) ∧
              ∀ (A : Subring ℂ),
                (∀ (τ : NumberField.InfinitePlace (P.E D.s)) (a b : D.FlatIndex), (Φ τ) (Y a b) ∈ A) →
                  Q ∈ (MvPolynomial.map A.subtype).range
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m there are d ≤ 31m·∑_τ |`Data.DetIndex` j τ| and an integer 0 < H ≤ d^{3d} such
that every H·`Data.linePolyCoords` is homogeneous of degree d, with coefficients in any subring of ℂ
containing all τ(Y_ab). 
```
Source (énoncé et preuve, 28 lignes) :
```lean
  245  /-- For 1 ≤ j ≤ m there are d ≤ 31m·∑_τ |`Data.DetIndex` j τ| and an integer 0 < H ≤ d^{3d} such
  246  that every H·`Data.linePolyCoords` is homogeneous of degree d, with coefficients in any subring of ℂ
  247  containing all τ(Y_ab). -/
  248  lemma exists_denom_linePolyCoords : ∃ d ≤ 31 * D.m * ∑ τ, card (DetIndex j τ), ∃ H : ℤ, 0 < H ∧ H ≤
  249    (d ^ d) ^ 3 ∧ ∀ i Y l,
  250    let Q := H • linePolyCoords j i Y l; (∀ c ≠ (0 : ℂ), aeval (c • .X ·) Q = c ^ d • Q) ∧
  251    ∀ A : Subring ℂ, (∀ τ a b, Φ τ (Y a b) ∈ A) → Q ∈ (MvPolynomial.map A.subtype).range := by
  252    obtain ⟨J, K, a, -, c, -⟩ :=
  253      exists_dual_isometry (κ := (untwistedAuxPair j).colsPlus) (rowPos (BigIndex j)) _ rfl (by tauto)
  254    have b i Y := congr((Kᵀ * $(c ▸ weylGram_mul_fockPairing) * Jᵀ)ᵀ • linePolyCoords j i
  255      Y); simp [← Matrix.mul_assoc, a, mul_smul, ↓Kᵀ.mul_smul, weylGram_isSymm.eq,
  256      Int.cast_smul_eq_zsmul, -zsmul_eq_mul, -card_sum] at b
  257    refine ⟨∑ τ, ∑ h ∈ range (card (BigIndex j)), (card (BigIndex j) - h) *
  258      (untwistedAuxPair j).colsPlus τ h, ?_, _, hookNumber_pos, hookNumber_le (sum_mono fun _ ↦ ?_),
  259      fun i Y l ↦ ⟨fun c h ↦ ?_, fun A hA ↦ (_root_.prod_mem fun τ _ ↦ _root_.prod_mem fun k _ ↦
  260      IsIntMatrix.det_mem fun a b ↦ ?_ : _ ∈ (MvPolynomial.map (MvPolynomial.map
  261      A.subtype)).range.comap inFirstCols.1).elim fun F e ↦ congr($(b ..) l ∈ _).mp (_root_.sum_mem
  262      fun k _ ↦ zsmul_mem (coord_mem_of_coeff_mem (MvPolynomial.map A.subtype).range.toAddSubgroup 0
  263      (by simpa using e ▸ toPoly_linePolyCoords ..) (by simp [coeff_map]) _) _)⟩⟩
  264    simp [↓card_detIndex, mul_sum]; gcongr 2; grind [Nat.mul_lt_mul_right]
  265    grw [range_mono le_self_add, ← sum_flip]; grind only [sum_range_succ]
  266    simpa [schur_smul, Pi.smul_def, ↓card_detIndex, *, -detRows, sum_range, ← prod_pow_eq_pow_sum,
  267      pow_mul, pow_sub_of_lt, ← eq_inv_smul_iff₀, smul_smul, ← division_def, div_pow, inv_mul_eq_div,
  268      prod_ne_zero_iff] using congr(_ * $(twoSidedSubst_firstColsCoord (c • 1) 1
  269      (twoSidedSubst_stackedDetProd _ (detRows j i Y) ..) _ l))
  270    cases a <;> simp [inFirstCols] <;> obtain b := posEquiv j b
  271    refine ⟨C (C ⟨_, ?_⟩), by simp; rfl⟩; revert k b; simp [apply_ite, hA]
  272    cases b; exacts [⟨_, map_X ..⟩, ⟨C (.X _), by simp; rfl⟩]
```

Nom donné : `weylNormSq_linePolyCoords_le` ; nom trouvé : `Data.weylNormSq_linePolyCoords_le` (cherché par le dernier composant).

**`Data.weylNormSq_linePolyCoords_le`** — sorte `thm`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 198–238.

`#check` (coupé à trente lignes) :
```lean
Data.weylNormSq_linePolyCoords_le {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (i : D.LineChoice)
  (Y : Matrix D.FlatIndex D.FlatIndex D.E) (φ : ℂ →+* ℂ)
  (z : NumberField.InfinitePlace D.E × Data.BigIndex j × Data.LPlusIndex j → ℂ) :
  have y := ⇑φ ∘ ⇑(MvPolynomial.eval z) ∘ Data.linePolyCoords j i Y;
  (toPoly (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus) y =
      (MvPolynomial.map (φ.comp (MvPolynomial.eval z)))
        (inFirstCols (stackedDetProd (Data.posEquiv j) (Data.detRows j i Y))) ∧
    (((∀ (τ : NumberField.InfinitePlace D.E) (a b : D.FlatIndex), ‖φ ((Φ τ) (Y a b))‖ ≤ ↑D.gProd ^ 4) ∧
        ∀ (x : NumberField.InfinitePlace D.E × Data.BigIndex j × Data.LPlusIndex j), ‖φ (z x)‖ ≤ ↑D.gProd ^ 4) →
      weylNormSq y ≤ ↑(D.gProd ^ 9) ^ (31 * D.m * ∑ τ, Fintype.card (Data.DetIndex j τ)))
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m, specialising the coordinates `Data.linePolyCoords` by z and φ: ℂ → ℂ gives a
vector y whose polynomial is the specialised determinant product. If all |φτ(Y_ab)| and |φ(z_x)| are
at most g⁴, then ‖y‖² ≤ (g⁹)^{31m·Σ_τ #`Data.DetIndex` j τ}. 
```
Source (énoncé et preuve, 41 lignes, quarante premières) :
```lean
  198  /-- For 1 ≤ j ≤ m, specialising the coordinates `Data.linePolyCoords` by z and φ: ℂ → ℂ gives a
  199  vector y whose polynomial is the specialised determinant product. If all |φτ(Y_ab)| and |φ(z_x)| are
  200  at most g⁴, then ‖y‖² ≤ (g⁹)^{31m·Σ_τ #`Data.DetIndex` j τ}. -/
  201  lemma weylNormSq_linePolyCoords_le z : let y := φ ∘ eval z ∘ linePolyCoords j i Y; toPoly _ _ y =
  202      .map (φ.comp (eval z)) (inFirstCols (stackedDetProd (posEquiv j) (detRows j i Y))) ∧
  203      (((∀ τ a b, ‖φ (Φ τ (Y a b))‖ ≤ D.gProd ^ 4) ∧ ∀ x, ‖φ (z x)‖ ≤ D.gProd ^ 4) → weylNormSq y ≤
  204      ↑(D.gProd ^ 9) ^ (31 * D.m * ∑ τ, card (DetIndex j τ))) := by
  205    clear_aux_decl; refine (?_ : HasWeightNormLe ..).elim fun ξ h ↦ (?_ : _ ∘ _ = ξ) ▸ h
  206    simp_rw [stackedDetProd, map_prod, Fintype.card_eq_sum_ones, mul_sum, ← prod_pow_eq_pow_sum]
  207    convert HasWeightNormLe.prod (n := BigIndex j) fun τ _ ↦ .prod (κ := fun l : DetIndex j τ ↦
  208      Pi.single τ (Pi.single (l.elim (·.1) fun _ ↦ D.posRank j) 1)) fun l _ ↦ ?_
  209    simp [funext_iff, Fintype.sum_sigma, sum_fin_eq_sum_range, ← mem_range]
  210    grind; generalize e : l.elim .. = h
  211    have ⟨H, A, B⟩ : h ≤ D.posRank j ∧ D.posRank j - h ≤ j ∧
  212      h < card (BigIndex j) := by simp; grind [Fin, Sigma]
  213    let E := ((finSumFinEquiv.trans (finCongr (Nat.add_sub_of_le H))).symm.sumCongr
  214      (.refl (LPlusIndex j))).trans (.sumAssoc ..)
  215    let Z :=
  216      of (φ <| (detRows j i Y τ l).fromRows (fromCols 0 (of (z ⟨τ, ·, ·⟩))) · <| E.symm <| .inr ·)
  217    choose Y γ d b using exists_det_fromCols ((posEquiv j).trans E) Z
  218    use γ • weylEval _ _ fun (x, i) ↦ (List.ofFn (Yᵀ (.inr x.2)))[i]!, funext fun x ↦
  219      .symm (.trans (by
  220      simp [stackedDet, AlgHom.map_det, RingHom.map_det]
  221      refine det_eq_of_eq_det_one_mul (fromBlocks 1 0 (of fun u a ↦
  222        ite (h + a < D.posRank j) (x (⟨τ, u⟩, h + a)) 0) 1) (by simp) (Matrix.ext fun a ↦
  223        (reindex_equiv ((posEquiv j).trans E).symm).1.2 ?_)
  224      cases l <;> cases a <;> simp [Z] at e ⊢ <;> simp +contextual [E, inFirstCols, e, Fin.cast]
  225      all_goals first | lia | intro b; rw [univ.sum_eq_single ⟨b, by grind⟩] <;> clear * - <;> grind)
  226      ((d (fromRows 0 (of (x ⟨⟨τ, ·⟩, ·⟩)))).trans ?_))
  227    refine fun q ↦ .trans ?_ (b.trans (by
  228      grw [norm_det_le_norm_pow, l2_opNorm_conjTranspose_mul_self, ← sq,
  229        l2_opNorm_le_of_apply (M := D.gProd ^ 4)
  230        (by cases l <;> simp [Z, E, apply_ite, q, NeZero.one_le, one_le_pow₀])]; norm_cast
  231      simp; exact pow_le_pow (by grw [A, Nat.sub_le, j.2.2]; exact D.nat_le_of_hasLogBound)
  232        D.nat_le_of_hasLogBound (by grw [A, Nat.sub_le, j.2.2]; grind)))
  233    grw [weylNormSq_smul, weylNormSq, re_le_norm,
  234      ← norm_det_le_norm_det_of_posSemidef (posSemidef_self_mul_conjTranspose
  235      Y.toCols₂) (by convert Y.toCols₁.posSemidef_self_mul_conjTranspose; ext; simp)]
  236    iterate 2 simp [star_weylEval, weylKernel, highestPoly, tableauPoly, minor, det_apply,
  237      rowSubst, ↓det_transpose, Fin.val_eq_val _ ⟨h, B⟩, -sum_sum_type, @sum_sum_type (Fin _)]
… (41 lignes en tout, 40 premières recopiées)
```

Nom donné : `exists_modKernel_integral_bound` ; nom trouvé : `exists_modKernel_integral_bound`.

**`exists_modKernel_integral_bound`** — sorte `thm`, module `New.Rows.MemberKernels`, fichier `src/New/Rows/MemberKernels.lean`, lignes 138–167.

`#check` (coupé à trente lignes) :
```lean
exists_modKernel_integral_bound (L N : Type) [Fintype L] [Fintype N] {P : Parameters} (D : Data P) (d : ℕ) :
  ∃ c,
    c ≠ 0 ∧
      ∀ {a b : AutChar D.E} {ea eb : NumberField.InfinitePlace D.E → ℤ}
        {ψ ψ' : (w : FinPlace D.E) → MulChar (ResField w) ℂ} (𝔪 : Modulus D.E) (q : ℕ) (Ψ : Matrix N L 𝔪.ResRing → ℂ),
        a.HasWeight ea ψ →
          b.HasWeight eb ψ' →
            ↑(q * D.gProd ^ 2) ∈ 𝔪.ideal →
              (∀ (x : Matrix N L 𝔪.ResRing), Ψ x ∈ integralAway q) →
                ∀ (Q : MvPolynomial (NumberField.InfinitePlace D.E × N × L) ℂ) (g : Gf D.E L) (h : Gf D.E N),
                  (∀ (c : ℂ), c ≠ 0 → (MvPolynomial.aeval fun x => c • MvPolynomial.X x) Q = c ^ d • Q) →
                    have v := c * modKernelI (stdSpace D.E L) a b 𝔪 Ψ Q (1, g) h;
                    (∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p],
                        p.Coprime q →
                          g ∈ integralAbove L p →
                            h ∈ integralAbove N p → Q ∈ (MvPolynomial.map embValRing.subtype).range → ‖ιₚ v‖ ≤ 1) ∧
                      (Fintype.card L ≤ 40 * D.k →
                        Fintype.card N ≤ 40 * D.k →
                          d ≤ D.gProd →
                            q = 1 →
                              ∀ (σ : ℂ ≃+* ℂ) (M : ℕ) (B : ℝ),
                                (∀ (σ : ℂ ≃+* ℂ) (x : Matrix N L 𝔪.ResRing), ‖σ (Ψ x)‖ ≤ ↑M) →
                                  (∀ (z : NumberField.InfinitePlace D.E × N × L → ℂ),
                                      (∀ (i : NumberField.InfinitePlace D.E × N × L), ‖σ (z i)‖ ≤ ↑D.gProd ^ 4) →
                                        ‖σ ((MvPolynomial.eval z) Q)‖ ≤ B) →
                                    ‖σ v‖ ≤ Real.exp D.x₁ * ↑M * B)
```
Commentaire de documentation :
```
For each d some c ≠ 0 serves all kernels θ of definite pairs with Q homogeneous of degree d, qg²
∈ 𝔪, Ψ integral off q: c·θ is p-integral for p ∤ q, Q and points integral at p; for q = 1, ranks ≤
40k, d ≤ g, |σ(c·θ)| ≤ exp(x₁)MB if M bounds all conjugates of Ψ and B bounds σQ on entries ≤ g⁴.

Crude denominators and conjugate bounds for theta jets. 
```
Source (énoncé et preuve, 30 lignes) :
```lean
  138  /-- For each d some c ≠ 0 serves all kernels θ of definite pairs with Q homogeneous of degree d, qg²
  139  ∈ 𝔪, Ψ integral off q: c·θ is p-integral for p ∤ q, Q and points integral at p; for q = 1, ranks ≤
  140  40k, d ≤ g, |σ(c·θ)| ≤ exp(x₁)MB if M bounds all conjugates of Ψ and B bounds σQ on entries ≤ g⁴.
  141  
  142  Crude denominators and conjugate bounds for theta jets. -/
  143  lemma exists_modKernel_integral_bound {P} (D : Data P) d : ∃ c ≠ 0, ∀ {a b ea eb ψ ψ'} 𝔪 q Ψ,
  144    a.HasWeight ea ψ → b.HasWeight eb ψ' → ↑(q * D.gProd ^ 2) ∈ 𝔪.ideal →
  145    (∀ x, Ψ x ∈ integralAway q) → ∀ Q g h, (∀ c ≠ (0 : ℂ), Q.aeval (c • X ·) = c ^ d • Q) →
  146    let v := c * modKernelI (stdSpace D.E L) a b 𝔪 Ψ Q (1, g) h; (∀ p [Fact p.Prime] [PadicPlace p],
  147    p.Coprime q → g ∈ integralAbove L p → h ∈ integralAbove N p → Q ∈ (MvPolynomial.map
  148    embValRing.subtype).range → ‖ιₚ v‖ ≤ 1) ∧ (card L ≤ 40 * D.k → card N ≤ 40 * D.k → d ≤ D.gProd →
  149    q = 1 → ∀ (σ : ℂ ≃+* ℂ) (M : ℕ) B, (∀ (σ : ℂ ≃+* ℂ) x, ‖σ (Ψ x)‖ ≤ M) → (∀ z, (∀ i, ‖σ (z i)‖ ≤
  150    D.gProd ^ 4) → ‖σ (Q.eval z)‖ ≤ B) → ‖σ v‖ ≤ exp D.x₁ * M * B) := by
  151    repeat constructor
  152    swap; introv ha hb hk hΨ hQ v; rw [← (?_ : _ = v)]
  153    use fun p _ _ hp hg hh ⟨_, k⟩ ↦ norm_jet_jetSeries_le_one ?_
  154      (pairWeil_mem_standardData ha hb (smul_vacuumDatum_mem_standardData hk hΨ hp) hg hh) k
  155    rintro l n hd rfl σ M B hM hB; have := (norm_nonneg _).trans (hB 0 (by simp))
  156    grw [map_smul, map_smul, map_smul, smul_eq_mul, map_mul, norm_mul,
  157      (P.norm_jet_le_of_isAdmissibleComb (isAdmissibleComb_vacuumDatum M
  158      hM) g h).1 Q d 0 this fun z R e ↦ by simpa [exp_nat_mul, field, mul_comm B, ↓hQ] using (
  159      comp_aeval_apply (σ.symm (exp R)⁻¹ • X ·) (aeval z) Q ▸ hB _ fun i ↦ le_of_sq_le_sq (by
  160        simp [field]; grw [(single_le_sum (by simp) (mem_univ i)).trans e, mul_comm]; gcongr
  161        nlinarith [add_one_le_exp R]; grw [hd]
  162        simpa [exp_log_eq_abs, bigOmega_pos.ne', ne] using D.le_of_hasLogBound) (by simp) :)]
  163    simp [mul_right_comm _ (M : ℝ), ← mul_assoc]
  164    grw [@card_eq_nat_card 𝔪.ResRing, 𝔪.card_resRing_le hk one_le, ← le_exp_of_log_le]
  165    simp [ne, log_mul]; norm_cast; grw [le_abs_self P.c, hd, l, n]; use D.le_of_hasLogBound
  166    swap; simp [↓hQ, ne, ← pairWeil_integrated_fin, ← mul_assoc]; rfl
  167    all_goals simp [ne]
```

Nom donné : `Data.card_stdClasses_le_exp` ; nom trouvé : `Data.card_stdClasses_le_exp`.

**`Data.card_stdClasses_le_exp`** — sorte `thm`, module `New.Columns.SizeEstimates`, fichier `src/New/Columns/SizeEstimates.lean`, lignes 75–79.

`#check` (coupé à trente lignes) :
```lean
Data.card_stdClasses_le_exp {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (h : principalLevel n (D.piGBar * D.π) ≤ K)
  (hn : Fintype.card n ≤ D.n D.m := by simpa using D.nat_le_of_hasLogBound) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 30)
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 5 lignes) :
```lean
   75  lemma card_stdClasses_le_exp (h : principalLevel n (D.piGBar * D.π) ≤ K) (hn : Fintype.card n ≤
   76    D.n D.m := by simpa using D.nat_le_of_hasLogBound) : Nat.card (StdClasses K) ≤ exp (D.x ^ 30) :=
   77    (D.card_stdClasses_le_exp_mul_log (D.gProd * D.N) (by lia) (by
   78    grw [← h, principalLevel_le_of_dvd]; simp [← piGBar_mul_star, ← π_mul_star, mul_dvd_mul])).trans
   79    (by simpa using D.le_of_hasLogBound)
```

Nom donné : `card_GL_le` ; nom trouvé : `card_GL_le`.

**`card_GL_le`** — sorte `thm`, module `Lib.Adelic.Unitary.CongruenceLevel`, fichier `src/Lib/Adelic/Unitary/CongruenceLevel.lean`, lignes 363–364.

`#check` (coupé à trente lignes) :
```lean
card_GL_le.{u_1, u_2} {n : Type u_2} [Fintype n] (R : Type u_1) [CommRing R] [Finite R] :
  Nat.card (GL n R) ≤ Nat.card R ^ Fintype.card n ^ 2
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 2 lignes) :
```lean
  363  lemma card_GL_le R [CommRing R] [Finite R] : Nat.card (GL n R) ≤ .card R ^ Fintype.card n ^ 2 :=
  364    (card_le_card_of_injective _ Units.val_injective).trans (by simp [Matrix, card_pi, sq, pow_mul])
```

Nom donné : `lineMultiplier` ; nom trouvé : `Data.lineMultiplier` (cherché par le dernier composant).

**`Data.lineMultiplier`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 176–183.

`#check` (coupé à trente lignes) :
```lean
Data.lineMultiplier {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) (i : Data.MemberIndex j)
  (h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex))
  (l : WeylIndexFam (fun x => Data.BigIndex j) (Data.untwistedAuxPair j).colsPlus) : ℂ
```
Commentaire de documentation :
```
Coordinate l at h: the theta constant of (I_j⁻, V″) times the class sum over c in U(I_{3m}) of
Ξ°(c)·θ^{L⁺,V″}[Φ_L, Q_l]((1, h♭, c), h), h♭ the class in i;
Ξ° = `carrierXi`, Φ_L = `lPlusDatum`, Q_l = coordinate l of `linePolyCoords`. 
```
Source (énoncé et preuve, 8 lignes) :
```lean
  176  /-- Coordinate l at h: the theta constant of (I_j⁻, V″) times the class sum over c in U(I_{3m}) of
  177  Ξ°(c)·θ^{L⁺,V″}[Φ_L, Q_l]((1, h♭, c), h), h♭ the class in i;
  178  Ξ° = `carrierXi`, Φ_L = `lPlusDatum`, Q_l = coordinate l of `linePolyCoords`. -/
  179  def lineMultiplier (i : MemberIndex j) h l :=
  180    modKernelI (stdSpace ..).neg (upsilonU1 ^ j.1) (bigChar ϑ j) (D.𝔪 ϑ 2)
  181    (Pi.single (inclMatrix _ (inl ∘ inr ∘ inl)) 1) 1 1 h * stdClassSum (Kf ..) fun c ↦ carrierXi D.m
  182    (twistedChi ϑ j) c * modKernelI (stdSpace ..) (bigChar ϑ j) (bigChar ϑ j) _ (lPlusDatum ϑ j i.1)
  183    ((linePolyCoords j i.2) l) (1, U.blockSumOne (1, U.blockSumOne (i.2.1.out, c))) h
```

### Étape 3 : les ensembles d'indices

| nom donné | nom trouvé |
|-|-|
| `Data.LiftIndex` | `Data.LiftIndex` |
| `Data.RowIndex` | `Data.RowIndex` |
| `Data.CarrierIndex` | `Data.CarrierIndex` |
| `Data.MemberIndex` | `Data.MemberIndex` |
| `BigIndex` | `Data.BigIndex` |
| `LPlusIndex` | `Data.LPlusIndex` |
| `detIndex (ou DetIndex)` | `Data.DetIndex` |
| `Data.GridIndex` | `Data.GridIndex` |

`detIndex` : aucun candidat par le dernier composant ; `DetIndex` : un seul, `Data.DetIndex`.

**`Data.LiftIndex`** (nom donné `Data.LiftIndex`) — sorte `def`, module `New.Seesaw.IndexTypes`, lignes 227–228.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.LiftIndex : {P : Parameters} → Data P → Set ℕ :=
fun {P} D => Set.Icc 1 D.m
```
Commentaire de documentation :
```
The natural numbers j with 1 ≤ j ≤ m, m the number of lifts; they index the lifts. 
```

**`Data.RowIndex`** (nom donné `Data.RowIndex`) — sorte `def`, module `New.Seesaw.IndexTypes`, lignes 265–267.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.RowIndex : {P : Parameters} → Data P → Type :=
fun {P} D => D.shape.BesselIndex
```
Commentaire de documentation :
```
The basis index set of Y₀: e₁, …, e_ϱ, the indices of X₀, the middle vector z, and e*₁, …,
e*_ϱ. 
```

**`Data.CarrierIndex`** (nom donné `Data.CarrierIndex`) — sorte `def`, module `New.Rows.LineCoordinates`, lignes 31–33.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.CarrierIndex : {P : Parameters} → Data P → Type :=
fun {P} D => Fin (2 * D.m) ⊕ Fin D.m
```
Commentaire de documentation :
```
The index set with 2m + m elements, in two blocks, of the space of signature (2m, m) on which
`carrierForm` lives. 
```

**`Data.MemberIndex`** (nom donné `Data.MemberIndex`) — sorte `def`, module `New.Rows.LineCoordinates`, lignes 123–126.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.MemberIndex : {P : Parameters} → {D : Data P} → ↑D.LiftIndex → Type :=
fun {P} {D} j => Matrix D.CarrierIndex (Data.BigIndex j) (D.untwistedModulus 2).ResRing × D.LineChoice
```
Commentaire de documentation :
```
The choices indexing the functions F♮: a matrix modulo M² with 3m rows and columns
`Data.BigIndex`, M the product of the places `Data.chosen`, and an element of `Data.LineChoice`. 
```

**`Data.BigIndex`** (nom donné `BigIndex`) — sorte `def`, module `New.Rows.LineCoordinates`, lignes 76–77.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.BigIndex : {P : Parameters} → {D : Data P} → ↑D.LiftIndex → Type :=
fun {P} {D} j => (D.RowIndex ⊕ Data.PadIndex j) ⊕ D.FlatIndex
```
Commentaire de documentation :
```
The index set of V″: the r indices of W_j, the padding `Data.PadIndex` and the indices of I♭. 
```

**`Data.LPlusIndex`** (nom donné `LPlusIndex`) — sorte `def`, module `New.Rows.LineCoordinates`, lignes 140–141.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.LPlusIndex : {P : Parameters} → {D : Data P} → ↑D.LiftIndex → Type :=
fun {P} {D} j => Fin (2 * D.m + (D.m - ↑j)) ⊕ D.FlatIndex ⊕ D.CarrierIndex
```
Commentaire de documentation :
```
The index set of the definite space L⁺ = I_{3m−j} ⊕ I_{6m+1} ⊕ I_{3m}. 
```

**`Data.DetIndex`** (nom donné `detIndex (ou DetIndex)`) — sorte `def`, module `New.Rows.LineCoordinates`, lignes 96–99.

`#print` (coupé à vingt lignes) :
```lean
@[reducible] def Data.DetIndex : {P : Parameters} →
  {D : Data P} → ↑D.LiftIndex → NumberField.InfinitePlace D.E → Type :=
fun {P} {D} j τ => (h : Fin (D.posRank ↑j)) × Fin ((Data.untwistedAuxPair j).colsPlus τ ↑h) ⊕ Fin D.reducedHalfGap
```
Commentaire de documentation :
```
The index set of determinants at τ: one for each column of length h < k+j−1 of the weight k⁺
of `Data.untwistedAuxPair`, and h′ (`Data.reducedHalfGap`) further ones. 
```

**`Data.GridIndex`** (nom donné `Data.GridIndex`) — sorte `def`, module `New.Exchange.GridParameters`, lignes 16–19.

`#print` (coupé à vingt lignes) :
```lean
protected def Data.GridIndex : {P : Parameters} → Data P → Bool → ℕ → ℕ → Type :=
fun {P} D z i j =>
  BlockIndex (BlockIndex (BlockIndex D.RowIndex Unit z.toNat) (Fin (D.t + z.toNat)) i) (Fin (D.t - z.toNat)) j
```
Commentaire de documentation :
```
The index set of the node (i, j): of V_{i,j}, rank r + (i+j)t, for z false; of Z_{j,i}, rank
r + 1 + i(t+1) + j(t−1), for z true. 
```

Déclarations écrites à la main de `graphe.tsv` dont le dernier composant commence par `card_` et contient `ndex` : **6**.

- `Data.card_detIndex` (`New.Rows.LineCoordinates`, lignes 189–192) :
```lean
Data.card_detIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) =
      (Finset.range (Fintype.card (Data.BigIndex j))).sum ((Data.untwistedAuxPair j).colsPlus τ) ∧
    Fintype.card (Data.DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h
```
- `Data.card_detIndex_add_bigCharExp` (`New.Rows.LineCoordinates`, lignes 136–138) :
```lean
Data.card_detIndex_add_bigCharExp {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) :
  Fintype.card (Data.DetIndex j τ) + Data.bigCharExp j = D.w (↑j) τ
```
- `Data.card_gridIndex` (`New.Exchange.GridParameters`, lignes 68–71) :
```lean
Data.card_gridIndex {j : ℕ} {P : Parameters} (D : Data P) {z : Bool} {i : ℕ} :
  Fintype.card (D.GridIndex z i j) = D.r + z.toNat + i * (D.t + z.toNat) + j * (D.t - z.toNat)
```
- `Data.card_gridIndex_le` (`New.Exchange.GridParameters`, lignes 146–147) :
```lean
Data.card_gridIndex_le {j : ℕ} {P : Parameters} (D : Data P) {z : Bool} {i : ℕ} (h : i ≤ D.m ∧ j ≤ D.m) :
  Fintype.card (D.GridIndex z i j) ≤ 2 * D.n D.m
```
- `Data.card_gridIndex_mod_two` (`New.Exchange.GridParameters`, lignes 105–106) :
```lean
Data.card_gridIndex_mod_two {P : Parameters} (D : Data P) (z : Bool) (i j : ℕ) :
  Fintype.card (D.GridIndex z i j) % 2 = if z = true then 0 else (i + j + 1) % 2
```
- `Data.card_rowIndex` (`New.Seesaw.IndexTypes`, lignes 272–274) :
```lean
Data.card_rowIndex {P : Parameters} (D : Data P) : Fintype.card D.RowIndex = D.r
```

## 3. Partie B : dans la copie

La copie `<volume>/essai_chaine/grh-compact/` existait, dans l'état laissé par l'essai précédent. `diff -rq` des deux `src` au départ : seuls `New/Data/Magnitudes.lean` (sonde corrigée et borne basse de m affaiblie) et `New/Main.lean` (`(by sorry)` à la ligne 167) différaient. Elle n'a donc pas été refaite. Espace libre sur le disque du volume : 337 Go.

### Étape 4 : l'inégalité de la dernière ligne

4.1. Seule modification, ligne 167 de `src/New/Main.lean` de la copie (`diff -u` contre le dossier vérifié ; `diff_main_etape4.txt`) :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Main.lean	2026-12-18 20:00:45.153901776 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Main.lean	2026-12-20 09:09:24.400495056 +0100
@@ -164,7 +164,7 @@
     _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp
       (-(1e6 * D.logX)) := by grw [star_inequality, w]
     -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`
-    _ ≤ _ := D'.le_of_hasLogBound (by grind)
+    _ ≤ _ := D'.le_of_hasLogBound (by trace_state; sorry)
 
 /-- The generalised Riemann hypothesis for Dirichlet L-functions, in half-plane form: for every
 N ≥ 1 and every Dirichlet character χ mod N, L(s, χ) ≠ 0 when Re s > 1/2, the pole s = 1 of the
```

4.2. Commande : `timeout 3600 lake --no-cache build +New.Main` (`essai.sh`), journal `<volume>/journaux/facteur_etape4.log`, code 0, 1 min 4 s. Un seul module construit (`⚠ [9839/9839] Built New.Main (58s)`). Les 9 838 autres travaux sont à jour, et `--no-cache` en rejoue les messages : 241 lignes « Replayed », dont les 12 marques de l'essai précédent, qui viennent toutes des fichiers `.olean` déjà là et non d'une nouvelle compilation.

4.3. Message : **`src/New/Main.lean:167:38`** (`info`), dans `eventually_primeError_le_rpow` (ligne 149, le seul avertissement « declaration uses `sorry` » de ce module : `src/New/Main.lean:149:6`). La colonne 38 est celle du `by` de `(by trace_state; sorry)`. État affiché, en entier (hypothèses et but) :
```
P : Parameters
ε : ℝ
h : 0 < ε / 6 ∧ ε < 1 / 100
D : Data P
H' : ↑(towerDeg D.s) / D.logB ≤ ↑(#D.thick)
left✝ : D.logX₁ = rexp (D.logX * (ε / 6))
l : (1e6 * D.logX) ^ 2 ≤ D.logX₁
e : log D.logB = ε * D.logX
W :
  1e6 * D.logX ∈
    {x |
      ∀ X ∈ Set.Icc 0 (rexp x),
        ∃ u ∈ Set.Icc x (x ^ 2), primeError P.d P.N₀ (rexp u) - X * primeError P.d 1 (rexp u) ≤ rexp (-x)}
x✝¹ : D.HasLogLower (↑(#D.thick)) ((11 * D.logX + if false = true then log D.logB / 5 else 0) + -log D.logB)
x✝ :
  1e12 * P.c ≤ log D.logB ∧
    100 * log D.logB ≤ D.logX ∧ 1e6 * D.logX ≤ D.logX₁ ∧ 1e6 * D.logX₁ ≤ D.logB ∧ 6 * log D.logX₁ ≤ log D.logB
u : ℝ
w : primeError P.d P.N₀ (rexp u) - ↑(towerDeg D.s) / ↑(#D.thick) * primeError P.d 1 (rexp u) ≤ rexp (-(1e6 * D.logX))
a : 1e6 * D.logX ≤ u
b : u ≤ (1e6 * D.logX) ^ 2
D' : Data P :=
  { logX := D.logX, logB := D.logB, logX₁ := u, s := D.s, m := D.m, r := D.r, s_le := ⋯, thick := D.thick, g := D.g,
    piG := D.piG, scale := ⋯, m_mem := ⋯, r_mem := ⋯, m_pow := ⋯, r_pow := ⋯, thick_eq_neg_one_mod := ⋯,
    three_term := ⋯, g_prime := ⋯, g_modEq_one := ⋯, dvd_g_sub_one := ⋯, g_injective := ⋯, g_mem := ⋯, norm_piG := ⋯,
    exists_prime_window := ⋯ }
this : D'.HasLogLower (↑(#D.thick)) ((11 * D'.logX + if false = true then log D'.logB / 5 else 0) + -log D'.logB)
⊢ (max
        ((↑2 * log D'.logB +
                ((11 * D'.logX + if true = true then log D'.logB / 5 + P.c else 0) +
                    (D'.logB + D'.logX + if true = true then 1 else 0) +
                  ↑3 * log D'.logB) +
              -if false = true then D'.logX / 2 + 2 else 2 * D'.logX / 5) +
            -(D'.logB + D'.logX + if false = true then 1 else 0) +
          -((11 * D'.logX + if false = true then log D'.logB / 5 else 0) + -log D'.logB))
        (-(1e6 * D.logX)) +
      if true = true then 1 else 0) <
    D.logX * (8 * ε + 2⁻¹ - 1)
```

### Étape 5 : la passe témoin

5.1. `src/New/Main.lean` de la copie remis par `cp -p` depuis le dossier vérifié ; `cmp` : identique.

5.2. Instance de m remise à l'origine dans `src/New/Data/Magnitudes.lean` de la copie : la ligne `instance : HasLogBound D u D.m (ite u (D.logX / 2 + 2) (2 * D.logX / 5)) := .of_mem_Icc _ _ D.m_mem` redevient `instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem` (remplacement exact d'une chaîne présente une seule fois). La sonde corrigée est gardée. `diff -u` contre le dossier vérifié : il ne reste que la sonde (`diff_temoin_magnitudes.txt`).
```diff
--- <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean	2026-12-18 20:00:45.147901614 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean	2026-12-20 09:10:45.114455624 +0100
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

5.3. Commande : `timeout 3600 lake --no-cache build` (`essai.sh`), journal `<volume>/journaux/essai_temoin.log`. Résultat : `Build completed successfully (9843 jobs).`, code 0, 13 min 15 s, **0 ligne `error`**.

5.4. Relevé (`releve.py` de l'essai précédent, sans changement, sur `essai_temoin.log` et la `src` de la copie ; sortie `sortie_releve_temoin.txt`). Règle : une marque = une ligne `info: … COMPARAISON TENDUE (…)` ; le but est le message `info` qui suit à la même position. Lignes contenant `COMPARAISON TENDUE` dans le journal : 1.
```
total : 1
par sonde : {'le_of_hasLogBound': 1}
par sous-dossier : {'Exchange': 1}
par déclaration : {'New/Exchange/RowsReached.lean : lemma Data.eq_zero_of_orthogonal_gridLevelForms': 1}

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
```

Le but ne contient aucune inconnue (`?`) ; le seul `?_` de l'extrait est dans la source, à la ligne 156.

Avertissements « declaration uses `sorry` » (lignes distinctes du journal) : **1**.
```
warning: src/New/Exchange/RowsReached.lean:142:6: declaration uses `sorry`
```

5.5. Attendu : une seule marque, dans `New/Exchange/RowsReached.lean`, ligne 159. **C'est le cas** : une marque, `RowsReached.lean:159:26`, sonde `le_of_hasLogBound`, dans `Data.eq_zero_of_orthogonal_gridLevelForms` (ligne 142), et c'est la seule déclaration qui utilise `sorry`. Rien n'a été corrigé.

### Étape 6 : pour finir

Dossier vérifié (`<volume>/journaux/facteur_etape6.log`, volume entier en lecture seule) :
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

real	1m7,670s
user	0m0,055s
sys	0m0,067s
```
Copie (hors conteneur) :
```
taille (du -sb) : 15078128659 octets ; du -sh : 15G
diff -rq src :
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
cmp Main.lean :
identique
```
La copie n'est pas supprimée. Son état actuel : `Main.lean` identique à l'original, instance de m d'origine, et seule la sonde corrigée reste dans `Magnitudes.lean`.


## 4. Programmes et fichiers d'appoint

- `<volume>/appoint/facteur/Facteur.lean` : commande `#appuis` (étape 1), texte complet ci-dessous.
- `<volume>/appoint/facteur/Facteur2.lean` : `#fiche` (même préambule, sans les `#appuis`) puis 43 appels `#fiche` et 8 `#print` (étapes 2 et 3). Il est engendré par une boucle shell, avec les noms trouvés.
- Hors conteneur (`<dossier de travail>/facteur/`) : `chercher_noms.py` (noms dans `graphe.tsv`), `listes_graphe.py` (citeurs de `Data.allowedLoss`, `card_…ndex`), le `grep` de l'étape 2.1, `releve.py` (relevé de la passe témoin, repris de l'essai précédent), et `ecrire_rapport.py` (ce rapport).
- Lanceurs : `verifie_ro.sh` (dossier vérifié, volume entier en lecture seule) et `essai.sh` (copie). Ce sont ceux des deux essais précédents.

Texte de `Facteur.lean` :
```lean
import Main
open Lean Meta Elab Command

set_option maxHeartbeats 0

def modDe (env : Environment) (n : Name) : Name :=
  ((env.getModuleIdxFor? n).map (fun i => env.header.moduleNames[i.toNat]!)).getD `ici

/-- Du dépôt : module dont le premier composant est `Lib`, `New`, `Main` ou `Statements`. -/
def duDepot (env : Environment) (n : Name) : Bool :=
  match (modDe env n).components with
  | r :: _ => r == `Lib || r == `New || r == `Main || r == `Statements
  | [] => false

def sorte : ConstantInfo → String
  | .defnInfo _ => "def" | .thmInfo _ => "thm" | .inductInfo _ => "induct"
  | .ctorInfo _ => "ctor" | .recInfo _ => "rec" | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot"

def AUTO : List String := ["rec", "recOn", "casesOn", "noConfusion", "noConfusionType", "below",
  "brecOn", "binductionOn", "ibelow"]

def dernier : Name → String
  | .str _ s => s
  | _ => ""

/-- Auxiliaire : un composant de nom qui commence par `_` ou par `match_` (même règle que
`#comparaisons`). -/
def estAux (n : Name) : Bool :=
  n.components.any fun c => match c with
    | .str _ s => s.startsWith "_" || s.startsWith "match_"
    | _ => false

/-- Écrite à la main (règle des rapports précédents) : du dépôt, une position dans la source,
dernier composant hors de `AUTO`, et pas auxiliaire. -/
def estMain (n : Name) : CoreM Bool := do
  let env ← getEnv
  if !duDepot env n || AUTO.contains (dernier n) || estAux n then return false
  return (← findDeclarationRanges? n).isSome

def CIBLES : List Name := [`Data.m, `Data.ϱ, `Data.n, `Data.LiftIndex, `Data.B₀, `Data.N,
  `Data.allowedLoss, `Data.loss]

def coupeLignes (s : String) (k : Nat) : String :=
  let ls := s.splitOn "\n"
  if ls.length ≤ k then s else "\n".intercalate (ls.take k) ++ s!"\n… ({ls.length} lignes en tout, coupé à {k})"

/-- Ce qu'affiche `#check n` (signature), coupé à `k` lignes. -/
def signature (n : Name) (k : Nat := 30) : MetaM String := do
  return coupeLignes (toString (← PrettyPrinter.ppSignature n).fmt) k

def fiche (n : Name) (k : Nat := 30) : MetaM String := do
  let env ← getEnv
  let some ci := env.find? n | return s!"@@FICHE {n}\tINTROUVABLE"
  let doc ← (findDocString? env n : IO _)
  let r ← findDeclarationRanges? n
  let l := (r.map (·.range.pos.line)).map toString |>.getD "?"
  let le := (r.map (·.range.endPos.line)).map toString |>.getD "?"
  return s!"@@FICHE {n}\t{sorte ci}\t{modDe env n}\tlignes {l}-{le}\n@@CHECK\n{← signature n k}\n@@DOC\n{doc.getD "(aucun)"}\n@@FINFICHE"

/-- `#appuis n` : les déclarations écrites à la main que cite le terme de preuve de n, en
traversant ses auxiliaires (constantes au nom auxiliaire citées, de proche en proche) ; puis
celles dont l'énoncé (le type) cite directement une des constantes de `CIBLES`. -/
elab "#appuis " id:ident : command => liftTermElabM do
  let env ← getEnv
  let n ← realizeGlobalConstNoOverloadWithInfo id
  let mut todo := #[n]; let mut vus : NameSet := {}
  let mut appuis : NameSet := {}
  while h : todo.size > 0 do
    let d := todo.back; todo := todo.pop
    if vus.contains d then continue
    vus := vus.insert d
    let some ci := env.find? d | continue
    let some v := ci.value? (allowOpaque := true) | continue
    for c in v.getUsedConstants do
      if estAux c then
        if !vus.contains c then todo := todo.push c
      else if c != n && (← estMain c) then appuis := appuis.insert c
  let tous := appuis.toList.toArray.qsort Name.lt
  let mut gardes : Array String := #[]
  for c in tous do
    let some ci := env.find? c | continue
    let cs := ci.type.getUsedConstants
    let cites := CIBLES.filter cs.contains
    if !cites.isEmpty then
      gardes := gardes.push s!"@@APPUI {c}\tcite : {cites}\n{← fiche c}"
  logInfo m!"@@DECL {n} : appuis directs écrits à la main {tous.size} ; gardés {gardes.size} ; déclarations parcourues {vus.size}\n@@LISTE {tous.toList}\n{"\n".intercalate gardes.toList}\n@@FINDECL"

elab "#fiche " id:ident : command => liftTermElabM do
  let n ← realizeGlobalConstNoOverloadWithInfo id
  logInfo m!"{← fiche n}"

-- contrôle : les huit constantes existent
#eval show CoreM Unit from do
  for c in CIBLES do IO.println s!"@@CIBLE {c} {(← getEnv).contains c}"

#appuis Data.sum_allowedLoss_mul_log_le
#appuis exists_isFitFamily
#appuis Data.heightLe_inv_ratio
#appuis normSqAt_comparisonForm_le
#appuis Data.lineMultiplier_integral_and_small
```

## 5. Ce qui n'a pas été fait, écarts, surprises

- **Tout a été fait.** Aucune relance, aucune erreur de construction, aucun dépassement de plafond.
- **Écarts à la marche à suivre :**
  - Étape 1, « écrite à la main » : seules les déclarations du dépôt (`Lib`, `New`, `Main`, `Statements`) comptent, comme dans `graphe.tsv`. Les déclarations de Mathlib citées par les preuves ne sont ni comptées ni recopiées.
  - Étape 1, « appuis directs » : seul le terme de preuve (la valeur) est lu, avec ses auxiliaires, pas l'énoncé de la déclaration elle-même. Par exemple, `Data.sum_allowedLoss_mul_log_le` n'a pas `Data.allowedLoss` parmi ses appuis : son énoncé le cite, mais pas son terme de preuve.
  - Étape 1, `Data.lineMultiplier_integral_and_small` : 26 appuis gardés, 25 recopiés en entier, le 26e seulement nommé.
  - Étape 2.1 : `grep` de la chaîne `allowedLoss` sans limite de mot, ce qui compte aussi `sum_allowedLoss_mul_log_le`. Avec `-w` : 9 lignes au lieu de 11. Les citations comptées sont celles du type et du corps tels que `graphe.tsv` les a relevées, sans traverser les auxiliaires.
  - Étape 2 : pour les citeurs de `Data.allowedLoss` (2.1) et pour les `card_…ndex` (étape 3), seuls le `#check` et le commentaire sont donnés, comme demandé, sans la source.
  - Étape 3, `#print` : pour un type défini comme une `def`, Lean affiche la définition. La coupe à vingt lignes s'applique à cette sortie.
  - Étape 4 : avec `--no-cache`, Lake rejoue les messages de tous les modules déjà construits. Le journal contient donc aussi les 12 marques de l'essai précédent, lues dans les `.olean` existants. Seul `New.Main` a été compilé.
  - Les fichiers d'appoint `Facteur.lean` et `Facteur2.lean` ont été écrits depuis l'hôte dans `<volume>/appoint/facteur/`, en dehors du dépôt cloné.
- **Ce qui surprend, montré sans être arrangé :**
  - Plusieurs noms donnés vivent dans un autre espace de noms : `norm_conj_intAlgPart_le` et `intAlgPart` sous `Data.Pair` ; `exists_factorisation_le`, `rank_bounds_card_bigIndex`, `card_detIndex`, `untwistedAuxPair`, `exists_denom_linePolyCoords`, `weylNormSq_linePolyCoords_le`, `lineMultiplier`, `BigIndex`, `LPlusIndex` et `DetIndex` sous `Data`. `detIndex`, en minuscule, n'existe pas.
  - Le dernier composant `loss` désigne trois déclarations à la main : `Data.loss` (l'une des huit constantes de l'étape 1, dans `New.Curve.LiveSum`), `DividedSplitting.loss` et `loss` (`New.Selmer.DeterminantBound`). La consigne ne laissait pas d'ambiguïté et les trois ont été distinguées.
  - Étape 4 : l'état de `Main.lean:167` est recopié tel que Lean l'affiche, avec une borne basse de m affaiblie (`if false = true then D'.logX / 2 + 2 else 2 * D'.logX / 5`). Il n'est pas évalué ici.
  - Étape 5 : la seule marque témoin, `RowsReached.lean:159:26`, est dans une tactique `first | exact D.le_of_hasLogBound | rfl | …`. Avec la sonde, l'alternative `exact` réussit par `sorry` au lieu d'échouer. On ne sait pas si, dans l'original, ce but était fermé par une autre alternative de la même ligne : ce n'est pas vérifié ici.


Ce rapport recopie les énoncés et les définitions par où le facteur m entre dans cinq comparaisons, et ce que la sonde signale à elle seule. Il ne dit pas pourquoi le ½ est le bon exposant.
