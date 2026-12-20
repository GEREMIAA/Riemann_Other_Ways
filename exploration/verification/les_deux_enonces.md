# Deux énoncés : la valuation au niveau N, et le défaut cristallin

Rapport écrit le 20 décembre 2026 en suivant `lire_les_deux_enonces_pour_claude_code.md`. Tout s'est fait dans le dossier vérifié, en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/enonces_etape0.log`) :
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

real	1m44,579s
user	0m0,082s
sys	0m0,090s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici en dépendent.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap. Aucun des trois réglages de l'étape 4 de la vérification n'est appliqué.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`).
- **Lectures Lean.** Toutes se font par `lake env lean <fichier d'appoint>`, sans rien reconstruire. Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/enonces/`. Dans les messages de Lean, le point de montage du volume est lui aussi écrit `<volume>/`.
- **Hors du conteneur**, en lecture seule : la recherche des noms et les citeurs dans `graphe.tsv`, la lecture des sources pour les extraits, le `grep` de l'étape 3.2, et la taille et le `diff -rq` de la copie. Les programmes sont au §7.
- **Durées.**
  - étape 0 : 1 min 45 s ;
  - `Enonces.lean`, qui contient toutes les commandes des étapes 1 à 3 : 12 s, du premier coup ;
  - étape 4 : un seul essai de 6 s, bien sous le plafond de quinze minutes ;
  - étape 5 : 5 s.

**Les commandes.** Le préambule de `Arrondi.lean` (`#fiche`, `#appuis`, `#enonce`, `#valeur`) et la commande `#comparaisons` sont recopiés sans changement, au §7 de `le_second_arrondi.md`.

- **Retenue.** Une application est retenue si l'un de ses trois indicateurs vaut oui :
  1. une instance cite directement l'instance de m ;
  2. F ou G cite `Data.m` ;
  3. F ou G cite `Data.ϱ`.
- **Ajout.** Pour l'étape 2.6 seulement, j'ai ajouté la commande `#appuisLog`, dont le texte est au §7.
- **Fiches.** Le `#check` est coupé à quarante lignes. Viennent ensuite le commentaire, puis la source en entier jusqu'à cent cinquante lignes.
- **Citeurs.** Ce sont les déclarations écrites à la main qui citent directement le nom, d'après `graphe.tsv` (`citeurs.py`).
- **Appuis gardés.** Un appui est gardé si son énoncé cite directement l'une des huit constantes `Data.m`, `Data.ϱ`, `Data.n`, `Data.LiftIndex`, `Data.B₀`, `Data.N`, `Data.allowedLoss`, `Data.loss`.

**Noms** (`chercher_noms.py`, `sortie_noms.txt`). Tous les noms donnés ont été trouvés tels quels, avec un seul candidat écrit à la main pour le même nom complet :

- nom donné `Data.gaugeLe_Bmu_at_N` / nom trouvé `Data.gaugeLe_Bmu_at_N` (thm, `New.Columns.TwistedHeckeType`)
- nom donné `Data.exists_indexDvd_Bmu_divisible` / nom trouvé `Data.exists_indexDvd_Bmu_divisible` (thm, `New.Columns.LocalStatement`)
- nom donné `GaugeLe` / nom trouvé `GaugeLe` (def, `Lib.Adelic.CuspForms.ClassReps`)
- nom donné `crystalline_defect_le` / nom trouvé `crystalline_defect_le` (thm, `New.Selmer.CrystallineBound`)
- nom donné `block_defect_le_at_place` / nom trouvé `block_defect_le_at_place` (thm, `New.Selmer.OnePlaceDefect`)
- nom donné `IsRowType.card_low_le` / nom trouvé `IsRowType.card_low_le` (thm, `New.Selmer.DeterminantBound`)
- nom donné `IsRowType.mk` / nom trouvé `IsRowType.mk` (ctor, `New.Selmer.DeterminantBound`)
- nom donné `IsRow.mk` / nom trouvé `IsRow.mk` (ctor, `New.Selmer.AptTupleDefs`)
- nom donné `IsRow.toIsRowType` / nom trouvé `IsRow.toIsRowType` (thm, `New.Selmer.AptTupleDefs`)

Pour `IsRowType.mk` et `IsRow.mk`, la recherche par dernier composant (`mk`) donne 251 candidats écrits à la main, tous des constructeurs d'autres structures. Le nom exact existe et c'est lui qui est retenu. Les autres ne sont pas recopiés : la règle 6 vise un nom qui manque ou a changé d'espace de noms, ce qui n'est pas le cas ici. La liste des quarante premiers est dans `sortie_noms.txt`.

## 2. Étape 1 : la valuation au niveau N

### 1.1 Fiche

**Nom donné : `Data.gaugeLe_Bmu_at_N` ; nom trouvé : `Data.gaugeLe_Bmu_at_N`** — sorte `thm`, module `New.Columns.TwistedHeckeType`, fichier `src/New/Columns/TwistedHeckeType.lean`, lignes 110–135.

`#check` (coupé à 40 lignes) :
```lean
Data.gaugeLe_Bmu_at_N {P : Parameters} (D : Data P) [PadicPlace D.N] (l : IsSplitLevel D.nonInducedPlaces D.N := ⋯)
  {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) {φ : SubmoduleElem D.Column}
  (r : φ ∈ D.ramifiedColumns)
  (hφ : (IsSplitLevel.fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) ↑φ ∈ integralFormsAt D.Column (D.diagPointN 0)) :
  GaugeLe 1 (↑D.N ^ (3 * ↑D.m * ↑D.f * D.b)) ((Data.Bμ ϑ.toTameChar Ψ) φ)
```
Commentaire de documentation :
```
For ι : ℂ → ℂ_N, Ψ good for ϑ, and a ramified column φ with F^{ϱ+1}φ a column integral at
`Data.diagPointN` (F = `IsSplitLevel.fourierOp` of `Data.nonInducedRep`), B_μφ has ι-gauge at most
N^{3mfb} everywhere. 
```
Source (énoncé et preuve, 26 lignes) :
```lean
  110  /-- For ι : ℂ → ℂ_N, Ψ good for ϑ, and a ramified column φ with F^{ϱ+1}φ a column integral at
  111  `Data.diagPointN` (F = `IsSplitLevel.fourierOp` of `Data.nonInducedRep`), B_μφ has ι-gauge at most
  112  N^{3mfb} everywhere. -/
  113  lemma Data.gaugeLe_Bmu_at_N {P} (D : Data P) [PadicPlace D.N] (l := D.isSplitLevel_nonInducedPlaces)
  114    {ϑ Ψ} (H : IsGoodDatum ϑ Ψ) {φ} (r : φ ∈ D.ramifiedColumns) (hφ : (fourierOp (D.nonInducedRep 0) ^
  115    (D.ϱ + 1)) φ ∈ integralFormsAt D.Column (D.diagPointN 0)) : GaugeLe 1 (D.N ^ (3 * D.m
  116    * D.f * D.b)) (Bμ ϑ Ψ φ) := (D.chain₂_pairTranslates_eq_smul_chain ϑ).rec fun t h ↦
  117    GaugeLe.restrictToY_of_diag D (D.adeleExtension_map_diagN _ _) fun g ↦ by
  118    have b := H.gaugeLe_chain ϑ.1.7.coprime_mul_left (fun j ↦ (D.liftKernel ϑ j).ω (_,
  119      _) ∘ₗ l.name (lastColDatum lastBasisVector)) (fun j x _ a b hb ↦ ?_) _ (φ := ⟨_, hφ.1⟩)
  120      (fun x _ _ h _ _ _ ↦ by simpa [Kernel.ω_ω] using name_lastColDatum_mem_raises _ _ x h ..) hφ.2 g
  121    · have := by simpa [*, smul_comm _ t, ← Ψ.smul_sum] using H.chain_at_N φ
  122      simp [weylGauge_smul, @id (_ = 2 * (_ + 1)) D.m_eq_two_mul_varrho_add_two ▸ this] at *
  123      grw [b, h.1]; simp [← rpow_add, NeZero.pos]; grind
  124    obtain ⟨⟨A, r, e⟩, B, s, f⟩ := D.atPlaces_conj_mem_mirabolic a,
  125      D.atPlaces_conj_mem_mirabolic ⟨b, hb⟩⁻¹; ext1
  126    simp [liftKernel_ω, lastColDatum,
  127      pairWeilFinite_name, -coe_units_inv]; congr 1; dsimp [IsSplitLevel.name, comp_def]
  128    rw [← atPlaces_embedGL (diagN ..), ← atPlaces_embedGL (diagN (InitIndex _ j) _),
  129      pairWeil_name_of_mem disjoint_star (hΨ := by
  130      simpa only [onHom_snd_inv_mulVec, vecToMat_matToVec, Matrix.map_mul, comp_def] using!
  131        (l.isSchwartzBruhat_liftFn _).comp_mulVec
  132        (G.onHom (s := 1) (s' := 1) ((1, _), 1, _)).2⁻¹.1) (levelOf_le_Kf a.2.1) (levelOf_le_Kf hb.1)]
  133    congr! 3; convert liftIntegralFn_mul l.reduction _ A B using 2 <;> simp [*, Matrix.mul_assoc,
  134      mul_apply_eq_vecMul, vecMul_transpose, -val_map_apply, show _ᵀ _ = _ from (mulVec_single_one ..
  135      ).symm.trans r, (mulVec_injective_of_isUnit (Units.isUnit _)).eq_iff' s] <;> norm_cast
```

### 1.2 Comparaisons

`#comparaisons Data.gaugeLe_Bmu_at_N` : **0 applications, 0 retenues** ; déclarations parcourues : 57.

### 1.3 Appuis gardés

`#appuis Data.gaugeLe_Bmu_at_N` : appuis directs écrits à la main 170 ; gardés 25 ; déclarations parcourues 57. Gardé : l'énoncé cite directement l'une des huit constantes.

Liste des appuis directs écrits à la main :
```
[AlgForm,
```
Fiches (sans la source) des 10 premiers gardés, sur 25 :

