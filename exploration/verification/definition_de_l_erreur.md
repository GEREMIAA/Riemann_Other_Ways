# L'erreur que la preuve majore : `primeError`, lue dans Lean (dépôt lsernau/grh-lean, `grh-compact`)

## 1. État retrouvé, bac à sable, durées, licence

- Date : 19 décembre 2026 (~15:25 à ~16:05 UTC).
- Dépôt : commit `72fead102f663d5c7a407964a13dc0cf9d977207`, `git status --short` vide avant et après chaque lancement. Mathlib : commit `56a005855ea17e0b0958f73ec801ae140b0a1679`, `git status --short` vide. Les cinq `#print axioms` sont inchangés :

```
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0 durée 11 s
```

- Licence du dépôt : fichier `LICENSE` (à la racine et dans `grh-compact/`), première ligne non vide : `Apache License`, puis `Version 2.0, January 2004`. `grh-compact/NOTICE` commence par « GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions (compact edition) » puis « Copyright 2026 Anthropic, PBC ». `grh-compact/ATTRIBUTION.md` liste des déclarations adaptées de Mathlib (Apache 2.0, même commit). Les extraits du dépôt recopiés ici relèvent de cette licence ; ceux de Mathlib aussi (Apache 2.0).
- Bac à sable : même volume que la vérification des 18 et 19 décembre ; image `localhost/grh-verif:1` (sans bubblewrap) ; podman sans droits d'administrateur ; `--network none` pour chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `LEAN_NUM_THREADS=8`, `taskset -c 0-7`. Rien téléchargé ; `lake` n'a rien reconstruit.
- Hors du conteneur, sans lancer `lake` ni `lean` : lecture des fichiers de source (extraits ci-dessous), lecture de `graphe.tsv` déjà produit (étape 4.5), et `comparer.py` (étape 6), qui ne lit ni n'exécute rien du dépôt.
- Durées : étape 0, 11 s ; `Erreur.lean` (étapes 1 à 4), 112 s ; `Complement.lean`, 5 s ; `comparer.py`, 0,3 s. Pic de mémoire non relevé ; aucun arrêt pour manque de mémoire.

## 2. Étape 1 : `primeError`

Nom donné : `primeError`. Nom trouvé : `primeError` (module `New.Endgame.PrimeError`).

### 1.1 `#print`, sans puis avec `pp.numericTypes`

```
def primeError : (d : ℕ) → [Fact (Nat.Prime d)] → (M : ℕ) → [NeZero M] → ℝ → ℝ :=
fun d [Fact (Nat.Prime d)] M [NeZero M] x =>
  lambdaSum d M 0 x - lambdaSum d M 1 x - Real.log x / ↑M.totient - (logDerivMean d M 1).re
def primeError : (d : ℕ) → [Fact (Nat.Prime d)] → (M : ℕ) → [NeZero M] → ℝ → ℝ :=
fun d [Fact (Nat.Prime d)] M [NeZero M] x =>
  lambdaSum d M (0 : ℕ) x - lambdaSum d M (1 : ℕ) x - Real.log x / ↑M.totient - (logDerivMean d M (1 : ℂ)).re
```

### 1.2 Source et en-tête du fichier

`grh-compact/src/New/Endgame/PrimeError.lean`, lignes 1-39 :

```lean
import Lib.Analytic.Landau.PolarLandau

/-! The remainder `primeError` written as an exact finite prime sum. For an integer a and 0 < z ≤ a,
the normalised error at z in the class 1 mod M equals the sum over ν ≤ a, ν ≡ 1, of
Λ(ν)(1−χ_K(ν))(a/ν − a/z)₊, divided by a, less log z/φ(M) and a constant. This standard rewriting of
a weighted prime sum in a residue class as an exact finite identity turns the divisibility sums
∑ λ(ν)(a/ν − a/z)₊ over ν ≤ a into `primeError` at a single z ≤ a. Related work: Davenport,
Multiplicative Number Theory.

Part of: One-sided bound for non-split primes gives a zero-free half-plane (see
New.Endgame.OneSidedCriterion).

This file: Weighted non-split prime sums; their Mellin transform has poles at zeros of
L-functions. -/

noncomputable section

open ArithmeticFunction DirichletCharacter Complex Finset Filter MeasureTheory Nat Real vonMangoldt


variable (d : ℕ) [Fact d.Prime] (M : ℕ)

/-- The weight λ(ν) = Λ(ν)(1 − (ν/d)) for ν ≡ 1 mod M, and 0 otherwise; Λ is von Mangoldt's
function and (ν/d) the Legendre symbol. -/
def lambdaClass ν := @residueClass M 1 ν * (1 - chiK d ν)

/-- The sum y^{−r} ∑_{1≤ν≤y} λ(ν) ν^{r−1}, with λ = `lambdaClass`: for r = 0 it is ∑ λ(ν)/ν, for r
= 1 it is y⁻¹ ∑ λ(ν). -/
def lambdaSum r y := (∑ k ∈ Icc 1 ⌊y⌋₊, lambdaClass d M k / k * k ^ r) / y ^ r

/-- The function φ(M)⁻¹(∑_ξ (L̃′/L̃(s, ξ·(·/d)) − L̃′/L̃(s, ξ)) − 1), summed over the characters
ξ mod M, where L̃ is `entireL`. -/
def logDerivMean [NeZero M] s :=
  (∑ ξ, (logDeriv (entireL (quadTwist ξ d)) s - logDeriv (@entireL M _ ξ) s) - 1) / φ M

/-- The remainder R_M(x) = ∑_{ν≤x} λ(ν)(1/ν − 1/x) − log x/φ(M) − Re `logDerivMean`(1), where λ(ν)
= Λ(ν)(1 − (ν/d)) for ν ≡ 1 mod M, else 0. -/
def primeError [NeZero M]
    x := lambdaSum d M 0 x - lambdaSum d M 1 x - x.log / φ M - (logDerivMean d M 1).re
```

### 1.3 Ce qu'elle atteint dans le dépôt

Règle du socle, limitée au dépôt : définition, type et corps ; théorème, énoncé seul ; type inductif, ses constructeurs. Programme : `#socle_depot` dans `Erreur.lean` (section 8).

```
Socle de primeError dans le dépôt : 12 déclarations
  primeError  [def, New.Endgame.PrimeError]
  logDerivMean  [def, New.Endgame.PrimeError]
  quadTwist  [def, Lib.General.NumberTheory.QuadField]
  chiK  [def, Lib.General.NumberTheory.QuadField]
  chiK._proof_1  [thm, Lib.General.NumberTheory.QuadField]
  quadTwist._proof_2  [thm, Lib.General.NumberTheory.QuadField]
  quadTwist._proof_1  [thm, Lib.General.NumberTheory.QuadField]
  logDerivMean._proof_2  [thm, New.Endgame.PrimeError]
  entireL  [def, Lib.General.NumberTheory.QuadField]
  logDerivMean._proof_1  [thm, New.Endgame.PrimeError]
  lambdaSum  [def, New.Endgame.PrimeError]
  lambdaClass  [def, New.Endgame.PrimeError]
```

Les définitions de cette liste, `#print` :

```
def lambdaSum : (d : ℕ) → [Fact (Nat.Prime d)] → ℕ → ℕ → ℝ → ℝ :=
fun d [Fact (Nat.Prime d)] M r y => (∑ k ∈ Finset.Icc 1 ⌊y⌋₊, lambdaClass d M k / ↑k * ↑k ^ r) / y ^ r
def lambdaClass : (d : ℕ) → [Fact (Nat.Prime d)] → ℕ → ℕ → ℝ :=
fun d [Fact (Nat.Prime d)] M ν => ArithmeticFunction.vonMangoldt.residueClass 1 ν * (1 - ↑((chiK d) ↑ν))
def logDerivMean : (d : ℕ) → [Fact (Nat.Prime d)] → (M : ℕ) → [NeZero M] → ℂ → ℂ :=
fun d [Fact (Nat.Prime d)] M [NeZero M] s =>
  (∑ ξ, (logDeriv (entireL (quadTwist ξ d)) s - logDeriv (entireL ξ) s) - 1) / ↑M.totient
def chiK : (d : ℕ) → [Fact (Nat.Prime d)] → DirichletCharacter ℤ d :=
fun d [Fact (Nat.Prime d)] => quadraticChar (ZMod d)
def quadTwist : {N : ℕ} → DirichletCharacter ℂ N → (d : ℕ) → [Fact (Nat.Prime d)] → DirichletCharacter ℂ (N * d) :=
fun {N} χ d [Fact (Nat.Prime d)] =>
  (DirichletCharacter.changeLevel ⋯) χ *
    (DirichletCharacter.changeLevel ⋯) (MulChar.ringHomComp (chiK d) (algebraMap ℤ ℂ))
def entireL : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ :=
fun {N} [NeZero N] χ => if χ = 1 then DirichletCharacter.LFunctionTrivChar₁ N else DirichletCharacter.LFunction χ
def chowlaSelbergConst : (d : ℕ) → [Fact (Nat.Prime d)] → ℝ :=
fun d [Fact (Nat.Prime d)] => Real.eulerMascheroniConstant - (logDeriv (entireL (quadTwist 1 d)) 1).re
@[reducible] def ArithmeticFunction.vonMangoldt.residueClass : {q : ℕ} → ZMod q → ℕ → ℝ :=
fun {q} a => {n | ↑n = a}.indicator fun x => ArithmeticFunction.vonMangoldt x
```

