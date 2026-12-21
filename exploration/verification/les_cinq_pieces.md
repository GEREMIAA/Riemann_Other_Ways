# Cinq pièces, et les premières briques de Stepanov en Lean

Rapport écrit le 20 décembre 2026 en suivant `lire_les_cinq_pieces_pour_claude_code.md`. Tout s'est fait dans le dossier vérifié, en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/cinqpieces_etape0.log`) :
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

real	1m17,318s
user	0m0,070s
sys	0m0,084s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici en dépendent.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap. Aucun des trois réglages de l'étape 4 de la vérification n'est appliqué.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`).
- **Lectures Lean.** Toutes se font par `lake env lean`, sans rien reconstruire. Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/pieces/`.
- **Hors du conteneur**, en lecture seule : la recherche des noms dans `graphe.tsv`, la lecture des sources du dépôt et de Mathlib, et la taille et le `diff -rq` de la copie.
- **Durées.**
  - étape 0 : 1 min 17 s ;
  - `Cinq.lean`, pour les étapes 1 et 2 : 11 s, du premier coup ;
  - étape 3 : deux essais de 6 et 5 s, environ cinq minutes avec la recherche dans Mathlib, sous le plafond de trente minutes ;
  - étape 4 : 6 s.

**Les commandes.** Le préambule de `Enonces.lean` est recopié sans changement : `#fiche`, `#appuis`, `#enonce`, `#valeur`, `#comparaisons`, et aussi `#appuisLog`, ajoutée la dernière fois et qui ne sert pas ici. Une application est **retenue** si l'un de ses trois indicateurs vaut oui :

1. une instance cite directement l'instance de m ;
2. F ou G cite `Data.m` ;
3. F ou G cite `Data.ϱ`.

**Noms** (`chercher_noms.py`, `sortie_noms.txt`) : chaque nom donné a exactement un candidat écrit à la main pour son dernier composant.

- nom donné `Data.chain₂_pairTranslates_eq_smul_chain` / nom trouvé `Data.chain₂_pairTranslates_eq_smul_chain`
- nom donné `gaugeLe_chain (écrit `H.gaugeLe_chain`, ligne 118)` / nom trouvé `Data.IsGoodDatum.gaugeLe_chain`
- nom donné `chain_at_N (écrit `H.chain_at_N`, ligne 121)` / nom trouvé `Data.IsGoodDatum.chain_at_N`
- nom donné `P.scaledCupBounds_sparse_thick` / nom trouvé `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick`
- nom donné `P.scaledCupBounds_two_sizes` / nom trouvé `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes`
- nom donné `k.few_low_jumps` / nom trouvé `Lift.KummerChart.few_low_jumps`
- nom donné `normLength_defect_le` / nom trouvé `normLength_defect_le`
- nom donné `tame_types_exponent` / nom trouvé `Lift.tame_types_exponent`

## 2. Étape 1 : le prix d'une paire de relèvements

### 1.1 Fiche de `Data.chain₂_pairTranslates_eq_smul_chain`

Lignes aujourd'hui : 78–106 (les mêmes que 78–106 la dernière fois).

**Nom donné : `Data.chain₂_pairTranslates_eq_smul_chain` ; nom trouvé : `Data.chain₂_pairTranslates_eq_smul_chain`** — sorte `thm`, module `New.Columns.TwistedHeckeType`, fichier `src/New/Columns/TwistedHeckeType.lean`, lignes 78–106.

`#check` (coupé à 40 lignes) :
```lean
Data.chain₂_pairTranslates_eq_smul_chain {P : Parameters} (D : Data P) [PadicPlace D.N] (ϑ : D.TameChar)
  (l : IsSplitLevel D.nonInducedPlaces D.N := ⋯) :
  ∃ t,
    ‖ιₚ t‖ ≤ ↑D.N ^ (2 * ↑D.m * ↑D.f * D.b) ∧
      ∀ (v : (x : ℕ) → ↥(Data.homX x).finitePart),
        ∀ φ ∈ D.ramifiedColumns,
          (chain₂ (Data.liftKernel ϑ) (Data.pairTranslates fun x => ((Data.homX x).projOnFinPart ↑D.piPlaces) (v x))
                (D.ϱ + 1))
              ↑φ =
            t •
              (chain (Data.liftKernel ϑ)
                  (fun j =>
                    ((Data.liftKernel ϑ j).ω (D.diagPointN j, D.diagPointN (j + 1)))
                      ((IsSplitLevel.name (IsSplitLevel.lastColDatum IsSplitLevel.lastBasisVector)) (v j)))
                  (2 * (D.ϱ + 1)))
                ((IsSplitLevel.fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) ↑φ)
```
Commentaire de documentation :
```
Some t with ‖ι t‖ ≤ N^{4fb(ϱ+1)} serves all data v_j and ramified columns φ: the chain of ϱ+1
pairs `Data.pairTranslates` of projected v_j at φ is t times the chain with data ω(d_j,
d_{j+1})(𝐛 ⊗ v_j) at F^{ϱ+1}φ (`IsSplitLevel.lastColDatum` of the last basis vector,
`Data.diagPointN`, `IsSplitLevel.fourierOp`). 
```
Source (énoncé et preuve, 29 lignes) :
```lean
   78  /-- Some t with ‖ι t‖ ≤ N^{4fb(ϱ+1)} serves all data v_j and ramified columns φ: the chain of ϱ+1
   79  pairs `Data.pairTranslates` of projected v_j at φ is t times the chain with data ω(d_j,
   80  d_{j+1})(𝐛 ⊗ v_j) at F^{ϱ+1}φ (`IsSplitLevel.lastColDatum` of the last basis vector,
   81  `Data.diagPointN`, `IsSplitLevel.fourierOp`). -/
   82  lemma Data.chain₂_pairTranslates_eq_smul_chain {P} (D : Data P) [PadicPlace _] ϑ (l :=
   83    D.isSplitLevel_nonInducedPlaces) : ∃ t, ‖ιₚ t‖ ≤ D.N ^
   84    (2 * D.m * D.f * D.b) ∧ ∀ᵉ (v : ∀ _, _) (φ ∈ D.ramifiedColumns),
   85    chain₂ (D.liftKernel ϑ) (D.pairTranslates (projOnFinPart _ D.piPlaces <| v ·)) (D.ϱ + 1) φ = t •
   86    chain (D.liftKernel ϑ) (fun j ↦ (D.liftKernel ϑ j).ω (D.diagPointN j, D.diagPointN _) <| l.name
   87    (lastColDatum lastBasisVector) (v j)) _ ((fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) φ) := by
   88    refine ⟨_, ?_, fun v φ a ↦ have o j f g k := eq_inv_smul_iff.2 (congr($(D.liftKernel_ω ϑ j) _ _
   89      ).trans (l.pairWeilFinite_name g f _ _ k (v j))).symm
   90      have w j a b Φ φ := by simpa using
   91        (D.liftKernel ϑ j).lift_equivariant a b Φ (smoothFormRep _ _ a⁻¹ φ)
   92      .trans (congrArg (compUpTo · _ _) (by ext; simp [TensorChain.liftInPairs,
   93        l.translateSum_eq_sum_name D.isSplitLevel_piPlaces, conjEmbedGL, diagN_eq_sdiff_mul
   94        D.piPlaces, pairTranslates, lastColDatum, charDatum, smul_sum, smul_smul, w,
   95        by simpa [↓spaceChar_rankTwist] using And.intro (o · · · 1) (o · · 1 ·⁻¹)]; rfl))
   96        (compUpTo_pairs_eq_smul D.nonInducedRep (L := fun j ↦ (D.liftKernel ϑ j).lift ∘ₗ _ ∘ₗ .applyₗ
   97        _ ∘ₗ name) (fun j ↦ ⟨fun b c f ↦ by simp [↓← funext (liftIntegralFn_mul (M := ·) l.reduction f
   98        b c), w, conjEmbedGL, by simpa [detCharAt_inclGL _ (D.charUnramifiedAt_rankTwist_of_N_mem _ _
   99        _ · <| l.natCast_mem _ ·)] using o j f (inclGL b) (inclGL c)⁻¹], fun φ ↦ by
  100      simp [← funext lastRowDatum_conj_u₀, lastRowDatum, w,
  101        conjEmbedGL, by simpa [↓spaceChar_rankTwist, ↓card_X] using (o j · l.diagNInv l.diagNInv)]
  102      exact (inv_smul_smul (_ : ℂˣ) _).symm⟩) (mem_ramified_of_mem_ramifiedColumns _ a) _)⟩
  103    simp; grw [norm_detCharAt_diagN_le, norm_detCharAt_diagN_le,
  104      IsUltrametricDist.norm_natCast_le_one, mul_inv_le_one_of_le₀] <;>
  105      (try gcongr) <;> simp [← rpow_mul_natCast, ← sq, m_eq_two_mul_varrho_add_two, prod_nonneg,
  106      norm_detCharAt_diagN_anti, D.n_mono _] <;> grind
```

