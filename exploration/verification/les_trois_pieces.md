# Les trois pièces qui manquaient au relevé du facteur m

Rapport écrit le 20 décembre 2026 en suivant `lire_les_trois_pieces_pour_claude_code.md`. Tout s'est fait dans le dossier vérifié, en lecture seule : rien n'a été reconstruit et la copie n'a pas été touchée.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/pieces_etape0.log`) :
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

real	1m40,643s
user	0m0,066s
sys	0m0,104s
```
- Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici en dépendent.
- Image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 de la vérification ; podman sans droits d'administrateur ; `--network none` à chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise (seules `HOME`, `ELAN_HOME`, `PATH`, `LEAN_NUM_THREADS=8` sont posées dans le conteneur) ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `taskset -c 0-7`. Le volume entier est monté **en lecture seule** à chaque lancement (`verifie_ro.sh`). Rien n'a été téléchargé ni tiré.
- Toutes les lectures Lean se font par `lake env lean <fichier d'appoint>` : rien n'est reconstruit. Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/pieces/`. Dans les messages de Lean, le point de montage du volume dans le conteneur est lui aussi écrit `<volume>/`.
- **Hors du conteneur**, en lecture seule : la recherche des noms et les citeurs dans `graphe.tsv`, les recherches de texte (`grep`), la lecture des sources pour les extraits, la taille et le `diff -rq` de la copie (programmes au §6).
- Durées : étape 0 1 min 41 s ; fiches (`Pieces.lean`) 8 s, première version refusée par Lean puis corrigée (§7) ; `Pieces2.lean` quelques secondes ; étape 5 : deux essais de 5 s chacun, environ cinq minutes avec l'écriture, sous le plafond de vingt minutes ; étape 6 environ 1 min 10 s.

**Règle des fiches :** nom donné, nom trouvé, sorte, module, fichier, lignes, `#check` coupé à quarante lignes, plus le `#print` coupé à quarante lignes pour une définition ou une structure, commentaire de documentation, et source (énoncé et preuve) en entier jusqu'à cent cinquante lignes. Les lignes viennent de `findDeclarationRanges?`. La source est lue dans le fichier du dossier vérifié, hors du conteneur. Les noms sont d'abord cherchés tels quels dans `graphe.tsv`, puis par leur dernier composant (`chercher_noms.py`, sortie `sortie_noms.txt`).

**Écrite à la main**, règle des rapports précédents : module du dépôt (`Lib`, `New`, `Main`, `Statements`), une position dans la source, dernier composant hors de `rec`, `recOn`, `casesOn`, `noConfusion`, `noConfusionType`, `below`, `brecOn`, `binductionOn`, `ibelow`, et pas auxiliaire (aucun composant ne commence par `_` ou `match_`).

## 2. Étape 1 : la perte permise au niveau N

### 1.1 La fiche

**Nom donné : `Data.exists_indexDvd_fourierOp_pow` ; nom trouvé : `Data.exists_indexDvd_fourierOp_pow`** — sorte `thm`, module `New.Seesaw.LiftCharacters`, fichier `src/New/Seesaw/LiftCharacters.lean`, lignes 125–169.

`#check` (coupé à 40 lignes) :
```lean
Data.exists_indexDvd_fourierOp_pow {P : Parameters} {D : Data P} [PadicPlace D.N]
  (l : IsSplitLevel D.nonInducedPlaces D.N := ⋯) :
  ∃ e,
    ↑e ≤ 4 * ↑D.m * ↑D.f * D.b * ↑(Module.finrank ℂ (SubmoduleElem D.Column)) ∧
      IndexDvd (integralFormsAt D.Column 1)
        (Submodule.comap (↑↥embValRing (IsSplitLevel.fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)))
          (integralFormsAt D.Column (D.diagPointN 0)))
        (↑D.N ^ e)
```
Commentaire de documentation :
```
At an embedding ι : ℂ → ℂ_N, the ι-integral columns have index (`IndexDvd`) dividing N^e, for
some e ≤ 4mfb·dim(columns), relative to the smooth forms that F^{ϱ+1} sends to columns
integral at `Data.diagPointN`; F = `IsSplitLevel.fourierOp` of `Data.nonInducedRep`. 
```
Source (énoncé et preuve, 45 lignes) :
```lean
  125  /-- At an embedding ι : ℂ → ℂ_N, the ι-integral columns have index (`IndexDvd`) dividing N^e, for
  126  some e ≤ 4mfb·dim(columns), relative to the smooth forms that F^{ϱ+1} sends to columns
  127  integral at `Data.diagPointN`; F = `IsSplitLevel.fourierOp` of `Data.nonInducedRep`. -/
  128  lemma Data.exists_indexDvd_fourierOp_pow {P} {D : Data P} [PadicPlace _] (l :=
  129    D.isSplitLevel_nonInducedPlaces) : ∃ e : ℕ, e ≤ 4 * D.m * D.f * D.b * Module.finrank ℂ D.Column ∧
  130    IndexDvd (integralFormsAt D.Column 1) ((integralFormsAt D.Column (D.diagPointN 0)).comap
  131    ((fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)).restrictScalars _)) (D.N ^ e) := by
  132    let t a := ∑ i : StdClasses (D.columnLevel 0) × WeylIndex (D.X 0) D.κ, ∑ τ, tableauWeight i.2 τ a
  133    let d S := (l.embedGL (diagN (D.InitIndex 0) S))⁻¹
  134    have h b : IndexDvd (integralFormsAt D.Column (D.diagPointN 0 * d b))
  135      (integralFormsAt D.Column (D.diagPointN 0)) (D.N ^ t (.inr ()))
  136    choose γ h h' using fun c ↦ exists_mul_mem_integralAbove D.N (c * (D.diagPointN 0 * d b)) (d b)
  137    use ((IndexDvd.of_det_dvd (det_diagonal.trans (prod_pow_eq_pow_sum ..)).dvd le_rfl).map
  138      ((Algebra.linearMap
  139      ..).compLeft _) le_sup_left le_rfl).comap ⟨⟨fun φ x ↦ φ.1 (stdEmbFin (γ x.1.out) * x.1.out)
  140      x.2, by tauto⟩, by tauto⟩ (fun _ H ↦ ⟨(⟨_, (weylGauge_le_one_iff _ (by simp_all [mul_assoc])).1
  141      (H.2 _) ·.2⟩), ⟨⟩, rfl⟩) fun φ ⟨H, _⟩ ⟨_, ⟨y, _, rfl⟩, e⟩ ↦ ⟨H, fun g ↦ ?_⟩
  142    obtain ⟨c, _, k, rfl⟩ := exists_eq_map_mul_rep_mul stdEmbFin (D.columnLevel 0) Quotient.out_eq g
  143    erw [levelSpace_smoothFormRep_apply H, one_smul, mul_assoc, mul_assoc, weylGauge_embFin,
  144      ← weylGauge_embFin, ← φ.2.2 (γ c.out), ← weylGauge_mul _ (inv_mem (mul_mem (h' c.out)
  145      (mem_integralAbove_of_inclGL_eq (D.atPlaces_conj_mem_mirabolic k).choose_spec.2))), weylGauge,
  146      show ιₚ ∘ _ = schur _ (fun _ ↦ diagonal (1 ⊕ᵥ D.N)) *ᵥ (ιₚ <| y ⟨c, ·⟩) by
  147      ext; simpa [schur_diagonal, prod_pow_eq_pow_sum] using congr(ιₚ ($e (c, _))).symm]
  148    simp [weylRep, lastEntry, mul_assoc, d, adeleExtension_map_diagN, -coe_units_inv]
  149    grw [norm_schur_mulVec_le .refl, pi_norm_le_iff_of_nonempty]; use (y ⟨c, ·⟩ |>.2)
  150    intro; split <;> simp [← map_inv, diagonal_apply, apply_ite (‖·‖ ≤ 1), norm_p_lt_one.le,
  151      NeZero.ne]
  152    use t (.inr ()) * (D.ϱ + 1 + 1), ?_
  153    induction _ + 1; simpa [d] using! h D.piPlaces
  154    simp [pow_succ', mul_add, pow_add] at *
  155    use .trans ‹_› ((h D.nonInducedPlaces).comap _ (fun _ H ↦ ?_) (by tauto)); use
  156      D.fourierOp_mem_column H.1; intro
  157    conv in fourierOp .. => unfold fourierOp
  158    simp; apply weylGauge_sum_le; simp; intros
  159    erw [weylGauge_smul, P.norm_map_psi₀,
  160      ← weylGauge_mul _ (mem_integralAbove_of_inclGL_eq (l.atPlaces_embedGL _).symm)]
  161    simpa [conjEmbedGL, ← mul_assoc] using! H.2 (_ / D.diagPointN 0)
  162    have s a b : t a = t b := by simpa [t, schur_diagonal, prod_pow_eq_pow_sum, swap_apply_eq_iff,
  163      ← submatrix_mul, Fintype.sum_prod_type] using det_mul_comm (schur D.κ fun _ ↦ (diagonal (if · =
  164      a then (2 : ℤ) else 1)).submatrix id (swap a b)) (schur _ fun _ ↦ submatrix 1 (swap a b) id)
  165    have a : ∑ a, t a ≤ _ := sum_comm_cycle.ge.trans (by grw
  166      [(sum_tableauWeight · · |>.trans_le (sum_height_mul_kappa_le ..))])
  167    simp [finrank_levelSpace_smoothFormRep, classAut_columnLevel_eq_bot, ↓card_X, n, ← @Nat.cast_le ℝ,
  168      ← le_div_iff₀', -Fintype.card_pi, -MonoidHom.coe_range, s _ (.inr ())] at *
  169    grw [a]; field; use D.le_of_hasLogBound
```

Module attendu `New.Seesaw.LiftCharacters` : trouvé `New.Seesaw.LiftCharacters`.

### 1.2 Ce que cite son énoncé

Commande `#enonce` : constantes écrites à la main citées **directement** par le type (`Expr.getUsedConstants` du type, sans rien traverser). Total : **48**. Ordre `Name.lt`. Les douze premières sont recopiées avec leur `#check` coupé à quinze lignes et leur commentaire.

```
AlgForm
 Data
 FinPlace
 Gf
 IndexDvd
 IsSplitLevel
 LocField
 LocProd
 PadicPlace
 Parameters
 SmoothForm
 SubmoduleElem
 U
 WeylIndex
 embValRing
 instGroupGf
 instIsTopologicalGroupGf
 instTopologicalSpaceGf
 integralFormsAt
 stdSpace
 CMType.toIsCMField
 CMType.toNumberField
 Data.Column
 Data.E
 Data.InitIndex
 Data.N
 Data.Stage
 Data.X
 Data.b
 Data.diagPointN
 Data.f
 Data.instFactPrimeN
 Data.isSplitLevel_nonInducedPlaces
 Data.lastEntry
 Data.m
 Data.n
 Data.nonInducedPlaces
 Data.nonInducedRep
 Data.s
 Data.κ
 Data.ϱ
 IsSplitLevel.fourierOp
 Parameters.instCMTypeE
 Parameters.instFieldE
 Parameters.instWeilDataE
 Space.J
 Space.embFin
 Space.weightRep
```
1. `AlgForm` — def, `Lib.GLn.SchurModule.WeightRepBasic`, lignes 70–72

```lean
AlgForm {E : Type} (n : Type) [Field E] [CMType E] [Fintype n] (κ : NumberField.InfinitePlace E → ℕ → ℕ)
  (e : NumberField.InfinitePlace E → ℤ) : Submodule ℂ (Gf E n → WeylIndex n κ → ℂ)
```
commentaire :
```
Algebraic forms of weight (κ, e) on I_n: functions φ on the finite adelic unitary group with
open right stabiliser and φ(γg) = ρ(γ)φ(g) for rational γ, ρ = `Space.weightRep`. 
```
2. `Data` — induct, `New.Data.AdmissibleData`, lignes 19–45

```lean
Data (P : Parameters) : Type
```
commentaire :
```
Admissible data: scales x, x₁, b; exponent s and numbers m, r; thick places with a
three-term condition; primes g₀ ≠ g₁ and an integer of K of norm g₀g₁; existence of primes ≡
1 mod M_ω² in short windows. 
```
3. `FinPlace` — def, `Lib.Adelic.Adeles.CoprimeValuation`, lignes 31–32

```lean
FinPlace.{u_1} (E : Type u_1) [Field E] : Type u_1
```
commentaire :
```
The set of finite places of E, that is, nonzero prime ideals of its ring of integers. 
```
4. `Gf` — def, `Lib.Adelic.Unitary.SpaceDefs`, lignes 82–85

```lean
Gf.{u_1, u_2} (E : Type u_1) [Field E] [NumberField E] (n : Type u_2) [Fintype n] [NumberField.IsCMField E] :
  Type (max u_1 u_2)
```
commentaire :
```
The finite adelic unitary group G_f: matrices g in GL_n(𝔸_f) with gᴴg = 1. 
```
5. `IndexDvd` — def, `New.Core.ModuleIndex`, lignes 18–20

```lean
IndexDvd.{u_1, u_2} {O : Type u_1} {V : Type u_2} [CommRing O] [AddCommGroup V] [_root_.Module O V]
  (M N : Submodule O V) (z : O) : Prop
```
commentaire :
```
The property that every finite family (Φ_k) in M admits a square matrix m over O with det m
dividing z and all combinations ∑_k m_{ik} Φ_k in N. 
```
6. `IsSplitLevel` — induct, `New.Seesaw.NamesAtSplitLevel`, lignes 23–29

```lean
IsSplitLevel {E : Type} [Field E] [CMType E] (P : Finset (FinPlace E)) (N : outParam ℕ) : Prop
```
commentaire :
```
P is disjoint from its conjugate, each w in P has norm N and uniformiser N, and the places
dividing N are exactly those of P ∪ P̄. 
```
7. `LocField` — def, `Lib.Adelic.Adeles.CoprimeValuation`, lignes 53–54

```lean
LocField.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) : Type u_1
```
commentaire :
```
The completion E_w of E at the finite place w. 
```
8. `LocProd` — def, `Lib.General.NumberTheory.LocalProduct`, lignes 12–13

```lean
LocProd {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : Type
```
commentaire :
```
The product of the completions E_w over the places w in P. 
```
9. `PadicPlace` — induct, `Lib.General.Algebra.AdicRingHomExt`, lignes 86–87

```lean
PadicPlace (p : outParam ℕ) [Fact (Nat.Prime p)] : Type
```
commentaire :
```
A p-adic place of ℂ: a choice of ring homomorphism ιₚ from ℂ to C_p. 
```
10. `Parameters` — induct, `New.Data.Different`, lignes 21–28

```lean
Parameters : Type
```
commentaire :
```
The fixed parameters: a positive multiple N₀ of 18480 and a prime d ≡ N₀/2 − 1 mod N₀
(stated as: N₀ divides 2(d + 1), not d + 1). 
```
11. `SmoothForm` — def, `Lib.Adelic.CuspForms.DeltaForms`, lignes 24–26

```lean
SmoothForm.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] [AddCommGroup W]
  [_root_.Module ℂ W] [TopologicalSpace G] [IsTopologicalGroup G] (e : Γ →* G) (ρ : Representation ℂ Γ W) :
  Submodule ℂ (G → W)
```
commentaire :
```
Smooth forms: functions φ : G → W with φ(e(γ)g) = ρ(γ)φ(g) whose stabiliser under right
translation is open. 
```
12. `SubmoduleElem` — def, `Lib.General.LinearAlgebra.Base`, lignes 56–57

```lean
SubmoduleElem.{u_1, u_2} {A : Type u_1} {M : Type u_2} [Semiring A] [AddCommMonoid M] [_root_.Module A M]
  (S : Submodule A M) : Type u_2
```
commentaire :
```
The type of elements of a submodule S of a module M over a semiring A. 
```
(36 constantes non recopiées : leurs noms figurent dans la liste ci-dessus.)

### 1.3 `#appuis Data.exists_indexDvd_fourierOp_pow`

Même commande et même règle que la dernière fois (`Facteur.lean`) : constantes écrites à la main citées par le terme de preuve et ses auxiliaires, et parmi elles celles dont l'énoncé cite `Data.m`, `Data.ϱ`, `Data.n`, `Data.LiftIndex`, `Data.B₀`, `Data.N`, `Data.allowedLoss` ou `Data.loss`. **Appuis directs : 166 ; gardés : 16** ; déclarations parcourues : 63. Les quinze premiers gardés sont recopiés ; le seizième est seulement nommé.

<details><summary>Les 166 appuis directs (noms)</summary>

