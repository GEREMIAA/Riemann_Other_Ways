# Les définitions de Mathlib derrière les cinq énoncés (dépôt lsernau/grh-lean, version « compact »)

## 1. État retrouvé, bac à sable, durées

- Date : 19 décembre 2026 (~12:15 à ~12:40 UTC).
- Dépôt : `git rev-parse HEAD` = `72fead102f663d5c7a407964a13dc0cf9d977207` (attendu : identique) ; `git status --short` : vide, avant et après chaque étape.
- Mathlib : `grh-compact/lake-manifest.json` donne `rev` et `inputRev` = `56a005855ea17e0b0958f73ec801ae140b0a1679` (attendu : identique). Le dossier `.lake/packages/mathlib/.git` existe : son commit est `56a005855ea17e0b0958f73ec801ae140b0a1679`, et son `git status --short` est vide.
- Fichier d'appoint de l'étape 3.4 relancé : les cinq mêmes lignes, code 0, 77 s (chargement à froid). Voir ci-dessous.
- Bac à sable : le même volume que la vérification des 18 et 19 décembre ; image `localhost/grh-verif:1` (sans bubblewrap) ; podman sans droits d'administrateur ; `--network none` pour chaque lancement, du début à la fin ; aucun dossier personnel monté ; aucune variable d'environnement transmise ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `LEAN_NUM_THREADS=8` et `taskset -c 0-7`. Aucun des trois réglages de l'étape 4 de la vérification. Rien n'a été téléchargé ; aucune image n'a été tirée.
- Commande : `lake env lean <fichier d'appoint>` depuis `grh-compact/`, ou `lake env bash -c "cd <volume>/appoint/definitions && lean <fichier>"` quand le fichier importe un autre fichier d'appoint. `lake` n'a rien reconstruit et n'a rien demandé au réseau.
- Fichiers d'appoint, tous dans `<volume>/appoint/definitions/`, hors du dépôt : `Module.lean` (commande `#module_of`, qui affiche le module d'une constante), `Etape1.lean`, `Etape23.lean`, `Socle.lean`, `SocleLib.lean` (le même sans les appels), `SocleDetail.lean`, `PreuveAux.lean`. Les fichiers `.olean` des deux petits modules d'appoint y ont été écrits aussi.
- Durées (lancement du conteneur compris pour la première) : étape 0, 77 s ; étape 1, 47 s ; étapes 2 et 3, 5 s ; étape 4, 7 s. Mémoire : aucun arrêt pour manque de mémoire sous le plafond de 9 Go ; le pic n'a pas été relevé (les lancements étaient trop courts pour l'échantillonnage).

```
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0 durée 77 s
```

## 2. Les cinq énoncés, tels que Lean les voit