### 1.2 Comparaisons

`#comparaisons Data.chain₂_pairTranslates_eq_smul_chain` : **0 applications, 0 retenues** ; déclarations parcourues : 41.

### 1.3 Appuis gardés

`#appuis Data.chain₂_pairTranslates_eq_smul_chain` : appuis directs écrits à la main 127 ; gardés 20 ; déclarations parcourues 41. Gardé : l'énoncé cite directement l'une des huit constantes.

Les 127 appuis directs écrits à la main, tous (ordre de Lean) :
```
AlgForm
AutChar
CMType
Data
FinPlace
Gf
HeckeChar
IsSplitLevel
LocField
LocProd
PadicPlace
Parameters
SmoothForm
SubmoduleElem
U
WeylIndex
algFormRep
chain
chain₂
charsTrivialOnRat
compUpTo
homSigns
instGroupGf
instIsTopologicalGroupGf
instMulOneClassSubtypeMemSubgroup_lib
instNormedAddCommGroup𝒮
instNormedSpaceComplex𝒮
instSemilocalFieldLocProd
instStarRing𝔸f
instTopologicalSpaceGf
liftIntegralFn
liftIntegralFn_mul
one_classical
pairWeilFinite
rankTwist
rightRegular
rightRegular_apply_apply
smoothFormRep
smoothFormRep_apply_apply_coe
stdSpace
translateSum
𝒮
𝔸
𝔸f
AutChar.baseChange
AutChar.spaceChar
CMType.toIsCMField
CMType.toNumberField
Data.Column
Data.E
Data.InitIndex
Data.N
Data.Stage
Data.TameChar
Data.X
Data.b
Data.card_X
Data.chainChar
Data.charUnramifiedAt_rankTwist_of_N_mem
Data.columnLevel
Data.diagPointN
Data.f
Data.homX
Data.instFactPrimeN
Data.instNumberFieldE
Data.isLevel_columnLevel
Data.isSplitLevel_piPlaces
Data.lastEntry
Data.liftKernel
Data.liftKernel_ω
Data.logB
Data.m
Data.m_eq_two_mul_varrho_add_two
Data.mem_ramified_of_mem_ramifiedColumns
Data.n
Data.n_mono
Data.nonInducedPlaces
Data.nonInducedRep
Data.norm_detCharAt_diagN_le
Data.pairTranslates
Data.piPlaces
Data.ramifiedColumns
Data.s
Data.spaceChar_rankTwist
Data.κ
Data.ϱ
IsSplitLevel.charDatum
IsSplitLevel.compUpTo_pairs_eq_smul
IsSplitLevel.detCharAt
IsSplitLevel.detCharAt_inclGL
IsSplitLevel.diagN
IsSplitLevel.diagNInv
IsSplitLevel.diagN_eq_sdiff_mul
IsSplitLevel.embedGL
IsSplitLevel.fourierOp
IsSplitLevel.inclGL
IsSplitLevel.lastBasisVector
IsSplitLevel.lastColDatum
IsSplitLevel.lastRowDatum
IsSplitLevel.lastRowDatum_conj_u₀
IsSplitLevel.liftFn
IsSplitLevel.name
IsSplitLevel.natCast_mem
IsSplitLevel.norm_detCharAt_diagN_anti
IsSplitLevel.pairWeilFinite_name
IsSplitLevel.psiN
IsSplitLevel.reduction
IsSplitLevel.reductionGL
IsSplitLevel.translateSum_eq_sum_name
Kernel.lift
Kernel.lift_equivariant
Kernel.ω
PadicPlace.ιₚ
Parameters.E
Parameters.instCMTypeE
Parameters.instFieldE
Parameters.instWeilDataE
SemilocalField.O
SemilocalField.toCommRing
Space.J
Space.embFin
Space.finitePart
Space.hom
Space.projOnFinPart
Space.weightRep
TensorChain.liftInPairs
IsSplitLevel.LiftLaw.mk
```
Les 20 gardés (20 recopiés), avec les constantes citées :

- `Data.Column` — [Data.n]
- `Data.Stage` — [Data.n]
- `Data.card_X` — [Data.n]
- `Data.charUnramifiedAt_rankTwist_of_N_mem` — [Data.N]
- `Data.columnLevel` — [Data.n]
- `Data.diagPointN` — [Data.n, Data.N]
- `Data.homX` — [Data.n]
- `Data.instFactPrimeN` — [Data.N]
- `Data.isLevel_columnLevel` — [Data.n]
- `Data.isSplitLevel_piPlaces` — [Data.N]
- `Data.liftKernel` — [Data.n]
- `Data.liftKernel_ω` — [Data.n]
- `Data.m_eq_two_mul_varrho_add_two` — [Data.m, Data.ϱ]
- `Data.mem_ramified_of_mem_ramifiedColumns` — [Data.n, Data.N]
- `Data.n_mono` — [Data.n]
- `Data.nonInducedRep` — [Data.n, Data.N]
- `Data.norm_detCharAt_diagN_le` — [Data.m, Data.n, Data.N]
- `Data.pairTranslates` — [Data.n]
- `Data.ramifiedColumns` — [Data.n]
- `Data.spaceChar_rankTwist` — [Data.n]

Fiches (sans la source) des 10 premiers gardés :