```
AlgForm,
 CMType,
 Data,
 DoubleCosets,
 FinPlace,
 FitsRanks,
 GaugeLe,
 Gf,
 IndexDvd,
 IsSplitLevel,
 LocField,
 LocProd,
 PadicField,
 PadicPlace,
 Parameters,
 SmoothForm,
 StdClasses,
 StdTableau,
 SubmoduleElem,
 U,
 WeylIndex,
 WeylIndexFam,
 adeleExtension,
 atPlaces,
 classAut,
 diagGL,
 embValRing,
 exists_eq_map_mul_rep_mul,
 exists_mul_mem_integralAbove,
 finrank_levelSpace_smoothFormRep,
 instFactEventuallyEqSubtypeMemSubgroupComplexNhdsOfNatCoeMonoidHomForall_lib,
 instFinComplexSpaceComplex,
 instFinComplexSpaceForallOfFintype,
 instFintypeStdClasses,
 instFintypeStdTableau,
 instGroupGf,
 instInvolutiveStarFinPlace,
 instIsTopologicalGroupGf,
 instMonoidSubtypeMemSubgroup_lib,
 instMulOneClassSubtypeMemSubgroup_lib,
 instNonemptyWeylIndex,
 instPadicFieldPadicComplex,
 instSemilocalFieldLocProd,
 instStarRing𝔸f,
 instTopologicalSpaceGf,
 integralAbove,
 integralFormsAt,
 levelSpace,
 levelSpace_smoothFormRep_apply,
 norm_p_lt_one,
 norm_schur_mulVec_le,
 one_classical,
 rankAt,
 residueOverN,
 rightRegular,
 rightRegular_apply_apply,
 schur,
 schur_diagonal,
 schur_mul_left,
 schur_one,
 smoothFormRep,
 smoothFormRep_apply_apply_coe,
 smoothFunctions,
 stdEmbFin,
 stdSpace,
 sum_tableauWeight,
 tableauWeight,
 weightEmbedding,
 weylGauge,
 weylGauge_embFin,
 weylGauge_le_one_iff,
 weylGauge_mul,
 weylGauge_smul,
 weylGauge_sum_le,
 weylRep,
 𝔸f,
 CMType.toIsCMField,
 CMType.toNumberField,
 Data.Column,
 Data.E,
 Data.InitIndex,
 Data.N,
 Data.Stage,
 Data.X,
 Data.a,
 Data.adeleExtension_map_diagN,
 Data.atPlaces_conj_mem_mirabolic,
 Data.b,
 Data.c_ge,
 Data.card_X,
 Data.classAut_columnLevel_eq_bot,
 Data.columnLevel,
 Data.conjEmbedGL,
 Data.diagPointN,
 Data.f,
 Data.fourierOp_mem_column,
 Data.hasLogBound_add,
 Data.hasLogBound_mul,
 Data.inducedPlace,
 Data.instFactPrimeN,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealKHAddHMulOfNatLogXIteEqBoolTrueNeg,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundOfNatReal,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instIsCMFieldE,
 Data.instNumberFieldE,
 Data.isLevel_columnLevel,
 Data.k,
 Data.k_pos,
 Data.lastEntry,
 Data.le_of_hasLogBound,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.m,
 Data.n,
 Data.nonInducedPlaces,
 Data.nonInducedRep,
 Data.piPlaces,
 Data.s,
 Data.scale,
 Data.sum_height_mul_kappa_le,
 Data.t,
 Data.w,
 Data.Φ,
 Data.κ,
 Data.ϱ,
 FinComplexSpace.toFinite,
 FitsRanks.refl,
 IndexDvd.comap,
 IndexDvd.map,
 IndexDvd.of_det_dvd,
 IndexDvd.trans,
 IsSplitLevel.atPlaces_embedGL,
 IsSplitLevel.diagN,
 IsSplitLevel.diagNInv,
 IsSplitLevel.embedGL,
 IsSplitLevel.exists_GL_last_col_and_row,
 IsSplitLevel.fourierOp,
 IsSplitLevel.inclGL,
 IsSplitLevel.lastBasisVector,
 IsSplitLevel.liftGL,
 IsSplitLevel.mem_integralAbove_of_inclGL_eq,
 IsSplitLevel.psiN,
 IsSplitLevel.reductionGL,
 PadicPlace.ιₚ,
 Parameters.E,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instCMTypeE,
 Parameters.instFieldE,
 Parameters.instWeilDataE,
 Parameters.norm_map_psi₀,
 SemilocalField.O,
 SemilocalField.toCommRing,
 Space.J,
 Space.embFin,
 Space.fact_embFin_injective,
 Space.hasFiniteType_of_isLevel,
 Space.weightRep,
 Space.Γf,
 stdLattice.psi₀
```
</details>

1. `Data.Column` — énoncé cite : Data.n — def, `New.Columns.ColumnDefs`, lignes 69–71

```lean
Data.Column {P : Parameters} (D : Data P) :
  Submodule ℂ ↥(SmoothForm (stdSpace D.E (D.X 0)).embFin (Space.weightRep D.κ (D.lastEntry 0) (stdSpace D.E (D.X 0))))
```
commentaire :
```
The space of columns: algebraic forms on X_0 of weight (κ, 0) fixed by the level
`Data.columnLevel` of stage 0. 
```
2. `Data.Stage` — énoncé cite : Data.n — def, `New.Columns.ColumnDefs`, lignes 73–74

```lean
Data.Stage {P : Parameters} (D : Data P) (j : ℕ) : Submodule ℂ (Gf D.E (D.X j) → WeylIndex (D.X j) D.κ → ℂ)
```
commentaire :
```
The space of smooth algebraic forms on X_j of weight (κ, e_j), with e_j = `Data.lastEntry` j. 
```
3. `Data.adeleExtension_map_diagN` — énoncé cite : Data.n, Data.N — thm, `New.Seesaw.LiftCharacters`, lignes 78–82

```lean
Data.adeleExtension_map_diagN {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N]
  (j : ℕ) (S : Finset (FinPlace D.E)) (τ : D.Φ) :
  (Matrix.GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ)))
      ↑(IsSplitLevel.embedGL (IsSplitLevel.diagN (D.InitIndex j) S)) =
    diagGL fun x => if x.isLeft = true then 1 else if star (Data.inducedPlace τ) ∈ S then Units.mk0 ↑D.N ⋯ else 1
```
commentaire :
```
(aucun)
```
4. `Data.atPlaces_conj_mem_mirabolic` — énoncé cite : Data.n, Data.N — thm, `New.Seesaw.LiftCharacters`, lignes 97–101

```lean
Data.atPlaces_conj_mem_mirabolic {P : Parameters} (D : Data P) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N] {j : ℕ} (k : ↥(D.columnLevel j)) :
  (atPlaces D.nonInducedPlaces) ((D.diagPointN j)⁻¹ * ↑k * D.diagPointN j) ∈ IsSplitLevel.mirabolic
```
commentaire :
```
(aucun)
```
5. `Data.card_X` — énoncé cite : Data.n — thm, `New.Columns.ColumnDefs`, lignes 64–64

```lean
Data.card_X {P : Parameters} (D : Data P) (j : ℕ) : Fintype.card (D.X j) = D.n j
```
commentaire :
```
(aucun)
```
6. `Data.classAut_columnLevel_eq_bot` — énoncé cite : Data.n — thm, `New.Columns.ColumnDefs`, lignes 66–67

```lean
Data.classAut_columnLevel_eq_bot {P : Parameters} (D : Data P) (g : Gf D.E (D.X 0)) :
  classAut stdRatPoints (D.columnLevel 0) g = ⊥
```
commentaire :
```
(aucun)
```
7. `Data.columnLevel` — énoncé cite : Data.n — def, `New.Columns.ColumnDefs`, lignes 40–43

```lean
Data.columnLevel {P : Parameters} (D : Data P) (j : ℕ) : Subgroup (Gf D.E (D.X j))
```
commentaire :
```
The level of stage j: elements of the principal level π̄₀π̄₁ on X_j whose last row is
congruent to (0, …, 0, 1) modulo π. 
```
8. `Data.conjEmbedGL` — énoncé cite : Data.n, Data.N — def, `New.Seesaw.LiftCharacters`, lignes 69–71

```lean
Data.conjEmbedGL {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) :
  GL (D.InitIndex j ⊕ Unit) (LocProd D.nonInducedPlaces) →* Gf D.E (D.InitIndex j ⊕ Unit)
```
commentaire :
```
The homomorphism from GL(∏_{w∈S} E_w) to the finite adelic unitary group of X_j given by
`IsSplitLevel.embedGL` followed by conjugation g ↦ dgd⁻¹, d = `Data.diagPointN` j. 
```
9. `Data.diagPointN` — énoncé cite : Data.n, Data.N — def, `New.Seesaw.LiftCharacters`, lignes 65–67

```lean
Data.diagPointN {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) :
  Gf D.E (D.InitIndex j ⊕ Unit)
```
commentaire :
```
The finite adelic unitary point on X_j supported on S ∪ S̄, with component diag(1, …, 1, N)
at the w in S dividing π and 1 at the other w in S; S = `Data.nonInducedPlaces` above N. 
```
10. `Data.fourierOp_mem_column` — énoncé cite : Data.n, Data.N — thm, `New.Seesaw.LiftCharacters`, lignes 110–123

```lean
Data.fourierOp_mem_column {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N]
  {φ : ↥(SmoothForm (stdSpace D.E (D.X 0)).embFin (Space.weightRep D.κ (D.lastEntry 0) (stdSpace D.E (D.X 0))))}
  (r : φ ∈ D.Column) : (IsSplitLevel.fourierOp (D.nonInducedRep 0)) φ ∈ D.Column
```
commentaire :
```
The operator F = `IsSplitLevel.fourierOp` of the representation `Data.nonInducedRep` on smooth
forms of stage 0 sends columns to columns. 
```
11. `Data.instFactPrimeN` — énoncé cite : Data.N — thm, `New.Seesaw.IndexTypes`, lignes 167–167

```lean
Data.instFactPrimeN {P : Parameters} (D : Data P) : Fact (Nat.Prime D.N)
```
commentaire :
```
(aucun)
```
12. `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` — énoncé cite : Data.m — thm, `New.Data.Magnitudes`, lignes 131–131

```lean
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
commentaire :
```
(aucun)
```
13. `Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg` — énoncé cite : Data.ϱ — thm, `New.Trace.GoodIdempotent`, lignes 29–30

```lean
Data.instHasLogBoundCastRealϱHAddHDivLogXOfNatIteEqBoolTrueNeg {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.ϱ) (D.logX / 2 + if u = true then 2 else -4)
```
commentaire :
```
(aucun)
```
14. `Data.isLevel_columnLevel` — énoncé cite : Data.n — thm, `New.Columns.ColumnDefs`, lignes 49–50

```lean
Data.isLevel_columnLevel {P : Parameters} (D : Data P) {j : ℕ} : IsLevel (D.columnLevel j)
```
commentaire :
```
(aucun)
```
15. `Data.nonInducedRep` — énoncé cite : Data.n, Data.N — def, `New.Seesaw.LiftCharacters`, lignes 73–76

```lean
Data.nonInducedRep {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) :
  Rep.{0, 0, 0} ℂ (GL (D.InitIndex j ⊕ Unit) (LocProd D.nonInducedPlaces))
```
commentaire :
```
The representation of the general linear group over ∏_{w∈S} E_w on smooth forms of stage j,
by right translation through the conjugated embedding `Data.conjEmbedGL`. 
```
Non recopié(s) : `Data.sum_height_mul_kappa_le`.

### 1.4 Le lemme qui s'en sert

Bornes de la dernière fois : `src/New/Columns/LocalStatement.lean`, lignes 280–307. Aujourd'hui : `src/New/Columns/LocalStatement.lean`, lignes 280–307 (inchangées).

**Nom donné : `Data.exists_indexDvd_Bmu_divisible` ; nom trouvé : `Data.exists_indexDvd_Bmu_divisible`** — sorte `thm`, module `New.Columns.LocalStatement`, fichier `src/New/Columns/LocalStatement.lean`, lignes 280–307.

`#check` (coupé à 40 lignes) :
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
Source (énoncé et preuve, 28 lignes) :
```lean
  280  /-- For an integer β < gain(p) − err(p) + 1 (err = `Data.allowedLoss`; gain omitted unless p < x₁ is
  281  non-split), some O_ι-module S of columns has index (`IndexDvd`) dividing p^l, l ≤ err(p)·dim, in the
  282  ι-integral columns, and v(B_μφ) ≥ β for ramified φ ∈ S, all twists with Q prime to p, all good Ψ.
  283  
  284  Divisibility of the chain of theta lifts at each prime. -/
  285  lemma Data.exists_indexDvd_Bmu_divisible {β : ℤ} (hc : β < ite (p ∈ D.nonsplitPrimes) (D.gain p) 0 -
  286    D.allowedLoss p + 1) : ∃ l : ℕ, l ≤ D.allowedLoss p * finrank ℂ D.Column ∧ ∃ S,
  287    IndexDvd integralColumns S (p ^ l) ∧ ∀ ϑ Ψ, IsGoodDatum ϑ Ψ → p.Coprime ϑ.levelNorm → ∀ φ
  288    ∈ S, φ ∈ D.ramifiedColumns → (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := by
  289    have k {ϑ Ψ φ} {c : ℝ} (h : GaugeLe 1 (p ^ c) (D.Bμ ϑ Ψ φ)) (e : c ≤ -β := by linarith) :
  290        (p : ℂ) ^ (-β) • Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1 := ⟨⟨⟩, fun g ↦ by
  291      erw [weylGauge_smul]; grw [h g, e] <;> simp [norm_p_eq_inv, rpow_neg, NeZero.one_le, NeZero.ne]⟩
  292    unfold allowedLoss at *; split_ifs at * with h hN <;> simp [Nat.lt_ceil, hp.1] at h; swap
  293    · subst hN; have : 1 ≤ D.m * D.f * D.b :=
  294        D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow
  295      exact ⟨_, this.comap _ le_rfl fun _ _ ↦ mem_comap.2, fun _ _ G _ _ c r ↦
  296        k (D.gaugeLe_Bmu_at_N _ G r c)⟩
  297    have := D.hasLogUpper_of_le_of_nonneg h.1.le; have :=
  298      D.le_of_hasLogBound (F := 1).trans (D.le_loss p)
  299    obtain ⟨Λ, hΛ⟩ | s := (em _).imp (D.exists_isMarked h.1) (mul_collisionSum_le_loss h)
  300    · peel hΛ.hasType_prod_markOperator_pow.2; refine ⟨_, this, fun _ _ G Q _ e _ ↦ ?_⟩
  301      obtain ⟨_, ⟨u, U, rfl⟩, _, ⟨v, V, rfl⟩, rfl⟩ := mem_sup.1 e
  302      simpa using!
  303        add_mem (k (G.gaugeLe_Bmu_of_isMarked Q U hΛ)) (k (G.gaugeLe_pow_jetCeil_smul Q V h))
  304    all_goals use 0, mod_cast by bound, D.integralColumns, by simp, fun _ _ G Q φ c _ ↦ ?_
  305    exact k (G.gaugeLe_collisionSum Q c h)
  306    exact k (rpow_zero _ ▸ G.gaugeLe_one Q c hN
  307      (by rintro rfl; simpa [chiK] using h D.lt_of_hasLogBound)) (by norm_cast at *; lia)
```

### 1.5 Recherche

Recherche de `exists_indexDvd_fourierOp_pow` (`grep -rn -B3 -A3 'exists_indexDvd_fourierOp_pow' src`, dans `grh-compact`) : **2 lignes** qui la contiennent (2 occurrences), sortie de 14 lignes.
```
src/New/Columns/LocalStatement.lean-291-    erw [weylGauge_smul]; grw [h g, e] <;> simp [norm_p_eq_inv, rpow_neg, NeZero.one_le, NeZero.ne]⟩
src/New/Columns/LocalStatement.lean-292-  unfold allowedLoss at *; split_ifs at * with h hN <;> simp [Nat.lt_ceil, hp.1] at h; swap
src/New/Columns/LocalStatement.lean-293-  · subst hN; have : 1 ≤ D.m * D.f * D.b :=
src/New/Columns/LocalStatement.lean:294:      D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow
src/New/Columns/LocalStatement.lean-295-    exact ⟨_, this.comap _ le_rfl fun _ _ ↦ mem_comap.2, fun _ _ G _ _ c r ↦
src/New/Columns/LocalStatement.lean-296-      k (D.gaugeLe_Bmu_at_N _ G r c)⟩
src/New/Columns/LocalStatement.lean-297-  have := D.hasLogUpper_of_le_of_nonneg h.1.le; have :=
src/New/Seesaw/LiftCharacters.lean-125-/-- At an embedding ι : ℂ → ℂ_N, the ι-integral columns have index (`IndexDvd`) dividing N^e, for
src/New/Seesaw/LiftCharacters.lean-126-some e ≤ 4mfb·dim(columns), relative to the smooth forms that F^{ϱ+1} sends to columns
src/New/Seesaw/LiftCharacters.lean-127-integral at `Data.diagPointN`; F = `IsSplitLevel.fourierOp` of `Data.nonInducedRep`. -/
src/New/Seesaw/LiftCharacters.lean:128:lemma Data.exists_indexDvd_fourierOp_pow {P} {D : Data P} [PadicPlace _] (l :=
src/New/Seesaw/LiftCharacters.lean-129-  D.isSplitLevel_nonInducedPlaces) : ∃ e : ℕ, e ≤ 4 * D.m * D.f * D.b * Module.finrank ℂ D.Column ∧
src/New/Seesaw/LiftCharacters.lean-130-  IndexDvd (integralFormsAt D.Column 1) ((integralFormsAt D.Column (D.diagPointN 0)).comap
src/New/Seesaw/LiftCharacters.lean-131-  ((fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)).restrictScalars _)) (D.N ^ e) := by
```

