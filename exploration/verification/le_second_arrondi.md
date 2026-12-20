# Le second arrondi, et ce qui reste à voir des quatre contraintes

Rapport écrit le 20 décembre 2026 en suivant `afficher_le_second_arrondi_pour_claude_code.md`. Tout s'est fait dans le dossier vérifié, en lecture seule : rien n'a été reconstruit et la copie n'a pas été touchée.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/arrondi_etape0.log`) :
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

real	1m17,605s
user	0m0,061s
sys	0m0,100s
```
- Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici en dépendent.
- Image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 de la vérification ; podman sans droits d'administrateur ; `--network none` à chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise (seules `HOME`, `ELAN_HOME`, `PATH`, `LEAN_NUM_THREADS=8` sont posées dans le conteneur) ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `taskset -c 0-7`. Le volume entier est monté **en lecture seule** à chaque lancement (`verifie_ro.sh`). Rien n'a été téléchargé ni tiré.
- Toutes les lectures Lean se font par `lake env lean <fichier d'appoint>` : rien n'est reconstruit. Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/arrondi/`. Dans les messages de Lean, le point de montage du volume dans le conteneur est lui aussi écrit `<volume>/`.
- **Hors du conteneur**, en lecture seule : la recherche des noms et les citeurs dans `graphe.tsv`, la lecture des sources pour les extraits, la taille et le `diff -rq` de la copie (programmes au §7).
- Durées : étape 0 environ 1 min 40 s ; `Arrondi.lean` (toutes les commandes des étapes 1 à 3) 11 s, du premier coup ; étape 4 : trois essais de 14 s, 7 s et 5 s, moins de deux minutes en tout avec l'écriture, sous le plafond de quinze minutes ; étape 5 environ 1 min 30 s.

**Fiches, citeurs** : mêmes règles que la dernière fois. La fiche donne le `#check` coupé à quarante lignes (plus le `#print` pour une définition), le commentaire, et la source en entier jusqu'à cent cinquante lignes. Les citeurs sont les déclarations écrites à la main qui citent directement le nom, d'après `graphe.tsv`. Noms cherchés tels quels puis par le dernier composant (`chercher_noms.py`, `sortie_noms.txt`).