`Data.Column` (def, `src/New/Columns/ColumnDefs.lean`, lignes 69–71)
```lean
Data.Column {P : Parameters} (D : Data P) :
  Submodule ℂ ↥(SmoothForm (stdSpace D.E (D.X 0)).embFin (Space.weightRep D.κ (D.lastEntry 0) (stdSpace D.E (D.X 0))))
```
commentaire :
```
The space of columns: algebraic forms on X_0 of weight (κ, 0) fixed by the level
`Data.columnLevel` of stage 0. 
```
`Data.Stage` (def, `src/New/Columns/ColumnDefs.lean`, lignes 73–74)
```lean
Data.Stage {P : Parameters} (D : Data P) (j : ℕ) : Submodule ℂ (Gf D.E (D.X j) → WeylIndex (D.X j) D.κ → ℂ)
```
commentaire :
```
The space of smooth algebraic forms on X_j of weight (κ, e_j), with e_j = `Data.lastEntry` j. 
```
`Data.card_X` (thm, `src/New/Columns/ColumnDefs.lean`, lignes 64–64)
```lean
Data.card_X {P : Parameters} (D : Data P) (j : ℕ) : Fintype.card (D.X j) = D.n j
```
commentaire :
```
(aucun)
```
`Data.charUnramifiedAt_rankTwist_of_N_mem` (thm, `src/New/Seesaw/LiftCharacters.lean`, lignes 171–174)
```lean
Data.charUnramifiedAt_rankTwist_of_N_mem.{u_1} {P : Parameters} (D : Data P) (ϑ : D.TameChar) (j : ℕ) (n : Type u_1)
  [Fintype n] (w : FinPlace D.E) (h : ↑D.N ∈ w.asIdeal) :
  CharUnramifiedAt (HeckeChar.finPart (AutChar.baseChange (rankTwist (D.chainChar ϑ j) n))) w
```
commentaire :
```
(aucun)
```
`Data.columnLevel` (def, `src/New/Columns/ColumnDefs.lean`, lignes 40–43)
```lean
Data.columnLevel {P : Parameters} (D : Data P) (j : ℕ) : Subgroup (Gf D.E (D.X j))
```
commentaire :
```
The level of stage j: elements of the principal level π̄₀π̄₁ on X_j whose last row is
congruent to (0, …, 0, 1) modulo π. 
```
`Data.diagPointN` (def, `src/New/Seesaw/LiftCharacters.lean`, lignes 65–67)
```lean
Data.diagPointN {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) :
  Gf D.E (D.InitIndex j ⊕ Unit)
```
commentaire :
```
The finite adelic unitary point on X_j supported on S ∪ S̄, with component diag(1, …, 1, N)
at the w in S dividing π and 1 at the other w in S; S = `Data.nonInducedPlaces` above N. 
```
`Data.homX` (def, `src/New/Exchange/CrudeModularData.lean`, lignes 33–35)
```lean
Data.homX {P : Parameters} {D : Data P} (j : ℕ) : Space D.E (D.X (j + 1) × D.X j) (homSigns 1 1)
```
commentaire :
```
The hermitian space Hom(X_j, X_{j+1}) of the standard definite spaces on the index sets X_j
and X_{j+1}. 
```
`Data.instFactPrimeN` (thm, `src/New/Seesaw/IndexTypes.lean`, lignes 167–167)
```lean
Data.instFactPrimeN {P : Parameters} (D : Data P) : Fact (Nat.Prime D.N)
```
commentaire :
```
(aucun)
```
`Data.isLevel_columnLevel` (thm, `src/New/Columns/ColumnDefs.lean`, lignes 49–50)
```lean
Data.isLevel_columnLevel {P : Parameters} (D : Data P) {j : ℕ} : IsLevel (D.columnLevel j)
```
commentaire :
```
(aucun)
```
`Data.isSplitLevel_piPlaces` (thm, `src/New/Columns/ColumnDefs.lean`, lignes 30–32)
```lean
Data.isSplitLevel_piPlaces {P : Parameters} (D : Data P) : IsSplitLevel D.piPlaces D.N
```
commentaire :
```
(aucun)
```

### 1.4 `gaugeLe_chain`

Ligne 118 de `src/New/Columns/TwistedHeckeType.lean` :
```lean
  118    have b := H.gaugeLe_chain ϑ.1.7.coprime_mul_left (fun j ↦ (D.liftKernel ϑ j).ω (_,
```
**Nom donné : `gaugeLe_chain` ; nom trouvé : `Data.IsGoodDatum.gaugeLe_chain`** — sorte `thm`, module `New.Columns.ChainValuation`, fichier `src/New/Columns/ChainValuation.lean`, lignes 321–335.

`#check` (coupé à 40 lignes) :
```lean
Data.IsGoodDatum.gaugeLe_chain {P : Parameters} {D : Data P} {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] {ϑ : D.Twist}
  {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm)
  (t : (x : ℕ) → Module.End ℂ (SubmoduleElem (Data.homX x).finitePart))
  (ht :
    ∀ (j : ℕ),
      ∀ x ∈ Ψ.support,
        ∀ (a : ↥(D.columnLevel j)),
          ∀ b ∈ D.columnLevel (j + 1),
            ((Data.liftKernel ϑ.toTameChar j).ω (↑a, b)) ((t j) (Data.translateDatum x j)) =
              (t j) (((Data.liftKernel ϑ.toTameChar j).ω (↑a, b)) (Data.translateDatum x j)))
  (d : (x : ℕ) → Gf (P.E D.s) (D.X x)) {r : ℕ → ℝ}
  (h :
    ∀ x ∈ Ψ.support,
      ∀ j < D.m, (t j) (Data.translateDatum x j) ∈ (Data.liftKernel ϑ.toTameChar j).raises (d j) (d (j + 1)) (↑p ^ r j))
  {φ : SubmoduleElem D.Column} (hφ : GaugeLe (d 0) 1 ↑φ) :
  GaugeLe (d D.m) (↑p ^ ∑ j ∈ Finset.range D.m, r j)
    ((Data.chainComb ϑ.toTameChar Ψ (fun x j => (t j) (Data.translateDatum x j)) D.m) ↑φ)
```
Commentaire de documentation :
```
Let Ψ be good, twist primes prime to p, and t_j operators commuting with the levels on the
data. If each modified datum multiplies gauges by at most p^{r_j} from d_j to d_{j+1}, the
modified chain sends columns integral at d_0 to forms of gauge ≤ p^{∑r_j} at d_m. 
```
Source (énoncé et preuve, 15 lignes) :
```lean
  321  /-- Let Ψ be good, twist primes prime to p, and t_j operators commuting with the levels on the
  322  data. If each modified datum multiplies gauges by at most p^{r_j} from d_j to d_{j+1}, the
  323  modified chain sends columns integral at d_0 to forms of gauge ≤ p^{∑r_j} at d_m. -/
  324  lemma IsGoodDatum.gaugeLe_chain (H : IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) (t : ∀ _,
  325    End ℂ _) (ht : ∀ᵉ (j) (x ∈ Ψ.support) (a : D.columnLevel j) (b ∈ D.columnLevel _),
  326    (D.liftKernel ϑ j).ω (a, b) (t j (translateDatum x j)) = t j ((D.liftKernel ϑ j).ω (a,
  327    b) (translateDatum x j))) (d : ∀ _, _) {r : ℕ → ℝ} (h : ∀ᵉ (x ∈ Ψ.support) (j < D.m),
  328    t j (translateDatum x j) ∈ (D.liftKernel ϑ j).raises (d j) (d _) (p ^ r j)) {φ : D.Column} (hφ :
  329    GaugeLe (d 0) 1 φ.1) : GaugeLe (d _) (p ^ ∑ j ∈ .range D.m,
  330    r j) (chainComb ϑ Ψ (fun x j ↦ t j (translateDatum x j)) D.m φ) := (exists_chain_eq_sum
  331    (by simpa +contextual [*] using H.joint_invariant · · <| · ∘ₗ TensorChain.map ..)
  332    (fun j g ↦ weylGauge _ (D.lastEntry j) (g * d j)) (by simp) h hφ · |>.rec fun _ b ↦ b.2 ▸ by
  333      repeat grw [weylGauge_sum_le]; bound; intros
  334      grw [weylGauge_smul, b.1, ← one_nsmul (Ψ _), nsmul_eq_mul, H.integral _ _ hQ] <;>
  335        simp [Real.rpow_nonneg, Real.rpow_sum_of_pos, NeZero.pos, *])
```

`#comparaisons Data.IsGoodDatum.gaugeLe_chain` : **0 applications, 0 retenues** ; déclarations parcourues : 8.

Aucune application des quatre règles : il n'y a rien à recopier.

### 1.5 `chain_at_N`

Ligne 121 du même fichier :
```lean
  121    · have := by simpa [*, smul_comm _ t, ← Ψ.smul_sum] using H.chain_at_N φ
```
**Nom donné : `chain_at_N` ; nom trouvé : `Data.IsGoodDatum.chain_at_N`** — sorte `thm`, module `New.Columns.ChainValuation`, fichier `src/New/Columns/ChainValuation.lean`, lignes 278–278.

`#check` (coupé à 40 lignes) :
```lean
Data.IsGoodDatum.chain_at_N {P : Parameters} {D : Data P} {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ}
  (self : Data.IsGoodDatum ϑ Ψ) (φ : SubmoduleElem (AlgForm (D.X 0) D.κ (D.lastEntry 0))) :
  (Data.chainComb ϑ.toTameChar Ψ Data.translateDatum (2 * (D.ϱ + 1))) φ =
    Ψ.sum fun x x_1 =>
      x_1 •
        (chain₂ (Data.liftKernel ϑ.toTameChar)
            (Data.pairTranslates fun x_2 => ((Data.homX x_2).projOnFinPart ↑D.piPlaces) (Data.translateDatum x x_2))
            (D.ϱ + 1))
          φ
```
Commentaire de documentation :
```
(aucun)
```