`Data.Bμ` (def, `src/New/Exchange/CrudeModularData.lean`, lignes 60–62) — cite : [Data.m, Data.n]
```lean
Data.Bμ {P : Parameters} {D : Data P} (ϑ : D.TameChar) (Ψ : Data.Translations →₀ ℂ) :
  ↥D.Column →ₗ[ℂ] ↥(AlgForm (D.Y D.m) D.columnsY (D.lastEntry D.m))
```
commentaire :
```
The map B_μ from columns to algebraic forms on Y_m: the combination ∑_x Ψ(x)·(chain of m
lifts with the data of x), followed by the restriction `Data.restrictToY`. 
```
`Data.Column` (def, `src/New/Columns/ColumnDefs.lean`, lignes 69–71) — cite : [Data.n]
```lean
Data.Column {P : Parameters} (D : Data P) :
  Submodule ℂ ↥(SmoothForm (stdSpace D.E (D.X 0)).embFin (Space.weightRep D.κ (D.lastEntry 0) (stdSpace D.E (D.X 0))))
```
commentaire :
```
The space of columns: algebraic forms on X_0 of weight (κ, 0) fixed by the level
`Data.columnLevel` of stage 0. 
```
`Data.Stage` (def, `src/New/Columns/ColumnDefs.lean`, lignes 73–74) — cite : [Data.n]
```lean
Data.Stage {P : Parameters} (D : Data P) (j : ℕ) : Submodule ℂ (Gf D.E (D.X j) → WeylIndex (D.X j) D.κ → ℂ)
```
commentaire :
```
The space of smooth algebraic forms on X_j of weight (κ, e_j), with e_j = `Data.lastEntry` j. 
```
`Data.adeleExtension_map_diagN` (thm, `src/New/Seesaw/LiftCharacters.lean`, lignes 78–82) — cite : [Data.n, Data.N]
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
`Data.atPlaces_conj_mem_mirabolic` (thm, `src/New/Seesaw/LiftCharacters.lean`, lignes 97–101) — cite : [Data.n, Data.N]
```lean
Data.atPlaces_conj_mem_mirabolic {P : Parameters} (D : Data P) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N] {j : ℕ} (k : ↥(D.columnLevel j)) :
  (atPlaces D.nonInducedPlaces) ((D.diagPointN j)⁻¹ * ↑k * D.diagPointN j) ∈ IsSplitLevel.mirabolic
```
commentaire :
```
(aucun)
```
`Data.chainComb` (def, `src/New/Exchange/CrudeModularData.lean`, lignes 55–58) — cite : [Data.n]
```lean
Data.chainComb {P : Parameters} {D : Data P} (ϑ : D.TameChar) (Ψ : Data.Translations →₀ ℂ)
  (Φ : Data.Translations → (x : ℕ) → SubmoduleElem (Data.homX x).finitePart) (j : ℕ) :
  SubmoduleElem (AlgForm (D.X 0) D.κ (D.lastEntry 0)) →ₗ[ℂ] SubmoduleElem (AlgForm (D.X j) D.κ (D.lastEntry j))
```
commentaire :
```
The linear map ∑_x Ψ(x)·C_x from smooth forms of stage 0 to stage j, where C_x is the chain
(`chain`) of j theta lifts with data Φ x. 
```
`Data.chain₂_pairTranslates_eq_smul_chain` (thm, `src/New/Columns/TwistedHeckeType.lean`, lignes 78–106) — cite : [Data.m, Data.ϱ, Data.n, Data.N]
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
commentaire :
```
Some t with ‖ι t‖ ≤ N^{4fb(ϱ+1)} serves all data v_j and ramified columns φ: the chain of ϱ+1
pairs `Data.pairTranslates` of projected v_j at φ is t times the chain with data ω(d_j,
d_{j+1})(𝐛 ⊗ v_j) at F^{ϱ+1}φ (`IsSplitLevel.lastColDatum` of the last basis vector,
`Data.diagPointN`, `IsSplitLevel.fourierOp`). 
```
`Data.columnLevel` (def, `src/New/Columns/ColumnDefs.lean`, lignes 40–43) — cite : [Data.n]
```lean
Data.columnLevel {P : Parameters} (D : Data P) (j : ℕ) : Subgroup (Gf D.E (D.X j))
```
commentaire :
```
The level of stage j: elements of the principal level π̄₀π̄₁ on X_j whose last row is
congruent to (0, …, 0, 1) modulo π. 
```
`Data.diagPointN` (def, `src/New/Seesaw/LiftCharacters.lean`, lignes 65–67) — cite : [Data.n, Data.N]
```lean
Data.diagPointN {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) :
  Gf D.E (D.InitIndex j ⊕ Unit)
```
commentaire :
```
The finite adelic unitary point on X_j supported on S ∪ S̄, with component diag(1, …, 1, N)
at the w in S dividing π and 1 at the other w in S; S = `Data.nonInducedPlaces` above N. 
```
`Data.homX` (def, `src/New/Exchange/CrudeModularData.lean`, lignes 33–35) — cite : [Data.n]
```lean
Data.homX {P : Parameters} {D : Data P} (j : ℕ) : Space D.E (D.X (j + 1) × D.X j) (homSigns 1 1)
```
commentaire :
```
The hermitian space Hom(X_j, X_{j+1}) of the standard definite spaces on the index sets X_j
and X_{j+1}. 
```

### 1.4 Citeurs

Citeurs de `Data.gaugeLe_Bmu_at_N` (`citeurs.py`, `graphe.tsv` ; `Data.gaugeLe_Bmu_at_N` présent dans `graphe.tsv` : oui) : **1**.

- `Data.exists_indexDvd_Bmu_divisible` (thm, `New.Columns.LocalStatement`)

`Data.exists_indexDvd_Bmu_divisible` — `#check` :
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
commentaire :
```
For an integer β < gain(p) − err(p) + 1 (err = `Data.allowedLoss`; gain omitted unless p < x₁ is
non-split), some O_ι-module S of columns has index (`IndexDvd`) dividing p^l, l ≤ err(p)·dim, in the
ι-integral columns, and v(B_μφ) ≥ β for ramified φ ∈ S, all twists with Q prime to p, all good Ψ.

Divisibility of the chain of theta lifts at each prime. 
```

### 1.5 Lignes 280 à 307 de `src/New/Columns/LocalStatement.lean`

`#fiche Data.exists_indexDvd_Bmu_divisible` donne aujourd'hui les lignes **280–307** de `src/New/Columns/LocalStatement.lean`, les mêmes que celles annoncées. Ces lignes comprennent le commentaire, l'énoncé et la preuve :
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
Lignes qui citent `gaugeLe_Bmu_at_N` ou `exists_indexDvd_fourierOp_pow` : 294, 296.

`#check` et commentaire de cette déclaration :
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
```
For an integer β < gain(p) − err(p) + 1 (err = `Data.allowedLoss`; gain omitted unless p < x₁ is
non-split), some O_ι-module S of columns has index (`IndexDvd`) dividing p^l, l ≤ err(p)·dim, in the
ι-integral columns, and v(B_μφ) ≥ β for ramified φ ∈ S, all twists with Q prime to p, all good Ψ.

Divisibility of the chain of theta lifts at each prime. 
```
### 1.6 `GaugeLe`

**Nom donné : `GaugeLe` ; nom trouvé : `GaugeLe`** — sorte `def`, module `Lib.Adelic.CuspForms.ClassReps`, fichier `src/Lib/Adelic/CuspForms/ClassReps.lean`, lignes 52–54.

`#print` (coupé à quarante lignes) :
```lean
def GaugeLe : {E n : Type} →
  [inst : Field E] →
    [inst_1 : CMType E] →
      [inst_2 : Fintype n] →
        {κ : NumberField.InfinitePlace E → ℕ → ℕ} →
          {e : NumberField.InfinitePlace E → ℤ} →
            {p : ℕ} →
              [inst_3 : Fact (Nat.Prime p)] → Gf E n → [ι : PadicPlace p] → ℝ → SubmoduleElem (AlgForm n κ e) → Prop :=
fun {E n} [Field E] [CMType E] [Fintype n] {κ} {e} {p} [Fact (Nat.Prime p)] d [PadicPlace p] c φ =>
  ∀ (g : Gf E n), weylGauge κ e (g * d) (↑φ g) ≤ c
```
`#check` :
```lean
GaugeLe {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ}
  {e : NumberField.InfinitePlace E → ℤ} {p : ℕ} [Fact (Nat.Prime p)] (d : Gf E n) [ι : PadicPlace p] (c : ℝ)
  (φ : SubmoduleElem (AlgForm n κ e)) : Prop
```
Commentaire de documentation :
```
The bound c for the form φ read at d: the gauge of φ(g) at gd and ι is at most c for every
g. 
```

### 1.7 `D.m`, `D.ϱ`, `allowedLoss`, `4 *` dans la source

L'énoncé de `Data.gaugeLe_Bmu_at_N` **cite `D.m` et `D.ϱ`**, comme le montre le `#check` du §1.1 : `↑D.N ^ (3 * ↑D.m * ↑D.f * D.b)` et `^ (D.ϱ + 1)`. La condition de l'étape 1.7 n'est donc pas remplie. Voici quand même, en plus, les lignes de sa source (110–135) où figure l'un des quatre textes :
```lean
  115    (D.ϱ + 1)) φ ∈ integralFormsAt D.Column (D.diagPointN 0)) : GaugeLe 1 (D.N ^ (3 * D.m
  122      simp [weylGauge_smul, @id (_ = 2 * (_ + 1)) D.m_eq_two_mul_varrho_add_two ▸ this] at *
```
2 lignes. `allowedLoss` et `4 *` n'y figurent pas.

## 3. Étape 2 : le défaut cristallin

### 2.1 Fiche

**Nom donné : `crystalline_defect_le` ; nom trouvé : `crystalline_defect_le`** — sorte `thm`, module `New.Selmer.CrystallineBound`, fichier `src/New/Selmer/CrystallineBound.lean`, lignes 11–74.