## 3. Étape 2 : le m/k des rapports de valeurs de Hecke

### 2.1 La fiche

**Nom donné : `Data.depthLossInt` ; nom trouvé : `Data.depthLossInt`** — sorte `def`, module `New.Curve.DepthPairs`, fichier `src/New/Curve/DepthPairs.lean`, lignes 28–29.

`#print` (coupé à quarante lignes) :
```lean
def Data.depthLossInt : {P : Parameters} → Data P → ℕ → ℕ :=
fun {P} D n =>
  have c := ⌈60 * D.b / ↑D.k⌉₊;
  (n - c + 1).ascFactorial c ^ 2
```
`#check` :
```lean
Data.depthLossInt {P : Parameters} (D : Data P) (n : ℕ) : ℕ
```
Commentaire de documentation :
```
The square of ∏_{i=1}^{c} (l + i), where c = ⌈60b/k⌉ and l = max(n_s − c, 0). 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   28  /-- The square of ∏_{i=1}^{c} (l + i), where c = ⌈60b/k⌉ and l = max(n_s − c, 0). -/
   29  noncomputable def Data.depthLossInt n := let c := ⌈60 * D.b / D.k⌉₊; (n - c + 1).ascFactorial c ^ 2
```

### 2.2 Ce que cite sa définition

Commande `#valeur` : constantes écrites à la main citées par la valeur (le corps), en traversant les auxiliaires (même règle que `#appuis`). Total : **4** (déclarations parcourues : 2). Toutes sont recopiées en fiche. `Data.m` n'y figure pas (voir §7).

**Nom donné : `Data` ; nom trouvé : `Data`** — sorte `induct`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 19–45.

`#print` (coupé à quarante lignes) :
```lean
structure Data (P : Parameters) : Type
number of parameters: 1
fields:
  Data.logX : ℝ
  Data.logB : ℝ
  Data.logX₁ : ℝ
  Data.s : ℕ
  Data.m : ℕ
  Data.r : ℕ
  Data.s_le : ↑self.s ≤ 32 * self.logX
  Data.thick : Finset (P.Φ self.s)
  Data.g : Fin 2 → ℕ
  Data.piG : NumberField.RingOfIntegers ↥P.K
  Data.scale : 1e12 * P.c ≤ Real.log self.logB ∧
      100 * Real.log self.logB ≤ self.logX ∧
        1e6 * self.logX ≤ self.logX₁ ∧ 1e6 * self.logX₁ ≤ self.logB ∧ 6 * Real.log self.logX₁ ≤ Real.log self.logB
  Data.m_mem : ↑self.m ∈ Set.Icc (Real.exp (self.logX / 2)) (2 * Real.exp (self.logX / 2))
  Data.r_mem : ↑self.r ∈ Set.Icc (Real.exp (5 * self.logX)) (3 * Real.exp (5 * self.logX))
  Data.m_pow : ∃ e, self.m = 2 ^ (e + 1) ∧ self.s = (e + 1) * 22
  Data.r_pow : ∃ e, self.r = 3 ^ (e + 1)
  Data.thick_eq_neg_one_mod : ∀ {m : ℕ} (d : m ∣ P.N₁ self.s),
      m ∣ P.N₀ * 3 ^ (Nat.log 3 self.s + 5) → ∀ σ ∈ self.thick, (P.placeClass d) σ = -1
  Data.three_term : let φ := P.placeClass ⋯;
    ∀ (i j : ℕ),
      0 < i →
        i < j →
          j ≤ 324 * self.s →
            ∀ σ ∈ self.thick, ∀ τ ∈ self.thick, ∀ ρ ∈ self.thick, φ (τ / σ) ^ j = φ (ρ / σ) ^ i → φ (τ / σ) = 1
  Data.g_prime : ∀ (i : Fin 2), Nat.Prime (self.g i)
  Data.g_modEq_one : ∀ (i : Fin 2), self.g i ≡ 1 [MOD P.N₁ self.s * P.d]
  Data.dvd_g_sub_one : ∀ (i : Fin 2), P.Mω self.s ^ 2 ∣ self.g i - 1
  Data.g_injective : Function.Injective self.g
  Data.g_mem : ∀ (i : Fin 2), ↑(self.g i) ∈ Set.Icc (Real.exp self.logB ^ 10) (Real.exp self.logB ^ 11)
  Data.norm_piG : self.piG * star self.piG = ↑(self.g 0) * ↑(self.g 1)
  Data.exists_prime_window : ∀ U ∈ Set.Icc (100 * self.logB) (2 ^ self.s),
      ∃ p, Nat.Prime p ∧ p ≡ 1 [MOD P.Mω self.s ^ 2] ∧ Real.log ↑p ∈ Set.Icc U (U + √self.logB)
constructor:
  Data.mk {P : Parameters} (logX logB logX₁ : ℝ) (s m r : ℕ) (s_le : ↑s ≤ 32 * logX) (thick : Finset (P.Φ s))
    (g : Fin 2 → ℕ) (piG : NumberField.RingOfIntegers ↥P.K)
    (scale :
… (60 lignes en tout, coupé à 40)
```
`#check` :
```lean
Data (P : Parameters) : Type
```
Commentaire de documentation :
```
Admissible data: scales x, x₁, b; exponent s and numbers m, r; thick places with a
three-term condition; primes g₀ ≠ g₁ and an integer of K of norm g₀g₁; existence of primes ≡
1 mod M_ω² in short windows. 
```
Source (énoncé et preuve, 27 lignes) :
```lean
   19  /-- Admissible data: scales x, x₁, b; exponent s and numbers m, r; thick places with a
   20  three-term condition; primes g₀ ≠ g₁ and an integer of K of norm g₀g₁; existence of primes ≡
   21  1 mod M_ω² in short windows. -/
   22  structure Data (P : Parameters) where
   23    /-- `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
   24    scale. -/
   25    (logX logB logX₁ : ℝ) (s m r : ℕ) s_le : s ≤ 32 * logX
   26    thick : Finset _
   27    g : Fin 2 → ℕ
   28    piG : 𝓞 P.K
   29    scale : 1e12 * P.c ≤ log logB ∧ 100 * log logB ≤ logX ∧ 1e6 * logX ≤ logX₁ ∧ 1e6 * logX₁ ≤ logB ∧
   30      6 * log logX₁ ≤ log logB
   31    m_mem : ↑m ∈ Icc (exp (logX / 2)) (2 * exp (logX / 2))
   32    r_mem : ↑r ∈ Icc (exp (5 * logX)) (3 * exp (5 * logX))
   33    m_pow : ∃ e, m = 2 ^ (e + 1) ∧ s = (e + 1) * 22
   34    r_pow : ∃ e, r = 3 ^ (e + 1)
   35    thick_eq_neg_one_mod {m} (d : m ∣ P.N₁ s) : m ∣ P.N₀ * 3 ^ (.log 3 s + 5) → ∀ σ ∈ thick, P.placeClass d σ = -1
   36    three_term : let φ := P.placeClass P.two_pow_dvd_N₁; ∀ i j, 0 < i → i < j → j ≤ 324 * s →
   37           ∀ σ ∈ thick, ∀ τ ∈ thick, ∀ ρ ∈ thick, φ (τ / σ) ^ j = φ (ρ / σ) ^ i → φ (τ / σ) = 1
   38    g_prime i : (g i).Prime
   39    g_modEq_one i : g i ≡ 1 [MOD P.N₁ s * P.d]
   40    dvd_g_sub_one i : P.Mω s ^ 2 ∣ g i - 1
   41    g_injective : g.Injective
   42    g_mem i : ↑(g i) ∈ Icc (exp logB ^ 10) (exp logB ^ 11)
   43    norm_piG : piG * star piG = g 0 * g 1
   44    exists_prime_window : ∀ U ∈ Icc (100 * logB) (2 ^ s), ∃ p, p.Prime ∧ p ≡ 1 [MOD P.Mω s ^ 2] ∧
   45      log p ∈ Icc U (U + √logB)
```

**Nom donné : `Parameters` ; nom trouvé : `Parameters`** — sorte `induct`, module `New.Data.Different`, fichier `src/New/Data/Different.lean`, lignes 21–28.

`#print` (coupé à quarante lignes) :
```lean
structure Parameters : Type
number of parameters: 0
fields:
  Parameters.N₀ : ℕ
  Parameters.d : ℕ
  Parameters.dvd_N₀ : 18480 ∣ self.N₀
  Parameters.d_prime : Nat.Prime self.d
  Parameters.d_congr : self.N₀ ∣ 2 * (self.d + 1) ∧ ¬self.N₀ ∣ self.d + 1
constructor:
  Parameters.mk (N₀ d : ℕ) (dvd_N₀ : 18480 ∣ N₀) (d_prime : Nat.Prime d) (d_congr : N₀ ∣ 2 * (d + 1) ∧ ¬N₀ ∣ d + 1) :
    Parameters
```
`#check` :
```lean
Parameters : Type
```
Commentaire de documentation :
```
The fixed parameters: a positive multiple N₀ of 18480 and a prime d ≡ N₀/2 − 1 mod N₀
(stated as: N₀ divides 2(d + 1), not d + 1). 
```
Source (énoncé et preuve, 8 lignes) :
```lean
   21  /-- The fixed parameters: a positive multiple N₀ of 18480 and a prime d ≡ N₀/2 − 1 mod N₀
   22  (stated as: N₀ divides 2(d + 1), not d + 1). -/
   23  @[local grind] structure Parameters where
   24    (N₀ d : ℕ)
   25    dvd_N₀ : 18480 ∣ N₀
   26    d_prime : d.Prime
   27    /-- `d ≡ N₀/2 - 1 mod N₀`. -/
   28    d_congr : N₀ ∣ 2 * (d + 1) ∧ ¬N₀ ∣ d + 1
```

**Nom donné : `Data.b` ; nom trouvé : `Data.b`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 57–58.

`#print` (coupé à quarante lignes) :
```lean
@[reducible] def Data.b : {P : Parameters} → Data P → ℝ :=
fun {P} D => Real.exp D.logB
```
`#check` :
```lean
Data.b {P : Parameters} (D : Data P) : ℝ
```
Commentaire de documentation :
```
The scale b = exp(logB) of the data, which store its logarithm logB. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   57  /-- The scale b = exp(logB) of the data, which store its logarithm logB. -/
   58  abbrev b := D.logB.exp
```

**Nom donné : `Data.k` ; nom trouvé : `Data.k`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 80–82.

`#print` (coupé à quarante lignes) :
```lean
def Data.k : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.r + 1 - D.m
```
`#check` :
```lean
Data.k {P : Parameters} (D : Data P) : ℕ
```
Commentaire de documentation :
```
The rank k = r − m + 1 formed from the numbers r and m of the data, as a natural number: (r
+ 1) − m with truncated subtraction. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
   80  /-- The rank k = r − m + 1 formed from the numbers r and m of the data, as a natural number: (r
   81  + 1) − m with truncated subtraction. -/
   82  def k := D.r + 1 - D.m
```

### 2.3 Quatre fiches

`Data.w` : quatre candidats par le dernier composant `w` (`Data.w`, `FrobeniusDatum.w`, `TaylorWilesPlaces.w`, `TwistingData.w`). Le nom donné existe tel quel, il est donc retenu. `nominalWeight_add_le` n'existe pas à la racine ; il n'y a qu'un candidat par le dernier composant, `Data.nominalWeight_add_le`.

**Nom donné : `Data.jetSize` ; nom trouvé : `Data.jetSize`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 145–147.

`#print` (coupé à quarante lignes) :
```lean
def Data.jetSize : {P : Parameters} → Data P → ℕ → ℝ :=
fun {P} D j => Real.log ↑j.factorial - ↑j * Real.log (P.bigOmega D.s / ↑D.gProd)
```
`#check` :
```lean
Data.jetSize {P : Parameters} (D : Data P) (j : ℕ) : ℝ
```
Commentaire de documentation :
```
For a natural number j, the real number log j! − j·log(Ω/g), with Ω = `Parameters.bigOmega` and
g = g₀g₁. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
  145  /-- For a natural number j, the real number log j! − j·log(Ω/g), with Ω = `Parameters.bigOmega` and
  146  g = g₀g₁. -/
  147  def jetSize := log (Nat.factorial j) - j * (P.bigOmega D.s / D.gProd).log
```

**Nom donné : `Data.nominalWeight` ; nom trouvé : `Data.nominalWeight`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 133–134.

`#print` (coupé à quarante lignes) :
```lean
def Data.nominalWeight : {P : Parameters} → (D : Data P) → D.Φ → ℝ :=
fun {P} D σ => ↑D.a / if σ ∈ D.thick then D.x else D.x₁
```
`#check` :
```lean
Data.nominalWeight {P : Parameters} (D : Data P) (σ : D.Φ) : ℝ
```
Commentaire de documentation :
```
The real weight w(σ), equal to a/x if the infinite place σ is thick and to a/x₁ otherwise. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
  133  /-- The real weight w(σ), equal to a/x if the infinite place σ is thick and to a/x₁ otherwise. -/
  134  def nominalWeight (σ : D.Φ) := D.a / ite (σ ∈ D.thick) D.x D.x₁
```

**Nom donné : `Data.w` ; nom trouvé : `Data.w`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 129–131.

`#print` (coupé à quarante lignes) :
```lean
def Data.w : {P : Parameters} → (D : Data P) → ℕ → D.Φ → ℕ :=
fun {P} D j σ => (if σ ∈ D.thick then D.b₁ else D.b₂) + j * D.h + D.h₂
```
`#check` :
```lean
Data.w {P : Parameters} (D : Data P) (j : ℕ) (σ : D.Φ) : ℕ
```
Commentaire de documentation :
```
The weight w_j(σ) = w_j⁻(σ) + h₂ at the infinite place σ, with h₂ half the gap h and
w_j⁻(σ) = b₁ + jh if σ is thick, b₂ + jh if not. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
  129  /-- The weight w_j(σ) = w_j⁻(σ) + h₂ at the infinite place σ, with h₂ half the gap h and
  130  w_j⁻(σ) = b₁ + jh if σ is thick, b₂ + jh if not. -/
  131  def w (σ : D.Φ) := ite (σ ∈ D.thick) D.b₁ D.b₂ + j * D.h + D.h₂
```

**Nom donné : `nominalWeight_add_le` ; nom trouvé : `Data.nominalWeight_add_le`** — sorte `thm`, module `New.Data.Weights`, fichier `src/New/Data/Weights.lean`, lignes 23–27.

`#check` (coupé à 40 lignes) :
```lean
Data.nominalWeight_add_le {P : Parameters} (D : Data P) (σ : D.Φ) : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b
```
Commentaire de documentation :
```
At every infinite place σ of E, the nominal weight w(σ) = `Data.nominalWeight` σ satisfies w(σ)
+ x⁴² ≤ 2b. 
```
Source (énoncé et preuve, 5 lignes) :
```lean
   23  /-- At every infinite place σ of E, the nominal weight w(σ) = `Data.nominalWeight` σ satisfies w(σ)
   24  + x⁴² ≤ 2b. -/
   25  lemma nominalWeight_add_le : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b := by
   26    grw [(nominalWeight_mem_Icc ..).2, a, D.roundUp_mem_Icc.2, two_mul, add_div,
   27      add_assoc]; simpa using D.le_of_hasLogBound
```

### 2.4 Citeurs

Citeurs de `Data.depthLossInt` (`citeurs.py`, `graphe.tsv` ; `Data.depthLossInt` présent dans `graphe.tsv` : oui) : **2**.

- `Data.depth_indicator_jet` (thm, `New.Rows.GluedFormTheta`)
- `Data.exists_isFrobPacking` (thm, `New.Curve.DepthPairs`)