### 1.6 Les 25 appuis gardés de `Data.gaugeLe_Bmu_at_N`

`#appuis Data.gaugeLe_Bmu_at_N`, relancé ici : appuis directs écrits à la main 170 ; gardés 25 ; déclarations parcourues 57. Les noms des 25 gardés, tous, avec les constantes citées :

- `Data.Bμ` — [Data.m, Data.n]
- `Data.Column` — [Data.n]
- `Data.Stage` — [Data.n]
- `Data.adeleExtension_map_diagN` — [Data.n, Data.N]
- `Data.atPlaces_conj_mem_mirabolic` — [Data.n, Data.N]
- `Data.chainComb` — [Data.n]
- `Data.chain₂_pairTranslates_eq_smul_chain` — [Data.m, Data.ϱ, Data.n, Data.N]
- `Data.columnLevel` — [Data.n]
- `Data.diagPointN` — [Data.n, Data.N]
- `Data.homX` — [Data.n]
- `Data.instFactPrimeN` — [Data.N]
- `Data.isLevel_columnLevel` — [Data.n]
- `Data.isSplitLevel_nonInducedPlaces` — [Data.N]
- `Data.liftKernel` — [Data.n]
- `Data.liftKernel_ω` — [Data.n]
- `Data.m_eq_two_mul_varrho_add_two` — [Data.m, Data.ϱ]
- `Data.name_lastColDatum_mem_raises` — [Data.m, Data.n, Data.N]
- `Data.nonInducedRep` — [Data.n, Data.N]
- `Data.pairTranslates` — [Data.n]
- `Data.ramifiedColumns` — [Data.n]
- `Data.translateDatum` — [Data.n]
- `Data.GaugeLe.restrictToY_of_diag` — [Data.m, Data.n, Data.N]
- `Data.IsGoodDatum.chain_at_N` — [Data.ϱ, Data.n]
- `Data.IsGoodDatum.gaugeLe_chain` — [Data.m, Data.n]
- `Data.TameChar.coprime` — [Data.N]

Pour réparer la liste tronquée du rapport précédent (voir §7), voici aussi les 170 appuis directs, tous :
```
AlgForm
CMType
Data
FinPlace
G
GInf
GaugeLe
Gf
HeckeChar
IsSchwartzBruhat
IsSplitLevel
LocField
LocProd
PadicPlace
Parameters
ResField
SmoothForm
Space
StdTableau
SubmoduleElem
U
USign
WeilData
WeylIndex
WeylIndexFam
adeleExtension
algFormRep
atPlaces
chain
chain₂
congruenceGL
det_classical
embValRing
evalPlaces
homSigns
instFieldResField
instFintypeStdTableau
instFintypeYT
instGroupGf
instIsTopologicalGroupGf
instMulOneClassSubtypeMemSubgroup_lib
instNormedAddCommGroup𝒮
instNormedSpaceComplex𝒮
instPadicFieldPadicComplex
instSemilocalFieldLocProd
instStarRing𝔸f
instTopologicalSpaceGf
integralFormsAt
levelOf_le_Kf
levelSpace
liftIntegralFn
liftIntegralFn_mul
matToVec
mem_levelSpace
onHom_snd_inv_mulVec
pairWeil
pairWeilFinite
pairWeilFinite_apply_apply_coe
pairWeil_name_of_mem
rankAt
rankTwist
smoothFormRep
stdSpace
vecToMat
weightEmbedding
weylGauge
weylGauge_smul
weylRep
Ô
𝒮
𝔸f
AutChar.spaceChar
CMType.toIsCMField
CMType.toNumberField
Data.Bμ
Data.ChosenPlace
Data.Column
Data.E
Data.InitIndex
Data.IsGoodDatum
Data.N
Data.RowIndex
Data.Stage
Data.Translations
Data.Twist
Data.X
Data.Y
Data.adeleExtension_map_diagN
Data.atPlaces_conj_mem_mirabolic
Data.b
Data.chainChar
Data.chainComb
Data.chain₂_pairTranslates_eq_smul_chain
Data.chosen
Data.chosenLevel
Data.columnLevel
Data.columnsY
Data.diagPointN
Data.f
Data.gProd
Data.homX
Data.instCharZeroE
Data.instFactPrimeN
Data.instFintypeRowIndex
Data.instIsCMFieldE
Data.instNumberFieldE
Data.isLevel_columnLevel
Data.isSplitLevel_nonInducedPlaces
Data.lastEntry
Data.liftKernel
Data.liftKernel_ω
Data.logB
Data.m
Data.m_eq_two_mul_varrho_add_two
Data.n
Data.name_lastColDatum_mem_raises
Data.nonInducedPlaces
Data.nonInducedRep
Data.pairTranslates
Data.piPlaces
Data.ramifiedColumns
Data.s
Data.t
Data.translateDatum
Data.Φ
Data.κ
Data.π
Data.ϱ
FinPlace.q
G.onHom
IsSchwartzBruhat.comp_mulVec
IsSplitLevel.atPlaces_embedGL
IsSplitLevel.detCharAt
IsSplitLevel.diagN
IsSplitLevel.disjoint_star
IsSplitLevel.embedGL
IsSplitLevel.fourierOp
IsSplitLevel.inclGL
IsSplitLevel.isSchwartzBruhat_liftFn
IsSplitLevel.lastBasisVector
IsSplitLevel.lastColDatum
IsSplitLevel.liftFn
IsSplitLevel.mirabolic
IsSplitLevel.name
IsSplitLevel.pairWeilFinite_name
IsSplitLevel.reduction
IsSplitLevel.reductionGL
Kernel.jetMatrix
Kernel.ω
Kernel.ω_ω
PadicPlace.ιₚ
Parameters.E
Parameters.instCMTypeE
Parameters.instFieldE
Parameters.instWeilDataE
SemilocalField.O
SemilocalField.toCommRing
Space.J
Space.embFin
Space.finitePart
Space.hom
Space.name
Space.projOnFinPart
Space.weightRep
Data.GaugeLe.restrictToY_of_diag
Data.IsGoodDatum.chain_at_N
Data.IsGoodDatum.gaugeLe_chain
Data.TameChar.Q
Data.TameChar.coprime
Data.Twist.toTameChar
```
## 3. Étape 2 : les trois cas du défaut cristallin

Les lignes 45, 52, 63, 65 et 71 de `src/New/Selmer/CrystallineBound.lean` :
```lean
   45    have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
   52      refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_sparse_thick (by omega : _ ≤ 9 * G) hv (by
   63    · refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
   65    obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by
   71      grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),
```
### 2.1 et 2.2 Les trois lemmes

#### `scaledCupBounds_sparse_thick`

**Nom donné : `P.scaledCupBounds_sparse_thick` ; nom trouvé : `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick`** — sorte `thm`, module `New.Lift.SparseThickLetters`, fichier `src/New/Lift/SparseThickLetters.lean`, lignes 248–270.