`#check` (coupé à 40 lignes) :
```lean
crystalline_defect_le {ℓ : ℕ} [hp : ThePrime ℓ] [Γ : GroupOverGp ℓ] [TopologicalSpace GroupOverGp.G] {O : CoeffRing ℓ}
  {L : Lift.GalLattice (↥↑O) GroupOverGp.G} (Q m h μ : ℕ) {G b δ η W : ℕ} {th : (↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]) → Prop}
  {ε : (↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]) → ℤˣ} {U U' : (↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]) → Finset ℤ} (Q₀ : 0 < Q)
  (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤ G) (hb : 99 * (G * h ^ 3 + G) ≤ b)
  (hm : 2 * Real.log (4 * ↑b) < ↑m) (hδ : δ < η) (hη : 99 * ((η + W) * Q + η + h) ≤ h ^ 3)
  (hU : ∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]), Lift.IsInJumpWindow η (-ε g) ((if th g then b else G) + δ) W (U g))
  (hU' : ∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]), Lift.IsInJumpWindow η (ε g) ((if th g then b else G) + δ) W (U' g))
  (hL : InClass ⊤ ⊥ U' L)
  (c :
    (∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]),
        (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -↑h) ∧ ∑ u ∈ Finset.Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨
      ∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]), U' g ⊆ Finset.Icc (-↑η) 0)
  {y : NNReal}
  (hy : ↑(10 ^ 5 * (Module.finrank (↥↑O) L.Carrier * (2 * lambdaLoss h b ℓ / Q * m) + μ * lambdaLoss h b ℓ)) ≤ y)
  (k : Lift.KummerChart Γ) (ζ : Lift.KummerChart.LetterRoot ↥↑O) (T : ℂ_[ℓ] → Prop) (s : ℂ_[ℓ] → ℤˣ)
  (hj : Topology.IsOpenEmbedding ⇑toGp) (hf : k.e * ↑k.f = toGp.range.index) (he : k.e ≤ h)
  (hs : ∀ (g : ↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]), th g ∨ Q < ℓ → th g = T (g ↑ζ) ∧ ε g = s (g ↑ζ))
  (hu : Lift.KummerChart.IsUnramified ∧ 7 ≤ ℓ ∨ ℓ ≤ Q ∧ ∀ (z z' : ℂ_[ℓ]), s z = s z')
  (hT :
    ℓ ≤ Q →
      ∀ (z : ℂ_[ℓ]),
        ∀ a ∈ Finset.Icc 1 (Nat.log ℓ (h ^ 3)),
          ∀ b ∈ Finset.Icc 1 (Nat.log ℓ (h ^ 3)), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) :
  CoeffRing.normLength (relLength (crysCocycles L.ρ) (Lift.cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ ↑toGp.range.index * ↑y
```
Commentaire de documentation :
```
Local loss, crystalline case. Let L be crystalline with jumps in U'; let U, U' lie in
opposite windows `Lift.IsInJumpWindow` at b + δ (thick) or G + δ (thin), with the listed conditions
on sizes and on a Kummer chart. Assume U' lies in [−η, 0], or negative members of U' and
negative members of U are ≤ −h/2 with ≤ μ jumps per embedding in [−η, η]. Then Z_f(L) modulo
`Lift.cupOrthogonal` for crystalline lattices with jumps in U has normalised length ≤ [G_ℓ :
j(Γ)]·y if y ≥ 10⁵(rk L·⌊2λ/Q⌋·m + μλ), λ = `lambdaLoss`. 
```
Source (énoncé et preuve, 64 lignes) :
```lean
   11  /-- Local loss, crystalline case. Let L be crystalline with jumps in U'; let U, U' lie in
   12  opposite windows `Lift.IsInJumpWindow` at b + δ (thick) or G + δ (thin), with the listed conditions
   13  on sizes and on a Kummer chart. Assume U' lies in [−η, 0], or negative members of U' and
   14  negative members of U are ≤ −h/2 with ≤ μ jumps per embedding in [−η, η]. Then Z_f(L) modulo
   15  `Lift.cupOrthogonal` for crystalline lattices with jumps in U has normalised length ≤ [G_ℓ :
   16  j(Γ)]·y if y ≥ 10⁵(rk L·⌊2λ/Q⌋·m + μλ), λ = `lambdaLoss`. -/
   17  lemma crystalline_defect_le {ℓ} [hp : ThePrime ℓ] [Γ : GroupOverGp ℓ] [TopologicalSpace Γ]
   18      {O : CoeffRing ℓ} {L : GalLattice O Γ} (Q m h μ : ℕ) {G b δ η W} {th ε : _ →
   19    _} {U U'} (Q₀ : 0 < Q) (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤
   20    G) (hb : 99 * (G * h ^ 3 + G) ≤ b) (hm : 2 * (4 * b : ℝ).log < m) (hδ : δ < η) (hη : 99 *
   21    ((η + W) * Q + η + h) ≤ h ^ 3) (hU : ∀ g, IsInJumpWindow η (-ε g) (ite (th g) b G + δ) W (U g))
   22    (hU' : ∀ g, IsInJumpWindow η (ε g) (ite (th g) b G + δ) W (U' g)) (hL : InClass ⊤ ⊥ U' L) (c :
   23    (∀ g, (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -h) ∧ ∑ u ∈ Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨ ∀ g,
   24    U' g ⊆ Icc (-η) 0) {y : NNReal} (hy : (10 ^ 5 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * m) +
   25    μ * lambdaLoss h b ℓ) : ℕ) ≤ y) (k : KummerChart Γ) (ζ : k.LetterRoot O) (T s : _ → _) (hj :
   26    Topology.IsOpenEmbedding Γ.overGp.toGp) (hf : k.e * k.f = Γ.overGp.toGp.range.index) (he : k.e ≤
   27    h) (hs : ∀ g, th g ∨ Q < ℓ → th g = T (g ζ) ∧ ε g = s (g ζ)) (hu : k.IsUnramified ∧ 7 ≤ ℓ ∨ ℓ ≤
   28    Q ∧ ∀ z z', s z = s z') (hT : ℓ ≤ Q → ∀ᵉ (z) (a ∈ Icc 1 (ℓ.log (h ^ 3)))
   29    (b ∈ Icc 1 (ℓ.log (h ^ 3))), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) : O.normLength (relLength
   30    (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ Γ.overGp.toGp.range.index * y := by
   31    have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,
   32      natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith
   33    have N {n} :=
   34      (lambdaLoss.eq_1 h b ℓ ▸ padicValNat_dvd_iff_le (n := n) (by simp [prod_eq_zero_iff])).1
   35    have A := (2 * lambdaLoss h b ℓ).lt_div_mul_add Q₀
   36    generalize lambdaLoss .. = v, _ / Q = K at *
   37    have Λ : 2 * b < ℓ * (v + 1) := (lt_mul_div_succ _ hp.out.pos).trans_le (by grw [← N (.mul_right
   38      pow_padicValNat_dvd _), ← padicValNat_mul_div_factorial, padicValNat_factorial_mul]; lia)
   39    have hv i : let z := ↑(theta (k.letterTeich i)); let w :=
   40          (IsInJumpWindow (ite (ℓ ≤ Q) (2 * G) η) · (ite (T z)
   41          (b + δ) (G + δ)) W); w (-s z) (k.letterJumps ζ U i) ∧ w (s z) (k.letterJumps ζ U' i) := by
   42      clear * - hs hU hU' hδ hη hG hQ
   43      simp [← ite_add, KummerChart.letterJumps, IsInJumpWindow, -cast_ite] at *
   44      generalize theta _ = z; grind
   45    have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
   46      (hy.trans' (mod_cast by grw [e]; ring; omega)) ∘ forall₂_imp
   47      (k.mem_cupOrthogonal_of_scaledCupBounds ζ hj le_top le_rfl hL (U := U) _ ⟨·, ·⟩)
   48    split_ifs at hv with hl <;> simp [hl] at hu
   49    · have D : 2 * (b + δ) < h ^ 2 * K := by
   50        nlinarith only [A, Λ, hl, hQ, h.le_mul_self, (by omega : h + δ ≤ b)]
   51      have := (lt_pow_succ_log_self hp.out.one_lt (h ^ 3)).le
   52      refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_sparse_thick (by omega : _ ≤ 9 * G) hv (by
   53        grw [← this, D, he]; linarith) (this.trans' (by omega)) (by omega) rfl
   54        (by clear * - hu; tauto) (by omega) (by grw [pow_log_le_self]; linarith; omega) (by
   55        simpa [(k.letterFrob.coe_pow · |>.trans (pow_iterate ..))] using hT hl <| theta <|
   56          k.letterTeich ·) ?_ ..
   57      grw [KummerChart.differentExp, ite_le_sup, padicValNat_le_nat_log, M, M, M,
   58        (by omega : _ + m ≤ h)]
   59      nlinarith only [D, hb]
   60    -- If `h³ ≤ v`, then `v` pays for the general bound. If not, `ℓ` is at least `9 G` and divides no
   61    -- integer near `b`, so it divides no nonzero integer near `0`, `± G` or `± b`.
   62    by_cases Z : h ^ 3 ≤ v
   63    · refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
   64        and_intros <;> nlinarith only [Λ, hl, hb, hη, hδ, Z, A, (by omega : Q ≤ h ^ 3)]) .. <;> omega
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

### 2.2 L'hypothèse qui devient `2 * Real.log (4 * ↑D.b₁) < ↑D.m`

Ligne 57 de `src/New/Selmer/OnePlaceDefect.lean` et les lignes 58 et 59 qui la suivent :
```lean
   57    refine crystalline_defect_le (Γ := ⟨Γ⟩) _ D.m D.h₂ (finrank O (L c) * D.m / (D.k * x))
   58      D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound
   59      D.nat_le_of_hasLogBound D.lt_of_hasLogBound (by grw [sub_le, a]; use D.nat_lt_of_hasLogBound)
```
**Méthode de rapprochement.** Je compte dans l'ordre les arguments explicites de `crystalline_defect_le` tels que le `#check` du §2.1 les affiche, et ceux qu'écrit la ligne 57.

- Les quatre arguments `_ D.m D.h₂ (…)` vont à `Q m h μ`. Le `m` du lemme reçoit donc `D.m`.
- Les quatre `D.nat_le_of_hasLogBound` suivants vont à `Q₀`, `hQ`, `hG`, `hb`.
- Le cinquième argument de preuve, **`D.lt_of_hasLogBound`**, va à l'hypothèse suivante, celle-ci telle que Lean l'affiche :
```lean
(hm : 2 * Real.log (4 * ↑b) < ↑m)
```
Son nom est **`hm`**. C'est la seule hypothèse de l'énoncé qui cite `Real.log` et `m`. Le relevé de `le_second_arrondi.md` attribuait à cette application `2 * Real.log (4 * ↑D.b₁) < ↑D.m`, ce qui donne `b := D.b₁`.

### 2.3 Les lignes où figure `hm`