`Data.depth_indicator_jet` — `#check` :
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
commentaire :
```
Let w(σ) ≤ m_σ ≤ w(σ) + x^42. Some t ≠ 0, with conjugates at most exp(fmb/k), works for all
moduli (ϖ) and ι: ℂ → ℂ_p: some indicator datum on Hom(I_1, I_12) has a scaled Taylor coefficient a
of degrees m_σ with |ι(κ₀^12·∏m_σ!·a/t)| ≥ p^{−F(p)}. Here w = `Data.nominalWeight`, F =
`Data.forcedPart`, κ₀ = `Parameters.vacuumScale`, ϖ = `Data.piGBar`; x, f, m, b, k are the data's.

Some jet is no more divisible than predicted. 
```
`Data.exists_isFrobPacking` — `#check` :
```lean
Data.exists_isFrobPacking {P : Parameters} (D : Data P) {p : ℕ} {n : D.Φ → ℕ}
  (hn : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(n σ) ∧ ↑(n σ) ≤ D.nominalWeight σ + D.x ^ 42) (hp : Nat.Prime p)
  (h : (chiK P.d) ↑p ≠ 1) :
  ∃ i y,
    IsFrobPacking p n i y ∧
      have L := D.forcedPart p + ∑ s, ↑(padicValNat p (D.depthLossInt (n s)));
      (chiK P.d) ↑p = -1 ∧ i = 1 ∧ ∑ s, (↑(padicValNat p (n s).factorial) - ↑(y s)) ≤ L ∨
        ∑ s, ((1 / (↑p - 1) - nonsplitWeight P.d p) * ↑(n s) + ↑D.b₂ * 4 - ↑(y s)) ≤ L
```
commentaire :
```
Let w(σ) ≤ n_σ ≤ w(σ) + x^42, p prime, (p/d) ≠ 1, L = F(p) + ∑v_p(`Data.depthLossInt`). Some i,
y, admissible (`IsFrobPacking`, partners −p^jσ, y = 0 unless p is inert), have (p/d) = −1, i = 1,
∑(v_p(n_σ!) − y_σ) ≤ L, or else ∑((1/(p−1) − ρ_p)n_σ + 4b₂ − y_σ) ≤ L. 
```

### 2.5 Recherche

Recherche de `depthLossInt` (`grep -rn -B3 -A3 'depthLossInt' src`, dans `grh-compact`) : **8 lignes** qui la contiennent (8 occurrences), sortie de 40 lignes.
```
src/New/Curve/DepthPairs.lean-26-  nominalWeight_nonneg, norm_eq_abs])
src/New/Curve/DepthPairs.lean-27-
src/New/Curve/DepthPairs.lean-28-/-- The square of ∏_{i=1}^{c} (l + i), where c = ⌈60b/k⌉ and l = max(n_s − c, 0). -/
src/New/Curve/DepthPairs.lean:29:noncomputable def Data.depthLossInt n := let c := ⌈60 * D.b / D.k⌉₊; (n - c + 1).ascFactorial c ^ 2
src/New/Curve/DepthPairs.lean-30-
src/New/Curve/DepthPairs.lean:31:/-- Let w(σ) ≤ n_σ ≤ w(σ) + x^42, p prime, (p/d) ≠ 1, L = F(p) + ∑v_p(`Data.depthLossInt`). Some i,
src/New/Curve/DepthPairs.lean-32-y, admissible (`IsFrobPacking`, partners −p^jσ, y = 0 unless p is inert), have (p/d) = −1, i = 1,
src/New/Curve/DepthPairs.lean-33-∑(v_p(n_σ!) − y_σ) ≤ L, or else ∑((1/(p−1) − ρ_p)n_σ + 4b₂ − y_σ) ≤ L. -/
src/New/Curve/DepthPairs.lean-34-lemma Data.exists_isFrobPacking {n : _ → ℕ} (hn : ∀ σ, D.nominalWeight σ ≤ n σ ∧ n σ ≤
src/New/Curve/DepthPairs.lean-35-  D.nominalWeight σ + D.x ^ 42) (hp : p.Prime) (h : chiK P.d p ≠ 1) : ∃ i y,
src/New/Curve/DepthPairs.lean:36:  IsFrobPacking p n i y ∧ let L := D.forcedPart p + ∑ s, (padicValNat p (D.depthLossInt (n s)) : ℝ)
src/New/Curve/DepthPairs.lean-37-  chiK P.d p = -1 ∧ i = 1 ∧ ∑ s, (padicValNat p (n s)! - y s : ℝ) ≤ L ∨
src/New/Curve/DepthPairs.lean-38-               ∑ s, ((1 / (p - 1) - nonsplitWeight P.d p) * n s + D.b₂ * 4 - y s) ≤ L := by
src/New/Curve/DepthPairs.lean-39-  rcases P.thirteen_le_of_chiK_ne_one hp h, Fact.mk hp,
src/New/Curve/DepthPairs.lean-40-    (D.le_of_hasLogBound : D.x ^ 42 + 1 ≤ D.a / D.x₁)
src/New/Curve/DepthPairs.lean-41-  obtain ⟨hl, v⟩ := chiK_cases P.d p, @factorization_le_factorization_of_dvd_right p, D.k_pos
src/New/Curve/DepthPairs.lean:42:  simp [IsFrobPacking, forcedPart, localAsk, depthLossInt, ← sum_add_distrib,
src/New/Curve/DepthPairs.lean-43-    factorization_def, *] at v hl ⊢
src/New/Curve/DepthPairs.lean-44-  set c := ⌈(_ : ℝ)⌉₊
src/New/Curve/DepthPairs.lean-45-  have w m := @padicValNat_mul_div_factorial p m _ ▸ padicValNat_factorial_mul _
src/New/Rows/GluedFormTheta.lean-38-  (modDatum (stdSpace _ _) (stdSpace _ (Fin 12)) 𝔪 (Pi.single x₀ 1) vacVector)))‖ := by
src/New/Rows/GluedFormTheta.lean-39-  let V := (stdSpace D.E Unit).hom (stdSpace _ (Fin 12))
src/New/Rows/GluedFormTheta.lean-40-  obtain ⟨g0, y, t0⟩ := NeZero.ne D.gProd, exists_intVacuum_ne_zero (V := V)
src/New/Rows/GluedFormTheta.lean:41:  let Q := D.gProd ^ (2 * (D.f * 12)) * ∏ σ, D.depthLossInt (m σ)
src/New/Rows/GluedFormTheta.lean:42:  have Q0 : Q ≠ 0 := by unfold Q depthLossInt; positivity
src/New/Rows/GluedFormTheta.lean-43-  refine ⟨Q * _, by positivity, fun σ ↦ by
src/New/Rows/GluedFormTheta.lean-44-    grw [(P.exists_algEquiv_norm_eq σ).choose_spec, map_mul, norm_mul, norm_intVacuum_le,
src/New/Rows/GluedFormTheta.lean-45-      ← exp_nat_mul, ((le_add_of_nonneg_right (by positivity)).trans (add_assoc ..).ge : _ ≤ P.c)]
src/New/Rows/GluedFormTheta.lean:46:    simp [Q, depthLossInt]; grw [ascFactorial_le_pow_add, tsub_le_self, le_floor (hm _).2,
src/New/Rows/GluedFormTheta.lean-47-      nominalWeight_add_le, floor_le_ceil, le_exp_log (_ ^ _ * _), ← exp_add]
src/New/Rows/GluedFormTheta.lean-48-    simpa using D.le_of_hasLogBound, fun 𝔪 hS p o _ ↦ ?_⟩
src/New/Rows/GluedFormTheta.lean-49-  obtain ⟨a, rfl⟩ : ∃ a : _ × _ →₀ _, (a ⟨·, ()⟩) = m := ⟨Finsupp.equivFunOnFinite.2 (m ·.1), rfl⟩
--
src/New/Rows/GluedFormTheta.lean-80-    ← rpow_sum_of_pos] using ((h6 _ (subst_mem_multiPhiRing _ (k _) i) a).mono
src/New/Rows/GluedFormTheta.lean-81-    (by simp [μ, -map_mul, h]; grw [← norm_mul, ← l]) :)
src/New/Rows/GluedFormTheta.lean-82-  obtain ⟨α, hα, H⟩ : HasLargeSplit N 12 a (p ^ (-D.forcedPart p - ∑ x,
src/New/Rows/GluedFormTheta.lean:83:    ↑(padicValNat p (D.depthLossInt (a x))) + ∑ x, ↑(padicValNat p (a x)!)))
src/New/Rows/GluedFormTheta.lean-84-  · by_cases l : chiK P.d p = 1
src/New/Rows/GluedFormTheta.lean-85-    · convert ((hC a).mul (hC 0)).mono _ <;> simp [forcedPart, localAsk, nonsplitWeight, *,
src/New/Rows/GluedFormTheta.lean-86-        Finset.sum_nonneg]
```

## 4. Étape 3 : la perte locale et les poids bas

### 3.1 Les trois structures

`IsRowType` et `IsRow` sont des types inductifs (des structures) : leur `#print` est donné en entier, avec tous les champs. `DenominatorLe` est une définition : `#print` coupé à quarante lignes.

**Nom donné : `IsRowType` ; nom trouvé : `IsRowType`** — sorte `induct`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 62–70.

`#print` (structure : tous ses champs, 26 lignes, pas de coupe) :
```lean
structure IsRowType {P : Parameters} (D : Data P) (r t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ) : Prop
number of parameters: 5
fields:
  IsRowType.rank_mem : r ∈ Set.Icc 1 D.r
  IsRowType.t_le : t ≤ D.t
  IsRowType.low_or_high : ∃ j ≤ D.m,
      ∀ (σ : D.E →+* ℂ),
        ∀ u ∈ J σ,
          D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨
            |↑(cmSign σ) * u + ↑(D.w j (NumberField.InfinitePlace.mk σ))| ≤ ↑D.t
  IsRowType.card_low_le : ∀ (σ : D.E →+* ℂ), Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ r * D.m
  IsRowType.card_neg_le : ∀ (σ : D.E →+* ℂ),
      Multiset.countP (fun x => x < 0) (J σ) + Multiset.countP (fun x => x < 0) (J (star σ)) ≤ r
constructor:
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
`#check` :
```lean
IsRowType {P : Parameters} (D : Data P) (r t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ) : Prop
```
Commentaire de documentation :
```
Jumps of a row, 1 ≤ r ≤ D.r, t ≤ D.t: each low (h₂/2 ≤ |u| ≤ h₂²) or within D.t of ∓w_j, one
j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. 
```
Source (énoncé et preuve, 9 lignes) :
```lean
   62  /-- Jumps of a row, 1 ≤ r ≤ D.r, t ≤ D.t: each low (h₂/2 ≤ |u| ≤ h₂²) or within D.t of ∓w_j, one
   63  j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. -/
   64  structure IsRowType (r t) (J : _ → Multiset ℤ) where
   65    rank_mem : r ∈ Set.Icc 1 D.r
   66    t_le : t ≤ D.t
   67    low_or_high : ∃ j ≤ D.m, ∀ σ, ∀ u ∈ J σ,
   68      D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨ |cmSign σ * u + D.w j (.mk σ)| ≤ D.t
   69    card_low_le σ : (J σ).countP (·.natAbs ≤ 2 * D.h₂ ^ 2) * D.k ≤ r * D.m
   70    card_neg_le σ : (J σ).countP (· < 0) + (J (star σ)).countP (· < 0) ≤ r
```

**Nom donné : `IsRow` ; nom trouvé : `IsRow`** — sorte `induct`, module `New.Selmer.AptTupleDefs`, fichier `src/New/Selmer/AptTupleDefs.lean`, lignes 47–59.

`#print` (structure : tous ses champs, 63 lignes, pas de coupe) :
```lean
structure IsRow {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} (D : Data P) [PadicIso ℓ] {n : Type} [Fintype n] (t : ℕ)
  (J : (D.E →+* ℂ) → Multiset ℤ) (R : GalRep ℓ D.E n) : Prop
number of parameters: 10
parents:
  IsRow.toIsColumn : IsColumn D t J ∅ R
  IsRow.toIsRowType : IsRowType D (Fintype.card n) t J
fields:
  IsConjSelfDual.continuous : Continuous ⇑R
  IsConjSelfDual.nondeg : IsTraceNondeg R
  IsConjSelfDual.trace_conj : ∀ (g : Gal(Ω/D.E)),
      (↑(R (conjGal g))).trace = (cycInv ℓ D.E (PadicAlgCl ℓ)) g ^ (t - 1) * (↑(R g⁻¹)).trace
  IsColumn.local_conditions : ∀ v ∉ ∅ \ (placesDividing D.E ℓ ∪ placesAboveG D),
      ∀ ⦃A : ClosurePlace⦄,
        IsPlaceOver A v → IsFiniteTypeAt R A ∧ HasJumpsAt R A J ∧ (v ∉ placesAboveG D → IsGoodAt R A)
  IsRowType.rank_mem : Fintype.card n ∈ Set.Icc 1 D.r
  IsRowType.t_le : t ≤ D.t
  IsRowType.low_or_high : ∃ j ≤ D.m,
      ∀ (σ : D.E →+* ℂ),
        ∀ u ∈ J σ,
          D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨
            |↑(cmSign σ) * u + ↑(D.w j (NumberField.InfinitePlace.mk σ))| ≤ ↑D.t
  IsRowType.card_low_le : ∀ (σ : D.E →+* ℂ),
      Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ Fintype.card n * D.m
  IsRowType.card_neg_le : ∀ (σ : D.E →+* ℂ),
      Multiset.countP (fun x => x < 0) (J σ) + Multiset.countP (fun x => x < 0) (J (star σ)) ≤ Fintype.card n
  IsRow.inertia_above_g : ∀ v ∈ placesAboveG D \ placesDividing D.E ℓ,
      ∀ ⦃A : ClosurePlace⦄ (h : IsPlaceOver A v),
        ∃ γ N,
          (D.IsChosen v → γ = h.tameGenerator) ∧
            (ValuationSubring.valuation A) ↑N = 1 ∧
              (∀ i ∈ inertiaGroup Gal(Ω/D.E) A, R (i ^ N) = 1) ∧
                ∀ (b : Bool), ellVal (↑(R (idOrConjInv b ↑γ)) - 1).det ≤ ↑(Fintype.card n) * ↑(crudeUnit ℓ D)
  IsRow.span_and_scalar : ∀ᶠ (O : CoeffRing ℓ) in Filter.atTop,
      ∀ (u : Gal(Ω/D.E) →* Matrix n n ↥↑O),
        IsLatticeIn R u →
          Submodule.span (↥↑O) (Set.range ⇑u) = ⊤ ∧
            ∃ g i α, ↑((cycChar Ω ℓ) g) = ↑(D.g i) ^ Fintype.card n ∧ u g = α • 1
  IsRow.exists_scalar_inertia : ∃ γ ∈ inertiaAbove (placesAboveG D \ placesDividing D.E ℓ),
      ∃ y, ↑(R γ) = y • 1 ∧ ∀ (a j : ℕ), j ∈ Set.Icc 1 (4 * Fintype.card n + 2) → ‖(y ^ ℓ ^ a) ^ j - 1‖ = 1
constructor:
  IsRow.mk {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} {D : Data P} [PadicIso ℓ] {n : Type} [Fintype n] {t : ℕ}
    {J : (D.E →+* ℂ) → Multiset ℤ} {R : GalRep ℓ D.E n} (toIsColumn : IsColumn D t J ∅ R)
    (toIsRowType : IsRowType D (Fintype.card n) t J)
    (inertia_above_g :
      ∀ v ∈ placesAboveG D \ placesDividing D.E ℓ,
        ∀ ⦃A : ClosurePlace⦄ (h : IsPlaceOver A v),
          ∃ γ N,
            (D.IsChosen v → γ = h.tameGenerator) ∧
              (ValuationSubring.valuation A) ↑N = 1 ∧
                (∀ i ∈ inertiaGroup Gal(Ω/D.E) A, R (i ^ N) = 1) ∧
                  ∀ (b : Bool), ellVal (↑(R (idOrConjInv b ↑γ)) - 1).det ≤ ↑(Fintype.card n) * ↑(crudeUnit ℓ D))
    (span_and_scalar :
      ∀ᶠ (O : CoeffRing ℓ) in Filter.atTop,
        ∀ (u : Gal(Ω/D.E) →* Matrix n n ↥↑O),
          IsLatticeIn R u →
            Submodule.span (↥↑O) (Set.range ⇑u) = ⊤ ∧
              ∃ g i α, ↑((cycChar Ω ℓ) g) = ↑(D.g i) ^ Fintype.card n ∧ u g = α • 1)
    (exists_scalar_inertia :
      ∃ γ ∈ inertiaAbove (placesAboveG D \ placesDividing D.E ℓ),
        ∃ y, ↑(R γ) = y • 1 ∧ ∀ (a j : ℕ), j ∈ Set.Icc 1 (4 * Fintype.card n + 2) → ‖(y ^ ℓ ^ a) ^ j - 1‖ = 1) :
    IsRow D t J R
field notation resolution order:
  IsRow, IsColumn, IsRowType, IsConjSelfDual
```
`#check` :
```lean
IsRow {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} (D : Data P) [PadicIso ℓ] {n : Type} [Fintype n] (t : ℕ)
  (J : (D.E →+* ℂ) → Multiset ℤ) (R : GalRep ℓ D.E n) : Prop
```
Commentaire de documentation :
```
A row: `IsColumn` with S empty, jumps as in `IsRowType`, bounded v(det(R(γ) −
1)) at places above g, lattices spanning all matrices, and two elements acting by scalars,
one inertial and residually of large order. 
```
Source (énoncé et preuve, 13 lignes) :
```lean
   47  /-- A row: `IsColumn` with S empty, jumps as in `IsRowType`, bounded v(det(R(γ) −
   48  1)) at places above g, lattices spanning all matrices, and two elements acting by scalars,
   49  one inertial and residually of large order. -/
   50  structure IsRow extends IsColumn D t J ∅ R, IsRowType D (Fintype.card n) t J where
   51    inertia_above_g : ∀ v ∈ placesAboveG D \ placesDividing _ ℓ,
   52      ∀ ⦃A : ClosurePlace⦄ (h : IsPlaceOver A v), ∃ γ N, (D.IsChosen v → γ = h.tameGenerator) ∧
   53      A.valuation N.cast = 1 ∧ (∀ i ∈ inertiaGroup _ A, R (i ^ N) = 1) ∧
   54      ∀ b, ellVal ((R (idOrConjInv b γ)).1 - 1).det ≤ Fintype.card n * crudeUnit ℓ D
   55    span_and_scalar : ∀ᶠ O in .atTop, ∀ u, IsLatticeIn (O := O) R u → Submodule.span O
   56      (.range u) = ⊤ ∧ ∃ g i α, (cycChar Ω ℓ g).1 = D.g i ^ Fintype.card n ∧ u g = (α : ↑O) • 1
   57    exists_scalar_inertia : ∃ᵉ (γ ∈ inertiaAbove (placesAboveG D \ placesDividing _ ℓ)) (y :
   58      PadicAlgCl ℓ), (R γ).1 = y • 1 ∧
   59      ∀ᵉ (a) (j ∈ Set.Icc 1 (4 * Fintype.card n + 2)), ‖(y ^ ℓ ^ a) ^ j - 1‖ = 1
```