Leur source (les trois de `New.Endgame.PrimeError` sont dans l'extrait 1.2) :

`grh-compact/src/Lib/General/NumberTheory/QuadField.lean`, lignes 16-35 :

```lean
variable {N} [NeZero N] (χ : DirichletCharacter ℂ N) (d : ℕ) [Fact d.Prime]

/-- The Legendre symbol (·/d) as an integer-valued Dirichlet character modulo the prime d; for d
≡ 3 mod 4 it is the character χ_K of K = ℚ(√−d). -/
def chiK : DirichletCharacter ℤ d := open Calc in quadraticChar _

lemma chiK_eq_legendreSym (n : ℕ) : chiK d n = legendreSym d n := by simp [chiK, legendreSym]

/-- For a Dirichlet character χ mod N and a prime d, the character mod Nd that is the product of
χ and the Legendre symbol (·/d). -/
def quadTwist :=
  χ.changeLevel ⟨d, rfl⟩ * .changeLevel (by simp) ((chiK d).ringHomComp (algebraMap ..))

/-- The entire function equal to L(s, χ) if χ is not principal, and to the continuation of (s −
1)L(s, χ) if χ is principal. -/
def entireL := ite (χ = 1) (DirichletCharacter.LFunctionTrivChar₁ N) χ.LFunction

/-- For an odd prime d, the number γ − Re L'/L(1, χ), with γ Euler's constant and χ the Legendre
symbol modulo d. -/
def chowlaSelbergConst := .eulerMascheroniConstant - (logDeriv (entireL (@quadTwist 1 1 d _)) 1).re
```

Les auxiliaires `chiK._proof_1`, `quadTwist._proof_1`, `quadTwist._proof_2`, `logDerivMean._proof_1`, `logDerivMean._proof_2` sont des preuves fabriquées par Lean (énoncé seul dans le socle).

### 1.4 Les noms de Mathlib

Toutes les constantes hors dépôt citées directement par les 12 déclarations (structures d'algèbre comprises), avec module et première ligne du commentaire :

```
Constantes hors dépôt citées directement par ces déclarations : 117
  Complex  [induct, Mathlib.Basic.Complex.Basic]  Complex numbers consist of two `Real`s: a real part `re` and an imaginary part `im`. 
  DirichletCharacter  [def, Mathlib.NumberTheory.DirichletCharacter.Basic]  The type of Dirichlet characters of level `n`. 
  Eq  [induct, Init.Prelude]  The equality relation. It has one introduction rule, `Eq.refl`.
  Exists  [induct, Init.Core]  Existential quantification. If `p : α → Prop` is a predicate, then `∃ x : α, p x`
  Fact  [induct, Mathlib.Basic.Logic.Basic]  Wrapper for adding elementary propositions to the type class systems.
  Int  [induct, Init.Data.Int.Basic]  The integers.
  IsDomain  [induct, Mathlib.Algebra.Ring.Defs]  A domain is a nontrivial semiring such that multiplication by a nonzero element
  MonoidHom  [induct, Mathlib.Algebra.Group.Hom.Defs]  `M →* N` is the type of functions `M → N` that preserve the `MulOne` structure.
  Nat  [induct, Init.Prelude]  The natural numbers, starting at zero.
  NeZero  [induct, Init.Data.NeZero]  A type-class version of `n ≠ 0`.  
  Real  [induct, Mathlib.Basic.Real.Basic]  The type `ℝ` of real numbers constructed as equivalence classes of Cauchy sequences of rational
  ZMod  [def, Mathlib.Data.ZMod.Defs]  The integers modulo `n : ℕ`. 
  instCommCStarAlgebraComplex  [def, Mathlib.Analysis.CStarAlgebra.Classes]  
  instHDiv  [def, Init.Prelude]  
  instHMul  [def, Init.Prelude]  
  instHPow  [def, Init.Prelude]  
  instHSub  [def, Init.Prelude]  
  instMulNat  [def, Init.Prelude]  
  instOfNatNat  [def, Init.Prelude]  
  ite  [def, Init.Prelude]  `if c then t else e` is notation for `ite c t e`, "if-then-else", which decides to
  logDeriv  [def, Mathlib.Analysis.Calculus.LogDeriv]  The logarithmic derivative of a function defined as `deriv f /f`. Note that it will be zero
  quadraticChar  [def, Mathlib.NumberTheory.LegendreSymbol.QuadraticChar.Basic]  The quadratic character as a multiplicative character. 
  semigroupDvd  [def, Mathlib.Algebra.Divisibility.Basic]  There are two possible conventions for divisibility, which coincide in a `CommMonoid`.
  AddGroupWithOne.toAddMonoidWithOne  [def, Mathlib.Data.Int.Cast.Defs]  
  AddMonoidWithOne.toNatCast  [def, Mathlib.Data.Nat.Cast.Defs]  
  AddMonoidWithOne.toOne  [def, Mathlib.Data.Nat.Cast.Defs]  
  Algebra.algebraMap  [def, Mathlib.Algebra.Algebra.Defs]  Embedding `R →+* A` given by `Algebra` structure. 
  CStarAlgebra.toNormedAlgebra  [def, Mathlib.Analysis.CStarAlgebra.Classes]  
  Classical.decEq  [def, Mathlib.Basic.Logic.Basic]  Any type `α` has decidable equality classically. 
  CommCStarAlgebra.toCStarAlgebra  [def, Mathlib.Analysis.CStarAlgebra.Classes]  
  CommGroup.toGroup  [def, Mathlib.Algebra.Group.Defs]  
  CommGroupWithZero.toCommMonoidWithZero  [def, Mathlib.Algebra.GroupWithZero.Defs]  
  CommMagma.toMul  [def, Mathlib.Algebra.Group.Semigroup]  
  CommRing.toCommMonoid  [def, Mathlib.Algebra.Ring.Defs]  
  CommRing.toCommSemiring  [def, Mathlib.Algebra.Ring.Defs]  
  CommRing.toRing  [def, Mathlib.Algebra.Ring.Defs]  
  CommSemigroup.toCommMagma  [def, Mathlib.Algebra.Group.Semigroup]  
  CommSemigroup.toSemigroup  [def, Mathlib.Algebra.Group.Semigroup]  
  CommSemiring.toCommMonoidWithZero  [def, Mathlib.Algebra.Ring.Defs]  
  CommSemiring.toSemiring  [def, Mathlib.Algebra.Ring.Defs]  
  Complex.commRing  [def, Mathlib.Basic.Complex.Basic]  
  Complex.instAddCommMonoid  [def, Mathlib.Basic.Complex.Basic]  This shortcut instance ensures we do not find `AddCommMonoid` via the noncomputable
  Complex.instDenselyNormedField  [def, Mathlib.Analysis.Complex.Basic]  
  Complex.instDivInvMonoid  [def, Mathlib.Basic.Complex.Basic]  
  Complex.instField  [def, Mathlib.Basic.Complex.Basic]  
  Complex.instNatCast  [def, Mathlib.Basic.Complex.Basic]  
  Complex.instOne  [def, Mathlib.Basic.Complex.Basic]  
  Complex.instRing  [def, Mathlib.Basic.Complex.Basic]  This shortcut instance ensures we do not find `Ring` via the noncomputable `Complex.field`
  Complex.instSemiring  [def, Mathlib.Basic.Complex.Basic]  This shortcut instance ensures we do not find `Semiring` via the noncomputable
  Complex.instSub  [def, Mathlib.Basic.Complex.Basic]  
  Complex.re  [def, Mathlib.Basic.Complex.Basic]  The real part of a complex number. 
  DFunLike.coe  [def, Mathlib.Basic.FunLike.Basic]  The coercion from `F` to a function. 
  DenselyNormedField.toNontriviallyNormedField  [def, Mathlib.Analysis.Normed.Field.Basic]  A densely normed field is always a nontrivially normed field.
  DirichletCharacter.LFunction  [def, Mathlib.NumberTheory.LSeries.DirichletContinuation]  The unique meromorphic function `ℂ → ℂ` which agrees with `∑' n : ℕ, χ n / n ^ s` wherever the
  DirichletCharacter.LFunctionTrivChar₁  [def, Mathlib.NumberTheory.LSeries.DirichletContinuation]  The function obtained by "multiplying away" the pole of `L χ` for a trivial Dirichlet
  DirichletCharacter.changeLevel  [def, Mathlib.NumberTheory.DirichletCharacter.Basic]  A function that modifies the level of a Dirichlet character to some multiple
  DirichletCharacter.fintype  [def, Mathlib.NumberTheory.DirichletCharacter.Orthogonality]  
  DivInvMonoid.toDiv  [def, Mathlib.Algebra.Group.DivInvMonoid]  
  DivInvMonoid.toMonoid  [def, Mathlib.Algebra.Group.DivInvMonoid]  
  Dvd.dvd  [def, Init.Prelude]  Divisibility. `a ∣ b` (typed as `\|`) means that there is some `c` such that `b = a * c`. 
  Field.toSemifield  [def, Mathlib.Algebra.Field.Defs]  
  Finset.Icc  [def, Mathlib.Order.Interval.Finset.Defs]  The finset $[a, b]$ of elements `x` such that `a ≤ x` and `x ≤ b`. Basically `Set.Icc a b` as a
  Finset.sum  [def, Mathlib.Algebra.BigOperators.Group.Finset.Defs]  `∑ x ∈ s, f x` is the sum of `f x` as `x` ranges over the elements
  Finset.univ  [def, Mathlib.Data.Fintype.Defs]  `univ` is the universal finite set of type `Finset α` implied from
  FloorRing.toFloorSemiring  [def, Mathlib.Algebra.Order.Floor.Defs]  
  Group.toDivInvMonoid  [def, Mathlib.Algebra.Group.Defs]  
  HDiv.hDiv  [def, Init.Prelude]  `a / b` computes the result of dividing `a` by `b`.
  HMul.hMul  [def, Init.Prelude]  `a * b` computes the product of `a` and `b`.
  HPow.hPow  [def, Init.Prelude]  `a ^ b` computes `a` to the power of `b`.
  HSub.hSub  [def, Init.Prelude]  `a - b` computes the difference of `a` and `b`.
  Int.cast  [def, Init.Data.Int.Basic]  The canonical homomorphism `Int → R`. In most use cases, the target type will have a ring structure,
  Int.instCommRing  [def, Mathlib.Algebra.Ring.Int.Defs]  
  Int.instCommSemiring  [def, Mathlib.Algebra.Ring.Int.Defs]  
  Monoid.toMulOneClass  [def, Mathlib.Algebra.Group.Monoid]  
  Monoid.toNPow  [def, Mathlib.Algebra.Group.Monoid]  
  MonoidHom.instFunLike  [def, Mathlib.Algebra.Group.Hom.Defs]  
  MulChar.commGroup  [def, Mathlib.NumberTheory.MulChar.Basic]  The commutative group structure on `MulChar R R'`. 
  MulChar.hasMul  [def, Mathlib.NumberTheory.MulChar.Basic]  
  MulChar.hasOne  [def, Mathlib.NumberTheory.MulChar.Basic]  
  MulChar.instFunLike  [def, Mathlib.NumberTheory.MulChar.Basic]  
  MulChar.ringHomComp  [def, Mathlib.NumberTheory.MulChar.Basic]  We can post-compose a multiplicative character with a ring homomorphism. 
  MulOneClass.toMulOne  [def, Mathlib.Algebra.Group.Monoid]  
  MulZeroClass.toZero  [def, Mathlib.Algebra.GroupWithZero.Defs]  
  NPow.toPow  [def, Mathlib.Algebra.Group.Monoid]  
  Nat.Prime  [def, Mathlib.Data.Nat.Prime.Defs]  `Nat.Prime p` means that `p` is a prime number, that is, a natural number
  Nat.cast  [def, Init.Data.Cast]  The canonical homomorphism `Nat → R`. In most use cases, the target type will have a (semi)ring
  Nat.floor  [def, Mathlib.Algebra.Order.Floor.Defs]  `⌊a⌋₊` is the greatest natural `n` such that `n ≤ a`. If `a` is negative, then `⌊a⌋₊ = 0`. 
  Nat.instCommSemigroup  [def, Mathlib.Algebra.Group.Nat.Defs]  
  Nat.instLocallyFiniteOrder  [def, Mathlib.Order.Interval.Finset.Nat]  
  Nat.instMulZeroClass  [def, Mathlib.Algebra.GroupWithZero.Nat]  
  Nat.instPreorder  [def, Mathlib.Data.Nat.Basic]  
  Nat.totient  [def, Mathlib.Data.Nat.Totient]  Euler's totient function. This counts the number of naturals strictly less than `n` which are
  OfNat.ofNat  [def, Init.Prelude]  The `OfNat.ofNat` function is automatically inserted by the parser when
  One.toOfNat1  [def, Init.Data.Zero]  
  Real.instAddCommMonoid  [def, Mathlib.Basic.Real.Basic]  
  Real.instDivInvMonoid  [def, Mathlib.Basic.Real.Basic]  
  Real.instFloorRing  [def, Mathlib.Algebra.Order.Archimedean.Real.Basic]  
  Real.instIntCast  [def, Mathlib.Basic.Real.Basic]  
  Real.instMonoid  [def, Mathlib.Basic.Real.Basic]  
  Real.instMul  [def, Mathlib.Basic.Real.Basic]  
  Real.instNatCast  [def, Mathlib.Basic.Real.Basic]  
  Real.instOne  [def, Mathlib.Basic.Real.Basic]  
  Real.instRing  [def, Mathlib.Basic.Real.Basic]  
  Real.instSub  [def, Mathlib.Basic.Real.Basic]  
  Real.linearOrder  [def, Mathlib.Basic.Real.Basic]  
  Real.log  [def, Mathlib.Analysis.SpecialFunctions.Log.Basic]  The real logarithm function, equal to the inverse of the exponential for `x > 0`,
  Real.partialOrder  [def, Mathlib.Basic.Real.Basic]  
  Real.semiring  [def, Mathlib.Basic.Real.Basic]  
  Ring.toAddGroupWithOne  [def, Mathlib.Algebra.Ring.Defs]  
  Ring.toIntAlgebra  [def, Mathlib.Algebra.Algebra.Basic]  Ring ⥤ ℤ-Alg 
  Semifield.toCommGroupWithZero  [def, Mathlib.Algebra.Field.Defs]  
  ZMod.commRing  [def, Mathlib.Data.ZMod.Defs]  
  ZMod.decidableEq  [def, Mathlib.Data.ZMod.Defs]  
  ZMod.fintype  [def, Mathlib.Data.ZMod.Defs]  
  ZMod.instField  [def, Mathlib.Algebra.Field.ZMod]  Field structure on `ZMod p` if `p` is prime. 
  Zero.ofOfNat0  [def, Init.Data.Zero]  
  ArithmeticFunction.vonMangoldt.residueClass  [def, Mathlib.NumberTheory.LSeries.PrimesInAP]  The von Mangoldt function restricted to the residue class `a` mod `q`.
```

Hors structures d'algèbre générales, `#check` et première ligne du commentaire :

```
@ArithmeticFunction.vonMangoldt.residueClass : {q : ℕ} → ZMod q → ℕ → ℝ
ArithmeticFunction.vonMangoldt.residueClass — The von Mangoldt function restricted to the residue class `a` mod `q`. 
ArithmeticFunction.vonMangoldt : ArithmeticFunction ℝ
ArithmeticFunction.vonMangoldt — The `vonMangoldt` function is the function on natural numbers that returns `log p` if the input can
quadraticChar : (F : Type u_1) → [inst : Field F] → [Fintype F] → [DecidableEq F] → MulChar F ℤ
quadraticChar — The quadratic character as a multiplicative character. 
Nat.totient : ℕ → ℕ
Nat.totient — Euler's totient function. This counts the number of naturals strictly less than `n` which are
Real.log : ℝ → ℝ
Real.log — The real logarithm function, equal to the inverse of the exponential for `x > 0`,
@logDeriv : {𝕜 : Type u_1} →
  {𝕜' : Type u_2} →
    [inst : NontriviallyNormedField 𝕜] →
      [inst_1 : NontriviallyNormedField 𝕜'] → [NormedAlgebra 𝕜 𝕜'] → (𝕜 → 𝕜') → 𝕜 → 𝕜'
logDeriv — The logarithmic derivative of a function defined as `deriv f /f`. Note that it will be zero
@Finset.sum : {ι : Type u_1} → {M : Type u_2} → [AddCommMonoid M] → Finset ι → (ι → M) → M
Finset.sum — `∑ x ∈ s, f x` is the sum of `f x` as `x` ranges over the elements
@Finset.Icc : {α : Type u_1} → [inst : Preorder α] → [LocallyFiniteOrder α] → α → α → Finset α
Finset.Icc — The finset $[a, b]$ of elements `x` such that `a ≤ x` and `x ≤ b`. Basically `Set.Icc a b` as a
@Nat.floor : {α : Type u_1} → [inst : Semiring α] → [inst_1 : PartialOrder α] → [FloorSemiring α] → α → ℕ
Nat.floor — `⌊a⌋₊` is the greatest natural `n` such that `n ≤ a`. If `a` is negative, then `⌊a⌋₊ = 0`. 
@DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ
DirichletCharacter.LFunction — The unique meromorphic function `ℂ → ℂ` which agrees with `∑' n : ℕ, χ n / n ^ s` wherever the
DirichletCharacter.LFunctionTrivChar₁ : (n : ℕ) → [NeZero n] → ℂ → ℂ
DirichletCharacter.LFunctionTrivChar₁ — The function obtained by "multiplying away" the pole of `L χ` for a trivial Dirichlet
@DirichletCharacter.changeLevel : {R : Type u_1} →
  [inst : CommMonoidWithZero R] → {n m : ℕ} → n ∣ m → DirichletCharacter R n →* DirichletCharacter R m
DirichletCharacter.changeLevel — A function that modifies the level of a Dirichlet character to some multiple
@MulChar.ringHomComp : {R : Type u_1} →
  [inst : CommMonoid R] →
    {R' : Type u_2} →
      [inst_1 : CommRing R'] → {R'' : Type u_3} → [inst_2 : CommRing R''] → MulChar R R' → (R' →+* R'') → MulChar R R''
MulChar.ringHomComp — We can post-compose a multiplicative character with a ring homomorphism. 
Real.eulerMascheroniConstant : ℝ
Real.eulerMascheroniConstant — The Euler-Mascheroni constant `γ`.
```

`#print ArithmeticFunction.vonMangoldt.residueClass` (Mathlib) :

```
@[reducible] def ArithmeticFunction.vonMangoldt.residueClass : {q : ℕ} → ZMod q → ℕ → ℝ :=
fun {q} a => {n | ↑n = a}.indicator fun x => ArithmeticFunction.vonMangoldt x
```

## 3. Étape 2 : `entireL`

`#print` :

```
def entireL : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ :=
fun {N} [NeZero N] χ => if χ = 1 then DirichletCharacter.LFunctionTrivChar₁ N else DirichletCharacter.LFunction χ
```

Source et commentaire : extrait de `QuadField.lean` en 1.3 (lignes 29-31).

Ce qu'elle atteint dans le dépôt :

```
Socle de entireL dans le dépôt : 1 déclarations
  entireL  [def, Lib.General.NumberTheory.QuadField]
Constantes hors dépôt citées directement par ces déclarations : 21
  Complex  [induct, Mathlib.Basic.Complex.Basic]  Complex numbers consist of two `Real`s: a real part `re` and an imaginary part `im`. 
  DirichletCharacter  [def, Mathlib.NumberTheory.DirichletCharacter.Basic]  The type of Dirichlet characters of level `n`. 
  Eq  [induct, Init.Prelude]  The equality relation. It has one introduction rule, `Eq.refl`.
  Nat  [induct, Init.Prelude]  The natural numbers, starting at zero.
  NeZero  [induct, Init.Data.NeZero]  A type-class version of `n ≠ 0`.  
  ZMod  [def, Mathlib.Data.ZMod.Defs]  The integers modulo `n : ℕ`. 
  ite  [def, Init.Prelude]  `if c then t else e` is notation for `ite c t e`, "if-then-else", which decides to
  Classical.decEq  [def, Mathlib.Basic.Logic.Basic]  Any type `α` has decidable equality classically. 
  CommGroupWithZero.toCommMonoidWithZero  [def, Mathlib.Algebra.GroupWithZero.Defs]  
  CommRing.toCommMonoid  [def, Mathlib.Algebra.Ring.Defs]  
  Complex.instField  [def, Mathlib.Basic.Complex.Basic]  
  DirichletCharacter.LFunction  [def, Mathlib.NumberTheory.LSeries.DirichletContinuation]  The unique meromorphic function `ℂ → ℂ` which agrees with `∑' n : ℕ, χ n / n ^ s` wherever the
  DirichletCharacter.LFunctionTrivChar₁  [def, Mathlib.NumberTheory.LSeries.DirichletContinuation]  The function obtained by "multiplying away" the pole of `L χ` for a trivial Dirichlet
  Field.toSemifield  [def, Mathlib.Algebra.Field.Defs]  
  MulChar.hasOne  [def, Mathlib.NumberTheory.MulChar.Basic]  
  MulZeroClass.toZero  [def, Mathlib.Algebra.GroupWithZero.Defs]  
  Nat.instMulZeroClass  [def, Mathlib.Algebra.GroupWithZero.Nat]  
  OfNat.ofNat  [def, Init.Prelude]  The `OfNat.ofNat` function is automatically inserted by the parser when
  One.toOfNat1  [def, Init.Data.Zero]  
  Semifield.toCommGroupWithZero  [def, Mathlib.Algebra.Field.Defs]  
  ZMod.commRing  [def, Mathlib.Data.ZMod.Defs]
```

`#print` de la définition de Mathlib utilisée pour le caractère trivial :

```
@[reducible] def DirichletCharacter.LFunctionTrivChar₁ : (n : ℕ) → [NeZero n] → ℂ → ℂ :=
fun n [NeZero n] =>
  Function.update (fun s => (s - 1) * DirichletCharacter.LFunctionTrivChar n s) 1 (∏ p ∈ n.primeFactors, (1 - (↑p)⁻¹))
DirichletCharacter.LFunctionTrivChar₁ : module Mathlib.NumberTheory.LSeries.DirichletContinuation
```

Théorèmes du dépôt écrits à la main dont l'énoncé cite à la fois `entireL` et `DirichletCharacter.LFunction` (programme `#enonces_avec`, section 8) :

```
théorèmes du dépôt écrits à la main dont l'énoncé cite entireL et DirichletCharacter.LFunction : 0
[]
```

Aucun. Le lien entre les deux est la définition elle-même. Dans la preuve de `New.grh` (section 5), il passe par `rw [entireL]` suivi de `grind [LFunction_changeLevel, changeLevel_eq_one_iff]`.

## 4. Étape 3 : `Parameters`

```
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
@[reducible] def Parameters.N₁ : Parameters → ℕ → ℕ :=
fun P s => P.N₀ * towerDeg s
def Parameters.c : Parameters → ℝ :=
fun P =>
  ↑⋯.choose + (2 * ↑P.d + 6) +
    (↑P.N₀ + |chowlaSelbergConst P.d| +
      ∑ w ∈ primitiveRoots P.N₀ ℂ,
        |Real.log ‖Polynomial.eval w (Polynomial.derivative (Polynomial.cyclotomic P.N₀ ℂ))‖|)
def towerDeg : ℕ → ℕ :=
fun s => 3 ^ (Nat.log 3 s + 5) * 2 ^ s
class PrimeSevenModEight (d : ℕ) : Prop
number of parameters: 1
parents:
  PrimeSevenModEight.toFact : Fact (Nat.Prime d)
fields:
  Fact.out : Nat.Prime d
  PrimeSevenModEight.mod_eight : d % 8 = 7
constructor:
  PrimeSevenModEight.mk {d : ℕ} [toFact : Fact (Nat.Prime d)] (mod_eight : d % 8 = 7) : PrimeSevenModEight d
field notation resolution order:
  PrimeSevenModEight, Fact
```

`grh-compact/src/New/Data/Different.lean`, lignes 21-44 :

```lean
/-- The fixed parameters: a positive multiple N₀ of 18480 and a prime d ≡ N₀/2 − 1 mod N₀
(stated as: N₀ divides 2(d + 1), not d + 1). -/
@[local grind] structure Parameters where
  (N₀ d : ℕ)
  dvd_N₀ : 18480 ∣ N₀
  d_prime : d.Prime
  /-- `d ≡ N₀/2 - 1 mod N₀`. -/
  d_congr : N₀ ∣ 2 * (d + 1) ∧ ¬N₀ ∣ d + 1

namespace Parameters

variable (P : Parameters) (s) {p : ℕ}

instance : NeZero P.N₀ := ⟨by grind [zero_dvd_iff]⟩

@[local grind! .] instance instHeegD : PrimeSevenModEight P.d :=
  @.mk _ ⟨P.4⟩ (by grind [→ dvd_trans])

/-- The natural number 3^c 2^s with c = ⌊log₃ s⌋ + 5, so that 81s < 3^c ≤ 243s for s ≥ 1; c = 5
for s = 0. -/
def _root_.towerDeg := 3 ^ (.log 3 s + 5) * 2 ^ s deriving NeZero

/-- The natural number N₁ = 3^c 2^s N₀, where 3^c 2^s = `towerDeg` s. -/
abbrev N₁ := P.N₀ * towerDeg s
```

`grh-compact/src/New/Data/AdmissibleData.lean`, lignes 12-18 :

```lean
/-- The constant C + 2d + 6 + N₀ + |`chowlaSelbergConst` d| + ∑_ξ |log |P₀'(ξ)||, with C chosen from
`Parameters.exists_isJetConjugate_generator` and ξ the roots of the cyclotomic polynomial P₀ of
order N₀. -/
def Parameters.c P := (exists_isJetConjugate_generator P).choose + (2 * P.d + 6) +
  (P.N₀ + |chowlaSelbergConst P.d| + ∑ w ∈ primitiveRoots
  P.N₀ ℂ, |‖(Polynomial.cyclotomic P.N₀ ℂ).derivative.eval w‖.log|)

```

`grh-compact/src/Lib/General/NumberTheory/QuadField.lean`, lignes 39-40 :

```lean
/-- The natural number d is a prime congruent to 7 modulo 8. -/
class PrimeSevenModEight extends Fact d.Prime where mod_eight : d % 8 = 7
```

## 5. Étape 4 : le haut de la preuve

### 4.1 `New.grh` (22 lignes, commentaire compris)

`grh-compact/src/New/Main.lean`, lignes 169-190 :

```lean
/-- The generalised Riemann hypothesis for Dirichlet L-functions, in half-plane form: for every
N ≥ 1 and every Dirichlet character χ mod N, L(s, χ) ≠ 0 when Re s > 1/2, the pole s = 1 of the
principal character excepted.

No Dirichlet L-function vanishes in Re s > 1/2. -/
lemma New.grh : DirichletLNonvanishingRightOfHalf := fun q _ χ ρ hρ pole zero ↦ by
  -- `51` gives `ε < 1 / 100` and `8 ε + 1 / 2 < re ρ`
  set ε := (ρ.re ⊓ 1 - 2⁻¹) / 51
  -- pass to the modulus `N₀ = 18480 q` and the class `N₀ / 2 - 1`, whose square is `1`
  have induced : entireL (χ.changeLevel (dvd_mul_left q 18480)) ρ = 0 := by
    rw [entireL]
    grind [LFunction_changeLevel, changeLevel_eq_one_iff]
  refine entireL_ne_zero_of_primeError_le (β := 8 * ε + 2⁻¹) (by grind)
    (.of_mul_eq_one (9240 * q - 1) (by grind [natCast_self (18480 * q)]) :
    IsUnit (9240 * q - 1 : ZMod (_ * q))) (fun d h ↦ ?_) ρ (by grind) _ induced
  -- each prime `d` of the class gives parameters, and `eventually_primeError_le_rpow` is the bound
  -- that is asked for
  let P := mk _ d ⟨q, rfl⟩ d.2 (by
    simp [← natCast_eq_zero_iff, h]; norm_cast; simp [↓natCast_eq_zero_iff, ← mul_assoc,
      mul_dvd_mul_iff_right])
  exact ⟨⟨P.instHeegD.2, (P.coprime_N₁_d 0).coprime_mul_right⟩,
    eventually_primeError_le_rpow P (by grind)⟩
```

### 4.2 `eventually_primeError_le_rpow` (21 lignes, commentaire compris)

`grh-compact/src/New/Main.lean`, lignes 147-167 :

```lean
/-- One-sided bound: for parameters N₀, d as in `Parameters` and 0 < ε < 1/100, the remainder
R_{N₀}(x) (`primeError`) is at most x^{8ε − 1/2} for all large x. -/
lemma eventually_primeError_le_rpow (P : Parameters) {ε : ℝ} (h : 0 < ε / 6 ∧ ε < 1 / 100) :
    ∀ᶠ x in atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1) := by
  filter_upwards [h.elim (exists_data P), tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)
    ((isPolar_primeError PrimeSevenModEight.mod_eight (P.coprime_N₁_d
    0).coprime_mul_right).exists_window_sub_mul_le (isPolar_primeError PrimeSevenModEight.mod_eight
    P.d.coprime_one_left))] with x ⟨D, _, _, l, e, H'⟩ W
  subst x; simp only [log_exp, Set.mem_preimage, ← exp_mul] at *
  obtain := D.hasLogLower_of_le H', D.scale
  -- move `log x₁` to a point `u` of the window where `R_{N₀} - (#tops / #thick) R₁ ≤ x ^ (-10⁶)`
  obtain ⟨u, ⟨a, b⟩, w⟩ := W (towerDeg D.s / #D.thick) ⟨by bound, D.le_of_hasLogBound⟩
  let D' := {D with logX₁ := u, scale := by grw [b, l] <;> grind}
  have := D'.hasLogLower_of_le H'
  calc primeError P.d P.N₀ D.x = D'.m * D'.remainder / D'.m / D'.a / #D.thick + (primeError P.d P.N₀
      D'.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D'.x₁) := by simp [remainder_eq, tops,
      card_placeClass_eq, field, HasLogBound.pos D', ne_of_gt]
    _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp
      (-(1e6 * D.logX)) := by grw [star_inequality, w]
    -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`
    _ ≤ _ := D'.le_of_hasLogBound (by grind)
```

### 4.3 Le critère et `star_inequality`

`grh-compact/src/New/Endgame/OneSidedCriterion.lean`, lignes 1-30 :

```lean
import New.Endgame.PrimeError
import Lib.Analytic.QuadraticTwist.ZeroFreeTwist

/-! A good second scale in every long window. If E and E' are O(e^v) and their transforms
∫E(v)e^((1−s)v)dv continue with no pole in Re s ≥ 1, then for large t and any X in [0, e^t] some u
in [t, t²] has E(u) − X E'(u) ≤ e^(−t), which replaces a pointwise prime number theorem in
progressions when the second scale of (⋆) is chosen. Localised one-sided bounds and sign changes for
prime-sum errors are known. Related work: Pintz, On the sign changes of π(x) − li(x), 1976–78;
Kaczorowski, On sign-changes in the remainder-term of the prime-number formula, 1984.

One-sided bound for non-split primes gives a zero-free half-plane. If β > 1/2 and, for every prime d
of a unit class mod M forcing d ≡ 7 mod 8, the normalised error at x in the weighted count of
primes ≡ 1 mod M not split in Q(√−d) is eventually ≤ x^(β−1), then L(s,χ) has no zero in Re s > β
for χ mod M, and this takes (⋆) to GRH. It is known that a one-sided bound for a weighted sum over
primes 1 mod q gives a zero-free half-plane if there are no real zeros. Related work: M. Suzuki, On
variants of Chebyshev's conjecture, arXiv 2411.07436, 2024; Montgomery–Vaughan, Multiplicative
Number Theory I, §15.1–15.2, 2007; Landau, Über einen Satz von Tschebyschef, 1905.

This file: One-sided bound gives a zero-free half-plane; small value in every long window. -/

open Complex Filter Nat Real Set MeasureTheory Topology

/-- One-sided criterion: let β > 1/2 and a be a unit mod M such that every prime d ≡ a is ≡ 7 mod 8,
prime to M, with R_M(x) ≤ x^{β−1} for large x (`primeError`). Then `entireL` χ has no zero in Re
s > β for any χ mod M.

One-sided bound for non-split primes gives a zero-free half-plane. -/
lemma entireL_ne_zero_of_primeError_le {M} [NeZero M] {a : ZMod M} {β} (hβ : 1 / 2 < β)
  (ha : IsUnit a) (h : ∀ d : Primes, d = a → (d.1 % 8 = 7 ∧ M.Coprime d) ∧ ∀ᶠ x in atTop, primeError
  d M x ≤ x ^ (β - 1)) ρ (hρ : β < ρ.re) (χ : DirichletCharacter ℂ M) : entireL χ ρ ≠ 0 := by
```

`grh-compact/src/New/Main.lean`, lignes 117-121 :

```lean
/-- The main inequality for admissible data D: m·rem ≤ (log b)²·𝓑, where rem is the remainder
`Data.remainder` and 𝓑 = f·a·(log b)³ is `Data.budget`.

The inequality (⋆): upper bound for weighted non-split primes. -/
lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
```

L'en-tête de `New/Main.lean` (lignes 1-115) contient le plan de la preuve ; il n'est pas recopié ici en entier.

### 4.4 Les énoncés des huit premiers maillons de la plus longue chaîne

```
New.grh : DirichletLNonvanishingRightOfHalf
eventually_primeError_le_rpow : ∀ (P : Parameters) {ε : ℝ},
  0 < ε / 6 ∧ ε < 1 / 100 → ∀ᶠ (x : ℝ) in Filter.atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1)
@entireL_ne_zero_of_primeError_le : ∀ {M : ℕ} [inst : NeZero M] {a : ZMod M} {β : ℝ},
  1 / 2 < β →
    IsUnit a →
      (∀ (d : Nat.Primes),
          ↑↑d = a → (↑d % 8 = 7 ∧ M.Coprime ↑d) ∧ ∀ᶠ (x : ℝ) in Filter.atTop, primeError (↑d) M x ≤ x ^ (β - 1)) →
        ∀ (ρ : ℂ), β < ρ.re → ∀ (χ : DirichletCharacter ℂ M), entireL χ ρ ≠ 0
@star_inequality : ∀ {P : Parameters} {D : Data P}, ↑D.m * D.remainder ≤ D.logB ^ 2 * D.budget
@Data.integral_forms_long : ∀ {P : Parameters} {D : Data P} {n : ℕ} {y : Fin n → SubmoduleElem D.rows} {δ V : ℝ},
  LinearIndependent ℂ y →
    (1 - 4 / D.b ^ 2) * ↑D.rowDim ≤ ↑n →
      D.IndexLe y δ →
        (∀ (σ : ℂ ≃+* ℂ), LevelPlaces.LevelForm.covolumeSq (⇑(D.Θ 1) ∘ y) σ ≤ Real.exp V) →
          ↑D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ
@Data.heightLe_volume_ratio_sq : ∀ {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist},
  D.IsFitFamily θ →
    HeightLe (2 * ↑D.rowDim * (2 * (D.logB * D.budget) - D.mainHeight)) fun ι => D.𝔷 1 ^ 2 / D.𝔷 (θ ι) ^ 2
@Data.heightLe_liftVolume_ratio : ∀ {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist},
  D.IsFitFamily θ →
    ∀ (j : ↑D.LiftIndex),
      HeightLe (↑D.rowDim * (↑D.k * (D.logB * D.B₀ - D.dirCost))) fun ι => D.liftVolume 1 ↑j / D.liftVolume (θ ι) ↑j
@exists_comparison_forms : ∀ {P : Parameters} {D : Data P} (j : ↑D.LiftIndex),
  ∃ γ A gl,
    (∀ (ϑ : D.Twist), γ ϑ ≠ 0 ∧ ↑‖γ ϑ / γ 1‖ ^ 2 = Data.heckeValueProd j ϑ / Data.heckeValueProd j 1) ∧
      (∀ (ϑ : D.Twist), LinearMap.adjoint (D.goodLift ϑ.toTameChar ↑j) ∘ₗ gl ϑ = γ ϑ • A) ∧
        Function.Surjective ⇑A ∧
          (∀ (ϑ : D.Twist) (y : SubmoduleElem (D.goodForms (D.spaceW ↑j))),
              (D.auxPair ϑ.toTameChar ↑j).IsTested D.e₀ (D.goodLift ϑ.toTameChar ↑j).rangeᗮ
                ((gl ϑ) ((LinearMap.adjoint A) y))) ∧
            (∀ (ϑ : D.Twist) (ζ : Data.Tables j) (l : ℕ) [inst : Fact (Nat.Prime l)] (φ : PadicPlace l),
                l.Coprime ϑ.levelNorm →
                  (∀ (a : Data.MemberIndex j × D.SmallClasses),
                      weylGauge (Data.untwistedAuxPair j).colsMinus 0 (Quotient.out a.2) (star (ζ.ofLp a)) ≤ 1) →
                    (gl ϑ) ζ ∈ LevelPlaces.LevelForm.integralForms φ) ∧
              ∀ (ζ : Data.Tables j) (σ : ℂ ≃+* ℂ),
                ↑(smallHookNumber j) * LevelPlaces.LevelForm.normSqAt ((gl 1) ζ) σ ≤
                  Real.exp (2 * (↑D.r * D.B₀)) * ∑ a, weylNormSq (⇑σ ∘ ζ.ofLp a)
@Data.finrank_rows_ne_zero : ∀ {P : Parameters} (D : Data P), Module.finrank ℂ (SubmoduleElem D.rows) ≠ 0
@Data.ramifiedColumns_fill_rows : ∀ {P : Parameters} (D : Data P) (c : ℂˣ),
  IsSpread (fun x => D.goodProjTranslate x ∘ₗ D.poincare ∘ₗ (↑c • D.ramifyingOp Finset.univ)) (D.b ^ 2)⁻¹
@Data.finrank_rows_le_mass : ∀ {P : Parameters} (D : Data P),
  ↑D.rowDim ≤ ↑(Nat.card D.G) * D.filling.besselDegree * mass D.E D.r
code 0 durée 112 s
```

### 4.5 Qui cite `primeError`

Règle : déclarations du dépôt écrites à la main (règle du rapport `mesure_du_neuf.md`) dont le type ou le corps cite directement `primeError` ; lu dans `graphe.tsv`, hors conteneur. Résultat : 6 (les mêmes en traversant les auxiliaires).

```
Data.remainder_eq  [thm, New.Endgame.ShortAndEnough]
New.grh  [thm, New.Main]
entireL_ne_zero_of_primeError_le  [thm, New.Endgame.OneSidedCriterion]
eventually_primeError_le_rpow  [thm, New.Main]
isPolar_primeError  [thm, New.Endgame.PrimeError]
primeError_eq_sum  [thm, New.Endgame.PrimeError]
```

Énoncés de ceux qui ne figurent pas déjà plus haut :

```
@Data.remainder_eq : ∀ {P : Parameters} (D : Data P),
  D.remainder =
    ↑D.a * (↑D.thick.card * (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + ↑D.tops.card * primeError P.d 1 D.x₁)
@isPolar_primeError : ∀ {d : ℕ} [inst : Fact (Nat.Prime d)] {M : ℕ} [inst_1 : NeZero M],
  d % 8 = 7 →
    M.Coprime d →
      IsPolar (fun x => primeError d M (Real.exp x)) fun s =>
        (∑ ξ, (↑(analyticOrderNatAt (entireL ξ) s) - ↑(analyticOrderNatAt (entireL (quadTwist ξ d)) s))) / ↑M.totient /
          (s * (1 - s))
@primeError_eq_sum : ∀ {d : ℕ} [inst : Fact (Nat.Prime d)] {M : ℕ} [inst_1 : NeZero M] (A : ℕ) {z : ℝ},
  0 < z →
    z ≤ ↑A →
      primeError d M z =
        ∑ ν ∈ Finset.Icc 1 A, lambdaClass d M ν * (↑A / ↑ν - ↑A / z)⁺ / ↑A - Real.log z / ↑M.totient -
          (logDerivMean d M 1).re
code 0 durée 5 s
```

## 6. Étape 5 : ce qu'en dit la version lisible

Nom donné : `primeError`. Nom trouvé dans `grh/src/` : `New.primeRemainder` (aucune définition `primeError`). Critère : `New.LFunction_ne_zero_of_primeRemainder_le`. `star_inequality` : même nom, énoncé différent.

`grh/src/New/Reduction/Zeros/PrimeError.lean`, lignes 1-66 :

```lean
import Lib.Analytic.EntireLFunction

/-!
# A weighted prime-counting error term and its poles at zeros of L-functions

Let `d` be a prime and `χ_K = (·/d)` the Legendre symbol. We study the remainder `R_q` of a weighted
sum over the prime powers `n ≡ 1` modulo `q` with `χ_K(n) ≠ 1`. Its Laplace transform sees the zeros
of the Dirichlet `L`-functions modulo `q` and of their twists by `χ_K`.

* `New.lambdaKResidueClass`: the weight `λ(n) = Λ(n) (1 - χ_K(n))` on `n ≡ 1` modulo `q`; it is
  nonnegative.
* `New.logDerivMean`: the mean `G_q` over the characters `ψ` modulo `q` of the differences of the
  logarithmic derivatives of `New.entireL (New.quadTwist ψ d)` and `New.entireL ψ`, less `1 / φ(q)`.
* `New.primeRemainder`: `R_q(x) = ∑_{n ≤ x} λ(n) (1/n - 1/x) - log x / φ(q) - re G_q(1)`.
* `New.LSeries_lambdaKResidueClass_eq_add_logDerivMean`: for odd `d` prime to `q`, the Dirichlet
  series of `λ` is `s / (φ(q) (s - 1)) + G_q(s)` in `re s > 1`.
* `New.isPolar_primeRemainder`: for `d ≡ 7` modulo `8` prime to `q`, the transform of
  `v ↦ R_q(e ^ v)` has at most simple poles in `re s > 0`, none at `1`, and at `s ≠ 1` with the
  residue `(n(s) - n'(s)) / (φ(q) s (1 - s))`, where `n(s)` and `n'(s)` are the sums of the orders
  at `s` of these `L`-functions and of their twists.

Here `New.entireL ψ` is `L(s, ψ)`, times `s - 1` if `ψ` is principal, `New.quadTwist ψ d` is the
character `ψ χ_K`, and `New.chowlaSelbergConst d` is, for odd `d`, `γ - re L'/L(1, χ_K)`, with `γ`
Euler's constant.

## Relation to the literature

The transform of a weighted prime sum in a residue class is computed by orthogonality of characters
and partial summation. Source: Davenport, Multiplicative Number Theory.
-/

noncomputable section

open ArithmeticFunction DirichletCharacter Complex Finset Filter MeasureTheory Nat Real Topology
  vonMangoldt

namespace New

variable (d : ℕ) [Fact d.Prime] (q : ℕ)

/-! ### The weights, their partial sums and the error term -/

/-- The weight `λ(n) = Λ(n) (1 - χ_K(n))` for `n ≡ 1` mod `q`, and `0` for other `n`. Here `Λ` is
the von Mangoldt function and `χ_K = chiK d` is the Legendre symbol `(·/d)`. -/
def lambdaKResidueClass (n : ℕ) : ℝ := residueClass (1 : ZMod q) n * (1 - chiK d n)

/-- The sum `y ^ (-r) ∑_{1 ≤ n ≤ y} λ(n) n ^ (r - 1)` with `λ = lambdaKResidueClass d q`, used for
`r = 0` and `r = 1`. -/
def lambdaKSum (r : ℕ) (y : ℝ) : ℝ :=
  (∑ n ∈ Icc 1 ⌊y⌋₊, lambdaKResidueClass d q n / n * n ^ r) / y ^ r

/-- The function `G_q` with `φ(q) G_q = (L_q^K)' / L_q^K - L_q' / L_q - 1` away from the zeros of
`L_q` and `L_q^K`, which are the products of the `entireL ψ` and of the `entireL (quadTwist ψ d)`
over all characters `ψ` mod `q`. For odd `d` prime to `q` and `re s > 1` it is
`∑ λ(n) n ^ (-s) - s / (φ(q) (s - 1))`. -/
def logDerivMean [NeZero q] (s : ℂ) : ℂ :=
  (∑ ψ : DirichletCharacter ℂ q,
    (logDeriv (entireL (quadTwist ψ d)) s - logDeriv (entireL ψ) s) - 1) / φ q

/-- The remainder `R_q(x) = ∑_{n ≤ x} λ(n) (1/n - 1/x) - log x / φ(q) - c_q`, with
`λ = lambdaKResidueClass d q` and `c_q = re G_q(1)`, `G_q = logDerivMean d q`; see
`primeRemainder_eq_sum_posPart`. For odd `d` prime to `q` this is the constant for which
`R_q(x) → 0` as `x → ∞`, as `tendsto_primeRemainder` in `New.Reduction.Zeros.PrimeNumberTheorem`
proves. -/
def primeRemainder [NeZero q] (x : ℝ) : ℝ :=
  lambdaKSum d q 0 x - lambdaKSum d q 1 x - x.log / φ q - re (logDerivMean d q 1)
```

`grh/src/New/Reduction/Zeros/Criterion.lean`, lignes 1-42 :

```lean
import Lib.Analytic.Landau
import Lib.Analytic.QuadraticTwist
import New.Reduction.Zeros.PrimeError

/-!
# The one-sided criterion for a zero-free half-plane

`New.LFunction_ne_zero_of_primeRemainder_le`: an eventual upper bound `R_q(x) ≤ x ^ (β - 1)` for the
remainder of a sum over prime powers `≡ 1` mod `q` with weights depending on a prime `d`, for all
`d` of a suitable class, excludes zeros `s ≠ 1` of the `L(s, ψ)`, `ψ` mod `q`, in `re s > β`.

Notions from other files:
* `primeRemainder d q x`: the remainder `R_q(x) = ∑_{n ≤ x} λ(n) (1/n - 1/x) - log x / φ(q) - c_q`,
  where `λ(n) = Λ(n) (1 - (n/d))` for `n ≡ 1` mod `q` and `0` otherwise, and `c_q` is a constant.
* `entireL ψ`: the entire function `L(s, ψ)`, times `s - 1` if `ψ` is principal.
* `quadTwist ψ d`: the product of `ψ` and the Legendre symbol `(·/d)`.
* `IsPolar E r`: the transform `∫₀^∞ E(v) e^{(1-s)v} dv` continues meromorphically, with at most
  simple poles in `re s > 0` and residues `r`.

## Relation to the literature

The hypotheses concern only the remainders, for all primes `d` of the class, and not the real zeros
of the `L(s, ψ)`. In the literature: a one-sided bound for a weighted sum over primes `≡ 1` modulo
`q` gives a zero-free half-plane if there are no real zeros. Related work: M. Suzuki, On variants of
Chebyshev's conjecture, arXiv 2411.07436, 2024; Montgomery–Vaughan, Multiplicative Number Theory I,
§15.1–15.2, 2007; Landau, Über einen Satz von Tschebyschef, 1905.
-/

open Complex Filter Nat Real Set MeasureTheory Topology

/-- **One-sided criterion.** Let `q₀` be a positive multiple of `8`, let `d₀ ≡ 7` mod `8` be prime
to `q₀`, and let `β > 1/2`. Suppose that for each prime `d ≡ d₀` mod `q₀` the remainder
`primeRemainder d q₀ x = ∑_{n ≤ x} λ(n) (1/n - 1/x) - log x / φ(q₀) - c` is at most `x ^ (β - 1)`
for all large `x`; here `λ(n) = Λ(n) (1 - (n/d))` for `n ≡ 1` mod `q₀` and `0` otherwise, and `c` is
the constant for which the remainder tends to `0`. Then `L(ρ, ψ) ≠ 0` for every character `ψ` modulo
`q₀` and every `ρ ≠ 1` with `re ρ > β`. -/
theorem New.LFunction_ne_zero_of_primeRemainder_le {q₀ : ℕ} [NeZero q₀] (hq₀ : 8 ∣ q₀) {d₀ : ℕ}
    (hd₀_mod : d₀ % 8 = 7) (hd₀_cop : d₀.Coprime q₀) {β : ℝ} (hβ : 1 / 2 < β)
    (h_bound : ∀ d : Primes, (d : ℕ) ≡ d₀ [MOD q₀] →
      ∀ᶠ x : ℝ in atTop, primeRemainder d q₀ x ≤ x ^ (β - 1))
    (ψ : DirichletCharacter ℂ q₀) {ρ : ℂ} (hρ_ne : ρ ≠ 1) (hρ_re : β < ρ.re) :
    ψ.LFunction ρ ≠ 0 := by
```

`grh/src/New/Reduction/MainInequality.lean`, lignes 1-40 :

```lean
import New.Determinant.Twist.LongForms
import New.Reduction.ShortAndEnough

/-!
# The main inequality

One covolume, corrected by an index, is bounded from both sides. Write `dim` for the dimension of
the target (`targetDim`), `mainAmount` for the main amount and `rem` for the total remainder
(`totalRemainder`), weighted sums over primes less their expected values. Theorems A and B give a
family of `n ≤ dim` target forms, a bound `V` for the logarithm of the squared covolume of its lifts
(`TwistedLattice.CovolumeLe`) and a bound `δ` for its index (`TwistedLattice.IndexLe`). Up to
errors,

    mainAmount ≤ (V + 2 δ) / dim ≤ mainAmount - (n / dim) m rem,

where the lower bound is Theorem C. The main amount cancels.

Notions from other files:

* `Data P`: the data for the parameters `P` (a modulus `q₀` and a prime `d`). They bundle
  scales `x`, `x₁`, `b` in prescribed ranges (`D.logB = log b`), the number `D.m` of lifts, a set
  of places of the CM field `D.E`, the `b`-places, which carry the weight `b`, and primes for the
  levels. `D.a = x b`, and `D.f` is the number of infinite places of `D.E`.
* `D.normalizedPoincare g`: the translate `g 𝔭` by `g : D.chosenGL` of a fixed linear map `𝔭` from
  the source `D.ramifiedSourceForms` to the target `D.targetForms`.
* `D.integralRamified`: the source forms that are integral at every `ι : PrimePadicIso`.
* `D.errorUnit`: the unit of loss `f a log³ b`.

## The inputs

* Theorem A: (a) `span_short_integralRamified_eq_top` (size) and (b) `indexLe_normalizedPoincare`
  (index).
* Theorem B: `enough_forms`.
* Theorem C: `integral_forms_long`, from a twist for each prime
  (`TwistedLattice.covolume_add_index_nonneg`) and the height of `Z(1) / Z(ξ_ι)`
  (`heightLe_chainDeterminant_one_div`).
* Hadamard's bound for the covolume: `TwistedLattice.covolumeLe_of_normSqAt_le`.
* The sign of the main amount: `mainAmount_nonneg`.

## What cancels, and where
```

`grh/src/New/Reduction/MainInequality.lean`, lignes 82-88 :

```lean
/-- **Main inequality.** For the data `D` we have `m rem ≤ f a log⁵ b`.

The parameters `P` are a multiple `q₀` of `18480` and a prime `d ≡ q₀/2 - 1 mod q₀`. The scales are
integers with `(log b) ^ 100 ≤ x`, `x ^ 10⁶ ≤ x₁`, `x₁ ^ 10⁶ ≤ b` and
`log log b ≥ 10¹² P.constantBound`. -/
theorem star_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5 := by
```

Le commentaire de `primeRemainder` renvoie à `tendsto_primeRemainder` (`grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean`, ligne 233), non lu ici.

## 7. Étape 6 : une comparaison chiffrée — **ceci est une lecture, pas une copie**

Programme : `comparer.py` (section 8), hors conteneur ; il ne lit ni n'exécute rien du dépôt.

### 6.1 Nos sommes

Psi(y) et A(y) recalculés avec la définition de la marche à suivre (division d'essai pour reconnaître les puissances de nombres premiers ; symbole de Legendre par le critère d'Euler ; sommes en double précision avec `math.fsum`). Résultat : identiques aux valeurs de référence à la précision de la machine (écart relatif 0,0, soit au moins quinze chiffres), même nombre de termes.

```
phi(18480) = 3840 ; d = 9239
y = 1e5: Psi = 0 (réf 0.0), écart relatif 0.0e+00 ; A = 0 (réf 0.0), écart relatif 0.0e+00 ; termes 0 (réf 0)
   A - Psi/y - ln(y)/3840 = -0.00299815767317   (R(y) = ceci - c ; primeError = ceci - Re logDerivMean(1))
y = 1e6: Psi = 106.753662551172 (réf 106.7536625511716), écart relatif 0.0e+00 ; A = 0.000194150016123637 (réf 0.00019415001612363664), écart relatif 0.0e+00 ; termes 4 (réf 4)
   A - Psi/y - ln(y)/3840 = -0.00351039285423   (R(y) = ceci - c ; primeError = ceci - Re logDerivMean(1))
y = 1e7: Psi = 2346.67548262904 (réf 2346.6754826290394), écart relatif 0.0e+00 ; A = 0.000771910168115615 (réf 0.0007719101681156153), écart relatif 0.0e+00 ; termes 77 (réf 77)
   A - Psi/y - ln(y)/3840 = -0.00366017812258   (R(y) = ceci - c ; primeError = ceci - Re logDerivMean(1))
y = 1e8: Psi = 24871.9700966285 (réf 24871.97009662851), écart relatif 0.0e+00 ; A = 0.00133210732263166 (réf 0.0013321073226316578), écart relatif 0.0e+00 ; termes 715 (réf 715)
   A - Psi/y - ln(y)/3840 = -0.00371366465541   (R(y) = ceci - c ; primeError = ceci - Re logDerivMean(1))
```

### 6.2 `primeError 9239 18480 y`, symbole par symbole

| Symbole de Lean | Lecture |
|---|---|
| `lambdaClass d M ν = residueClass 1 ν * (1 - chiK d ν)` | Le poids λ(ν). D'après son `#print`, `residueClass 1` est l'indicatrice de {n : (n : ZMod M) = 1} multipliée par `vonMangoldt` : Λ(ν) si ν ≡ 1 mod M, 0 sinon. Λ compte les puissances de nombres premiers (log p pour pᵏ). `chiK d = quadraticChar (ZMod d)`, à valeurs entières : le symbole de Legendre (ν/d), 0 si d divise ν (lemme `chiK_eq_legendreSym` du dépôt). C'est notre poids w(a). |
| `lambdaSum d M 0 x = (∑ k ∈ Icc 1 ⌊x⌋₊, λ(k)/k · k⁰) / x⁰` | Σ_{1≤k≤x} λ(k)/k (l'exposant `r` est un entier naturel) : notre A(x). |
| `lambdaSum d M 1 x = (∑ k ∈ Icc 1 ⌊x⌋₊, λ(k)/k · k¹) / x¹` | (1/x) Σ_{1≤k≤x} λ(k) : notre Psi(x)/x. |
| `Real.log x / ↑M.totient` | ln x / φ(M), avec φ(18480) = 3840 : notre ln(y)/3840. |
| `(logDerivMean d M 1).re` | La constante κ. `logDerivMean d M s = (∑_ξ (logDeriv (entireL (quadTwist ξ d)) s − logDeriv (entireL ξ) s) − 1) / φ(M)`, somme sur les 3 840 caractères ξ modulo M, prise en s = 1, partie réelle. Elle demande les dérivées logarithmiques en 1 de 7 680 fonctions `entireL` (avec le facteur (s − 1) pour le caractère trivial). Elle ne se calcule pas en quelques lignes. |

Lecture : `primeError 9239 18480 y = A(y) − Psi(y)/y − ln(y)/3840 − κ`, et notre R(y) = A(y) − Psi(y)/y − ln(y)/3840 − c. La partie variable est la même expression ; la différence R(y) − `primeError`(y) est la constante κ − c, que nous ne savons pas calculer ici. Comme le demande la marche à suivre, on s'arrête là.

| y | A − Psi/y − ln(y)/3840 | R(y), avec c = −0,003721787 | `primeError 9239 18480 y` |
|---|---|---|---|
| 10^5 | -0.00299815767317 | 0.000723629327 | -0.00299815767317 − κ (κ non calculé) |
| 10^6 | -0.00351039285423 | 0.000211394146 | -0.00351039285423 − κ (κ non calculé) |
| 10^7 | -0.00366017812258 | 6.16088774e-05 | -0.00366017812258 − κ (κ non calculé) |
| 10^8 | -0.00371366465541 | 8.12234459e-06 | -0.00371366465541 − κ (κ non calculé) |

## 8. Programmes et fichiers d'appoint

Dans `<volume>/appoint/erreur/` : `Module.lean` (commande `#module_of`, reprise de la lecture des définitions), `Erreur.lean`, `Complement.lean`. Hors conteneur : `comparer.py`, et ce rapport assemblé par `ecrire_rapport.py` à partir des journaux.

### `Erreur.lean`

```lean
import Main
import «Module»
open Lean Elab Command

def duDepot (env : Environment) (n : Name) : Bool :=
  match (env.getModuleIdxFor? n).map (fun i => env.header.moduleNames[i.toNat]!) with
  | some m => match m.components with
    | r :: _ => r == `Lib || r == `New || r == `Main || r == `Statements
    | [] => false
  | none => false

def modDe (env : Environment) (n : Name) : Name :=
  ((env.getModuleIdxFor? n).map (fun i => env.header.moduleNames[i.toNat]!)).getD `ici

def sorte : ConstantInfo → String
  | .defnInfo _ => "def" | .thmInfo _ => "thm" | .inductInfo _ => "induct"
  | .ctorInfo _ => "ctor" | .recInfo _ => "rec" | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot"

/-- Règle du socle, limitée au dépôt : on ne suit que les déclarations du dépôt ;
définition : type et corps ; théorème : type seulement ; inductif : constructeurs. -/
partial def socleDepot (env : Environment) (dep : Name) : Array Name × NameSet := Id.run do
  let mut vus : NameSet := {}; let mut ordre : Array Name := #[]; let mut ext : NameSet := {}
  let mut pile := #[dep]
  while h : pile.size > 0 do
    let n := pile.back; pile := pile.pop
    if vus.contains n then continue
    vus := vus.insert n; ordre := ordre.push n
    let some ci := env.find? n | continue
    let mut es := #[ci.type]
    match ci with
    | .defnInfo d => es := es.push d.value
    | .opaqueInfo d => es := es.push d.value
    | _ => pure ()
    let mut cs : Array Name := es.foldl (fun a e => a ++ e.getUsedConstants) #[]
    if let .inductInfo d := ci then cs := cs ++ d.ctors.toArray
    if let .ctorInfo d := ci then cs := cs.push d.induct
    for c in cs do
      if duDepot env c then
        unless vus.contains c do pile := pile.push c
      else ext := ext.insert c
  return (ordre, ext)

elab "#socle_depot " id:ident : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let (o, ext) := socleDepot env n
  let mut s := s!"Socle de {n} dans le dépôt : {o.size} déclarations\n"
  for c in o do
    let k := (env.find? c).map sorte |>.getD "?"
    s := s ++ s!"  {c}  [{k}, {modDe env c}]\n"
  s := s ++ s!"Constantes hors dépôt citées directement par ces déclarations : {ext.size}\n"
  for c in ext.toArray.qsort Name.lt do
    let k := (env.find? c).map sorte |>.getD "?"
    let doc ← liftCoreM <| (findDocString? env c : IO _)
    let l1 := ((doc.getD "").splitOn "\n").head!
    s := s ++ s!"  {c}  [{k}, {modDe env c}]  {l1}\n"
  logInfo s

/-- Théorèmes du dépôt (position dans la source) dont l'énoncé cite les deux constantes. -/
elab "#enonces_avec " a:ident b:ident : command => do
  let env ← getEnv
  let na ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo a
  let nb ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo b
  let mut r : Array Name := #[]
  for (n, ci) in env.constants.toList do
    unless ci matches .thmInfo _ do continue
    unless duDepot env n do continue
    let cs := ci.type.getUsedConstants
    if cs.contains na && cs.contains nb then
      if (← liftCoreM <| (findDeclarationRanges? n : CoreM _)).isSome then r := r.push n
  logInfo m!"théorèmes du dépôt écrits à la main dont l'énoncé cite {na} et {nb} : {r.size}\n{(r.qsort Name.lt).toList}"

-- Étape 1
#print primeError
set_option pp.numericTypes true in
#print primeError
#print lambdaSum
#print lambdaClass
#print logDerivMean
#print chiK
#print quadTwist
#print entireL
#print chowlaSelbergConst
#print ArithmeticFunction.vonMangoldt.residueClass
#socle_depot primeError
-- Étape 2
#print DirichletCharacter.LFunctionTrivChar₁
#module_of DirichletCharacter.LFunctionTrivChar₁
#socle_depot entireL
#enonces_avec entireL DirichletCharacter.LFunction
-- Étape 3
#print Parameters
#print Parameters.N₁
#print Parameters.c
#print towerDeg
#print PrimeSevenModEight
-- Étape 4
#check @New.grh
#check @eventually_primeError_le_rpow
#check @entireL_ne_zero_of_primeError_le
#check @star_inequality
#check @Data.integral_forms_long
#check @Data.heightLe_volume_ratio_sq
#check @Data.heightLe_liftVolume_ratio
#check @exists_comparison_forms
#check @Data.finrank_rows_ne_zero
#check @Data.ramifiedColumns_fill_rows
#check @Data.finrank_rows_le_mass
```

### `Complement.lean`

```lean
import Main
open Lean Elab Command
elab "#doc1 " id:ident : command => do
  let env ← getEnv
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let doc ← liftCoreM <| (findDocString? env n : IO _)
  logInfo m!"{n} — {((doc.getD "(pas de commentaire)").splitOn "\n").head!}"
-- Étape 1.4 : noms de Mathlib
#check @ArithmeticFunction.vonMangoldt.residueClass
#doc1 ArithmeticFunction.vonMangoldt.residueClass
#check @ArithmeticFunction.vonMangoldt
#doc1 ArithmeticFunction.vonMangoldt
#check @quadraticChar
#doc1 quadraticChar
#check @Nat.totient
#doc1 Nat.totient
#check @Real.log
#doc1 Real.log
#check @logDeriv
#doc1 logDeriv
#check @Finset.sum
#doc1 Finset.sum
#check @Finset.Icc
#doc1 Finset.Icc
#check @Nat.floor
#doc1 Nat.floor
#check @DirichletCharacter.LFunction
#doc1 DirichletCharacter.LFunction
#check @DirichletCharacter.LFunctionTrivChar₁
#doc1 DirichletCharacter.LFunctionTrivChar₁
#check @DirichletCharacter.changeLevel
#doc1 DirichletCharacter.changeLevel
#check @MulChar.ringHomComp
#doc1 MulChar.ringHomComp
#check @Real.eulerMascheroniConstant
#doc1 Real.eulerMascheroniConstant
-- Étape 4.5 : énoncés de ceux qui citent primeError
#check @Data.remainder_eq
#check @isPolar_primeError
#check @primeError_eq_sum
```

### `comparer.py`

```python
"""Étape 6 : recalcule Psi(y) et A(y) (notre définition) et la partie variable de primeError 9239 18480 y
(telle que lue dans Lean). Ne lit ni n'exécute rien du dépôt.
Poids : w(a) = Λ(a)(1 − χ(a)) pour a ≡ 1 mod Q, χ = symbole de Legendre modulo d, Λ = von Mangoldt."""
from math import log, fsum, isqrt
from fractions import Fraction
Q, d, PHI = 18480, 9239, 3840

def legendre(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 0 if a % p == 0 else (1 if r == 1 else -1)

def von_mangoldt(n):
    """log p si n est une puissance d'un nombre premier p, 0 sinon (division d'essai)."""
    if n < 2: return 0.0
    m = n
    for p in range(2, isqrt(n) + 1):
        if m % p == 0:
            while m % p == 0: m //= p
            return log(p) if m == 1 else 0.0
    return log(n)          # n est premier

def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r
assert phi(Q) == PHI

def sommes(y):
    """Termes a <= y, a ≡ 1 mod Q, avec w(a) ≠ 0."""
    termes = []
    a = 1
    while a <= y:
        L = von_mangoldt(a)
        if L:
            w = L * (1 - legendre(a, d))
            if w: termes.append((a, w))
        a += Q
    Psi = fsum(w for _, w in termes)
    A = fsum(w / a for a, w in termes)
    return Psi, A, len(termes)

ref = {10**5: (0.0, 0.0, 0), 10**6: (106.753662551171594, 0.000194150016123636637, 4),
       10**7: (2346.67548262903931, 0.000771910168115615294, 77),
       10**8: (24871.9700966285104, 0.0013321073226316579, 715)}
print(f"phi({Q}) = {PHI} ; d = {d}")
for y, (rP, rA, rn) in ref.items():
    P, A, n = sommes(y)
    eP = abs(P - rP) / rP if rP else abs(P); eA = abs(A - rA) / rA if rA else abs(A)
    print(f"y = 1e{len(str(y))-1}: Psi = {P:.15g} (réf {rP}), écart relatif {eP:.1e} ; "
          f"A = {A:.15g} (réf {rA}), écart relatif {eA:.1e} ; termes {n} (réf {rn})")
    # Partie variable, commune aux deux grandeurs :
    #   lambdaSum 0 y = A(y) ; lambdaSum 1 y = Psi(y)/y ; log y / φ(M) = ln(y)/3840
    V = A - P / y - log(y) / PHI
    print(f"   A - Psi/y - ln(y)/3840 = {V:.12g}   (R(y) = ceci - c ; primeError = ceci - Re logDerivMean(1))")
```

La liste de l'étape 4.5 vient de `graphe.tsv` (rapport `mesure_du_neuf.md`) par quelques lignes de Python : déclarations écrites à la main dont la liste des citations contient `primeError`.

## 9. Ce qui n'a pas été fait, écarts, surprises

- Fait : étapes 0 à 6. L'étape 6 s'arrête, comme prévu, à la constante κ, qui ne se calcule pas en quelques lignes.
- Écart : `Erreur.lean` a échoué une première fois à la compilation (une variable modifiée dans une expression entre parenthèses) ; corrigé et relancé une fois.
- Écart : les extraits de source ont été lus hors du conteneur, par simple lecture de fichiers.
- **Montré : la constante.** Le terme retiré par Lean n'est pas une constante réglée : c'est κ = Re `logDerivMean d M 1`, définie par les dérivées logarithmiques en s = 1 des fonctions L de tous les caractères modulo M et de leurs tordues par (·/d). Le commentaire de la version lisible dit que c'est « the constant for which `R_q(x) → 0` », et renvoie à `tendsto_primeRemainder`. Que notre c réglé (−0,003721787) soit κ n'est pas établi ici.
- **Montré : tous les d, tous les modules.** `New.grh` passe, pour un caractère de module q, au module N₀ = 18480 q et à la classe 9240 q − 1 ; le critère `entireL_ne_zero_of_primeError_le` demande la majoration de `primeError d N₀` pour **chaque** nombre premier d de cette classe (`∀ d : Primes, d = a → …`). Notre R(y) ne prend que q = 1 et d = 9239. (9239 est premier, ≡ 7 mod 8, 18480 divise 2(9239 + 1) et ne divise pas 9239 + 1 : il donne des `Parameters` valides.)
- **Montré : aucun énoncé** de théorème du dépôt écrit à la main ne cite à la fois `entireL` et `DirichletCharacter.LFunction` ; le lien est la définition.
- **Montré : `Parameters.c`** contient `(exists_isJetConjugate_generator P).choose`, une valeur obtenue par choix, non calculable. Elle n'entre pas dans `primeError` ; elle borne les échelles des données.
- `Data.remainder_eq` fait aussi intervenir `primeError P.d 1` (module 1).
- `git status --short` final du dépôt : vide.

Ce rapport recopie des définitions et des énoncés. Dire que deux grandeurs sont la même reste une lecture, à vérifier.