`hm` figure sur **2 lignes** de la source de `crystalline_defect_le` (lignes 11–74 de `src/New/Selmer/CrystallineBound.lean`) : 20, 31. Chacune est donnée avec les deux lignes avant et les deux lignes après :
```lean
   18      {O : CoeffRing ℓ} {L : GalLattice O Γ} (Q m h μ : ℕ) {G b δ η W} {th ε : _ →
   19    _} {U U'} (Q₀ : 0 < Q) (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤
   20    G) (hb : 99 * (G * h ^ 3 + G) ≤ b) (hm : 2 * (4 * b : ℝ).log < m) (hδ : δ < η) (hη : 99 *
   21    ((η + W) * Q + η + h) ≤ h ^ 3) (hU : ∀ g, IsInJumpWindow η (-ε g) (ite (th g) b G + δ) W (U g))
   22    (hU' : ∀ g, IsInJumpWindow η (ε g) (ite (th g) b G + δ) W (U' g)) (hL : InClass ⊤ ⊥ U' L) (c :
```
```lean
   29    (b ∈ Icc 1 (ℓ.log (h ^ 3))), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) : O.normLength (relLength
   30    (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ Γ.overGp.toGp.range.index * y := by
   31    have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,
   32      natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith
   33    have N {n} :=
```
La ligne 20 est l'énoncé. La ligne 31 est le seul emploi dans la preuve : `hm` y est passée à `grw` dans un `have M`, qui établit `ℓ.log H < m` pour `H ≤ 4 * b`.

### 2.4 Comparaisons

`#comparaisons crystalline_defect_le` : **0 applications, 0 retenues** ; déclarations parcourues : 77.

Aucune application des quatre règles : il n'y a rien à recopier.

### 2.5 Citeurs

Citeurs de `crystalline_defect_le` (`citeurs.py`, `graphe.tsv` ; `crystalline_defect_le` présent dans `graphe.tsv` : oui) : **1**.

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

### 2.6 Appuis directs dont l'énoncé contient `Real.log`

`#appuisLog crystalline_defect_le` : appuis directs écrits à la main 80 ; énoncé citant Real.log 0 ; déclarations parcourues 77. Gardé : l'énoncé (le type) cite directement `Real.log`.

Liste des appuis directs écrits à la main :
```
[Ainf,
```
Aucun appui gardé : il n'y a pas de fiche à recopier.

## 4. Étape 3 : qui établit le compte des sauts bas

### 3.1 Citeurs des trois noms

Citeurs de `IsRowType.mk` (`citeurs.py`, `graphe.tsv` ; `IsRowType.mk` présent dans `graphe.tsv` : oui) : **3**.

- `IsRowType` (induct, `New.Selmer.DeterminantBound`)
- `exists_isFitFamily` (thm, `New.Selmer.FitTwistsExist`)
- `isRowType_auxPair` (thm, `New.Rows.Separation`)

`IsRowType` — `#check` :
```lean
IsRowType {P : Parameters} (D : Data P) (r t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ) : Prop
```
commentaire :
```
Jumps of a row, 1 ≤ r ≤ D.r, t ≤ D.t: each low (h₂/2 ≤ |u| ≤ h₂²) or within D.t of ∓w_j, one
j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. 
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
`isRowType_auxPair` — `#check` :
```lean
isRowType_auxPair {P : Parameters} {D : Data P} {j : ℕ} (hj : j ∈ D.LiftIndex) :
  IsRowType D D.r D.t fun σ =>
    Multiset.map
      (fun q =>
        ↑D.t / 2 -
          ↑(cmSign σ) * (D.rowParameter (NumberField.InfinitePlace.mk σ) q + ↑(D.w j (NumberField.InfinitePlace.mk σ))))
      (Multiset.range D.r)
```
commentaire :
```
For 1 ≤ j ≤ m, the multisets of the r integers ⌊t/2⌋ − sgn(σ)(ς_q + w_j), 0 ≤ q < r, at the
embeddings σ satisfy the jump conditions `IsRowType` for (r, t); sgn is 1 on the CM
type, else −1. 
```

Citeurs de `IsRow.mk` (`citeurs.py`, `graphe.tsv` ; `IsRow.mk` présent dans `graphe.tsv` : oui) : **2**.

- `IsLabelledColumn.isRow` (thm, `New.Selmer.LabelledColumns`)
- `IsRow` (induct, `New.Selmer.AptTupleDefs`)

`IsLabelledColumn.isRow` — `#check` :
```lean
IsLabelledColumn.isRow {ℓ : ℕ} [hp : ThePrime ℓ] {P : Parameters} {D : Data P} {r n : Type} [Fintype r] [Fintype n]
  [PadicIso ℓ] {O : AuxPair D.E r n} {ϑ : D.Twist} {c : (i : O.ChosenIndex) → Polynomial (ResField (O.chosenPlace i))}
  (hc : IsApt O c ϑ) {R : GalRep ℓ D.E r} {k : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ}
  (h : IsLabelledColumn O k J (twistedLabel O c) ∅ R) (hJ : IsRowType D (Fintype.card r) k J) : IsRow D k J R
```
commentaire :
```
For apt labels c, a labelled column R of rank r with the twisted labels of c, empty
extra level, and jumps satisfying `IsRowType` is a row (`IsRow`) for k and
these jumps. 
```
`IsRow` — `#check` :
```lean
IsRow {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} (D : Data P) [PadicIso ℓ] {n : Type} [Fintype n] (t : ℕ)
  (J : (D.E →+* ℂ) → Multiset ℤ) (R : GalRep ℓ D.E n) : Prop
```
commentaire :
```
A row: `IsColumn` with S empty, jumps as in `IsRowType`, bounded v(det(R(γ) −
1)) at places above g, lattices spanning all matrices, and two elements acting by scalars,
one inertial and residually of large order. 
```

Citeurs de `IsRow.toIsRowType` (`citeurs.py`, `graphe.tsv` ; `IsRow.toIsRowType` présent dans `graphe.tsv` : oui) : **3**.

- `IsRow.eventually_isBalanced` (thm, `New.Selmer.RowBalanced`)
- `ribet_columns` (thm, `New.Selmer.RibetElement`)
- `sum_blockLoss_le` (thm, `New.Selmer.RibetElement`)

`IsRow.eventually_isBalanced` — `#check` :
```lean
IsRow.eventually_isBalanced {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {n : Type} [Fintype n]
  {t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} {R : GalRep ℓ D.E n} {w : FinPlace D.E} (r : IsRow D t J R) (hG : D.IsChosen w)
  (hℓ : w ∈ placesAboveG D \ placesDividing D.E ℓ) (M : ℕ) (h : (placesDividing D.E ℓ ∪ placesAboveG D).Finite := ⋯) :
  ∀ᶠ (O : CoeffRing ℓ) in Filter.atTop,
    ∃ u γ β,
      IsLatticeIn R u ∧
        CoeffRing.normLength
              (β + ∑ b, (IsDiscreteValuationRing.addVal ↥↑O) (u (idOrConjInv b ↑⋯.tameGenerator) - 1).det) ≤
            10 * ↑D.f * ↑(Fintype.card n) * ↑(crudeUnit ℓ D) ∧
          IsBalanced ℓ h.toFinset u (crysRels u) γ β M
```
commentaire :
```
For a row R of rank n, a chosen place w off ℓ and all large O, some lattice u is balanced
(`IsBalanced`) for Z_f above ℓ, and β plus v(det(u(σ) − 1)) for σ = σ_w, σ_w^{−c}
(σ_w a tame generator at w) has
normalised length ≤ 10fn·cr_ℓ. 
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

Pour mémoire, la fiche du champ et celles des deux structures. Pour une structure, le `#check` n'affiche que sa signature :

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

**Nom donné : `IsRowType` ; nom trouvé : `IsRowType`** — sorte `induct`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 62–70.

`#check` (coupé à 40 lignes) :
```lean
IsRowType {P : Parameters} (D : Data P) (r t : ℕ) (J : (D.E →+* ℂ) → Multiset ℤ) : Prop
```
Commentaire de documentation :
```
Jumps of a row, 1 ≤ r ≤ D.r, t ≤ D.t: each low (h₂/2 ≤ |u| ≤ h₂²) or within D.t of ∓w_j, one
j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. 
```

**Nom donné : `IsRowType.mk` ; nom trouvé : `IsRowType.mk`** — sorte `ctor`, module `New.Selmer.DeterminantBound`, fichier `src/New/Selmer/DeterminantBound.lean`, lignes 64–64.

`#check` (coupé à 40 lignes) :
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

**Nom donné : `IsRow` ; nom trouvé : `IsRow`** — sorte `induct`, module `New.Selmer.AptTupleDefs`, fichier `src/New/Selmer/AptTupleDefs.lean`, lignes 47–59.

`#check` (coupé à 40 lignes) :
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

**Nom donné : `IsRow.mk` ; nom trouvé : `IsRow.mk`** — sorte `ctor`, module `New.Selmer.AptTupleDefs`, fichier `src/New/Selmer/AptTupleDefs.lean`, lignes 50–50.

`#check` (coupé à 40 lignes) :
```lean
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
```
Commentaire de documentation :
```
(aucun)
```

**Nom donné : `IsRow.toIsRowType` ; nom trouvé : `IsRow.toIsRowType`** — sorte `thm`, module `New.Selmer.AptTupleDefs`, fichier `src/New/Selmer/AptTupleDefs.lean`, lignes 50–59.

`#check` (coupé à 40 lignes) :
```lean
IsRow.toIsRowType {ℓ : ℕ} [ThePrime ℓ] {P : Parameters} {D : Data P} [PadicIso ℓ] {n : Type} [Fintype n] {t : ℕ}
  {J : (D.E →+* ℂ) → Multiset ℤ} {R : GalRep ℓ D.E n} (self : IsRow D t J R) : IsRowType D (Fintype.card n) t J
```
Commentaire de documentation :
```
(aucun)
```

Les lignes 62 à 70 de `src/New/Selmer/DeterminantBound.lean` (la structure `IsRowType`) :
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
### 3.2 Recherche du texte