Sortie de `#print`, sans puis avec `set_option pp.numericTypes true` (le nom de l'option est bien celui-là dans Lean 4.35.0) :

```
def RiemannHypothesis : Prop :=
∀ (s : ℂ), riemannZeta s = 0 → (¬∃ n, s = -2 * (↑n + 1)) → s ≠ 1 → s.re = 1 / 2
def RiemannZetaZerosOnLine : Prop :=
∀ (s : ℂ), riemannZeta s = 0 → (¬∃ n, s = -2 * (↑n + 1)) → s ≠ 1 → s.re = 1 / 2
def DirichletLNonvanishingRightOfHalf : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  1 / 2 < s.re → χ ≠ 1 ∨ s ≠ 1 → DirichletCharacter.LFunction χ s ≠ 0
def DirichletLZerosOnLine : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
def PrimitiveDirichletLZerosOnLine : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N),
  χ.IsPrimitive → ∀ (s : ℂ), 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
def RiemannHypothesis : Prop :=
∀ (s : ℂ), riemannZeta s = (0 : ℂ) → (¬∃ n, s = (-2 : ℂ) * (↑n + (1 : ℂ))) → s ≠ (1 : ℂ) → s.re = (1 / 2 : ℝ)
def RiemannZetaZerosOnLine : Prop :=
∀ (s : ℂ), riemannZeta s = (0 : ℂ) → (¬∃ n, s = (-2 : ℂ) * (↑n + (1 : ℂ))) → s ≠ (1 : ℂ) → s.re = (1 / 2 : ℝ)
def DirichletLNonvanishingRightOfHalf : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  (1 / 2 : ℝ) < s.re → χ ≠ (1 : DirichletCharacter ℂ N) ∨ s ≠ (1 : ℂ) → DirichletCharacter.LFunction χ s ≠ (0 : ℂ)
def DirichletLZerosOnLine : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  (0 : ℝ) < s.re → s.re < (1 : ℝ) → DirichletCharacter.LFunction χ s = (0 : ℂ) → s.re = (1 / 2 : ℝ)
def PrimitiveDirichletLZerosOnLine : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N),
  χ.IsPrimitive →
    ∀ (s : ℂ), (0 : ℝ) < s.re → s.re < (1 : ℝ) → DirichletCharacter.LFunction χ s = (0 : ℂ) → s.re = (1 / 2 : ℝ)
```

Où ils sont déclarés (`#module_of`, commande d'appoint) :

```
RiemannHypothesis : module Mathlib.NumberTheory.LSeries.RiemannZeta
RiemannZetaZerosOnLine : module Statements
DirichletLNonvanishingRightOfHalf : module Statements
DirichletLZerosOnLine : module Statements
PrimitiveDirichletLZerosOnLine : module Statements
```

`RiemannHypothesis` vient de Mathlib ; les quatre autres viennent de `src/Statements.lean`, le fichier d'énoncés du dépôt.

Les énoncés 1 et 2 sont-ils le même ? Les deux lignes suivantes sont acceptées, sans message :

```lean
example : RiemannHypothesis = RiemannZetaZerosOnLine := rfl
example : RiemannHypothesis ↔ RiemannZetaZerosOnLine := Iff.rfl
```

### Les pièges

Chaque `example` ci-dessous a été accepté (le fichier `Etape1.lean` sort avec le code 0, sans erreur ni avertissement).

| Piège | Ce qui a été lancé | Sortie de Lean |
|---|---|---|
| `1 / 2` | `set_option pp.numericTypes true in #check fun s : ℂ => s.re = 1 / 2` ; `#eval (1 / 2 : ℕ)` ; `example : ((1 : ℝ) / 2) = 0.5 := by norm_num` ; `example : ((1 : ℝ) / 2) ≠ 0 := by norm_num` | `fun s => s.re = (1 / 2 : ℝ) : ℂ → Prop` ; `0` ; les deux `example` acceptés |
| `-2 * ((n : ℂ) + 1)` | `set_option pp.numericTypes true in #check fun n : ℕ => -2 * ((n : ℂ) + 1)` ; `example : -2 * (((0 : ℕ) : ℂ) + 1) = -2`, idem `1 ↦ -4`, `2 ↦ -6` (`by norm_num`) | `fun n => (-2 : ℂ) * (↑n + (1 : ℂ)) : ℕ → ℂ` ; les trois `example` acceptés |
| `s ≠ 1` | `#check @riemannZeta_one` | `riemannZeta_one : riemannZeta 1 = (↑Real.eulerMascheroniConstant - Complex.log (4 * ↑Real.pi)) / 2` ; module `Mathlib.NumberTheory.Harmonic.ZetaAsymp` |
| `[NeZero N]` | `#print NeZero` ; `example : DirichletCharacter ℂ 0 = MulChar (ZMod 0) ℂ := rfl` ; `example : ZMod 0 = ℤ := rfl` | champ `NeZero.out : n ≠ 0` ; les deux `example` acceptés |
| `χ ≠ 1` | `#check @MulChar.one_apply_coe`, `@MulChar.one_apply`, `@MulChar.map_nonunit` | `(a : Rˣ), 1 ↑a = 1` ; `IsUnit x → 1 x = 1` ; `(χ : MulChar R R') {a : R}, ¬IsUnit a → χ a = 0` ; module `Mathlib.NumberTheory.MulChar.Basic` |
| `s.re` | `set_option pp.explicit true in #check fun s : ℂ => s.re` ; `example (s : ℂ) : s.re = Complex.re s := rfl` | `fun s => s.re : Complex → Real` ; `example` accepté |
| La bande | `set_option pp.numericTypes true in #print DirichletLZerosOnLine` | `(0 : ℝ) < s.re → s.re < (1 : ℝ) → …` |

Sortie complète des pièges (`Etape1.lean`, après les `#print`) :

```
fun s => s.re = (1 / 2 : ℝ) : ℂ → Prop
0
fun n => (-2 : ℂ) * (↑n + (1 : ℂ)) : ℕ → ℂ
riemannZeta_one : riemannZeta 1 = (↑Real.eulerMascheroniConstant - Complex.log (4 * ↑Real.pi)) / 2
riemannZeta_one : module Mathlib.NumberTheory.Harmonic.ZetaAsymp
@NeZero : {R : Type u_1} → [Zero R] → R → Prop
class NeZero.{u_1} {R : Type u_1} [Zero R] (n : R) : Prop
number of parameters: 3
fields:
  NeZero.out : n ≠ 0
constructor:
  NeZero.mk.{u_1} {R : Type u_1} [Zero R] {n : R} (out : n ≠ 0) : NeZero n
@MulChar.one_apply_coe : ∀ {R : Type u_1} [inst : CommMonoid R] {R' : Type u_2} [inst_1 : CommMonoidWithZero R']
  (a : Rˣ), 1 ↑a = 1
@MulChar.one_apply : ∀ {R : Type u_1} [inst : CommMonoid R] {R' : Type u_2} [inst_1 : CommMonoidWithZero R'] {x : R},
  IsUnit x → 1 x = 1
@MulChar.map_nonunit : ∀ {R : Type u_1} [inst : CommMonoid R] {R' : Type u_2} [inst_1 : CommMonoidWithZero R']
  (χ : MulChar R R') {a : R}, ¬IsUnit a → χ a = 0
MulChar.one_apply : module Mathlib.NumberTheory.MulChar.Basic
fun s => s.re : Complex → Real
def DirichletLZerosOnLine : Prop :=
∀ (N : ℕ) [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  (0 : ℝ) < s.re → s.re < (1 : ℝ) → DirichletCharacter.LFunction χ s = (0 : ℂ) → s.re = (1 / 2 : ℝ)
code 0 durée 47 s
```

## 3. Les définitions, à la source

Les extraits ci-dessous viennent de Mathlib (licence Apache 2.0), commit `56a005855ea17e0b0958f73ec801ae140b0a1679`, recopiés tels quels. Chemins relatifs à la racine de Mathlib.

### RiemannHypothesis

Source : Mathlib/NumberTheory/LSeries/RiemannZeta.lean, lignes 182-186
```lean
/-- A formal statement of the **Riemann hypothesis** – constructing a term of this type is worth a
million dollars. -/
@[wikidata Q205966]
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

`#print` :

```
def RiemannHypothesis : Prop :=
∀ (s : ℂ), riemannZeta s = 0 → (¬∃ n, s = -2 * (↑n + 1)) → s ≠ 1 → s.re = 1 / 2
```

### riemannZeta

Source : Mathlib/NumberTheory/LSeries/RiemannZeta.lean, lignes 119-121
```lean
/-- The Riemann zeta function `ζ(s)`. -/
@[wikidata Q187235]
def riemannZeta := hurwitzZetaEven 0
```

`#print` :

```
def riemannZeta : ℂ → ℂ :=
HurwitzZeta.hurwitzZetaEven 0
```

### HurwitzZeta.hurwitzZetaEven (un niveau en dessous)

Source : Mathlib/NumberTheory/LSeries/HurwitzZetaEven.lean, lignes 583-587
```lean
/-- The even part of the Hurwitz zeta function, i.e. the meromorphic function of `s` which agrees
with `1 / 2 * ∑' (n : ℤ), 1 / |n + a| ^ s` for `1 < re s` -/
noncomputable def hurwitzZetaEven (a : UnitAddCircle) :=
  Function.update (fun s ↦ completedHurwitzZetaEven a s / Gammaℝ s)
  0 (if a = 0 then -1 / 2 else 0)
```

`#print` :

```
def HurwitzZeta.hurwitzZetaEven : UnitAddCircle → ℂ → ℂ :=
fun a => Function.update (fun s => HurwitzZeta.completedHurwitzZetaEven a s / s.Gammaℝ) 0 (if a = 0 then -1 / 2 else 0)
```

### DirichletCharacter

Source : Mathlib/NumberTheory/DirichletCharacter/Basic.lean, lignes 37-39
```lean
/-- The type of Dirichlet characters of level `n`. -/
@[wikidata Q1063579]
abbrev DirichletCharacter (R : Type*) [CommMonoidWithZero R] (n : ℕ) := MulChar (ZMod n) R
```

`#print` :

```
@[reducible] def DirichletCharacter.{u_1} : (R : Type u_1) → [CommMonoidWithZero R] → ℕ → Type (max 0 u_1) :=
fun R [CommMonoidWithZero R] n => MulChar (ZMod n) R
```

### MulChar (un niveau en dessous)

Source : Mathlib/NumberTheory/MulChar/Basic.lean, lignes 70-74
```lean
/-- Define a structure for multiplicative characters.
A multiplicative character from a commutative monoid `R` to a commutative monoid with zero `R'`
is a homomorphism of (multiplicative) monoids that sends non-units to zero. -/
structure MulChar extends MonoidHom R R' where
  map_nonunit' : ∀ a : R, ¬IsUnit a → toFun a = 0
```

`#print` :

```
structure MulChar.{u_1, u_2} (R : Type u_1) [CommMonoid R] (R' : Type u_2) [CommMonoidWithZero R'] : Type (max u_1 u_2)
number of parameters: 4
parents:
  MulChar.toMonoidHom : R →* R'
fields:
  OneHom.toFun : R → R'
  OneHom.map_one' : (↑self.toMonoidHom).toFun 1 = 1
  MulHom.map_mul' : ∀ (x y : R),
      (↑self.toMonoidHom).toFun (x * y) = (↑self.toMonoidHom).toFun x * (↑self.toMonoidHom).toFun y
  MulChar.map_nonunit' : ∀ (a : R), ¬IsUnit a → (↑self.toMonoidHom).toFun a = 0
constructor:
  MulChar.mk.{u_1, u_2} {R : Type u_1} [CommMonoid R] {R' : Type u_2} [CommMonoidWithZero R'] (toMonoidHom : R →* R')
    (map_nonunit' : ∀ (a : R), ¬IsUnit a → (↑toMonoidHom).toFun a = 0) : MulChar R R'
field notation resolution order:
  MulChar, MonoidHom, OneHom, MulHom
```

### DirichletCharacter.LFunction

Source : Mathlib/NumberTheory/LSeries/DirichletContinuation.lean, lignes 52-60
```lean
/--
The unique meromorphic function `ℂ → ℂ` which agrees with `∑' n : ℕ, χ n / n ^ s` wherever the
latter is convergent. This is constructed as a linear combination of Hurwitz zeta functions.

Note that this is not the same as `LSeries χ`: they agree in the convergence range, but
`LSeries χ s` is defined to be `0` if `re s ≤ 1`.
-/
@[pp_nodot]
noncomputable def LFunction (χ : DirichletCharacter ℂ N) (s : ℂ) : ℂ := ZMod.LFunction χ s
```

`#print` :

```
def DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ :=
fun {N} [NeZero N] χ s => ZMod.LFunction (⇑χ) s
```

### ZMod.LFunction (un niveau en dessous)

Source : Mathlib/NumberTheory/LSeries/ZMod.lean, lignes 78-86
```lean
/--
The unique meromorphic function `ℂ → ℂ` which agrees with `∑' n : ℕ, Φ n / n ^ s` wherever the
latter is convergent. This is constructed as a linear combination of Hurwitz zeta functions.

Note that this is not the same as `LSeries Φ`: they agree in the convergence range, but
`LSeries Φ s` is defined to be `0` if `re s ≤ 1`.
-/
noncomputable def LFunction (Φ : ZMod N → ℂ) (s : ℂ) : ℂ :=
  N ^ (-s) * ∑ j : ZMod N, Φ j * hurwitzZeta (toAddCircle j) s
```

`#print` :

```
def ZMod.LFunction : {N : ℕ} → [NeZero N] → (ZMod N → ℂ) → ℂ → ℂ :=
fun {N} [NeZero N] Φ s => ↑N ^ (-s) * ∑ j, Φ j * HurwitzZeta.hurwitzZeta (ZMod.toAddCircle j) s
```

### DirichletCharacter.IsPrimitive

Source : Mathlib/NumberTheory/DirichletCharacter/Basic.lean, lignes 290-291
```lean
/-- A character is primitive if its level is equal to its conductor. -/
def IsPrimitive : Prop := conductor χ = n
```

`#print` :

```
def DirichletCharacter.IsPrimitive.{u_1} : {R : Type u_1} →
  [inst : CommMonoidWithZero R] → {n : ℕ} → DirichletCharacter R n → Prop :=
fun {R} [CommMonoidWithZero R] {n} χ => χ.conductor = n
```

### DirichletCharacter.conductor

Source : Mathlib/NumberTheory/DirichletCharacter/Basic.lean, lignes 244-245
```lean
/-- The minimum natural number level `n` through which `χ` factors. -/
noncomputable def conductor : ℕ := sInf (conductorSet χ)
```

`#print` :

```
def DirichletCharacter.conductor.{u_1} : {R : Type u_1} →
  [inst : CommMonoidWithZero R] → {n : ℕ} → DirichletCharacter R n → ℕ :=
fun {R} [CommMonoidWithZero R] {n} χ => sInf χ.conductorSet
```

### LSeries

Source : Mathlib/NumberTheory/LSeries/Basic.lean, lignes 161-165
```lean
/-- The value of the L-series of the sequence `f` at the point `s`
if it converges absolutely there, and `0` otherwise. -/
noncomputable
def LSeries (f : ℕ → ℂ) (s : ℂ) : ℂ :=
  ∑' n, term f s n
```

`#print` :

```
def LSeries : (ℕ → ℂ) → ℂ → ℂ :=
fun f s => ∑' (n : ℕ), LSeries.term f s n
```

### LSeries.term

Source : Mathlib/NumberTheory/LSeries/Basic.lean, lignes 72-75
```lean
/-- The `n`th term of the L-series of `f` evaluated at `s`. We set it to zero when `n = 0`. -/
noncomputable
def term (f : ℕ → ℂ) (s : ℂ) (n : ℕ) : ℂ :=
  if n = 0 then 0 else f n / n ^ s
```

`#print` :

```
def LSeries.term : (ℕ → ℂ) → ℂ → ℕ → ℂ :=
fun f s n => if n = 0 then 0 else f n / ↑n ^ s
```

Modules (`#module_of`) :

```
riemannZeta : module Mathlib.NumberTheory.LSeries.RiemannZeta
HurwitzZeta.hurwitzZetaEven : module Mathlib.NumberTheory.LSeries.HurwitzZetaEven
DirichletCharacter : module Mathlib.NumberTheory.DirichletCharacter.Basic
MulChar : module Mathlib.NumberTheory.MulChar.Basic
DirichletCharacter.LFunction : module Mathlib.NumberTheory.LSeries.DirichletContinuation
ZMod.LFunction : module Mathlib.NumberTheory.LSeries.ZMod
DirichletCharacter.IsPrimitive : module Mathlib.NumberTheory.DirichletCharacter.Basic
DirichletCharacter.conductor : module Mathlib.NumberTheory.DirichletCharacter.Basic
LSeries : module Mathlib.NumberTheory.LSeries.Basic
LSeries.term : module Mathlib.NumberTheory.LSeries.Basic
```

## 4. La carte d'identité

Pour chacun : nom donné, nom trouvé, fichier et ligne (source de Mathlib), énoncé complet (`#check @nom`), axiomes (`#print axioms`), module (`#module_of`). Tous sont dans Mathlib ; aucun n'est dans le dépôt de la démonstration. Tous les noms donnés existent tels quels, sauf le dernier, donné comme piste (« cherche du côté de »).

### Pour Re s > 1, ζ(s) = Σ 1/n^s

- Nom donné : `zeta_eq_tsum_one_div_nat_cpow`
- Nom trouvé : `zeta_eq_tsum_one_div_nat_cpow`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 207

```
@zeta_eq_tsum_one_div_nat_cpow : ∀ {s : ℂ}, 1 < s.re → riemannZeta s = ∑' (n : ℕ), 1 / ↑n ^ s
'zeta_eq_tsum_one_div_nat_cpow' depends on axioms: [propext, Classical.choice, Quot.sound]
zeta_eq_tsum_one_div_nat_cpow : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### ζ dérivable sauf en s = 1

- Nom donné : `differentiableAt_riemannZeta`
- Nom trouvé : `differentiableAt_riemannZeta`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 139

```
@differentiableAt_riemannZeta : ∀ {s : ℂ}, s ≠ 1 → DifferentiableAt ℂ riemannZeta s
'differentiableAt_riemannZeta' depends on axioms: [propext, Classical.choice, Quot.sound]
differentiableAt_riemannZeta : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### Résidu 1 en s = 1

- Nom donné : `riemannZeta_residue_one`
- Nom trouvé : `riemannZeta_residue_one`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 242

```
riemannZeta_residue_one : Filter.Tendsto (fun s => (s - 1) * riemannZeta s) (nhdsWithin 1 {1}ᶜ) (nhds 1)
'riemannZeta_residue_one' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_residue_one : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### Zéros triviaux

- Nom donné : `riemannZeta_neg_two_mul_nat_add_one`
- Nom trouvé : `riemannZeta_neg_two_mul_nat_add_one`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 173

```
riemannZeta_neg_two_mul_nat_add_one : ∀ (n : ℕ), riemannZeta (-2 * (↑n + 1)) = 0
'riemannZeta_neg_two_mul_nat_add_one' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_neg_two_mul_nat_add_one : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### Équation fonctionnelle

- Nom donné : `riemannZeta_one_sub`
- Nom trouvé : `riemannZeta_one_sub`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 178

```
@riemannZeta_one_sub : ∀ {s : ℂ},
  (∀ (n : ℕ), s ≠ -↑n) →
    s ≠ 1 →
      riemannZeta (1 - s) = 2 * (2 * ↑Real.pi) ^ (-s) * Complex.Gamma s * Complex.cos (↑Real.pi * s / 2) * riemannZeta s
'riemannZeta_one_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_one_sub : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### ζ(0) = −1/2

- Nom donné : `riemannZeta_zero`
- Nom trouvé : `riemannZeta_zero`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, ligne 151

```
riemannZeta_zero : riemannZeta 0 = -1 / 2
'riemannZeta_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_zero : module Mathlib.NumberTheory.LSeries.RiemannZeta
```

### ζ(2) = π²/6

- Nom donné : `riemannZeta_two`
- Nom trouvé : `riemannZeta_two`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/HurwitzZetaValues.lean`, ligne 226

```
riemannZeta_two : riemannZeta 2 = ↑Real.pi ^ 2 / 6
'riemannZeta_two' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_two : module Mathlib.NumberTheory.LSeries.HurwitzZetaValues
```

### Pas de zéro pour Re s ≥ 1

- Nom donné : `riemannZeta_ne_zero_of_one_le_re`
- Nom trouvé : `riemannZeta_ne_zero_of_one_le_re`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/Nonvanishing.lean`, ligne 410

```
riemannZeta_ne_zero_of_one_le_re : ∀ ⦃s : ℂ⦄, 1 ≤ s.re → riemannZeta s ≠ 0
'riemannZeta_ne_zero_of_one_le_re' depends on axioms: [propext, Classical.choice, Quot.sound]
riemannZeta_ne_zero_of_one_le_re : module Mathlib.NumberTheory.LSeries.Nonvanishing
```

### Pour Re s > 1, L(χ, s) = Σ χ(n)/n^s

- Nom donné : `DirichletCharacter.LFunction_eq_LSeries`
- Nom trouvé : `DirichletCharacter.LFunction_eq_LSeries`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, ligne 74

```
@DirichletCharacter.LFunction_eq_LSeries : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) {s : ℂ},
  1 < s.re → DirichletCharacter.LFunction χ s = LSeries (fun x => χ ↑x) s
'DirichletCharacter.LFunction_eq_LSeries' depends on axioms: [propext, Classical.choice, Quot.sound]
DirichletCharacter.LFunction_eq_LSeries : module Mathlib.NumberTheory.LSeries.DirichletContinuation
```

### L(χ, ·) dérivable sauf s = 1 pour χ = 1

- Nom donné : `DirichletCharacter.differentiableAt_LFunction`
- Nom trouvé : `DirichletCharacter.differentiableAt_LFunction`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, ligne 91

```
@DirichletCharacter.differentiableAt_LFunction : ∀ {N : ℕ} [inst : NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  s ≠ 1 ∨ χ ≠ 1 → DifferentiableAt ℂ (DirichletCharacter.LFunction χ) s
'DirichletCharacter.differentiableAt_LFunction' depends on axioms: [propext, Classical.choice, Quot.sound]
DirichletCharacter.differentiableAt_LFunction : module Mathlib.NumberTheory.LSeries.DirichletContinuation
```

### Module 1 : L = ζ

- Nom donné : `DirichletCharacter.LFunction_modOne_eq`
- Nom trouvé : `DirichletCharacter.LFunction_modOne_eq`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, ligne 66

```
@DirichletCharacter.LFunction_modOne_eq : ∀ {χ : DirichletCharacter ℂ 1}, DirichletCharacter.LFunction χ = riemannZeta
'DirichletCharacter.LFunction_modOne_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
DirichletCharacter.LFunction_modOne_eq : module Mathlib.NumberTheory.LSeries.DirichletContinuation
```

### Pas de zéro pour Re s ≥ 1

- Nom donné : `DirichletCharacter.LFunction_ne_zero_of_one_le_re`
- Nom trouvé : `DirichletCharacter.LFunction_ne_zero_of_one_le_re`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/Nonvanishing.lean`, ligne 397

```
@DirichletCharacter.LFunction_ne_zero_of_one_le_re : ∀ {N : ℕ} (χ : DirichletCharacter ℂ N) [inst : NeZero N] ⦃s : ℂ⦄,
  χ ≠ 1 ∨ s ≠ 1 → 1 ≤ s.re → DirichletCharacter.LFunction χ s ≠ 0
'DirichletCharacter.LFunction_ne_zero_of_one_le_re' depends on axioms: [propext, Classical.choice, Quot.sound]
DirichletCharacter.LFunction_ne_zero_of_one_le_re : module Mathlib.NumberTheory.LSeries.Nonvanishing
```

### Équation fonctionnelle, χ primitif

- Nom donné : « cherche du côté de » IsPrimitive.completedLFunction_one_sub
- Nom trouvé : `DirichletCharacter.IsPrimitive.completedLFunction_one_sub`
- Fichier et ligne : `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, ligne 283

```
@DirichletCharacter.IsPrimitive.completedLFunction_one_sub : ∀ {N : ℕ} [inst : NeZero N] {χ : DirichletCharacter ℂ N},
  χ.IsPrimitive →
    ∀ (s : ℂ),
      DirichletCharacter.completedLFunction χ (1 - s) =
        ↑N ^ (s - 1 / 2) * χ.rootNumber * DirichletCharacter.completedLFunction χ⁻¹ s
'DirichletCharacter.IsPrimitive.completedLFunction_one_sub' depends on axioms: [propext, Classical.choice, Quot.sound]
DirichletCharacter.IsPrimitive.completedLFunction_one_sub : module Mathlib.NumberTheory.LSeries.DirichletContinuation
```

Résultat : les treize théorèmes dépendent exactement de `[propext, Classical.choice, Quot.sound]`.

## 5. La taille du socle

Règle : pour une définition, une instance ou un opaque, son type et son corps ; pour un théorème ou un axiome, son type seulement ; pour un type inductif, son type, ses constructeurs et la famille mutuelle ; pour un constructeur, son type et son type inductif ; pour un récurseur, son type et sa famille. Les constantes atteintes sont lues avec `Expr.getUsedConstants`. Le « grand dossier » est le premier composant du module, et le deuxième pour Mathlib.

```
Socle de RiemannHypothesis : 5024 déclarations
 Par sorte :
   définitions (instances comprises) : 2128
   théorèmes (type seulement) : 2088
   constructeurs : 397
   types inductifs : 367
   autres (opaques) : 22
   récurseurs : 17
   autres (quotient) : 3
   axiomes : 2
 Axiomes rencontrés : [Classical.choice, Quot.sound]
 Par grand dossier :
   Mathlib.Algebra : 1345
   Init : 777
   Mathlib.Order : 715
   Mathlib.Basic : 454
   Mathlib.Analysis : 424
   Mathlib.MeasureTheory : 380
   Mathlib.Data : 332
   Mathlib.Topology : 318
   Mathlib.Logic : 82
   Mathlib.SetTheory : 60
   Mathlib.GroupTheory : 54
   Mathlib.LinearAlgebra : 43
   Mathlib.NumberTheory : 31
   Batteries : 6
   Mathlib.RingTheory : 3
Socle de DirichletLZerosOnLine : 5260 déclarations
 Par sorte :
   théorèmes (type seulement) : 2243
   définitions (instances comprises) : 2201
   constructeurs : 401
   types inductifs : 371
   autres (opaques) : 22
   récurseurs : 17
   autres (quotient) : 3
   axiomes : 2
 Axiomes rencontrés : [Classical.choice, Quot.sound]
 Par grand dossier :
   Mathlib.Algebra : 1430
   Init : 824
   Mathlib.Order : 715
   Mathlib.Basic : 455
   Mathlib.Analysis : 424
   Mathlib.Data : 401
   Mathlib.MeasureTheory : 380
   Mathlib.Topology : 322
   Mathlib.Logic : 83
   Mathlib.SetTheory : 60
   Mathlib.NumberTheory : 57
   Mathlib.GroupTheory : 55
   Mathlib.LinearAlgebra : 43
   Batteries : 6
   Mathlib.RingTheory : 3
   Statements : 2
Socle de Complex : 874 déclarations
 Par sorte :
   définitions (instances comprises) : 427
   théorèmes (type seulement) : 182
   constructeurs : 134
   types inductifs : 119
   récurseurs : 11
   autres (quotient) : 1
 Axiomes rencontrés : []
 Par grand dossier :
   Init : 496
   Mathlib.Algebra : 280
   Mathlib.Order : 49
   Mathlib.Data : 38
   Mathlib.Basic : 6
   Batteries : 5
code 0 durée 7 s
```

Programme (`Socle.lean`) :

```lean
import Main
open Lean Elab Command

/-- Le socle d'une constante : tout ce qu'il faut croire pour croire ce qu'elle dit.
Définition, instance, opaque : type et corps. Théorème, axiome : type seulement.
Type inductif : type, constructeurs et récurseurs. Constructeur, récurseur : type et type inductif parent. -/
partial def socle (env : Environment) (depart : Name) : NameSet := Id.run do
  let mut vus : NameSet := {}
  let mut pile : Array Name := #[depart]
  while h : pile.size > 0 do
    let n := pile.back
    pile := pile.pop
    if vus.contains n then continue
    vus := vus.insert n
    let some ci := env.find? n | continue
    let mut exprs : Array Expr := #[ci.type]
    let mut noms : Array Name := #[]
    match ci with
    | .defnInfo d => exprs := exprs.push d.value
    | .opaqueInfo d => exprs := exprs.push d.value
    | .thmInfo _ | .axiomInfo _ | .quotInfo _ => pure ()
    | .inductInfo d => noms := noms ++ d.ctors.toArray ++ d.all.toArray
    | .ctorInfo d => noms := noms.push d.induct
    | .recInfo d => noms := noms ++ d.all.toArray
    for e in exprs do
      for c in e.getUsedConstants do
        unless vus.contains c do pile := pile.push c
    for c in noms do
      unless vus.contains c do pile := pile.push c
  return vus

def sorte (ci : ConstantInfo) : String :=
  match ci with
  | .defnInfo _ => "définitions (instances comprises)"
  | .thmInfo _ => "théorèmes (type seulement)"
  | .inductInfo _ => "types inductifs"
  | .ctorInfo _ => "constructeurs"
  | .recInfo _ => "récurseurs"
  | .axiomInfo _ => "axiomes"
  | .opaqueInfo _ => "autres (opaques)"
  | .quotInfo _ => "autres (quotient)"

def dossier (env : Environment) (n : Name) : String :=
  match env.getModuleIdxFor? n with
  | none => "ce fichier"
  | some i =>
    let m := env.header.moduleNames[i.toNat]!
    match m.components with
    | `Mathlib :: b :: _ => s!"Mathlib.{b}"
    | a :: _ => a.toString
    | [] => "?"

def compter (xs : Array String) : List (String × Nat) :=
  let m : Std.HashMap String Nat := xs.foldl (fun m x => m.insert x (m.getD x 0 + 1)) {}
  (m.toList.toArray.qsort (fun a b => a.2 > b.2)).toList

elab "#socle " id:ident : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let s := socle env n
  let cis := s.toArray.filterMap env.find?
  let axs := cis.filter (fun ci => ci matches .axiomInfo _) |>.map (·.name)
  let mut out := s!"Socle de {n} : {s.size} déclarations\n Par sorte :\n"
  for (k, v) in compter (cis.map sorte) do out := out ++ s!"   {k} : {v}\n"
  out := out ++ s!" Axiomes rencontrés : {axs.qsort Name.lt |>.toList}\n Par grand dossier :\n"
  for (k, v) in compter (s.toArray.map (dossier env)) do out := out ++ s!"   {k} : {v}\n"
  logInfo out

#socle RiemannHypothesis
#socle DirichletLZerosOnLine
#socle Complex
```

Deux contrôles faits après coup (`SocleDetail.lean`, `PreuveAux.lean`) :

- « Mathlib.Basic » est un vrai dossier de cette version de Mathlib (`Mathlib/Basic/Complex/Basic.lean`, `Mathlib/Basic/Real/Basic.lean`, `Mathlib/Basic/Logic/Basic.lean`, etc.).
- Les deux déclarations du socle de `DirichletLZerosOnLine` qui viennent de `Statements` sont `DirichletLZerosOnLine` elle-même et `RiemannZetaZerosOnLine._proof_1`, une preuve auxiliaire produite automatiquement par Lean. Sortie :

```
RiemannZetaZerosOnLine._proof_1 : (1 + 1).AtLeastTwo
'RiemannZetaZerosOnLine._proof_1' depends on axioms: [propext]
```

- `propext` n'apparaît pas dans les socles : il ne sert que dans des preuves, que la règle ne suit pas. `Complex` seul n'atteint aucun axiome.

## 6. Ce qui n'a pas été fait, écarts, surprises

- Tout a été fait, étape 4 comprise (7 s, bien en dessous d'une heure).
- Écart : deux petits fichiers d'appoint (`Module.lean`, `SocleLib.lean`) ont été compilés en `.olean` dans le dossier d'appoint, pour être importés par les autres fichiers d'appoint. Rien n'a été écrit dans le dépôt ni dans `.lake/`.
- Écart : un fichier d'appoint nommé d'abord `Aux.lean` a été refusé par Lean (« module name 'Aux' is not portable ») ; il a été renommé `PreuveAux.lean`.
- Écart : le premier essai de l'étape 4 a échoué en 1 s parce que `/usr/bin/time` n'existe pas dans l'image ; relancé sans lui. Le pic de mémoire n'a donc pas été mesuré.
- Écart : `extraire.py` (petit programme de lecture des sources, sur la machine, hors du conteneur) a servi à recopier les extraits ; il ne lance ni `lake` ni `lean`.
- Nom donné, nom trouvé : identiques pour tous les noms, et l'équation fonctionnelle pour un caractère primitif est `DirichletCharacter.IsPrimitive.completedLFunction_one_sub`. `HurwitzZeta.hurwitzZetaEven` et `ZMod.LFunction` existent tels quels.
- Rien qui demande de s'arrêter : aucun axiome en plus, aucun `sorryAx`, aucun théorème de la carte d'identité dans le dépôt de la démonstration. À noter seulement : Mathlib donne à `riemannZeta 1` la valeur `(γ − log(4π)) / 2` (théorème `riemannZeta_one`), d'où l'utilité de la condition `s ≠ 1` dans l'énoncé ; et `LSeries χ s` vaut 0 hors de sa zone de convergence (commentaire de `DirichletCharacter.LFunction`), ce pour quoi les énoncés parlent de `LFunction` et non de `LSeries`.
- `git status --short` final du dépôt : vide.

Ce rapport recopie ce que Lean et les sources de Mathlib disent de ces définitions. Il ne dit pas qu'un mathématicien les a relues.
