# Où la preuve a besoin que la chaîne ne dépasse pas √x

Rapport écrit le 19 décembre 2026 en suivant `chercher_la_borne_de_m_pour_claude_code.md`, parties A et B (la partie B sur le oui donné dans la conversation, avec une demande en plus : la sonde aussi dans `of_mem_Icc`).

## 1. État, bac à sable, durées, licence

État retrouvé avant la partie A (`<volume>/journaux/borne_etape0.log`) :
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

real	0m11,357s
user	0m0,048s
sys	0m0,033s
```
- Dépôt `lsernau/grh-lean`, dossier `grh-compact`. Licence : Apache 2.0 (fichiers `LICENSE` et `NOTICE` du dépôt : « Copyright 2026 Anthropic, PBC », « licensed under the Apache License, Version 2.0 »). Les extraits recopiés ici en dépendent.
- Image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 de la vérification ; podman sans droits d'administrateur ; `--network none` à chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise (seules `HOME`, `ELAN_HOME`, `PATH`, `LEAN_NUM_THREADS=8` sont posées dans le conteneur) ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `taskset -c 0-7`. Rien téléchargé ; aucune image tirée.
- Partie A : volume monté comme les fois précédentes ; `lake env` seulement, rien reconstruit.
- Partie B : le volume entier est monté **en lecture seule** (`-v grh_travail:/travail:ro`), et seul `<volume>/essai_chaine` est monté en écriture par-dessus (`--mount type=bind`, source = ce même dossier du volume). Podman 3.4.4 ne sait pas monter un sous-dossier d'un volume ; ce montage par-dessus est la façon retenue. Les contrôles de fin (étape 9) ont aussi été faits avec le volume en lecture seule. Un essai d'écriture dans le dossier vérifié a bien été refusé (« Read-only file system »).
- Lectures de sources et de `graphe.tsv` faites **hors du conteneur**, en lecture seule (programmes Python ci-dessous, lancés avec `python3 -I`).
- Durées : étape 0 11 s ; Lean de la partie A 5 s ; copie `cp -a` 2 min 10 s ; contrôle de la copie 41 s ; étape 7.1 1 min 57 s ; étape 7.2 56 s ; passe 1 5 min 30 s ; passe 2 9 min 0 s ; relevé 6 s ; fiches 6 s ; contrôle final 6 s.

## 2. Partie A

### Étape 1 : où le texte cite la borne de m

Sortie du programme `etape1.py` telle quelle (règles de compte en tête de chaque section). « Déclaration qui la contient » = dernière ligne précédente qui commence, en colonne 0, par un mot-clé de déclaration (règle textuelle).
```

### 1.1 Occurrences de m_mem (identifiant entier ; règle : précédé et suivi d'un caractère qui n'est pas d'identifiant)
total : 2

- New/Data/AdmissibleData.lean:31 — structure Data (ligne 22) — moitié d'après le texte : définition du champ (pas un usage)
   28:   piG : 𝓞 P.K
   29:   scale : 1e12 * P.c ≤ log logB ∧ 100 * log logB ≤ logX ∧ 1e6 * logX ≤ logX₁ ∧ 1e6 * logX₁ ≤ logB ∧
   30:     6 * log logX₁ ≤ log logB
   31>   m_mem : ↑m ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))
   32:   r_mem : ↑r ∈ Icc (exp (5 * logX)) (3 * exp (5 * logX))
   33:   m_pow : ∃ e, m = 2 ^ (e + 1) ∧ s = (e + 1) * 22
   34:   r_pow : ∃ e, r = 3 ^ (e + 1)

- New/Data/Magnitudes.lean:131 — instance (anonyme) (ligne 131) — moitié d'après le texte : les deux (le terme entier est passé, sans .1/.2/.left/.right)
  128: 
  129: instance : HasLogBound D u π (ite u 4 0) := by grind [two_le_pi, pi_le_four]
  130: 
  131> instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem
  132: 
  133: instance : HasLogBound D u D.r (5 * D.logX + ite u 3 0) := .of_mem_Icc _ _ D.r_mem
  134: 

### 1.2 Occurrences de m_pow (même règle)
total : 5

- New/Columns/JetExponentBound.lean:23 — lemma Data.IsServed.m_dvd_orderOf (ligne 21)
   20: infinite places (ℤ/N₁)^×. -/
   21: lemma Data.IsServed.m_dvd_orderOf [hq : Fact p.Prime] (h : D.IsServed p) :
   22:   D.m ∣ orderOf (D.placeOfInt (-p)) := by
   23>   obtain ⟨⟨⟩, i, _⟩ := D.m_pow, h
   24:   have := @two_pow_dvd_or_of_pow_eq_one (-p) _ D.s (orderOf_pos (D.placeOfInt (-p)))
   25:     (placeClass_placeOfInt (d := two_pow_dvd_N₁) (@isCoprime_N₀_of_not_dvd P 0 p _
   26:     (by grind [chiK_eq_one_of_dvd, Fact])).neg_left ▸ mod_cast by simp [← map_pow])

- New/Data/AdmissibleData.lean:33 — structure Data (ligne 22)
   30:     6 * log logX₁ ≤ log logB
   31:   m_mem : ↑m ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))
   32:   r_mem : ↑r ∈ Icc (exp (5 * logX)) (3 * exp (5 * logX))
   33>   m_pow : ∃ e, m = 2 ^ (e + 1) ∧ s = (e + 1) * 22
   34:   r_pow : ∃ e, r = 3 ^ (e + 1)
   35:   thick_eq_neg_one_mod {m} (d : m ∣ P.N₁ s) : m ∣ P.N₀ * 3 ^ (.log 3 s + 5) → ∀ σ ∈ thick, P.placeClass d σ = -1
   36:   three_term : let φ := P.placeClass P.two_pow_dvd_N₁; ∀ i j, 0 < i → i < j → j ≤ 324 * s →

- New/Data/Magnitudes.lean:30 — lemma m_even (ligne 30)
   27: lemma r_odd : Odd D.r := by grind [D.r_pow]
   28: 
   29: /-- The number m of the data is even. -/
   30> lemma m_even : Even D.m := by grind [D.m_pow]
   31: 
   32: attribute [grind! .] c_ge r_odd m_even
   33: 

- New/Data/Magnitudes.lean:149 — instance (anonyme) (ligne 148)
  146: instance : HasLogBound D u D.t (5 * D.logX + ite u 8 0) := t.eq_1 D ▸ .of_mem_Icc
  147: 
  148: instance [HasLogBound D u (D.m ^ 22) l] :
  149>   HasLogBound D u (ofNat(2) ^ D.s) l := by cases D.m_pow; simp_all [pow_mul]
  150: 
  151: instance : HasLogBound D u (towerDeg D.s) (11 * D.logX + ite u (D.logB.log / 5) 0) := by
  152:   have := D.hasLogUpper_of_le (pow_log_le_add_one 3 D.s); rw [towerDeg, pow_add]; exact .of_mem_Icc

- New/Trace/GoodFormTransfer.lean:79 — lemma trace_heckeOnGood_eq (ligne 56)
   76:     inner_sum, inner_smul_right, univ.sum_comm, ← mul_sum, -MulMemClass.coe_mul]
   77:   congr! 5 with q _ g h k
   78:   let ⟨i, hi⟩ : ∃ i, Irreducible (g i).1.charpoly := by contrapose! h; simp [e₀, tupleIdem, ← c, h]
   79>   refine (Space.exists_trace_eq (h := k.1 * _) (B := D.h₂) (by cases D.m_pow; simp [towerDeg,
   80:     P.card_infinitePlace_E, parity_simps, *]) (finrank_eq_two_mul_card_infinitePlace D.E ▸
   81:     D.nat_le_of_hasLogBound) ?_ _ D.h D.le_of_hasLogBound).elim fun _ Z ↦ by
   82:     simp at Z; erw [Z, Z] <;> apply_rules [isCuspKernel_paramW]

r_mem : 2 occurrence(s) : New/Data/AdmissibleData.lean:32, New/Data/Magnitudes.lean:133

s_le : 2 occurrence(s) : New/Data/AdmissibleData.lean:25, New/Data/Magnitudes.lean:25