`grep -rn -B3 -A8 'card_low_le\|IsRowType\b' src`, lancé dans `grh-compact`, hors du conteneur : **12 lignes trouvées**. La sortie fait 100 lignes, recopiées toutes :
```
src/New/Selmer/RowsExist.lean-22-  (ι : PadicIso ℓ)
src/New/Selmer/RowsExist.lean-23-
src/New/Selmer/RowsExist.lean-24-/-- Given an auxiliary pair O, with character μ, labels c apt for the trivial twist, and a
src/New/Selmer/RowsExist.lean:25:`IsLabelledColumn` R with system b whose shifted jumps obey `IsRowType`, there is one row T serving
src/New/Selmer/RowsExist.lean-26-every twist ϑ: forms lifting b with character μϑ satisfy `HasRow`.
src/New/Selmer/RowsExist.lean-27-
src/New/Selmer/RowsExist.lean-28-Galois representations of theta lifts: irreducible block plus string. -/
src/New/Selmer/RowsExist.lean-29-lemma exists_row_for_all_twists {c} (hO : IsApt O c 1) b J R (h :
src/New/Selmer/RowsExist.lean-30-  IsLabelledColumn (m := r) O (card r) J c ∅ R) (s : ∀ g, (mostFrobeniiAt _ g).Tendsto (ιℓ <|
src/New/Selmer/RowsExist.lean:31:  b ·.w 1) (nhds (R g).1.trace)) (hJ : IsRowType D (card r) O.rankDiff fun σ ↦
src/New/Selmer/RowsExist.lean-32-  (J σ).map (· - ((card r - O.rankDiff) / 2 - cmSign σ * O.weight (.mk σ)))) : ∃ T, HasRow O b T :=
src/New/Selmer/RowsExist.lean-33-  have ⟨N', a, ha⟩ : 2 ∣ card n ∧ 2 ∣ (card r - O.rankDiff : ℤ) := by grind [IsApt]
src/New/Selmer/RowsExist.lean-34-  ⟨_, ⟨_, (h.twist_avatar O.hasWeight.inv 0 a (by grind [IsApt]) hO (hO.tame_part_eq.rec
src/New/Selmer/RowsExist.lean-35-    (by aesop))).isRow hO (by simpa [HasWeight.toAlgebraic, IsHeckeOfType.toAlgebraic, cmSign,
src/New/Selmer/RowsExist.lean-36-    apply_ite, ha, sub_eq_add_neg] using hJ)⟩, @fun ϑ V _ _ S h₃ hy f U σ ↦ by
src/New/Selmer/RowsExist.lean-37-  simp [trace_eq_neg_charpoly_nextCoeff (S _).1, nextCoeff, O.rank_lt.ne_zero, TameChar.invAvatar]
src/New/Selmer/RowsExist.lean-38-  apply tendsto_nhds_unique (.congr' (mem_inf_of_left _)
src/New/Selmer/RowsExist.lean-39-    (.neg (.mul _ (U.tendsto_charpoly_coeff ..)))) (.add (.mul _ (.mul _ (s σ))) _)
src/New/Selmer/DeterminantBound.lean-61-
src/New/Selmer/DeterminantBound.lean-62-/-- Jumps of a row, 1 ≤ r ≤ D.r, t ≤ D.t: each low (h₂/2 ≤ |u| ≤ h₂²) or within D.t of ∓w_j, one
src/New/Selmer/DeterminantBound.lean-63-j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. -/
src/New/Selmer/DeterminantBound.lean:64:structure IsRowType (r t) (J : _ → Multiset ℤ) where
src/New/Selmer/DeterminantBound.lean-65-  rank_mem : r ∈ Set.Icc 1 D.r
src/New/Selmer/DeterminantBound.lean-66-  t_le : t ≤ D.t
src/New/Selmer/DeterminantBound.lean-67-  low_or_high : ∃ j ≤ D.m, ∀ σ, ∀ u ∈ J σ,
src/New/Selmer/DeterminantBound.lean-68-    D.h₂ ≤ 2 * u.natAbs ∧ u.natAbs ≤ D.h₂ ^ 2 ∨ |cmSign σ * u + D.w j (.mk σ)| ≤ D.t
src/New/Selmer/DeterminantBound.lean:69:  card_low_le σ : (J σ).countP (·.natAbs ≤ 2 * D.h₂ ^ 2) * D.k ≤ r * D.m
src/New/Selmer/DeterminantBound.lean-70-  card_neg_le σ : (J σ).countP (· < 0) + (J (star σ)).countP (· < 0) ≤ r
src/New/Selmer/DeterminantBound.lean-71-
src/New/Selmer/DeterminantBound.lean-72-/-- The l-adic valuation of (2b)! times the h³-th power of the product of the natural numbers k
src/New/Selmer/DeterminantBound.lean-73-with max(b − 30h³, 0) < k ≤ b + 30h³. -/
src/New/Selmer/DeterminantBound.lean-74-@[irreducible] def lambdaLoss (h b l : ℕ) := padicValNat l
src/New/Selmer/DeterminantBound.lean-75-    ((2 * b).factorial * (∏ k ∈ .Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3)
src/New/Selmer/DeterminantBound.lean-76-
src/New/Selmer/DeterminantBound.lean-77-/-- The local loss at l: 10⁶(m/k)(b₁·v_l(g) + lam), with lam = `lambdaLoss` at h₂, b₁ and l. -/
src/New/Selmer/AptTupleDefs.lean-44-  local_conditions : ∀ v ∉ S \ (placesDividing _ ℓ ∪ placesAboveG D), ∀ ⦃A : ClosurePlace⦄,
src/New/Selmer/AptTupleDefs.lean-45-    IsPlaceOver A v → IsFiniteTypeAt R A ∧ HasJumpsAt R A J ∧ (v ∉ placesAboveG D → IsGoodAt R A)
src/New/Selmer/AptTupleDefs.lean-46-
src/New/Selmer/AptTupleDefs.lean:47:/-- A row: `IsColumn` with S empty, jumps as in `IsRowType`, bounded v(det(R(γ) −
src/New/Selmer/AptTupleDefs.lean-48-1)) at places above g, lattices spanning all matrices, and two elements acting by scalars,
src/New/Selmer/AptTupleDefs.lean-49-one inertial and residually of large order. -/
src/New/Selmer/AptTupleDefs.lean:50:structure IsRow extends IsColumn D t J ∅ R, IsRowType D (Fintype.card n) t J where
src/New/Selmer/AptTupleDefs.lean-51-  inertia_above_g : ∀ v ∈ placesAboveG D \ placesDividing _ ℓ,
src/New/Selmer/AptTupleDefs.lean-52-    ∀ ⦃A : ClosurePlace⦄ (h : IsPlaceOver A v), ∃ γ N, (D.IsChosen v → γ = h.tameGenerator) ∧
src/New/Selmer/AptTupleDefs.lean-53-    A.valuation N.cast = 1 ∧ (∀ i ∈ inertiaGroup _ A, R (i ^ N) = 1) ∧
src/New/Selmer/AptTupleDefs.lean-54-    ∀ b, ellVal ((R (idOrConjInv b γ)).1 - 1).det ≤ Fintype.card n * crudeUnit ℓ D
src/New/Selmer/AptTupleDefs.lean-55-  span_and_scalar : ∀ᶠ O in .atTop, ∀ u, IsLatticeIn (O := O) R u → Submodule.span O
src/New/Selmer/AptTupleDefs.lean-56-    (.range u) = ⊤ ∧ ∃ g i α, (cycChar Ω ℓ g).1 = D.g i ^ Fintype.card n ∧ u g = (α : ↑O) • 1
src/New/Selmer/AptTupleDefs.lean-57-  exists_scalar_inertia : ∃ᵉ (γ ∈ inertiaAbove (placesAboveG D \ placesDividing _ ℓ)) (y :
src/New/Selmer/AptTupleDefs.lean-58-    PadicAlgCl ℓ), (R γ).1 = y • 1 ∧
src/New/Selmer/OnePlaceDefect.lean-13-
src/New/Selmer/OnePlaceDefect.lean-14-Crystalline losses above ℓ are affordable. -/
src/New/Selmer/OnePlaceDefect.lean-15-lemma block_defect_le_at_place {P ℓ Γ} {D : Data P} [hp : ThePrime ℓ] [PadicIso ℓ] [Group Γ] [𝒥 :
src/New/Selmer/OnePlaceDefect.lean:16:  OverGp Γ ℓ] [TopologicalSpace Γ] {e r t J} (hJ : IsRowType D r t J) (hj :
src/New/Selmer/OnePlaceDefect.lean-17-  IsCompletionGroup e 𝒥.toGp) : ∀ᶠ O : CoeffRing ℓ in .atTop, ∀ {L : _ → GalLattice O Γ} {F K U},
src/New/Selmer/OnePlaceDefect.lean-18-  (∃ n, ℓ = D.g n ∧ ∀ s, IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) ∨
src/New/Selmer/OnePlaceDefect.lean-19-  F = ⊤ ∧ K = ⊥ → (∀ g, ∀ a ∈ U g, ∃ i, jump (L i).ρ g a ≠ 0) →
src/New/Selmer/OnePlaceDefect.lean-20-  (∀ i g, HasJumps (L i).ρ (coeffEmb O g) (i.elim (J (complexEmbOf e g)) fun c : Fin t ↦ {↑c})) →
src/New/Selmer/OnePlaceDefect.lean-21-  finrank O (L none) = r → ∀ c, let x := ite (c = none) 1 D.t; InClass F K U (L c) →
src/New/Selmer/OnePlaceDefect.lean-22-    O.normLength (relLength (crysCocycles (L c).tateDual.ρ) (cupOrthogonal (InClass F K U) _)) ≤
src/New/Selmer/OnePlaceDefect.lean-23-    𝒥.toGp.range.index * ↑(finrank O (L c) * (loss D ℓ / x)) := by
src/New/Selmer/OnePlaceDefect.lean-24-  obtain ⟨⟨k, -, he, un, y, A, hy⟩, N, ⟨i, a, m⟩⟩ := exists_kummer_chart Γ,
--
src/New/Selmer/OnePlaceDefect.lean-78-      h <;> omega)
src/New/Selmer/OnePlaceDefect.lean-79-  cases c <;> [left; right] <;> simp [jump_tateDual H.isPotCrys, x,
src/New/Selmer/OnePlaceDefect.lean-80-    le_div_iff_mul_le, *] <;> clear W T H hD C
src/New/Selmer/OnePlaceDefect.lean:81:  exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by
src/New/Selmer/OnePlaceDefect.lean-82-    gcongr; induction J _ using Multiset.induction <;> simp [Multiset.count_cons,
src/New/Selmer/OnePlaceDefect.lean-83-    Multiset.countP_cons, sub_eq_iff_eq_add, neg_eq_iff_eq_neg]; lia)⟩
src/New/Selmer/OnePlaceDefect.lean-84-  grind
src/New/Selmer/LabelledColumns.lean-62-  simpa [z] using ⟨1, .refl, D.nat_le_of_hasLogBound⟩
src/New/Selmer/LabelledColumns.lean-63-
src/New/Selmer/LabelledColumns.lean-64-/-- For apt labels c, a labelled column R of rank r with the twisted labels of c, empty
src/New/Selmer/LabelledColumns.lean:65:extra level, and jumps satisfying `IsRowType` is a row (`IsRow`) for k and
src/New/Selmer/LabelledColumns.lean-66-these jumps. -/
src/New/Selmer/LabelledColumns.lean-67-lemma IsLabelledColumn.isRow (hc : IsApt O c ϑ) {R k J} (h :
src/New/Selmer/LabelledColumns.lean-68-  IsLabelledColumn (m := r) O k J (twistedLabel O c) ∅ R)
src/New/Selmer/LabelledColumns.lean:69:  (hJ : IsRowType D (card r) k J) : IsRow D k J R := (D.g_injective.exists_ne ℓ).elim fun l hl ↦ by
src/New/Selmer/LabelledColumns.lean-70-  choose i L g using hc.exists_primitive l
src/New/Selmer/LabelledColumns.lean-71-  obtain ⟨⟨_, n, p, d⟩, ⟨A, B, -⟩, ⟨G, v, S⟩, hA, hℓ, j, ⟨J, hj⟩, b⟩ := (by grind [Parameters,
src/New/Selmer/LabelledColumns.lean-72-    Nat.prime_two, Nat.prime_five] : ∃ p ≠ ℓ, p.Prime ∧ p ∣ P.N₀ * P.d),
src/New/Selmer/LabelledColumns.lean-73-    (D.range_chosen.ge (isChosen_chosenPlace hc.1 i).1).choose_spec ▸ D.dvd_card_resField_sub_one _,
src/New/Selmer/LabelledColumns.lean-74-    isChosen_chosenPlace hc.1 i, (O.chosenPlace i).isPlaceOver_placeOver,
src/New/Selmer/LabelledColumns.lean-75-    hl ∘ (FinPlace.charP_quotient _ L).eq _ ∘ FinPlace.charP_quotient _, hc.tame_part_eq
src/New/Selmer/LabelledColumns.lean-76-  obtain ⟨⟨e, y, E, Y⟩ : ∃ e y, (∀ ξ, (twistedLabel O c i).aeval ξ = 0 → ξ ^ e =
src/New/Selmer/LabelledColumns.lean-77-    y ∧ ξ ^ (O.chosenPlace i).q ^ card r = ξ ∧ ∀ u, (Set.Iio (card r)).InjOn fun a ↦
src/New/Rows/Separation.lean-30-  grind [cmSign, neg_neg, Φ_eq_or, InfinitePlace.mk_eq_iff]
src/New/Rows/Separation.lean-31-
src/New/Rows/Separation.lean-32-/-- For 1 ≤ j ≤ m, the multisets of the r integers ⌊t/2⌋ − sgn(σ)(ς_q + w_j), 0 ≤ q < r, at the
src/New/Rows/Separation.lean:33:embeddings σ satisfy the jump conditions `IsRowType` for (r, t); sgn is 1 on the CM
src/New/Rows/Separation.lean-34-type, else −1. -/
src/New/Rows/Separation.lean:35:lemma isRowType_auxPair {j} (hj : j ∈ D.LiftIndex) : IsRowType D D.r D.t fun σ ↦ (Multiset.range
src/New/Rows/Separation.lean-36-  D.r).map fun q ↦ D.t / 2 - cmSign σ * (D.rowParameter (.mk σ) q + D.w j (.mk σ)) := by
src/New/Rows/Separation.lean-37-  use ⟨D.nat_le_of_hasLogBound, .refl⟩, .refl, ⟨j, hj.2, by simpa using fun σ p _ ↦ by grind
src/New/Rows/Separation.lean-38-    [rowParameter, units_natAbs, (mul_le_mul_left (by grind : p + 2 - D.k + j < D.t) D.h).trans
src/New/Rows/Separation.lean-39-    (D.nat_le_of_hasLogBound (B := D.h₂ ^ 2))]⟩, fun σ ↦ (mul_le_mul' (?_ : _ ≤ D.r + 1 - D.k)
src/New/Rows/Separation.lean-40-    D.k_le_r).trans (by grind), fun σ ↦ ?_ <;> induction D.r <;> simp_all [countP_cons] <;> grind
src/New/Rows/Separation.lean-41-    [rowParameter, units_natAbs, !(D.nat_lt_of_hasLogBound : 2 * D.h₂ ^ 2 + D.h₂ < D.w _ _)]
src/New/Rows/Separation.lean-42-
src/New/Rows/Separation.lean-43-/-- For a sign s, the number e_s: e₊ = m and e₋ = ⌊m/2⌋. -/
```