`#check` (coupé à 40 lignes) :
```lean
Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick {p : ℕ} [j : ThePrime p] [Γ : GroupOverGp p]
  {k : Lift.KummerChart Γ} {O : Lift.KummerChart.Coeffs} {S S' : Lift.KummerChart.PairingSide O} (h : S.SidePairing S')
  {T : Lift.KummerChart.Letter → Prop} [DecidablePred T] {ε : Lift.KummerChart.Letter → ℤˣ}
  {β : Lift.KummerChart.Letter → ℕ} {η V W X b J G : ℕ} (hW : V + 4 * η ≤ W)
  (hU :
    ∀ (i : Lift.KummerChart.Letter),
      Lift.IsInJumpWindow η (-ε i) (β i) V (S.U i) ∧ Lift.IsInJumpWindow η (ε i) (β i) V (S'.U i))
  (hδ : k.e * (2 * b) ≤ p ^ (J + 1) * X) (h₈ : 8 * k.e ≤ p ^ (J + 1)) (hη : 1 ≤ η)
  (hβ : β = fun i => if T i then b else G)
  (hε : Lift.KummerChart.IsUnramified ∧ 7 ≤ p ∨ ∀ (i i' : Lift.KummerChart.Letter), ε i = ε i') (hG : G + V ≤ η)
  (hb : 11 * (p ^ J + 1) * W ≤ b)
  (hth :
    ∀ (i : Lift.KummerChart.Letter),
      ∀ s ∈ Finset.Icc 1 J,
        ∀ t ∈ Finset.Icc 1 J,
          T i → T ((Lift.KummerChart.letterFrob ^ s) i) → ¬T ((Lift.KummerChart.letterFrob ^ (s + t)) i))
  (he : 4 * (J + 1 + Lift.KummerChart.differentExp + Nat.log p (2 * b)) * W ≤ X) (c : S.C.Carrier) (c' : S'.C.Carrier) :
  Lift.Pairing.ScaledCupBounds h (10 ^ 4 * (X * (J + 1))) c c'
```
Commentaire de documentation :
```
Sparse thick letters. Paired sides have jump sets in opposite windows [−η, η] ∪ ±[β_i, β_i + V],
β_i = b or G, G + V ≤ η, no three β = b at gaps in [1, J]; signs constant, or unramified with p ≥ 7.
Under size inequalities `Lift.Pairing.ScaledCupBounds` holds with exponent 10⁴X(J + 1).

Rank-free exponents for crystalline classes at large weights. 
```
Source (énoncé et preuve, 23 lignes) :
```lean
  248  /-- Sparse thick letters. Paired sides have jump sets in opposite windows [−η, η] ∪ ±[β_i, β_i + V],
  249  β_i = b or G, G + V ≤ η, no three β = b at gaps in [1, J]; signs constant, or unramified with p ≥ 7.
  250  Under size inequalities `Lift.Pairing.ScaledCupBounds` holds with exponent 10⁴X(J + 1).
  251  
  252  Rank-free exponents for crystalline classes at large weights. -/
  253  lemma SidePairing.scaledCupBounds_sparse_thick (hε : IsUnramified ∧ 7 ≤ p ∨ ∀ i i', ε i = ε i')
  254    (hG : G + V ≤ η) (hb : 11 * (p ^ J + 1) * W ≤ b) (hth : ∀ i, ∀ s ∈ Icc 1 J, ∀ t ∈ Icc 1 J, T i →
  255    T ((k.letterFrob ^ s) i) → ¬T ((k.letterFrob ^ (s + t)) i)) (he : 4 * (J + 1 + k.differentExp +
  256    p.log (2 * b)) * W ≤ X) c c' : h.ScaledCupBounds (10 ^ 4 * (X * (J + 1))) c c' := by
  257    let C i := ∀ t ≥ 1, t ≤ J → ¬T ((k.letterFrob ^ t) i)
  258    replace hth i a (c : ¬C (.stepBack i a)) (t : T (i.stepBack a)) : C (i.stepBack (a + J.succ)) :=
  259      fun n _ hn tn ↦ c (by simp at t; simpa [t, pow_add, add_comm (_ - _), pow_sub _ hn.step] using
  260      (hth _ (J.succ - n) (by simp; lia) · · tn))
  261    apply h.scaledCupBounds_of_cut_windows _ (fun _ ↦ 0) b (2 * W) _ (3 * b / 5) (2 * W) hW hU _ .refl
  262      hδ h₈ hη _ _ _
  263      (by grw [← ·]; grind) _ _ (by_contra fun h ↦ h ⟨J + 1, by grind, fun n _ hn t ↦ h ⟨_, by grind,
  264      hth · (J + 1 - n) (h ⟨_, by simp; lia, ·⟩) (by simpa [pow_sub _ hn.step])⟩⟩) fun i n hl h ↦ ?_
  265    iterate 6 grind [mul_le_mul_left j.out.one_lt W, tsub_mul]
  266    replace hth a ha t := (eq_zero_or_pos a).imp_right fun a₀ ↦ (not_lt.1 fun e ↦ hl (n - a) (by lia)
  267      (by lia) (by simpa [← pow_mul_pow_sub _ ha.le])).eq_of_not_lt (h _ ⟨by lia, ·⟩
  268      (hth i a (h a ⟨a₀, ha⟩) t))
  269    exact (forall_or_exists_not _).elim (⟨0, .inl ·⟩) (.imp (by
  270      grw [sum_range_succ, @Nat.geomSum_lt _ J _ j.out.one_lt] <;> grind))
```

Comparaisons :

`#comparaisons Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` : **0 applications, 0 retenues** ; déclarations parcourues : 27.

Aucune application des quatre règles : il n'y a rien à recopier.

#### `scaledCupBounds_two_sizes`

**Nom donné : `P.scaledCupBounds_two_sizes` ; nom trouvé : `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes`** — sorte `thm`, module `New.Lift.SparseThickLetters`, fichier `src/New/Lift/SparseThickLetters.lean`, lignes 273–286.

`#check` (coupé à 40 lignes) :
```lean
Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes {p : ℕ} [j : ThePrime p] [Γ : GroupOverGp p]
  {k : Lift.KummerChart Γ} {O : Lift.KummerChart.Coeffs} {S S' : Lift.KummerChart.PairingSide O} (h : S.SidePairing S')
  {T : Lift.KummerChart.Letter → Prop} [DecidablePred T] {ε : Lift.KummerChart.Letter → ℤˣ}
  {β : Lift.KummerChart.Letter → ℕ} {η V W b G K : ℕ} (hW : V + 4 * η ≤ W)
  (hU :
    ∀ (i : Lift.KummerChart.Letter),
      Lift.IsInJumpWindow η (-ε i) (β i) V (S.U i) ∧ Lift.IsInJumpWindow η (ε i) (β i) V (S'.U i))
  (hη : 1 ≤ η) (hβ : β = fun i => if T i then b else G) (hk : Lift.KummerChart.IsUnramified) (hp : 7 ≤ p)
  (h₀ : 5 * W ≤ G) (hG : G ≤ b) (hb : b < K * p ^ 2 ∧ 2 * G < K * p ∧ W ≤ K) (c : S.C.Carrier) (c' : S'.C.Carrier) :
  Lift.Pairing.ScaledCupBounds h (10 ^ 4 * (K * (Nat.log p (2 * b) + 1))) c c'
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 14 lignes) :
```lean
  273  lemma SidePairing.scaledCupBounds_two_sizes (hk : IsUnramified) (hp : 7 ≤ p) (h₀ : 5 * W ≤ G) (hG :
  274    G ≤ b) (hb : b < K * p ^ 2 ∧
  275    2 * G < K * p ∧ W ≤ K) c c' : h.ScaledCupBounds (10 ^ 4 * (K * (p.log (2 * b) + 1))) c c' := by
  276    obtain _ := pow_le_pow_left' hp 2, mul_le_mul_right hp (K - 1), mul_le_mul_right hp (b / p),
  277      b.div_mul_le_self p, @b.lt_div_mul_add p, @b.div_lt_of_lt_mul p (K * p)
  278    have z i : k.letterFrob (i.stepBack 2) = i.stepBack 1 ∧ k.letterFrob (i.stepBack 1) =
  279      i := by simp [sq]
  280    let s i := ite (T (k.letterFrob i)) (b / p - 7 * K) 0
  281    apply h.scaledCupBounds_of_cut_windows (fun i ↦
  282      s i < β i) s b K 1 (b / p + 12 * K) (G + W) hW hU .refl .refl <;> clear hU
  283    iterate 10 grind [tsub_mul, pow_one, hk.2]
  284    rintro i (_ | _ | _ | l) _ u <;> use 0 <;> try grind
  285    refine (em _).imp_right fun _ ↦ ⟨hk, ?_⟩; and_intros <;> try grind
  286    simp; nlinarith [(by grind : G + 7 * K ≤ b / p ∧ β i = b)]