**Nom donné : `DenominatorLe` ; nom trouvé : `DenominatorLe`** — sorte `def`, module `New.Selmer.FitTwists`, fichier `src/New/Selmer/FitTwists.lean`, lignes 47–53.

`#print` (coupé à quarante lignes) :
```lean
def DenominatorLe : {E r n : Type} →
  [inst : Field E] →
    [inst_1 : CMType E] →
      [WeilData E] →
        [inst_3 : Fintype r] →
          [inst_4 : Fintype n] →
            {ℓ : ℕ} →
              [inst_5 : Fact (Nat.Prime ℓ)] →
                ℂ ≃+* PadicAlgCl ℓ →
                  (O : AuxPair E r n) → MonoidAlgebra ℂ (O.ChosenGL r) → Submodule ℂ O.FormV → ℝ → Prop :=
fun {E r n} [Field E] [CMType E] [WeilData E] [Fintype r] [Fintype n] {ℓ} [Fact (Nat.Prime ℓ)] ι O e₀ Z β =>
  ∀ (d : ℕ),
    Module.finrank ℂ (SubmoduleElem Z) = d →
      ∀ (y y' : Fin d → O.LevelForm (auxLevel O.toLevelPlaces O.incl) O.auxLevelChar O.κ O.detExp),
        (∀ (a : Fin d) (j : PadicPlace ℓ), y a ∈ LevelPlaces.LevelForm.integralForms j) →
          (∀ (b : Fin d),
              y' b ∈ LevelPlaces.LevelForm.integralForms { ιₚ := (algebraMap (PadicAlgCl ℓ) ℂ_[ℓ]).comp ι.toRingHom } ∧
                O.IsTested e₀ Zᗮ (y' b)) →
            ‖ι (Matrix.of fun a b => inner ℂ (y a) (Z.starProjection (y' b))).det‖ ≤
              Real.exp (↑d * (↑(Fintype.card r) * β))
```
`#check` :
```lean
DenominatorLe {E r n : Type} [Field E] [CMType E] [WeilData E] [Fintype r] [Fintype n] {ℓ : ℕ} [Fact (Nat.Prime ℓ)]
  (ι : ℂ ≃+* PadicAlgCl ℓ) (O : AuxPair E r n) (e₀ : MonoidAlgebra ℂ (O.ChosenGL r)) (Z : Submodule ℂ O.FormV) (β : ℝ) :
  Prop
```
Commentaire de documentation :
```
‖ι det⟨pr_Z y_a, pr_Z y'_b⟩‖ ≤ exp(rβ dim Z), r = rank W, for all families of dim Z forms
with y_a integral at every embedding ℂ → ℂ_ℓ, y'_b integral at ι and satisfying `AuxPair.IsTested`
for e₀ and Z^⊥. 
```
Source (énoncé et preuve, 7 lignes) :
```lean
   47  /-- ‖ι det⟨pr_Z y_a, pr_Z y'_b⟩‖ ≤ exp(rβ dim Z), r = rank W, for all families of dim Z forms
   48  with y_a integral at every embedding ℂ → ℂ_ℓ, y'_b integral at ι and satisfying `AuxPair.IsTested`
   49  for e₀ and Z^⊥. -/
   50  def DenominatorLe β := ∀ d, finrank ℂ Z = d → ∀ y y' : Fin d → _,
   51    (∀ a (j : PadicPlace ℓ), y a ∈ integralForms j) →
   52    (∀ b, y' b ∈ integralForms ⟨(algebraMap _ ℂ_[ℓ]).comp ι.toRingHom⟩ ∧ O.IsTested e₀ Zᗮ (y' b)) → ‖ι
   53    (of fun a b ↦ inner ℂ (y a) (Z.starProjection (y' b))).det‖ ≤ .exp (d * (Fintype.card r * β))
```

### 3.2 Le champ `card_low_le`

Recherche de `card_low_le` (`grep -rn -B3 -A3 'card_low_le' src`, dans `grh-compact`) : **2 lignes** qui la contiennent (2 occurrences), sortie de 14 lignes.
```
src/New/Selmer/OnePlaceDefect.lean-78-      h <;> omega)
src/New/Selmer/OnePlaceDefect.lean-79-  cases c <;> [left; right] <;> simp [jump_tateDual H.isPotCrys, x,
src/New/Selmer/OnePlaceDefect.lean-80-    le_div_iff_mul_le, *] <;> clear W T H hD C
src/New/Selmer/OnePlaceDefect.lean:81:  exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by
src/New/Selmer/OnePlaceDefect.lean-82-    gcongr; induction J _ using Multiset.induction <;> simp [Multiset.count_cons,
src/New/Selmer/OnePlaceDefect.lean-83-    Multiset.countP_cons, sub_eq_iff_eq_add, neg_eq_iff_eq_neg]; lia)⟩
src/New/Selmer/OnePlaceDefect.lean-84-  grind
src/New/Selmer/DeterminantBound.lean-66-  t_le : t ≤ D.t
src/New/Selmer/DeterminantBound.lean-67-  low_or_high : ∃ j ≤ D.m, ∀ σ, ∀ u ∈ J σ,
src/New/Selmer/DeterminantBound.lean-68-    D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨ |cmSign σ * u + D.w j (.mk σ)| ≤ D.t
src/New/Selmer/DeterminantBound.lean:69:  card_low_le σ : (J σ).countP (·.natAbs ≤ 2 * D.h₂ ^ 2) * D.k ≤ r * D.m
src/New/Selmer/DeterminantBound.lean-70-  card_neg_le σ : (J σ).countP (· < 0) + (J (star σ)).countP (· < 0) ≤ r
src/New/Selmer/DeterminantBound.lean-71-
src/New/Selmer/DeterminantBound.lean-72-/-- The l-adic valuation of (2b)! times the h³-th power of the product of the natural numbers k
```

`IsRowType.card_low_le` **est** dans `graphe.tsv` : c'est la projection du champ, sorte `thm`, écrite à la main selon la règle. Sa fiche (sans source, sa ligne étant celle du champ dans la structure) :

**Nom donné : `IsRowType.card_low_le` ; nom trouvé : `IsRowType.card_low_le`** — sorte `thm`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 69–69.

`#check` (coupé à 40 lignes) :
```lean
IsRowType.card_low_le {P : Parameters} {D : Data P} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} (self : IsRowType D r t J)
  (σ : D.E →+* ℂ) : Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ r * D.m
```
Commentaire de documentation :
```
(aucun)
```

Citeurs de `IsRowType.card_low_le` (`citeurs.py`, `graphe.tsv` ; `IsRowType.card_low_le` présent dans `graphe.tsv` : oui) : **1**.

- `block_defect_le_at_place` (thm, `New.Selmer.OnePlaceDefect`)

`block_defect_le_at_place` — `#check` :
```lean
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
```
commentaire :
```
Local loss at one place above ℓ. For O large take lattices: one of rank r with row jumps J,
others with single jump c ∈ [0, t); and a class `Lift.InClass` with jumps among theirs, crystalline,
or tame for ℓ ∣ g. For L among them and in the class, Z_f(L^∨(1)) modulo `Lift.cupOrthogonal` has
normalised length ≤ [G_ℓ : j(Γ)]·rk L·loss/x, x = 1 for the row, else D.t.

Crystalline losses above ℓ are affordable. 
```

### 3.3 Citeurs de `loss` et de `rowBudget`

`loss` : trois candidats par le dernier composant (`Data.loss`, `DividedSplitting.loss`, `loss`). Le nom retenu, d'après la consigne, est `loss` (`New.Selmer.DeterminantBound`), cité à la racine.

Citeurs de `loss (New.Selmer.DeterminantBound)` (`citeurs.py`, `graphe.tsv` ; `loss` présent dans `graphe.tsv` : oui) : **5**.

- `block_defect_le_at_place` (thm, `New.Selmer.OnePlaceDefect`)
- `exists_isFitFamily` (thm, `New.Selmer.FitTwistsExist`)
- `ribet_columns` (thm, `New.Selmer.RibetElement`)
- `rowBudget` (def, `New.Selmer.RibetElement`)
- `sum_blockLoss_le` (thm, `New.Selmer.RibetElement`)

`block_defect_le_at_place` — `#check` :
```lean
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
```
commentaire :
```
Local loss at one place above ℓ. For O large take lattices: one of rank r with row jumps J,
others with single jump c ∈ [0, t); and a class `Lift.InClass` with jumps among theirs, crystalline,
or tame for ℓ ∣ g. For L among them and in the class, Z_f(L^∨(1)) modulo `Lift.cupOrthogonal` has
normalised length ≤ [G_ℓ : j(Γ)]·rk L·loss/x, x = 1 for the row, else D.t.

Crystalline losses above ℓ are affordable. 
```
`exists_isFitFamily` — `#check` :
```lean
exists_isFitFamily {P : Parameters} (D : Data P) : ∃ θ, D.IsFitFamily θ
```
commentaire :
```
All data D have m-fold twists ϑ_ι, one for each prime ℓ and isomorphism ι: ℂ ≅ ℚ̄_ℓ, such that
the family (ϑ_ι^n) is fit (`Data.IsFitFamily`) for 1 ≤ n ≤ m.

A twist with few congruences for each prime. 
```
`ribet_columns` — `#check` :
```lean
ribet_columns {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} {D : Data P} {K Y n r : Type} [Fintype n] [Fintype r] {ν : ℕ}
  {w : K → FinPlace D.E} {τ φ : K → AbsGal D} {u : Y → GalRep ℓ D.E n} [Fintype Y] [PadicIso ℓ] {V : AuxPair D.E r n}
  {c : (i : V.ChosenIndex) → Polynomial (ResField (V.chosenPlace i))} {ϑ : D.Twist} (hc : IsApt V c ϑ)
  {J' : (D.E →+* ℂ) → Multiset ℤ} {ψ : Gal(Ω/D.E) →* PadicAlgCl ℓ} {Q : Finset (FinPlace D.E)}
  (hq : IsAuxTwist (badPlaces D ℓ) Q ψ ↑(crudeUnit ℓ D)) [Fintype K] [LinearOrder K] {ty : K →o { e // 0 < ↑e }}
  {a : Gal(Ω/D.E)} {h : ℕ} (hh : h ≤ padicValNat ℓ Data.chosenGroupOrder)
  (tri : IsPrimeTriangle ν w τ φ a V.rankDiff ty (D.h₂ * h) (D.h₂ ^ 22 * h))
  (S : Subalgebra (↥(intQpBar ℓ)) (Y → MvPolynomial K (PadicAlgCl ℓ)))
  (hu :
    ∀ (x : Y),
      IsLabelledColumn V V.rankDiff J' (fun x => twistedLabel V c x * (Polynomial.X - 1) ^ V.rankDiff)
          ((↑Q).conjClosure ∪ (Set.range w).conjClosure) (u x) ∧
        ∀ g ∈ inertiaAbove (↑Q).conjClosure, (↑((u x) g) - ψ g • 1) * (↑((u x) g) - 1) = 0)
  {𝓧 : Set Y} {J : ↑𝓧 → (D.E →+* ℂ) → Multiset ℤ} {R : ↑𝓧 → GalRep ℓ D.E r} {γ : ↑𝓧 → Gal(Ω/D.E)}
  {y : ↑𝓧 → ↥(intQpBar ℓ)} {m₀ : ℕ} (hm : ⌊↑D.r * rowBudget D ℓ⌋₊ < m₀)
  (hR : ∀ (x : ↑𝓧), IsRow D V.rankDiff (J x) (R x) ∧ SelmerLengthLe ψ (R x) (↑Q) m₀ (γ x) (y x))
  (hl' :
    ∀ (x : ↑𝓧) (g : Gal(Ω/D.E)),
      (↑((u ↑x) g)).trace =
        ψ g * (↑((R x) g)).trace + ∑ e ∈ Finset.range V.rankDiff, (cycInv ℓ D.E (PadicAlgCl ℓ)) g ^ e)
  {𝒥 : Submodule (↥S) (Y → MvPolynomial K (PadicAlgCl ℓ))} {e : K → Polynomial ↥(intQpBar ℓ)}
  (h𝒥 : IsTraceIdeal 𝒥 (fun x1 x2 => ↑((u x1) x2)) (↑ℓ ^ ν) τ φ id e) (he' : ∀ (j : K), Polynomial.eval 1 (e j) = 1)
  (π : ↑𝓧) (θ : Gal(Ω/D.E) →₀ ℕ) :
  ∃ d,
    IsRibetElement 𝒥
        (fun x =>
          ((Finsupp.linearCombination ↥(intQpBar ℓ) fun g => ↑((u x) g) - 1)
              (ribetNormaliser (γ π) a (y π) (↑ℓ ^ (m₀ + D.h₂ * h)) θ)).det)
        π d ∧
      ellVal (↑Data.chosenGroupOrder ^ 3 * d) ≤ ↑(Fintype.card r) * ↑(rowBudget D ℓ)
```
commentaire :
```
Ribet's method. Let u_x be `IsLabelledColumn`, of trace ψ·row + Σ_{e<t} cyc^{−e} with
`SelmerLengthLe` on 𝓧, with places `IsPrimeTriangle`, and S, 𝒥 as in `IsTraceIdeal`, e_j(1) = 1.
Then x ↦ det Σ_g ω_g(u_x(g) − 1), ω from `ribetNormaliser`, satisfies `IsRibetElement` at π with
coefficient d, v(`chosenGroupOrder`³·d) ≤ |r|·`rowBudget`.

Ribet's method with congruent blocks and tied auxiliary primes. 
```
`rowBudget` — `#check` :
```lean
rowBudget {P : Parameters} (D : Data P) (ℓ : ℕ) : NNReal
```
commentaire :
```
The budget at ℓ per unit of rank: h₂²⁷(cr_ℓ + v_ℓ(X)) + 4f·loss_ℓ, with X the integer of
`exists_length_shaOdd_le` for E and t. 
```
`sum_blockLoss_le` — `#check` :
```lean
sum_blockLoss_le {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} {D : Data P} {Y n r : Type} [Fintype n] [Fintype r] {t : ℕ}
  [Fintype Y] [PadicIso ℓ] {V : AuxPair D.E r n} {c : (i : V.ChosenIndex) → Polynomial (ResField (V.chosenPlace i))}
  {ϑ : D.Twist} (hc : IsApt V c ϑ) {τ τ' : (D.E →+* ℂ) → Multiset ℤ} {S : Set (FinPlace D.E)} {R : GalRep ℓ D.E r}
  {R' : Y → GalRep ℓ D.E n} (hT : IsRow D t τ R)
  (hC : ∀ (x : Y), IsLabelledColumn V t τ' (fun x => twistedLabel V c x * (Polynomial.X - 1) ^ t) S (R' x))
  (ϵ : Sigma (RowBlockIndex r) ≃ n) (π : Y) :
  ∀ᶠ (O : CoeffRing ℓ) in Filter.atTop,
    ∀ (T : Gal(Ω/D.E) →* Matrix r r ↥↑O) {T₀ : Gal(Ω/D.E) →* Matrix r r ↥↑O} (u : Y → Gal(Ω/D.E) →* Matrix n n ↥↑O)
      (M : Option (Fin t) → ℕ),
      (∀ (g : Gal(Ω/D.E)), (u π) g = (Matrix.reindex ϵ ϵ) (Matrix.blockDiagonal' fun x => (blockRep T x) g)) →
        (∀ (x : Y), IsLatticeIn (R' x) (u x)) →
          IsLatticeIn R T₀ →
            (∀ (v : ↑(placesDividing D.E ℓ)),
                T.comp (decompGroup Gal(Ω/D.E) (placeOver ↑v)).subtype =
                  T₀.comp (decompGroup Gal(Ω/D.E) (placeOver ↑v)).subtype) →
              ∑ i, CoeffRing.normLength (blockLoss (blockRep T i) u (M i)) ≤ 4 * ↑(Fintype.card r) * ↑D.f * ↑(loss D ℓ)
```
commentaire :
```
Fix a row of rank r and finitely many `IsLabelledColumn` representations with common jumps,
level and apt labels times (X − 1)^t. For O large, lattices u_x in them, one being
T ⊕ O ⊕ … ⊕ O(1 − t), T a lattice in the row above ℓ: the losses of the blocks, at any moduli,
total ≤ 4rf·loss.

Crystalline losses above ℓ are affordable. 
```