### 3.3 La première déclaration qui fabrique un `IsRowType` : `exists_isFitFamily`

Le choix est expliqué au §8. Les citeurs de `IsRowType.mk` sont, dans l'ordre alphabétique : `IsRowType` (la structure elle-même), `exists_isFitFamily`, puis `isRowType_auxPair`.

**Nom donné : `exists_isFitFamily` ; nom trouvé : `exists_isFitFamily`** — sorte `thm`, module `New.Selmer.FitTwistsExist`, fichier `src/New/Selmer/FitTwistsExist.lean`, lignes 20–65.

`#check` (coupé à 40 lignes) :
```lean
exists_isFitFamily {P : Parameters} (D : Data P) : ∃ θ, D.IsFitFamily θ
```
Commentaire de documentation :
```
All data D have m-fold twists ϑ_ι, one for each prime ℓ and isomorphism ι: ℂ ≅ ℚ̄_ℓ, such that
the family (ϑ_ι^n) is fit (`Data.IsFitFamily`) for 1 ≤ n ≤ m.

A twist with few congruences for each prime. 
```
Source (énoncé et preuve, 46 lignes) :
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
   53      exacts [⟨add_halves D.B₀ ▸ add_le_add D.le_of_hasLogBound D.le_of_hasLogBound,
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

`#comparaisons exists_isFitFamily` : **7 applications, 3 retenues** ; déclarations parcourues : 90.

Applications retenues (3 recopiées sur 3), numérotées dans l'ordre de toutes les applications :

Application 1 sur 7 :
```
@@APP Data.nat_le_of_hasLogBound	dans exists_isFitFamily	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (1 car.) 1
  G  = (3 car.) D.m
  l  = (29 car.) if true = true then ↑1 else 0
  l' = (42 car.) D.logX / 2 + if false = true then 2 else 0
```
Application 3 sur 7 :
```
@@APP Data.le_of_hasLogBound	dans exists_isFitFamily	retenue : oui	instance de m : oui	F ou G cite m : non	F ou G cite ϱ : non
  F  = (258 car.) ↑D.h₂ ^ 27 *
  (Real.log ↑Data.chosenGroupOrder + 1 / 2 / (1 / 2) ^ 2 +
    Real.log
      (2 ^ (4 * (D.cycloConductor + D.t + 3) ^ 27) *
        (2 ^ (2 * numInfPlaces D.E) * (NumberField.rootDiscr D.E ^ numInfPlaces D.E) ^ 2) ^ (2 * numInfPlaces D.E + 1)))
  G  = (8 car.) D.B₀ / 2
  l  = (2017 car.) ↑27 * (40 * D.logX + if true = true then 25 else 0) +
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
                ((if true = true then ↑2 else 0) +
                  ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
                    (max (99 + Real.log D.logB)
                        (max ((if true = true then 12 else 10) * D.logX)
                            (-((if false = true then 12 else 10) * D.logX)) -
                          99 * D.logB) +
                      1))) +
              if true = true then 1 else 0)) +
        if true = true then 1 else 0) +
    if true = true then 1 else 0)
  l' = (292 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)) +
  -if true = true then 2 else 0
```
Application 4 sur 7 :
```
@@APP Data.le_of_hasLogBound	dans exists_isFitFamily	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (206 car.) 4 *
  (↑D.f *
    (10 ^ 6 *
      (↑D.m / ↑D.k *
        (↑D.b₁ * Real.log ↑D.gProd +
          Real.log (↑(2 * D.b₁).factorial * ((↑D.b₁ + 30 * ↑D.h₂ ^ 3) ^ (30 * D.h₂ ^ 3 + 30 * D.h₂ ^ 3)) ^ D.h₂ ^ 3)))))
  G  = (8 car.) D.B₀ / 2
  l  = (2114 car.) (if true = true then 4 else 0) +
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
                                ((if true = true then 30 else 0) + ↑3 * (40 * D.logX + if true = true then 25 else 0)) +
                              if true = true then 1 else 0)
                            (-(max (D.logB + if false = true then 2 else -2)
                                  ((if false = true then 30 else 0) +
                                    ↑3 * (40 * D.logX + if false = true then 25 else 0)) +
                                if false = true then 1 else 0)) -
                          99 * D.logB) +
                      1))) +
              if true = true then 1 else 0) +
          if true = true then 1 else 0))))
  l' = (292 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) +
        (D.logB + D.logX + if false = true then 1 else 0) +
      ↑3 * Real.log D.logB +
    -((D.logX / 2 + if true = true then 2 else 0) + (5 * D.logX + if true = true then 3 else -2)) +
  -if true = true then 2 else 0
```
**En plus**, `#comparaisons` sur les deux déclarations suivantes :

| déclaration | applications | retenues | déclarations parcourues |
|-|-|-|-|
| `exists_isFitFamily` | 7 | 3 | 90 |
| `isRowType_auxPair` | 3 | 0 | 17 |
| `IsLabelledColumn.isRow` | 2 | 1 | 55 |

La retenue de `IsLabelledColumn.isRow` :

`#comparaisons IsLabelledColumn.isRow` : **2 applications, 1 retenues** ; déclarations parcourues : 55.

Applications retenues (1 recopiées sur 1), numérotées dans l'ordre de toutes les applications :

Application 2 sur 2 :
```
@@APP Data.nat_lt_of_hasLogBound	dans IsLabelledColumn.isRow	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (19 car.) D.m * (4 * D.r + 2)
  G  = (7 car.) 2 ^ D.s
  l  = (200 car.) (D.logX / 2 + if true = true then 2 else 0) +
  (max ((if true = true then ↑4 else 0) + (5 * D.logX + if true = true then 3 else 0)) (if true = true then ↑2 else 0) +
    if true = true then 1 else 0)
  l' = (50 car.) ↑22 * (D.logX / 2 + if false = true then 2 else 0)
```
Fiches de ces deux déclarations, avec leur source :

**Nom donné : `isRowType_auxPair` ; nom trouvé : `isRowType_auxPair`** — sorte `thm`, module `New.Rows.Separation`, fichier `src/New/Rows/Separation.lean`, lignes 32–41.

`#check` (coupé à 40 lignes) :
```lean
isRowType_auxPair {P : Parameters} {D : Data P} {j : ℕ} (hj : j ∈ D.LiftIndex) :
  IsRowType D D.r D.t fun σ =>
    Multiset.map
      (fun q =>
        ↑D.t / 2 -
          ↑(cmSign σ) * (D.rowParameter (NumberField.InfinitePlace.mk σ) q + ↑(D.w j (NumberField.InfinitePlace.mk σ))))
      (Multiset.range D.r)
```
Commentaire de documentation :
```
For 1 ≤ j ≤ m, the multisets of the r integers ⌊t/2⌋ − sgn(σ)(ς_q + w_j), 0 ≤ q < r, at the
embeddings σ satisfy the jump conditions `IsRowType` for (r, t); sgn is 1 on the CM
type, else −1. 
```
Source (énoncé et preuve, 10 lignes) :
```lean
   32  /-- For 1 ≤ j ≤ m, the multisets of the r integers ⌊t/2⌋ − sgn(σ)(ς_q + w_j), 0 ≤ q < r, at the
   33  embeddings σ satisfy the jump conditions `IsRowType` for (r, t); sgn is 1 on the CM
   34  type, else −1. -/
   35  lemma isRowType_auxPair {j} (hj : j ∈ D.LiftIndex) : IsRowType D D.r D.t fun σ ↦ (Multiset.range
   36    D.r).map fun q ↦ D.t / 2 - cmSign σ * (D.rowParameter (.mk σ) q + D.w j (.mk σ)) := by
   37    use ⟨D.nat_le_of_hasLogBound, .refl⟩, .refl, ⟨j, hj.2, by simpa using fun σ p _ ↦ by grind
   38      [rowParameter, units_natAbs, (mul_le_mul_left (by grind : p + 2 - D.k + j < D.t) D.h).trans
   39      (D.nat_le_of_hasLogBound (B := D.h₂ ^ 2))]⟩, fun σ ↦ (mul_le_mul' (?_ : _ ≤ D.r + 1 - D.k)
   40      D.k_le_r).trans (by grind), fun σ ↦ ?_ <;> induction D.r <;> simp_all [countP_cons] <;> grind
   41      [rowParameter, units_natAbs, !(D.nat_lt_of_hasLogBound : 2 * D.h₂ ^ 2 + D.h₂ < D.w _ _)]
```

**Nom donné : `IsLabelledColumn.isRow` ; nom trouvé : `IsLabelledColumn.isRow`** — sorte `thm`, module `New.Selmer.LabelledColumns`, fichier `src/New/Selmer/LabelledColumns.lean`, lignes 64–125.

`#check` (coupé à 40 lignes) :
```lean
IsLabelledColumn.isRow {ℓ : ℕ} [hp : ThePrime ℓ] {P : Parameters} {D : Data P} {r n : Type} [Fintype r] [Fintype n]
  [PadicIso ℓ] {O : AuxPair D.E r n} {ϑ : D.Twist} {c : (i : O.ChosenIndex) → Polynomial (ResField (O.chosenPlace i))}
  (hc : IsApt O c ϑ) {R : GalRep ℓ D.E r} {k : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ}
  (h : IsLabelledColumn O k J (twistedLabel O c) ∅ R) (hJ : IsRowType D (Fintype.card r) k J) : IsRow D k J R
```
Commentaire de documentation :
```
For apt labels c, a labelled column R of rank r with the twisted labels of c, empty
extra level, and jumps satisfying `IsRowType` is a row (`IsRow`) for k and
these jumps. 
```
Source (énoncé et preuve, 62 lignes) :
```lean
   64  /-- For apt labels c, a labelled column R of rank r with the twisted labels of c, empty
   65  extra level, and jumps satisfying `IsRowType` is a row (`IsRow`) for k and
   66  these jumps. -/
   67  lemma IsLabelledColumn.isRow (hc : IsApt O c ϑ) {R k J} (h :
   68    IsLabelledColumn (m := r) O k J (twistedLabel O c) ∅ R)
   69    (hJ : IsRowType D (card r) k J) : IsRow D k J R := (D.g_injective.exists_ne ℓ).elim fun l hl ↦ by
   70    choose i L g using hc.exists_primitive l
   71    obtain ⟨⟨_, n, p, d⟩, ⟨A, B, -⟩, ⟨G, v, S⟩, hA, hℓ, j, ⟨J, hj⟩, b⟩ := (by grind [Parameters,
   72      Nat.prime_two, Nat.prime_five] : ∃ p ≠ ℓ, p.Prime ∧ p ∣ P.N₀ * P.d),
   73      (D.range_chosen.ge (isChosen_chosenPlace hc.1 i).1).choose_spec ▸ D.dvd_card_resField_sub_one _,
   74      isChosen_chosenPlace hc.1 i, (O.chosenPlace i).isPlaceOver_placeOver,
   75      hl ∘ (FinPlace.charP_quotient _ L).eq _ ∘ FinPlace.charP_quotient _, hc.tame_part_eq
   76    obtain ⟨⟨e, y, E, Y⟩ : ∃ e y, (∀ ξ, (twistedLabel O c i).aeval ξ = 0 → ξ ^ e =
   77      y ∧ ξ ^ (O.chosenPlace i).q ^ card r = ξ ∧ ∀ u, (Set.Iio (card r)).InjOn fun a ↦
   78      (ξ ^ (O.chosenPlace i).q ^ a) ^ ℓ ^ u) ∧ ∀ x, y ^ x = 1 → _ ∣ j * x, F, hv, ⟨s, H⟩, φ, hφ⟩ :=
   79      g.elim (fun ⟨R, h⟩ ↦ have z@⟨L, I, y, h⟩ := h.scaleRoots _ (charName_pow_eq_one
   80        (by simp [b ▸ D.omega_zpow_mul_pow_eq_one j v])) B
   81      z.isPrimitiveRoot_prod_roots.2.imp fun _ N ↦ ⟨_, fun x o ↦ ⟨N x (mem_aroots.2 ⟨I.ne_zero,
   82        o⟩), by rw [← card_ResField, root_pow_card_pow_eq_self_iff I o, L.2.2.1], fun a _ _ _ _ _ ↦ by
   83      apply frobenius_conj_pow_injOn a A (R.trans D.r_pow.choose_spec ▸ h.2) hp.out <;> grind
   84        [card_ResField, pow_right_comm, exists_pow_card_pow_eq_of_root I o]⟩,
   85        (z.isPrimitiveRoot_prod_roots.1.2 · · |> B.trans |> dvd_of_mul_left_dvd |>.mul_left _)⟩)
   86      (fun _ ↦ ⟨1, by simp [MulEquiv.map_eq_one_iff, *, twistedLabel, ← card_ResField, ← map_pow,
   87      ← C_1, -map_one, FiniteField.pow_card, pow_mul, ← D.orderOf_ω G, orderOf_dvd_iff_pow_eq_one,
   88      ← Units.val_pow_eq_pow_val]⟩), (h.local_conditions _ nofun hA).1,
   89      hA.valuation_natCast_eq_one_iff.2 hℓ,
   90      (exists_isTameExponent _ hA _).1.imp fun _ t ↦ h.labelled t, hA.exists_isFrob (AbsGal D)
   91    obtain ⟨ζ, z⟩ := IsAlgClosed.exists_root (R s).1.charpoly (by simp; grind)
   92    obtain ⟨ξ, ⟨-, hξ⟩, rfl⟩ := by simpa using isRoot_of_isRoot_charpoly (H.1 hv) z
   93    have o := ((hc.isLabel i).scaleRoots _).root_pow_eq_one hξ
   94    simp_rw [Set.InjOn, ← IsFaithfulMulChar.injective.eq_iff, ← ιℓ.injective.eq_iff, map_pow,
   95      map_one] at *
   96    obtain ⟨o, T⟩ := isOfFinOrder_iff_pow_eq_one.2 ⟨_, by simp, o.1⟩,
   97      F.aeval_eq_zero_of_roots hv s.2 H
   98    refine ⟨h.1, hJ, ?r, (?r _ ⟨S, hℓ⟩ hA).elim fun _ ⟨M, _, v, w, _⟩ ↦ (CoeffRing.eventually_mem
   99      o.norm_eq_one.le).mono fun _ h _ a ↦ (a.span_eq_top_of_tame_pair (ζ := ⟨_, h⟩) ((hA.tame_inertia
  100      R (F.1 hv) v (by simpa using w) s).2 _ _ hφ).symm (fun _ p _ q n ↦ norm_pow_sub_pow_eq_one o _ _
  101      (n ∘ (E ξ hξ).2.2 · p q)) z (by simpa +contextual [E] using (T (X ^ (O.chosenPlace i).q ^ card
  102      r - X) :))).imp_right (.rec (⟨_, l, ·, by simp [hφ.cycChar_eq ℓ hv, D.q_eq_g L], ·⟩)), _, ⟨_,
  103      ⟨S, hℓ⟩, _, hA, (s ^ e).2⟩, _, by simpa +contextual [E] using (T (X ^ e - C (ιℓ (faithfulChar _
  104      y))) :), fun a t U ↦ by simpa [pow_mul, *] using norm_pow_sub_pow_eq_one o (e * _ * t) 0
  105                                fun c f ↦ (Nat.le_of_dvd (mul_pos J U.1) ((Nat.coprime_pow_primes _
  106      (a + c) p out n).dvd_mul_right.1 (by grw [d, mul_assoc, ← Y _ (by simpa [pow_mul, pow_add,
  107      pow_right_comm, *] using f), Parameters.Mω, ← le_self_add]))).not_gt (by
  108      grw [hj, U.2, hc.rank_le.1, ← p.two_le]; use D.nat_lt_of_hasLogBound)⟩
  109    rintro w ⟨⟨i, b⟩, v⟩ A a
  110    choose s t _ _ d H using exists_inertia_eigenvalues r hc b a 0; simp at d H
  111    refine ⟨s, _, t, ?_, fun t c ↦ by simpa +contextual [d t c] using
  112      ((h.local_conditions _ nofun a).1.aeval_eq_zero_of_roots (a.valuation_natCast_eq_one_iff.2 v) c
  113      (H t c h).1 (X ^ (D.g i ^ (card r).factorial - 1) - 1) :), fun b ↦ ?_⟩
  114    simp [↓a.valuation_natCast_eq_one_iff, ← algebraMap_ResField_eq_zero, ← D.q_eq_g b,
  115      ← card_ResField]
  116    grw [(by simpa using (det_aeval_neg_eq_prod_roots (R (idOrConjInv b s)).1 (-X - 1) :) :),
  117      apply_prod_le_sum_map _ _ (by simp [ellVal]) (@ellVal_mul_le _ _),
  118      sum_map_le_sum_map ellVal (fun _ ↦ crudeUnit ℓ D) (forall_mem_map_iff.2 fun x u ↦ ?_)]
  119    simp [card_roots_eq_natDegree]
  120    choose b _ j u e using
  121      d s s.2 x (by simpa using ((isRoot_of_isRoot_charpoly · (isRoot_of_mem_roots u))
  122      (b.rec (·.2.1 (by simpa [a.conjPlace_star.valuation_natCast_eq_one_iff]))
  123      (·.1.1 (a.valuation_natCast_eq_one_iff.2 v)) (H s s.2 h))))
  124    grw [← ellVal_le_crudeUnit D ℓ i (u.imp_right D.nat_le_of_hasLogBound.trans'), ellVal_le_ellVal]
  125    simpa using norm_natCast_le_norm_sub_of_pow_eq_one e (one_pow _) (b rfl)
```

## 5. Étape 4 : trois phrases vérifiées par Lean

`<volume>/appoint/enonces/Riemann.lean` contient le texte de la marche à suivre, recopié tel quel. Lean le lit par `lake env lean`, volume en lecture seule, sans rien reconstruire. Il l'accepte au **premier essai**, sans aucun changement.

Texte final du fichier, identique au texte proposé (`cmp` avec la copie `Riemann_essai1.lean` : identiques) :
```lean
import Main

namespace Dossier

/-- Aucun zéro trivial n'a une partie réelle strictement positive. -/
theorem pas_trivial (s : ℂ) (hs : 0 < s.re) : ¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1) := by
  rintro ⟨n, rfl⟩
  have h : (-2 * ((n : ℂ) + 1)).re = -2 * ((n : ℝ) + 1) := by simp
  rw [h] at hs
  have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  linarith

/-- La fonction ζ n'a aucun zéro à droite de la droite critique. -/
theorem zeta_sans_zero_a_droite (s : ℂ) (hs : 1 / 2 < s.re) : riemannZeta s ≠ 0 := by
  intro h0
  have h1 : s ≠ 1 := by
    rintro rfl
    exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
  have := riemannZeta_eq_zero_re s h0 (pas_trivial s (by linarith)) h1
  linarith

/-- Tout zéro de ζ de partie réelle strictement positive est sur la droite critique. -/
theorem zeros_de_zeta_sur_la_droite (s : ℂ) (h0 : riemannZeta s = 0) (hs : 0 < s.re) : s.re = 1 / 2 := by
  have h1 : s ≠ 1 := by
    rintro rfl
    exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
  exact riemannZeta_eq_zero_re s h0 (pas_trivial s hs) h1

/-- Les zéros de ζ sont les zéros triviaux et des points de la droite critique, rien d'autre. -/
theorem zeros_de_zeta (s : ℂ) (h0 : riemannZeta s = 0) :
    (∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) ∨ s.re = 1 / 2 := by
  by_cases ht : ∃ n : ℕ, s = -2 * ((n : ℂ) + 1)
  · exact Or.inl ht
  · have h1 : s ≠ 1 := by
      rintro rfl
      exact riemannZeta_ne_zero_of_one_le_re (by simp) h0
    exact Or.inr (riemannZeta_eq_zero_re s h0 ht h1)

#print axioms zeta_sans_zero_a_droite
#print axioms zeros_de_zeta_sur_la_droite
#print axioms zeros_de_zeta

end Dossier
```
Sortie de Lean, en entier (`<volume>/journaux/enonces_riemann_essai1.log`) :
```
'Dossier.zeta_sans_zero_a_droite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.zeros_de_zeta_sur_la_droite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.zeros_de_zeta' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0

real	0m5,539s
user	0m0,038s
sys	0m0,036s
```
Ni erreur ni avertissement. Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide` (`grep` : aucune ligne). Les trois `#print axioms` donnent `propext`, `Classical.choice` et `Quot.sound`, sans `sorryAx`.

| énoncé | verdict |
|-|-|
| `Dossier.zeta_sans_zero_a_droite` | accepté |
| `Dossier.zeros_de_zeta_sur_la_droite` | accepté |
| `Dossier.zeros_de_zeta` | accepté |

Le lemme d'appui `Dossier.pas_trivial` est accepté lui aussi : Lean ne signale rien. Le fichier n'a pas de `#print axioms` pour lui (voir §8).

## 6. Étape 5 : pour finir

Dossier vérifié (`<volume>/journaux/enonces_etape5.log`, volume entier en lecture seule) :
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
user	0m0,040s
sys	0m0,036s
```
Copie, hors du conteneur, sans rien changer (`sortie_etape5.txt`) :
```
taille (du -sb) : 15078128659 octets ; du -sh : 15G
diff -rq des deux src :
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
La liste est celle attendue : seul `New/Data/Magnitudes.lean` diffère. La taille est la même que les fois précédentes, à l'octet près (15 078 128 659 octets).

## 7. Programmes et fichiers d'appoint

- `<volume>/appoint/enonces/Enonces.lean` : le préambule de `Arrondi.lean` sans changement (jusqu'à la commande `#comparaisons` comprise), la commande ajoutée `#appuisLog`, puis les appels des étapes 1 à 3 et un `#print`. Journal `enonces_lean.log`.
- `<volume>/appoint/enonces/Riemann.lean` : étape 4. Journal `enonces_riemann_essai1.log`.
- Hors du conteneur, dans `<travail>/` :
  - `chercher_noms.py` et `citeurs.py`, repris tels quels ;
  - `grep_isRowType.txt`, la sortie de l'étape 3.2 ;
  - `Riemann_essai1.lean`, la copie de l'essai ;
  - `ecrire_rapport.py`, qui assemble ce rapport.
- Lanceur : `verifie_ro.sh`, celui des fois précédentes.

Texte de la commande ajoutée `#appuisLog` :
```lean
/-- `#appuisLog n` (ajout pour l'étape 2.6) : même parcours que `#appuis` ; un appui est gardé si son
énoncé (le type) cite directement `Real.log`. -/
elab "#appuisLog " id:ident : command => liftTermElabM do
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
    if ci.type.getUsedConstants.contains ``Real.log then
      gardes := gardes.push s!"@@APPUI {c}\n{← fiche c}"
  logInfo m!"@@DECLLOG {n} : appuis directs écrits à la main {tous.size} ; énoncé citant Real.log {gardes.size} ; déclarations parcourues {vus.size}\n@@LISTE {tous.toList}\n{"\n".intercalate gardes.toList}\n@@FINDECL"
```

## 8. Ce qui n'a pas été fait, écarts, surprises

- **Ce qui n'a pas été fait.** Rien de ce que demande la marche à suivre n'a été sauté. L'étape 1.7 ne s'appliquait pas, puisque l'énoncé cite `D.m` et `D.ϱ` (voir l'étape 1.7). Les lignes qu'elle vise sont quand même recopiées, en plus.
- **Écart : choix de l'étape 3.3.** Il faut y prendre « la première déclaration trouvée ». J'ai pris le premier citeur de `IsRowType.mk` dans l'ordre alphabétique de `citeurs.py`, la structure `IsRowType` elle-même mise à part. C'est `exists_isFitFamily`. Sa source ne contient ni `IsRowType` ni `card_low_le` en toutes lettres, et la recherche de l'étape 3.2 ne la trouve pas. Le citeur suivant est `isRowType_auxPair`, que la recherche trouve. Pour les deux citeurs suivants (`isRowType_auxPair`, puis `IsLabelledColumn.isRow`, seul citeur de `IsRow.mk` hors de la structure), `#comparaisons` a aussi été lancé. Leurs nombres sont donnés en plus, et leurs retenues recopiées.
- **Écart : étape 4.** Le fichier a été recopié tel quel. Il ne contient pas de `#print axioms` pour le lemme d'appui `pas_trivial`, et je n'en ai pas ajouté. Ses axiomes sont compris dans ceux des trois énoncés qui l'utilisent.
- **Écart : commande ajoutée.** Pour l'étape 2.6, j'ai ajouté au fichier d'appoint une commande `#appuisLog`. C'est `#appuis` à une différence près : un appui est gardé si son énoncé cite directement `Real.log`, au lieu des huit constantes. `#comparaisons` et le reste du préambule de `Arrondi.lean` sont recopiés sans changement.
- **Surprise : `#comparaisons Data.gaugeLe_Bmu_at_N` donne 0 application.** Sur 57 déclarations parcourues, aucune des quatre règles n'est appliquée. Mais l'énoncé lui-même contient m et ϱ : la conclusion vaut `N ^ (3 * m * f * b)` et l'hypothèse porte sur `F ^ (ϱ + 1)`. La ligne 122 de sa preuve cite `Data.m_eq_two_mul_varrho_add_two`.
- **Surprise : `#comparaisons crystalline_defect_le` donne aussi 0 application.** Le lemme ne parle pas de `Data` : son `m` est une variable `m : ℕ`.
- **Surprise : à l'étape 2.6, aucun appui.** Sur les 80 appuis directs écrits à la main de `crystalline_defect_le`, aucun n'a un énoncé qui cite `Real.log`. L'hypothèse `hm` ne sert qu'à la ligne 31, où elle est passée à `grw` pour établir `ℓ.log H < m`.
- **Surprise : `IsRowType` est l'un des citeurs de `IsRowType.mk`.** La structure figure parmi les citeurs de son propre constructeur, et de même pour `IsRow`. C'est ce que donne `graphe.tsv`. Je l'ai laissé dans la liste.
- **Le fichier de consignes en double.** Le dossier de téléchargement contient deux exemplaires de la marche à suivre, l'un suffixé « (1) ». Ils sont identiques octet pour octet (`cmp`) ; j'ai suivi le premier.

Ce rapport recopie deux énoncés, les comparaisons de tailles que Lean fait dans leurs preuves, et les réponses de Lean à trois phrases. Il ne dit pas pourquoi le ½ est le bon exposant.