```

Comparaisons :

`#comparaisons Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes` : **0 applications, 0 retenues** ; déclarations parcourues : 23.

Aucune application des quatre règles : il n'y a rien à recopier.

#### `few_low_jumps`

**Nom donné : `k.few_low_jumps` ; nom trouvé : `Lift.KummerChart.few_low_jumps`** — sorte `thm`, module `New.Lift.ExponentTheorems`, fichier `src/New/Lift/ExponentTheorems.lean`, lignes 61–99.

`#check` (coupé à 40 lignes) :
```lean
Lift.KummerChart.few_low_jumps {p : ℕ} [l : ThePrime p] [Γ : GroupOverGp p] {O : Type} [CommRing O]
  [PadicIntegerRing O p] [TopologicalSpace GroupOverGp.G] {L : Lift.GalLattice O GroupOverGp.G}
  {U U' : (O →ₐ[ℤ_[p]] ℂ_[p]) → Finset ℤ} (k : Lift.KummerChart Γ) (ζ : Lift.KummerChart.LetterRoot O)
  (ho : Topology.IsOpenEmbedding ⇑toGp) (hk : Lift.KummerChart.IsUnramified) (hp : 5 ≤ p) {a η W : ℕ}
  {b : Lift.KummerChart.Letter → ℕ} {ε : Lift.KummerChart.Letter → ℤˣ}
  (ha : ∀ (n : Lift.KummerChart.Letter), b n + W + η ≤ (p - 3) * a) (hη : 1 ≤ η)
  (hb : ∀ (n : Lift.KummerChart.Letter), 6 * (a + η + W) < b n)
  (hs : ∀ (n : Lift.KummerChart.Letter), Lift.NoMultipleNear p (6 * (a + η + W)) ↑(b n)) (hL : InClass ⊤ ⊥ U' L)
  (hV :
    ∀ (i : Lift.KummerChart.Letter),
      Lift.IsInJumpWindow η (-ε i) (b i) W (k.letterJumps ζ U i) ∧
        Lift.IsInJumpWindow η (ε i) (b i) W (k.letterJumps ζ U' i)) :
  (((∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]) (u : ℤ), u ∈ U g ∨ u ∈ U' g → u ∉ Finset.Ico (-↑a) 0) ∨
        ∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), U' g ⊆ Finset.Icc (-↑η) 0) →
      crysCocycles L.ρ ≤ Lift.cupOrthogonal (InClass ⊤ ⊥ U) L) ∧
    ∀ (m : ℕ),
      (∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), ∑ u ∈ Finset.Icc (-↑η) ↑η, jump L.ρ g u ≤ m) →
        relLength (crysCocycles L.ρ) (Lift.cupOrthogonal (InClass ⊤ ⊥ U) L) ≤
          ↑(11 * (↑k.f * (m * (a + 1) + Module.finrank O L.Carrier * (W + 1)))) * Module.length O (O ⧸ Ideal.span {↑p})
```
Commentaire de documentation :
```
Unramified chart, p ≥ 5, L crystalline, U and U' in opposite windows, size and gap conditions.
Z_f(L) is orthogonal to crystalline lattices with jumps in U if neither U nor U' meets
[−a, 0), or U' lies in [−η, 0]; with ≤ m jumps in [−η, η], the defect has length ≤
11f(m(a+1) + (W+1) rk
L)·len(O/p). Orthogonal: in `Lift.cupOrthogonal`; defect: Z_f(L) modulo that part; U' holds the
jumps of L; p^f − 1 is the number of letters.

Length bound for crystalline classes with few low weights. 
```
Source (énoncé et preuve, 39 lignes) :
```lean
   61  /-- Unramified chart, p ≥ 5, L crystalline, U and U' in opposite windows, size and gap conditions.
   62  Z_f(L) is orthogonal to crystalline lattices with jumps in U if neither U nor U' meets
   63  [−a, 0), or U' lies in [−η, 0]; with ≤ m jumps in [−η, η], the defect has length ≤
   64  11f(m(a+1) + (W+1) rk
   65  L)·len(O/p). Orthogonal: in `Lift.cupOrthogonal`; defect: Z_f(L) modulo that part; U' holds the
   66  jumps of L; p^f − 1 is the number of letters.
   67  
   68  Length bound for crystalline classes with few low weights. -/
   69  lemma KummerChart.few_low_jumps (hk : IsUnramified) (hp : 5 ≤ p) {a η W} {b : _ → ℕ} {ε : _ →
   70    _} (ha : ∀ n, b n + W + η ≤ (p - 3) * a) (hη : 1 ≤ η) (hb : ∀ n, 6 * (a + η + W) < b n) (hs : ∀ n,
   71    NoMultipleNear p (6 * (a + η + W)) (b n)) (hL : InClass ⊤ ⊥ U' L) (hV : ∀ i, IsInJumpWindow η
   72    (-ε i) (b i) W (k.letterJumps ζ U i) ∧ IsInJumpWindow η (ε i) (b i) W (k.letterJumps ζ U' i)) :
   73    ((∀ g u, u ∈ U g ∨ u ∈ U' g → u ∉ Ico (-↑a) 0) ∨ (∀ g, U' g ⊆ Icc (-η) 0) → crysCocycles L.ρ ≤
   74    cupOrthogonal (InClass ⊤ ⊥ U) L) ∧ ∀ m, (∀ g, ∑ u ∈ Icc (-↑η) ↑η, jump L.ρ g u ≤ m) →
   75    relLength (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L) ≤
   76    ↑(11 * (k.f * (m * (a + 1) + finrank O L * (W + 1)))) * length O (O ⧸ Ideal.span {(p : O)}) := by
   77    obtain M := k.mem_cupOrthogonal_of_scaledCupBounds ζ ho le_top le_rfl hL 0
   78    refine ⟨fun h₀ x m ↦ ?_, fun m hm ↦ (ENat.mul_le_mul_right_iff length_pos.ne' length_ne_top).1
   79      ((length_restrictScalars ℤ_[p] ..).ge.trans ?_)⟩
   80    · simpa using M ⟨x, m⟩ fun _ _ Q
   81        _ ↦ by apply Q.scaledCupBounds_of_killsCokernel (κ := 0) _ hs hV <;> (try intro <;>
   82        and_intros <;> apply PairingSide.killsCokernel_of_isUnramified) <;> simp [*,
   83        hk.2] <;> clear * - h₀ ha hb hV <;> grind [letterJumps]
   84    rw [mul_assoc, ← length_restrictScalars, ← map_natCast (algebraMap ℤ_[p] O),
   85      ← Set.image_singleton, ← Ideal.map_span, ← PadicInt.maximalIdeal_eq_span_p,
   86      length_eq_of_surjective residue_surjective (R := _ ⧸ _) (M := O ⧸ _),
   87      @length_eq_finrank _ _ (Ideal.Quotient.divisionRing _), finrank_quotient_map]
   88    refine ((k.universalSide ζ le_top hL).exists_scaledCupBounds_few_low_jumps hk hp ha hb hs
   89      (hV · |>.2) (by intro; grw [← mul_sum, sum_comm, hm]) (by intro; grw [← mul_sum, sum_comm,
   90      sum_le_sum fun g _ ↦ (hL.isPotCrys.exists_hasJumps g).rec fun J ⟨a, e⟩ ↦ funext e ▸ a ▸
   91      (sum_le_sum_of_ne_zero (by simp)).trans_eq J.toFinset_sum_count_eq]) hη).rec fun V H ↦
   92      ((relLength_mono le_rfl (T := ((cupOrthogonal ..).submoduleOf _).restrictScalars _) fun x y ↦ by
   93      simpa using! M x fun _ _ a _ ↦ H.2 _ a _ (hV · |>.1) _ y).trans (H.1.trans (mod_cast
   94      ?_))).trans_eq'
   95      (by rw [relLength_eq_length_map_mkQ, Submodule.map_top, Submodule.range_mkQ, length_top]; rfl)
   96    simp [← mul_sum, ← sum_mul]
   97    grw [← card_biUnion fun _ _ _ _ h ↦ disjoint_filter.2 fun _ _ a ↦ by simpa [a]
   98      using! (((isUnit_teichmuller_sub (Units.ext.mt h)).map (algebraMap ..)).map theta).ne_zero,
   99      card_le_univ, card_algHom_eq_finrank]; lia
```