Citeurs de `rowBudget` (`citeurs.py`, `graphe.tsv` ; `rowBudget` présent dans `graphe.tsv` : oui) : **3**.

- `denominatorLe_rowBudget` (thm, `New.Selmer.DenominatorBound`)
- `exists_isFitFamily` (thm, `New.Selmer.FitTwistsExist`)
- `ribet_columns` (thm, `New.Selmer.RibetElement`)

`denominatorLe_rowBudget` — `#check` :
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
commentaire :
```
Let Q be auxiliary, the avatar ψ of ϑ⁻¹ anticyclotomic, Σ_Q v(ψ(γ) − 1) ≤ cr for tame generators
γ, β = `rowBudget`. A cut spanned by lifts whose rows T have Sel_M(Tψ) of length ≤ (10fr + 1)cr,
M = ⌊D.r·β⌋ + 1, has denominator ≤ rβ log ℓ.

Denominator of projection to lifts, without the even part. 
```
`exists_isFitFamily` — `#check` :
```lean
exists_isFitFamily {P : Parameters} (D : Data P) : ∃ θ, D.IsFitFamily θ
```
commentaire :
```
All data D have m-fold twists ϑ_ι, one for each prime ℓ and isomorphism ι: ℂ ≅ ℚ̄_ℓ, such that
the family (ϑ_ι^n) is fit (`Data.IsFitFamily`) for 1 ≤ n ≤ m.

A twist with few congruences for each prime. 
```
`ribet_columns` — `#check` :
```lean
ribet_columns {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} {D : Data P} {K Y n r : Type} [Fintype n] [Fintype r] {ν : ℕ}
  {w : K → FinPlace D.E} {τ φ : K → AbsGal D} {u : Y → GalRep ℓ D.E n} [Fintype Y] [PadicIso ℓ] {V : AuxPair D.E r n}
  {c : (i : V.ChosenIndex) → Polynomial (ResField (V.chosenPlace i))} {ϑ : D.Twist} (hc : IsApt V c ϑ)
  {J' : (D.E →+* ℂ) → Multiset ℤ} {ψ : Gal(Ω/D.E) →* PadicAlgCl ℓ} {Q : Finset (FinPlace D.E)}
  (hq : IsAuxTwist (badPlaces D ℓ) Q ψ ↑(crudeUnit ℓ D)) [Fintype K] [LinearOrder K] {ty : K →o { e // 0 < ↑e }}
  {a : Gal(Ω/D.E)} {h : ℕ} (hh : h ≤ padicValNat ℓ Data.chosenGroupOrder)
  (tri : IsPrimeTriangle ν w τ φ a V.rankDiff ty (D.h₂ * h) (D.h₂ ^ 22 * h))
  (S : Subalgebra (↥(intQpBar ℓ)) (Y → MvPolynomial K (PadicAlgCl ℓ)))
  (hu :
    ∀ (x : Y),
      IsLabelledColumn V V.rankDiff J' (fun x => twistedLabel V c x * (Polynomial.X - 1) ^ V.rankDiff)
          ((↑Q).conjClosure ∪ (Set.range w).conjClosure) (u x) ∧
        ∀ g ∈ inertiaAbove (↑Q).conjClosure, (↑((u x) g) - ψ g • 1) * (↑((u x) g) - 1) = 0)
  {𝓧 : Set Y} {J : ↑𝓧 → (D.E →+* ℂ) → Multiset ℤ} {R : ↑𝓧 → GalRep ℓ D.E r} {γ : ↑𝓧 → Gal(Ω/D.E)}
  {y : ↑𝓧 → ↥(intQpBar ℓ)} {m₀ : ℕ} (hm : ⌊↑D.r * rowBudget D ℓ⌋₊ < m₀)
  (hR : ∀ (x : ↑𝓧), IsRow D V.rankDiff (J x) (R x) ∧ SelmerLengthLe ψ (R x) (↑Q) m₀ (γ x) (y x))
  (hl' :
    ∀ (x : ↑𝓧) (g : Gal(Ω/D.E)),
      (↑((u ↑x) g)).trace =
        ψ g * (↑((R x) g)).trace + ∑ e ∈ Finset.range V.rankDiff, (cycInv ℓ D.E (PadicAlgCl ℓ)) g ^ e)
  {𝒥 : Submodule (↥S) (Y → MvPolynomial K (PadicAlgCl ℓ))} {e : K → Polynomial ↥(intQpBar ℓ)}
  (h𝒥 : IsTraceIdeal 𝒥 (fun x1 x2 => ↑((u x1) x2)) (↑ℓ ^ ν) τ φ id e) (he' : ∀ (j : K), Polynomial.eval 1 (e j) = 1)
  (π : ↑𝓧) (θ : Gal(Ω/D.E) →₀ ℕ) :
  ∃ d,
    IsRibetElement 𝒥
        (fun x =>
          ((Finsupp.linearCombination ↥(intQpBar ℓ) fun g => ↑((u x) g) - 1)
              (ribetNormaliser (γ π) a (y π) (↑ℓ ^ (m₀ + D.h₂ * h)) θ)).det)
        π d ∧
      ellVal (↑Data.chosenGroupOrder ^ 3 * d) ≤ ↑(Fintype.card r) * ↑(rowBudget D ℓ)
```
commentaire :
```
Ribet's method. Let u_x be `IsLabelledColumn`, of trace ψ·row + Σ_{e<t} cyc^{−e} with
`SelmerLengthLe` on 𝓧, with places `IsPrimeTriangle`, and S, 𝒥 as in `IsTraceIdeal`, e_j(1) = 1.
Then x ↦ det Σ_g ω_g(u_x(g) − 1), ω from `ribetNormaliser`, satisfies `IsRibetElement` at π with
coefficient d, v(`chosenGroupOrder`³·d) ≤ |r|·`rowBudget`.

Ribet's method with congruent blocks and tied auxiliary primes. 
```

## 5. Étape 4 : la suite de cinq preuves

Contrôle des bornes (`findDeclarationRanges?`, journal `pieces_lean.log`) :

| déclaration | fichier attendu | lignes attendues | fichier trouvé | lignes trouvées | |
|-|-|-|-|-|-|
| `denominatorLe_rowBudget` | `src/New/Selmer/DenominatorBound.lean` | 42–166 | `src/New/Selmer/DenominatorBound.lean` | 42–166 | identiques |
| `Data.depth_indicator_jet` | `src/New/Rows/GluedFormTheta.lean` | 27–143 | `src/New/Rows/GluedFormTheta.lean` | 27–143 | identiques |
| `exists_length_shaOdd_le` | `src/Lib/Cyclotomic/OddSha/OddShaBound.lean` | 63–134 | `src/Lib/Cyclotomic/OddSha/OddShaBound.lean` | 63–134 | identiques |
| `exists_mFoldTwist_selmerLengthLe` | `src/New/Selmer/TwistForRows.lean` | 8–59 | `src/New/Selmer/TwistForRows.lean` | 8–59 | identiques |
| `Data.weylNormSq_linePolyCoords_le` | `src/New/Rows/LineCoordinates.lean` | 198–238 | `src/New/Rows/LineCoordinates.lean` | 198–238 | identiques |

### `denominatorLe_rowBudget` — `src/New/Selmer/DenominatorBound.lean`, lignes 82–166 (suite, 85 lignes sur 125)

```lean
   82    -- a generic normaliser is regular on the finitely many `N x` that have a regular `N x g - 1`
   83    let s := {x : B.Eigensystem ![] | ∀ g, (N x g).1.charpoly.IsRoot 1}
   84    have W (j : ℕ) (t : Set ↥sᶜ) : ∃ θ, ∀ x ∈ t, ((ribetNormaliser (@γ₀ x₀) g₁⁻¹ (@y₀ x₀) (ℓ ^ j)
   85        θ).linearCombination (intQpBar ℓ) fun g ↦ (N x g).1 - 1).det ≠ 0 := t.toFinite.induction_on _
   86      (by simp) @fun a _ _ f ⟨θ, h⟩ ↦ (not_forall.1 a.2).elim fun g k ↦ ((f.insert _).eventually_all.2
   87      fun z m ↦ ((mul_right_injective₀ (neg_ne_zero.2 (ne (ℓ ^ j : PadicAlgCl ℓ)))).comp
   88      Nat.cast_injective).tendsto_cofinite.eventually (eventually_cofinite_not_isRoot (mt ext_iff.1
   89      fun e ↦ m.elim (k <| ((Matrix.eval_charpoly ..).trans (coeff_det_X_add_C_card ..).symm).trans <|
   90      · ▸ e _) (h z · (coeff_det_X_add_C_zero (_ - (N z g).1) _ ▸ e 0))))).exists.imp' (θ + .single g
   91      ·) (by simp_rw [IsRoot.def, eval_det]; intro; convert id
   92             simp [ribetNormaliser, X_mul,
   93               ← Matrix.smul_eq_mul_diagonal, -Finsupp.smul_single]; module)
   94    choose θ z' hθ hz' using (W _ .univ).imp fun θ h ↦ ((IsFractionRing.isAlgebraic_iff (intQpBar ℓ)
   95      (PadicAlgCl ℓ) _).2 (.of_finite ..)).exists_nonzero_coeff_and_aeval_eq_zero
   96      (Pi.isUnit_iff.2 (h · ⟨⟩ |>.isUnit)).mem_nonZeroDivisors
   97    rw [aeval_pi_apply, funext_iff] at hz'
   98    choose J _ _ ty hP using exists_isPrimeTriangle O.rankDiff D.algebraMap_mem_cycloField
   99      (by grw [hc.rank_le.2]; exact D.nat_lt_of_hasLogBound) (by grw [hc.rank_le.2]; exact hC) hℓ
  100      D.nat_le_of_hasLogBound fun ν g ↦ (exists_eventually_no_eigenvalue_one
  101      (hq.2.1.isLocallyConstant.continuous.smul (continuous_val.comp (hR h𝓧).continuous)) _ (by
  102      intro; simp [hq.2.1.eq_one_of_mem_inertiaAbove γ (hγ.imp (by clear * - hq; grind [IsAuxTwist])),
  103        h₀, _root_.smul_pow, smul_comm (ϑ.invAvatar g), pow_right_comm y]; rfl) (hy ν)).elim fun i
  104      hσ ↦ ⟨γ ^ i, by simp [cycChar_eq_one_of_mem_inertiaAbove (hγ.imp fun _ ↦ .imp_left (·.2))],
  105      inter_mem_inf ((eventually_mostFrobenii ((eventually_notMem_star_notMem ℓ (badPlaces D ℓ)).and
  106      (B.eventually_isOffLevel (L := ![])))).and <| .all fun x : {x : B.Eigensystem _ // (∀ g k, ‖((N
  107      x g).1.charpoly.coeff - (N x₀ g).1.charpoly.coeff) k‖ < 1) ∧ x ∈ s} ↦ x.1.2.elim fun f m ↦
  108      eventually_heckePoly_eq_string_mul (x := x.1.1) m.1.1 m.2 x.2.2 (cp _)) (preimage_mem_comap hσ)⟩
  109    -- `ν` beats the constant that `exists_diagOp_mem_ellIntegralForms` names below
  110    choose! ν hν using @ENNReal.exists_nat_gt _
  111    have w (a : EllAdicIntegers) : a.1 = algebraMap _ _ a := rfl
  112    choose Q tri q s₅ using hP _ ν.succ_pos
  113    let a := ((coeHom _).comp (chiOneInv O)).codRestrict (intQpBar ℓ) (norm_eq_one_of_continuous (by
  114      fun_prop) · |>.le)
  115    choose e s he using fun k x ↦
  116      (q k).2 x _ (s₅ k) (congr(‖_ - coeff $(charpoly_eq_mul_of_trace_pow_add _ _ _ (by
  117      simpa [N, _root_.smul_pow, pow_right_comm] using hL h𝓧 <| _ ^ ·)) _‖).ge.trans_lt <| x.2.1 _ ·)
  118    let ξ {J L x v} m (a : _ ∧ _) : B.Eigensystem (J := J) L := ⟨x, _,
  119      ⟨a.1, B.formsOfLevel_base_le _ (sp v m)⟩, a.2⟩
  120    refine (B.exists_diagOp_mem_ellIntegralForms Q (q · |>.1.2) (a := a) (N := N) (fun _ _ ↦
  121      rfl) (fun k ↦ Subtype.ext ((chiOneInv_spec (Q.frobData k).isPlaceOver (tri.isNewPlaces k).1 0
  122      (inv_mem (Q.frobData k).isPlaceOver.tameGenerator.2)).trans (pow_zero _))) _ z' (𝓧 ·)
  123      ⟨ξ m₁ m₂, h𝓧⟩ _ hc.odd.2.pos.ne' (fun k x m h₀ h₁ ↦ (s k ⟨⟨x, m⟩, fun g k ↦ h₁ ⟨_, sub_mem
  124      (algebraMap_mem _ (⟨_, cp ..⟩ : EllAdicIntegers)) (B.charpoly_mem_heckeAlgebra (a := a) (fun _
  125      _ ↦ rfl) g k)⟩ (sub_self _), by_contra (h₀ <| hz' ⟨_, ·⟩)⟩).imp fun _ ↦ .imp_right (·.trans
  126      (Polynomial.map_dvd _ (Finset.univ.dvd_prod_of_mem _ (Finset.mem_univ _)))))
  127      (dvd_iff_ellVal_le.2 <|
  128      (hν (by simp [ellVal, ne, w, map_ofNat]; exact (hθ <| Subtype.ext ·))).le.trans <| by simp [w])
  129      fun S _ hS ↦ ribet_columns hc hq hh tri S (co _ _ (q · |>.1.1.1) _ ·.2) .refl (fun x ↦
  130      ⟨hR x.2, hS₀ x.2⟩) (hL ·.2) hS (fun j ↦ (eval_prod ..).trans
  131      (Finset.prod_eq_one fun i _ ↦ he j i) : ∀ j,
  132      eval (1 : EllAdicIntegers) _ = 1) _ θ).elim fun s h ↦ ?_
  133    let' E s := B.diagOp (L := Q.w) s ∘ₗ toSmoothForm
  134    have key s {y v} m a : (E s ∘ₗ tupleProj O c) v = _ := congr(E
  135      s $(IsApt.tupleProj_eq_self_of_mem_range m)).trans (B.diagOp_apply s (@ξ _ _ y v m a) a.1)
  136    refine ⟨_, fun v m ↦ (z m).elim (⟨0, by simp [·]⟩) fun k ↦ ⟨_, key _ k.1 k.2.choose_spec⟩,
  137      fun l e ↦ smul_left_injective ℂ m₂.2 (key s m₁ m₂ ▸ e) ▸ ?_, fun a b w m e ↦ ?_⟩
  138    convert ellVal_le_iff.1 h.1 using 1 <;> simp [rpow_def_of_pos, pos] <;> ring
  139    have : _ • _ • w.toSmoothForm ∈ BaseLevel.ellIntegralForms := e ▸ h.2 _ (sp _ ⟨_, rfl⟩) _ (j _
  140      fun _ h ↦ by simpa using! (weylGauge_le_one_iff (ι := _) _ h).1 ((hΞ b).1 _)) _ (sp _ ⟨_, rfl⟩)
  141      (fun s k ↦ (hw.trans (sInf_le fun v m ↦ (z m).elim (by simp [·]) fun r ↦ r.2.elim fun _ a ↦ by
  142      simpa [k (ξ r.1 a) ⟨v, m, a⟩] using key s r.1 a) : _ ≤ (E s ∘ₗ _).ker) (by simp))
  143      fun s k ↦ (E s ∘ₗ _).sub_mem_ker_iff.1 (show tupleProj O c (Ξ' b - _) ∈ (E s).ker by
  144      -- a weak lift that is orthogonal to the cut and to the impostors at `w` is an impostor
  145      choose w ok hv hS using ((B.eventually_isOffLevel (L := ![])).and_frequently
  146        (frequently_isSplit_notMem_places O)).exists
  147      refine le_of_isotypic_mem (Z :=
  148        (tupleProj O c).range ⊓ Zᗮ ⊓ (_ ⊓ (O.heckePolyOnForms hv hS (O.testValue w)).ker)ᗮ) (by
  149        iterate 2 intros; apply_rules only [Sublattice.inf_mem, orthogonal_mem_invtSubmodule_hecke,
  150          IsApt.range_tupleProj_mem_invtSubmodule, hT]
  151        intro; simp +contextual [O.heckePolyOnForms_comm hv]) (fun x v r a ↦ by_contra fun H ↦
  152        inner_self_ne_zero.2 (ne_zero_of_map a.2) (r.2 v ⟨r.1, ?_⟩)) ⟨⟨⟨_, rfl⟩,
  153        isSymmetric_tupleProj.orthogonalComplement_mem_invtSubmodule (hw.trans (sInf_le fun v m ↦
  154        (z m).elim (by simp [·]) (by simp [tupleProj_eq_self_of_mem_range ·.1, m.1]))) (by simp)⟩,
  155        fun _ a ↦ by rw [← isSymmetric_tupleProj, tupleProj_eq_self_of_mem_range a.1.1,
  156        sub_mem ((hΞ b).2 _ _ _) (orthogonal_le inf_le_right (by simp)) _ ⟨⟨le a.1.1, a.2⟩, a.1.2⟩]⟩
  157      let y {J L} := @ξ J L x v r.1.1 a
  158      choose z t e u using hasHeckePolyAt_of_mem_eigenformsAt (ok.2.2.2 _ y.2 ⟨a.1, sp _ r.1.1⟩) hv
  159      simpa [O.heckePolyOnForms_eq_smul _ _ (isSphericalWith_of_heckeSplit z u), ne_zero_of_map a.2,
  160        e, eval_heckePoly, AuxPair.testValue, AutChar.frobValue, HeckeChar.atUnif] using
  161        isRoot_hecke_string a.1 a.2 (by_contra fun h ↦ H <| by simp [E, B.diagOp_apply s y a.1,
  162        k y (hz' ⟨y, h⟩)]) ok.2.2.1 ⟨z, t, e, u⟩ (by simp [O.rank_lt]))
  163    simpa [nsmul_eq_mul, ← PadicComplex.norm_extends ℓ D.chosenGroupOrder, inner_smul_right_eq_smul,
  164      field] using (Ξ a).norm_inner_le_one (D.chosenGroupOrder • D.chosenGroupOrder • w) ⟨(algebraMap
  165      ..).comp ιℓ.toRingHom⟩ (D.card_classAut_dvd_chosenGroupOrder hc.card_le levelOf_le_Kf) (hl a _)
  166      (weylGauge_le_one_of_integralAbove (ι := _) _ (by simpa using! this · ·))
```