### 1.3 Appels de le_of_hasLogBound dans src/New
règle : le nom le_of_hasLogBound comme identifiant entier, éventuellement précédé de « D. », « Data. » ou « . » ;
        nat_le_of_hasLogBound n'est PAS compté ici (compté à part en fin de section).
        « preuve explicite » : sur la même ligne, après le nom et d'éventuels arguments nommés (X := …) avec X ≠ e,
        vient « (by », « by » ou « (e := ». « suivi d'un autre terme » : un autre terme suit sur la même ligne
        (ce peut être un argument d'une fonction englobante : non tranché par le texte). « défaut » : sinon.
total : 162
sous-dossier      total  défaut explicite autre terme
Columns              37      36         1           0
Curve                 4       4         0           0
Data                  8       8         0           0
Endgame               8       7         0           1
Exchange             16      16         0           0
Filling              34      28         0           6
Main.lean             3       3         0           0
Rows                 32      22         1           9
Seesaw               14      12         0           2
Selmer                4       3         0           1
Trace                 2       2         0           0
TOTAL               162     141         2          19

appels avec preuve explicite (2) :
  New/Columns/SizeEstimates.lean:103  exacts [D.le_of_hasLogBound (by grind [log_nonneg, scale]), by positivity]
  New/Rows/Separation.lean:217  w6 D.le_of_hasLogBound D.le_of_hasLogBound (by simp [star_sqrtNegDInE]) (by simpa [NeZero.pos]

appels suivis d'un autre terme sur la même ligne (19) :
  New/Endgame/ShortAndEnough.lean:70  _ ≤ _ := add_le_add_right D.le_of_hasLogBound _
  New/Filling/FillingData.lean:90  0) (fun _ ↦ p) _)) hg D.le_of_hasLogBound (T.laplace_method (β := D.b ^ 3) _ hg (h.hasGap ..)
  New/Filling/FillingData.lean:91  D.le_of_hasLogBound hL (L · |>.2) D.le_of_hasLogBound (ck ▸ D.le_of_hasLogBound) (ck ▸
  New/Filling/FillingData.lean:91  D.le_of_hasLogBound hL (L · |>.2) D.le_of_hasLogBound (ck ▸ D.le_of_hasLogBound) (ck ▸
  New/Filling/FillingData.lean:95  D.le_of_hasLogBound (ck ▸ D.nat_le_of_hasLogBound) D.le_of_hasLogBound D.nat_le_of_hasLogBound
  New/Filling/FillingData.lean:95  D.le_of_hasLogBound (ck ▸ D.nat_le_of_hasLogBound) D.le_of_hasLogBound D.nat_le_of_hasLogBound
  New/Filling/FillingTheorem.lean:30  D.nat_lt_of_hasLogBound D.le_of_hasLogBound le_rfl D.le_of_hasLogBound).trans
  New/Rows/HeckeValueHeight.lean:174  use D.le_of_hasLogBound D.lt_of_hasLogBound; all_goals apply_assumption
  New/Rows/MonomialCoefficientVector.lean:70  le_exp_log D.chosenGroupOrder]; use D.le_of_hasLogBound D.lt_of_hasLogBound
  New/Rows/NaturalFormNear.lean:77  D.le_of_hasLogBound) D.le_of_hasLogBound D.le_of_hasLogBound P.star_sqrtNegDInE
  New/Rows/NaturalFormNear.lean:77  D.le_of_hasLogBound) D.le_of_hasLogBound D.le_of_hasLogBound P.star_sqrtNegDInE
  New/Rows/NaturalFormNear.lean:87  D.le_of_hasLogBound D.le_of_hasLogBound ho (w := ς) (k := k) (by simp [ς]) (by simp [k])
  New/Rows/NaturalFormNear.lean:87  D.le_of_hasLogBound D.le_of_hasLogBound ho (w := ς) (k := k) (by simp [ς]) (by simp [k])
  New/Rows/Separation.lean:217  w6 D.le_of_hasLogBound D.le_of_hasLogBound (by simp [star_sqrtNegDInE]) (by simpa [NeZero.pos]
  New/Rows/Separation.lean:220  ε.not_ge (isolation (by bound) D.le_of_hasLogBound D.le_of_hasLogBound o w2
  New/Rows/Separation.lean:220  ε.not_ge (isolation (by bound) D.le_of_hasLogBound D.le_of_hasLogBound o w2
  New/Seesaw/IndexTypes.lean:146  (Set.Icc_subset_Icc D.le_of_hasLogBound D.le_of_hasLogBound D.logLevelTarget_mem_Icc)).choose
  New/Seesaw/IndexTypes.lean:146  (Set.Icc_subset_Icc D.le_of_hasLogBound D.le_of_hasLogBound D.logLevelTarget_mem_Icc)).choose
  New/Selmer/FitTwistsExist.lean:53  exacts [⟨add_halves D.B₀ ▸ add_le_add D.le_of_hasLogBound D.le_of_hasLogBound,
(à part) nat_le_of_hasLogBound dans src/New : 84 occurrences ; par sous-dossier : {'Columns': 9, 'Curve': 2, 'Data': 7, 'Endgame': 1, 'Exchange': 15, 'Filling': 12, 'Rows': 10, 'Seesaw': 1, 'Selmer': 25, 'Trace': 2}
(à part) nat_lt_of_hasLogBound dans src/New : 21 occurrences ; par sous-dossier : {'Columns': 1, 'Data': 4, 'Exchange': 2, 'Filling': 4, 'GaloisRep': 2, 'Rows': 2, 'Selmer': 6}
(à part) lt_of_hasLogBound dans src/New : 11 occurrences ; par sous-dossier : {'Columns': 2, 'Data': 3, 'Filling': 2, 'Rows': 3, 'Selmer': 1}
(à part) hasLogUpper_of_le dans src/New : 12 occurrences ; par sous-dossier : {'Columns': 6, 'Data': 3, 'Exchange': 3}
(à part) hasLogLower_of_le dans src/New : 5 occurrences ; par sous-dossier : {'Data': 1, 'Exchange': 1, 'Filling': 1, 'Main.lean': 2}

### 1.4 graphe.tsv : déclarations écrites à la main qui citent directement (auxiliaires traversées)
règle « à la main » : une position dans la source et un dernier composant hors AUTO (comme dans mesure_du_neuf.md) ;
        citer directement en traversant les auxiliaires : comme cites_eff du rapport sur le neuf.

- nom donné : Data.m_mem
  nom trouvé : oui (module New.Data.AdmissibleData, à la main : True)
  total : 2
  par sous-dossier : New.Data 1, New.Main 1
    Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue  [New.Data.Magnitudes]
    eventually_primeError_le_rpow  [New.Main]

- nom donné : Data.m_pow
  nom trouvé : oui (module New.Data.AdmissibleData, à la main : True)
  total : 5
  par sous-dossier : New.Columns 1, New.Data 2, New.Main 1, New.Trace 1
    Data.IsServed.m_dvd_orderOf  [New.Columns.JetExponentBound]
    Data.instHasLogBoundHPowRealNatOfNatS  [New.Data.Magnitudes]
    Data.m_even  [New.Data.Magnitudes]
    Data.trace_heckeOnGood_eq  [New.Trace.GoodFormTransfer]
    eventually_primeError_le_rpow  [New.Main]

- nom donné : Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue
  nom trouvé : oui (module New.Data.Magnitudes, à la main : True)
  total : 56
  par sous-dossier : New.Columns 9, New.Curve 1, New.Data 8, New.Endgame 4, New.Exchange 7, New.Filling 2, New.Main 1, New.Rows 8, New.Seesaw 10, New.Selmer 5, New.Trace 1
    Data.IsMarked.hasType_markOperator  [New.Columns.MarkedPrimeType]
    Data.IsMarked.hasType_prod_markOperator_pow  [New.Columns.LocalStatement]
    Data.IsMarked.sum_lowColumns_le  [New.Columns.JetExponentBound]
    Data.N  [New.Seesaw.IndexTypes]
    Data.N_modEq_one  [New.Seesaw.IndexTypes]
    Data.N_prime  [New.Seesaw.IndexTypes]
    Data.abs_mainHeight_add_remainder_le  [New.Endgame.ShortAndEnough]
    Data.depth_indicator_jet  [New.Rows.GluedFormTheta]
    Data.endPeriod_le  [New.Exchange.CrudeRows]
    Data.endWeightData  [New.Exchange.GridMove]
    Data.exists_fNatural_approx  [New.Rows.NaturalFormNear]
    Data.exists_indexDvd_Bmu_divisible  [New.Columns.LocalStatement]
    Data.exists_indexDvd_fourierOp_pow  [New.Seesaw.LiftCharacters]
    Data.exists_isFrobPacking  [New.Curve.DepthPairs]
    Data.exists_isGoodDatum_of_invariant  [New.Seesaw.GoodDatumExists]
    Data.exists_isTidy_integral_eq_gridPeriod  [New.Exchange.CrudeRows]
    Data.exists_isTriangle  [New.Exchange.TriangleArrows]
    Data.exists_mul_endPeriod_mem_embValRing  [New.Exchange.CrudeRows]
    Data.filling_fits  [New.Seesaw.BesselGeneric]
    Data.finrank_rows_le_mass  [New.Filling.RowDimension]
    Data.gridLevelForms_eq_map_iotaPlus  [New.Exchange.RowsReached]
    Data.heightLe_inv_ratio  [New.Rows.HeckeValueHeight]
    Data.heightLe_liftVolume_ratio  [New.Rows.LiftVolumeHeight]
    Data.heightLe_norm_trivialLift_sq  [New.Rows.Separation]
    Data.heightLe_volume_ratio_sq  [New.Endgame.LongForms]
    Data.heightLe_volume_rows  [New.Endgame.LongForms]
    Data.heightPerRow_le  [New.Endgame.ShortAndEnough]
    Data.hundred_mul_m_le_k  [New.Data.Magnitudes]
    Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg  [New.Data.Magnitudes]
    Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat  [New.Data.Magnitudes]
    Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB  [New.Data.Magnitudes]
    Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg  [New.Trace.GoodIdempotent]
    Data.instHasLogBoundLogCastRealNHAddHDivLogXOfNatLogBIteEqBoolTrue  [New.Seesaw.IndexTypes]
    Data.instIsAdmissibleEFilling  [New.Filling.FillingAdmissible]
    Data.instUbCastRealRrLogLx₁  [New.Columns.JetExponentBound]
    Data.le_jetExponent  [New.Columns.JetExponentBound]
    Data.le_m  [New.Data.Magnitudes]
    Data.lineMultiplier_integral_and_small  [New.Rows.LineArithmetic]
    Data.logLevelTarget_mem_Icc  [New.Seesaw.IndexTypes]
    Data.log_N_mem_Icc  [New.Seesaw.IndexTypes]
    Data.log_N_mem_window  [New.Seesaw.IndexTypes]
    Data.lowColumns_lowBoxes_bounds  [New.Columns.JetExponentBound]
    Data.omega_zpow_ne_one  [New.Data.ChosenPlaceLevels]
    Data.r_add  [New.Data.Magnitudes]
    Data.rank_bounds_card_bigIndex  [New.Exchange.GridModuli]
    Data.sum_allowedLoss_mul_log_le  [New.Columns.SizeEstimates]
    Data.w_le_nominalWeight_add  [New.Data.Weights]
    Data.weylNormSq_Bmu_le  [New.Columns.LocalStatement]
    Data.weylNormSq_linePolyCoords_le  [New.Rows.LineCoordinates]
    IsLabelledColumn.isRow  [New.Selmer.LabelledColumns]
    block_defect_le_at_place  [New.Selmer.OnePlaceDefect]
    eventually_primeError_le_rpow  [New.Main]
    exists_isFitFamily  [New.Selmer.FitTwistsExist]
    exists_mFoldTwist_selmerLengthLe  [New.Selmer.TwistForRows]
    normSqAt_comparisonForm_le  [New.Rows.ComparisonForms]
    not_thick_of_short_arc  [New.Selmer.ThickSpacing]

- nom donné : Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat
  nom trouvé : oui (module New.Data.Magnitudes, à la main : True)
  total : 26
  par sous-dossier : New.Columns 6, New.Data 2, New.Exchange 9, New.Filling 1, New.Rows 4, New.Seesaw 3, New.Selmer 1
    Data.IsMarked.sum_lowColumns_le  [New.Columns.JetExponentBound]
    Data.Pair.exists_isIntegralMeasure  [New.Selmer.ValueFamilies]
    Data.Pair.isIntegralMeasure_intAlgPart  [New.Exchange.TriangleLevelExponent]
    Data.Pair.norm_conj_intAlgPart_le  [New.Rows.MonomialCoefficientVector]
    Data.Pair.trivialLift_apply  [New.Exchange.TriangleLevelExponent]
    Data.Pair.xiSum_mem  [New.Rows.HeckeValueHeight]
    Data.boxes_endWeightData_le  [New.Exchange.GridMove]
    Data.card_classAut_dvd_chosenGroupOrder  [New.Data.ChosenPlaceLevels]
    Data.card_stdClasses_le_exp_mul_log  [New.Columns.SizeEstimates]
    Data.classAut_eq_bot_of_le_chosenLevel  [New.Data.ChosenPlaceLevels]
    Data.crude_rows  [New.Exchange.CrudeRows]
    Data.diagramWeight_le_by_index  [New.Columns.SizeEstimates]
    Data.endPeriod_le  [New.Exchange.CrudeRows]
    Data.exists_isGoodDatum_of_invariant  [New.Seesaw.GoodDatumExists]
    Data.exists_mul_endPeriod_mem_embValRing  [New.Exchange.CrudeRows]
    Data.exists_squareLaw_grid  [New.Exchange.RowLadder]
    Data.finrank_rows_le_mass  [New.Filling.RowDimension]
    Data.heightLe_inv_ratio  [New.Rows.HeckeValueHeight]
    Data.isConjKernelPair_gridKernel  [New.Seesaw.PairTensorData]
    Data.le_jetExponent  [New.Columns.JetExponentBound]
    Data.lineMultiplier_integral_and_small  [New.Rows.LineArithmetic]
    Data.lowColumns_lowBoxes_bounds  [New.Columns.JetExponentBound]
    Data.name_lastColDatum_mem_raises  [New.Columns.TwistedHeckeType]
    Data.paramsCorrespond_grid  [New.Exchange.GridParameters]
    Data.rank_bounds_card_bigIndex  [New.Exchange.GridModuli]
    Data.weylNormSq_restrictToY_le  [New.Seesaw.LiftCharacters]

### 1.5 Motifs dans src/New
deux règles : « sous-chaîne » = toute occurrence du texte ; « entier » = ni précédé d'un caractère d'identifiant
(ni d'un point pour m² et m ^ 2), ni suivi d'un chiffre ou d'un caractère d'identifiant.

- motif « m² » : sous-chaîne 6 occurrences sur 6 lignes, 5 fichiers ; entier 2 occurrences sur 2 lignes, 2 fichiers
  fichiers (sous-chaîne) : New/Endgame/LongForms.lean, New/Exchange/CrudeRows.lean, New/Filling/Setup.lean, New/Rows/RowVolume.lean, New/Rows/SparseThetaSum.lean
    New/Endgame/LongForms.lean:28  -- the constants have height `2 m² t x ^ 999`
    New/Exchange/CrudeRows.lean:153  [pas entier]  /-- For the trivial twist, let Λ be tidy of order 4m + 2m² on `Data.path` m, y a pair of
    New/Exchange/CrudeRows.lean:186  [pas entier]  /-- Some nowhere zero c(ϑ) costs 2m² squares (`Data.CostsSquares`), and the forms of level K(g) on
    New/Filling/Setup.lean:275  [pas entier]  /-- The real number 𝖽 = columnDim² / (besselDegree · mass), mass that of rank r. -/
    New/Rows/RowVolume.lean:34  [pas entier]  2m²t·x^999. Here λ_j(ϑ^j) is `Data.liftVolume` ϑ j.
    New/Rows/SparseThetaSum.lean:132  (100(d+2q)/m²)^q(‖u‖‖u′‖)^{3q}‖v_Q‖² of ⟨v_Q, Ω(u,u′)v_Q⟩ for all real u, u′. -/

- motif « m ^ 2 » : sous-chaîne 4 occurrences sur 4 lignes, 4 fichiers ; entier 1 occurrences sur 1 lignes, 1 fichiers
  fichiers (sous-chaîne) : New/Data/Magnitudes.lean, New/Filling/Setup.lean, New/Rows/SparseThetaSum.lean, New/Seesaw/GradingsOfY.lean
    New/Data/Magnitudes.lean:148  [pas entier]  instance [HasLogBound D u (D.m ^ 22) l] :
    New/Filling/Setup.lean:276  [pas entier]  def mainEnergy := S.columnDim ^ 2 / (S.besselDegree * mass E 𝔰.r)
    New/Rows/SparseThetaSum.lean:139  (3 * q) * (100 * (d + 2 * q) / m ^ 2) ^ q * ‖realInner v v‖ * maxOpNorm u ^ (3 * q) := by
    New/Seesaw/GradingsOfY.lean:212  [pas entier]  abbrev Data.cutBound := D.gProd ^ (D.f * D.n D.m ^ 2)

- motif « D.m ^ 2 » : sous-chaîne 2 occurrences sur 2 lignes, 2 fichiers ; entier 1 occurrences sur 1 lignes, 1 fichiers
  fichiers (sous-chaîne) : New/Data/Magnitudes.lean, New/Seesaw/GradingsOfY.lean
    New/Data/Magnitudes.lean:148  [pas entier]  instance [HasLogBound D u (D.m ^ 22) l] :
    New/Seesaw/GradingsOfY.lean:212  abbrev Data.cutBound := D.gProd ^ (D.f * D.n D.m ^ 2)

- motif « D.m * D.m » : sous-chaîne 3 occurrences sur 3 lignes, 2 fichiers ; entier 3 occurrences sur 3 lignes, 2 fichiers
  fichiers (sous-chaîne) : New/Exchange/CrudeRows.lean, New/Rows/RowVolume.lean
    New/Exchange/CrudeRows.lean:157  IsTidy (4 * D.m + 2 * D.m * D.m) (D.path D.m) Λ) (hy : FixedByEndLevels 1 y)
    New/Exchange/CrudeRows.lean:191  lemma Data.crude_rows : ∃ c : _ → ℂˣ, D.CostsSquares (2 * D.m * D.m) (c ·) ∧ span ℂ {y |
    New/Rows/RowVolume.lean:37  lemma Data.volume_iota_eq_prod_liftVolume : ∃ c, D.CostsSquares (D.m * D.m) c ∧ ∀ ϑ, D.𝔷 ϑ ≠ 0 ∧

- motif « √x » : sous-chaîne 3 occurrences sur 2 lignes, 1 fichiers ; entier 2 occurrences sur 2 lignes, 1 fichiers
  fichiers (sous-chaîne) : New/Main.lean
    New/Main.lean:94  * `m`, number of lifts: in [√x, 2√x]; the saving x^(-1/2) is 1/m
    New/Main.lean:166  -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`

- motif « logX / 2 » : sous-chaîne 5 occurrences sur 4 lignes, 4 fichiers ; entier 5 occurrences sur 4 lignes, 4 fichiers
  fichiers (sous-chaîne) : New/Data/AdmissibleData.lean, New/Data/Magnitudes.lean, New/Seesaw/IndexTypes.lean, New/Trace/GoodIdempotent.lean
    New/Data/AdmissibleData.lean:31  m_mem : ↑m ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))
    New/Data/Magnitudes.lean:131  instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem
    New/Seesaw/IndexTypes.lean:164  instance {u} : D.HasLogBound u (.log D.N) (D.logX / 2 + D.logB.log + ite u 32 0) :=
    New/Trace/GoodIdempotent.lean:29  instance {u} : D.HasLogBound u D.ϱ (D.logX / 2 + ite u 2 (-4)) := .of_mem_Icc (D.m / 4) D.m
```
Remarques sur ce que le texte montre, sans interprétation :
- 1.1 : la seule utilisation de `m_mem` dans le texte passe l'encadrement entier à `.of_mem_Icc` : « les deux », selon la règle. Le graphe (1.4) montre en plus une citation directe de `Data.m_mem` par `eventually_primeError_le_rpow` (`New/Main.lean`) que le texte de `Main.lean` ne contient pas sous ce nom.
- 1.3 : l'appel compté « explicite » à `New/Rows/Separation.lean:217` est douteux : le premier `D.le_of_hasLogBound` de la ligne est suivi d'un second, et le `(by simp …)` qui suit le second peut être un argument de `w6`. Le texte seul ne tranche pas. Le seul appel sûrement explicite est `New/Columns/SizeEstimates.lean:103`.
- 1.5 : la règle « sous-chaîne » de `m ^ 2` et `D.m ^ 2` attrape `D.m ^ 22` ; la colonne « entier » l'écarte.

### Étape 2 : le calcul des grandeurs

`grh-compact/src/New/Data/Magnitudes.lean` en entier (213 lignes, dossier vérifié) :
```lean
    1  import New.Data.AdmissibleData
    2  
    3  /-! Set-up for this proof: size bookkeeping for the data of this proof.
    4  
    5  This file: Logarithmic size calculus (upper and lower exponent bounds) for the parameters of the
    6  data. -/
    7  
    8  noncomputable section
    9  
   10  open Real Set Finset Nat NeZero
   11  
   12  namespace Data
   13  
   14  variable {P} (D : Data P) {F G l l' c : ℝ} {A B : ℕ} {u}
   15  
   16  /-- A bound on the size of the real F on a logarithmic scale: |F| ≤ exp(l) if u is true, and
   17  exp(l) ≤ F if u is false. -/
   18  class HasLogBound (D : Data P) (u : Bool) F (l :
   19    outParam ℝ) where out : ite u (|F| ≤ exp l) (exp l ≤ F)
   20  
   21  lemma c_ge : 64 ≤ P.c ∧ P.N₀ ≤ P.c ∧ P.d ≤ P.c ∧ φ P.N₀ ≤ P.c := by
   22    grw [totient_le]; grind [Parameters.c, sum_nonneg, ofNat_lt_cast, P.lt_d]
   23  
   24  attribute [local grind!] HasLogBound NeZero exp_pos exp_log exp_zero add_one_le_exp inv_anti₀
   25    one_le_cast ceil_lt_add_one le_ceil ceil_eq_zero s_le log_mul
   26  
   27  lemma r_odd : Odd D.r := by grind [D.r_pow]
   28  
   29  /-- The number m of the data is even. -/
   30  lemma m_even : Even D.m := by grind [D.m_pow]
   31  
   32  attribute [grind! .] c_ge r_odd m_even
   33  
   34  lemma placeClass_of_thick : ∀ σ ∈ D.thick, P.placeClass ⟨_, rfl⟩ σ = -1 :=
   35    D.thick_eq_neg_one_mod _ ⟨_, rfl⟩
   36  
   37  /-- For reals F and l, the statement that |F| ≤ exp(l). -/
   38  abbrev HasLogUpper := D.HasLogBound true
   39  
   40  /-- For reals F and l, the statement that exp(l) ≤ F. -/
   41  abbrev HasLogLower := D.HasLogBound false
   42  
   43  lemma HasLogBound.pos [D.HasLogLower F l] : 0 < F := by grind
   44  
   45  section
   46  
   47  variable {D} [HasLogBound D u F l] [HasLogBound D u G l']
   48  
   49  lemma HasLogBound.of_mem_Icc {l} (G H := F) [D.HasLogLower G l] [D.HasLogUpper H l'] (e :
   50    F ∈ Icc G H := by simp) (a : ite u (l' ≤ c)
   51    (c ≤ l) := by cases u <;> grind [D.scale]) : HasLogBound D u F c := by grind [=_ exp_le_exp]
   52  
   53  instance (priority := low) hasLogBound_natCast [NeZero A] :
   54    HasLogBound D u A (ite u A 0) := by grind
   55  
   56  instance (priority := low) [A.AtLeastTwo] : HasLogBound D u ofNat(A) (ite u ofNat(A) 0) :=
   57    hasLogBound_natCast
   58  
   59  instance : HasLogBound D u 1 0 := by grind
   60  
   61  instance : HasLogBound D u c.exp c := by grind
   62  
   63  instance hasLogBound_mul : HasLogBound D u (F * G) (l + l') := by grind [exp_add, mul_le_mul]
   64  
   65  instance hasLogBound_add : HasLogBound D u (F + G) (max l l' + ite u 1 0) := ⟨by
   66    split; grw [exp_add, ← exp_one_gt_two, exp_monotone.map_max]; repeat grind⟩
   67  
   68  instance [D.HasLogLower F l] : D.HasLogUpper F⁻¹ (-l) := by grind [exp_neg]
   69  
   70  instance [D.HasLogUpper F l] [D.HasLogLower F l'] : D.HasLogLower F⁻¹ (-l) := by grind [exp_neg]
   71  
   72  instance [HasLogBound D u G⁻¹ l'] : HasLogBound D u (F / G) (l + l') := hasLogBound_mul
   73  
   74  instance : HasLogBound D u (F ^ A) (A * l) := by grind [exp_nat_mul, pow_le_pow_left₀]
   75  
   76  instance : HasLogBound D u √F (l / 2) := by grind [exp_half, abs_le_sqrt, Real.le_sqrt]
   77  
   78  instance [HasLogBound D u (A * B) l] : HasLogBound D u ↑(A * B) l := by simpa
   79  
   80  instance [HasLogBound D u (A + B) l] : HasLogBound D u ↑(A + B) l := by simpa
   81  
   82  instance [HasLogBound D u (A ^ B) l] : HasLogBound D u ↑(A ^ B) l := by simpa
   83  
   84  instance [D.HasLogUpper (|F| + 1) c] : HasLogBound D u ⌈F⌉₊ (ite u c l) := by grind
   85  
   86  instance : HasLogBound D u D.logB D.logB.log := by grind [D.scale]
   87  
   88  instance : HasLogBound D u D.logX₁ D.logX₁.log := by grind [D.scale]
   89  
   90  instance : D.HasLogUpper D.s D.logX₁.log := by grind [D.scale]
   91  
   92  variable [D.HasLogUpper F l]
   93  
   94  lemma hasLogUpper_of_abs_le : |G| ≤ F → D.HasLogUpper G l := by grind
   95  
   96  lemma hasLogUpper_of_le_of_nonneg (e : G ≤ F) (h : 0 ≤ G := by positivity) :
   97    D.HasLogUpper G l := by grind
   98  
   99  instance : D.HasLogUpper |F| l := by grind
  100  
  101  instance [D.HasLogUpper G l'] : D.HasLogUpper (F - G) (max l l' + 1) :=
  102    hasLogUpper_of_abs_le (abs_sub ..)
  103  
  104  instance (priority := low) [D.HasLogLower F l'] :
  105    D.HasLogUpper F.log (max (99 + D.logB.log) (max l (-l') - 99 *
  106    D.logB) + 1) := hasLogUpper_of_abs_le (F := 99 * D.logB + exp _) (by grind [exp_le_exp])
  107  
  108  variable (D) [D.HasLogUpper A l] [D.HasLogLower G l'] [D.HasLogLower B l']
  109    (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale])
  110  
  111  lemma hasLogUpper_of_le : B ≤ A → D.HasLogUpper B l := by grind [cast_le]
  112  
  113  lemma hasLogLower_of_le : G ≤ F → D.HasLogLower F l' := by grind
  114  
  115  include D e
  116  
  117  protected lemma lt_of_hasLogBound : F < G := by grind [=_ exp_lt_exp]
  118  
  119  /-- If |F| ≤ exp l, exp l' ≤ G and l < l', then F ≤ G. The exponents are found by instance search,
  120  and l < l' is by default proved from the scale conditions of the data. -/
  121  protected lemma le_of_hasLogBound : F ≤ G := (D.lt_of_hasLogBound e).le
  122  
  123  lemma nat_lt_of_hasLogBound : A < B := cast_lt.1 (D.lt_of_hasLogBound e)
  124  
  125  lemma nat_le_of_hasLogBound : A ≤ B := (D.nat_lt_of_hasLogBound e).le
  126  
  127  end
  128  
  129  instance : HasLogBound D u π (ite u 4 0) := by grind [two_le_pi, pi_le_four]
  130  
  131  instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem
  132  
  133  instance : HasLogBound D u D.r (5 * D.logX + ite u 3 0) := .of_mem_Icc _ _ D.r_mem
  134  
  135  instance : D.HasLogUpper P.c D.logB.log := by grind [scale]
  136  
  137  lemma le_m : 10000 ≤ D.m := D.nat_le_of_hasLogBound
  138  
  139  @[grind! .] lemma r_add : D.r + 1 = D.k + D.m := (Nat.sub_add_cancel D.nat_le_of_hasLogBound).symm
  140  
  141  lemma k_le_r : D.k ≤ D.r := by grind [le_m]
  142  
  143  instance : HasLogBound D u D.k (5 * D.logX + ite u 3 (-2)) := .of_mem_Icc (D.r / 2) D.r
  144    (by grind [le_m, k, cast_sub, (D.le_of_hasLogBound : D.m ≤ (D.r / 2 : ℝ))])
  145  
  146  instance : HasLogBound D u D.t (5 * D.logX + ite u 8 0) := t.eq_1 D ▸ .of_mem_Icc
  147  
  148  instance [HasLogBound D u (D.m ^ 22) l] :
  149    HasLogBound D u (ofNat(2) ^ D.s) l := by cases D.m_pow; simp_all [pow_mul]
  150  
  151  instance : HasLogBound D u (towerDeg D.s) (11 * D.logX + ite u (D.logB.log / 5) 0) := by
  152    have := D.hasLogUpper_of_le (pow_log_le_add_one 3 D.s); rw [towerDeg, pow_add]; exact .of_mem_Icc
  153  
  154  /-- `x¹¹ ≤ f ≤ e^c x¹¹ (log b)^{1/5}`. -/
  155  instance hasLogBound_f : HasLogBound D u D.f (11 * D.logX + ite u (D.logB.log / 5 + P.c) 0) :=
  156    f.eq_1 D ▸ P.card_infinitePlace_E _ ▸ .of_mem_Icc
  157  
  158  instance {S : Finset D.Φ} [D.HasLogUpper D.f l] : D.HasLogUpper #S l :=
  159    D.hasLogUpper_of_le (card_le_univ _)
  160  
  161  instance : HasLogBound D u (D.n D.m) (5.5 * D.logX + ite u 12 0) := n.eq_1 .. ▸ .of_mem_Icc
  162  
  163  instance (i) : HasLogBound D u (D.g i) (ite u 11 10 * D.logB) := .of_mem_Icc _ _ (g_mem ..)
  164  
  165  instance : HasLogBound D u D.gProd (ite u 22 20 * D.logB) := gProd.eq_1 D ▸ .of_mem_Icc
  166  
  167  /-- If the real number F satisfies exp(l) ≤ F for some real l, so that F > 0, then the rounded
  168  value N₁⌈F/N₁⌉ (`Data.roundUp`) lies in the closed interval [F, F + N₁]. -/
  169  lemma roundUp_mem_Icc [D.HasLogLower F l] : ↑(D.roundUp F) ∈ Icc F (F + D.N₁) := by
  170    simp [roundUp]; grw [ceil_lt_add_one (HasLogBound.pos D).le, ← le_ceil]
  171    simp [mul_add, mul_div_cancel₀, ne]
  172  
  173  instance : HasLogBound D u D.h₂ (40 * D.logX + ite u 25 0) := h₂.eq_1 D ▸ .of_mem_Icc
  174  
  175  instance : HasLogBound D u D.h (40 * D.logX + ite u 27 0) := h.eq_1 D ▸ .of_mem_Icc
  176  
  177  instance : HasLogBound D u D.a (D.logB + D.logX + ite u 1 0) := .of_mem_Icc _ _ D.roundUp_mem_Icc
  178  
  179  instance : HasLogBound D u D.b₁ (D.logB + ite u 2 (-2)) := .of_mem_Icc _ _ D.roundUp_mem_Icc
  180  
  181  instance : HasLogBound D u D.b₂ (D.logB - D.logX₁ + D.logX + ite u 2 0) :=
  182    .of_mem_Icc _ _ D.roundUp_mem_Icc
  183  
  184  instance {κ S} {v : κ → ℝ} [D.HasLogUpper #S l] [g : ∀ y, D.HasLogUpper (v y) l'] :
  185    D.HasLogUpper (∑ y ∈ S, v y) (l + l') :=
  186    hasLogUpper_of_abs_le (by simpa using norm_sum_le_of_le S (f := v) fun y _ ↦ (g y).1)
  187  
  188  instance [D.HasLogUpper (|log F| + |log G|) l] : D.HasLogUpper (F * G).log l := by grind
  189  
  190  instance [D.HasLogUpper (A * log F) l] : D.HasLogUpper (F ^ A).log l := by simpa
  191  
  192  instance [D.HasLogUpper (A * .log A) l] : D.HasLogUpper (log A !) l :=
  193    hasLogUpper_of_le_of_nonneg (by grw [factorial_le_pow, cast_pow])
  194  
  195  lemma hundred_mul_m_le_k : 100 * D.m ≤ D.k := D.nat_le_of_hasLogBound
  196  
  197  @[simp] lemma k_pos : 0 < D.k := D.nat_le_of_hasLogBound
  198  
  199  lemma n_mono : Monotone D.n := mul_left_mono.const_add _
  200  
  201  lemma k_even : Even D.k := by grind
  202  
  203  attribute [grind] t h w
  204  
  205  lemma t_odd : Odd D.t := by grind
  206  
  207  lemma r_add_six_le_t : D.r + 6 ≤ D.t := by grind [D.r_pow]
  208  
  209  /-- The number k + t + 1 is at most the half-gap h₂ = r⁸. -/
  210  lemma k_add_t_add_one_le_h₂ : D.k + D.t + 1 ≤ D.h₂ := D.nat_le_of_hasLogBound
  211  
  212  attribute [grind! .] k_add_t_add_one_le_h₂ k_pos hundred_mul_m_le_k k_even t_odd k_le_r
  213    r_add_six_le_t
```
`grh-compact/src/New/Data/Weights.lean` en entier (54 lignes, dossier vérifié) :
```lean
    1  import New.Data.Magnitudes
    2  
    3  /-! Set-up for this proof: size bookkeeping for the data of this proof.
    4  
    5  This file: Size comparisons among nominal weights and weights of the lifts. -/
    6  
    7  open Real Set
    8  
    9  namespace Data
   10  
   11  variable {P} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ)
   12  attribute [local simp] w nominalWeight b₁ b₂
   13  
   14  lemma nominalWeight_mem_Icc :
   15    D.nominalWeight σ ∈ Icc (D.a / D.x₁) (D.a / D.x) := by
   16    simp [mem_Icc]; split <;> simp_all <;> use D.le_of_hasLogBound
   17  
   18  instance {u} : D.HasLogBound u (D.nominalWeight σ) (D.logB + ite u 1 (-D.logX₁)) :=
   19    .of_mem_Icc _ _ (nominalWeight_mem_Icc ..)
   20  
   21  @[simp, bound] lemma nominalWeight_nonneg : 0 ≤ D.nominalWeight σ := (HasLogBound.pos D).le
   22  
   23  /-- At every infinite place σ of E, the nominal weight w(σ) = `Data.nominalWeight` σ satisfies w(σ)
   24  + x⁴² ≤ 2b. -/
   25  lemma nominalWeight_add_le : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b := by
   26    grw [(nominalWeight_mem_Icc ..).2, a, D.roundUp_mem_Icc.2, two_mul, add_div,
   27      add_assoc]; simpa using D.le_of_hasLogBound
   28  
   29  lemma nominalWeight_le_w_sub j σ : D.nominalWeight σ ≤
   30    D.w j σ - D.h₂ := by simp; split <;> grw [← D.roundUp_mem_Icc.1] <;> bound
   31  
   32  include hj
   33  
   34  /-- For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight
   35  w(σ) by at most x^42. -/
   36  lemma w_le_nominalWeight_add : D.w j σ ≤ D.nominalWeight σ + D.x ^ 42 := by
   37    simp; split <;> grw [hj, D.roundUp_mem_Icc.2] <;> simpa [add_assoc] using D.le_of_hasLogBound
   38  
   39  /-- For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) is at most 2b. -/
   40  lemma w_le_two_mul_b :
   41    D.w j σ ≤ 2 * D.b := by grw [w_le_nominalWeight_add _ hj, nominalWeight_add_le]
   42  
   43  instance : D.HasLogUpper (D.w 0 σ) (2 + D.logB) :=
   44    hasLogUpper_of_le_of_nonneg (D.w_le_two_mul_b bot_le _)
   45  
   46  instance {l} [D.HasLogLower (D.nominalWeight σ) l] :
   47    D.HasLogLower (D.w j σ) l := by grind [HasLogBound, D.nominalWeight_le_w_sub j σ]
   48  
   49  /-- For j ≤ 2m and every infinite place σ of E, log w_j(σ) ≤ log w(σ) + 1/x, where w_j is the j-th
   50  weight and w = `Data.nominalWeight` is the nominal weight. -/
   51  lemma log_w_le : log (D.w j σ) ≤ log (D.nominalWeight σ) + D.x⁻¹ := by
   52    grw [log_le_iff_le_exp, w_le_nominalWeight_add _ hj, exp_add, exp_log, ← add_one_le_exp, mul_add,
   53      add_comm] <;> simp [HasLogBound.pos D, -nominalWeight, -w]
   54    exact D.le_of_hasLogBound
```
`grh-compact/src/New/Data/DataExist.lean` en entier (108 lignes, dossier vérifié) :
```lean
    1  import New.Endgame.OneSidedCriterion
    2  import New.Seesaw.IndexTypes
    3  
    4  /-! Set-up for this proof: records of the data and parameters of this proof, names for its objects.
    5  
    6  Known result: Behrend's construction for several equations at once. Here all ratios up to a given
    7  bound are avoided at once, in a coset of a cyclic group seen through a homomorphism, with the
    8  explicit count of points on a sphere. Source: Shapira, Behrend-type constructions for sets of linear
    9  equations, Acta Arith. 2006, Thm 1 (after Behrend, PNAS 32, 1946).
   10  
   11  This file: Admissible data exist for large x; Behrend sets and class-group pigeonhole as inputs. -/
   12  
   13  
   14  open Finset Behrend Real Filter NumberField ClassGroup NeZero QuadField
   15  
   16  /-- Behrend: let φ : G → H map commutative groups, L > 0, (LM)ⁿ ≤ ord φ(g). Some finite T ⊆
   17  {cgᵉ} has |T| ≥ Mⁿ/(nM²), and σ, σy, σz ∈ T, φ(y)ʲ = φ(z)ⁱ, 0 < i < j ≤ L force φ(y) = 1.
   18  
   19  Known result: Behrend's construction for several equations at once. -/
   20  lemma exists_three_term_free {G H} [CommGroup G] [CommGroup H] (φ : G →* H) c g (n M L : ℕ)
   21      (hL : 0 < L) (h : (L * M) ^ n ≤ orderOf (φ g)) : ∃ T, (∀ σ ∈ T, ∃ e, σ = c * g ^ e) ∧
   22      (M ^ n / (n * M ^ 2) : ℝ) ≤ #T ∧ ∀ i j, 0 < i → i < j → j ≤ L → ∀ σ ∈ T, ∀ τ ∈ T, ∀ ρ ∈ T, φ
   23      (τ / σ) ^ j = φ (ρ / σ) ^ i → φ (τ / σ) = 1 := (exists_large_sphere n M).elim fun k _ ↦ by
   24    have := pow_injOn_Iio_orderOf.comp map_injOn fun _ k ↦ h.trans' (finFunctionFinEquiv (⟨_, k ·⟩)).2
   25    use image (c * g ^ map (L * M) ·) (sphere n M k)
   26    rw [card_image_iff.2 fun _ a _ b _ ↦ this.mono (fun v k ↦ show ∀ i, _ from fun i ↦ ?_)
   27      a b ?_] <;> simp_all
   28      [← map_pow, sphere, Behrend.box, -map_apply, ↓forall_mem_image] <;> try nlinarith [k.1 i]
   29    intro i j _ o _ u hu _ v hv _ w hw _ H
   30    obtain ⟨a, ha, rfl⟩ := lt_iff_exists_add.1 o
   31    have e := @this ((i + a) • v) (by simp; nlinarith [hv ·]) (i • w + a • u)
   32      (by simp; nlinarith [hu ·, hw ‹_›]) (by simpa [pow_add, pow_mul', ↓div_pow,
   33      div_eq_iff_eq_mul, ← mul_assoc, -map_apply, -nsmul_eq_mul] using H)
   34    simp [by simpa [← mul_sum, *, ← add_mul, ha.ne', mul_left_comm i] using show
   35      ∑ l, (i + a) * (a * Int.natAbs (u l - v l) ^ 2 + i * v l ^ 2) =
   36      ∑ l, i * (i * w l ^ 2 + a * u l ^ 2) by simp [funext_iff] at e; zify at *; grind]
   37  
   38  /-- Pigeonhole in the class group: among h + 1 pairs of prime ideals (I_i, J_i) of a number
   39  field of class number h, with every I_i J_i principal, there are i ≠ j with I_i J_j
   40  principal. -/
   41  lemma exists_mul_principal {K} [Field K] [NumberField K] {I J : Fin (classNumber K + 1) → FinPlace
   42    K} (H : ∀ i, ((I i).1 * (J i).1).IsPrincipal) : ∃ i j, i ≠ j ∧ ((I i).1 * (J j).1).IsPrincipal :=
   43    let c (v : FinPlace K) := mk0 ⟨_, mem_nonZeroDivisors_of_ne_zero v.3⟩
   44    have e v w : _ ↔ c v * c w = 1 := by rw [← map_mul, mk0_eq_one_iff]
   45    by simp_all; grind [Fintype.exists_ne_map_eq_of_card_lt (c ∘ I) (card_fin _).ge]
   46  
   47  /-- Let 0 < ε < 1/100. For all large x there are admissible data with scale x, log x₁ = x^{ε/6}
   48  ≥ (10⁶ log x)², log log b = ε log x, and at least 3^c 2^s / log b thick places. -/
   49  lemma exists_data P {ε : ℝ} (e0 : 0 < ε / 6) (e1 : ε < 1 / 100) : ∀ᶠ x in atTop, ∃ D : Data P,
   50      D.x = x ∧ log D.x₁ = x ^ (ε / 6) ∧ (1e6 * log x) ^ 2 ≤ log D.x₁ ∧
   51      log (log D.b) = ε * log x ∧ towerDeg D.s / log D.b ≤ #D.thick := by
   52    have ⟨n, h⟩ := exists_nat_gt (99 * P.N₀ * P.d / (ε / 6) ⊔ 6)
   53    have E (k : ℕ) := tendsto_exp_mul_div_rpow_atTop k _ e0
   54    have ev k c := E k (mem_atTop c)
   55    rw [← map_exp_atTop, eventually_map]
   56    filter_upwards [E 0 (exists_prime_modEq_one_log_mem (P.N₀ * P.d) n (by grind [Parameters])),
   57      ev 2 1e12, ev (n + 1)
   58      ((P.N₀ * 8019 + 2) * 10368 ^ n), mem_atTop 1, ev 0 (2 * classNumber P.K + 1e6), Ioi_mem_atTop 0,
   59      mem_atTop 2, ev 0 (1e12 * P.c).exp, ev 1 (8019 * 2 ^ n * n)] with x hg h3 hL lx h5 x0 _ hf hC
   60    simp_all [↓rpow_natCast, le_div_iff₀, div_lt_iff₀, ← exp_mul, mul_comm x]
   61    have N (x y : ℝ) (e : 1 ≤ x := by simp; bound) (h : 1 < y := by simp) := exists_nat_pow_near e h
   62    obtain ⟨⟨h, n0⟩, ⟨o, m1, m2⟩, e, r1, r2⟩ := h, N (x / 2).exp 2, N (5 * x).exp 3
   63    let s := (o + 1) * 22
   64    have s8 : s ≤ 32 * x := by simp [s, pow_le_iff_le_log, exp_pos] at *; nlinarith [log_two_gt_d9]
   65    have W0 := exp_pos (ε / 6 * x)
   66    have ⟨k, k1, k2⟩ := N (2 ^ s / _) (2 ^ n) ((one_le_div W0).2 (by
   67      grw [pow_mul, ← le_self_pow₀, ← m2, e1] <;> bound)) (mod_cast by grind)
   68    set W := exp (_ * x)
   69    have Y i j (h : i ≤ j := by lia) : W ^ i ≤ W ^ j := by bound
   70    have s6 := @pow_le_of_le_log ((P.N₀ * P.d) ^ ((s + 6) * 2)) W n W0 (by
   71      grw [log_pow, log_exp, ← mul_assoc, ← h, log_le_self] <;> simp [field]; grind)
   72    have s5 : 2 ^ s ≤ W ^ n := s6.trans' (mod_cast by gcongr <;> nlinarith only [P.lt_d, pos P.N₀])
   73    obtain ⟨hg, w2⟩ := hg _ (by lia) s6, Y 2 6
   74    simp [pow_mul, field] at hg k2
   75    choose i1 p hp hm l u using fun i : Fin (classNumber P.K + 1) ↦ have : 0 ≤ i * W ∧ (i + 1) * W * 2
   76      ≤ W ^ 2 := ⟨by bound, by grw [i.is_le]; nlinarith only [h5]⟩; And.intro this (hg (10 * W ^ 6
   77      + 2 * i * W) (by bound) (by nlinarith only [this, Y 7 n, w2, h5]))
   78    have hN i := (hm i).of_dvd (P.N₁_mul_d_dvd_M_omega.pow out)
   79    choose I J nI nJ eJ using fun i ↦ have := Fact.mk (hp i); (FinPlace.exists_natCast_mem P.K
   80        (p i)).imp fun w h ↦ (prime_inert_or_eq_mul w h).imp fun _ ↦
   81        (·.2.resolve_left (by simp [(q_eq_iff_legendreSym_ne_neg_one w h).2, sq,
   82        P.chiK_eq_one_of_modEq_one (hN i), (hp i).ne_one]))
   83    have ⟨i, j, ne, α, hα⟩ := exists_mul_principal (⟨_, eJ · |>.symm⟩)
   84    let M := P.N₀ * 3 ^ (Nat.log 3 s + 5)
   85    have := @Parameters.placeClass_placeOfInt P s (M + 1) (mod_cast by simp [M])
   86    have ⟨T, t1, t2, t⟩ := exists_three_term_free (P.placeClass P.two_pow_dvd_N₁) (P.placeOfInt s
   87      (-1)) (P.placeOfInt s (M + 1)) n (2 ^ k) (324 * s) (by lia) (le_of_mul_le_mul_left (.trans (by
   88      unfold M; norm_cast; grw [pow_add, Nat.pow_log_le_add_one]; rify
   89      grw [← (le_div_iff₀ W0).1 k1, lx, ← hL, s8, s8]; ring; rfl)
   90      (@two_pow_le_of_pow_eq_one (M + 1) (mod_cast by
   91      simp) _ s (orderOf_pos _) (this ▸ Units.ext_iff.1 (pow_orderOf_eq_one _)))) (pos _))
   92    refine ⟨⟨_, W ^ 6, W, s, _, _, s8, T, p ∘ ![i, j], α, ?_, ?_, ?_, ⟨o, rfl, rfl⟩, ⟨e, rfl⟩,
   93      fun _ k ↦ (by cases t1 · ·; simp [*, P.placeClass_placeOfInt isCoprime_one_left.neg_left,
   94      Units.ext_iff, (ZMod.natCast_eq_zero_iff M _).2 k]), t, ?_, ?_, fun _ ↦ (hm _).symm.dvd',
   95      (Fin.strictMono_iff_lt_succ.2 fun i ↦ by
   96      rify; grw [← log_lt_log_iff, u, ← l] <;> simp [(hp _).pos]; bound).injective.comp
   97      (by simpa), by
   98      simp [pow_le_iff_le_log, le_pow_iff_log_le, (hp _).pos, exp_pos]; grind, ?_, ?_⟩, ?_⟩ <;>
   99      simp [m2.le, r2.le, ← absNorm_span_eq_mul_star, ← hα, nI, nJ, hp, hN]
  100    simp [W]; and_intros <;> nlinarith only [e0, e1, w2, lx, h3, hf, h5]
  101    iterate 2 simpa [pow_succ']
  102    grw [← le_sqrt_of_sq_le w2]; intros
  103    apply hg <;> grind
  104    use by bound, by simp [W, field]
  105    grw [← t2, towerDeg, pow_add, Nat.pow_log_le_add_one]; simp; grw [k2, s8, pow_succ,
  106      pow_right_comm]
  107    field; grw [(lt_of_pow_lt_pow_left₀ n W0.le (by grw [← s5, pow_right_comm, k1]; bound) :), lx]
  108    nlinarith only [hC, Y 3 5]
```
**2.3.** D'après la source (`Magnitudes.lean`, lignes 16-19, 37-41) : le booléen `u = true` désigne la borne haute (`|F| ≤ exp l`), `u = false` la borne basse (`exp l ≤ F`) ; `HasLogUpper := D.HasLogBound true`, `HasLogLower := D.HasLogBound false`.

Lemmes de `Magnitudes.lean` avec une hypothèse prouvée par défaut, d'après `#check` (journal `<volume>/journaux/borne_lean.log`) :

| lemme | hypothèse | preuve par défaut |
|-|-|-|
| `HasLogBound.of_mem_Icc` | `e : F ∈ Icc G H` | `by simp` |
| `HasLogBound.of_mem_Icc` | `a : ite u (l' ≤ c) (c ≤ l)` | `by cases u <;> grind [D.scale]` |
| `hasLogUpper_of_le_of_nonneg` | `h : 0 ≤ G` | `by positivity` |
| `lt_of_hasLogBound` | `e : l < l'` | `by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]` |
| `le_of_hasLogBound` | `e : l < l'` | `by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]` |
| `nat_lt_of_hasLogBound` | `e : l < l'` | `by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]` |
| `nat_le_of_hasLogBound` | `e : l < l'` | `by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]` |

Surprise montrée : `hasLogUpper_of_le` et `hasLogLower_of_le` sont écrits sous la même déclaration `variable … (e : l < l' := by …)` que les quatre derniers, mais leur `#check` n'a **pas** l'hypothèse `e` (Lean ne l'a pas incluse, elle n'est pas utilisée).

Sorties Lean de l'étape 2.3 (`#fiche` puis `#check`, telles quelles) :
```
@@FICHE Data.HasLogBound	induct	New.Data.Magnitudes	lignes 16-19
@@DOC A bound on the size of the real F on a logarithmic scale: |F| ≤ exp(l) if u is true, and
exp(l) ≤ F if u is false. 
@@FINDOC
Data.HasLogBound {P : Parameters} (D : Data P) (u : Bool) (F : ℝ) (l : outParam ℝ) : Prop
@@FICHE Data.HasLogUpper	def	New.Data.Magnitudes	lignes 37-38
@@DOC For reals F and l, the statement that |F| ≤ exp(l). 
@@FINDOC
Data.HasLogUpper {P : Parameters} (D : Data P) (F : ℝ) (l : outParam ℝ) : Prop
@@FICHE Data.HasLogLower	def	New.Data.Magnitudes	lignes 40-41
@@DOC For reals F and l, the statement that exp(l) ≤ F. 
@@FINDOC
Data.HasLogLower {P : Parameters} (D : Data P) (F : ℝ) (l : outParam ℝ) : Prop
@@FICHE Data.HasLogBound.of_mem_Icc	thm	New.Data.Magnitudes	lignes 49-51
@@DOC (aucun)
@@FINDOC
Data.HasLogBound.of_mem_Icc {P : Parameters} {D : Data P} {F l' c : ℝ} {u : Bool} {l : ℝ} (G H : ℝ := F)
  [D.HasLogLower G l] [D.HasLogUpper H l'] (e : F ∈ @Set.Icc (optParam ℝ F) Real.instPreorder G H := by simp)
  (a : if u = true then l' ≤ c else c ≤ l := by cases u <;> grind [D.scale]) : D.HasLogBound u F c
@@FICHE Data.hasLogUpper_of_le_of_nonneg	thm	New.Data.Magnitudes	lignes 96-97
@@DOC (aucun)
@@FINDOC
Data.hasLogUpper_of_le_of_nonneg {P : Parameters} {D : Data P} {F G l : ℝ} [D.HasLogUpper F l] (e : G ≤ F)
  (h : 0 ≤ G := by positivity) : D.HasLogUpper G l
@@FICHE Data.hasLogUpper_of_le	thm	New.Data.Magnitudes	lignes 111-111
@@DOC (aucun)
@@FINDOC
Data.hasLogUpper_of_le {P : Parameters} (D : Data P) {l : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l] :
  B ≤ A → D.HasLogUpper (↑B) l
@@FICHE Data.hasLogLower_of_le	thm	New.Data.Magnitudes	lignes 113-113
@@DOC (aucun)
@@FINDOC
Data.hasLogLower_of_le {P : Parameters} (D : Data P) {F G l' : ℝ} [D.HasLogLower G l'] : G ≤ F → D.HasLogLower F l'
@@FICHE Data.lt_of_hasLogBound	thm	New.Data.Magnitudes	lignes 117-117
@@DOC (aucun)
@@FINDOC
Data.lt_of_hasLogBound {P : Parameters} (D : Data P) {F G l l' : ℝ} [D.HasLogUpper F l] [D.HasLogLower G l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : F < G
@@FICHE Data.le_of_hasLogBound	thm	New.Data.Magnitudes	lignes 119-121
@@DOC If |F| ≤ exp l, exp l' ≤ G and l < l', then F ≤ G. The exponents are found by instance search,
and l < l' is by default proved from the scale conditions of the data. 
@@FINDOC
Data.le_of_hasLogBound {P : Parameters} (D : Data P) {F G l l' : ℝ} [D.HasLogUpper F l] [D.HasLogLower G l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : F ≤ G
@@FICHE Data.nat_lt_of_hasLogBound	thm	New.Data.Magnitudes	lignes 123-123
@@DOC (aucun)
@@FINDOC
Data.nat_lt_of_hasLogBound {P : Parameters} (D : Data P) {l l' : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l]
  [D.HasLogLower (↑B) l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : A < B
@@FICHE Data.nat_le_of_hasLogBound	thm	New.Data.Magnitudes	lignes 125-125
@@DOC (aucun)
@@FINDOC
Data.nat_le_of_hasLogBound {P : Parameters} (D : Data P) {l l' : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l]
  [D.HasLogLower (↑B) l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : A ≤ B
@@FICHE Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	thm	New.Data.Magnitudes	lignes 131-131
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
@@FICHE Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat	thm	New.Data.Magnitudes	lignes 161-161
@@DOC (aucun)
@@FINDOC
Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑(D.n D.m)) (5.5 * D.logX + if u = true then 12 else 0)
```
### Étape 3 : les lemmes que le plan nomme pour les m relèvements

Pour chacun : `#check` et commentaire de documentation (journal `borne_lean.log`), puis la source d'après les lignes que donne Lean (`findDeclarationRanges?`, commentaire de documentation compris), coupée à 150 lignes pour le premier, 60 pour les autres.

#### Nom donné : `Data.heightPerRow_le`

Nom trouvé : `Data.heightPerRow_le` (thm, module `New.Endgame.ShortAndEnough`, lignes 44-70).
```
@@FICHE Data.heightPerRow_le	thm	New.Endgame.ShortAndEnough	lignes 44-70
@@DOC The height per row h₀ = `Data.heightPerRow` is at most h_main − m·rem + fa log³ b, with
h_main = `Data.mainHeight` and rem = `Data.remainder`.

Choice of the level prime. 
@@FINDOC
Data.heightPerRow_le {P : Parameters} (D : Data P) : D.heightPerRow ≤ D.mainHeight - ↑D.m * D.remainder + D.budget
```
Source `New/Endgame/ShortAndEnough.lean`, lignes 44-70 :
```lean
   44  /-- The height per row h₀ = `Data.heightPerRow` is at most h_main − m·rem + fa log³ b, with
   45  h_main = `Data.mainHeight` and rem = `Data.remainder`.
   46  
   47  Choice of the level prime. -/
   48  lemma Data.heightPerRow_le : D.heightPerRow ≤ D.mainHeight - D.m * D.remainder + D.budget := by
   49    set w := (∑ τ, (D.nominalWeight τ).log) / D.f
   50    set G := (D.gProd * D.rootDisc / (2 * π)).log with hG
   51    have stirling : log D.a.factorial ≤ D.a * log D.a - D.a + (1 + log D.a / 2) := by
   52      have S := log_stirlingSeq'_antitone D.a.pred.zero_le
   53      simp [log_stirlingSeq_formula, log_div, log_mul, log_sqrt, (HasLogBound.pos D).ne',
   54        (D.nat_le_of_hasLogBound : 1 ≤ D.a)] at S
   55      bound
   56    have excess : D.jetSize D.a - D.mainAsk ≤ D.a * (w + G) + (1 + log D.a / 2) := by
   57      simp [jetSize, mainAsk, hG, bigOmega, log_div, log_mul, (HasLogBound.pos D).ne']
   58      bound
   59    -- the left side is `logLevelTarget`
   60    have level : D.m * (w + G) - (G + 15 / 2 * D.logB) ≤
   61      log D.N := by grind [D.log_N_mem_window.1, logLevelTarget]
   62    calc D.heightPerRow = D.mainHeight - D.m * D.remainder + #_ *
   63        (D.m * (D.jetSize D.a - D.mainAsk) - D.a * log D.N) := by
   64          simp [heightPerRow, mainHeight, remainder]
   65          ring
   66      _ ≤ D.mainHeight - D.m * D.remainder + #D.tops * (D.m * (_ + (1 + log D.a / 2)) -
   67          D.a * (_ - (G + _))) := by bound
   68      -- `m a (w + G)` cancels
   69      _ = _ + #D.tops * (D.m * (1 + log D.a / 2) + D.a * (G + 15 / 2 * D.logB)) := by ring
   70      _ ≤ _ := add_le_add_right D.le_of_hasLogBound _
```
#### Nom donné : `Data.remainder_eq`

Nom trouvé : `Data.remainder_eq` (thm, module `New.Endgame.ShortAndEnough`, lignes 84-112).
```
@@FICHE Data.remainder_eq	thm	New.Endgame.ShortAndEnough	lignes 84-112
@@DOC The remainder in terms of prime sums: rem = a·(#thick·(R_{N₀}(x) − R_{N₀}(x₁)) +
#tops·R₁(x₁)), where R_M = `primeError` and #thick, #tops count the thick places and the tops. 
@@FINDOC
Data.remainder_eq {P : Parameters} (D : Data P) :
  D.remainder =
    ↑D.a * (↑D.thick.card * (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + ↑D.tops.card * primeError P.d 1 D.x₁)
```
Source `New/Endgame/ShortAndEnough.lean`, lignes 84-112 :
```lean
   84  /-- The remainder in terms of prime sums: rem = a·(#thick·(R_{N₀}(x) − R_{N₀}(x₁)) +
   85  #tops·R₁(x₁)), where R_M = `primeError` and #thick, #tops count the thick places and the tops. -/
   86  lemma Data.remainder_eq : D.remainder = D.a * (#D.thick *
   87    (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + #D.tops * primeError P.d 1 D.x₁) := by
   88    -- as `τ` runs over the tops, `-ν τ` meets every thick place if `ν ≡ 1 mod N₀`, and none otherwise
   89    have A (ν : ℕ) b : #{τ ∈ D.tops | D.placeOfInt (-ν) * τ ∈ D.thick} * (lambdaClass P.d 1 ν * b) =
   90        #D.thick * (lambdaClass P.d P.N₀ ν * b) := by
   91      rw [card_filter, tops, sum_filter, ← (Equiv.divRight (D.placeOfInt (-ν))).sum_comp]
   92      simp +contextual [← sum_filter, lambdaClass, filter_inter, Unique.eq_default,
   93        placeClass_of_thick, @eq_comm _ˣ (-1), apply_ite card, div_eq_one, Set.indicator]
   94    -- the prime sums are remainders plus main terms (`primeError_eq_sum`; the constant for modulus
   95    -- `1` is `-1 - chowlaSelbergConst` by `re_logDerivMean_one`, the one for `N₀` drops out of the
   96    -- difference)
   97    have asks : ∑ τ ∈ D.tops, D.primeSum D.a τ = D.a * (#D.thick * (primeError P.d P.N₀ D.x -
   98      primeError P.d P.N₀ D.x₁) + #D.tops * primeError P.d 1 D.x₁ + (#D.thick *
   99      ((D.logX - D.logX₁) / P.N₀.totient) + #D.tops * (D.logX₁ - 1 - chowlaSelbergConst P.d))) := by
  100      simp [A, @sum_ite D.Φ, filter_not, cast_card_sdiff, sub_mul, re_logDerivMean_one, ← mul_sum,
  101        primeSum, nominalWeight, D.tops.sum_comm, primeError_eq_sum D.a D.logX₁.exp_pos
  102        D.le_of_hasLogBound, primeError_eq_sum D.a D.logX.exp_pos D.le_of_hasLogBound, div_ite,
  103        sub_ite, apply_ite posPart, ← sum_div]
  104      field [(HasLogBound.pos D).ne']
  105    -- `mainAsk` is the mean of the same main terms, as `f = #tops φ(N₀)`
  106    have main : #D.tops * D.mainAsk = D.a * (#D.thick * ((D.logX - D.logX₁) / P.N₀.totient) +
  107        #D.tops * (D.logX₁ - 1 - chowlaSelbergConst P.d)) := by
  108      simp [mainAsk, nominalWeight, apply_ite, log_div, (HasLogBound.pos D).ne', sum_ite, filter_not,
  109        cast_card_sdiff, card_infinitePlace_E, show #D.tops = _ by apply card_placeClass_eq]
  110      field [(HasLogBound.pos D).ne']
  111    simp [*, remainder]
  112    ring
```
#### Nom donné : `Data.mainAsk`

Nom trouvé : `Data.mainAsk` (def, module `New.Endgame.ShortAndEnough`, lignes 34-37).
```
@@FICHE Data.mainAsk	def	New.Endgame.ShortAndEnough	lignes 34-37
@@DOC The number a(log a − 1 − ℓ − w̄), ℓ = `chowlaSelbergConst` d, w̄ the mean of log w(τ) over the
infinite places τ and w = `Data.nominalWeight`. 
@@FINDOC
Data.mainAsk {P : Parameters} (D : Data P) : ℝ
```
Source `New/Endgame/ShortAndEnough.lean`, lignes 34-37 :
```lean
   34  /-- The number a(log a − 1 − ℓ − w̄), ℓ = `chowlaSelbergConst` d, w̄ the mean of log w(τ) over the
   35  infinite places τ and w = `Data.nominalWeight`. -/
   36  noncomputable def Data.mainAsk :=
   37    D.a * (log D.a - 1 - chowlaSelbergConst P.d - (∑ τ, (D.nominalWeight τ).log) / D.f)
```
#### Nom donné : `Data.logLevelTarget`

Nom trouvé : `Data.logLevelTarget` (def, module `New.Seesaw.IndexTypes`, lignes 131-134).
```
@@FICHE Data.logLevelTarget	def	New.Seesaw.IndexTypes	lignes 131-134
@@DOC The real number λ = m·(mean over infinite places v of log w(v)) + (m − 1) log(g·rd_E/2π) −
(15/2) log b, with w = `Data.nominalWeight`, g = g₀g₁. 
@@FINDOC
Data.logLevelTarget {P : Parameters} (D : Data P) : ℝ
```
Source `New/Seesaw/IndexTypes.lean`, lignes 131-134 :
```lean
  131  /-- The real number λ = m·(mean over infinite places v of log w(v)) + (m − 1) log(g·rd_E/2π) −
  132  (15/2) log b, with w = `Data.nominalWeight`, g = g₀g₁. -/
  133  def logLevelTarget := D.m * ((∑ v, .log (D.nominalWeight v)) / D.f) + (D.m - 1) * .log
  134    (D.gProd * D.rootDisc / (2 * .pi)) - 15 / 2 * D.logB
```
#### Nom donné : `Data.excess`

Nom trouvé : **aucune constante de ce nom**. Lean : 
```
Borne.lean:89:7: error(lean.unknownIdentifier): Unknown constant `Data.excess`
Borne.lean:90:7: error(lean.unknownIdentifier): Unknown constant `Data.excess`
```
Recherche du mot entier `excess` dans `src` (grep, hors du conteneur) : la seule occurrence liée est un `have excess` à l'intérieur de la preuve de `Data.heightPerRow_le` (`New/Endgame/ShortAndEnough.lean:56`, recopiée avec cette preuve ci-dessus) ; `New/Main.lean:80` cite « `heightPerRow_le`, `excess` » dans l'en-tête. Les autres occurrences du mot sont dans `New/TwistedHecke/` (excès d'une lettre, sans rapport de nom). Nom trouvé : `have excess` (étape locale d'une preuve, pas une déclaration).

#### Nom donné : `Data.N`

Nom trouvé : `Data.N` (def, module `New.Seesaw.IndexTypes`, lignes 143-146).
```
@@FICHE Data.N	def	New.Seesaw.IndexTypes	lignes 143-146
@@DOC The level: a chosen prime N ≡ 1 mod M_ω² with log N ∈ [λ, λ + √(log b)], where λ =
`Data.logLevelTarget` and M_ω = `Parameters.Mω`. 
@@FINDOC
Data.N {P : Parameters} (D : Data P) : ℕ
```
Source `New/Seesaw/IndexTypes.lean`, lignes 143-146 :
```lean
  143  /-- The level: a chosen prime N ≡ 1 mod M_ω² with log N ∈ [λ, λ + √(log b)], where λ =
  144  `Data.logLevelTarget` and M_ω = `Parameters.Mω`. -/
  145  def N := (D.exists_prime_window _
  146    (Set.Icc_subset_Icc D.le_of_hasLogBound D.le_of_hasLogBound D.logLevelTarget_mem_Icc)).choose
```
#### Nom donné : `Data.hasLogLower_of_le`

Nom trouvé : `Data.hasLogLower_of_le` (thm, module `New.Data.Magnitudes`, lignes 113-113).
```
@@FICHE Data.hasLogLower_of_le	thm	New.Data.Magnitudes	lignes 113-113
@@DOC (aucun)
@@FINDOC
Data.hasLogLower_of_le {P : Parameters} (D : Data P) {F G l' : ℝ} [D.HasLogLower G l'] : G ≤ F → D.HasLogLower F l'
```
Source `New/Data/Magnitudes.lean`, lignes 113-113 :
```lean
  113  lemma hasLogLower_of_le : G ≤ F → D.HasLogLower F l' := by grind
```
#### Nom donné : `Data.nat_le_of_hasLogBound`

Nom trouvé : `Data.nat_le_of_hasLogBound` (thm, module `New.Data.Magnitudes`, lignes 125-125).
```
@@FICHE Data.nat_le_of_hasLogBound	thm	New.Data.Magnitudes	lignes 125-125
@@DOC (aucun)
@@FINDOC
Data.nat_le_of_hasLogBound {P : Parameters} (D : Data P) {l l' : ℝ} {A B : ℕ} [D.HasLogUpper (↑A) l]
  [D.HasLogLower (↑B) l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : A ≤ B
```
Source `New/Data/Magnitudes.lean`, lignes 125-125 :
```lean
  125  lemma nat_le_of_hasLogBound : A ≤ B := (D.nat_lt_of_hasLogBound e).le
```
### Étape 4 : chiffrer l'essai

| mesure | valeur |
|-|-|
| espace libre sur le disque du volume (avant la copie) | 351 Go (376 458 559 488 octets) |
| `grh-compact/src` | 8 120 603 octets (9,4 Mo) |
| `grh-compact/.lake/build` | 7 782 620 067 octets (7,3 Gio) |
| `grh-compact/.lake/packages` | 7 269 272 823 octets (7,3 Gio) |
| fichiers de `src/New` qui importent `New.Data.Magnitudes` | 88 sur 219 (dont 1 directement) ; hors `New` : `Main` |
| construction des 18-19 décembre | 1er passage (16 fils) arrêté à 9690/9843 ; 2e passage à 8 fils : 2 345 s au total, 120 modules `New` construits, 32 rejoués |
| somme des durées par module des 89 modules à refaire | 8 587 s |
| plus longue chaîne d'imports parmi eux | 2 020 s, 21 modules |
| option qui refuse de reconstruire, d'après `lake build --help` | aucune |

Sortie de `etape4.py` (règles : lignes `import` seules ; durées lues dans les lignes « Built X (Ns) » des journaux `etape3_3_build_8fils.log` puis `etape3_2_build.log` ; la durée d'un module est celle de sa dernière construction) :
```
modules de src/New : 219 ; importent New.Data.Magnitudes directement : 1 ; directement ou non : 88
(hors New, importent New.Data.Magnitudes directement ou non : 1 : ['Main'])
ne l'importent pas : New.Core.ClassCountBound, New.Core.ModuleIndex, New.Curve.ConjugateGenerator, New.Curve.ConjugatesOfJets, New.Curve.FormalParameter, New.Curve.FrameSections, New.Curve.IntegralVacuum, New.Curve.JetDivisibility, New.Curve.KatzDivisibility, New.Curve.LiveSum, New.Curve.PeriodDefs, New.Curve.ThetaProducts, New.Curve.TightFrameExists, New.Data.AdmissibleData, New.Data.Different, New.Data.WeilDataOfE, New.DiscreteSeries.BesselExistence, New.DiscreteSeries.GaussianShape, New.DiscreteSeries.MinorExpansion, New.DiscreteSeries.RestrictionLemma, New.DiscreteSeries.TwoFactorSetup, New.Endgame.OneSidedCriterion, New.Endgame.PrimeError, New.Exchange.BlockPartners, New.Exchange.DeterminantVectors, New.Exchange.EqualRankValue, New.Exchange.ExchangeDifference, New.Exchange.ExchangeTheorem, New.Exchange.LowRankIdentity, New.Exchange.NonnegativeVanishing, New.Exchange.OneSquare, New.Exchange.PartnersMatch, New.Exchange.RealPair, New.Exchange.SquareLawFourier, New.Exchange.StableSpaces, New.Exchange.StandardCoefficients, New.Exchange.TriangleNorms, New.Filling.AmplitudeSums, New.Filling.BesselSystem, New.Filling.BlockBound, New.Filling.BoxPartition, New.Filling.CrudeBoundDefs, New.Filling.CrudeEnergy, New.Filling.EichlerFlag, New.Filling.FiniteSystem, New.Filling.FixedLines, New.Filling.GlobalSieve, New.Filling.GlobalToLocal, New.Filling.GramLiouville, New.Filling.LatticeChart, New.Filling.LevelBridge, New.Filling.LinkPairing, New.Filling.Moments, New.Filling.NearTerms, New.Filling.SchurTest, New.Filling.Setup, New.Filling.StableCells, New.Filling.StandardLevel, New.Filling.ThinClasses, New.Filling.TopFloor, New.Filling.UnipotentCovolume, New.Forms.AuxiliaryPair, New.Heights.Heights, New.Heights.OneDeterminant, New.Lift.CokernelKillers, New.Lift.CupProductBound, New.Lift.ExponentLattices, New.Lift.ExponentTheorems, New.Lift.FewLowJumps, New.Lift.HodgeExpansion, New.Lift.LongGap, New.Lift.SparseThickLetters, New.Patching.OnePrime, New.Patching.OnePrimeTie, New.RealPlace.BandLimits, New.RealPlace.BesselCut, New.RealPlace.BesselOrthonormal, New.RealPlace.CellNeighbourhood, New.RealPlace.ComplexGauge, New.RealPlace.ComplexShells, New.RealPlace.FlatCharts, New.RealPlace.FloorKernels, New.RealPlace.FrameNorm, New.RealPlace.GramSection, New.RealPlace.GramSectionBounds, New.RealPlace.LevelGauge, New.RealPlace.LocalTheorem, New.RealPlace.OpenCellBound, New.RealPlace.Size, New.RealPlace.SobolevCell, New.RealPlace.VolumeKernel, New.RealPlace.WeightPlancherel, New.Rows.Carrier, New.Rows.PartnerCut, New.Rows.RealMatching, New.Rows.SemiInvariantNorm, New.Rows.SparseThetaSum, New.Rows.StackedDeterminants, New.Seesaw.AdmissibleComb, New.Seesaw.AdmissibleEvaluation, New.Seesaw.DoubleLiftValue, New.Seesaw.EdgePair, New.Seesaw.EqualLinesOrbit, New.Seesaw.IntegralAsCosetSum, New.Seesaw.IntegralAway, New.Seesaw.LatticeAndTorsionDefs, New.Seesaw.LinesStep, New.Seesaw.MovedVacuumComb, New.Seesaw.NamesAtSplitLevel, New.Seesaw.StandardLatticeLevel, New.Selmer.BlocksAndCocycles, New.Selmer.Corepresentable, New.Selmer.LinePointPowers, New.Selmer.ReciprocityLaw, New.Selmer.RibetCramer, New.Selmer.RibetFirstOrder, New.Selmer.RootsOfUnityPoints, New.Selmer.TiltingLemma, New.Selmer.TrianglePrimes, New.Selmer.TwistTheorem, New.Trace.BadShare, New.TwistedHecke.ClassMeans, New.TwistedHecke.Counting, New.TwistedHecke.DeepFormCost, New.TwistedHecke.ElementaryDivisors, New.TwistedHecke.FrobeniusFactors, New.TwistedHecke.InterlacingCone, New.TwistedHecke.RootLemma, New.TwistedHecke.TwistingData, New.Weil.FockCoeffDecay
somme des durées par module (« Built X (Ns) ») des modules à refaire (89 avec Magnitudes) : 8587 s ; sans durée lue : []
  dont lues dans etape3_2_build.log : 5 modules, 715 s
  dont lues dans etape3_3_build_8fils.log : 84 modules, 7872 s
Main, s'il importe Magnitudes : True (3.1, 'etape3_3_build_8fils.log')
les dix plus longs :
     296 s  New.Rows.LineCoordinates  (etape3_3_build_8fils.log)
     251 s  New.Seesaw.FramesForY  (etape3_3_build_8fils.log)
     250 s  New.Selmer.ThickSpacing  (etape3_3_build_8fils.log)
     212 s  New.Exchange.GridParameters  (etape3_3_build_8fils.log)
     201 s  New.Rows.Separation  (etape3_3_build_8fils.log)
     176 s  New.Filling.PoincareSeries  (etape3_3_build_8fils.log)
     166 s  New.Exchange.RowsReached  (etape3_3_build_8fils.log)
     160 s  New.Selmer.ValueFamilies  (etape3_3_build_8fils.log)
     160 s  New.Rows.MemberOrthogonality  (etape3_3_build_8fils.log)
     159 s  New.Selmer.CrystallineRank  (etape3_3_build_8fils.log)
chemin critique (imports seuls, durées lues) : 2020 s, 21 modules : New.Data.Magnitudes → New.Data.Weights → New.Seesaw.IndexTypes → New.Exchange.LValueRatio → New.Columns.ColumnDefs → New.Exchange.CrudeModularData → New.Rows.MemberKernels → New.Rows.LineCoordinates → New.Exchange.GridModuli → New.Seesaw.PairTensorData → New.Exchange.TriangleLevelExponent → New.Selmer.LevelPlacesChosen → New.Selmer.AptTupleDefs → New.Selmer.AptTuples → New.Selmer.HeckeStableSubspaces → New.Rows.Separation → New.Rows.HeckeValueHeight → New.Rows.LiftVolumeHeight → New.Endgame.LongForms → New.Main → Main
```
`lake build --help` (journal `borne_lake_help.log`), tel quel :
```
Build targets

USAGE:
  lake build [<targets>...] [-o <mappings>] [--package <name>]

A target is specified with a string of the form:

  [@[<package>]/][<target>|[+]<module>][:<facet>]

You can also use the source path of a module as a target. For example,

  lake build Foo/Bar.lean:o

will build the Lean module (within the workspace) whose source file is
`Foo/Bar.lean` and compile the generated C file into a native object file.

The `@` and `+` markers can be used to disambiguate packages and modules
from file paths or other kinds of targets (e.g., executables or libraries).

LIBRARY FACETS:         build the library's ...
  leanArts (default)    Lean artifacts (*.olean, *.ilean, *.c files)
  static                static artifact (*.a file)
  shared                shared artifact (*.so, *.dll, or *.dylib file)

MODULE FACETS:          build the module's ...
  deps                  dependencies (e.g., imports, shared libraries, etc.)
  leanArts (default)    Lean artifacts (*.olean, *.ilean, *.c files)
  olean                 OLean (binary blob of Lean data for importers)
  ilean                 ILean (binary blob of metadata for the Lean LSP server)
  c                     compiled C file
  bc                    compiled LLVM bitcode file
  c.o                   compiled object file (of its C file)
  bc.o                  compiled object file (of its LLVM bitcode file)
  o                     compiled object file (of its configured backend)
  dynlib                shared library (e.g., for `--load-dynlib`)

TARGET EXAMPLES:        build the ...
  a                     default facet(s) of target `a`
  @a                    default target(s) of package `a`
  +A                    default facet(s) of module `A`
  @/a                   default facet(s) of target `a` of the root package
  @a/b                  default facet(s) of target `b` of package `a`
  @a/+A:c               C file of module `A` of package `a`
  :foo                  facet `foo` of the root package

A bare `lake build` command will build the default target(s) of the root
package. Package dependencies are not updated during a build.

With the Lake cache enabled, Lake can track the targets the build covers
(both those up-to-date and those newly built) and write the input-to-outputs
mappings of each to a file specified by the `-o` option. By default, with `-o`,
Lake will track the targets of the root package, use `--package` to select a
different one. These mappings can then be used to upload the build artifacts
to a remote cache with `lake cache put`. This will only include the artifacts
from the covered targets. Other targets in the package will not be tracked.
```
Estimation donnée avant la partie B : environ 15 Go et quelques minutes pour la copie ; 40 min à 1 h 30 pour la première passe ; 1 h 30 à 4 h en tout. Réel : 2 min 10 s pour la copie, 5 min 30 s pour la passe 1, 9 min pour la passe 2.

## 3. Partie B : l'essai dans une copie

### Étape 5 : la copie

`cp -a <volume>/grh-lean/grh-compact <volume>/essai_chaine/grh-compact` (hors du conteneur, dates gardées) : 2 min 10 s ; ensuite `<volume>/essai_chaine` pèse 15 061 498 214 octets.

Contrôle avant toute retouche : `lake --no-build --no-cache build` dans la copie (journal `essai_chaine_etape5.log`), fin du journal :
```
Note: This linter can be disabled with `set_option linter.unusedTactic false`
All targets up-to-date (9843 jobs).
code 0

real	0m40,916s
user	0m0,050s
sys	0m0,049s
```
Écart : l'option `--no-build` n'est **pas** dans `lake build --help` (réponse de l'étape 4 : aucune) ; elle est dans `lake --help`, parmi les options générales (« exit immediately if a build target is not up-to-date »). Je l'ai utilisée ici parce qu'elle empêche toute reconstruction.

### Étape 6 : les retouches

Toutes dans `src/New/Data/Magnitudes.lean` de la copie. `diff -u` entre le dossier vérifié et la copie, état final :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean	2026-12-18 20:00:45.147901614 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean	2026-12-19 23:18:20.922448814 +0100
@@ -48,7 +48,8 @@
 
 lemma HasLogBound.of_mem_Icc {l} (G H := F) [D.HasLogLower G l] [D.HasLogUpper H l'] (e :
   F ∈ Icc G H := by simp) (a : ite u (l' ≤ c)
-  (c ≤ l) := by cases u <;> grind [D.scale]) : HasLogBound D u F c := by grind [=_ exp_le_exp]
+  (c ≤ l) := by cases u <;> first | grind [D.scale] |
+    (trace "COMPARAISON TENDUE (of_mem_Icc)"; trace_state; sorry)) : HasLogBound D u F c := by grind [=_ exp_le_exp]
 
 instance (priority := low) hasLogBound_natCast [NeZero A] :
   HasLogBound D u A (ite u A 0) := by grind
@@ -106,7 +107,8 @@
   D.logB) + 1) := hasLogUpper_of_abs_le (F := 99 * D.logB + exp _) (by grind [exp_le_exp])
 
 variable (D) [D.HasLogUpper A l] [D.HasLogLower G l'] [D.HasLogLower B l']
-  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale])
+  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); first | grind (splits := 99) [D.scale] |
+    (trace "COMPARAISON TENDUE (le_of_hasLogBound)"; trace_state; sorry))
 
 lemma hasLogUpper_of_le : B ≤ A → D.HasLogUpper B l := by grind [cast_le]
 
@@ -128,7 +130,7 @@
 
 instance : HasLogBound D u π (ite u 4 0) := by grind [two_le_pi, pi_le_four]
 
-instance : HasLogBound D u D.m (D.logX / 2 + ite u 2 0) := .of_mem_Icc _ _ D.m_mem
+instance : HasLogBound D u D.m (ite u (3 * D.logX / 5 + 2) (D.logX / 2)) := .of_mem_Icc _ _ D.m_mem
 
 instance : HasLogBound D u D.r (5 * D.logX + ite u 3 0) := .of_mem_Icc _ _ D.r_mem
 
```
- (a) Instance de m : borne haute `3 * D.logX / 5 + 2`, borne basse `D.logX / 2`, écrites `ite u (3 * D.logX / 5 + 2) (D.logX / 2)`. Sa preuve `.of_mem_Icc _ _ D.m_mem` est inchangée et passe telle quelle (aucun message à la ligne 132 de la copie).
- (b) Sonde : écrite telle quelle dans la valeur par défaut, sans tactique supplémentaire. Le `clear` du début est gardé. Deux endroits seulement portent la preuve par défaut de l'étape 2.3 : la déclaration `variable (D) … (e : l < l' := by …)` (lignes 109-110 de la copie), qui sert aux quatre lemmes `lt_`, `le_`, `nat_lt_`, `nat_le_of_hasLogBound`, et, à ta demande, l'hypothèse `a` de `of_mem_Icc`. Les marques diffèrent : « COMPARAISON TENDUE (le_of_hasLogBound) » et « COMPARAISON TENDUE (of_mem_Icc) ».
- Conséquence de l'écriture sur deux lignes : dans la copie, les lignes de `Magnitudes.lean` après 51 sont décalées de +1, et celles après 110 de +2.

### Étape 7 : la sonde à blanc

7.1 — sonde (b) seule, instance de m d'origine : `lake --no-cache build +New.Data.Magnitudes +New.Data.Weights +New.Data.DataExist` (journal `essai_chaine_etape7_1.log`). Construits : `Magnitudes` (59 s), `Weights`, `Seesaw.IndexTypes` (importé par `DataExist`), `DataExist`. **0 erreur, 0 « COMPARAISON TENDUE »**, « Build completed successfully ». Les 11 messages « Try this » de `Magnitudes.lean:24:17` existent déjà dans les journaux de la construction d'origine.

7.2 — avec (a) et (b), mêmes modules (journal `essai_chaine_etape7_2.log`) : 0 erreur, 3 « COMPARAISON TENDUE » (dans `Magnitudes.lean`, lignes 154 et 163 de la copie, et `Seesaw/IndexTypes.lean:165`). Elles sont reprises dans le relevé de l'étape 9.

### Étape 8 : la reconstruction

Commande : `lake --no-cache build`, dans la copie, sous `timeout 14400` (quatre heures).

**Passe 1** (journal `essai_chaine_passe1.log`, 23:19:30 → 23:25:00) : « build failed ». Une **erreur**, sans rapport direct avec la sonde : `New/Columns/SizeEstimates.lean:103:34`, déclaration `Data.sum_allowedLoss_mul_log_le`, l'appel `D.le_of_hasLogBound (by grind [log_nonneg, scale])`. C'est l'appel à preuve explicite relevé à l'étape 1.3, que la sonde ne couvre pas. Les vingt premières lignes de l'erreur :
```
error: src/New/Columns/SizeEstimates.lean:103:34: `grind` failed
case grind.1.1.1
P : Parameters
D : Data P
U : Finset ℕ
h_1 : 0 ≤ D.logX₁
h_2 : D.HasLogUpper (↑(∑ i ∈ Icc 1 ⌊D.x₁⌋₊, (↑i)⁻¹)) (max 0 (Real.log D.logX₁) + if true = true then 1 else 0)
p : ℕ
h_3 : p ∈ U
h_4 : ¬(↑p < D.x₁ ∧ Nat.Prime p ∧ ¬(chiK P.d) ↑p = 1)
h : p = D.N
h_5 :
  ¬4 + (3 * D.logX * 5⁻¹ + 2) + (11 * D.logX + (Real.log D.logB * 5⁻¹ + P.c)) + D.logB +
        (D.logX * 2⁻¹ + Real.log D.logB + 32) <
      0 + (11 * D.logX + 0) + (D.logB + D.logX + 0) + 2 * Real.log D.logB + Real.log D.logX₁ + 0 + -1
left : 10 ^ 12 * P.c ≤ Real.log D.logB
left_1 : 100 * Real.log D.logB ≤ D.logX
left_2 : 10 ^ 6 * D.logX ≤ D.logX₁
left_3 : 10 ^ 6 * D.logX₁ ≤ D.logB
right_3 : 6 * Real.log D.logX₁ ≤ Real.log D.logB
```
Retouche (une seule preuve remplacée par `sorry`, dans la copie) :
```diff
--- <volume>/grh-lean/grh-compact/src/New/Columns/SizeEstimates.lean	2026-12-18 20:00:45.146901587 +0100
+++ <volume>/essai_chaine/grh-compact/src/New/Columns/SizeEstimates.lean	2026-12-19 23:25:20.211056253 +0100
@@ -100,4 +100,4 @@
       grind [c.div_lt_iff_lt_mul, mul_le_mul_left c D.le_m]
     use (p, 2); grind [mul_div_left]
   grw [h, ← single_le_sum (by bound) (a := (1, 0)) (by simpa)]
-  exacts [D.le_of_hasLogBound (by grind [log_nonneg, scale]), by positivity]
+  exacts [D.le_of_hasLogBound (by sorry), by positivity]
```
8.3 : après l'erreur, `lake` a **continué** à construire les modules qui n'en dépendent pas : 39 modules construits dans la passe 1. Ceux qui importent `SizeEstimates` n'ont pas été construits. Ils l'ont été à la passe 2.

**Passe 2** (journal `essai_chaine_passe2.log`, 23:25:20 → 23:34:20, 9 min) : « Build completed successfully (9843 jobs) », code 0, 47 modules construits (46 de `New` et `Main`). Aucune nouvelle erreur. **Une seule relance utilisée sur cinq.**

Relevé : `lake --no-build --no-cache build` (journal `essai_chaine_releve.log`, 6 s), « All targets up-to-date ». Lake y rejoue les messages gardés de chaque module. Le relevé ci-dessous est pris dans ce journal, pour avoir les messages de chaque module en un seul endroit.

### Étape 9 : le relevé

**9.1 Les « COMPARAISON TENDUE ».** Deux comptes, parce qu'ils diffèrent :
- lignes « COMPARAISON TENDUE » dans le journal : **14** (règle : message `info` qui commence par la marque) ;
- messages d'état de preuve affichés par `trace_state` : **15**, contenant **20** buts (règle : message `info` qui commence par `P : Parameters`, `case` ou `⊢` ; il y en a 0 dans les journaux de la construction d'origine, programme `compte_buts.py`).

Par position (programme `compte_buts.py`) :
```
position                                             marques  états  buts  ?m<?m
New/Columns/JetExponentBound.lean:214:45                   1      1     1      0
New/Columns/LocalStatement.lean:226:69                     1      1     1      0
New/Columns/LocalStatement.lean:240:28                     1      1     1      0
New/Columns/MarkedPrimeType.lean:67:18                     1      1     1      0
New/Data/Magnitudes.lean:154:88                            1      1     1      0
New/Data/Magnitudes.lean:163:80                            1      1     1      0
New/Exchange/RowsReached.lean:159:26                       1      1     6      5
New/Exchange/RowsReached.lean:159:69                       0      1     1      1
New/Rows/ComparisonForms.lean:158:14                       1      1     1      0
New/Rows/HeckeValueHeight.lean:174:28                      1      1     1      0
New/Rows/LiftVolumeHeight.lean:122:74                      1      1     1      0
New/Rows/LineArithmetic.lean:73:17                         1      1     1      0
New/Seesaw/IndexTypes.lean:165:2                           1      1     1      0
New/Selmer/FitTwistsExist.lean:53:62                       1      1     1      0
New/Trace/GoodIdempotent.lean:29:66                        1      1     1      0
TOTAL                                                     14     15    20      6
```
Surprises montrées, non arrangées :
- À `New/Exchange/RowsReached.lean:159:69` (`use D.nat_lt_of_hasLogBound`), un état est affiché **sans** sa ligne de marque.
- À `RowsReached.lean:159`, 6 buts sur 7 sont de la forme `?m.N < ?m.M` : les exposants n'étaient pas encore connus quand la preuve par défaut a tourné. La ligne est `any_goals first | exact D.le_of_hasLogBound | rfl | fun_prop | use D.nat_lt_of_hasLogBound | grw …`. Dans l'original, un `grind` qui échoue fait échouer l'alternative et `first` passe à la suivante. Avec la sonde, l'alternative réussit avec `sorry`. À cet endroit, la sonde change donc le chemin de la preuve, et ces buts ne sont pas des comparaisons de grandeurs qui ne se ferment plus.
- Les 4 marques de `of_mem_Icc` sont toutes dans le cas `case true` (borne haute).

Par sonde : `of_mem_Icc` 4, `le_of_hasLogBound` 10 (marques). Par sous-dossier (marques) : Columns 4, Rows 4, Data 2, Seesaw 1, Trace 1, Exchange 1, Selmer 1.

Pour chaque marque : fichier, ligne, déclaration (règle textuelle), but affiché par `trace_state` tel quel, et huit lignes de source **de la copie** autour (numéros de la copie ; seuls ceux de `Magnitudes.lean` diffèrent du dossier vérifié). Sortie de `releve.py` :
```
total : 14
par sonde : {'of_mem_Icc': 4, 'le_of_hasLogBound': 10}
par sous-dossier : {'Data': 2, 'Seesaw': 1, 'Trace': 1, 'Columns': 4, 'Rows': 4, 'Exchange': 1, 'Selmer': 1}
par déclaration : {'New/Data/Magnitudes.lean : instance (anonyme)': 2, 'New/Seesaw/IndexTypes.lean : instance (anonyme)': 1, 'New/Trace/GoodIdempotent.lean : instance (anonyme)': 1, 'New/Columns/JetExponentBound.lean : lemma Data.IsMarked.sum_lowColumns_le': 1, 'New/Columns/MarkedPrimeType.lean : theorem IsMarked.hasType_markOperator': 1, 'New/Columns/LocalStatement.lean : lemma Data.weylNormSq_Bmu_le': 1, 'New/Columns/LocalStatement.lean : lemma Data.IsMarked.hasType_prod_markOperator_pow': 1, 'New/Rows/LineArithmetic.lean : lemma Data.lineMultiplier_integral_and_small': 1, 'New/Exchange/RowsReached.lean : lemma Data.eq_zero_of_orthogonal_gridLevelForms': 1, 'New/Selmer/FitTwistsExist.lean : lemma exists_isFitFamily': 1, 'New/Rows/HeckeValueHeight.lean : lemma heightLe_inv_ratio': 1, 'New/Rows/ComparisonForms.lean : lemma normSqAt_comparisonForm_le': 1, 'New/Rows/LiftVolumeHeight.lean : lemma heightLe_liftVolume_ratio': 1}

#### New/Data/Magnitudes.lean:154:88 — sonde of_mem_Icc — instance (anonyme) (ligne 153 de la copie)
but affiché :
case true
P : Parameters
D : Data P
F G l l' c : ℝ
A B : ℕ
this :
  D.HasLogUpper (↑(3 ^ Nat.log 3 D.s))
    (max (Real.log D.logX₁) (if true = true then ↑1 else 0) + if true = true then 1 else 0)
⊢ if true = true then
    (((max (Real.log D.logX₁) (if true = true then ↑1 else 0) + if true = true then 1 else 0) +
          ↑5 * if true = true then ↑3 else 0) +
        ↑22 * if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) ≤
      11 * D.logX + if true = true then Real.log D.logB / 5 else 0
  else
    (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) ≤
      ((↑(Nat.log 3 D.s) * if false = true then ↑3 else 0) + ↑5 * if false = true then ↑3 else 0) +
        ↑22 * if false = true then 3 * D.logX / 5 + 2 else D.logX / 2
source (copie) :
  150: instance [HasLogBound D u (D.m ^ 22) l] :
  151:   HasLogBound D u (ofNat(2) ^ D.s) l := by cases D.m_pow; simp_all [pow_mul]
  152: 
  153: instance : HasLogBound D u (towerDeg D.s) (11 * D.logX + ite u (D.logB.log / 5) 0) := by
  154>   have := D.hasLogUpper_of_le (pow_log_le_add_one 3 D.s); rw [towerDeg, pow_add]; exact .of_mem_Icc
  155: 
  156: /-- `x¹¹ ≤ f ≤ e^c x¹¹ (log b)^{1/5}`. -/
  157: instance hasLogBound_f : HasLogBound D u D.f (11 * D.logX + ite u (D.logB.log / 5 + P.c) 0) :=

#### New/Data/Magnitudes.lean:163:80 — sonde of_mem_Icc — instance (anonyme) (ligne 163 de la copie)
but affiché :
case true
P : Parameters
D : Data P
F G l l' c : ℝ
A B : ℕ
⊢ if true = true then
    (max (5 * D.logX + if true = true then 3 else -2)
          ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
            (max (5 * D.logX + if true = true then 8 else 0) (if true = true then ↑1 else 0) +
              if true = true then 1 else 0)) +
        if true = true then 1 else 0) ≤
      5.5 * D.logX + if true = true then 12 else 0
  else
    (5.5 * D.logX + if true = true then 12 else 0) ≤
      max (5 * D.logX + if false = true then 3 else -2)
          ((if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
            (max (5 * D.logX + if false = true then 8 else 0) (if false = true then ↑1 else 0) +
              if false = true then 1 else 0)) +
        if false = true then 1 else 0
source (copie) :
  159: 
  160: instance {S : Finset D.Φ} [D.HasLogUpper D.f l] : D.HasLogUpper #S l :=
  161:   D.hasLogUpper_of_le (card_le_univ _)
  162: 
  163> instance : HasLogBound D u (D.n D.m) (5.5 * D.logX + ite u 12 0) := n.eq_1 .. ▸ .of_mem_Icc
  164: 
  165: instance (i) : HasLogBound D u (D.g i) (ite u 11 10 * D.logB) := .of_mem_Icc _ _ (g_mem ..)
  166: 

#### New/Seesaw/IndexTypes.lean:165:2 — sonde of_mem_Icc — instance (anonyme) (ligne 164 de la copie)
but affiché :
case true
P : Parameters
D : Data P
w : FinPlace D.E
a n j : ℕ
S T α : Type
⊢ if true = true then
    ((if true = true then 30 else 0) + if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + Real.log D.logB ≤
      D.logX / 2 + Real.log D.logB + if true = true then 32 else 0
  else
    (D.logX / 2 + Real.log D.logB + if true = true then 32 else 0) ≤
      (if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) + Real.log D.logB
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
case true
P : Parameters
D : Data P
ϑ : D.TameChar
j : ℕ
s : D.RowIndex → ℤˣ
V : Space D.E D.RowIndex s
⊢ if true = true then
    (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) ≤ D.logX / 2 + if true = true then 2 else -4
  else
    (D.logX / 2 + if true = true then 2 else -4) ≤
      (if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) + -if true = true then 4 else 0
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
          -if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
      if true = true then 1 else 0) <
    (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
          (D.logB + D.logX + if false = true then 1 else 0) +
        ↑2 * Real.log D.logB +
      -if true = true then 3 * D.logX / 5 + 2 else D.logX / 2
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
⊢ (max (0 + -if false = true then 3 * D.logX / 5 + 2 else D.logX / 2)
        (↑2 * Real.log D.logX₁ + -(5 * D.logX + if false = true then 3 else -2)) +
      if true = true then 1 else 0) <
    Real.log D.logB + -if true = true then 3 * D.logX / 5 + 2 else D.logX / 2
source (copie) :
   63:     @le_exp_of_log_le ((_ ^ d) ^ _) (D.logB / 2) (by simpa using D.le_of_hasLogBound)]
   64:   use D.le_of_hasLogBound
   65:   grw (transparency := default) [← le_pow hd.pos, ← (lt_two_mul_self r0).nat_succ_le, pow_succ,
   66:     ← p.cast_pow, ← le_pow_clog h₀.1.one_lt]
   67>   field_simp; use D.le_of_hasLogBound; all_goals bound [D.le_m, h₀.1.pos]
   68: 

#### New/Columns/LocalStatement.lean:226:69 — sonde le_of_hasLogBound — lemma Data.weylNormSq_Bmu_le (ligne 201 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max
        (max
            (max
                (max
                    (max
                        (max
                            (max
                                (max
                                    (max
                                        (max (D.logX * 70)
                                            (((D.logB + D.logX + if true = true then 1 else 0) +
                                                      (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                                    if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                                  D.logB / 2 +
                                                -(max 0 (D.logB + D.logX + if false = true then 1 else 0) +
                                                    if false = true then 1 else 0) +
                                              if true = true then 2 else 0) +
                                          if true = true then 1 else 0)
                                        ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) + D.logB +
                                            (D.logX / 2 + log D.logB + if true = true then 32 else 0) +
                                          if true = true then 2 else 0) +
                                      if true = true then 1 else 0)
                                    (((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                          ↑2 * if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                        D.logB / 2 +
                                      ↑2 * (40 * D.logX + if true = true then 25 else 0)) +
                                  if true = true then 1 else 0)
                                (((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                    ↑2 * if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                  (D.logB + if true = true then 2 else -2)) +
                              if true = true then 1 else 0)
                            (((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                ↑2 * if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                              (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0)) +
                          if true = true then 1 else 0)
                        ((D.logB + if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                          if true = true then 2 else 0) +
                      if true = true then 1 else 0)
                    ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + D.logX * 30 +
                      if true = true then 2 else 0) +
                  if true = true then 1 else 0)
                ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                  ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                    (2 + D.logB +
                      (max (99 + log D.logB)
                          (max (2 + D.logB) (-(D.logB + if false = true then 1 else -D.logX₁)) - 99 * D.logB) +
                        1)))) +
              1)
            ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                ((max
                      (max (99 + log D.logB)
                          (max (if true = true then 0 else -13 * D.logX) (-if false = true then 0 else -13 * D.logX) -
                            99 * D.logB) +
                        1)
                      (max (99 + log D.logB)
                          (max (-((if false = true then 22 else 20) * D.logB))
                              (- -((if true = true then 22 else 20) * D.logB)) -
                            99 * D.logB) +
                        1) +
                    if true = true then 1 else 0) +
                  (2 + D.logB)))) +
          if true = true then 1 else 0)
        (D.logX * 60 + if true = true then 2 else 0) +
      if true = true then 1 else 0) <
    (D.logB + D.logX + if false = true then 1 else 0) +
        (11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
      ↑3 * log D.logB
source (copie) :
  222:     grw [(?_ : _ * _ + _ ≤ D.b), (?_ : D.k + _ ≤ √D.b)]
  223:     repeat use D.le_of_hasLogBound]
  224:   simp [heightPerRow, dirCost, jetSize, (D.le_of_hasLogBound : D.nominalWeight _ ≤ D.a), gain,
  225:     forcedPart, κ, apply_ite, ← mul_sum, sum_mul, add_mul, mul_assoc, (filter ..).sum_comm,
  226>     D.primeSum_eq_sum_localAsk .refl, -tsub_le_iff_right]; ring; use D.le_of_hasLogBound)
  227: 
  228: seal Space.weightRep Space.embFin
  229: 

#### New/Columns/LocalStatement.lean:240:28 — sonde le_of_hasLogBound — lemma Data.IsMarked.hasType_prod_markOperator_pow (ligne 233 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
      (max
          (max
              ((if true = true then 128 else 0) +
                      ((D.logB + D.logX + if true = true then 1 else 0) +
                        (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0)) +
                    log D.logB +
                  ↑14 * D.logX +
                -if false = true then 3 * D.logX / 5 + 2 else D.logX / 2)
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                (max
                    (((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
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

#### New/Rows/LineArithmetic.lean:73:17 — sonde le_of_hasLogBound — lemma Data.lineMultiplier_integral_and_small (ligne 30 de la copie)
but affiché :

source (copie) :
   69:     clear * - g d H₀ H₁; repeat grw [D.card_stdClasses_le_exp principalLevel_le_Kf]
   70:     grw [H₁, g, card_eq_nat_card, card_GL_le, Modulus.card_resRing_le
   71:       (levelModulus_ideal_le norm_mul_gProd_pow_mem_modulus), ← le_exp_of_log_le]
   72:     all_goals simp [log_mul, ne, log_sqrt, pos, sqrt_eq_zero', ← pow_mul, twist_one_spec]
   73>     grw [d]; use D.le_of_hasLogBound
   74:   swap; ext l; simp [Y, -Pi.single_apply, inv_mul_cancel_comm, ← Pi.evalAlgHom_apply ℂ _ l (_ • _),
   75:     lineMultiplier, bigChar, E, carrierXi, mul_classSum,
   76:     map_classSum, ↓← Int.cast_smul_eq_zsmul ℂ H, modKernelI]; ac_rfl

#### New/Exchange/RowsReached.lean:159:26 — sonde le_of_hasLogBound — lemma Data.eq_zero_of_orthogonal_gridLevelForms (ligne 142 de la copie)
but affiché :
P : Parameters
D : Data P
e : (z : Bool) → D.InitIndex 0 ⊕ Fin (2 * D.ϱ + 2 + z.toNat) ≃ D.GridIndex z 0 0
S : ∀ (z : Bool) (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) (e z)
o : Monotone fun x ↦ √↑D.gProd ^ x
a : ∀ (x1 : Bool) (x2 : D.Φ) (x : D.GridIndex x1 ⊥ ⊥), |D.gridParam x1 0 ⊥ ⊥ x2 x| ≤ ↑⌈20 * D.b⌉₊
this : D.HasLogLower ((fun x ↦ √↑D.gProd ^ x) ⌈D.x⌉₊) (↑3 * ((if false = true then 22 else 20) * D.logB / 2))
⊢ ?m.837 < ?m.838
P : Parameters
D : Data P
e : (z : Bool) → D.InitIndex 0 ⊕ Fin (2 * D.ϱ + 2 + z.toNat) ≃ D.GridIndex z 0 0
S : ∀ (z : Bool) (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) (e z)
o : Monotone fun x ↦ √↑D.gProd ^ x
a : ∀ (x1 : Bool) (x2 : D.Φ) (x : D.GridIndex x1 ⊥ ⊥), |D.gridParam x1 0 ⊥ ⊥ x2 x| ≤ ↑⌈20 * D.b⌉₊
this : D.HasLogLower ((fun x ↦ √↑D.gProd ^ x) ⌈D.x⌉₊) (↑3 * ((if false = true then 22 else 20) * D.logB / 2))
⊢ ?m.855 < ?m.856
P : Parameters
D : Data P
e : (z : Bool) → D.InitIndex 0 ⊕ Fin (2 * D.ϱ + 2 + z.toNat) ≃ D.GridIndex z 0 0
S : ∀ (z : Bool) (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) (e z)
o : Monotone fun x ↦ √↑D.gProd ^ x
a : ∀ (x1 : Bool) (x2 : D.Φ) (x : D.GridIndex x1 ⊥ ⊥), |D.gridParam x1 0 ⊥ ⊥ x2 x| ≤ ↑⌈20 * D.b⌉₊
this : D.HasLogLower ((fun x ↦ √↑D.gProd ^ x) ⌈D.x⌉₊) (↑3 * ((if false = true then 22 else 20) * D.logB / 2))
⊢ ?m.873 < ?m.874
P : Parameters
D : Data P
⊢ ↑2 *
      (↑2 * (max (5 * D.logX + if true = true then 3 else 0) 0 + if true = true then 1 else 0) +
        ↑(2 * D.ϱ + 2 + (2 * D.ϱ + 2 + 1)) * ((if true = true then 6 else 0) + (2 + D.logB))) <
    ↑3 * ((if false = true then 22 else 20) * D.logB / 2)
P : Parameters
D : Data P
e : (z : Bool) → D.InitIndex 0 ⊕ Fin (2 * D.ϱ + 2 + z.toNat) ≃ D.GridIndex z 0 0
S : ∀ (z : Bool) (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) (e z)
o : Monotone fun x ↦ √↑D.gProd ^ x
a : ∀ (x1 : Bool) (x2 : D.Φ) (x : D.GridIndex x1 ⊥ ⊥), |D.gridParam x1 0 ⊥ ⊥ x2 x| ≤ ↑⌈20 * D.b⌉₊
this : D.HasLogLower ((fun x ↦ √↑D.gProd ^ x) ⌈D.x⌉₊) (↑3 * ((if false = true then 22 else 20) * D.logB / 2))
w : NumberField.InfinitePlace D.E
ω : ↥(USign (D.signsY 0 ⊕ᵥ 1))
x✝ :
  have j :=
    (MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
      ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1));
  ‖↑↑ω‖ ≤
      ↑(Fintype.card (D.Y 0 ⊕ Unit)) ^ 2 *
        (6 * ↑(D.w 0 w)) ^ (2 * D.ϱ + 2 + false.toNat + (2 * D.ϱ + 2 + false.toNat + 1)) ∧
    IsTwoFactor (D.gridParam false 0 0 0 w) (-D.gridParam true 0 0 0 w) j (⇑(e true) ∘ Sum.inl) (↑(D.w 0 w)) (e false)
        0 ∧
      ∀ (s : ↥(U (signMatrix (D.signsY 0)))), (subOnePair j s).2 = ↑↑ω⁻¹ * fromBlocks (subOnePair j s).1 0 0 0 * ↑↑ω
c :
  ‖↑↑ω‖ ≤
    ↑(Fintype.card (D.Y 0 ⊕ Unit)) ^ 2 *
      (6 * ↑(D.w 0 w)) ^ (2 * D.ϱ + 2 + false.toNat + (2 * D.ϱ + 2 + false.toNat + 1))
T :
  IsTwoFactor (D.gridParam false 0 0 0 w) (-D.gridParam true 0 0 0 w)
    ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
      ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
    (⇑(e true) ∘ Sum.inl) (↑(D.w 0 w)) (e false) 0
A :
  ∀ (s : ↥(U (signMatrix (D.signsY 0)))),
    (subOnePair
          ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
            ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
          s).2 =
      ↑↑ω⁻¹ *
          fromBlocks
            (subOnePair
                ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
                  ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
                s).1
            0 0 0 *
        ↑↑ω
b : ‖↑↑ω‖ ^ 2 ≤ √↑D.gProd ^ ⌈D.x⌉₊
⊢ ?m.1071 < ?m.1072
P : Parameters
D : Data P
e : (z : Bool) → D.InitIndex 0 ⊕ Fin (2 * D.ϱ + 2 + z.toNat) ≃ D.GridIndex z 0 0
S : ∀ (z : Bool) (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) (e z)
o : Monotone fun x ↦ √↑D.gProd ^ x
a : ∀ (x1 : Bool) (x2 : D.Φ) (x : D.GridIndex x1 ⊥ ⊥), |D.gridParam x1 0 ⊥ ⊥ x2 x| ≤ ↑⌈20 * D.b⌉₊
this : D.HasLogLower ((fun x ↦ √↑D.gProd ^ x) ⌈D.x⌉₊) (↑3 * ((if false = true then 22 else 20) * D.logB / 2))
w : NumberField.InfinitePlace D.E
ω : ↥(USign (D.signsY 0 ⊕ᵥ 1))
x✝ :
  have j :=
    (MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
      ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1));
  ‖↑↑ω‖ ≤
      ↑(Fintype.card (D.Y 0 ⊕ Unit)) ^ 2 *
        (6 * ↑(D.w 0 w)) ^ (2 * D.ϱ + 2 + false.toNat + (2 * D.ϱ + 2 + false.toNat + 1)) ∧
    IsTwoFactor (D.gridParam false 0 0 0 w) (-D.gridParam true 0 0 0 w) j (⇑(e true) ∘ Sum.inl) (↑(D.w 0 w)) (e false)
        0 ∧
      ∀ (s : ↥(U (signMatrix (D.signsY 0)))), (subOnePair j s).2 = ↑↑ω⁻¹ * fromBlocks (subOnePair j s).1 0 0 0 * ↑↑ω
c :
  ‖↑↑ω‖ ≤
    ↑(Fintype.card (D.Y 0 ⊕ Unit)) ^ 2 *
      (6 * ↑(D.w 0 w)) ^ (2 * D.ϱ + 2 + false.toNat + (2 * D.ϱ + 2 + false.toNat + 1))
T :
  IsTwoFactor (D.gridParam false 0 0 0 w) (-D.gridParam true 0 0 0 w)
    ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
      ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
    (⇑(e true) ∘ Sum.inl) (↑(D.w 0 w)) (e false) 0
A :
  ∀ (s : ↥(U (signMatrix (D.signsY 0)))),
    (subOnePair
          ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
            ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
          s).2 =
      ↑↑ω⁻¹ *
          fromBlocks
            (subOnePair
                ((MonoidHom.id ↥(U (signMatrix (D.signsY 0)))).prod
                  ((MulEquiv.symm (MulAut.conj ω)).toMonoidHom.comp (inl (D.signsY 0) 1)))
                s).1
            0 0 0 *
        ↑↑ω
b : ‖↑↑ω‖ ^ 2 ≤ √↑D.gProd ^ ⌈D.x⌉₊
⊢ ?m.1177 < ?m.1178
source (copie) :
  155:       grw [eq_add_of_sub_eq (A s), norm_add_le, norm_mul₃_le, ← b, U.norm_inv, norm_fromBlocks, o]
  156:       simp [sq]).trans_eq congr(_ * ‖$(?_)‖)⟩) ((S _ w).exists_isTwoFactor_restriction (by grind)
  157:     (D.gridSigns_zero ▸ S ..) (D.gridSigns_zero ▸ hasGap_gridParam ..) D.le_of_hasLogBound)
  158:   any_goals simp [HCParam.laplaceIntegrand, gapThreshold, cuspConst, ↓card_rowIndex]
  159>   any_goals first | exact D.le_of_hasLogBound | rfl | fun_prop | use D.nat_lt_of_hasLogBound | grw
  160:     [(D.le_of_hasLogBound : _ + 1 ≤ √D.gProd),
  161:     (D.le_of_hasLogBound : 6 * _ ≤ √D.gProd), ← pow_add, ← pow_mul] | simp_all [← pow_mul]
  162:   repeat use o D.nat_le_of_hasLogBound

#### New/Selmer/FitTwistsExist.lean:53:62 — sonde le_of_hasLogBound — lemma exists_isFitFamily (ligne 24 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (if true = true then 4 else 0) +
      ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
        ((↑6 * if true = true then 10 else 0) +
          ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + -(5 * D.logX + if false = true then 3 else -2) +
            (max
                ((D.logB + if true = true then 2 else -2) +
                  (max (99 + log D.logB)
                      (max ((if true = true then 22 else 20) * D.logB) (-((if false = true then 22 else 20) * D.logB)) -
                        99 * D.logB) +
                    1))
                (max
                    ((if true = true then ↑2 else 0) + (D.logB + if true = true then 2 else -2) +
                      (max (99 + log D.logB)
                          (max ((if true = true then ↑2 else 0) + (D.logB + if true = true then 2 else -2))
                              (-((if false = true then ↑2 else 0) + (D.logB + if false = true then 2 else -2))) -
                            99 * D.logB) +
                        1))
                    (↑3 * (40 * D.logX + if true = true then 25 else 0) +
                      ((max ((if true = true then ↑30 else 0) + ↑3 * (40 * D.logX + if true = true then 25 else 0))
                            ((if true = true then ↑30 else 0) + ↑3 * (40 * D.logX + if true = true then 25 else 0)) +
                          if true = true then 1 else 0) +
                        (max (99 + log D.logB)
                            (max
                                (max (D.logB + if true = true then 2 else -2)
                                    ((if true = true then 30 else 0) +
                                      ↑3 * (40 * D.logX + if true = true then 25 else 0)) +
                                  if true = true then 1 else 0)
                                (-(max (D.logB + if false = true then 2 else -2)
                                      ((if false = true then 30 else 0) +
                                        ↑3 * (40 * D.logX + if false = true then 25 else 0)) +
                                    if false = true then 1 else 0)) -
                              99 * D.logB) +
                          1))) +
                  if true = true then 1 else 0) +
              if true = true then 1 else 0)))) <
    (11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
            (D.logB + D.logX + if false = true then 1 else 0) +
          ↑3 * log D.logB +
        -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2)) +
      -if true = true then 2 else 0
source (copie) :
   49:       Nat.card_Ioc, tsub_tsub_le_tsub_add, add_tsub_cancel_left]
   50:     push_cast [↓log_of_nat_eq_posLog, sub_half, Nat.cast_natAbs, abs_discr_eq_rootDiscr_pow,
   51:       finrank_eq_two_mul_card_infinitePlace]
   52:     any_goals exact neg_one_lt_zero.le.trans (Nat.cast_nonneg _)
   53>     exacts [⟨add_halves D.B₀ ▸ add_le_add D.le_of_hasLogBound D.le_of_hasLogBound,
   54:       D.le_of_hasLogBound⟩, D.nat_le_of_hasLogBound, D.algebraMap_mem_cycloField]
   55:   use τ, fun κ ↦ (@coprime_q_of_isAuxiliary _ _ _ ⟨⟩ _ (H κ ⟨1, .refl,
   56:     D.nat_le_of_hasLogBound⟩).1.1).1, fun j ↦ ⟨_, s, fun κ ↦

#### New/Rows/HeckeValueHeight.lean:174:28 — sonde le_of_hasLogBound — lemma heightLe_inv_ratio (ligne 154 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max (↑34 * D.logX)
        (max (↑34 * D.logX)
            (max
                (((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                      if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                    -(5 * D.logX + if false = true then 3 else -2) +
                  D.logB)
                (↑34 * D.logX) +
              if true = true then 1 else 0) +
          if true = true then 1 else 0) +
      if true = true then 1 else 0) <
    (11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
          (D.logB + D.logX + if false = true then 1 else 0) +
        ↑3 * log D.logB +
      -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2))
source (copie) :
  170:       l.1 ^ (-D.forcedPart l.1) ≤ ‖ιₚ (N ^ 2 * inner ℂ Ξ (Pair.trivialLift H ϑ) / q₂.ratio ϑ)‖ := ?_
  171:   have hV (σ : ℂ ≃+* ℂ) : ‖σ V‖ ≤ exp D.B₀ := by
  172:     choose _ _ _ h using exists_factorisation_le (σ : ℂ →+* ℂ) e 1
  173:     simp at h; grw [h, ht]; repeat grw [norm_conj_intAlgPart_le]
  174>     use D.le_of_hasLogBound D.lt_of_hasLogBound; all_goals apply_assumption
  175:   refine (((heightLe_norm_trivialLift_sq hE).mul
  176:     ((o.3 j q₂ 1 (by simpa [Pair.IsRamified, c₂] using D.omega_zpow_ne_one 1)).pow 2)).mul
  177:     (y' := fun ι ↦ (q₂.ratio ((θ ι).powTwist j) / ‖Pair.trivialLift H ((θ ι).powTwist j)‖) ^ 2 /

#### New/Rows/ComparisonForms.lean:158:14 — sonde le_of_hasLogBound — lemma normSqAt_comparisonForm_le (ligne 131 de la copie)
but affiché :
P : Parameters
D : Data P
⊢ (max
        ((if true = true then 3 else 0) +
          ↑2 *
            ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
              ((max (5 * D.logX + if true = true then 3 else 0)
                    ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
                  if true = true then 1 else 0) +
                ((max (5 * D.logX + if true = true then 3 else 0)
                      ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
                    if true = true then 1 else 0) +
                  (40 * D.logX + if true = true then 27 else 0)))))
        (max
            ((if true = true then 2 else 0) +
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                  (max
                      ((max ((if true = true then 2 else 0) + if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                            (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                          if true = true then 1 else 0) +
                        (max (D.logB + if true = true then 2 else -2)
                            (max (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0)
                                (max (40 * D.logX + if true = true then 27 else 0)
                                    ((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                      (40 * D.logX + if true = true then 27 else 0)) +
                                  if true = true then 1 else 0) +
                              if true = true then 1 else 0) +
                          if true = true then 1 else 0))
                      ((max (5 * D.logX + if true = true then 3 else 0)
                            ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
                          if true = true then 1 else 0) +
                        ((max (5 * D.logX + if true = true then 3 else 0)
                              ((if true = true then 5 else 0) + (5 * D.logX + if true = true then 3 else 0)) +
                            if true = true then 1 else 0) +
                          (40 * D.logX + if true = true then 27 else 0))) +
                    if true = true then 1 else 0) +
                (max (99 + log D.logB)
                    (max ((if true = true then 22 else 20) * D.logB) (-((if false = true then 22 else 20) * D.logB)) -
                      99 * D.logB) +
                  1)))
            (max D.logB
                (max
                    ((if true = true then 2 else 0) +
                      ((max ((if true = true then 2 else 0) + if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                            (if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                          if true = true then 1 else 0) +
                        ((max (5 * D.logX + if true = true then 3 else 0)
                              (max
                                  ((if true = true then 9 else 0) +
                                    if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                                  0 +
                                if true = true then 1 else 0) +
                            if true = true then 1 else 0) +
                          ((if true = true then 2 else 0) +
                              (11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                            ((if true = true then 2 else 0) +
                              (max (99 + log D.logB)
                                  (max ((if true = true then 22 else 20) * D.logB)
                                      (-((if false = true then 22 else 20) * D.logB)) -
                                    99 * D.logB) +
                                1))))))
                    (max ((if true = true then 2 else 0) + D.logB)
                        (max
                            ((if true = true then 2 else 0) +
                              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                                ((40 * D.logX + if true = true then 25 else 0) +
                                  (((if true = true then 2 else 0) +
                                      if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                                    (max
                                        ((if true = true then 6 else 0) +
                                          if true = true then 3 * D.logX / 5 + 2 else D.logX / 2)
                                        0 +
                                      if true = true then 1 else 0)))))
                            (max ((if true = true then 2 else 0) + D.logB)
                                (max ((if true = true then 2 else 0) + D.logB)
                                    ((if true = true then 2 else 0) + 32 * D.logX) +
                                  if true = true then 1 else 0) +
                              if true = true then 1 else 0) +
                          if true = true then 1 else 0) +
                      if true = true then 1 else 0) +
                  if true = true then 1 else 0) +
              if true = true then 1 else 0) +
          if true = true then 1 else 0) +
      if true = true then 1 else 0) <
    (5 * D.logX + if false = true then 3 else 0) +
      ((11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
            (D.logB + D.logX + if false = true then 1 else 0) +
          ↑3 * log D.logB +
        -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2)))
source (copie) :
  154:     fun _ _ ↦ sum_le_sum fun _ e ↦ mul_le_mul' (mem_range_le e) (hm ..)), ← le_exp_of_log_le]
  155:   simp (disch := positivity) [log_mul, this, twist_one_spec, add_assoc]
  156:   grw +useKAbstract [@log_le_self (_ + _), @log_le_self (_ * _), ← sq, Nat.sub_sub, Nat.sub_sub,
  157:     reducedHalfGap, Nat.sub_le, Nat.sub_le]
  158>   simpa using D.le_of_hasLogBound; any_goals first | positivity | simp [*, twist_one_spec] <;> lia
  159:   simp [DividedSplitting.productForm]
  160:   grw (transparency := default) [weylNormSq_deltaForm_le isOfFinOrder_level_char, map_cartanProduct
  161:     (f := σ.toRingHom), weylNormSq_cartanProduct, ((lineScale j).2.2 ..).2 rfl, single_le_sum (f :=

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
                  -((if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                      (5 * D.logX + if false = true then 3 else -2)))))
            ((5 * D.logX + if true = true then 3 else 0) +
              ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                    (D.logB + D.logX + if true = true then 1 else 0) +
                  ↑3 * log D.logB +
                -((if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                    (5 * D.logX + if false = true then 3 else -2)))) +
          if true = true then 1 else 0)
        (max
            (((if true = true then 10 else 0) + if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + ↑999 * D.logX)
            ((5 * D.logX + if true = true then 3 else -2) +
              ((if true = true then 6 else 0) +
                ((11 * D.logX + if true = true then log D.logB / 5 + P.c else 0) +
                      (D.logB + D.logX + if true = true then 1 else 0) +
                    ↑3 * log D.logB +
                  -((if false = true then 3 * D.logX / 5 + 2 else D.logX / 2) +
                      (5 * D.logX + if false = true then 3 else -2))))) +
          if true = true then 1 else 0) +
      if true = true then 1 else 0) <
    (5 * D.logX + if false = true then 3 else -2) +
      (log D.logB +
        ((11 * D.logX + if false = true then log D.logB / 5 + P.c else 0) +
              (D.logB + D.logX + if false = true then 1 else 0) +
            ↑3 * log D.logB +
          -((if true = true then 3 * D.logX / 5 + 2 else D.logX / 2) + (5 * D.logX + if true = true then 3 else -2))))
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
**9.2 Les déclarations touchées**, `#check` et documentation pris dans le dossier vérifié (volume en lecture seule ; journal `essai_chaine_fiches.log`). Noms complets retrouvés dans `graphe.tsv` à partir du nom écrit dans le fichier et du module.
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
@@FICHE Data.weylNormSq_Bmu_le	thm	New.Columns.LocalStatement	lignes 198-226
@@DOC Size bound. Let Ψ be good for the trivial twist, σ in Aut ℂ. If a column φ has ‖σφ‖² ≤ e^B
everywhere, then ‖σB_μφ‖² ≤ exp(B + h₀ + 2∑_p gain(p) log p + fa(log b)³) everywhere, p < x₁
non-split, h₀ = `Data.heightPerRow`. 
@@FINDOC
Data.weylNormSq_Bmu_le {P : Parameters} {D : Data P} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum 1 Ψ)
  {σ : ℂ ≃+* ℂ} {φ : ↥D.Column} {B : ℝ} (hB : ∀ (g : Gf D.E (D.X 0)), weylNormSq (⇑σ ∘ ↑↑φ g) ≤ Real.exp B)
  (h : ↥(U 1)) :
  weylNormSq (⇑σ ∘ ↑((Data.Bμ Data.TameChar.one Ψ) φ) h) ≤
    Real.exp (B + D.heightPerRow + 2 * ∑ p ∈ D.nonsplitPrimes, D.gain p * Real.log ↑p + D.budget)
@@FICHE Data.IsMarked.hasType_prod_markOperator_pow	thm	New.Columns.LocalStatement	lignes 230-240
@@DOC For marked Λ, Y = ∏_{l∈Λ} `Data.IsMarked.markOperator` l and M the integral columns: Y^m keeps
M, and [M : Y^m M + p^{j_p} M] divides p^c (`IndexDvd`) for some natural
c ≤ 3·loss(p)·dim(columns). 
@@FINDOC
Data.IsMarked.hasType_prod_markOperator_pow {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)]
  [PadicPlace p] {Λ : Finset (FinPlace D.E)} (hΛ : Data.IsMarked Λ) :
  HasType (↑p) Data.integralColumns (D.jetCeil p) ((List.map hΛ.markOperator Λ.attach.toList).prod ^ D.m)
    (3 * D.loss p * ↑(Module.finrank ℂ (SubmoduleElem D.Column)))
@@FICHE Data.lineMultiplier_integral_and_small	thm	New.Rows.LineArithmetic	lignes 25-105
@@DOC One c ≠ 0, depending on j, makes every y = conj(c·`Data.lineMultiplier` ϑ j i h) integral at h
(`weylGauge` ≤ 1) for all ι: ℂ → ℂ_p, p prime to N(Q); if Q = ∅, all Aut(ℂ)-conjugates have squared
norm ≤ exp(rB₀).

Twisted theta forms lie on one line. 
@@FINDOC
Data.lineMultiplier_integral_and_small {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) :
  ∃ c,
    c ≠ 0 ∧
      ∀ (i : Data.MemberIndex j) (ϑ : D.TameChar)
        (h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex)),
        have y := star (c • Data.lineMultiplier ϑ j i h);
        (∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p],
            p.Coprime ϑ.levelNorm → weylGauge (Data.untwistedAuxPair j).colsPlus 0 h y ≤ 1) ∧
          (ϑ.Q = ∅ → ∀ (φ : ℂ ≃+* ℂ), weylNormSq (⇑φ ∘ y) ≤ Real.exp (↑D.r * D.B₀))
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
@@FICHE exists_isFitFamily	thm	New.Selmer.FitTwistsExist	lignes 20-65
@@DOC All data D have m-fold twists ϑ_ι, one for each prime ℓ and isomorphism ι: ℂ ≅ ℚ̄_ℓ, such that
the family (ϑ_ι^n) is fit (`Data.IsFitFamily`) for 1 ≤ n ≤ m.

A twist with few congruences for each prime. 
@@FINDOC
exists_isFitFamily {P : Parameters} (D : Data P) : ∃ θ, D.IsFitFamily θ
@@FICHE Data.heightLe_inv_ratio	thm	New.Rows.HeckeValueHeight	lignes 149-216
@@DOC For m-fold twists θ(ι) satisfying `Data.IsFitFamily`, 1 ≤ j ≤ m and a pair p of rank one for j
(`Data.Pair.IsRankOne`), the inverse L-value ratios 1/ρ_p(θ(ι)^j), ρ = `Data.Pair.ratio`, have
height (`HeightLe`) at most 6B₀ − 𝖴, 𝖴 = `Data.dirCost`.

Each ratio of Hecke values repays one direction. 
@@FINDOC
Data.heightLe_inv_ratio {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist} (o : D.IsFitFamily θ)
  (j : ↑D.LiftIndex) (p : D.Pair) (hE : p.IsRankOne ↑j) :
  HeightLe (6 * D.B₀ - D.dirCost) fun ι => (p.ratio ((θ ι).powTwist j).toTameChar)⁻¹
@@FICHE normSqAt_comparisonForm_le	thm	New.Rows.ComparisonForms	lignes 128-163
@@DOC At the trivial twist, for every table ζ and automorphism σ of ℂ: 𝖧·‖gl ζ‖²_σ ≤ exp(2rB₀)·∑_a
‖σζ_a‖², with 𝖧 the hook number (`hookNumber`) of the weight of the table vectors on V° and
gl = `comparisonForm`. 
@@FINDOC
normSqAt_comparisonForm_le {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ζ : Data.Tables j) (σ : ℂ ≃+* ℂ) :
  ↑(smallHookNumber j) * LevelPlaces.LevelForm.normSqAt ((comparisonForm j 1) ζ) σ ≤
    Real.exp (2 * (↑D.r * D.B₀)) * ∑ a, weylNormSq (⇑σ ∘ ζ.ofLp a)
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
@@FICHE Data.sum_allowedLoss_mul_log_le	thm	New.Columns.SizeEstimates	lignes 86-103
@@DOC For every finite set U of natural numbers, ∑_{p∈U} err(p) log p ≤ fa(log b)³, with
err = `Data.allowedLoss` the allowed loss; the bound is `Data.budget`. 
@@FINDOC
Data.sum_allowedLoss_mul_log_le {P : Parameters} (D : Data P) (U : Finset ℕ) :
  ∑ p ∈ U, D.allowedLoss p * Real.log ↑p ≤ D.budget
code 0

real	1m3,860s
user	0m0,053s
sys	0m0,062s
```
**9.3 Preuves remplacées à la main par `sorry`** : une seule, `Data.sum_allowedLoss_mul_log_le` (`New/Columns/SizeEstimates.lean:103`), avec son erreur à l'étape 8. Aucune à l'étape 6 : la preuve de l'instance (a) passe sans retouche.

Avertissements « declaration uses `sorry` » dans le journal de relevé : 15 déclarations. Ce sont les 14 où la sonde a mis un `sorry` (les deux positions de `RowsReached.lean:159` sont dans la même déclaration ; les deux de `LocalStatement.lean` dans deux déclarations différentes) et la preuve remplacée à la main :
```
warning: src/New/Data/Magnitudes.lean:153:0: declaration uses `sorry`
warning: src/New/Data/Magnitudes.lean:163:0: declaration uses `sorry`
warning: src/New/Seesaw/IndexTypes.lean:164:0: declaration uses `sorry`
warning: src/New/Columns/SizeEstimates.lean:88:6: declaration uses `sorry`
warning: src/New/Trace/GoodIdempotent.lean:29:0: declaration uses `sorry`
warning: src/New/Columns/JetExponentBound.lean:208:6: declaration uses `sorry`
warning: src/New/Columns/MarkedPrimeType.lean:15:8: declaration uses `sorry`
warning: src/New/Columns/LocalStatement.lean:201:6: declaration uses `sorry`
warning: src/New/Columns/LocalStatement.lean:233:6: declaration uses `sorry`
warning: src/New/Rows/LineArithmetic.lean:30:6: declaration uses `sorry`
warning: src/New/Exchange/RowsReached.lean:142:6: declaration uses `sorry`
warning: src/New/Selmer/FitTwistsExist.lean:24:6: declaration uses `sorry`
warning: src/New/Rows/HeckeValueHeight.lean:154:6: declaration uses `sorry`
warning: src/New/Rows/ComparisonForms.lean:131:6: declaration uses `sorry`
warning: src/New/Rows/LiftVolumeHeight.lean:103:6: declaration uses `sorry`
```
**9.4 Modules non construits** : aucun. Le relevé dit « All targets up-to-date (9843 jobs) ».

**9.5 Dossier vérifié, pour finir** (volume en lecture seule ; journal `essai_chaine_etape9_5.log`) : identique à l'étape 0.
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

real	0m5,737s
user	0m0,044s
sys	0m0,034s
```
**9.6** Taille de `<volume>/essai_chaine/` : 15 075 459 624 octets (15 Go). **Pas supprimé.**

## 4. Programmes et fichiers d'appoint

- Hors du conteneur, lecture seule (dans un dossier de travail personnel, non publié) : `etape1.py` (étape 1), `etape4.py` (étapes 4.2-4.3 et chemin critique), `releve.py` et `compte_buts.py` (étape 9.1), `ecrire_rapport.py` (ce rapport). Lanceurs : celui des fois précédentes (partie A) ; `essai.sh` (partie B : volume en lecture seule et `essai_chaine` en écriture) ; `verifie_ro.sh` (dossier vérifié, volume en lecture seule).
- Dans le volume, `<volume>/appoint/borne/` : `Borne.lean` (commande `#fiche` reprise du rapport sur le plan ; `#fiche` et `#check` des étapes 2.3 et 3), `Borne2.lean` (les 15 déclarations de l'étape 9.2).
- Journaux `<volume>/journaux/` : `borne_etape0.log`, `borne_lean.log`, `borne_lake_help.log`, `essai_chaine_etape5.log`, `essai_chaine_etape7_1.log`, `essai_chaine_etape7_2.log`, `essai_chaine_passe1.log`, `essai_chaine_passe2.log`, `essai_chaine_releve.log`, `essai_chaine_fiches.log`, `essai_chaine_etape9_5.log`.
- Copie modifiée : `<volume>/essai_chaine/grh-compact/` (deux fichiers retouchés : `src/New/Data/Magnitudes.lean`, `src/New/Columns/SizeEstimates.lean`). Rien n'en est publié ni poussé.

## 5. Ce qui n'a pas été fait, écarts, surprises

- Écart (demande dans la conversation) : la sonde a été mise aussi dans `of_mem_Icc`, dont la preuve par défaut est différente. 4 des 14 marques en viennent.
- Écart : `--no-build` vient de `lake --help` et non de `lake build --help` (étape 5.3).
- Écart : en partie B, le dossier vérifié n'est pas « pas monté » mais monté en lecture seule (volume entier), avec `essai_chaine` monté en écriture par-dessus, faute de montage de sous-dossier dans podman 3.4.4.
- Écart : les numéros de ligne du relevé sont ceux de la copie ; pour `Magnitudes.lean`, ils sont décalés de +1 ou +2 par rapport au dossier vérifié (étape 6).
- Étape 3 : `Data.excess` n'existe pas comme déclaration ; seul existe un `have excess` dans la preuve de `heightPerRow_le`.
- Étape 1.3 : la séparation « défaut / explicite » est textuelle ; 19 appels « suivis d'un autre terme » ne sont pas tranchés, et un appel compté explicite est douteux.
- Surprise : `hasLogUpper_of_le` et `hasLogLower_of_le` n'ont pas l'hypothèse `e` malgré leur place dans le texte.
- Surprise : la seule erreur de la reconstruction vient de l'unique appel sûrement à preuve explicite (`SizeEstimates.lean:103`), que la sonde ne couvre pas.
- Surprise : 14 marques, mais 15 états affichés (un état sans marque à `RowsReached.lean:159:69`).
- Surprise : à `RowsReached.lean:159`, la sonde change le chemin de la preuve dans `first | …` : 6 buts `?m < ?m` ne sont pas des comparaisons de grandeurs.
- Surprise : la reconstruction a été beaucoup plus courte que l'estimation (14 min 30 s pour les deux passes, contre 40 min à 1 h 30 estimées pour la première seule).
- Non fait : la variante qui affaiblit la borne basse de m (à faire seulement sur demande). Aucune preuve n'a été réparée ; aucune suppression.
- La liste trouvée n'est pas forcément complète : un appel dont la comparaison est prouvée autrement que par les deux preuves par défaut sondées (preuve explicite, `bound`, `grind` direct…) ne laisse pas de marque. Il ne se voit que s'il casse, comme `SizeEstimates.lean:103`.

Ce rapport relève où la preuve cite la borne de m, et ce qui ne se prouve plus quand on l'affaiblit dans une copie. Il ne dit pas pourquoi le ½ est le bon exposant.