Comparaisons :

`#comparaisons Lift.KummerChart.few_low_jumps` : **0 applications, 0 retenues** ; déclarations parcourues : 57.

Aucune application des quatre règles : il n'y a rien à recopier.

### 2.3 Deux fiches sans source

Ligne 41 de `src/New/Selmer/OnePlaceDefect.lean` :
```lean
   41      refine normLength_defect_le hD.isPotCrys ?_ (tame_types_exponent (Γ :=
```
**Nom donné : `normLength_defect_le` ; nom trouvé : `normLength_defect_le`** — sorte `thm`, module `New.Selmer.CrystallineRank`, fichier `src/New/Selmer/CrystallineRank.lean`, lignes 44–56.

`#check` (coupé à 40 lignes) :
```lean
normLength_defect_le {ℓ : ℕ} [ThePrime ℓ] {O : CoeffRing ℓ} {Γ : Type} [Group Γ] [𝒥 : OverGp Γ ℓ]
  {L : Lift.GalLattice (↥↑O) Γ} {k : ℕ} (hT : IsPotCrys L.ρ) {S : Submodule (↥↑O) (Γ → L.Carrier)} {y : NNReal}
  (hk : ↑(Module.finrank (↥↑O) L.Carrier) * (2 * ↑k) ≤ y) (h : ∀ c ∈ crysCocycles L.ρ, ↑ℓ ^ k • c ∈ S) :
  CoeffRing.normLength (relLength (crysCocycles L.ρ) S) ≤ ↑toGp.range.index * ↑y
```
Commentaire de documentation :
```
Let L be potentially crystalline, ℓ^k Z_f(L) ⊆ S for a submodule S, and 2k·rank L ≤ y. Then
Z_f(L) modulo Z_f(L) ∩ S has normalised length at most y times the index of j(Γ) in the
absolute Galois group of ℚ_ℓ. 
```

**Nom donné : `tame_types_exponent` ; nom trouvé : `Lift.tame_types_exponent`** — sorte `thm`, module `New.Lift.ExponentTheorems`, fichier `src/New/Lift/ExponentTheorems.lean`, lignes 101–139.

`#check` (coupé à 40 lignes) :
```lean
Lift.tame_types_exponent {p : ℕ} [l : ThePrime p] [Γ : GroupOverGp p] {O : Type} [CommRing O] {r N : ℕ}
  [PadicIntegerRing O p] [TopologicalSpace GroupOverGp.G] {L : Lift.GalLattice O GroupOverGp.G}
  {U U' : (O →ₐ[ℤ_[p]] ℂ_[p]) → Finset ℤ} (ho : Topology.IsOpenEmbedding ⇑toGp) (hj : Function.Surjective ⇑toGp)
  {F : Filter GroupOverGp.G} {K : GroupOverGp.G → Polynomial O → Prop} (hL : InClass F (fun x => K x⁻¹) U' L)
  (hK : ∀ (s : GroupOverGp.G), IsWeilPair (toGp s) 0 → Lift.IsTameType p r N (K s)) {η W b : ℕ} {ε : ℤˣ}
  (hU : ∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), Lift.IsInJumpWindow η (-ε) b W (U g) ∧ Lift.IsInJumpWindow η ε b W (U' g))
  (hp : b + 6 * (W + η) + r ^ 2 * (N + 1) ^ 2 + 2 < p) (a : GroupOverGp.G → L.Carrier) :
  a ∈ crysCocycles L.ρ → ↑p ^ (3 * (r ^ 2 * (N + 1) ^ 2) + 150 * (η + W + 1)) • a ∈ Lift.cupOrthogonal (InClass F K U) L
```
Commentaire de documentation :
```
Tame types. Let j be a homeomorphism onto G_p, K tame on inertia (`Lift.IsTameType`),
κ = r²(N+1)², b + 6(W+η) + κ + 2 < p. For L of class (F, K(s⁻¹)) with jump sets in [−η, η] ∪ ε[b,
b+W], p^{3κ+150(η+W+1)} Z_f(L) is orthogonal to the class (F, K) with jump sets in the opposite
window.

Tame types: exponent independent of the ramification index. 
```

### 2.4 L'énoncé de `few_low_jumps` en entier

`#check Lift.KummerChart.few_low_jumps`, sans coupe (19 lignes) :
```lean
Lift.KummerChart.few_low_jumps {p : ℕ} [l : ThePrime p] [Γ : GroupOverGp p] {O : Type} [CommRing O]
  [PadicIntegerRing O p] [TopologicalSpace GroupOverGp.G] {L : Lift.GalLattice O GroupOverGp.G}
  {U U' : (O →ₐ[ℤ_[p]] ℂ_[p]) → Finset ℤ} (k : Lift.KummerChart Γ) (ζ : Lift.KummerChart.LetterRoot O)
  (ho : Topology.IsOpenEmbedding ⇑toGp) (hk : Lift.KummerChart.IsUnramified) (hp : 5 ≤ p) {a η W : ℕ}
  {b : Lift.KummerChart.Letter → ℕ} {ε : Lift.KummerChart.Letter → ℤˣ}
  (ha : ∀ (n : Lift.KummerChart.Letter), b n + W + η ≤ (p - 3) * a) (hη : 1 ≤ η)
  (hb : ∀ (n : Lift.KummerChart.Letter), 6 * (a + η + W) < b n)
  (hs : ∀ (n : Lift.KummerChart.Letter), Lift.NoMultipleNear p (6 * (a + η + W)) ↑(b n)) (hL : InClass ⊤ ⊥ U' L)
  (hV :
    ∀ (i : Lift.KummerChart.Letter),
      Lift.IsInJumpWindow η (-ε i) (b i) W (k.letterJumps ζ U i) ∧
        Lift.IsInJumpWindow η (ε i) (b i) W (k.letterJumps ζ U' i)) :
  (((∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]) (u : ℤ), u ∈ U g ∨ u ∈ U' g → u ∉ Finset.Ico (-↑a) 0) ∨
        ∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), U' g ⊆ Finset.Icc (-↑η) 0) →
      crysCocycles L.ρ ≤ Lift.cupOrthogonal (InClass ⊤ ⊥ U) L) ∧
    ∀ (m : ℕ),
      (∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), ∑ u ∈ Finset.Icc (-↑η) ↑η, jump L.ρ g u ≤ m) →
        relLength (crysCocycles L.ρ) (Lift.cupOrthogonal (InClass ⊤ ⊥ U) L) ≤
          ↑(11 * (↑k.f * (m * (a + 1) + Module.finrank O L.Carrier * (W + 1)))) * Module.length O (O ⧸ Ideal.span {↑p})
```
La ligne 71 de la preuve de `crystalline_defect_le` et les lignes qui l'entourent (65–74) :
```lean
   65    obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by
   66      intro; grw [ite_le_sup, mul_left_comm, tsub_mul]; omega) (by omega) (by
   67      intro; split <;> omega) (fun _ y A d ↦ by_contra fun o ↦ Z (N (by
   68      obtain _ := Int.natAbs_le_of_dvd_ne_zero d o, (by nlinarith only [Λ, Z, hb] : 9 * G ≤ ℓ)
   69      grw [← dvd_prod_of_mem (a := y.natAbs), ← Int.natCast_dvd.1 d] <;> simp at A ⊢; omega))) hL hv
   70    exact if n : h / 5 ≤ v ∧ _ then by
   71      grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),
   72        ← (M bot_le).succ_le, @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀]
   73      simp [hu.1.2]; norm_cast; ring; omega
   74    else by simp [relLength_eq_zero.2 (F (by clear * - n c; grind))]
```
## 4. Étape 3 : six briques de Stepanov, et l'énoncé du but