### `Data.depth_indicator_jet` — `src/New/Rows/GluedFormTheta.lean`, lignes 67–143 (suite, 77 lignes sur 117)

```lean
   67      (hΘ 1 (by simp) · |>.mono (by simp; grw [norm_le_one]; simp))
   68    have ⟨u, v, k⟩ := P.cmCurve.isSeriesGenerator_translatedWpDeriv.exists_mul_eq_one (SetLike.coe_mem
   69      (∏ b, ⟨_, (H.2.2.2.2.2 ((j b).1 • 1, (j
   70      b).1 ^ 2 • 1) (denseRange_natCast.induction_on (j b) (isClosed_closure.preimage (by fun_prop))
   71      (subset_closure ⟨·, by simp [sq, Algebra.smul_def]⟩))).2.1⟩)) (by simp [*])
   72    convert r 3 (r 2
   73      (r 1 (r 0 (hΘ _ (SetLike.coe_mem (∏ i, ⟨_, subst_mem_multiPhiRing _ v i⟩ ^ c i))))))
   74    refine .mp ?_ congr(∏ i, PowerSeries.substAlgHom (a := linearSeries (μ i)) (by simp) $k ^ c i)
   75    simp [*, Θ, MvPowerSeries.inv_eq_iff_mul_eq_one, expSubst_add, rescale_subst, add_smul,
   76      ← sum_smul, mul_pow, ← expSubst_sum, by simpa using congr(($hj).1)]; ring
   77    have h6 := by simpa [mul_assoc, Θ] using (hΘ · · |>.mul r)
   78    choose f k l using katz_divisibility_limit P.cmCurve
   79    have hC a := by simpa [norm_natCast_eq_inv_pow_padicValNat, ← rpow_natCast, ← rpow_mul, q,
   80      ← rpow_sum_of_pos] using ((h6 _ (subst_mem_multiPhiRing _ (k _) i) a).mono
   81      (by simp [μ, -map_mul, h]; grw [← norm_mul, ← l]) :)
   82    obtain ⟨α, hα, H⟩ : HasLargeSplit N 12 a (p ^ (-D.forcedPart p - ∑ x,
   83      ↑(padicValNat p (D.depthLossInt (a x))) + ∑ x, ↑(padicValNat p (a x)!)))
   84    · by_cases l : chiK P.d p = 1
   85      · convert ((hC a).mul (hC 0)).mono _ <;> simp [forcedPart, localAsk, nonsplitWeight, *,
   86          Finset.sum_nonneg]
   87      have k i := (coprime_primes o.1 (D.g_prime i)).2 (l <|
   88        chiK_eq_one_of_modEq_one <| · ▸ D.g_modEq_one _)
   89      obtain ⟨s1, i, y, A, h4⟩ := (@norm_iota_periodFactor_eq_one P D.s p _ · (l ∘ chiK_eq_one_of_dvd
   90        _ o.1)), D.exists_isFrobPacking hm o.1 l
   91      obtain ⟨b, e, τ, t, u, z, G⟩ := exists_hasLargeSplit_of_pairs l A (by simpa using hΘ 1)
   92        (by simp [Θ]) r ⟨_, _, _, _, 1, S, 0, hw.repeat_vectors, by
   93        simpa [Θ, μ, S, *, prod_prod_type, Fintype.prod_sigma] using .mul_right (k 0) (k 1)⟩
   94      obtain ⟨⟨a, rfl⟩, ⟨h, rfl, h4⟩ | h4⟩ := exists_add_of_le e, h4
   95      obtain ⟨F, H⟩ : ∃ F : P.cmCurve.multiPhiRing μ,
   96        IsLowestTerm 1 F a (ιₚ (conj S * S * D.gProd) ^ a.degree) := a.toMultiset_toFinsupp ▸
   97        a.toMultiset.induction_on ⟨1, by simp [IsLowestTerm]⟩ fun (x, _) _ ⟨F, v⟩ ↦ by
   98        simp_rw [← Multiset.singleton_add, map_add, pow_add]
   99        refine ⟨⟨_, ∑ i, .C (c i * ⟨_, norm_periodFactor_mul_conj_le_one (ι :=
  100          ⟨ιₚ.comp conj⟩) (hw.1 i) x⟩) * .X i, RingHom.comp_apply ..⟩ * F, .mul (fun d hd ↦ ?_) v⟩
  101        simp [Finsupp.weight_apply, le_succ_iff, Finsupp.sum_eq_one_iff, map_mul, -map_natCast,
  102          ↓substAlgHom_X, coeff_monomial, mul_assoc, @eq_comm _ d] at hd ⊢
  103        obtain rfl | ⟨y, _, ⟨⟩⟩ := hd.imp_left d.degree_eq_zero_iff.1 <;> simp [Finsupp.single_apply]
  104        simpa [μ, mul_sum, mul_assoc, mul_left_comm (ιₚ S), apply_ite ιₚ, cast_comm,
  105          apply_ite factorial, Finsupp.single_left_inj] using congr(ιₚ (conj S * S * $(hw.2 _ y)))
  106      apply (G.mul (h6 _ F.2 _)).mono
  107      simp [H a, gProd, (k _).norm_natCast_eq_one, show ‖ιₚ (conj _)‖ = 1 from s1 ⟨.comp ..⟩, *, S,
  108        nonsplitWeight, sq,
  109        ← sum_mul, sum_prod_type, field, mul_self_sub_one, ← cast_sum] at h4 ⊢; linarith
  110      apply (G.mul (hC a)).mono
  111      have v {x n} (h : n ≤ (b + a) x) := @padicValNat_factorial_mem_Icc p _ n (D.b₂ * 2) (by
  112        grw [h, pow_mul, ← Nat.lt_pow_self hp1, ← @cast_le ℝ, (hm _).2]
  113        use D.le_of_hasLogBound)
  114      grw [(v le_rfl).2, ← (v le_add_self).1, ← (v (t _)).1] <;> simp [← rpow_add, ← cast_sum, ← z,
  115        hp1, q, ← mul_sum, div_eq_inv_mul, Finsupp.degree_eq_sum, sum_prod_type] at h4 ⊢ <;> linarith
  116    let γ := Finsupp.equivFunOnFinite.2 fun (s, i, ()) ↦ α i (s, ())
  117    set L := V.jetSeries _
  118    have he b i : e (α b) i * 3 ≤ c i
  119    grw [Finsupp.le_degree, he, ← hc, ← hα, map_sum, ← single_le_sum] <;> simp
  120    obtain ⟨F, -, hF, hA, K, u, k, hx, hK, hs⟩ := exists_finitePart_of_isTightFrame V D.piG g0
  121      (by simpa [gProd] using congr($(D.norm_piG).val.1)) hw (fun (i, b, _) ↦ (_, 0, e (α b) i))
  122      (Nat.sub_add_cancel <| he _ ·.1) omega₀_mem_cmCurve_lattice
  123      (by simp [QuadField.area_eq_of_eq_scaledIdeal latticeModule_cmCurve])
  124    obtain ⟨x, -, E⟩ := (by simpa only [(exists_heis_vacElem_eq_sum_modDatum _ _ hS (hx
  125      _)).choose_spec, sum_smul, map_sum, V, map_smul, map_mul, mul_sum, ← sum_product',
  126      Space.rho_finVec, LinearMap.comp_apply, ← coeff_map, smul_eq_mul] using congr(ιₚ (V.θ (V.ϱ
  127      (finVec y) $(hs (coeff γ ∘ₗ L))))) : _) ▸ exists_norm_finsetSum_le ..
  128    use γ, x.2, by simp [γ, ← hα]
  129    rw [(by simpa using (hF 0).2 :), show _ * _ = S by simp [jetScale, field], (?_ : MvPowerSeries.map
  130      ιₚ _ = ∏ b, rename (·.1, b, ()) (Φ (α b))), (?_ : coeff _ _ = ∏ b, coeff _ (Φ (α b)))] at E
  131    simp [Q, N, intVacuum, prod_prod_type, rpow_add, rpow_sub, q, rpow_sum_of_pos,
  132      prod_eq_zero_iff] at Q0 E H t0 ⊢
  133    grw [hA, norm_natCast_le_one, ← H] at E
  134    simp [field, *, norm_natCast_eq_inv_pow_padicValNat] at E ⊢; linarith
  135    simp [coeff_prod, coeff_rename, prod_univ_sum]
  136    rw [sum_comm' (t' := {α}) (s' := fun β ↦ {∑ b, .single b ((β b).mapDomain (·.1, b, ()))})] <;>
  137      simp [Finsupp.ext_iff, ite_and, Finsupp.mapDomain, Finsupp.sum_fintype, Finsupp.single_apply,
  138        sum_prod_type, @eq_comm _ (ite ..)]
  139    clear * -; aesop
  140    simp (disch := fun_prop) [Φ, Θ, taylorAtZero_congr _ (monomialSection_eq _ _), taylorVia]
  141    simp [μ, rename_eq_subst, subst_comp_subst_apply, he, subst_mul, PowerSeries.subst, map_subst,
  142      subst_pow, ← prod_mul_distrib, prod_prod_type_right, PowerSeries.map]
  143    simp [← rename_eq_subst, linearSeries, sum_prod_type, mul_comm (_ ^ c _), smul_eq_C_mul]
```

### `exists_length_shaOdd_le` — `src/Lib/Cyclotomic/OddSha/OddShaBound.lean`, lignes 103–134 (suite, 32 lignes sur 72)

```lean
  103        simp [z, T, mul_left_comm,
  104          ← Fintype.sum_equiv (.mulRight (cycCharMod Ω N g)) _ (fun t ↦ T ψ (s t)
  105          k) fun t ↦ hT (s t * g) (by simp [s, *]), fun u ↦ hA u g (b (u * g) k) (b u (g * k))], by
  106        rintro g (_|⟨h, d⟩); simp [z, T, *, hA _ cmConj 1 1]
  107        choose w e using fun u ↦ hN («conj» u g) (by simpa)
  108        have k u : x (w u) = 0 := d.rec (fun ⟨_, p, _, n, i⟩ ↦ a.2.1 _ ((n.smul u).exists_above.imp
  109          fun _ ⟨b, o⟩ ↦ ⟨by simpa [← o, placesDividing] using p, _, b, (e u).symm.subst (i.conj u)⟩))
  110          fun ⟨A, p, i, a⟩ ↦ m.1.1 _ ⟨u • A, by simpa using (val_smul_lt_one u).2 p, ite_eq_right he ▸
  111          ⟨(e u).symm.subst (conj_mem_decompGroup_smul i), by simp [*]⟩⟩
  112        simp [z, T, *, fun t ↦ hA t g (w t) (w (t * cmConj))]⟩; And.intro hZ
  113      fun (h : ∀ ψ, cycPowDirichlet l e ψ cmConj = -1 → z ψ = 0) g () ↦ show (4 * φ N) • x g () = 0 by
  114        have := mul_eq_one_iff_inv_eq.1 isComplexConj_cmConj.mul_self
  115        linear_combination (norm :=
  116          (simp [sum_characters_eq, cast_smul_eq_nsmul, z, T, s, *, cycPowDirichlet,
  117         ← sum_smul, ← mul_sum, sum_comm, -hE, fun g ↦ hA 1 (ι g) g (conjGal g)]; ring))
  118         Fintype.sum_congr (z · (ι (conjGal g))) (z · (ι g)) (fun ψ ↦ by
  119         cases (cycPowDirichlet l e ψ cmConj).inv_eq_self_iff.1 (by grind) <;> simp [(hZ
  120           ψ).2.symm, *]) + 2 * φ N * congrFun₂ ((Submodule.mem_iInf _).1 m.1.2 he) g ()
  121    by_contra C; have K {ι} [Fintype ι] (p : ι → _) c H :=
  122      C (.trans (length_le_of_detecting_points (.funUnique ..)
  123      (fun z h i ↦ (mul_smul ..).trans (funext (hΦ (nsmul_mem h _) (fun ψ k ↦ by simpa [funext_iff]
  124      using (nsmul_component_eq_zero hS k he (hZ h _))) (p i)))) H) (addVal_le_iff_dvd.2 (prod_const
  125      (Y e) ▸ (pow_dvd_pow_of_dvd_of_le (dvd_prod_of_mem Y (by grind)) c).mul_right _).natCast))
  126    have := mt (Fintype.card_coe p ▸ hp y (by omega)) (K (↑) · (H · ·.2 ∘ Subtype.forall.1))
  127    choose! γ hγ using (exists_detecting_points_component (O :=
  128      O) (ψ := ·) hS · he (hX e he) (by nlinarith))
  129    refine K (fun (t, ψ, i) ↦ b (s t) (γ ψ i)) ?_ fun z h k ↦ (nsmul_eq_zero_iff_of_coprime (.pow_left
  130      n (coprime_of_lt_prime out ?_ _L.out))).1 ⟨funext₂ ?_, funext₂ (hΦ h (hγ · · _ (hZ h _) ?_))⟩
  131    simp [by simpa using sum_characters_eq O (n := N) 1]; grw [(?_ : φ _ ≤ y),
  132      factorization_le_of_le_pow ((hk _ he).trans ?_), add_one_le_of_lt (?_ : y ^ 6 < y ^ 18)]
  133    all_goals (try gcongr) <;> first | nlinarith [N.totient_le] | simp [↓nsmul_quot_eq_zero, k (_, _,
  134      _)]
```

### `exists_mFoldTwist_selmerLengthLe` — `src/New/Selmer/TwistForRows.lean`, lignes 48–59 (suite, 12 lignes sur 52)

```lean
   48      s₇.trans' (normLength_mono (length_mono ?_))⟩
   49    rintro x ⟨⟨h⟩⟩; use mem_obeying.2 ?_
   50    let := e.toAlgebra; have := (inclusion.faithfulSMul hO).to_isTorsionFree
   51    have := Finite.right ℤ_[ℓ] O.1 O'.1
   52    rintro _ (H | ⟨_, ⟨_, ⟨v, rfl⟩, f, hf, rfl⟩ | rfl, rfl⟩)
   53    exacts [mem_obeying.1 h _ (.inl (by simpa [unionWithConj] using! H)), mem_obeying.1 h _ (.inr ⟨_,
   54      ⟨v, rfl⟩, mapRel _ f, fun z a ↦ funext fun i ↦ (forall_dual_apply_eq_zero_iff O _).1 fun l ↦ by
   55      simpa [← smul_toAlgebra, mapRel, linearCombination, ↓sum_mapRange_index, sum] using congrFun
   56        (hf _ (crysCocycles.map a ((l.restrictScalars _).compLeft _) fun g ↦ by simp [funext_iff,
   57        twistRep, mulVec, dotProduct, ← smul_toAlgebra, by simpa [← k] using
   58        (s₂.eq_one_of_mem_decompGroup v.2 v.1.isPlaceOver_placeOver g.2)])) i,
   59      mapDomain_mapRange _ _ _ _ (map_add _)⟩), by simpa [mapRel]]
```

### `Data.weylNormSq_linePolyCoords_le` — `src/New/Rows/LineCoordinates.lean`, lignes 238–238 (suite, 1 lignes sur 41)