**`#comparaisons`** : la commande de `les_cinq_comparaisons.md` (même parcours, mêmes quatre règles, mêmes positions d'arguments), avec les trois changements demandés. La coupe passe à 4 000 caractères. Elle affiche trois indicateurs :

1. « instance de m » : une des deux instances cite directement `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue` ;
2. « F ou G cite m » : `Data.m` est parmi les `getUsedConstants` de `F` ou de `G` ;
3. « F ou G cite ϱ » : même règle avec `Data.ϱ`.

Une application est **retenue** si l'un des trois vaut oui. Texte au §7.

## 2. Étape 1 : le second arrondi

### 1.1 Toutes les applications

`#comparaisons Data.depth_indicator_jet` : **3 applications, 1 retenues** ; déclarations parcourues : 133.

Application 1 :
```
@@APP Data.le_of_hasLogBound	dans Data.depth_indicator_jet	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (181 car.) Real.log
    (↑D.gProd ^ (2 * (D.f * 12)) *
      (((↑⌈2 * D.b⌉₊ + ↑⌈60 * D.b / ↑D.k⌉₊) ^ ⌈60 * D.b / ↑D.k⌉₊) ^ 2) ^ Fintype.card D.Φ) +
  12 * (P.c * (↑P.N₀ * ↑(towerDeg D.s)) ^ 2)
  G  = (24 car.) ↑D.f * ↑D.m / ↑D.k * D.b
  l  = (2826 car.) max
    (max
        ((if true = true then ↑2 else 0) +
            ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) + if true = true then ↑12 else 0) +
          (max (99 + Real.log D.logB)
              (max ((if true = true then 22 else 20) * D.logB) (-((if false = true then 22 else 20) * D.logB)) -
                99 * D.logB) +
            1))
        ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
          ((if true = true then ↑2 else 0) +
            ((if true = true then
                max ((if true = true then 60 else 0) + D.logB + -(5 * D.logX + if false = true then 3 else -2)) 0 +
                  if true = true then 1 else 0
              else (if true = true then 60 else 0) + D.logB + -(5 * D.logX + if false = true then 3 else -2)) +
              (max (99 + Real.log D.logB)
                  (max
                      (max
                          (if true = true then
                            max ((if true = true then 2 else 0) + D.logB) 0 + if true = true then 1 else 0
                          else (if true = true then 2 else 0) + D.logB)
                          (if true = true then
                            max
                                ((if true = true then 60 else 0) + D.logB +
                                  -(5 * D.logX + if false = true then 3 else -2))
                                0 +
                              if true = true then 1 else 0
                          else
                            (if true = true then 60 else 0) + D.logB + -(5 * D.logX + if false = true then 3 else -2)) +
                        if true = true then 1 else 0)
                      (-(max
                            (if false = true then
                              max ((if true = true then 2 else 0) + D.logB) 0 + if true = true then 1 else 0
                            else (if false = true then 2 else 0) + D.logB)
                            (if false = true then
                              max
                                  ((if true = true then 60 else 0) + D.logB +
                                    -(5 * D.logX + if false = true then 3 else -2))
                                  0 +
                                if true = true then 1 else 0
                            else
                              (if false = true then 60 else 0) + D.logB +
                                -(5 * D.logX + if true = true then 3 else -2)) +
                          if false = true then 1 else 0)) -
                    99 * D.logB) +
                1)))) +
      if true = true then 1 else 0)
    ((if true = true then 12 else 0) +
      (Real.log D.logB +
        ↑2 * ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0)))) +
  if true = true then 1 else 0
  l' = (179 car.) (11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0) + (D.logX / 2 + if false = true then 2 else 0) +
    -(5 * D.logX + if true = true then 3 else -2) +
  D.logB
```
Application 2 :
```
@@APP Data.le_of_hasLogBound	dans Data.depth_indicator_jet	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (82 car.) (↑P.d * (↑P.N₀ * ↑(towerDeg D.s))) ^ 6 * (↑(Fintype.card D.Φ) * (2 * D.b) * 3 + 1)
  G  = (8 car.) ↑D.gProd
  l  = (377 car.) ↑6 *
    ((if true = true then ↑P.d else 0) +
      ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0))) +
  (max
      ((11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0) +
          ((if true = true then 2 else 0) + D.logB) +
        if true = true then 3 else 0)
      0 +
    if true = true then 1 else 0)
  l' = (42 car.) (if false = true then 22 else 20) * D.logB
```
Application 3 :
```
@@APP Data.le_of_hasLogBound	dans Data.depth_indicator_jet	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (30 car.) D.nominalWeight x.1 + D.x ^ 42
  G  = (11 car.) ↑(D.b₂ ^ 2)
  l  = (96 car.) max (D.logB + if true = true then 1 else -D.logX₁) (↑42 * D.logX) + if true = true then 1 else 0
  l' = (64 car.) ↑2 * (D.logB - D.logX₁ + D.logX + if false = true then 2 else 0)
```
### 1.2 Celle dont G vaut f·m/k·b

C'est l'**application 1** (la seule retenue) : règle `Data.le_of_hasLogBound`, dans `Data.depth_indicator_jet` lui-même. Lean affiche `G` exactement ainsi : `↑D.f * ↑D.m / ↑D.k * D.b`. Les trois indicateurs valent oui, oui, non. Son `F`, tel que Lean l'affiche :
```lean
Real.log
    (↑D.gProd ^ (2 * (D.f * 12)) *
      (((↑⌈2 * D.b⌉₊ + ↑⌈60 * D.b / ↑D.k⌉₊) ^ ⌈60 * D.b / ↑D.k⌉₊) ^ 2) ^ Fintype.card D.Φ) +
  12 * (P.c * (↑P.N₀ * ↑(towerDeg D.s)) ^ 2)
```
Les `G` des deux autres applications sont `↑D.gProd` et `↑(D.b₂ ^ 2)`.

### 1.3 Les lignes 39 à 48

Bornes de la déclaration aujourd'hui : `src/New/Rows/GluedFormTheta.lean`, lignes 27–143 (inchangées par rapport à 27–143).

```lean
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
```
La ligne 48 contient `simpa using D.le_of_hasLogBound`. Les lignes 46–47 citent `ascFactorial_le_pow_add`, `nominalWeight_add_le` et `floor_le_ceil`.

### 1.4 Le lemme de Mathlib

`Nat.ascFactorial_le_pow_add` — module **`Mathlib.Data.Nat.Factorial.Basic`**, lignes 295–300 du fichier de Mathlib. `#check` :
```lean
Nat.ascFactorial_le_pow_add (n k : ℕ) : (n + 1).ascFactorial k ≤ (n + k) ^ k
```
Commentaire de documentation : (aucun).

## 3. Étape 2 : l'autre facteur

Les quatre noms sont trouvés par leur dernier composant, un seul candidat chacun ; les trois premiers vivent sous `Parameters.`.

**Nom donné : `exists_intVacuum_ne_zero` ; nom trouvé : `Parameters.exists_intVacuum_ne_zero`** — sorte `thm`, module `New.Curve.IntegralVacuum`, fichier `src/New/Curve/IntegralVacuum.lean`, lignes 97–98.

`#check` (coupé à 40 lignes) :
```lean
Parameters.exists_intVacuum_ne_zero {P : Parameters} {s : ℕ} {n : Type} [Fintype n] {ε : n → ℤˣ} {V : Space (P.E s) n ε}
  [V.IsStd] : ∃ x, (Parameters.intVacuum V) (finVec x) ≠ 0
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 2 lignes) :
```lean
   97  lemma Parameters.exists_intVacuum_ne_zero : ∃ x, intVacuum V (finVec x) ≠ 0 := by
   98    simpa [intVacuum] using norm_dataInner_le (f := V.vacElem) (M := 0).mt
```

**Nom donné : `norm_intVacuum_le` ; nom trouvé : `Parameters.norm_intVacuum_le`** — sorte `thm`, module `New.Curve.IntegralVacuum`, fichier `src/New/Curve/IntegralVacuum.lean`, lignes 74–80.

`#check` (coupé à 40 lignes) :
```lean
Parameters.norm_intVacuum_le {P : Parameters} {s : ℕ} {n : Type} [Fintype n] {ε : n → ℤˣ} {V : Space (P.E s) n ε}
  [V.IsStd] {x : n → 𝔸f (P.E s)} (σ : Gal(ℂ/↥P.K)) :
  ‖σ ((Parameters.intVacuum V) (finVec x))‖ ≤ Real.exp (↑⋯.choose * ↑(P.N₁ s) ^ 2) ^ Fintype.card n
```
Commentaire de documentation :
```
For a standard space V of rank |n|, a finite adelic vector x and σ ∈ Aut(ℂ/K):
|σ(κ₀^{|n|}·vac(x))| (x read in V_𝔸 by `finVec`) ≤ exp(C·N₁²)^{|n|}, with C the constant chosen from
`Parameters.exists_isJetConjugate_generator`. 
```
Source (énoncé et preuve, 7 lignes) :
```lean
   74  /-- For a standard space V of rank |n|, a finite adelic vector x and σ ∈ Aut(ℂ/K):
   75  |σ(κ₀^{|n|}·vac(x))| (x read in V_𝔸 by `finVec`) ≤ exp(C·N₁²)^{|n|}, with C the constant chosen from
   76  `Parameters.exists_isJetConjugate_generator`. -/
   77  lemma Parameters.norm_intVacuum_le {x} (σ : Gal(ℂ/K P)) : ‖σ (intVacuum V (finVec x))‖ ≤ .exp
   78      (P.exists_isJetConjugate_generator.choose * P.N₁ s ^ 2) ^ card
   79    n := by grw [intVacuum_finVec_eq_prod, map_prod, norm_prod, vacuumScale,
   80    ((P.exists_isJetConjugate_generator.choose_spec s).choose_spec _).1.choose_spec.2.2]; simp
```

**Nom donné : `intVacuum` ; nom trouvé : `Parameters.intVacuum`** — sorte `def`, module `New.Curve.IntegralVacuum`, fichier `src/New/Curve/IntegralVacuum.lean`, lignes 48–49.

`#print` (coupé à quarante lignes) :
```lean
def Parameters.intVacuum.{u_1} : {P : Parameters} →
  {s : ℕ} → {n : Type u_1} → [inst : Fintype n] → {ε : n → ℤˣ} → (V : Space (P.E s) n ε) → 𝒮 V :=
fun {P} {s} {n} [Fintype n] {ε} V => P.vacuumScale s ^ Fintype.card n • V.vacElem
```
`#check` :
```lean
Parameters.intVacuum.{u_1} {P : Parameters} {s : ℕ} {n : Type u_1} [Fintype n] {ε : n → ℤˣ} (V : Space (P.E s) n ε) :
  𝒮 V
```
Commentaire de documentation :
```
The scaled vacuum θ° = κ₀^n·vac of V, with n the rank of V. 
```
Source (énoncé et preuve, 2 lignes) :
```lean
   48  /-- The scaled vacuum θ° = κ₀^n·vac of V, with n the rank of V. -/
   49  noncomputable def Parameters.intVacuum := P.vacuumScale s ^ card n • V.vacElem
```

**Nom donné : `Parameters.exists_algEquiv_norm_eq` ; nom trouvé : `Parameters.exists_algEquiv_norm_eq`** — sorte `thm`, module `New.Rows.MemberKernels`, fichier `src/New/Rows/MemberKernels.lean`, lignes 37–40.

`#check` (coupé à 40 lignes) :
```lean
Parameters.exists_algEquiv_norm_eq (P : Parameters) (σ : ℂ ≃+* ℂ) : ∃ σ', ∀ (z : ℂ), ‖σ z‖ = ‖σ' z‖
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 4 lignes) :
```lean
   37  lemma Parameters.exists_algEquiv_norm_eq (σ : ℂ ≃+* ℂ) : ∃ σ' : Gal(ℂ/P.K), ∀ z, ‖σ z‖ = ‖σ' z‖ :=
   38    (mk_eq_iff.1 (by
   39    subsingleton) : .domRestrict σ P.K = _ ∨ _).elim (⟨.ofRingEquiv <| RingHom.congr_fun ·, by tauto⟩)
   40    (⟨{ σ.trans starRingAut with commutes' := RingHom.congr_fun · }, by simp⟩)
```

## 4. Étape 3 : ce qui reste à voir des quatre vraies contraintes

### 3.1 Pertes permises au niveau N

`#comparaisons Data.exists_indexDvd_fourierOp_pow` : **1 applications, 1 retenues** ; déclarations parcourues : 63.

Application 1 :
```
@@APP Data.le_of_hasLogBound	dans Data.exists_indexDvd_fourierOp_pow	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : oui
  F  = (21 car.) ↑D.a * (↑D.ϱ + 1 + 1)
  G  = (21 car.) ↑D.k * 4 * ↑D.m * D.b
  l  = (179 car.) (D.logB + D.logX + if true = true then 1 else 0) +
  (max (max (D.logX / 2 + if true = true then 2 else -4) 0 + if true = true then 1 else 0) 0 +
    if true = true then 1 else 0)
  l' = (141 car.) ((5 * D.logX + if false = true then 3 else -2) + if false = true then 4 else 0) +
    (D.logX / 2 + if false = true then 2 else 0) +
  D.logB
```
**Nom donné : `Data.sum_height_mul_kappa_le` ; nom trouvé : `Data.sum_height_mul_kappa_le`** — sorte `thm`, module `New.Columns.ChainValuation`, fichier `src/New/Columns/ChainValuation.lean`, lignes 211–212.

`#check` (coupé à 40 lignes) :
```lean
Data.sum_height_mul_kappa_le {P : Parameters} (D : Data P) (τ : D.Φ) :
  ∑ h ∈ Finset.range (Fintype.card (D.X 0)), h * D.κ τ h ≤ D.a
```
Commentaire de documentation :
```
(aucun)
```
Source (énoncé et preuve, 2 lignes) :
```lean
  211  lemma sum_height_mul_kappa_le τ : ∑ h ∈ range (Fintype.card (D.X 0)), h * D.κ τ h ≤ D.a := by
  212    grind [sum_eq_ite 1, card_X, n, κ]
```

**Nom donné : `sum_tableauWeight` ; nom trouvé : `sum_tableauWeight`** — sorte `thm`, module `Lib.GLn.SchurModule.Hook`, fichier `src/Lib/GLn/SchurModule/Hook.lean`, lignes 23–26.

`#check` (coupé à 40 lignes) :
```lean
sum_tableauWeight {Φ : Type} {n : Φ → Type} {κ : Φ → ℕ → ℕ} [(τ : Φ) → Fintype (n τ)] (i : WeylIndexFam n κ) (τ : Φ) :
  ∑ a, tableauWeight i τ a = ∑ h ∈ Finset.range (rankAt n τ), h * κ τ h
```
Commentaire de documentation :
```
For a family i of chosen standard fillings and a place τ, the total number of entries of
i_τ, summed over all rows a, equals Σ_{h<|n_τ|} h·κ_τ(h). 
```
Source (énoncé et preuve, 4 lignes) :
```lean
   23  /-- For a family i of chosen standard fillings and a place τ, the total number of entries of
   24  i_τ, summed over all rows a, equals Σ_{h<|n_τ|} h·κ_τ(h). -/
   25  lemma sum_tableauWeight τ : ∑ a, tableauWeight i τ a = ∑ h ∈ range (rankAt n τ), h * κ τ h := by
   26    simp [sum_comm, sum_range, mul_comm]
```

### 3.2 Budgets de ligne

**Citeurs**

Citeurs de `block_defect_le_at_place` (`citeurs.py`, `graphe.tsv` ; `block_defect_le_at_place` présent dans `graphe.tsv` : oui) : **1**.

- `sum_blockLoss_le` (thm, `New.Selmer.RibetElement`)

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

Citeurs de `sum_blockLoss_le` (`citeurs.py`, `graphe.tsv` ; `sum_blockLoss_le` présent dans `graphe.tsv` : oui) : **1**.

- `ribet_columns` (thm, `New.Selmer.RibetElement`)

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

**`#comparaisons` sur les quatre lemmes**

| lemme | applications | retenues | déclarations parcourues |
|-|-|-|-|
| `block_defect_le_at_place` | 14 | 7 | 114 |
| `sum_blockLoss_le` | 0 | 0 | 34 |
| `ribet_columns` | 3 | 0 | 83 |
| `denominatorLe_rowBudget` | 2 | 0 | 94 |

#### `block_defect_le_at_place`

`#comparaisons block_defect_le_at_place` : **14 applications, 7 retenues** ; déclarations parcourues : 114.

Applications retenues (7 recopiées sur 7), numérotées dans l'ordre de toutes les applications :

Application 2 sur 14 :
```
@@APP Data.le_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (92 car.) 2 * (3 * (↑D.r ^ 2 * ((↑D.r + ↑D.t) * ↑D.r + 1) ^ 2) + 150 * (↑D.h₂ ^ 2 + 1 + 4 * ↑D.t + 1))
  G  = (43 car.) 10 ^ 6 * (↑D.m / ↑D.k * (↑D.b₁ * 1)) / ↑D.t
  l  = (862 car.) (if true = true then 2 else 0) +
  (max
      ((if true = true then 3 else 0) +
        (↑2 * (5 * D.logX + if true = true then 3 else 0) +
          ↑2 *
            (max
                ((max (5 * D.logX + if true = true then 3 else 0) (5 * D.logX + if true = true then 8 else 0) +
                    if true = true then 1 else 0) +
                  (5 * D.logX + if true = true then 3 else 0))
                0 +
              if true = true then 1 else 0)))
      ((if true = true then 150 else 0) +
        (max
            (max (max (↑2 * (40 * D.logX + if true = true then 25 else 0)) 0 + if true = true then 1 else 0)
                ((if true = true then 4 else 0) + (5 * D.logX + if true = true then 8 else 0)) +
              if true = true then 1 else 0)
            0 +
          if true = true then 1 else 0)) +
    if true = true then 1 else 0)
  l' = (243 car.) (↑6 * if false = true then 10 else 0) +
    ((D.logX / 2 + if false = true then 2 else 0) + -(5 * D.logX + if true = true then 3 else -2) +
      ((D.logB + if false = true then 2 else -2) + 0)) +
  -(5 * D.logX + if true = true then 8 else 0)
```
Application 3 sur 14 :
```
@@APP Data.nat_lt_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (102 car.) D.b₁ + (D.m * D.h + D.h₂) + 6 * (4 * D.t + (D.h₂ ^ 2 + 1)) + D.r ^ 2 * ((D.r + D.t) * D.r + 1) ^ 2 + 2
  G  = (5 car.) D.g n
  l  = (1278 car.) max
    (max
        (max
            (max (D.logB + if true = true then 2 else -2)
                (max ((D.logX / 2 + if true = true then 2 else 0) + (40 * D.logX + if true = true then 27 else 0))
                    (40 * D.logX + if true = true then 25 else 0) +
                  if true = true then 1 else 0) +
              if true = true then 1 else 0)
            ((if true = true then ↑6 else 0) +
              (max ((if true = true then ↑4 else 0) + (5 * D.logX + if true = true then 8 else 0))
                  (max (↑2 * (40 * D.logX + if true = true then 25 else 0)) (if true = true then ↑1 else 0) +
                    if true = true then 1 else 0) +
                if true = true then 1 else 0)) +
          if true = true then 1 else 0)
        (↑2 * (5 * D.logX + if true = true then 3 else 0) +
          ↑2 *
            (max
                ((max (5 * D.logX + if true = true then 3 else 0) (5 * D.logX + if true = true then 8 else 0) +
                    if true = true then 1 else 0) +
                  (5 * D.logX + if true = true then 3 else 0))
                (if true = true then ↑1 else 0) +
              if true = true then 1 else 0)) +
      if true = true then 1 else 0)
    (if true = true then ↑2 else 0) +
  if true = true then 1 else 0
  l' = (42 car.) (if false = true then 11 else 10) * D.logB
```
Application 4 sur 14 :
```
@@APP Data.nat_lt_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (102 car.) D.b₂ + (D.m * D.h + D.h₂) + 6 * (4 * D.t + (D.h₂ ^ 2 + 1)) + D.r ^ 2 * ((D.r + D.t) * D.r + 1) ^ 2 + 2
  G  = (5 car.) D.g n
  l  = (1296 car.) max
    (max
        (max
            (max (D.logB - D.logX₁ + D.logX + if true = true then 2 else 0)
                (max ((D.logX / 2 + if true = true then 2 else 0) + (40 * D.logX + if true = true then 27 else 0))
                    (40 * D.logX + if true = true then 25 else 0) +
                  if true = true then 1 else 0) +
              if true = true then 1 else 0)
            ((if true = true then ↑6 else 0) +
              (max ((if true = true then ↑4 else 0) + (5 * D.logX + if true = true then 8 else 0))
                  (max (↑2 * (40 * D.logX + if true = true then 25 else 0)) (if true = true then ↑1 else 0) +
                    if true = true then 1 else 0) +
                if true = true then 1 else 0)) +
          if true = true then 1 else 0)
        (↑2 * (5 * D.logX + if true = true then 3 else 0) +
          ↑2 *
            (max
                ((max (5 * D.logX + if true = true then 3 else 0) (5 * D.logX + if true = true then 8 else 0) +
                    if true = true then 1 else 0) +
                  (5 * D.logX + if true = true then 3 else 0))
                (if true = true then ↑1 else 0) +
              if true = true then 1 else 0)) +
      if true = true then 1 else 0)
    (if true = true then ↑2 else 0) +
  if true = true then 1 else 0
  l' = (42 car.) (if false = true then 11 else 10) * D.logB
```
Application 6 sur 14 :
```
@@APP Data.nat_le_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (88 car.) 99 * (D.k * D.t * (D.k * D.t) + (4 * D.t + 1) * (D.k * D.t) + D.k * D.t + 4 * D.t + D.m)
  G  = (4 car.) D.h₂
  l  = (1057 car.) (if true = true then ↑99 else 0) +
  (max
      (max
          (max
              (max
                  ((5 * D.logX + if true = true then 3 else -2) + (5 * D.logX + if true = true then 8 else 0) +
                    ((5 * D.logX + if true = true then 3 else -2) + (5 * D.logX + if true = true then 8 else 0)))
                  ((max ((if true = true then ↑4 else 0) + (5 * D.logX + if true = true then 8 else 0))
                        (if true = true then ↑1 else 0) +
                      if true = true then 1 else 0) +
                    ((5 * D.logX + if true = true then 3 else -2) + (5 * D.logX + if true = true then 8 else 0))) +
                if true = true then 1 else 0)
              ((5 * D.logX + if true = true then 3 else -2) + (5 * D.logX + if true = true then 8 else 0)) +
            if true = true then 1 else 0)
          ((if true = true then ↑4 else 0) + (5 * D.logX + if true = true then 8 else 0)) +
        if true = true then 1 else 0)
      (D.logX / 2 + if true = true then 2 else 0) +
    if true = true then 1 else 0)
  l' = (44 car.) 40 * D.logX + if false = true then 25 else 0
```
Application 9 sur 14 :
```
@@APP Data.lt_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (24 car.) 2 * Real.log (4 * ↑D.b₁)
  G  = (4 car.) ↑D.m
  l  = (369 car.) (if true = true then 2 else 0) +
  (max
      (max (99 + Real.log D.logB) (max (if true = true then 4 else 0) (-if false = true then 4 else 0) - 99 * D.logB) +
        1)
      (max (99 + Real.log D.logB)
          (max (D.logB + if true = true then 2 else -2) (-(D.logB + if false = true then 2 else -2)) - 99 * D.logB) +
        1) +
    if true = true then 1 else 0)
  l' = (42 car.) D.logX / 2 + if false = true then 2 else 0
```
Application 10 sur 14 :
```
@@APP Data.nat_lt_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (16 car.) D.m * D.h + D.h₂
  G  = (12 car.) D.h₂ ^ 2 + 1
  l  = (180 car.) max ((D.logX / 2 + if true = true then 2 else 0) + (40 * D.logX + if true = true then 27 else 0))
    (40 * D.logX + if true = true then 25 else 0) +
  if true = true then 1 else 0
  l' = (124 car.) max (↑2 * (40 * D.logX + if false = true then 25 else 0)) (if false = true then ↑1 else 0) +
  if false = true then 1 else 0
```
Application 13 sur 14 :
```
@@APP Data.nat_le_of_hasLogBound	dans block_defect_le_at_place	retenue : oui	instance de m : oui	F ou G cite m : non	F ou G cite ϱ : non
  F  = (8 car.) D.h₂ ^ 3
  G  = (14 car.) (2 ^ D.s) ^ 12
  l  = (50 car.) ↑3 * (40 * D.logX + if true = true then 25 else 0)
  l' = (58 car.) ↑12 * (↑22 * (D.logX / 2 + if false = true then 2 else 0))
```
#### `sum_blockLoss_le`

`#comparaisons sum_blockLoss_le` : **0 applications, 0 retenues** ; déclarations parcourues : 34.

Aucune application des quatre règles : il n'y a rien à recopier.

#### `ribet_columns`

`#comparaisons ribet_columns` : **3 applications, 0 retenues** ; déclarations parcourues : 83.

Aucune application retenue. Les 3 premières, recopiées quand même :

```
@@APP Data.nat_le_of_hasLogBound	dans ribet_columns	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (59 car.) 4 + D.t * (2 + 10 * D.f + 6 * D.h₂ ^ 22) + D.h₂ ^ 22 + D.h₂
  G  = (9 car.) D.h₂ ^ 27
  l  = (774 car.) max
    (max
        (max (if true = true then ↑4 else 0)
            ((5 * D.logX + if true = true then 8 else 0) +
              (max
                  (max (if true = true then ↑2 else 0)
                      ((if true = true then ↑10 else 0) +
                        (11 * D.logX + if true = true then Real.log D.logB / 5 + P.c else 0)) +
                    if true = true then 1 else 0)
                  ((if true = true then ↑6 else 0) + ↑22 * (40 * D.logX + if true = true then 25 else 0)) +
                if true = true then 1 else 0)) +
          if true = true then 1 else 0)
        (↑22 * (40 * D.logX + if true = true then 25 else 0)) +
      if true = true then 1 else 0)
    (40 * D.logX + if true = true then 25 else 0) +
  if true = true then 1 else 0
  l' = (52 car.) ↑27 * (40 * D.logX + if false = true then 25 else 0)
```
```
@@APP Data.nat_le_of_hasLogBound	dans ribet_columns	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (3 car.) D.t
  G  = (9 car.) D.h₂ ^ 27
  l  = (41 car.) 5 * D.logX + if true = true then 8 else 0
  l' = (52 car.) ↑27 * (40 * D.logX + if false = true then 25 else 0)
```
```
@@APP Data.nat_le_of_hasLogBound	dans ribet_columns	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (3 car.) D.r
  G  = (9 car.) D.r * D.t
  l  = (41 car.) 5 * D.logX + if true = true then 3 else 0
  l' = (91 car.) (5 * D.logX + if false = true then 3 else 0) + (5 * D.logX + if false = true then 8 else 0)
```
#### `denominatorLe_rowBudget`

`#comparaisons denominatorLe_rowBudget` : **2 applications, 0 retenues** ; déclarations parcourues : 94.

Aucune application retenue. Les 2 premières, recopiées quand même :

```
@@APP Data.nat_lt_of_hasLogBound	dans denominatorLe_rowBudget	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (22 car.) D.cycloConductor + D.t
  G  = (4 car.) D.h₂
  l  = (230 car.) max
    ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) +
      if true = true then ↑P.d else 0)
    (5 * D.logX + if true = true then 8 else 0) +
  if true = true then 1 else 0
  l' = (44 car.) 40 * D.logX + if false = true then 25 else 0
```
```
@@APP Data.nat_le_of_hasLogBound	dans denominatorLe_rowBudget	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (1 car.) 4
  G  = (16 car.) numInfPlaces D.E
  l  = (29 car.) if true = true then ↑4 else 0
  l' = (67 car.) 11 * D.logX + if false = true then Real.log D.logB / 5 + P.c else 0
```
**Fiches avec source**

**Nom donné : `sum_blockLoss_le` ; nom trouvé : `sum_blockLoss_le`** — sorte `thm`, module `New.Selmer.RibetElement`, fichier `src/New/Selmer/RibetElement.lean`, lignes 74–114.

`#check` (coupé à 40 lignes) :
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
Commentaire de documentation :
```
Fix a row of rank r and finitely many `IsLabelledColumn` representations with common jumps,
level and apt labels times (X − 1)^t. For O large, lattices u_x in them, one being
T ⊕ O ⊕ … ⊕ O(1 − t), T a lattice in the row above ℓ: the losses of the blocks, at any moduli,
total ≤ 4rf·loss.

Crystalline losses above ℓ are affordable. 
```
Source (énoncé et preuve, 41 lignes) :
```lean
   74  /-- Fix a row of rank r and finitely many `IsLabelledColumn` representations with common jumps,
   75  level and apt labels times (X − 1)^t. For O large, lattices u_x in them, one being
   76  T ⊕ O ⊕ … ⊕ O(1 − t), T a lattice in the row above ℓ: the losses of the blocks, at any moduli,
   77  total ≤ 4rf·loss.
   78  
   79  Crystalline losses above ℓ are affordable. -/
   80  lemma sum_blockLoss_le (hc : IsApt V c ϑ) {τ τ' S R} {R' : Y → _} (hT : IsRow D t τ R)
   81      (hC : ∀ x, IsLabelledColumn V t τ' (twistedLabel V c · * (X - 1) ^ t) S (R' x)) (ϵ :
   82    Sigma (@RowBlockIndex r t) ≃ n) π : ∀ᶠ O : CoeffRing ℓ in atTop, ∀ T {T₀} (u : Y → _ →* Matrix n n
   83    O) (M : Option (Fin t) → ℕ), (∀ g, u π g = reindex ϵ ϵ (blockDiagonal' (blockRep T · g))) →
   84    (∀ x, IsLatticeIn (R' x) (u x)) → IsLatticeIn R T₀ → (∀ v : placesDividing D.E ℓ,
   85    T.comp (decompGroup _ (placeOver v.1)).subtype = T₀.comp (Subgroup.subtype _)) →
   86    ∑ i, O.normLength (blockLoss (blockRep T i) u (M i)) ≤ 4 * card r * D.f * loss D ℓ := by
   87    have he v := (localChart ℓ D.E v).inducesPlace.2
   88    filter_upwards [Eventually.all (block_defect_le_at_place hT.2 <| he ·)] with O h T _ u M hπ Z Y H
   89    simp_rw [blockLoss, obeying_crysRels]
   90    let L H i := matrixLattice ((blockRep (t := t) T i).comp (Subgroup.subtype H))
   91    let f := .funCongrLeft O O ϵ ≪≫ₗ .piCurry _ fun _ _ ↦ _
   92    have hf H i g x : f (u π g.1 *ᵥ x) i = (L H i).ρ g (f x i) := by simp +zetaDelta [funext_iff,
   93      hπ, mulVec_apply_eq_sum, reindex_equiv ϵ, Fintype.sum_sigma, blockDiagonal'_apply', Sigma.curry]
   94    have hu v x := inClass_of_isLatticeIn v (hC x).1 (hC x) (Z x)
   95    have S v i :=
   96      InClass.of_jointly_injective (fun _ ↦ (hu v π).2) (fun () ↦ f.symm ∘ₗ .single _ (L _ ·) i)
   97      (by simp [f.symm_apply_eq, funext_iff, hf, (Pi.apply_single fun i ↦ (L _ i).ρ ·)]) (by simp)
   98    grw (transparency := default) [relLength_iInf_le, (map_sum ..).le,
   99      relLength_obeyingCocycles_le (he _).1
  100      (hu _ · |>.2) _ (S ..), fun v i ↦ h v ((em (v.1 ∈ placesAboveG D)).imp (·.imp fun k b ↦ by
  101      cases (v.1.charP_quotient b).eq _ (v.1.charP_quotient v.2)
  102      use rfl, fun s w ↦ ((exists_inertia_eigenvalues n hc b v.1.isPlaceOver_placeOver
  103        _).choose_spec.2 _ ((localChart ..).isWeilPair_zero_iff.1 w)).elim fun μ H ↦
  104        isTameType_of_roots (by grw [H.1, hc.rank_le.1, hT.t_le]) (H.2.1 · · |>.2.2) fun _ _ ↦
  105        ⟨⟨k, b⟩, fun _ N ↦ ⟨_, (H.2.2 N).1, by simpa [eval_multiset_prod]⟩⟩) (by simp [·,
  106      funext_iff])) (fun g a this ↦ exists_jump_of_jointly_injective (S v · |>.isPotCrys) (.proj · ∘ₗ
  107      f.1) (hf _) (by simp [← funext_iff, ← Pi.zero_def]) (surjInv_eq coeffEmb_surjective g ▸
  108      ((hu v π).1 ..).trans_ne (by simpa))) (Option.rec (H v ▸ inClass_of_isLatticeIn v hT.1 hT Y).1
  109      fun c _ _ ↦ by rw [hasJumps_of_cyclotomicGp_zpow _ (tateTwist_smul _), finrank_pi]; simp!)
  110      (finrank_pi _) i (S ..)]
  111    simp! [L, (he _).index_eq_card_range, ← sum_mul]; simp_rw [Finset.card_eq_sum_ones]; norm_cast
  112    grw [sum_complexEmbOf_le, hT.t_le.trans (le_mul_of_one_le_left' hT.rank_mem.1)]
  113    have := D.t_odd.pos.ne'
  114    simp [Embeddings.card, finrank_eq_two_mul_card_infinitePlace, field]; linarith
```

**Nom donné : `block_defect_le_at_place` ; nom trouvé : `block_defect_le_at_place`** — sorte `thm`, module `New.Selmer.OnePlaceDefect`, fichier `src/New/Selmer/OnePlaceDefect.lean`, lignes 9–84.

`#check` (coupé à 40 lignes) :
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
Commentaire de documentation :
```
Local loss at one place above ℓ. For O large take lattices: one of rank r with row jumps J,
others with single jump c ∈ [0, t); and a class `Lift.InClass` with jumps among theirs, crystalline,
or tame for ℓ ∣ g. For L among them and in the class, Z_f(L^∨(1)) modulo `Lift.cupOrthogonal` has
normalised length ≤ [G_ℓ : j(Γ)]·rk L·loss/x, x = 1 for the row, else D.t.

Crystalline losses above ℓ are affordable. 
```
Source (énoncé et preuve, 76 lignes) :
```lean
    9  /-- Local loss at one place above ℓ. For O large take lattices: one of rank r with row jumps J,
   10  others with single jump c ∈ [0, t); and a class `Lift.InClass` with jumps among theirs, crystalline,
   11  or tame for ℓ ∣ g. For L among them and in the class, Z_f(L^∨(1)) modulo `Lift.cupOrthogonal` has
   12  normalised length ≤ [G_ℓ : j(Γ)]·rk L·loss/x, x = 1 for the row, else D.t.
   13  
   14  Crystalline losses above ℓ are affordable. -/
   15  lemma block_defect_le_at_place {P ℓ Γ} {D : Data P} [hp : ThePrime ℓ] [PadicIso ℓ] [Group Γ] [𝒥 :
   16    OverGp Γ ℓ] [TopologicalSpace Γ] {e r t J} (hJ : IsRowType D r t J) (hj :
   17    IsCompletionGroup e 𝒥.toGp) : ∀ᶠ O : CoeffRing ℓ in .atTop, ∀ {L : _ → GalLattice O Γ} {F K U},
   18    (∃ n, ℓ = D.g n ∧ ∀ s, IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) ∨
   19    F = ⊤ ∧ K = ⊥ → (∀ g, ∀ a ∈ U g, ∃ i, jump (L i).ρ g a ≠ 0) →
   20    (∀ i g, HasJumps (L i).ρ (coeffEmb O g) (i.elim (J (complexEmbOf e g)) fun c : Fin t ↦ {↑c})) →
   21    finrank O (L none) = r → ∀ c, let x := ite (c = none) 1 D.t; InClass F K U (L c) →
   22      O.normLength (relLength (crysCocycles (L c).tateDual.ρ) (cupOrthogonal (InClass F K U) _)) ≤
   23      𝒥.toGp.range.index * ↑(finrank O (L c) * (loss D ℓ / x)) := by
   24    obtain ⟨⟨k, -, he, un, y, A, hy⟩, N, ⟨i, a, m⟩⟩ := exists_kummer_chart Γ,
   25      D.nat_le_of_hasLogBound (B := D.k * D.t).trans' ∘
   26      le_of_dvd one_le ∘ hp.out.dvd_of_dvd_pow ∘ (dvd_trans · P.N₁_mul_d_dvd_M_omega), hJ.low_or_high,
   27      D.t_odd.pos, D.k_pos, hJ.t_le, (D.nat_le_of_hasLogBound : 3 * D.t ≤ D.h₂), D.h₂.le_mul_self
   28    filter_upwards [eventually_primitiveRoot (ℓ ^ k.f.val - 1)] with O ⟨ζ, z⟩ L F K U Y B T rfl c x H
   29    choose r R using @coeffEmb_surjective _ _ O; replace T i g a := R g ▸ T i _ a
   30    simp [T, Option.exists, Fin.exists_iff] at B
   31    have W g : let σ := complexEmbOf e (r g)
   32      let v := (IsInJumpWindow (D.h₂ ^ 2 + 1) · (ite (id (.mk σ ∈ D.thick)) D.b₁ D.b₂ + (i * D.h +
   33        D.h₂ - 2 * D.t)) (4 * D.t)); v (-cmSign σ) (U g) ∧ v (cmSign σ) ((U g).image (-· - 1)) := by
   34      intro σ; simpa [IsInJumpWindow, ← forall_and] using
   35        fun u h ↦ by obtain ⟨h, ⟨⟩⟩ := (B g u h).imp_left (m σ u),
   36        Int.units_eq_one_or (cmSign σ) <;> simp [*, w, abs_le] at h ⊢ <;> lia
   37    obtain ⟨hD, ⟨X⟩, ⟨n, ⟨⟩, Y⟩ | ⟨⟨⟩, ⟨⟩⟩⟩ := H.dual, (by lia : x ≤ D.t ∧ 0 < x), Y
   38    · have G g := (hj.2 g).2 (fixes_emb_of_fixes_rootsOfUnity fun z hz ↦
   39        (exists_apply_eq_pow (P.not_dvd_N₁_mul_d_of_modEq_one (D.g_modEq_one _)) hz
   40        g).elim (by simp [pow_eq_pow_of_modEq ((D.g_modEq_one _).pow _) hz]))
   41      refine normLength_defect_le hD.isPotCrys ?_ (tame_types_exponent (Γ :=
   42        ⟨Γ⟩) hj.1 G hD Y (hj.complexEmbOf_eq_iff.2
   43        (G (_ / 1)) ▸ W ·) (by grw [sub_le, a]; split <;> use D.nat_lt_of_hasLogBound))
   44      grw [finrank_linearMap_self, loss, ← one_le_padicValNat_of_dvd out, ← le_self_add, X]
   45      gcongr; rify; use D.le_of_hasLogBound
   46      clear * -; revert n; simp [gProd]
   47    let F := (coeffEmb O · ζ)
   48    have C {g g' k} (this : F g' = F g ^ k) :=
   49      cycCharMod_eq_iff.1 (cycCharMod_eq_of_isPrimitiveRoot (g := g' * g⁻¹) (.map_of_injective
   50      (.coe_submonoidClass_iff.2 z) g.injective) (by simpa [coeffEmb, F, ← map_pow]))
   51    let w z g := ite (ℓ ∣ D.cycloConductor) (.mk (complexEmbOf e g) ∈ D.thick) (F g = z)
   52    have u h := un fun _ ↦
   53      (hj.2 _).2 ∘ fixes_emb_of_fixes_rootsOfUnity ∘ apply_eq_self_of_mem_inertiaGroup h
   54    have σ h g g' (H : F g = F g' ^ 1) :=
   55      hj.complexEmbOf_eq_iff.2 (k.chart_isChartOf _ ⟨(fixes_roots_iff_fixesLambda (g * g'⁻¹)).1
   56      (by simpa using C H), sub_eq_iff_eq_add.2 (u h).1 ▸ by simp [k.theta_E]⟩)
   57    refine crystalline_defect_le (Γ := ⟨Γ⟩) _ D.m D.h₂ (finrank O (L c) * D.m / (D.k * x))
   58      D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound
   59      D.nat_le_of_hasLogBound D.lt_of_hasLogBound (by grw [sub_le, a]; use D.nat_lt_of_hasLogBound)
   60      D.nat_le_of_hasLogBound (W · |>.1) (fun g _ h ↦ (W g).2 _
   61      (filter_subset (jump (L c).tateDual.ρ g · ≠ 0) _ h)) (hD.imp_right (by simp +contextual)) ?_ (by
   62      simp [loss, finrank_linearMap]; grw [cast_div_le, cast_div_le, ← X]; field
   63      norm_cast; clear * -
   64      lia) k ⟨ζ, by erw [card_units, card_flatFq, z.1]⟩ (∃ g, .mk (complexEmbOf e g) ∈ D.thick ∧
   65      F g = ·) (cmSign ∘ complexEmbOf e ∘ epsilon ∘ w) hj.1 he (by
   66      grw [Nat.le_mul_of_pos_right k.e k.f.pos, he, hj.index_eq_card_range, Finite.card_subtype_le]
   67      simpa [Embeddings.card, finrank_eq_two_mul_card_infinitePlace] using D.nat_le_of_hasLogBound)
   68      (fun g H ↦ by clear * - R σ H N C; grind [cmSign_eq_of_thick, @epsilon_spec _ (w (g ζ)) (by
   69      grind)]) (if h : _ then .inr ⟨N h, by simp [w, h]⟩ else .inl ⟨u h, le_of_not_ge (h ∘ (dvd_trans
   70      · (.trans (by cbv) ((P.3.mul_right _).mul_right _))) ∘ hp.out.dvd_primorial_iff.2)⟩) (by
   71      rintro h _ a p b q ⟨_, c, ⟨⟩⟩ ⟨_, _, E⟩ ⟨_, v, B⟩
   72      rcases (pow_sub_one_mul out _).trans (apply_eq_pow_of_isFrob hy (not_dvd_ordCompl hp.out out)
   73        ((P.isPrimitiveRoot_zeta.pow_of_dvd out (ordProj_dvd ..)).map_of_injective
   74        e.injective).1).symm,
   75        log_mono .refl hp.out.one_lt (D.nat_le_of_hasLogBound : D.h₂ ^ 3 ≤ (2 ^ D.s) ^ 12) with X
   76      simp [(hj.2 _).1 A, P.isPrimitiveRoot_zeta.ne_zero out, ← pow_mul 2] at *
   77      apply not_thick_of_short_arc c v (C B _ X) (C (by rwa [E, ← pow_mul, ← pow_add]) _ X)
   78        h <;> omega)
   79    cases c <;> [left; right] <;> simp [jump_tateDual H.isPotCrys, x,
   80      le_div_iff_mul_le, *] <;> clear W T H hD C
   81    exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by
   82      gcongr; induction J _ using Multiset.induction <;> simp [Multiset.count_cons,
   83      Multiset.countP_cons, sub_eq_iff_eq_add, neg_eq_iff_eq_neg]; lia)⟩
   84    grind
```

## 5. Étape 4 : une taille vérifiée par Lean

`<volume>/appoint/arrondi/Taille.lean`, lu par `lake env lean` (volume en lecture seule, rien reconstruit). Trois essais, le maximum permis. **L'énoncé n'a jamais changé**, seule la preuve a changé.

**Essai 1** : le fichier proposé, tel quel.

Sortie de Lean (`<volume>/journaux/arrondi_taille_essai1.log`) :
```
<volume>/appoint/arrondi/Taille.lean:12:73: error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  c ≥ 0
  b ≥ 0
  a ≥ 0
  a + b - c ≥ 1
where
 a := ↑?m.75
 b := ↑?m.85
 c := ↑?m.83
'Taille.taille_depthLossInt' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
code 1

real	0m14,356s
user	0m0,037s
sys	0m0,050s
```
**Essai 2** : dernière ligne changée : `exact (… (by omega) _)` devient `refine (Nat.ascFactorial_le_pow_add _ _).trans (Nat.pow_le_pow_left ?_ _)` puis `omega` sur sa propre ligne (à l'essai 1, `omega` voyait encore des inconnues `?m`).

Sortie de Lean (`<volume>/journaux/arrondi_taille_essai2.log`) :
```
<volume>/appoint/arrondi/Taille.lean:12:2: error: Type mismatch
  LE.le.trans (Nat.ascFactorial_le_pow_add ?m.75 ?m.85) (Nat.pow_le_pow_left ?m.84 ?m.85)
has type
  (?m.75 + 1).ascFactorial ?m.85 ≤ ?m.83 ^ ?m.85
but is expected to have type
  1 ≤ (n + ⌈D.b * 60 / ↑D.k⌉₊) ^ 2
'Taille.taille_depthLossInt' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
code 1

real	0m6,639s
user	0m0,041s
sys	0m0,037s
```
**Essai 3** : `rw [mul_comm, pow_mul]` devient `rw [pow_mul']` (à l'essai 2, `mul_comm` avait réécrit `60 * D.b` en `D.b * 60` à l'intérieur de l'arrondi, et `pow_mul` avait donné `((n + c) ^ 2) ^ c`).

Sortie de Lean (`<volume>/journaux/arrondi_taille_essai3.log`) :
```
'Taille.taille_depthLossInt' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0

real	0m4,835s
user	0m0,030s
sys	0m0,045s
```
Texte final du fichier :
```lean
import Main

namespace Taille
variable {P : Parameters}

/-- La définition `Data.depthLossInt` pèse au plus (n + c)^(2c), avec c = ⌈60·b/k⌉. -/
theorem taille_depthLossInt (D : Data P) (n : ℕ) :
    D.depthLossInt n ≤ (n + ⌈60 * D.b / (D.k : ℝ)⌉₊) ^ (2 * ⌈60 * D.b / (D.k : ℝ)⌉₊) := by
  simp only [Data.depthLossInt]
  rw [pow_mul']
  gcongr
  refine (Nat.ascFactorial_le_pow_add _ _).trans (Nat.pow_le_pow_left ?_ _)
  omega

#print axioms taille_depthLossInt

end Taille
```
Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide` (`grep` : aucune ligne). Le `#print axioms` donne `propext`, `Classical.choice` et `Quot.sound`, sans `sorryAx`.

**Base.** Le lemme de Mathlib s'écrit `(n + 1).ascFactorial k ≤ (n + k) ^ k`. Appliqué à la définition, où le premier argument est `n - c + 1`, il donne la base `n - c + c`. La preuve la majore ensuite par `n + c` (`Nat.pow_le_pow_left`, puis `omega`). La base de l'énoncé, `n + c`, est donc gardée telle que proposée.

**Verdict : accepté** (au troisième essai, preuve changée, énoncé inchangé ; aucune adaptation de l'énoncé).

## 6. Étape 5 : pour finir

Dossier vérifié (`<volume>/journaux/arrondi_etape5.log`, volume entier en lecture seule) :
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

real	0m5,038s
user	0m0,032s
sys	0m0,049s
```
Copie, hors du conteneur, sans rien changer (`sortie_etape5.txt`) :
```
taille (du -sb) : 15078128659 octets ; du -sh : 15G
diff -rq des deux src :
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
La liste est celle attendue : seul `New/Data/Magnitudes.lean` diffère. La taille est la même, à l'octet près, que les deux dernières fois (15 078 128 659 octets).

## 7. Programmes et fichiers d'appoint

- `<volume>/appoint/arrondi/Arrondi.lean` : le préambule de `Pieces.lean` (`#fiche`, `#appuis`, `#enonce`, `#valeur`), la commande `#comparaisons` changée, puis les appels des étapes 1 à 3 et un `#print`. Journal `arrondi_lean.log`.
- `<volume>/appoint/arrondi/Taille.lean` : étape 4. Journaux `arrondi_taille_essai1.log` à `arrondi_taille_essai3.log`.
- Hors du conteneur, dans `<travail>/` : `chercher_noms.py` et `citeurs.py` (repris tels quels), `Taille_essai1.lean` à `Taille_essai3.lean` (copies des trois essais), et `ecrire_rapport.py` (ce rapport).
- Lanceur : `verifie_ro.sh`, celui des fois précédentes.

Texte de la commande `#comparaisons` telle qu'elle a été changée :
```lean
/-- Les quatre règles de comparaison et les positions de leurs arguments (grandeur gauche,
grandeur droite, exposant gauche, exposant droit, instance 1, instance 2), comme dans `Cinq.lean`. -/
def regles : List (Name × Array Nat) :=
  [(``Data.le_of_hasLogBound, #[2, 3, 4, 5, 6, 7]), (``Data.lt_of_hasLogBound, #[2, 3, 4, 5, 6, 7]),
   (``Data.nat_le_of_hasLogBound, #[4, 5, 2, 3, 6, 7]), (``Data.nat_lt_of_hasLogBound, #[4, 5, 2, 3, 6, 7])]

def instM : Name := `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue

def coupeC (s : String) (k : Nat := 4000) : String :=
  if s.length ≤ k then s!"({s.length} car.) {s}" else s!"({s.length} car., coupé à {k}) {s.take k}…"

def ouiNon (b : Bool) : String := if b then "oui" else "non"

/-- `#comparaisons n` : comme dans `Cinq.lean` (parcours de n et de ses auxiliaires, `Meta.transform`
qui remplace les variables liées par des variables libres), avec la coupe portée à 4 000 caractères
et trois indicateurs : une instance cite directement l'instance de m ; F ou G cite `Data.m` ;
F ou G cite `Data.ϱ`. Retenue : l'un des trois vaut oui. -/
elab "#comparaisons " id:ident : command => liftTermElabM do
  let env ← getEnv
  let n ← realizeGlobalConstNoOverloadWithInfo id
  let mut todo := #[n]; let mut vus : NameSet := {}
  let res ← IO.mkRef (#[] : Array String)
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
            let iM := a[pos[4]!]!.getUsedConstants.contains instM || a[pos[5]!]!.getUsedConstants.contains instM
            let cFG := a[pos[0]!]!.getUsedConstants ++ a[pos[1]!]!.getUsedConstants
            let fm := cFG.contains `Data.m
            let fr := cFG.contains `Data.ϱ
            let garde := iM || fm || fr
            cnt.modify fun (t, g) => (t + 1, if garde then g + 1 else g)
            let pp (i : Nat) : MetaM String := do return coupeC (toString (← ppExpr a[pos[i]!]!))
            let s := s!"@@APP {f}\tdans {d}\tretenue : {ouiNon garde}\tinstance de m : {ouiNon iM}\tF ou G cite m : {ouiNon fm}\tF ou G cite ϱ : {ouiNon fr}\n" ++
              s!"  F  = {← pp 0}\n  G  = {← pp 1}\n  l  = {← pp 2}\n  l' = {← pp 3}"
            res.modify (·.push s)
      return .continue)
  let (t, g) ← cnt.get
  logInfo m!"@@CMP {n} : {t} applications, dont {g} retenues ; déclarations parcourues : {vus.size}\n{"\n".intercalate (← res.get).toList}\n@@FINCMP"
```

## 8. Ce qui n'a pas été fait, écarts, surprises

- **Tout a été fait**, étape 4 comprise. Aucun plafond n'a été atteint.
- **Écarts à la marche à suivre :**
  - Étape 3.2 : `sum_blockLoss_le` ne contient **aucune** application des quatre règles. On ne peut donc pas en recopier « les trois premières ».
  - Étape 4 : il a fallu les trois essais permis. Seule la preuve a changé, jamais l'énoncé. Le lemme de Mathlib ne donne pas directement `n + c` : il donne `(n - c) + c`. La preuve le majore par `n + c`, donc la base de l'énoncé est gardée.
  - Lean affiche les chemins de ses messages dans le conteneur ; le rapport les écrit `<volume>/`.
- **Ce qui surprend, montré sans être arrangé :**
  - Le lemme sur les jets ne fait que **trois** comparaisons par les quatre règles, sur 133 déclarations parcourues. Une seule est retenue : celle de la ligne 48. Son `G` est exactement `↑D.f * ↑D.m / ↑D.k * D.b`. Son `F` est le logarithme d'un produit où figure `((⌈2b⌉ + ⌈60b/k⌉) ^ ⌈60b/k⌉) ^ 2`, élevé à la puissance `#Φ`, plus un terme `12·(c·(N₀·towerDeg s))²`. Son exposant `l` affiché fait 2 826 caractères.
  - Dans `block_defect_le_at_place`, 7 applications sur 14 sont retenues. Pour l'une d'elles (l'application 13), l'instance de m est citée mais ni `F` ni `G` ne citent `Data.m`.
  - `ribet_columns` et `denominatorLe_rowBudget` font 3 et 2 comparaisons, aucune retenue : aucune ne touche m ni ϱ par ces règles.
  - L'unique comparaison de `Data.exists_indexDvd_fourierOp_pow` a ses trois indicateurs à oui, `ϱ` compris.

Ce rapport recopie les comparaisons de tailles que Lean fait dans le lemme sur les jets et dans cinq autres lemmes. Il ne dit pas pourquoi le ½ est le bon exposant.