`<volume>/appoint/pieces/Stepanov.lean`, lu par `lake env lean`, volume en lecture seule, sans rien reconstruire. `import Mathlib` a marché tel quel : le module `Mathlib` est dans le cache de construction du dépôt.

**Essai 1** : le fichier proposé, tel quel. Sortie de Lean (`<volume>/journaux/cinqpieces_stepanov_essai1.log`) :
```
<volume>/appoint/pieces/Stepanov.lean:11:66: error: Application type mismatch: The argument
  ha
has type
  a ≠ 0
of sort `Prop` but is expected to have type
  ℕ
of sort `Type` in the application
  @ZMod.euler_criterion ha
BorneDeStepanov : Prop
'Dossier.pas_un' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Dossier.pas_trois_puissances' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_trois_regle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_quatre_fermat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_quatre_multiplicite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_sept_compte' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.gain_de_stepanov' depends on axioms: [propext, Classical.choice, Quot.sound]
code 1

real	0m5,638s
user	0m0,041s
sys	0m0,036s
```
Une seule erreur, dans `pas_un`. Dans la version de Mathlib du dépôt, `ZMod.euler_criterion` prend `p` comme argument explicite :
(fichier `Mathlib/NumberTheory/LegendreSymbol/Basic.lean` de Mathlib)
```lean
   47  variable (p : ℕ) [Fact p.Prime]
…
   62  theorem euler_criterion {a : ZMod p} (ha : a ≠ 0) : IsSquare (a : ZMod p) ↔ a ^ (p / 2) = 1 := by
```
**Essai 2** : la seule ligne changée est la ligne 11 (`diff` entre les deux essais) :
```
<   ⟨ZMod.pow_div_two_eq_neg_one_or_one p ha, (ZMod.euler_criterion ha).symm⟩
---
>   ⟨ZMod.pow_div_two_eq_neg_one_or_one p ha, (ZMod.euler_criterion p ha).symm⟩
```
Sortie de Lean, en entier (`<volume>/journaux/cinqpieces_stepanov_essai2.log`) :
```
BorneDeStepanov : Prop
'Dossier.pas_un' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_trois_puissances' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_trois_regle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_quatre_fermat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_quatre_multiplicite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.pas_sept_compte' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.gain_de_stepanov' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0

real	0m5,237s
user	0m0,037s
sys	0m0,040s
```
Ni erreur ni avertissement. Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide` (`grep` : aucune ligne). Chacun des sept `#print axioms` donne `propext`, `Classical.choice` et `Quot.sound`, sans `sorryAx`.

Texte final du fichier :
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
#print axioms pas_un
#print axioms pas_trois_puissances
#print axioms pas_trois_regle
#print axioms pas_quatre_fermat
#print axioms pas_quatre_multiplicite
#print axioms pas_sept_compte
#print axioms gain_de_stepanov

end Dossier
```
| énoncé | verdict | ce qui a changé |
|-|-|-|
| `pas_un` | accepté, preuve changée | `p` ajouté comme argument explicite de `ZMod.euler_criterion` (essai 2) ; énoncé inchangé |
| `pas_trois_puissances` | accepté | rien |
| `pas_trois_regle` | accepté | rien |
| `pas_quatre_fermat` | accepté | rien |
| `pas_quatre_multiplicite` | accepté | rien |
| `pas_sept_compte` | accepté | rien |
| `gain_de_stepanov` | accepté | rien |
| `BorneDeStepanov` | phrase bien formée | rien (`#check @BorneDeStepanov` affiche `BorneDeStepanov : Prop`) |

## 5. Étape 4 : pour finir

Dossier vérifié (`<volume>/journaux/cinqpieces_etape4.log`, volume entier en lecture seule) :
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

real	0m5,739s
user	0m0,041s
sys	0m0,038s
```
Copie, hors du conteneur, sans rien changer (`sortie_etape4.txt`) :
```
taille (du -sb) : 15078128659 octets ; du -sh : 15G
diff -rq des deux src :
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
La liste est celle attendue : seul `New/Data/Magnitudes.lean` diffère. La taille est la même que les fois précédentes, à l'octet près (15 078 128 659 octets).

## 6. Programmes et fichiers d'appoint

- `<volume>/appoint/pieces/Cinq.lean` : le préambule de `Enonces.lean`, sans changement, puis les appels des étapes 1 et 2 et un `#check` entier. Journal `cinqpieces_lean.log`.
- `<volume>/appoint/pieces/Stepanov.lean` : étape 3. Journaux `cinqpieces_stepanov_essai1.log` et `cinqpieces_stepanov_essai2.log`.
- Hors du conteneur, dans `<travail>/` :
  - `chercher_noms.py`, repris tel quel ;
  - `Stepanov_essai1.lean` et `Stepanov_essai2.lean`, les copies des deux essais ;
  - `ecrire_rapport.py`, qui assemble ce rapport.
- Lanceur : `verifie_ro.sh`, celui des fois précédentes.

## 7. Ce qui n'a pas été fait, écarts, surprises

- **Ce qui n'a pas été fait.** Rien n'a été sauté : les étapes 1 à 4 ont toutes été faites. L'étape 3 a pris environ cinq minutes, sous le plafond de trente.
- **Correction d'un défaut du rapport précédent (règle 11).** Le programme qui assemblait `les_deux_enonces.md` lisait la liste des appuis directs avec une expression régulière qui s'arrêtait à la fin de la première ligne. Or Lean écrit cette liste sur plusieurs lignes, si bien que seul le premier nom était recopié. Ici, la lecture va jusqu'au crochet fermant, et chaque liste est recopiée en entier.
- **Surprise : aucune comparaison.** `#comparaisons` donne **0 application** pour chacune des cinq déclarations parcourues ici : `Data.chain₂_pairTranslates_eq_smul_chain`, `Data.IsGoodDatum.gaugeLe_chain`, et les trois lemmes des trois cas.
- **Écart : noms dans un autre espace de noms.** Six des noms donnés n'existent que sous un nom plus long, avec un seul candidat chacun : `gaugeLe_chain`, `chain_at_N`, `scaledCupBounds_sparse_thick`, `scaledCupBounds_two_sizes`, `few_low_jumps` et `tame_types_exponent`. Les correspondances sont au §1.
- **Écart : fichiers d'appoint.** Le dossier `<volume>/appoint/pieces/` existait déjà : il contient les fichiers `Pieces.lean`, `Pieces2.lean` et `Comptes.lean` d'une tâche antérieure. Ils n'ont pas été touchés. Les nouveaux fichiers s'appellent `Cinq.lean` et `Stepanov.lean`.
- **Étape 3, essai 1 : erreur et `sorryAx`.** `pas_un` a été refusé, parce que `ZMod.euler_criterion` prend `p` comme argument explicite. Dans la sortie de cet essai, Lean a remplacé la preuve fautive par `sorryAx`, ce qui la fait apparaître dans les axiomes de `pas_un`. Cet essai n'est pas retenu.
- **Étape 3, essai 2.** L'essai 2 ajoute `p` à cet appel, sans autre changement. Le sens de l'énoncé n'a pas changé. Les six autres énoncés et la phrase passaient déjà à l'essai 1, sans changement.
- **Fichier de consignes.** Le texte de `lire_les_deux_enonces_pour_claude_code.md` publié dans la v42 n'est pas identique à celui que j'avais suivi : il porte un encadré « Mise à jour du 20 décembre 2026 » ajouté en tête. C'est sans effet ici.

Ce rapport recopie des énoncés et des preuves de la démonstration, et les réponses de Lean à sept énoncés sur des polynômes et à la phrase d'un théorème. Il ne dit pas pourquoi le ½ est le bon exposant, et il ne démontre rien sur ζ.