```lean
  238    simp [_root_.funext_iff, firstColsCoord, map_fockPairing, MvPolynomial.map_map, ← h.1]
```

## 6. Étape 5 : cinq comptes vérifiés par Lean

### 5.1 Fiches

**Nom donné : `Data.PadIndex` ; nom trouvé : `Data.PadIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 72–74.

`#print` (coupé à quarante lignes) :
```lean
@[reducible] def Data.PadIndex : {P : Parameters} → {D : Data P} → ↑D.LiftIndex → Type :=
fun {P} {D} j => Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))
```
`#check` :
```lean
Data.PadIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type
```
Commentaire de documentation :
```
The index set of the padding I_j⁻ ⊕ I_{3m−j} of W_j: a block of j elements and a block of 2m
+ (m − j) elements. 
```
Source (énoncé et preuve, 3 lignes) :
```lean
   72  /-- The index set of the padding I_j⁻ ⊕ I_{3m−j} of W_j: a block of j elements and a block of 2m
   73  + (m − j) elements. -/
   74  abbrev PadIndex := Fin j ⊕ Fin (2 * D.m + (D.m - j))
```

**Nom donné : `Data.FlatIndex` ; nom trouvé : `Data.FlatIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 35–36.

`#print` (coupé à quarante lignes) :
```lean
@[reducible] def Data.FlatIndex : {P : Parameters} → Data P → Type :=
fun {P} D => Fin (6 * D.m + 1)
```
`#check` :
```lean
Data.FlatIndex {P : Parameters} (D : Data P) : Type
```
Commentaire de documentation :
```
The index set, with 6m + 1 elements, of the definite space I♭ = I_{6m+1}. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   35  /-- The index set, with 6m + 1 elements, of the definite space I♭ = I_{6m+1}. -/
   36  abbrev FlatIndex {P : Parameters} (D : Data P) := Fin (6 * D.m + 1)
```

**Nom donné : `Data.SmallIndex` ; nom trouvé : `Data.SmallIndex`** — sorte `def`, module `New.Rows.LineCoordinates`, fichier `src/New/Rows/LineCoordinates.lean`, lignes 38–39.

`#print` (coupé à quarante lignes) :
```lean
@[reducible] def Data.SmallIndex : {P : Parameters} → Data P → Type :=
fun {P} D => D.RowIndex ⊕ Fin (D.t - 9 * D.m - 1 - D.r)
```
`#check` :
```lean
Data.SmallIndex {P : Parameters} (D : Data P) : Type
```
Commentaire de documentation :
```
The index set of V°: the r indices of W_j and t − 9m − 1 − r further ones. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   38  /-- The index set of V°: the r indices of W_j and t − 9m − 1 − r further ones. -/
   39  abbrev SmallIndex {P : Parameters} (D : Data P) := D.RowIndex ⊕ Fin (D.t - 9 * D.m - 1 - D.r)
```

**Nom donné : `Data.posRank` ; nom trouvé : `Data.posRank`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 118–119.

`#print` (coupé à quarante lignes) :
```lean
@[reducible] def Data.posRank : {P : Parameters} → Data P → ℕ → ℕ :=
fun {P} D j => D.k + j - 1
```
`#check` :
```lean
Data.posRank {P : Parameters} (D : Data P) (j : ℕ) : ℕ
```
Commentaire de documentation :
```
The natural number k + j − 1, the number of positive basis vectors of W_j. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
  118  /-- The natural number k + j − 1, the number of positive basis vectors of W_j. -/
  119  abbrev posRank := D.k + j - 1
```

**Nom donné : `Data.reducedHalfGap` ; nom trouvé : `Data.reducedHalfGap`** — sorte `def`, module `New.Data.AdmissibleData`, fichier `src/New/Data/AdmissibleData.lean`, lignes 97–98.

`#print` (coupé à quarante lignes) :
```lean
def Data.reducedHalfGap : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.h₂ - (D.t + 1) / 2
```
`#check` :
```lean
Data.reducedHalfGap {P : Parameters} (D : Data P) : ℕ
```
Commentaire de documentation :
```
The natural number h₂ − ⌊(t+1)/2⌋, with h₂ half the gap and truncated subtraction. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   97  /-- The natural number h₂ − ⌊(t+1)/2⌋, with h₂ half the gap and truncated subtraction. -/
   98  def reducedHalfGap := D.h₂ - (D.t + 1) / 2
```

Utilisés aussi par les énoncés : `Data.CarrierIndex`, `Data.LPlusIndex`, `Data.BigIndex` (fiches dans `d_ou_vient_le_facteur_m.md`) et `Data.rank_bounds_card_bigIndex` :

**Nom donné : `Data.rank_bounds_card_bigIndex` ; nom trouvé : `Data.rank_bounds_card_bigIndex`** — sorte `thm`, module `New.Exchange.GridModuli`, fichier `src/New/Exchange/GridModuli.lean`, lignes 59–61.

`#check` (coupé à 40 lignes) :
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

### 5.2 Le fichier et ce que Lean en dit

`<volume>/appoint/pieces/Comptes.lean`, lu par `lake env lean` (volume en lecture seule, rien reconstruit). Deux essais en tout.

**Essai 1** : le fichier proposé, tel quel (`Comptes_essai1.lean`). Sortie de Lean en entier (`<volume>/journaux/pieces_comptes_essai1.log`) :
```
<volume>/appoint/pieces/Comptes.lean:14:48: error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  b ≥ 0
  a ≥ 0
  a - b ≥ 1
  a - b ≥ 1
where
 a := ↑↑j
 b := ↑D.m
<volume>/appoint/pieces/Comptes.lean:24:80: error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  b ≥ 0
  a ≥ 0
  a - b ≤ -1
where
 a := ↑D.m
 b := ↑↑j
<volume>/appoint/pieces/Comptes.lean:24:60: warning: This simp argument is unused:
  card_plat

Hint: Omit it from the simp argument list.
  [apply] simp [Data.LPlusIndex, Data.CarrierIndex, Data.LiftIndex] at hj ⊢

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
'Comptes.card_porteur' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.card_remplissage' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Comptes.card_plat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.card_lplus' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Comptes.degre_le' depends on axioms: [propext, Classical.choice, Quot.sound]
code 1

real	0m5,135s
user	0m0,034s
sys	0m0,041s
```
Les deux preuves refusées (`card_remplissage`, `card_lplus`) : après `simp … at hj ⊢`, `omega` ne trouve pas `j ≤ m` (le contre-exemple qu'il propose a `j > m`). Leurs `#print axioms` montrent `sorryAx`, celui que Lean pose de lui-même pour une preuve en erreur.

**Essai 2** : seules les preuves de ces deux énoncés changent ; aucun énoncé n'est changé. Dans les deux cas, `have hj := j.2` puis `simp [...] at hj ⊢` devient `have hj : (j : ℕ) ≤ D.m := j.2.2`, puis `simp` sur le but seul. Pour `card_lplus`, `Data.LiftIndex` et `card_plat` sont retirés de la liste de `simp` (Lean signalait `card_plat` comme inutile).

Texte final du fichier :
```lean
import Main

namespace Comptes
variable {P : Parameters}

/-- L'ensemble porteur a 3m éléments. -/
theorem card_porteur (D : Data P) : Fintype.card D.CarrierIndex = 3 * D.m := by
  simp [Data.CarrierIndex]; omega

/-- Le remplissage de W_j a 3m éléments, quel que soit j. -/
theorem card_remplissage {D : Data P} (j : ↑D.LiftIndex) :
    Fintype.card (Data.PadIndex j) = 3 * D.m := by
  have hj : (j : ℕ) ≤ D.m := j.2.2
  simp [Data.PadIndex]; omega

/-- Il y a 6m + 1 indices plats. -/
theorem card_plat (D : Data P) : Fintype.card D.FlatIndex = 6 * D.m + 1 := by
  simp [Data.FlatIndex]

/-- L'espace L⁺ a 12m + 1 − j éléments. -/
theorem card_lplus {D : Data P} (j : ↑D.LiftIndex) :
    Fintype.card (Data.LPlusIndex j) + ↑j = 12 * D.m + 1 := by
  have hj : (j : ℕ) ≤ D.m := j.2.2
  simp [Data.LPlusIndex, Data.CarrierIndex]; omega

/-- Pour une colonne de longueur h ≥ k − 1, la taille de V″ moins h vaut au plus 10m + 1. -/
theorem degre_le {D : Data P} (j : ↑D.LiftIndex) (h : ℕ) (hh : D.posRank ↑j - h ≤ ↑j) :
    Fintype.card (Data.BigIndex j) - h ≤ 10 * D.m + 1 := by
  obtain ⟨-, -, hr, -, -, hc⟩ := Data.rank_bounds_card_bigIndex j
  simp only [Data.posRank] at hh
  omega

#print axioms card_porteur
#print axioms card_remplissage
#print axioms card_plat
#print axioms card_lplus
#print axioms degre_le

end Comptes
```
Sortie de Lean en entier (`<volume>/journaux/pieces_comptes_essai2.log`) :
```
'Comptes.card_porteur' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.card_remplissage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.card_plat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.card_lplus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Comptes.degre_le' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0

real	0m5,037s
user	0m0,036s
sys	0m0,041s
```
Contrôle : le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide` (`grep` : aucune ligne). Aucun `#print axioms` ne montre `sorryAx` : les cinq dépendent seulement de `propext`, `Classical.choice` et `Quot.sound`.

| énoncé | ce qu'il dit | verdict |
|-|-|-|
| `card_porteur` | `Fintype.card D.CarrierIndex = 3 * D.m` | accepté (essai 1) |
| `card_remplissage` | `Fintype.card (Data.PadIndex j) = 3 * D.m` | accepté à l'essai 2, preuve changée, énoncé inchangé |
| `card_plat` | `Fintype.card D.FlatIndex = 6 * D.m + 1` | accepté (essai 1) |
| `card_lplus` | `Fintype.card (Data.LPlusIndex j) + ↑j = 12 * D.m + 1` | accepté à l'essai 2, preuve changée, énoncé inchangé |
| `degre_le` | `D.posRank ↑j - h ≤ ↑j → Fintype.card (Data.BigIndex j) - h ≤ 10 * D.m + 1` | accepté (essai 1) |

Aucun énoncé n'a dû être « adapté » : le verdict « accepté après adaptation » ne s'applique à aucun.

## 7. Étape 6 : pour finir

Dossier vérifié (`<volume>/journaux/pieces_etape6.log`, volume entier en lecture seule) :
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

real	0m4,835s
user	0m0,031s
sys	0m0,043s
```
Copie, hors du conteneur, sans rien changer (`sortie_etape6.txt`) :
```
taille (du -sb) : 15078128659 octets ; du -sh : 15G
diff -rq des deux src :
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
La liste est celle attendue : seul `New/Data/Magnitudes.lean` diffère. La taille est la même, à l'octet près, qu'à la fin du relevé précédent (15 078 128 659 octets).

## 8. Programmes et fichiers d'appoint

- `<volume>/appoint/pieces/Pieces.lean` : le préambule de `Facteur.lean` (avec `#fiche` et `#appuis` ; `#check` porté de trente à quarante lignes dans `fiche`), les nouvelles commandes `#enonce` et `#valeur`, puis les appels des étapes 1 à 5.1 et les `#print`. Journal `pieces_lean.log`.
- `<volume>/appoint/pieces/Pieces2.lean` : `#print` de `Data`, `Parameters`, `Data.b`, `Data.k` (fiches de l'étape 2.2). Journal `pieces_lean2.log`.
- `<volume>/appoint/pieces/Comptes.lean` : étape 5. Journaux `pieces_comptes_essai1.log` et `pieces_comptes_essai2.log`.
- Hors du conteneur, dans `<travail>/` : `chercher_noms.py` (repris), `citeurs.py` (généralise `listes_graphe.py` à des noms donnés ; même règle), les `grep` des recherches (`grep_<mot>.txt`), `Comptes_essai1.lean` et `Comptes_essai2.lean` (copies des deux essais), et `ecrire_rapport.py` (ce rapport).
- Lanceur : `verifie_ro.sh`, celui des fois précédentes.

Texte des commandes ajoutées dans `Pieces.lean` (le reste est le texte de `Facteur.lean`, recopié dans `d_ou_vient_le_facteur_m.md`) :
```lean
/-- `#enonce n` : constantes écrites à la main citées directement par le type de n (sans
traverser), chacune avec son `#check` coupé à quinze lignes et son commentaire. -/
elab "#enonce " id:ident : command => liftTermElabM do
  let env ← getEnv
  let n ← realizeGlobalConstNoOverloadWithInfo id
  let some ci := env.find? n | throwError "introuvable"
  let mut l : Array Name := #[]
  for c in ci.type.getUsedConstants do
    if c != n && (← estMain c) then l := l.push c
  let ls := l.toList.eraseDups.toArray.qsort Name.lt
  let mut s : Array String := #[]
  for c in ls do s := s.push (← fiche c 15)
  logInfo m!"@@ENONCE {n} : {ls.size} constantes écrites à la main citées par l'énoncé\n@@LISTE {ls.toList}\n{"\n".intercalate s.toList}\n@@FINENONCE"

/-- `#valeur n` : constantes écrites à la main citées par la valeur de n, en traversant les
auxiliaires (même règle que `#appuis`), chacune avec sa fiche (`#check` coupé à quarante lignes). -/
elab "#valeur " id:ident : command => liftTermElabM do
  let env ← getEnv
  let n ← realizeGlobalConstNoOverloadWithInfo id
  let mut todo := #[n]; let mut vus : NameSet := {}; let mut l : NameSet := {}
  while h : todo.size > 0 do
    let d := todo.back; todo := todo.pop
    if vus.contains d then continue
    vus := vus.insert d
    let some ci := env.find? d | continue
    let some v := ci.value? (allowOpaque := true) | continue
    for c in v.getUsedConstants do
      if estAux c then
        if !vus.contains c then todo := todo.push c
      else if c != n && (← estMain c) then l := l.insert c
  let ls := l.toList.toArray.qsort Name.lt
  let mut s : Array String := #[]
  for c in ls do s := s.push (← fiche c)
  logInfo m!"@@VALEUR {n} : {ls.size} constantes écrites à la main citées par la valeur ; déclarations parcourues {vus.size}\n@@LISTE {ls.toList}\n{"\n".intercalate s.toList}\n@@FINVALEUR"
```

## 9. Ce qui n'a pas été fait, écarts, surprises

- **Tout a été fait**, étape 5 comprise. Aucun plafond n'a été atteint.
- **Écarts à la marche à suivre :**
  - Première version de `Pieces.lean` refusée par Lean : une variable mutable `l` était redéclarée (« mutable variable `l` cannot be shadowed »), et `#enonce` et `#valeur` n'étaient donc pas définies. Le nom a été corrigé en `ls`, puis le fichier relancé. La première sortie a été écrasée par la seconde, sous le même nom de journal.
  - Étape 1.2 : « écrite à la main » suit la règle des rapports précédents. Les constantes de Mathlib citées par l'énoncé ne sont donc pas comptées.
  - Étape 2.2 : la valeur est lue avec ses auxiliaires, comme pour `#appuis`. Pour `Data.depthLossInt`, deux déclarations ont été parcourues.
  - Pour une définition ou une structure, la fiche donne le `#print`, puis le `#check`. Pour les structures de l'étape 3.1, le `#print` est donné en entier, comme demandé (« avec tous ses champs »), même au-delà de quarante lignes.
  - Les citeurs sont pris dans `graphe.tsv` : citation directe dans le type ou le corps, sans traverser les auxiliaires (même règle que `listes_graphe.py`).
  - Étape 4 : la « suite » va de la 41e ligne de la déclaration (première ligne + 40) jusqu'à la dernière, avec les numéros de ligne du fichier.
  - Étape 5 : deux preuves sur cinq ont été changées au deuxième essai. Aucun énoncé n'a été changé.
- **Ce qui surprend, montré sans être arrangé :**
  - `Data.depthLossInt` ne cite pas `Data.m`. Sa valeur est `(n - c + 1).ascFactorial c ^ 2` avec `c = ⌈60 * D.b / ↑D.k⌉₊`, et les constantes écrites à la main qu'elle cite sont `Data`, `Parameters`, `Data.b` et `Data.k`. Le « m/k » attendu par la marche à suivre n'apparaît pas dans cette définition. Il n'a pas été cherché ailleurs.
  - `IsRowType.card_low_le`, le champ d'une structure, est bien dans `graphe.tsv`, avec un seul citeur.
  - Les bornes de lignes des cinq preuves de l'étape 4 et de `Data.exists_indexDvd_Bmu_divisible` sont celles annoncées.
  - Étape 5, essai 1 : `card_remplissage` et `card_lplus` ont été refusés tels que proposés (sortie complète au §6). Les trois autres ont été acceptés sans changement.

Ce rapport recopie trois pièces qui manquaient au relevé du facteur m, la fin de cinq preuves, et ce que Lean dit de cinq comptes. Il ne dit pas pourquoi le ½ est le bon exposant.
