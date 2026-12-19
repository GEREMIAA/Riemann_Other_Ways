# Le plan écrit par les auteurs, lu à la source (dépôt lsernau/grh-lean, `grh-compact`)

Suite de `definition_de_l_erreur.md`, d'après `lire_le_plan_pour_claude_code.md`.

## 1. État retrouvé, bac à sable, durées, licence

- Date : 19 décembre 2026.
- Étape 0, dans le conteneur, sortie telle quelle (le `git status --short` est vide : rien entre « status: » et « fin status ») :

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
```

- Licence du dépôt : fichier `LICENSE` (à la racine et dans `grh-compact/`), `Apache License`, `Version 2.0, January 2004`. Le `README.md` de la racine finit par « Apache 2.0, Copyright 2026 Anthropic, PBC. See `LICENSE`, and `NOTICE` and `ATTRIBUTION.md` in each folder. » `grh-compact/NOTICE` commence par « GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions (compact edition) » puis « Copyright 2026 Anthropic, PBC ». Les extraits du dépôt recopiés ici relèvent de cette licence (Apache 2.0) ; les énoncés de Mathlib aussi (Apache 2.0).
- Bac à sable : même volume que la vérification des 18 et 19 décembre ; image `localhost/grh-verif:1` (sans bubblewrap), aucun des trois réglages de l'étape 4 ; podman sans droits d'administrateur ; `--network none` pour chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `LEAN_NUM_THREADS=8`, `taskset -c 0-7`. Rien téléchargé ; `lake` n'a rien reconstruit (`lake env` seulement).
- Hors du conteneur, sans lancer `lake` ni `lean` : lecture des fichiers de source et de documentation (`lire_plan.py`, étapes 1.1, 2, 5, 6 ; extraits recopiés), et lecture de `graphe.tsv` déjà produit le 19 décembre (`appuis_star.py`, `noms_entete.py`, étape 3).
- Durées : étape 0, 10 s ; `Plan.lean` (étapes 1.2, 3, 4), 307 s (premier essai arrêté net par une erreur de syntaxe de ma part, 6 s, voir §9) ; `Plan2.lean` (les dix théorèmes de 4.3), 5 s ; `Plan3.lean` (les mêmes fiches, avec un repère de fin de documentation pour la mise en page), 6 s ; `lire_plan.py`, 4 s. Pic de mémoire non relevé ; aucun arrêt pour manque de mémoire.

## 2. Étape 1 : le fichier principal `grh-compact/src/New/Main.lean`

Règle : l'en-tête est fait de toutes les lignes avant la première déclaration ; une déclaration commence par un commentaire de documentation `/--`, un attribut `@[` ou un mot-clé de déclaration (voir `lire_plan.py`).

fichier New/Main.lean : 204 lignes ; première déclaration ligne 117 ; en-tête = lignes 1 à 116. Le rapport précédent disait « 1 à 115 » : la ligne 116 est vide.

```
   1  import Statements
   2  import New.Data.DataExist
   3  import New.Endgame.LongForms
   4  
   5  /-! The inequality (⋆), an upper bound for weighted non-split primes. For admissible data with
   6  scales x and x₁, the product formula and height bounds for twisted volumes show that the normalised
   7  error of the weighted count of non-split primes ≡ 1 mod N₀ at x, minus that at x₁, plus a weight
   8  times the error over all classes at x₁, is at most x^(−1/2+O(ε)), and a good choice of x₁ gives the
   9  one-sided bound x^(8ε−1/2) for the error at x alone. Prime sums bounded by size against divisibility
  10  are known (Chebyshev-order bounds, conditional CM heights, curves over F_q). Related work: Pritsker,
  11  The Gelfond–Schnirelman method in prime number theory, 2005; Granville–Stark, ABC implies no Siegel
  12  zeros, 2000; Bombieri, Counting points on curves over finite fields, Sém. Bourbaki 430, 1973; van
  13  Frankenhuijsen, The Riemann hypothesis for function fields over a finite field, 2008.
  14  
  15  No Dirichlet L-function vanishes in Re s > 1/2. For every Dirichlet character χ of any modulus,
  16  L(s,χ) ≠ 0 when Re s > 1/2 (with s ≠ 1 if χ is principal), so by the functional equation the
  17  non-trivial zeros of ζ and of all Dirichlet L-functions lie on Re s = 1/2, which is the Riemann
  18  hypothesis and its generalisation and the final result of the argument. Related work: Bombieri,
  19  Counting points on curves over finite fields, Sém. Bourbaki 430, 1973; Weil, Sur les courbes
  20  algébriques, 1948.
  21  
  22  This file: The inequality (⋆) from Theorems A to C; the one-sided bound; GRH. Zeros lie on the
  23  critical line, given non-vanishing right of one half. -/
  24  
  25  open DirichletCharacter Real Finset Filter Data Parameters ZMod Module
  26  
  27  /- **The spine of the proof.**
  28  
  29  Columns are algebraic forms on a definite U(k), rows are cusp forms on an indefinite U(r) (the
  30  target), lifts are theta lifts; tops and thick places are sets of infinite places of `E`
  31  (`Data.tops`, `Data.thick`). One covolume is bounded from both sides. `rowDim = finrank ℂ D.rows` is
  32  the dimension of the target
  33  (written `D` in the docstrings of `New.Endgame.LongForms`), `h_main = m k 𝖴` (`mainHeight`,
  34  `dirCost`) is the main amount, `remainder` is a prime sum less its expected value,
  35  `budget = f a log³ b`. For a family of target forms let `exp V` bound the squared covolume of the
  36  lifts at all conjugates (`covolumeSq`) and let `δ` bound the logarithm of the index (`IndexLe`). Up
  37  to errors, for the family of `exists_family_covolumeSq_le`,
  38  
  39      h_main  ≤  (V + 2 δ) / rowDim  ≤  h_main - m remainder.
  40  
  41  Inputs (name, module, content).
  42  
  43  Upper bound:
  44  * `short_forms`, `enough_forms` (`New.Endgame.ShortAndEnough`): short forms (Theorem A); enough
  45    forms (Theorem B)
  46  * `heightPerRow_le` (`New.Endgame.ShortAndEnough`): the level `N` pays the excess of the `m` lifts
  47  * `exists_family_covolumeSq_le` (`New.Endgame.LongForms`): A and B together
  48  
  49  Lower bound:
  50  * `exists_isFitFamily` (`New.Selmer.FitTwistsExist`): twists `θ ι`, one for each `ι : ℂ ≃ ℚ̄_l`,
  51    with the congruence bounds `IsFitFamily`
  52  * `volume_iota_eq_prod_liftVolume` (`New.Rows.RowVolume`): volume of the chain = constant × lift
  53    volumes
  54  * `heightLe_liftVolume_ratio` (`New.Rows.LiftVolumeHeight`): each lift gains `rowDim k 𝖴` on the
  55    trivial twist
  56  * `heightLe_volume_ratio_sq`, `heightLe_volume_rows` (`New.Endgame.LongForms`): heights of
  57    `𝔷 1² / 𝔷 θ²` and of `𝔷 θ / 𝔷 1`
  58  * `HeightLe.nonneg` (`New.Heights.Heights`): product formula: the height of `1` is `≥ 0`
  59  * `integral_forms_long` (`New.Endgame.LongForms`): the entries above together (Theorem C); the
  60    height of `𝔷 θ / 𝔷 1` uses `crude_rows` (`New.Exchange.CrudeRows`: cruder forms, which complete
  61    the family to a basis) and `one_determinant` (`New.Heights.OneDeterminant`)
  62  
  63  Prime sums:
  64  * `remainder_eq` (`New.Endgame.ShortAndEnough`): `remainder` in terms of the remainders
  65    `primeError`
  66  * `abs_mainHeight_add_remainder_le` (`New.Endgame.ShortAndEnough`): crude bounds for `h_main` and
  67    `remainder`
  68  
  69  Analysis:
  70  * `exists_data` (`New.Data.DataExist`): data at every large `x`
  71  * `IsPolar.exists_window_sub_mul_le` (`New.Endgame.OneSidedCriterion`): `R_{N₀} - c R₁ ≤ e^(-t)`
  72    at some `log x₁ ∈ [t, t²]`
  73  * `entireL_ne_zero_of_primeError_le` (`New.Endgame.OneSidedCriterion`): Landau's lemma
  74  
  75  Deduction (this file): `star_inequality`, then `eventually_primeError_le_rpow`, then `grh`.
  76  
  77  What cancels, and where:
  78  * `𝖴` (`dirCost`), as `h_main`: upper bound against lower bound; `star_inequality`, last step
  79  * `chowlaSelbergConst` in the period `bigOmega`, Stirling: row of length `a` against `mainAsk`;
  80    `heightPerRow_le`, `excess`
  81  * `m (w̄ + G)`, the main term of `logLevelTarget`: level against the `m` excesses;
  82    `heightPerRow_le`, third step
  83  * `log x`, `log x₁`, `-1 - chowlaSelbergConst`: prime sums against `mainAsk`; `remainder_eq`
  84  
  85  Here `w̄` is the mean of `log nominalWeight` over all `f` places, `G = log (g rootDisc / 2π)`, and
  86  `logLevelTarget = m (w̄ + G) - G - (15 / 2) log b`.
  87  
  88  Scales (`New.Data.AdmissibleData`, `New.Data.Magnitudes`; `N₀`, `d` fixed, `x → ∞`;
  89  `logX logX₁ logB` = `log x, log x₁, log b`):
  90  * log b ≪ x ≪ x₁ ≪ b: (log b)¹⁰⁰ ≤ x, x^(10⁶) ≤ x₁, x₁^(10⁶) ≤ b, (log x₁)⁶ ≤ log b,
  91    exp (10¹² c) ≤ log b (`P.c` bounds what depends on `N₀`, `d` only); `exists_data` has
  92    log b = x^ε, log x₁ = x^(ε/6), and `eventually_primeError_le_rpow` lowers log x₁ into [t, t²],
  93    t = 10⁶ log x
  94  * `m`, number of lifts: in [√x, 2√x]; the saving x^(-1/2) is 1/m
  95  * `r`, `k`, ranks of target and source: r in [x⁵, 3x⁵], r + 1 = k + m
  96  * `t`, the ranks grow in steps: t = 5 r, n_j = k + j (t + 1)
  97  * `f`, infinite places of `E`: #tops φ(N₀); #tops = `towerDeg s`, in [x¹¹, x¹¹ (log b)^(1/5)];
  98    #thick ≥ #tops / log b in `exists_data`
  99  * `a`, long order, at the tops: in [x b, x b + N₁]
 100  * `nominalWeight`, nominal weight: a / x at the thick places, a / x₁ elsewhere
 101  * `g`, that is `gProd`, product of two primes: in [b²⁰, b²²]
 102  * `N`, level, a prime: log N in [`logLevelTarget`, `logLevelTarget` + √(log b)], so in
 103    [m log b, 30 m log b]
 104  
 105  `D.le_of_hasLogBound : F ≤ G` compares two such monomials by their exponents on these scales
 106  (class `HasLogBound`).
 107  
 108  Errors per dimension, with `L = f a log⁴ b`:
 109  * length, Theorem A (a): L
 110  * missing dimensions, Theorem B, `abs_mainHeight_add_remainder_le`: 4 b⁻² · b² x⁹⁹
 111  * index, Theorems A (b), B: 2 · 5 log (1 + b²) · `budget`
 112  * covolume, Theorem C: 3 L
 113  
 114  Their sum is at most `f a log⁵ b`. Exponents such as 99 and 999 are slack: every power of `x` that
 115  occurs is below `b`. -/
 116  
```

Remarque (constat) : le bloc qui commence ligne 26, « **The spine of the proof.** », s'ouvre par `/-` et non par `/-!` : c'est un commentaire ordinaire, que Lean ne garde pas comme documentation du module. Les deux premiers paragraphes (lignes 5-23) sont dans un `/-! … -/`.

### Table du fichier

Sortie de `#table_module New.Main` (déclarations du module ayant une position dans la source, sans récurseurs ni `noConfusion` fabriqués) : module New.Main : 5 déclarations avec une position. Le fichier a 204 lignes.

| ligne | sorte | nom | première phrase du commentaire de documentation |
|-|-|-|-|
| 117 | thm | `star_inequality` | The main inequality for admissible data D: m·rem ≤ (log b)²·𝓑, where rem is the remainder `Data.remainder` and 𝓑 = f·a·(log b)³ is `Data.budget`. |
| 147 | thm | `eventually_primeError_le_rpow` | One-sided bound: for parameters N₀, d as in `Parameters` and 0 < ε < 1/100, the remainder R_{N₀}(x) (`primeError`) is at most x^{8ε − 1/2} for all large x. |
| 169 | thm | `New.grh` | The generalised Riemann hypothesis for Dirichlet L-functions, in half-plane form: for every N ≥ 1 and every Dirichlet character χ mod N, L(s, χ) ≠ 0 when Re s > 1/2, the pole s = 1 of the principal character excepted. |
| 192 | thm | `New.zeros_on_line` | Assume h: no Dirichlet L-function vanishes in Re s > 1/2 (the pole at s = 1 excepted). |
| 198 | thm | `New.zeta_zeros_on_line` | Assume h: no Dirichlet L-function vanishes in Re s > 1/2 (the pole at s = 1 excepted). |

Règle de la première phrase : jusqu'au premier `.`, `!` ou `?` suivi d'un blanc ou de la fin, sauts de ligne recollés.

## 3. Étape 2 : la carte que donnent les fichiers

Règles (`lire_plan.py`) : la ligne « Part of » (ou « This file ») est le paragraphe d'un commentaire de l'en-tête qui commence par « Part of: » (ou « This file: »), jusqu'à une ligne vide ou la fin du commentaire, lignes recollées par un espace. Lignes de code : règle de `mesure_du_neuf.md` (ligne non vide qui porte autre chose qu'un commentaire). Les totaux retrouvent ceux de `mesure_du_neuf.md` : `New` 219 fichiers, 34 948 lignes, 24 850 lignes de code ; `Lib` 573, 77 850, 51 280.

### Étape 2.1 : les fichiers de grh-compact/src/New (219 fichiers)


| chemin | lignes | lignes de code | Part of | This file |
|-|-|-|-|-|
| `New/Columns/ChainValuation.lean` | 338 | 233 | Short columns span; size of all conjugates of the chain (see New.Columns.LocalStatement). | Determinant theta class sum: twist-free expansion and norm relation on adding a place. Short integral algebraic forms span; ramified columns have nearly full dimension. Record of a good finite datum: support, integrality, invariance, shape at N. The chain as a sum over classes; good data are standard at p. Valuation gains of single lifts add along the chain with modified data. |
| `New/Columns/ColumnDefs.lean` | 101 | 54 | absent | the primes of E dividing π; the levels on the spaces X_j; columns, that is, algebraic forms on X_0 (not the columns of a Young diagram, nor `IsColumn`); branching and restriction from X_m to Y_m. |
| `New/Columns/JetExponentBound.lean` | 221 | 149 | Scaled Hecke operators repair divisibility at inert primes pairing tops (see New.Columns.LocalStatement). | Marked primes at inert p: orders of -p, parity, balance; scaled Hecke operator. Sum of jet exponents along the chain is at least gain minus error. |
| `New/Columns/LocalStatement.lean` | 307 | 224 | absent | Scaled Hecke operator passes the chain; divisibility on its image at non-split primes. Explicit bound for all conjugates of the untwisted chain of lifts. Chain of lifts is divisible by predicted p-power on a submodule of small index. |
| `New/Columns/MarkedPrimeType.lean` | 67 | 56 | Scaled Hecke operators repair divisibility at inert primes pairing tops (see New.Columns.LocalStatement). | Scaled Hecke operator at a marked prime has image of small index on columns. |
| `New/Columns/SizeEstimates.lean` | 103 | 67 | Divisibility of the chain of theta lifts at each prime (see New.Columns.LocalStatement). | Size bookkeeping: row lengths, factorial sizes, class counts, sum of allowed losses. |
| `New/Columns/TwistedHeckeType.lean` | 239 | 192 | absent | Valuation at N of character factors and of data given modulo N. Chain with denominators N equals scalar times chain mod N after Gauss-sum operator. Valuation of the restricted chain at the level prime N on a submodule. Scaled Hecke operator on algebraic forms has elementary divisors of small mean exponent. |
| `New/Core/ClassCountBound.lean` | 37 | 27 | Reduction theory: Mahler-Godement compactness, finite covolume, adelic Minkowski theorems (known result; see Lib.Adelic.Reduction.Defs). | Crude explicit bound for the class number of the standard unimodular hermitian genus. |
| `New/Core/ModuleIndex.lean` | 73 | 36 | A Frobenius-twisted Hecke operator has small elementary divisors (see New.Columns.TwistedHeckeType). | Index of a submodule bounded via determinants; multiplicativity; operators onto up to small index. |
| `New/Curve/ConjugateGenerator.lean` | 85 | 68 | absent | Galois action on translates of a theta product; integral bounded scaled vacuum values. |
| `New/Curve/ConjugatesOfJets.lean` | 225 | 166 | Tight frames and an integral standard theta function (see New.Curve.FrameSections). | Standard data: stability, and p-adic bounds transfer from theta products to their jets. Scaled jets of standard theta data are integral at every prime. One theta lift raises valuations by the bound on jets of standard data. Galois conjugation of theta jets as semilinear map on Weil space, with size bounds. |
| `New/Curve/DepthPairs.lean` | 146 | 122 | Some jet is no more divisible than predicted (see New.Rows.GluedFormTheta). | Choice of admissible pairs and numerical bound against the predicted valuation F(p). Pairs construction: Frobenius couplings force a large coefficient on six copies. |
| `New/Curve/FormalParameter.lean` | 248 | 201 | absent | Jets of products of torsion translates of theta are integral after scaling. Valuations of coefficients of log theta: only two degrees keep a denominator. Property: series integral on substitutions killing the Frobenius couplings. Good formal parameter and three-term normal form of log theta at non-split primes. |
| `New/Curve/FrameSections.lean` | 126 | 90 | absent | The jet series of a Weil vector is the Taylor series of its theta function. Curve theta products along tight frames: translates, jets, integral values, relation to the vacuum. |
| `New/Curve/IntegralVacuum.lean` | 98 | 56 | Tight frames and an integral standard theta function (see New.Curve.FrameSections). | Function mod m names an admissible sum of vacuum translates, with explicit denominator. Integrally scaled vacuum and the module of standard data at p. Scaled vacuum has integral values with bounded conjugates; some value is non-zero. |
| `New/Curve/JetDivisibility.lean` | 111 | 82 | absent | Tilting matrices that kill Frobenius pairings at controlled determinant cost. Lower bound for valuations of Schur jets when Frobenius couplings are silenced. |
| `New/Curve/KatzDivisibility.lean` | 42 | 31 | absent | Sharpness of Katz's divisibility, by a multiplicative inequality between jets. |
| `New/Curve/LiveSum.lean` | 102 | 38 | Divisibility of the chain of theta lifts at each prime (see New.Columns.LocalStatement). | Names for asked divisibility, gain, loss, short and served primes. Coupling count and exponent of the jet divisibility theorem; weights of the data. The sum of p^{−e} over e ≥ 1, e odd or p = d, is (1/(p−1) − ρ_p)/ω_p for non-split p, ω_p = (1 − (p/d))/2, ρ_p = `nonsplitWeight`. |
| `New/Curve/PeriodDefs.lean` | 51 | 27 | absent | The number s₀, an f-th root of `chiFin`(α)⁻¹, and its absolute value. Names for the curve, its period and the scale of derivatives. |
| `New/Curve/ThetaProducts.lean` | 143 | 108 | Normal form of theta series at non-split primes (see New.Curve.FormalParameter). | Theta products along tight frames: integral up to one exponential coupling partner places. |
| `New/Curve/TightFrameExists.lean` | 148 | 117 | Tight frames and an integral standard theta function (see New.Curve.FrameSections). | For each prime p, tight frames of every large length with a vector v such that every s₁·conj τ(v) is a p-adic unit, s₁ = `Parameters.periodFactor`. |
| `New/Data/AdmissibleData.lean` | 151 | 61 | absent | Record of admissible data; names for ranks, weights, the prime sum, the error budget and the cost of one direction. |
| `New/Data/ChosenPlaceLevels.lean` | 98 | 55 | absent | Chosen places above g, the integer `Data.chosenGroupOrder`, principal level, trivial stabilisers, sizes. |
| `New/Data/DataExist.lean` | 108 | 85 | absent | Admissible data exist for large x; Behrend sets and class-group pigeonhole as inputs. |
| `New/Data/Different.lean` | 366 | 204 | absent | Parameters N₀, d; fields K, E; infinite places as a group; CM type. Dictionary between places, Galois elements and residue classes; counts of all infinite places of E and of those congruent to 1 modulo N₀. Permutation of infinite places of E by an automorphism of ℂ over K. Roots of unity of K(ζ) are powers of ζ; the norm to K. Different of K(ζ) over K and ℚ, monogenicity, imaginary generator, its size. |
| `New/Data/Magnitudes.lean` | 213 | 112 | absent | Logarithmic size calculus (upper and lower exponent bounds) for the parameters of the data. |
| `New/Data/Weights.lean` | 54 | 29 | absent | Size comparisons among nominal weights and weights of the lifts. |
| `New/Data/WeilDataOfE.lean` | 243 | 148 | absent | Decomposition of primes and Frobenius in a cyclotomic extension of an imaginary quadratic field. Weil data for E: cyclotomic unit, idele of half the different, splitting character. |
| `New/DiscreteSeries/BesselExistence.lean` | 225 | 169 | Discrete series coefficients near 1 and explicitly large Bessel functions (see New.DiscreteSeries.RestrictionLemma). | Record tying a Bessel system to its weight, degree and discrete series projector. Point of controlled size, from Lagrange weights, where the Bessel phases cancel. A discrete series Bessel function explicitly large at a point where phases cancel. |
| `New/DiscreteSeries/GaussianShape.lean` | 99 | 81 | Discrete series coefficients near 1 and explicitly large Bessel functions (see New.DiscreteSeries.RestrictionLemma). | Near 1 the coefficient is explicit phase times real factor, uniform error. |
| `New/DiscreteSeries/MinorExpansion.lean` | 109 | 93 | Discrete series coefficients near 1 and explicitly large Bessel functions (see New.DiscreteSeries.RestrictionLemma). | Second-order expansion of log principal minors near 1 with absolute error constants. |
| `New/DiscreteSeries/RestrictionLemma.lean` | 243 | 207 | Every row pairs with a restriction of explicit level (see New.Exchange.RowsReached). | Period of deep-level Poincaré series equals main term up to explicit error. Explicit lower bound for oscillating integral of two coefficients over a subgroup. Cauchy matrix of controlled size at which the phases of a restriction period cancel. |
| `New/DiscreteSeries/TwoFactorSetup.lean` | 148 | 111 | Discrete series coefficients near 1 and explicitly large Bessel functions (see New.DiscreteSeries.RestrictionLemma). | Steep parameters, phase cancellation; integrand is large only near diagonal U(X). |
| `New/Endgame/LongForms.lean` | 92 | 58 | The inequality (⋆): upper bound for weighted non-split primes (see New.Main). | Theorem C (`Data.integral_forms_long`: a lower bound for the covolume of the lifts of an almost spanning family of small index), and the family given by Theorems A and B. |
| `New/Endgame/OneSidedCriterion.lean` | 99 | 63 | absent | One-sided bound gives a zero-free half-plane; small value in every long window. |
| `New/Endgame/PrimeError.lean` | 111 | 68 | One-sided bound for non-split primes gives a zero-free half-plane (see New.Endgame.OneSidedCriterion). | Weighted non-split prime sums; their Mellin transform has poles at zeros of L-functions. |
| `New/Endgame/ShortAndEnough.lean` | 178 | 110 | The inequality (⋆): upper bound for weighted non-split primes (see New.Main). | Theorem A (`Data.short_forms`: projected Poincaré series of integral forms have small lifts and small index), Theorem B (`Data.enough_forms`: few translates nearly span), the remainder as prime sums. N itself is `Data.N` (New.Seesaw.IndexTypes). |
| `New/Exchange/AlgebraicPartConjugates.lean` | 81 | 67 | absent | Galois conjugate of the lift is the lift for the conjugate Hecke character. Galois conjugates of the lift's squared norm: factorials over periods, error bounded below. |
| `New/Exchange/AlgebraicPartDefs.lean` | 255 | 154 | absent | Weights, Harish-Chandra parameters and ranks of the spaces fit the lift hypotheses. Theta lift of the trivial character of U(1); the splitting carries the Hecke character. Names for the lift of a pair's character, its denominator and normalised norm. |
| `New/Exchange/BlockPartners.lean` | 108 | 73 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Sections over cosets; matched pairs are GL-stable and determined by one side. Block determinant functions on the open cell are partners, by Jacobi's complementary minors. |
| `New/Exchange/ChainNorms.lean` | 55 | 35 | Injectivity and norm of a chain of theta lifts (see New.Exchange.TriangleArrows). | Chain of theta lifts is injective; its inner product and level index count. |
| `New/Exchange/CharacterLiftNorm.lean` | 252 | 174 | absent | Norm of the adjoint lift from W_j: twist-free constant, explicit count, Hecke sum. Squared norm of the theta lift from U(1) is a Hecke L-value. |
| `New/Exchange/CostOfSquares.lean` | 63 | 37 | absent | Cost in squares bookkeeping; exchange constants on the data cost one square. |
| `New/Exchange/CrudeModularData.lean` | 139 | 64 | Crude denominators and conjugate bounds for theta jets (see New.Rows.MemberKernels). | Kernels, data and the definite chain B of the proof, named. The level generator's ideal is the product of the chosen primes. Marked primes above a served prime, integral forms, even places, counts of low columns. Functions modulo a modulus give crude data, by finite Fourier expansion. |
| `New/Exchange/CrudeRows.lean` | 247 | 204 | absent | The main result `Data.crude_rows`. Pairings of twisted chains of all rows are multiples of the end period. |
| `New/Exchange/DeterminantVectors.lean` | 144 | 112 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Determinant vectors in Fock space are cone integrals of determinant vectors one floor up. |
| `New/Exchange/EqualRankValue.lean` | 209 | 175 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Removing hyperbolic planes from both sides preserves the exchange identity. Exchange identity for all partners, constant known up to the equal-rank constant lambda. Modulus of the equal-rank theta constant is a nonzero multiple of Hecke L-values. |
| `New/Exchange/ExchangeDifference.lean` | 60 | 44 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Difference of both theta integrals is an equivariant functional of one partner datum. |
| `New/Exchange/ExchangeTheorem.lean` | 46 | 36 | absent | absent |
| `New/Exchange/GridFirstColumns.lean` | 272 | 227 | Crude rows: integral twisted lifts and bounded conjugates (see New.Exchange.CrudeRows). | Twist-free restriction projected to level g; periods under translation; index ratios. |
| `New/Exchange/GridModuli.lean` | 142 | 77 | absent | Lifts are killed by the Hecke polynomial at smallest root; real data exist. Orders, weights, gaps and numerical bounds for the proof's spaces. Support of the proof's moduli and tameness of its characters. |
| `New/Exchange/GridMove.lean` | 293 | 166 | Crude rows: integral twisted lifts and bounded conjugates (see New.Exchange.CrudeRows). | Tuples of matrices, tidy data on paths, and the periods of the staircase. Weights, levels, kernels and final period along the definite edges of the grids. |
| `New/Exchange/GridParameters.lean` | 176 | 101 | absent | Index sets, signs, parameters of grids and triangles; gaps, interlacing and matching. |
| `New/Exchange/LValueRatio.lean` | 48 | 20 | absent | Finitely many pairs (character, integer), from finiteness of tame Hecke characters. Powers of tame characters, m-fold twists, characters of the chain. Ratio of twisted to untwisted Hecke L-value; the trivial twist. |
| `New/Exchange/LowRankIdentity.lean` | 205 | 168 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Orbit terms of theta kernel with standard ramified datum at parabolic points. Slice of the standard datum factors over the two summands. Equal-rank theta integral is constant; exchange identity at top of the tower. |
| `New/Exchange/NonnegativeVanishing.lean` | 103 | 90 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Theta integral coefficient vanishes at forms not negative definite, by circle weights. |
| `New/Exchange/OneSquare.lean` | 134 | 106 | absent | Up-then-down and down-then-up theta lifts agree on partner data up to L-values. |
| `New/Exchange/PartnersMatch.lean` | 26 | 16 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Locally constant partner data are matched pairs. |
| `New/Exchange/RealPair.lean` | 132 | 112 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | Matched real data giving the exchange identity at the top of the tower. |
| `New/Exchange/RowLadder.lean` | 62 | 46 | Crude rows: integral twisted lifts and bounded conjugates (see New.Exchange.CrudeRows). | The one-square lemma applied to a grid square, constant costing one square. |
| `New/Exchange/RowsReached.lean` | 162 | 128 | absent | Descent chain is the transpose of the lift chain, hence onto. Form orthogonal to restrictions of explicit deep level from rank one more vanishes. |
| `New/Exchange/SquareLawFourier.lean` | 220 | 152 | Lift then descent is proportional to descent then lift (see New.Exchange.OneSquare). | Theta integrals under change to an isometric or opposite hermitian space. Finite-ring algebra of partner functions: shear identity and kernel with root-of-unity coefficients. Square identity for Fourier-transformed data over a finite ring, via matrix Gauss sums. |
| `New/Exchange/StableSpaces.lean` | 88 | 70 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | A stable space containing a standard datum contains all partner data. |
| `New/Exchange/StandardCoefficients.lean` | 78 | 66 | Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | If coefficients at unimodular indices vanish, all standard ramified data are killed. |
| `New/Exchange/SteepParameters.lean` | 29 | 20 | absent | The chosen parameters satisfy the steepness hypothesis of the Laplace-method lemma. |
| `New/Exchange/TriangleArrows.lean` | 188 | 140 | absent | The lifts and descents of the data form a triangle with two laws. |
| `New/Exchange/TriangleLevelExponent.lean` | 175 | 90 | absent | Integrality of the lift; integral group-ring element interpolating tame twists of L-values. Normalised squared norm of a character's theta lift is constant times Hecke L-value. Exchange constant for a twist rewritten through L-value ratios and conductor norms. Spaces and characters of the triangle of lifts. |
| `New/Exchange/TriangleNorms.lean` | 66 | 42 | Injectivity and norm of a chain of theta lifts (see New.Exchange.TriangleArrows). | Abstract triangle of maps: chains are injective, Gram determinant factors over first arrows. |
| `New/Filling/AmplitudeSums.lean` | 220 | 173 | Second moment of the Poincaré series with constant one (see New.Filling.Moments). | Blocks of the unfolded moment: convergence, cut, weight change, moves, identity term. |
| `New/Filling/BesselSystem.lean` | 111 | 53 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Definition of Bessel systems: band limits, Schur bounds, tail bound; the constants of the open-cell bound, which is proved in New.RealPlace.OpenCellBound. |
| `New/Filling/BlockBound.lean` | 394 | 350 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Sum of inverse discriminant powers over classes and subspaces. Colouring count of kept near frames weighted by inverse index powers. Weighted count of near congruent pairs of terms, summed over classes, is bounded. Block amplitude bounded by a sum of sizes over kept near terms. |
| `New/Filling/BoxPartition.lean` | 564 | 388 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Positive form on links, lifts to the lattice, dimension and isotropy of links. Primes where agreeing frames meet divide a determinant; integral Eichler lifts. Integral Eichler transformations give elements of the level-g unipotent group of a class. Covering lemmas for weighted sums; counting bounded integral vectors; index of a scaled lattice. Definitions of indices, discriminants, gauges and class representatives for the crude bounds. Boxed cutoffs for the arithmetic unipotent group and packing count of boxed frames. |
| `New/Filling/ColumnCoords.lean` | 53 | 33 | absent | Dictionary between adelic groups and frame coordinates; columns in orthonormal coordinates. |
| `New/Filling/CrudeBoundDefs.lean` | 116 | 45 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Chinese remainder lift at level primes; fixers of frame vectors modulo them. Levels, normal forms, cells, near and congruent terms, boxes and size parameters. |
| `New/Filling/CrudeEnergy.lean` | 191 | 137 | Agreeing characters force shared vectors up the flag (see New.Filling.BoxPartition). | Agreeing characters with vanishing discriminant force a level; disagreeing terms contribute zero. Energy of a stable set: incoherent and degenerate pairs of terms are negligible. |
| `New/Filling/DegreeBounds.lean` | 78 | 54 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Last step: pairing on the top group is a multiple of the branching restriction. Bounds on the Bessel degree of the filling and on the number of Bessel coordinates. |
| `New/Filling/EichlerFlag.lean` | 175 | 105 | Positive kernels and a sieve losing almost nothing (see New.Filling.GlobalSieve). | Link of two frames, Gram discriminant g(γ); basis of the marked unimodular lattice. Abstract systems of positive kernels: products, semicontinuity, floor-by-floor sieve bound. Eichler maps along a frame vector lie in the Bessel unipotent group; character value. |
| `New/Filling/FillingAdmissible.lean` | 81 | 68 | absent | Index and class counts of columns; the filling data are admissible. |
| `New/Filling/FillingData.lean` | 149 | 110 | absent | A polynomial identity that splits a product of determinants (used in New.Rows.Separation). Existence of a Bessel system with tail, Schur and band bounds for the data. Builds the filling record from the global data, with chosen Bessel systems. |
| `New/Filling/FillingTheorem.lean` | 47 | 29 | absent | absent |
| `New/Filling/FiniteSystem.lean` | 293 | 259 | Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | One-sided Siegel formula at T; top kernel dominates phase sums nearly sharply. Finite places carry a local system with sharp bottom value and frequency bounds. |
| `New/Filling/FixedLines.lean` | 143 | 122 | Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | A group Z between K(g) and K for which `Level.floorZeroForm` Z, divided by the measure of Z, is smaller than for K by b^(6\|κ\|) for each given place above q₀ where a frame vector is fixed. |
| `New/Filling/GlobalSieve.lean` | 213 | 168 | absent | Adelic sieve: one-sided Poisson summation per pivot, frequency sum bound, final sieve inequality. |
| `New/Filling/GlobalToLocal.lean` | 376 | 303 | Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | Dictionary between global data and the places in T; phase sums as local integrals. |
| `New/Filling/GramLiouville.lean` | 79 | 49 | absent | Discriminant of lattice points in a subspace; Liouville inequality for Gram determinants. |
| `New/Filling/LatticeChart.lean` | 78 | 53 | absent | Continuity and norm formulas for the product Bessel function, kernel and amplitudes. H∩K read as congruence subgroup fixing the mark; class sums as finite sums. |
| `New/Filling/LevelBridge.lean` | 157 | 95 | absent | Dictionary between rational, finite adelic and real coordinates of the filling record. Form, level unit, additive character and level group of the record in local terms. |
| `New/Filling/LinkPairing.lean` | 315 | 263 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Bordered determinant bounds the discriminant of the lattice of lifts of a link. Discriminant gain for congruent terms with differing links, via lattices of lifts. |
| `New/Filling/Moments.lean` | 345 | 291 | Translates of the columns fill the rows (see New.Filling.FillingTheorem). | Trace of a small central projection on the Bessel-subgroup terms is small. Sharp bound for the second moment over elements fixing vectors with unit minors. Moment bounds for the Poincaré series and spread of translates modulo any subspace. |
| `New/Filling/NearTerms.lean` | 317 | 227 | absent | Siegel's lemma for hermitian lattices; convergence of height zeta function of subspaces. Unipotent strong approximation, and its use with freeness on the filling data. Norm identity for frames, integrality and size of minors of near terms, numerics. |
| `New/Filling/PoincareSeries.lean` | 196 | 125 | absent | Poincaré series from cut-off Bessel function: convergence, being a form, unfolding, inner products. |
| `New/Filling/RowDimension.lean` | 25 | 16 | absent | Dimension of rows at most group order times degree times mass. |
| `New/Filling/SchurTest.lean` | 169 | 120 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Energy of terms of the second moment; splitting; passage to cut Bessel functions. Size function of a class of terms; open-cell mass fits under it. |
| `New/Filling/Setup.lean` | 406 | 191 | absent | absent |
| `New/Filling/StableCells.lean` | 100 | 68 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Invariance of link, level and discriminant under unipotent groups; link is Lagrangian (`link`: classes of the pairs (y, γ⁻¹y), y orthogonal to X and γX, X spanned by e₁, …, e_ϱ). |
| `New/Filling/StandardLevel.lean` | 258 | 205 | Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | Finite place carries a level and gauges for the tower method; masses of K. |
| `New/Filling/ThinClasses.lean` | 149 | 123 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Schur-test bound for total amplitude of a thin double-coset class of terms. |
| `New/Filling/TopFloor.lean` | 592 | 464 | Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | Finite Bessel function; shell, frequency and bottom-value bounds for its forms. Top kernel of finite system: local constancy, positivity, packet energy bound, transform. |
| `New/Filling/UnipotentCovolume.lean` | 107 | 93 | absent | Explicit covolume of the level-g arithmetic unipotent group in scaled real coordinates. |
| `New/Forms/AuxiliaryPair.lean` | 179 | 108 | absent | Finite test datum of the auxiliary pair: sum of translates and transformation law. Auxiliary pair: class-sum lift as conjugate descent; its polynomial is a joint harmonic. |
| `New/GaloisRep/LabelUniqueness.lean` | 59 | 45 | Good forms on different unitary groups have equal traces (see New.Trace.GoodFormTransfer). | Given an injective lift to forms on a definite group, a Hecke eigensystem has at most one primitive label at a chosen place over g. |
| `New/Heights/Heights.lean` | 77 | 35 | absent | Heights of families indexed by ℓ-adic embeddings: additivity and product formula. |
| `New/Heights/OneDeterminant.lean` | 149 | 102 | Second moment of the Poincaré series with constant one (see New.Filling.Moments). | Positive-type functions avoid singular minors; Hilbert-Schmidt variance inequality giving spread. Few translates nearly span; height bound for a ratio of Gram determinants. |
| `New/Lift/CokernelKillers.lean` | 202 | 132 | Cokernel bounds and vanishing cup products for Kisin modules (see New.Lift.LongGap). | Low and far weight windows, gap condition, sum of valuations over two intervals. Annihilators p^κ E^s of cokernels of Kisin modules on crystalline extensions. S ⊂ A_inf is the power series ring of the Kummer chart, z its variable, E = z^e·(unit) + p; a letter is a unit of the field with p^f elements (`Lift.KummerChart.Letter`). |
| `New/Lift/CupProductBound.lean` | 122 | 75 | Cokernel bounds and vanishing cup products for Kisin modules (see New.Lift.LongGap). | a cup product of crystalline cocycles is a coboundary if they have lifts to W(C^♭)-coefficients whose Galois and Frobenius differences pair into W(𝔪^♭). |
| `New/Lift/ExponentLattices.lean` | 258 | 181 | Cokernel bounds and vanishing cup products for Kisin modules (see New.Lift.LongGap). | Lattices with prescribed exponents at each E_a, cost of Galois steps, retraction API. |
| `New/Lift/ExponentTheorems.lean` | 139 | 86 | absent | Final exponent and length bounds for crystalline classes against congruent dual lattices. The prime ℓ of this comment is p in the code. |
| `New/Lift/FewLowJumps.lean` | 163 | 134 | Length bound for crystalline classes with few low weights (see New.Lift.ExponentTheorems). | Colength bound for constants lifting to deep points; cup products vanish on that submodule. |
| `New/Lift/HodgeExpansion.lean` | 207 | 150 | Cokernel bounds and vanishing cup products for Kisin modules (see New.Lift.LongGap). | Galois operators (g-1)/zτ deepen Kisin module elements at explicit cost in p. Exponent lattices: Frobenius shift, standard exponents give Frobenius pullbacks, exponents add under pairings. |
| `New/Lift/LongGap.lean` | 496 | 354 | Length bound for crystalline classes with few low weights (see New.Lift.ExponentTheorems). | Points, strictness, safe pairs and the walk along Frobenius orbits killing cup products. Gap step: an explicit power kills cup products absent small negative weights. Long gap lemma: a deep point from one coefficient of the E-expansion. |
| `New/Lift/SparseThickLetters.lean` | 286 | 230 | Tame types: exponent independent of the ramification index (see New.Lift.ExponentTheorems). | Polynomial in tame generator kills cokernel of Kisin modules independently of ramification index. Kummer chart of a tame extension of Q_p with a generator of tame inertia. Rank-free exponents killing cup products for two sizes and sparse thick letters. |
| `New/Main.lean` | 204 | 64 | absent | The inequality (⋆) from Theorems A to C; the one-sided bound; GRH. Zeros lie on the critical line, given non-vanishing right of one half. |
| `New/Patching/OnePrime.lean` | 118 | 87 | Deformed trace at one auxiliary level bounds the denominator (see New.Patching.OnePrimeTie). | Transfer to finite GL_n of a line-stabiliser character factors through the determinant. First-order deformation of the trace at one prime via logarithm and transfer, abstract ring form. |
| `New/Patching/OnePrimeTie.lean` | 304 | 247 | absent | Tie at each new prime; top coefficient of Ribet's element clears the projection's denominator. |
| `New/RealPlace/BandLimits.lean` | 125 | 101 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Band limits and energy bound for cut Bessel function at a real place. |
| `New/RealPlace/BesselCut.lean` | 157 | 130 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | absent |
| `New/RealPlace/BesselOrthonormal.lean` | 26 | 20 | absent | the coordinates of the full function of a Bessel system are orthonormal. |
| `New/RealPlace/CellNeighbourhood.lean` | 166 | 131 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Jacobian and injectivity of the open-cell double coset chart of U(p,q). Explicit perturbation bounds for determinant, inverse and discriminant near an open-cell matrix. |
| `New/RealPlace/ComplexGauge.lean` | 214 | 182 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Tower measure at C is Haar with constant bound; level and gauge at C. |
| `New/RealPlace/ComplexShells.lean` | 144 | 108 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Summing the local theorem over shells at C; explicit band bound for forms. |
| `New/RealPlace/FlatCharts.lean` | 233 | 169 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Gauge estimates: flat charts, fibre masses, nearness, supports and weights on floors. |
| `New/RealPlace/FloorKernels.lean` | 98 | 72 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Laws of floor kernels; pairing on one floor is integral of next floor's pairings. |
| `New/RealPlace/FrameNorm.lean` | 127 | 96 | absent | Basic properties of frame vectors and the size function modulo the Bessel subgroup. Norm bounds for unitary elements from bounded frames and bounded dual frames. |
| `New/RealPlace/GramSection.lean` | 80 | 55 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Explicit section is unitary and represents every double coset of the open cell. |
| `New/RealPlace/GramSectionBounds.lean` | 114 | 64 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Definition of open-cell section, its domain, differentiability, norm and derivative bounds. |
| `New/RealPlace/LevelGauge.lean` | 308 | 184 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Invariant measure as a tower of big cells; definitions of level, gauge, weights, pairing kernels. |
| `New/RealPlace/LocalTheorem.lean` | 458 | 332 | absent | Local theorem: weighted bounds for pairings of cut Bessel kernels, descent between floors. |
| `New/RealPlace/OpenCellBound.lean` | 100 | 88 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Mean-square bound for Bessel integrals on the open cell. |
| `New/RealPlace/Size.lean` | 174 | 112 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Size filtrations; size bounds for minors, heads and group elements near two frames. Q_j is `Shape.Form.unitriGroup`, 𝒩_{<j} is `Shape.Form.unipotentBelow`, w_p is `weylElem`. |
| `New/RealPlace/SobolevCell.lean` | 134 | 110 | Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | Lower bound for Haar integral via open-cell double coset chart, explicit constant. Unfolding bound over the Bessel unipotent group when frame entries stay bounded. Schur's bound read at one section point, via Sobolev chain in derivative words. |
| `New/RealPlace/VolumeKernel.lean` | 239 | 194 | Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | Frames with equal Gram block and congruent middle parts are lattice translates. Volume weight for the Schur test, dominated by a kernel with Hua-type integral bound. |
| `New/RealPlace/WeightPlancherel.lean` | 220 | 180 | Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | Three weight integrals and sliced Plancherel bounds on quadrics and Heisenberg radicals. |
| `New/Rows/Carrier.lean` | 199 | 131 | Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | Matched identity summed on a square block; datum reduces to one coset's class sum. Exchange of theta kernels with explicit determinant polynomials and Hecke L-value constant. Twisted theta class sums equal Hecke-value multiples of a constant and of the carrier. |
| `New/Rows/CartanIntegrality.lean` | 69 | 49 | Integral comparison forms seeing the twist through one number (see New.Rows.ComparisonForms). | Denominator lost by the Cartan product at the glued lattice. |
| `New/Rows/ComparisonForms.lean` | 227 | 164 | absent | absent |
| `New/Rows/GluedFormTheta.lean` | 378 | 298 | Integral comparison forms seeing the twist through one number (see New.Rows.ComparisonForms). | Some jet with indicator datum is no more divisible than predicted, at every prime. Glued lattices at the level primes and the product forms from which the comparison forms are built. Theta descent of the comparison forms is an average of products of two kernels. |
| `New/Rows/HeckeValueHeight.lean` | 237 | 192 | absent | Inverse ratio of twisted Hecke values has height repaying one direction; product version. |
| `New/Rows/LiftVolumeHeight.lean` | 127 | 89 | absent | Height bound for untwisted over twisted volume of one lift on good forms. |
| `New/Rows/LineArithmetic.lean` | 105 | 85 | absent | Coefficient vectors are integral off the conductor and small when untwisted. |
| `New/Rows/LineCoordinates.lean` | 272 | 152 | Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | Names for index sets, characters, moduli and polynomials of the comparison construction. Column counts of the weight add up to w_j − j − ⌊(t+k−1)/2⌋. Index sets, determinant data and coefficient vectors for the one-line identity. Degree, denominator and size of coordinates of the determinant product in Weyl's lattice. |
| `New/Rows/MemberKernels.lean` | 221 | 157 | Integral comparison forms seeing the twist through one number (see New.Rows.ComparisonForms). | Cauchy-type bounds for all conjugates of theta jets and Schur jets. Regular parameters come from weights; bounds for rows and boxes. Integrality and conjugate bounds for theta kernels of definite pairs; rational automorphy law. Point forms with prescribed residue datum: pairing, and theta descent as a kernel. Kernel as a vector, the free level, and one class sum at that level. |
| `New/Rows/MemberOrthogonality.lean` | 138 | 104 | absent | Forms killed by θ, the reflection sums and one Hecke polynomial have zero theta periods; comparison forms are orthogonal to them. |
| `New/Rows/MonomialCoefficientVector.lean` | 94 | 65 | Each ratio of Hecke values repays one direction (see New.Rows.HeckeValueHeight). | Crude exponential bounds for conjugates of cleared L-values. Integrality and size bounds pass through translation and projection to good types. Integral invariant vector that reads the coefficient of a monomial in given rows. |
| `New/Rows/NaturalFormNear.lean` | 146 | 120 | Products of theta forms detect all good forms (see New.Rows.Separation). | The carrier is non-zero, of level one, rapidly decreasing and holomorphic. Combinations of twist-free theta forms approximate a fixed test function at points away from the cusps (first minimum bounded below). |
| `New/Rows/PartnerCut.lean` | 43 | 22 | Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | Stabiliser subgroup, data on columns; on that subgroup the datum is a product. |
| `New/Rows/RealMatching.lean` | 113 | 85 | Exchange of theta kernels with explicit determinant polynomials (see New.Rows.Carrier). | Real-place matching of determinant polynomials via invariant functionals on Fock space. |
| `New/Rows/RowVolume.lean` | 82 | 50 | The rows repay the cost of the idle directions (see New.Rows.LiftVolumeHeight). | Volume of the chain on rows factors into volumes of single lifts. |
| `New/Rows/SemiInvariantNorm.lean` | 20 | 11 | Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | for products of polynomials, weights add and norm bounds multiply. |
| `New/Rows/Separation.lean` | 236 | 167 | Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | The main result `Data.eq_zero_of_integral_fNatural_tableTheta`. Hodge–Tate jumps of the data lie in low or high windows. The three character pairs and the product of Hecke value ratios. Untwisted Hecke value is large against parallel weight, giving negative height. One twist-free form is a multiple, possibly zero here, of each twisted theta form, with L-value ratio. Level and holomorphic weight of the twist-free theta form. |
| `New/Rows/SparseThetaSum.lean` | 171 | 134 | Products of theta forms detect all good forms (see New.Rows.Separation). | Crude formal degree bound; rotation argument isolating a value at a point where \|F\| is at least half its supremum. Sparse theta sums approximate a matrix coefficient; first minimum of Hom lattices. |
| `New/Rows/StackedDeterminants.lean` | 353 | 177 | absent | Record of auxiliary dual pair: levels, characters, data, theta descent, Hecke test polynomial. Record of the splitting of V, residue rings modulo squared level, generator idele. Bordered determinant, trivial modulus, the carrier lift and the summing form. Products of bordered determinants, their substitution law, and coordinates in a Schur basis. |
| `New/Seesaw/AdmissibleComb.lean` | 83 | 54 | absent | Calculus of finite combinations tracking support, denominator and size of conjugates. |
| `New/Seesaw/AdmissibleEvaluation.lean` | 215 | 180 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Denominator control under adjoints and conjugation; membership in the glued lattice. Evaluated vacua are admissible translates of the neighbour-lattice vacuum, the sum τ_N. |
| `New/Seesaw/BesselGeneric.lean` | 123 | 89 | absent | Names for column coordinates and projection to rows on the data. Transformation law, support and normal form of the Bessel seed of the Poincaré series. |
| `New/Seesaw/DoubleLiftValue.lean` | 118 | 98 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Two unfolding steps equal a double theta lift of the evaluated datum. |
| `New/Seesaw/EdgePair.lean` | 256 | 180 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Finite part of the zero term; its frequency lies in the dual period lattice. Two lifts as one arrow: weight-zero splitting, finite evaluation map and its equivariance. |
| `New/Seesaw/EqualLinesOrbit.lean` | 106 | 69 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Lattice bases adapted to the flag, their diagonal lines, nearness and glue conditions. Lattices with equal adapted lines lie in one double coset, by integral Witt. |
| `New/Seesaw/FramesForY.lean` | 36 | 25 | absent | Glued lattice is unimodular and real frames exist for the spaces Y_j. |
| `New/Seesaw/GoodDatumExists.lean` | 136 | 110 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Constant terms of the chain's finite data are admissible sums with controlled denominators. An invariant admissible combination yields a good datum computing the definite chain. |
| `New/Seesaw/GradingsOfY.lean` | 222 | 126 | absent | Levels, finite data, Weil actions and tame characters of the row lifts. Defines the indefinite chain of theta lifts, its levels, character and equivariance law. Gradings of the spaces Y_k and evaluated finite data for each pair. |
| `New/Seesaw/IndexTypes.lean` | 314 | 146 | absent | Different generator and root discriminant lie between x^10 and x^12. Chosen places above g, tame characters there, base characters and pairs for the data. Row parameter, level prime N and its size, tame twists, characters of the lifts. Index types, signs, parameters, level group and good idempotent for the proof's spaces. |
| `New/Seesaw/IntegralAsCosetSum.lean` | 107 | 81 | Unfolded periods as finite sums with controlled denominators (see New.Seesaw.SeesawTheorem). | Finite coset cut with multiplicities dividing powers of q; period as weighted finite sum. |
| `New/Seesaw/IntegralAway.lean` | 36 | 19 | Algebraic Hecke characters (type A₀); extension of the quadratic character of a CM field (known result; see Lib.ClassField.HeckeCharacter.SplittingCharExists). | Integrality away from q of quotients; at elements integral above l, the Weil factor and characters of the determinant are l-adic units. |
| `New/Seesaw/LatticeAndTorsionDefs.lean` | 59 | 25 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Lattice basis `gradedLatticeBasis`, admissible combinations of translates with controlled denominators and size. |
| `New/Seesaw/LiftCharacters.lean` | 180 | 134 | Trading denominators at the level prime for a column operator (see New.Columns.TwistedHeckeType). | Column level at N read as conjugated mirabolic group; restriction keeps valuation, size. Index bound at N for preimage of the lattice under the Gauss-sum operator power. Splitting characters of the chain: unramified above the level prime, double splitting. |
| `New/Seesaw/LinesStep.lean` | 94 | 80 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Support of unfolded periods: lattice lines move at most one step per lift. |
| `New/Seesaw/MovedVacuumComb.lean` | 22 | 13 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | A moved translate of the vacuum is an admissible average of vacuum translates. |
| `New/Seesaw/NamesAtSplitLevel.lean` | 521 | 323 | Trading denominators at the level prime for a column operator (see New.Columns.TwistedHeckeType). | Abstract lift laws mod N; Gauss-sum Hecke operator slides through a chain of lifts. Jointly invariant chain of lifts is a plain sum over tuples of classes. Translates with denominator N on a pair rewritten as named data modulo N. |
| `New/Seesaw/PairTensorData.lean` | 216 | 127 | absent | Integral branching pairing for interlacing weights; definite periods as class sums, norm bound. Names for spaces, characters, levels, lifts and descents on the two grids. |
| `New/Seesaw/SeesawTheorem.lean` | 154 | 109 | absent | Seesaw identity for the chain of lifts, by downward induction with finite cuts. |
| `New/Seesaw/StandardLatticeLevel.lean` | 33 | 24 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Under `Grading.SpansLattice`, the inclusion U(X) → U(V) maps a congruence subgroup mod π into `Kf`; base case of the support bound. |
| `New/Seesaw/UnfoldingStages.lean` | 112 | 90 | Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | Function left after k unfoldings: coefficient of the definite chain; its support. |
| `New/Selmer/AptTupleDefs.lean` | 116 | 60 | Galois representations of theta lifts: irreducible block plus string (see New.Selmer.RowsExist). | here (unlike New.Rows, New.Columns, where they are forms) a column is a conjugate self-dual ℓ-adic representation with prescribed jumps, unramified off S and ℓg, and a row is one with S empty whose lattices span all matrices. Also the Selmer length bound and the unit cr_ℓ. Apt labels, idempotents, normalising character, labelled columns, row-plus-string predicate. |
| `New/Selmer/AptTuples.lean` | 81 | 51 | absent | Divisibility and counting bookkeeping at the level; lattice versus representation dictionary. Basic properties of apt label tuples and their idempotents; a place off the level. |
| `New/Selmer/BaseLevelOfLabel.lean` | 74 | 60 | absent | An auxiliary pair with apt labels c gives a `BaseLevel` of forms containing the image of the idempotent of c. |
| `New/Selmer/BlocksAndCocycles.lean` | 51 | 29 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | Cocycles obeying relations among u(g)-1, extension by Artin-Rees; blocks of a lift. |
| `New/Selmer/Corepresentable.lean` | 286 | 185 | One anticyclotomic twist makes all Selmer groups short (see New.Selmer.TwistForRows). | New primes with anticyclotomic characters, auxiliary sets, families of interpolated L-values. Anticyclotomic character of order ℓ^N ramified at one new prime with prescribed Frobenius. Even classes, new places with tame generators, triangular system of primes. Balanced representations, pencils of tied primes, ties, twists at a point. Selmer groups are finitely presented: cocycles unramified off S read at finitely many points. |
| `New/Selmer/CrystallineBound.lean` | 74 | 59 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | Case analysis on ℓ bounding crystalline classes modulo those orthogonal to congruent lattices. |
| `New/Selmer/CrystallineRank.lean` | 56 | 33 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | the rank of the crystalline cocycles Z_f(L) is rk L plus the number of negative Hodge–Tate weights; so a power of ℓ that maps Z_f(L) into a submodule bounds the quotient in length. |
| `New/Selmer/DenominatorBound.lean` | 166 | 139 | absent | Denominator of projection to theta lifts bounded without the even classes. |
| `New/Selmer/DeterminantBound.lean` | 127 | 74 | Denominator of projection to lifts, without the even part (see New.Selmer.DenominatorBound). | Bloch–Kato finite condition at places above ℓ as relations on global cocycles. Conditions on Hodge-Tate jumps of a row; explicit crystalline loss per prime. Dictionary between complex embeddings, places above l and cosets of local Galois groups. Operators clearing denominators at each eigenvector combine to bound the Gram determinant. |
| `New/Selmer/FitTwists.lean` | 263 | 151 | absent | Adjoint of the Hecke polynomial operator in each Galois-conjugate Petersson product. Projecting tested forms to lifts does not increase any conjugate norm. Hecke algebra off the level, eigenspaces and their projections on the proof's spaces. Auxiliary theta descent as a map of forms, its equivariance and adjoint. Spaces of lifts, ramified and rank-one pairs, budget; what a good twist family satisfies. |
| `New/Selmer/FitTwistsExist.lean` | 65 | 47 | absent | Existence of twists, one per embedding, whose first m powers have few congruences. |
| `New/Selmer/HeckeStableSubspaces.lean` | 126 | 92 | absent | the auxiliary pairs have apt labels; representations attached to eigenforms are conjugate self-dual, and local conditions pass to the conjugate place; a Hecke-stable space of forms has a Hecke-stable complement and is spanned by its isotypic vectors. |
| `New/Selmer/HeckeString.lean` | 87 | 63 | Ties hold on forms and weak lifts do not move (see New.Patching.OnePrimeTie). | Weak lifts: Hecke polynomial is the string times a factor integral after normalising. |
| `New/Selmer/LabelledColumns.lean` | 197 | 158 | Galois representations of theta lifts: irreducible block plus string (see New.Selmer.RowsExist). | Labelled representations are rows via tame inertia; quadratic inertia relation at twist primes. |
| `New/Selmer/LevelPlacesChosen.lean` | 89 | 49 | absent | Avatars of algebraic characters: conjugate duality, inertia action; names for Galois group and places. Apt tuples sit at chosen places; distinct N-th roots of unity in ℚ̄_ℓ are at least ‖N‖ apart. |
| `New/Selmer/LinePointPowers.lean` | 95 | 72 | Tied conditions at new primes shrink Selmer groups (see New.Selmer.TwistTheorem). | Mirror lemma: relations isotropic on a coset are few, killed by a scalar difference. One polynomial bounds twisted Selmer lengths everywhere, sharply at a chosen point. Points on the line through a root of unity are almost roots of unity. |
| `New/Selmer/OnePlaceDefect.lean` | 84 | 72 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | Crystalline defect of the dual of a block at one place, by cases. |
| `New/Selmer/RankOneDenominator.lean` | 66 | 43 | A twist with few congruences for each prime (see New.Selmer.FitTwistsExist). | Rank-one denominator bound for test forms by averaging over classes of U(1). |
| `New/Selmer/ReciprocityLaw.lean` | 195 | 170 | Triangular Taylor–Wiles primes controlling the even classes (see New.Selmer.TrianglePrimes). | A value of an even class vanishes if all its cyclic images vanish. Odd Kummer-type maps with reciprocity law against even classes, primitive, with prescribed zeros. |
| `New/Selmer/RibetCramer.lean` | 80 | 56 | Ribet's method with congruent blocks and tied auxiliary primes (see New.Selmer.RibetElement). | Ribet's operator by Cramer's rule twice; normalising element; Amitsur for families. |
| `New/Selmer/RibetElement.lean` | 223 | 176 | absent | Ribet's Hecke element for columns with ties; valuation at the lift within budget. |
| `New/Selmer/RibetFirstOrder.lean` | 245 | 210 | Ribet's method with congruent blocks and tied auxiliary primes (see New.Selmer.RibetElement). | Fitting ideal of one character contains ∏X_j times a polynomial with bounded constant term. Abstract first-order Ribet lemma with congruent blocks, ties and Fitting ideal bound. |
| `New/Selmer/RootsOfUnityPoints.lean` | 105 | 82 | absent | ℓ-power roots of unity keep valuations of polynomials of any degree low. |
| `New/Selmer/RowBalanced.lean` | 175 | 142 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | Roots of unity give a tame class; lattices in columns read above ℓ. Local duality bounds Ribet cocycles' distance from crystalline by the dual lattice's defect. Rows are balanced: local conditions and mirror scalar within explicit bound. |
| `New/Selmer/RowsExist.lean` | 89 | 61 | absent | A twist-free row gives traces of lifts; every good eigensystem has a row. |
| `New/Selmer/TateTwistSteps.lean` | 60 | 46 | Ribet's method with congruent blocks and tied auxiliary primes (see New.Selmer.RibetElement). | Cocycles in a Tate twist cost only local loss and odd classes. |
| `New/Selmer/ThickSpacing.lean` | 75 | 52 | Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | Spacing lemma: no three thick places (`Data.thick`) in a short Frobenius arc; thick embeddings have the same sign if ℓ divides `Data.cycloConductor`. |
| `New/Selmer/TiltingLemma.lean` | 224 | 189 | Tied conditions at new primes shrink Selmer groups (see New.Selmer.TwistTheorem). | Selmer groups cut by relations lie in Selmer groups with local conditions. Ties cost only determinants along twists; a group no new prime shortens is short. `tilting`: generic members of a pencil of linear maps have short kernels. |
| `New/Selmer/TrianglePrimes.lean` | 123 | 99 | absent | Taylor-Wiles primes in triangular form controlling the even classes. |
| `New/Selmer/TwistForRows.lean` | 59 | 49 | absent | absent |
| `New/Selmer/TwistTheorem.lean` | 195 | 166 | One anticyclotomic twist makes all Selmer groups short (see New.Selmer.TwistForRows). | Boundedly many tied primes shorten Selmer groups; one anticyclotomic twist then does, controlling L-values. |
| `New/Selmer/ValueFamilies.lean` | 153 | 119 | absent | Group-ring interpolation of twisted Hecke values, carried to the Galois side as families. |
| `New/SiegelWeil/AuxPairVanishing.lean` | 158 | 138 | Non-lifts sharing one Hecke root have zero theta periods (see New.Rows.MemberOrthogonality). | Vanishing descent for one level datum passes to all data, via reflection sums. |
| `New/SiegelWeil/DescentsVanishPlanes.lean` | 109 | 93 | Non-lifts sharing one Hecke root have zero theta periods (see New.Rows.MemberOrthogonality). | Climbing the theta tower: bounded descents with a too small Hecke root vanish. |
| `New/Trace/BadShare.lean` | 136 | 90 | absent | The bound `bad_share_le` for the share of bad types. Primitive labels: stable under scaling of roots; norm of a generator generates. A primitive cuspidal character has a cubic twist agreeing off irreducible characteristic polynomials. |
| `New/Trace/GoodFormTransfer.lean` | 118 | 84 | absent | absent |
| `New/Trace/GoodIdempotent.lean` | 174 | 83 | absent | Spaces Y_j, W_j, ideles, levels, rows, auxiliary pairs on the proof's data. Signs and weight gaps of the data; cusp kernel and finite-dimensionality instances. |
| `New/Trace/LabelRigidity.lean` | 53 | 33 | Good forms on different unitary groups have equal traces (see New.Trace.GoodFormTransfer). | A Hecke eigensystem meets at most one primitive cuspidal type at a chosen place. |
| `New/TwistedHecke/ClassMeans.lean` | 136 | 102 | An approximate projector from averages over generic matrices (see New.TwistedHecke.ElementaryDivisors). | Integral conjugation-invariant means on generic Levi matrices splitting evaluation at 1 by weight. |
| `New/TwistedHecke/Counting.lean` | 233 | 167 | absent | Flag count; amplification bounds dimension of conditioned forms by flags times lattice points. Parahoric index times dim `TwistingData.excessCond` is at most (1+κ)m^N; size conditions. Forms deep in all frames are rare: their mean depth is small. |
| `New/TwistedHecke/DeepFormCost.lean` | 92 | 71 | Dimension bounds mod p from flags and a cone volume (see New.TwistedHecke.Counting). | A form deep in every frame has a monomial of large cost. |
| `New/TwistedHecke/ElementaryDivisors.lean` | 261 | 213 | A Frobenius-twisted Hecke operator has small elementary divisors (see New.Columns.TwistedHeckeType). | Twisted Hecke operator has small elementary divisors; approximate projector; Smith form of ends. |
| `New/TwistedHecke/FrobeniusFactors.lean` | 138 | 98 | An approximate projector from averages over generic matrices (see New.TwistedHecke.ElementaryDivisors). | Frobenius-power products of generic matrices: monomial weights track the excess up to error. |
| `New/TwistedHecke/InterlacingCone.lean` | 138 | 104 | Dimension bounds mod p from flags and a cone volume (see New.TwistedHecke.Counting). | Cyclic interlacing cone volume as a signed sum over permutations, via determinant of indicators. The cyclic interlacing cone fills the share of one flag in volume. |
| `New/TwistedHecke/RootLemma.lean` | 154 | 112 | absent | Root lemma: a term least in all frames obeys Frobenius inequalities; Gauss filtrations. |
| `New/TwistedHecke/TwistingData.lean` | 152 | 81 | A Frobenius-twisted Hecke operator has small elementary divisors (see New.Columns.TwistedHeckeType). | Frobenius-twisted circle of letters: action, depth, excess, weight conditions, basic properties. |
| `New/Weil/FockCoeffDecay.lean` | 35 | 25 | Products of theta forms detect all good forms (see New.Rows.Separation). | Explicit degree-uniform decay of Heisenberg matrix coefficients of homogeneous Fock vectors. |

### Étape 2.2 : regroupement de New par « Part of »

parties distinctes (texte « Part of » recollé, à l'identique) : 52 ; fichiers sans « Part of » : 83 ; sans « This file » : 7

| partie | fichiers | lignes | lignes de code |
|-|-|-|-|
| Seesaw identity for a chain of theta lifts (see New.Seesaw.SeesawTheorem). | 11 | 1229 | 923 |
|  | `Filling/DegreeBounds.lean`, `Seesaw/AdmissibleEvaluation.lean`, `Seesaw/DoubleLiftValue.lean`, `Seesaw/EdgePair.lean`, `Seesaw/EqualLinesOrbit.lean`, `Seesaw/GoodDatumExists.lean`, `Seesaw/LatticeAndTorsionDefs.lean`, `Seesaw/LinesStep.lean`, `Seesaw/MovedVacuumComb.lean`, `Seesaw/StandardLatticeLevel.lean`, `Seesaw/UnfoldingStages.lean` | | |
| Exchange theorem for theta integrals of complementary rank (see New.Exchange.ExchangeTheorem). | 10 | 1153 | 926 |
|  | `Exchange/BlockPartners.lean`, `Exchange/DeterminantVectors.lean`, `Exchange/EqualRankValue.lean`, `Exchange/ExchangeDifference.lean`, `Exchange/LowRankIdentity.lean`, `Exchange/NonnegativeVanishing.lean`, `Exchange/PartnersMatch.lean`, `Exchange/RealPair.lean`, `Exchange/StableSpaces.lean`, `Exchange/StandardCoefficients.lean` | | |
| Real-place Bessel integrals: band limits, energy and open-cell bound (see New.Filling.FillingData). | 9 | 1131 | 840 |
|  | `Filling/BesselSystem.lean`, `RealPlace/BandLimits.lean`, `RealPlace/BesselCut.lean`, `RealPlace/CellNeighbourhood.lean`, `RealPlace/ComplexShells.lean`, `RealPlace/GramSection.lean`, `RealPlace/GramSectionBounds.lean`, `RealPlace/OpenCellBound.lean`, `RealPlace/SobolevCell.lean` | | |
| Incoherent and degenerate pairs are negligible (see New.Filling.CrudeEnergy). | 8 | 2046 | 1551 |
|  | `Filling/BlockBound.lean`, `Filling/BoxPartition.lean`, `Filling/CrudeBoundDefs.lean`, `Filling/LinkPairing.lean`, `Filling/SchurTest.lean`, `Filling/StableCells.lean`, `Filling/ThinClasses.lean`, `RealPlace/VolumeKernel.lean` | | |
| Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement). | 6 | 515 | 387 |
|  | `Selmer/BlocksAndCocycles.lean`, `Selmer/CrystallineBound.lean`, `Selmer/CrystallineRank.lean`, `Selmer/OnePlaceDefect.lean`, `Selmer/RowBalanced.lean`, `Selmer/ThickSpacing.lean` | | |
| Tower method: pairings of kernels bounded floor by floor (see New.RealPlace.LocalTheorem). | 6 | 1247 | 899 |
|  | `RealPlace/ComplexGauge.lean`, `RealPlace/FlatCharts.lean`, `RealPlace/FloorKernels.lean`, `RealPlace/LevelGauge.lean`, `RealPlace/Size.lean`, `RealPlace/WeightPlancherel.lean` | | |
| Phase sums are sharply dominated by local Bessel kernels (see New.Filling.Moments). | 5 | 1662 | 1353 |
|  | `Filling/FiniteSystem.lean`, `Filling/FixedLines.lean`, `Filling/GlobalToLocal.lean`, `Filling/StandardLevel.lean`, `Filling/TopFloor.lean` | | |
| Twisted theta forms lie on one line (see New.Rows.LineArithmetic). | 5 | 770 | 483 |
|  | `Rows/Carrier.lean`, `Rows/LineCoordinates.lean`, `Rows/PartnerCut.lean`, `Rows/SemiInvariantNorm.lean`, `Rows/Separation.lean` | | |
| Cokernel bounds and vanishing cup products for Kisin modules (see New.Lift.LongGap). | 4 | 789 | 538 |
|  | `Lift/CokernelKillers.lean`, `Lift/CupProductBound.lean`, `Lift/ExponentLattices.lean`, `Lift/HodgeExpansion.lean` | | |
| Discrete series coefficients near 1 and explicitly large Bessel functions (see New.DiscreteSeries.RestrictionLemma). | 4 | 581 | 454 |
|  | `DiscreteSeries/BesselExistence.lean`, `DiscreteSeries/GaussianShape.lean`, `DiscreteSeries/MinorExpansion.lean`, `DiscreteSeries/TwoFactorSetup.lean` | | |
| A Frobenius-twisted Hecke operator has small elementary divisors (see New.Columns.TwistedHeckeType). | 3 | 486 | 330 |
|  | `Core/ModuleIndex.lean`, `TwistedHecke/ElementaryDivisors.lean`, `TwistedHecke/TwistingData.lean` | | |
| Crude rows: integral twisted lifts and bounded conjugates (see New.Exchange.CrudeRows). | 3 | 627 | 439 |
|  | `Exchange/GridFirstColumns.lean`, `Exchange/GridMove.lean`, `Exchange/RowLadder.lean` | | |
| Integral comparison forms seeing the twist through one number (see New.Rows.ComparisonForms). | 3 | 668 | 504 |
|  | `Rows/CartanIntegrality.lean`, `Rows/GluedFormTheta.lean`, `Rows/MemberKernels.lean` | | |
| Products of theta forms detect all good forms (see New.Rows.Separation). | 3 | 352 | 279 |
|  | `Rows/NaturalFormNear.lean`, `Rows/SparseThetaSum.lean`, `Weil/FockCoeffDecay.lean` | | |
| Ribet's method with congruent blocks and tied auxiliary primes (see New.Selmer.RibetElement). | 3 | 385 | 312 |
|  | `Selmer/RibetCramer.lean`, `Selmer/RibetFirstOrder.lean`, `Selmer/TateTwistSteps.lean` | | |
| Tight frames and an integral standard theta function (see New.Curve.FrameSections). | 3 | 471 | 339 |
|  | `Curve/ConjugatesOfJets.lean`, `Curve/IntegralVacuum.lean`, `Curve/TightFrameExists.lean` | | |
| An approximate projector from averages over generic matrices (see New.TwistedHecke.ElementaryDivisors). | 2 | 274 | 200 |
|  | `TwistedHecke/ClassMeans.lean`, `TwistedHecke/FrobeniusFactors.lean` | | |
| Dimension bounds mod p from flags and a cone volume (see New.TwistedHecke.Counting). | 2 | 230 | 175 |
|  | `TwistedHecke/DeepFormCost.lean`, `TwistedHecke/InterlacingCone.lean` | | |
| Divisibility of the chain of theta lifts at each prime (see New.Columns.LocalStatement). | 2 | 205 | 105 |
|  | `Columns/SizeEstimates.lean`, `Curve/LiveSum.lean` | | |
| Galois representations of theta lifts: irreducible block plus string (see New.Selmer.RowsExist). | 2 | 313 | 218 |
|  | `Selmer/AptTupleDefs.lean`, `Selmer/LabelledColumns.lean` | | |
| Good forms on different unitary groups have equal traces (see New.Trace.GoodFormTransfer). | 2 | 112 | 78 |
|  | `GaloisRep/LabelUniqueness.lean`, `Trace/LabelRigidity.lean` | | |
| Injectivity and norm of a chain of theta lifts (see New.Exchange.TriangleArrows). | 2 | 121 | 77 |
|  | `Exchange/ChainNorms.lean`, `Exchange/TriangleNorms.lean` | | |
| Length bound for crystalline classes with few low weights (see New.Lift.ExponentTheorems). | 2 | 659 | 488 |
|  | `Lift/FewLowJumps.lean`, `Lift/LongGap.lean` | | |
| Non-lifts sharing one Hecke root have zero theta periods (see New.Rows.MemberOrthogonality). | 2 | 267 | 231 |
|  | `SiegelWeil/AuxPairVanishing.lean`, `SiegelWeil/DescentsVanishPlanes.lean` | | |
| One anticyclotomic twist makes all Selmer groups short (see New.Selmer.TwistForRows). | 2 | 481 | 351 |
|  | `Selmer/Corepresentable.lean`, `Selmer/TwistTheorem.lean` | | |
| Scaled Hecke operators repair divisibility at inert primes pairing tops (see New.Columns.LocalStatement). | 2 | 288 | 205 |
|  | `Columns/JetExponentBound.lean`, `Columns/MarkedPrimeType.lean` | | |
| Second moment of the Poincaré series with constant one (see New.Filling.Moments). | 2 | 369 | 275 |
|  | `Filling/AmplitudeSums.lean`, `Heights/OneDeterminant.lean` | | |
| The inequality (⋆): upper bound for weighted non-split primes (see New.Main). | 2 | 270 | 168 |
|  | `Endgame/LongForms.lean`, `Endgame/ShortAndEnough.lean` | | |
| Tied conditions at new primes shrink Selmer groups (see New.Selmer.TwistTheorem). | 2 | 319 | 261 |
|  | `Selmer/LinePointPowers.lean`, `Selmer/TiltingLemma.lean` | | |
| Trading denominators at the level prime for a column operator (see New.Columns.TwistedHeckeType). | 2 | 701 | 457 |
|  | `Seesaw/LiftCharacters.lean`, `Seesaw/NamesAtSplitLevel.lean` | | |
| A twist with few congruences for each prime (see New.Selmer.FitTwistsExist). | 1 | 66 | 43 |
|  | `Selmer/RankOneDenominator.lean` | | |
| Agreeing characters force shared vectors up the flag (see New.Filling.BoxPartition). | 1 | 191 | 137 |
|  | `Filling/CrudeEnergy.lean` | | |
| Algebraic Hecke characters (type A₀); extension of the quadratic character of a CM field (known result; see Lib.ClassField.HeckeCharacter.SplittingCharExists). | 1 | 36 | 19 |
|  | `Seesaw/IntegralAway.lean` | | |
| Crude denominators and conjugate bounds for theta jets (see New.Rows.MemberKernels). | 1 | 139 | 64 |
|  | `Exchange/CrudeModularData.lean` | | |
| Deformed trace at one auxiliary level bounds the denominator (see New.Patching.OnePrimeTie). | 1 | 118 | 87 |
|  | `Patching/OnePrime.lean` | | |
| Denominator of projection to lifts, without the even part (see New.Selmer.DenominatorBound). | 1 | 127 | 74 |
|  | `Selmer/DeterminantBound.lean` | | |
| Each ratio of Hecke values repays one direction (see New.Rows.HeckeValueHeight). | 1 | 94 | 65 |
|  | `Rows/MonomialCoefficientVector.lean` | | |
| Every row pairs with a restriction of explicit level (see New.Exchange.RowsReached). | 1 | 243 | 207 |
|  | `DiscreteSeries/RestrictionLemma.lean` | | |
| Exchange of theta kernels with explicit determinant polynomials (see New.Rows.Carrier). | 1 | 113 | 85 |
|  | `Rows/RealMatching.lean` | | |
| Lift then descent is proportional to descent then lift (see New.Exchange.OneSquare). | 1 | 220 | 152 |
|  | `Exchange/SquareLawFourier.lean` | | |
| Normal form of theta series at non-split primes (see New.Curve.FormalParameter). | 1 | 143 | 108 |
|  | `Curve/ThetaProducts.lean` | | |
| One-sided bound for non-split primes gives a zero-free half-plane (see New.Endgame.OneSidedCriterion). | 1 | 111 | 68 |
|  | `Endgame/PrimeError.lean` | | |
| Positive kernels and a sieve losing almost nothing (see New.Filling.GlobalSieve). | 1 | 175 | 105 |
|  | `Filling/EichlerFlag.lean` | | |
| Reduction theory: Mahler-Godement compactness, finite covolume, adelic Minkowski theorems (known result; see Lib.Adelic.Reduction.Defs). | 1 | 37 | 27 |
|  | `Core/ClassCountBound.lean` | | |
| Short columns span; size of all conjugates of the chain (see New.Columns.LocalStatement). | 1 | 338 | 233 |
|  | `Columns/ChainValuation.lean` | | |
| Some jet is no more divisible than predicted (see New.Rows.GluedFormTheta). | 1 | 146 | 122 |
|  | `Curve/DepthPairs.lean` | | |
| Tame types: exponent independent of the ramification index (see New.Lift.ExponentTheorems). | 1 | 286 | 230 |
|  | `Lift/SparseThickLetters.lean` | | |
| The rows repay the cost of the idle directions (see New.Rows.LiftVolumeHeight). | 1 | 82 | 50 |
|  | `Rows/RowVolume.lean` | | |
| Ties hold on forms and weak lifts do not move (see New.Patching.OnePrimeTie). | 1 | 87 | 63 |
|  | `Selmer/HeckeString.lean` | | |
| Translates of the columns fill the rows (see New.Filling.FillingTheorem). | 1 | 345 | 291 |
|  | `Filling/Moments.lean` | | |
| Triangular Taylor–Wiles primes controlling the even classes (see New.Selmer.TrianglePrimes). | 1 | 195 | 170 |
|  | `Selmer/ReciprocityLaw.lean` | | |
| Unfolded periods as finite sums with controlled denominators (see New.Seesaw.SeesawTheorem). | 1 | 107 | 81 |
|  | `Seesaw/IntegralAsCosetSum.lean` | | |
| (sans « Part of ») | 83 | 12828 | 8523 |
|  | `Columns/ColumnDefs.lean`, `Columns/LocalStatement.lean`, `Columns/TwistedHeckeType.lean`, `Curve/ConjugateGenerator.lean`, `Curve/FormalParameter.lean`, `Curve/FrameSections.lean`, `Curve/JetDivisibility.lean`, `Curve/KatzDivisibility.lean`, `Curve/PeriodDefs.lean`, `Data/AdmissibleData.lean`, `Data/ChosenPlaceLevels.lean`, `Data/DataExist.lean`, `Data/Different.lean`, `Data/Magnitudes.lean`, `Data/Weights.lean`, `Data/WeilDataOfE.lean`, `Endgame/OneSidedCriterion.lean`, `Exchange/AlgebraicPartConjugates.lean`, `Exchange/AlgebraicPartDefs.lean`, `Exchange/CharacterLiftNorm.lean`, `Exchange/CostOfSquares.lean`, `Exchange/CrudeRows.lean`, `Exchange/ExchangeTheorem.lean`, `Exchange/GridModuli.lean`, `Exchange/GridParameters.lean`, `Exchange/LValueRatio.lean`, `Exchange/OneSquare.lean`, `Exchange/RowsReached.lean`, `Exchange/SteepParameters.lean`, `Exchange/TriangleArrows.lean`, `Exchange/TriangleLevelExponent.lean`, `Filling/ColumnCoords.lean`, `Filling/FillingAdmissible.lean`, `Filling/FillingData.lean`, `Filling/FillingTheorem.lean`, `Filling/GlobalSieve.lean`, `Filling/GramLiouville.lean`, `Filling/LatticeChart.lean`, `Filling/LevelBridge.lean`, `Filling/NearTerms.lean`, `Filling/PoincareSeries.lean`, `Filling/RowDimension.lean`, `Filling/Setup.lean`, `Filling/UnipotentCovolume.lean`, `Forms/AuxiliaryPair.lean`, `Heights/Heights.lean`, `Lift/ExponentTheorems.lean`, `Main.lean`, `Patching/OnePrimeTie.lean`, `RealPlace/BesselOrthonormal.lean`, `RealPlace/FrameNorm.lean`, `RealPlace/LocalTheorem.lean`, `Rows/ComparisonForms.lean`, `Rows/HeckeValueHeight.lean`, `Rows/LiftVolumeHeight.lean`, `Rows/LineArithmetic.lean`, `Rows/MemberOrthogonality.lean`, `Rows/StackedDeterminants.lean`, `Seesaw/AdmissibleComb.lean`, `Seesaw/BesselGeneric.lean`, `Seesaw/FramesForY.lean`, `Seesaw/GradingsOfY.lean`, `Seesaw/IndexTypes.lean`, `Seesaw/PairTensorData.lean`, `Seesaw/SeesawTheorem.lean`, `Selmer/AptTuples.lean`, `Selmer/BaseLevelOfLabel.lean`, `Selmer/DenominatorBound.lean`, `Selmer/FitTwists.lean`, `Selmer/FitTwistsExist.lean`, `Selmer/HeckeStableSubspaces.lean`, `Selmer/LevelPlacesChosen.lean`, `Selmer/RibetElement.lean`, `Selmer/RootsOfUnityPoints.lean`, `Selmer/RowsExist.lean`, `Selmer/TrianglePrimes.lean`, `Selmer/TwistForRows.lean`, `Selmer/ValueFamilies.lean`, `Trace/BadShare.lean`, `Trace/GoodFormTransfer.lean`, `Trace/GoodIdempotent.lean`, `TwistedHecke/Counting.lean`, `TwistedHecke/RootLemma.lean` | | |

variante : regroupement par le module de « (see …) » : 44 groupes
- (sans « Part of ») | 83 | 12828 | 8523
- New.Seesaw.SeesawTheorem | 12 | 1336 | 1004
- New.Exchange.ExchangeTheorem | 10 | 1153 | 926
- New.Filling.FillingData | 9 | 1131 | 840
- New.Selmer.RibetElement | 9 | 900 | 699
- New.Filling.CrudeEnergy | 8 | 2046 | 1551
- New.Filling.Moments | 7 | 2031 | 1628
- New.RealPlace.LocalTheorem | 6 | 1247 | 899
- New.Columns.LocalStatement | 5 | 831 | 543
- New.Columns.TwistedHeckeType | 5 | 1187 | 787
- New.Rows.LineArithmetic | 5 | 770 | 483
- New.DiscreteSeries.RestrictionLemma | 4 | 581 | 454
- New.Lift.LongGap | 4 | 789 | 538
- New.Curve.FrameSections | 3 | 471 | 339
- New.Exchange.CrudeRows | 3 | 627 | 439
- New.Lift.ExponentTheorems | 3 | 945 | 718
- New.Rows.ComparisonForms | 3 | 668 | 504
- New.Rows.Separation | 3 | 352 | 279
- (sans « see ») | 2 | 73 | 46
- New.Exchange.TriangleArrows | 2 | 121 | 77
- New.Main | 2 | 270 | 168
- New.Patching.OnePrimeTie | 2 | 205 | 150
- New.Rows.MemberOrthogonality | 2 | 267 | 231
- New.Selmer.RowsExist | 2 | 313 | 218
- New.Selmer.TwistForRows | 2 | 481 | 351
- New.Selmer.TwistTheorem | 2 | 319 | 261
- New.Trace.GoodFormTransfer | 2 | 112 | 78
- New.TwistedHecke.Counting | 2 | 230 | 175
- New.TwistedHecke.ElementaryDivisors | 2 | 274 | 200
- New.Curve.FormalParameter | 1 | 143 | 108
- New.Endgame.OneSidedCriterion | 1 | 111 | 68
- New.Exchange.OneSquare | 1 | 220 | 152
- New.Exchange.RowsReached | 1 | 243 | 207
- New.Filling.BoxPartition | 1 | 191 | 137
- New.Filling.FillingTheorem | 1 | 345 | 291
- New.Filling.GlobalSieve | 1 | 175 | 105
- New.Rows.Carrier | 1 | 113 | 85
- New.Rows.GluedFormTheta | 1 | 146 | 122
- New.Rows.HeckeValueHeight | 1 | 94 | 65
- New.Rows.LiftVolumeHeight | 1 | 82 | 50
- New.Rows.MemberKernels | 1 | 139 | 64
- New.Selmer.DenominatorBound | 1 | 127 | 74
- New.Selmer.FitTwistsExist | 1 | 66 | 43
- New.Selmer.TrianglePrimes | 1 | 195 | 170

### Étape 2.3 : regroupement de New par sous-dossier de premier niveau


| sous-dossier | fichiers | lignes | lignes de code |
|-|-|-|-|
| (racine) | 1 | 204 | 64 |
| Columns | 7 | 1376 | 975 |
| Core | 2 | 110 | 63 |
| Curve | 12 | 1525 | 1106 |
| Data | 7 | 1233 | 694 |
| DiscreteSeries | 5 | 824 | 661 |
| Endgame | 4 | 480 | 299 |
| Exchange | 31 | 4258 | 3012 |
| Filling | 31 | 6497 | 4780 |
| Forms | 1 | 179 | 108 |
| GaloisRep | 1 | 59 | 45 |
| Heights | 2 | 226 | 137 |
| Lift | 8 | 1873 | 1342 |
| Patching | 2 | 422 | 334 |
| RealPlace | 18 | 3117 | 2328 |
| Rows | 19 | 3231 | 2252 |
| Seesaw | 21 | 3143 | 2102 |
| Selmer | 32 | 4104 | 3054 |
| SiegelWeil | 2 | 267 | 231 |
| Trace | 4 | 481 | 290 |
| TwistedHecke | 8 | 1304 | 948 |
| Weil | 1 | 35 | 25 |
| TOTAL | 219 | 34948 | 24850 |

### Étape 2.4 : `Lib`

#### Étape 2.4 : Lib, regroupement par « Part of »

parties distinctes (texte « Part of » recollé, à l'identique) : 101 ; fichiers sans « Part of » : 157 ; sans « This file » : 18

| partie | fichiers | lignes | lignes de code |
|-|-|-|-|
| Descent of torsion étale cohomology along v-covers; excision, transfer, limits (known result; see Lib.Cohomology.Etale.ContinuityAtlas). | 21 | 2638 | 1525 |
| Adelic Weil representation of a unitary group and the invariant theta functional (known result; see Lib.Weil.DualPair.PairSplitting). | 18 | 2187 | 1297 |
| Hilbert ramification theory for infinite Galois extensions; ideles and ideal classes (known result; see Lib.ClassField.Places.LocalFrobenius). | 15 | 1651 | 981 |
| Cusp forms: rapid decay, finite dimension, Poincaré series; algebraic modular forms (known result; see Lib.Adelic.CuspForms.Petersson). | 13 | 1693 | 1026 |
| Theta kernels of unitary dual pairs: functoriality, seesaw, growth, rapid decay (known result; see Lib.Weil.DualPair.KernelDecay). | 13 | 1861 | 1146 |
| Adeles of a number field: base change, discreteness and compact quotient, modulus (known result; see Lib.Adelic.Adeles.IdeleHilbert90). | 11 | 1503 | 921 |
| Complex uniformisation of PEL abelian varieties; Appell–Humbert; finite class number (known result; see Lib.Shimura.Uniformisation.AppellHumbert). | 11 | 2042 | 1396 |
| Schrödinger and mixed models of the Weil representation; action of parabolic subgroups (known result; see Lib.Weil.MixedModel.ZeroTermLaw). | 11 | 1873 | 1181 |
| Cyclic base change of prime degree for definite unitary groups (weak lift, local matching) (known result; see Lib.GaloisRep.BaseChange.BaseChangeEigenchar). | 9 | 1258 | 954 |
| Kisin lattice (Breuil–Kisin module) of a crystalline lattice (known result; see Lib.PadicHodge.WachKisin.PeriodMatrixFrame). | 9 | 1686 | 1142 |
| Algebraic Hecke characters (type A₀); extension of the quadratic character of a CM field (known result; see Lib.ClassField.HeckeCharacter.SplittingCharExists). | 8 | 762 | 443 |
| Bargmann–Fock model of the harmonic (oscillator) representation of U(p,q) (known result; see Lib.Weil.Fock.OscillatorPair). | 8 | 799 | 519 |
| Class of the diagonal and Künneth surjectivity in Hodge cohomology (Grothendieck symbols) (known result; see Lib.Cohomology.Hodge.FixedPointFormula). | 8 | 1219 | 785 |
| Flensted-Jensen's function: coefficient of the lowest K-type of a discrete series (known result; see Lib.DiscreteSeries.FlenstedJensen.KTypeProjection). | 8 | 726 | 421 |
| Galois representations attached to forms on definite unitary groups (known result; see Lib.GaloisRep.Main.AvatarCompatibility). | 8 | 808 | 597 |
| Green's characters of GL_n(F_q) and the parabolic-induction ring (known result; see Lib.LocalGL.Green.LabelDegree). | 8 | 917 | 582 |
| Standard basis theorem for Schur (dual Weyl) modules over any ring, with character (known result; see Lib.GLn.SchurModule.MinorBasis). | 8 | 901 | 501 |
| Exponents, U-operators and spherical vectors at pro-p Iwahori level; conjugacy in I t I (known result; see Lib.LocalGL.Tadic.ChainLemma). | 7 | 1031 | 697 |
| Greenberg–Wiles formula, as a lower bound for the dual side (known result; see Lib.ClassField.GreenbergWiles.GreenbergWilesBound). | 7 | 740 | 560 |
| Haar measure of U(J) in Cayley coordinates, volume of U(n), polynomial volume growth (known result; see Lib.DiscreteSeries.Haar.RegularRepL2). | 7 | 494 | 293 |
| Hodge–Tate images of point classes are non-zero and detect degrees of zero-cycles (known result; see Lib.Cohomology.PointClass.GaloisRep). | 7 | 1359 | 1018 |
| Potentially crystalline representations, Hodge–Tate weights, Weil–Deligne Frobenius (known result; see Lib.PadicHodge.Crystalline.RegularityFrobenius). | 7 | 843 | 509 |
| Fontaine's period rings and the fundamental exact sequence (known result; see Lib.PadicHodge.PeriodRings.BdR). | 6 | 1099 | 651 |
| Galois cohomology in degrees ≤ 2: Shapiro, Hilbert 90, Kummer, symbols, Herbrand quotient (known result; see Lib.ClassField.GaloisCohomology.CyclicNorm). | 6 | 699 | 380 |
| Crystalline comparison: p-adic étale cohomology with good reduction is crystalline (known result; see Lib.PadicComparison.Crystalline.CrystallineClasses). | 5 | 707 | 492 |
| Hodge–Tate map from Hodge cohomology to p-adic étale cohomology (known result; see Lib.PadicComparison.HodgeTate.HodgeTateVectors). | 5 | 630 | 393 |
| Integral Kuga–Sato models for GU(1,n−1) with level covers and congruence relation (known result; see Lib.Shimura.IntegralModel.ModelExistence). | 5 | 1301 | 910 |
| Invariant integration on a quotient (Weil's formula), unfolding, unimodularity (known result; see Lib.Adelic.QuotientMeasure.Unimodular). | 5 | 562 | 370 |
| Local-global compatibility at tame level, away from and at l (known result; see Lib.GaloisRep.LocalGlobal.LabelCompatibility). | 5 | 439 | 312 |
| Moduli of abelian varieties by theta values (theta-null embedding, universal family) (known result; see Lib.Shimura.ThetaModuli.UniversalFamily). | 5 | 1100 | 795 |
| Proper base change; invariance under extension of algebraically closed fields (known result; see Lib.Cohomology.ProperBaseChange.ProperBaseChange). | 5 | 990 | 688 |
| Theta correspondence of discrete series for real unitary dual pairs; joint harmonics (known result; see Lib.DiscreteSeries.Theta.LocalThetaCorrespondence). | 5 | 497 | 306 |
| Abelian schemes: isogenies finite flat, [m]*L = L^{m²}, Cartier, unramified torsion (known result; see Lib.Shimura.AbelianScheme.ThetaFamily). | 4 | 486 | 291 |
| Commutativity of the spherical Hecke algebra of GL_n; Eichler commutation relation (known result; see Lib.General.LinearAlgebra.ColumnLattices). | 4 | 585 | 343 |
| Global class field theory: Albert–Brauer–Hasse–Noether, reciprocity, existence, norms (known result; see Lib.ClassField.Global.AlbertBrauerHasseNoether). | 4 | 559 | 428 |
| Good reduction of unitary PEL abelian varieties, in analytic form (no toric degeneration) (known result; see Lib.Shimura.GoodReduction.ArcReduction). | 4 | 695 | 492 |
| Isotropic flags in unitary groups: Heisenberg radicals, big Bruhat cell, Haar measure (known result; see Lib.DiscreteSeries.Bruhat.ComplexPlace). | 4 | 911 | 587 |
| Lowest K-type and Casimir value determine a discrete series coefficient; analytic vectors (known result; see Lib.DiscreteSeries.Rigidity.CasimirGrowth). | 4 | 518 | 342 |
| Primitive comparison theorem and period isomorphism (known result; see Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology). | 4 | 320 | 236 |
| Self-duality of a number field in its adeles; strong approximation; Poisson inequality (known result; see Lib.Adelic.Adeles.OneSidedPoisson). | 4 | 240 | 133 |
| Transfer of Bessel and Fourier–Jacobi periods under a theta lift (one unfolding step) (known result; see Lib.Weil.Periods.UnfoldingStep). | 4 | 493 | 285 |
| Abstract Hecke operators of a pair (G,K), level eigenspaces, weighted class sums (known result; see Lib.Adelic.Hecke.ClassMean). | 3 | 311 | 169 |
| Adelic points of unitary groups, levels and Haar measures (known result; see Lib.Adelic.Reduction.MinkowskiSecond). | 3 | 454 | 219 |
| Almost acyclicity of the structure sheaf for the v-topology (known result; see Lib.PadicComparison.Descent.AlmostAcyclic). | 3 | 633 | 411 |
| Contravariant form on Weyl's lattice, Fischer product, irreducibility under U(n) (known result; see Lib.Adelic.CuspForms.DeltaForms). | 3 | 417 | 238 |
| Discrete series character on the compact Cartan by orbital integrals; formal degree (known result; see Lib.DiscreteSeries.Character.FormalDegree). | 3 | 492 | 355 |
| Dual of a Weyl module by Jacobi's complementary minors; Cartan component (known result; see Lib.GLn.Branching.Branching). | 3 | 200 | 131 |
| Hecke L-functions: Euler product, continuation to s = 1, non-vanishing, prime densities (known result; see Lib.ClassField.HeckeL.HeckeContinuation). | 3 | 483 | 305 |
| Holomorphic discrete series: highest coefficient and reproducing property (known result; see Lib.DiscreteSeries.Holomorphic.HolomorphicExtension). | 3 | 146 | 89 |
| Limits of crystalline representations with bounded weights are crystalline (known result; see Lib.PadicHodge.Limit.LocalLimit). | 3 | 522 | 393 |
| Local heights and Tate's trick; integrality of CM theta functions and torsion translates (known result; see Lib.CM.LocalHeight.IntegralParameter). | 3 | 393 | 290 |
| Reduction theory: Mahler-Godement compactness, finite covolume, adelic Minkowski theorems (known result; see Lib.Adelic.Reduction.Defs). | 3 | 386 | 247 |
| Schur orthogonality; coefficients of integrable discrete series are cusp forms (known result; see Lib.DiscreteSeries.CuspKernel.CircleMean). | 3 | 373 | 242 |
| Theta group of an ample line bundle: span of sections, K(L), symmetric theta structures (known result; see Lib.Shimura.ThetaGroup.RigidFibres). | 3 | 368 | 232 |
| Tower property: constant term of a theta lift along an isotropic line (known result; see Lib.SiegelWeil.Tower.LargeSideConstantTerm). | 3 | 340 | 251 |
| Witt's extension theorem for hermitian forms; unimodular lattices; Iwasawa decomposition (known result; see Lib.SiegelWeil.SingularForms.AdaptedHom). | 3 | 443 | 242 |
| Bessel subgroup of a real unitary group: coordinates, Haar measure, Bessel functions (known result; see Lib.DiscreteSeries.Bessel.RealMeasures). | 2 | 267 | 138 |
| Comparison of cohomology theories by duality: a diagonal kernel on products of P¹ (known result; see Lib.Cohomology.ProjectiveLine.NormalizationPullback). | 2 | 300 | 209 |
| Gauss sums of a character of the determinant over matrix rings (known result; see Lib.Weil.GaussSum.ShearInvariance). | 2 | 239 | 130 |
| Half of the holomorphic Lefschetz (Woods Hole) formula for h-forms and correspondences (known result; see Lib.Cohomology.PointClass.GaloisRep). | 2 | 188 | 99 |
| Joint harmonics and global theta lifts between discrete series types (known result; see Lib.Weil.Lift.Edge). | 2 | 305 | 187 |
| Kisin modules: Galois action trivial modulo the variable, Hodge–Tate weights read off (known result; see Lib.PadicHodge.WachGamma.Letters). | 2 | 337 | 160 |
| Kummer sequence, Chern class of O(1), projective line formula (tilted O/p coefficients) (known result; see Lib.Cohomology.ProjectiveLine.NormalizationPullback). | 2 | 509 | 320 |
| Landherr's Hasse principle for hermitian forms; weak approximation for unitary groups (known result; see Lib.Adelic.Landherr.Landherr). | 2 | 100 | 71 |
| Local Tate duality in degree 1, as an upper bound for orthogonal groups of cocycles (known result; see Lib.ClassField.LocalDuality.CrystallineDuality). | 2 | 464 | 340 |
| Main theorem of complex multiplication for elliptic curves, soft form (known result; see Lib.CM.FormalGroup.FormalHeight). | 2 | 499 | 315 |
| Poincaré series along a Bessel subgroup, unfolding; unipotent strong approximation (known result; see Lib.Adelic.Poincare.BesselSubgroup). | 2 | 226 | 97 |
| Pseudocharacters, Brauer–Nesbitt, Clifford; compact subgroups of GL_n stabilise a lattice (known result; see Lib.GaloisRep.Pseudocharacter.FibreSum). | 2 | 275 | 182 |
| Siegel–Weil formula in the convergent range (known result; see Lib.SiegelWeil.Formula.SiegelWeilFormula). | 2 | 378 | 285 |
| Sigma and theta functions of a lattice, addition and doubling formulas, uniformisation (known result; see Lib.CM.Sigma.CurveTheta). | 2 | 311 | 186 |
| Simple trace formula: Hecke trace on a definite group; non-elliptic terms vanish (known result; see Lib.Shimura.TraceFormula.MarkedEqDefinite). | 2 | 96 | 65 |
| Transfer of eigensystems between inner forms of a unitary group differing at a real place (known result; see Lib.Shimura.Transfer.PELDataExistence). | 2 | 334 | 263 |
| Artin–Schreier–Witt resolution over the tilt (known result; see Lib.PadicHodge.WachGamma.KisinModuleDefs). | 1 | 97 | 45 |
| Ax–Sen–Tate theorem and Tate's vanishing of the invariants of C_p(i) (known result; see Lib.PadicHodge.TateSen.NearOne). | 1 | 71 | 38 |
| Bloch–Kato finite local condition: rank formula and size of its annihilator (known result; see Lib.PadicHodge.BlochKato.BlochKato). | 1 | 82 | 56 |
| Bound for the odd part of a twisted Tate–Shafarevich group of an abelian CM field (known result; see Lib.Cyclotomic.OddSha.OddShaBound). | 1 | 97 | 37 |
| Branching from GL(n+1) to GL(n) with multiplicity one (known result; see Lib.GLn.Branching.Branching). | 1 | 201 | 124 |
| Characters with finite image on inertia are potentially crystalline of weight 0 (known result; see Lib.PadicHodge.Characters.LocalCharacters). | 1 | 193 | 152 |
| Chowla-Selberg formula in logarithmic form (known result; see Lib.CM.FormalGroup.FormalHeight). | 1 | 76 | 51 |
| Comparison of simple trace formulas for unitary groups that differ only at real places (known result; see Lib.LocalGL.TraceFormula.TraceComparison). | 1 | 145 | 106 |
| Congruence relation for the crystalline Frobenius (known result; see Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology). | 1 | 81 | 62 |
| Deformations of the PEL object have at most n-1 parameters (known result; see Lib.Shimura.Deformation.TangentBound). | 1 | 183 | 146 |
| Density of algebraic vectors, congruences to supercuspidal types; limits of eigensystems (known result; see Lib.GaloisRep.WeightCongruence.WeightCongruence). | 1 | 257 | 180 |
| Eichler–Shimura congruence relation for GU(1,n−1) at a split place: the pointwise step (known result; see Lib.Shimura.CongruenceRelation.CongruenceStep). | 1 | 226 | 171 |
| Frobenius' dimension formula and irreducibility of the theta group (known result; see Lib.Shimura.ComplexTheta.ThetaDimension). | 1 | 57 | 25 |
| Galois representation cut out of cohomology by a Hecke eigensystem; Eichler-Shimura (known result; see Lib.Cohomology.PointClass.GaloisRep). | 1 | 101 | 79 |
| Grunwald–Wang theorem in prime exponent (known result; see Lib.GaloisRep.Main.AttachedDeterminant). | 1 | 64 | 42 |
| Hecke algebra of a pair and its action by correspondences on the base of a tower (known result; see Lib.Shimura.HeckeTower.WildType). | 1 | 50 | 22 |
| Hilbert 90 for GL_n and norm surjectivity on units, cyclic action, congruence level (known result; see Lib.GaloisRep.Hilbert90.TameDescent). | 1 | 96 | 71 |
| Mass formula for unimodular hermitian lattices: ratio of consecutive masses (known result; see Lib.SiegelWeil.Mass.MassRatio). | 1 | 150 | 102 |
| Non-vanishing of theta lifts in large rank (known result; see Lib.Weil.CompactLift.RallisFormula). | 1 | 511 | 351 |
| Normal generation of sections on abelian varieties, kept under good reduction (known result; see Lib.Shimura.ThetaNormality.RiemannRelation). | 1 | 248 | 178 |
| Shintani descent for GL_n(F_q), with the lift named (known result; see Lib.LocalGL.Shintani.ShintaniLifting). | 1 | 484 | 344 |
| Singular forms are governed by their coefficients at unimodular indices (known result; see Lib.SiegelWeil.SingularForms.SingularForms). | 1 | 184 | 116 |
| Stickelberger annihilation and Kolyvagin–Rubin bound for odd twisted components (known result; see Lib.Cyclotomic.Kolyvagin.ComponentBound). | 1 | 34 | 12 |
| Taylor–Wiles freeness at auxiliary primes, up to the orders of the stabilisers (known result; see Lib.LocalGL.TaylorWiles.AuxPlaceOperators). | 1 | 83 | 49 |
| The Brauer lift is a virtual character; cuspidal times Steinberg is induced from a torus (known result; see Lib.LocalGL.Green.CuspidalInnerProduct). | 1 | 109 | 73 |
| Theta lift for a definite unitary pair as a class sum on algebraic modular forms (known result; see Lib.Weil.CompactLift.RallisFormula). | 1 | 172 | 110 |
| Transference theorem: covering radius of a lattice against the first minimum of its dual (known result; see Lib.Adelic.QuotientMeasure.Unimodular). | 1 | 213 | 141 |
| Weyl character and dimension formulas for U(n) and products of unitary groups (known result; see Lib.DiscreteSeries.Character.KTypeMultiplicity). | 1 | 30 | 15 |
| ℓ-adic avatar of an algebraic Hecke character and its local behaviour (known result; see Lib.GaloisRep.Main.AvatarCompatibility). | 1 | 218 | 166 |
| (sans « Part of ») | 157 | 20726 | 14427 |

variante : regroupement par le module de « (see …) » : 2 groupes
- (sans « see ») | 416 | 57124 | 36853
- (sans « Part of ») | 157 | 20726 | 14427

#### Étape 2.4 : Lib, regroupement par sous-dossier de premier niveau


| sous-dossier | fichiers | lignes | lignes de code | plus gros fichier | sa ligne « This file » (sinon 1re phrase de l'en-tête) |
|-|-|-|-|-|-|
| Adelic | 56 | 7171 | 4336 | `Lib/Adelic/Unitary/CongruenceLevel.lean` (402 lignes) | This file: Reduction maps, principal levels, levels cut out by reductions at split places; index. Parahoric and pro-p Iwahori groups, dominant cone, exponents, multiplicativity of U-operators. Principal congruence subgroups: neighbourhood basis, index bound, quotients of profinite integers. |
| Analytic | 5 | 702 | 510 | `Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean` (206 lignes) | This file: Some prime in a class has quadratic twists zero-free on a half-strip; three lines. |
| CM | 11 | 1868 | 1249 | `Lib/CM/Sigma/CurveTheta.lean` (390 lignes) | This file: Weierstrass functions cover the cubic; sigma doubling; zeros and derivative of ℘'. Taylor series, normalised CM lattice, theta function and coordinates at a 2-torsion origin. Generator of the imaginary quadratic integer ring; stability under conjugation. Lattice invariants via E4, E6, discriminant; uniformisation of elliptic curves. CM lattices correspond to scaled fractional ideals; existence and area formula. Theta function shifted by a two-torsion point: cubic, addition, doubling, multiplier. |
| ClassField | 55 | 6713 | 4383 | `Lib/ClassField/LocalDuality/RealPlaceSymbols.lean` (297 lignes) | This file: Invariant map Br(k) ≅ Q/Z of a henselian local field and its functoriality. Number of Kummer cocycles; finiteness of local 1-cocycles of finite modules. The local Artin map sends uniformisers to geometric Frobenius elements. Order bound for orthogonal cocycle groups, the inequality for local Tate duality. Complex conjugations; symbol of a totally positive element dies keeping real places real. |
| Cohomology | 45 | 7124 | 4687 | `Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean` (608 lignes) | This file: Projective line formula for tilted O/p coefficients via a left inverse of cup with η. Projective line formula for mod-l cohomology over bases mapping to fields or C_p. Loci keeping coincidences among finitely many maps to a proper functor form a cover. Comparison property for opens of affine space in (P¹)^d and standard étale charts. Pull-back along a finite linear projection to projective space is injective (transfer). |
| Cyclotomic | 5 | 875 | 671 | `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean` (452 lignes) | This file: Kolyvagin derivative cocycles of Gauss sums: ramification and the Frobenius-to-inertia relation. Artin reciprocity and Kummer duality relations for twisted cocycles over cyclotomic fields. Stickelberger annihilation of odd twisted classes; Kolyvagin-Rubin bound on detecting elements. |
| DiscreteSeries | 50 | 6047 | 3982 | `Lib/DiscreteSeries/Bruhat/BigCell.lean` (554 lignes) | This file: Product integrals, measurability, and L² bounds of integral operators multiply over products. The unipotent character written as a trace against a matrix. Heisenberg floors, their measures, quadric charts and convolution towers over an abstract place. Open Bruhat cell of a unitary group: existence from nonzero minors, and uniqueness. |
| GLn | 16 | 1740 | 1102 | `Lib/GLn/Branching/Branching.lean` (276 lignes) | This file: Extremal vector is cyclic; Schur's lemma for U(n) on Weyl modules. Dual of a Weyl module by Jacobi complementary minors, as unimodular integral isometry. Multiplicity-one branching GL(n+1) to GL(n) as an integral map with explicit norm bound. |
| GaloisRep | 32 | 4321 | 3234 | `Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean` (325 lignes) | This file: Twisted trace over E' is proportional to trace over E for matching functions. Existence of weak prime-degree base change for definite unitary groups with matched local data. Base change keeps a pro-p Iwahori eigencharacter, composed with the norm. |
| General | 82 | 8382 | 5107 | `Lib/General/Groups/ValuationPair.lean` (398 lignes) | This file: Unitary group of a form over a star ring; integral, congruence subgroups; topology instances. Abstract Heisenberg bicharacter, representation, vacuum function and group action with cocycle. Twisted norm and its basic laws, tame cyclic actions, profinite rings. Ring pairs behaving as valuation rings after patching along idempotents. |
| LocalGL | 23 | 3220 | 2265 | `Lib/LocalGL/Shintani/LabelCharacters.lean` (484 lignes) | This file: Shintani norm via `IsRootChoice`: descent keeps inner products, commutes with induction; extension. Frobenius reciprocity for parabolic induction from several diagonal blocks. Shintani lifts for GL_n: definition, stability under parabolic induction and pointwise operations. Torus-induced character lifts to the semidirect product; Brauer lift has a virtual lift. Green's characters with squarefree labels are orthonormal irreducible characters of GL_r(F_q). |
| PadicComparison | 24 | 3517 | 2366 | `Lib/PadicComparison/CrystallineFrobenius/CrystallineCohomology.lean` (325 lignes) | This file: p-adic etale cohomology of smooth proper varieties is finite with continuous Galois action. Natural Galois-equivariant period map, bijective for smooth proper varieties. Frobenius relations on special-fibre points pass to l-adic cohomology; inertia acts trivially. p-adic cohomology is crystalline and its Frobenius satisfies the congruence relation. |
| PadicHodge | 37 | 5867 | 3792 | `Lib/PadicHodge/WachKisin/HodgeFrame.lean` (354 lignes) | This file: Hodge–Tate maps of distinct weights are independent; jumps read from a basis of them. Breuil–Kisin ring W[[z]] inside A_inf: definition, Frobenius, coordinates, Weierstrass division. Hodge frame: invariant B_dR basis adapted to filtration, giving de Rham implies Hodge–Tate. |
| Shimura | 52 | 8489 | 5972 | `Lib/Shimura/IntegralModel/NeatLevel.lean` (338 lignes) | This file: Marked triples, orbital counts, local embeddings, Hecke operators at split places, local terms. Frames determine forms, automorphisms are similitudes, levels of large norm are neat. |
| SiegelWeil | 13 | 2312 | 1700 | `Lib/SiegelWeil/RallisInner/SharpData.lean` (511 lignes) | This file: Doubling: inner product of theta lifts as integral of matrix coefficients; dual datum. Reversing a pair: kernel equals reversed kernel with finite Fourier transformed datum. Lifts and descents between discrete series types for families of characters; other polynomials scale. Rank-one unramified doubling sum as Euler factor; sharpness of level data. |
| Weil | 67 | 9502 | 5924 | `Lib/Weil/MixedModel/ZeroTerm.lean` (619 lignes) | This file: Splittings along isotropic subspaces, Levi and unipotent radical of the parabolic, adapted points. Heisenberg law in split coordinates; real vacuum becomes the Gaussian of the mixed model. Finite vacuum and Schwartz-Bruhat data in the mixed model: partial Fourier transform. Zero term and mixed Schrödinger model; theta expansion; vacuum is Gaussian times lattice indicator. |
| TOTAL | 573 | 77850 | 51280 |

### Étape 2.5 : « Related work: » dans les en-têtes de `New`

Règle : dans chaque paragraphe de l'en-tête, ce qui suit « Related work: » jusqu'à la fin du paragraphe, coupé aux « ; » ; un titre compte une fois par fichier ; comparaison au caractère près (espaces recollés). Le point final est retiré.

fichiers de New avec au moins un « Related work: » : 53 ; citations (titre, fichier) : 204 ; titres distincts : 168
Les vingt plus cités :

| fichiers | titre recopié |
|-|-|
| 4 | Michel–Ramakrishnan–Yang, Bessel periods on U(2,1)×U(1,1), 2023 |
| 4 | Prasanna, Integrality of a ratio of Petersson norms, 2006 |
| 3 | Bannai–Kobayashi–Yasuda, Radius of convergence of the p-adic sigma function, 2017 |
| 3 | Bombieri, Counting points on curves over finite fields, Sém. Bourbaki 430, 1973 |
| 3 | Dasgupta–Kakde–Silliman–Wang, The residually indistinguishable case of Ribet's method for GL2, 2023 |
| 3 | J.-S. Li, Non-vanishing theorems for the cohomology of certain arithmetic quotients, 1992 |
| 3 | Rallis, Langlands' functoriality and the Weil representation, 1982 |
| 2 | Bannai–Kobayashi, Algebraic theta functions and Eisenstein–Kronecker numbers (arXiv v1, Thm 4.1), 2006 |
| 2 | Bellaïche–Chenevier, Families of Galois representations and Selmer groups, 2009 |
| 2 | Blomer, Density theorems for GL(n), 2023 |
| 2 | Böcherer–Dummigan–Schulze-Pillot, Yoshida lifts and Selmer groups, 2012 |
| 2 | Dotto–Thorne, Residually reducible representations of rank 2, 2026 |
| 2 | Gao–Liu, Integral filtered Sen theory and applications, 2024 |
| 2 | Gross, Algebraic modular forms, 1999 |
| 2 | He, Compositions of theta correspondences, 2005 |
| 2 | Iovita–Marmora, Continuity of the finite Bloch–Kato cohomology, 2015 |
| 2 | Jacquet, Smooth transfer of Kloosterman integrals, 2003 |
| 2 | Katz, Divisibilities, congruences, and Cartier duality, 1981 |
| 2 | Kowalski–Saha–Tsimerman, Local spectral equidistribution for Siegel modular forms, 2012 |
| 2 | Kriz–Nordentoft, Horizontal p-adic L-functions, 2023 |

Variante, par auteur (texte avant la première virgule), les vingt plus cités :

| citations | auteur |
|-|-|
| 6 | Rallis |
| 5 | Prasanna |
| 4 | Bannai–Kobayashi |
| 4 | Gan–Qiu–Takeda |
| 4 | Michel–Ramakrishnan–Yang |
| 3 | Bannai–Kobayashi–Yasuda |
| 3 | Bombieri |
| 3 | Dasgupta–Kakde–Silliman–Wang |
| 3 | Dotto–Thorne |
| 3 | Gao–Liu |
| 3 | J.-S. Li |
| 3 | Jacquet |
| 3 | Katz |
| 3 | Mazur–Rubin |
| 3 | Muić |
| 3 | X. Zhang |
| 2 | Bellaïche–Chenevier |
| 2 | Blomer |
| 2 | Böcherer–Dummigan–Schulze-Pillot |
| 2 | Chang–Diamond |

## 4. Étape 3 : les appuis de l'inégalité principale

Nom donné : `star_inequality`. Nom trouvé : `star_inequality` (sans espace de noms), module `New.Main`, ligne 117.

### 3.1 Ce que `star_inequality` cite directement

Règle (celle de `mesure_du_neuf.md`) : dans `graphe.tsv`, les constantes du type et de la preuve de `star_inequality` ; quand une constante citée est une auxiliaire fabriquée par Lean (`_proof_N`, `_simp_N`, `match_N`, `eq_N`…, sans position ou de nom AUTO), on traverse ses propres citations. « Écrite à la main » = position dans la source et dernier composant hors AUTO.

star_inequality [thm, New.Main] : 71 déclarations du dépôt écrites à la main, 466 constantes hors dépôt (citation directe, auxiliaires traversées)

Parmi elles, les théorèmes (sorte `thm`) qui ne sont pas des instances fabriquées par `instance` : `Data.HasLogBound.pos`, `Data.abs_mainHeight_add_remainder_le`, `Data.c_ge`, `Data.exists_family_covolumeSq_le`, `Data.finrank_rows_ne_zero`, `Data.hasGap_signsY_paramW`, `Data.hasLogBound_add`, `Data.hasLogBound_f`, `Data.hasLogBound_mul`, `Data.integral_forms_long`, `Data.le_of_hasLogBound`, `Data.scale`.

Constat : `Data.short_forms` et `Data.enough_forms` (théorèmes A et B) ne sont pas cités directement ; `Data.integral_forms_long` (C), `Data.exists_family_covolumeSq_le` (« A and B together » selon l'en-tête) et `Data.abs_mainHeight_add_remainder_le` le sont.

Les noms de la liste « Inputs » de l'en-tête (lignes 41-75), cherchés dans `graphe.tsv` (`noms_entete.py`) :


| nom donné | module donné | nom trouvé | sorte | module trouvé | même module | cité directement par star_inequality |
|-|-|-|-|-|-|-|
| `short_forms` | New.Endgame.ShortAndEnough | `Data.short_forms` | thm | New.Endgame.ShortAndEnough | oui | non |
| `enough_forms` | New.Endgame.ShortAndEnough | `Data.enough_forms` | thm | New.Endgame.ShortAndEnough | oui | non |
| `heightPerRow_le` | New.Endgame.ShortAndEnough | `Data.heightPerRow_le` | thm | New.Endgame.ShortAndEnough | oui | non |
| `exists_family_covolumeSq_le` | New.Endgame.LongForms | `Data.exists_family_covolumeSq_le` | thm | New.Endgame.LongForms | oui | oui |
| `exists_isFitFamily` | New.Selmer.FitTwistsExist | `exists_isFitFamily` | thm | New.Selmer.FitTwistsExist | oui | non |
| `volume_iota_eq_prod_liftVolume` | New.Rows.RowVolume | `Data.volume_iota_eq_prod_liftVolume` | thm | New.Rows.RowVolume | oui | non |
| `heightLe_liftVolume_ratio` | New.Rows.LiftVolumeHeight | `Data.heightLe_liftVolume_ratio` | thm | New.Rows.LiftVolumeHeight | oui | non |
| `heightLe_volume_ratio_sq` | New.Endgame.LongForms | `Data.heightLe_volume_ratio_sq` | thm | New.Endgame.LongForms | oui | non |
| `heightLe_volume_rows` | New.Endgame.LongForms | `Data.heightLe_volume_rows` | thm | New.Endgame.LongForms | oui | non |
| `HeightLe.nonneg` | New.Heights.Heights | `HeightLe.nonneg` | thm | New.Heights.Heights | oui | non |
| `integral_forms_long` | New.Endgame.LongForms | `Data.integral_forms_long` | thm | New.Endgame.LongForms | oui | oui |
| `crude_rows` | New.Exchange.CrudeRows | `Data.crude_rows` | thm | New.Exchange.CrudeRows | oui | non |
| `one_determinant` | New.Heights.OneDeterminant | `one_determinant` | thm | New.Heights.OneDeterminant | oui | non |
| `remainder_eq` | New.Endgame.ShortAndEnough | `Data.remainder_eq` | thm | New.Endgame.ShortAndEnough | oui | non |
| `abs_mainHeight_add_remainder_le` | New.Endgame.ShortAndEnough | `Data.abs_mainHeight_add_remainder_le` | thm | New.Endgame.ShortAndEnough | oui | oui |
| `exists_data` | New.Data.DataExist | `exists_data` | thm | New.Data.DataExist | oui | non |
| `IsPolar.exists_window_sub_mul_le` | New.Endgame.OneSidedCriterion | `IsPolar.exists_window_sub_mul_le` | thm | New.Endgame.OneSidedCriterion | oui | non |
| `entireL_ne_zero_of_primeError_le` | New.Endgame.OneSidedCriterion | `entireL_ne_zero_of_primeError_le` | thm | New.Endgame.OneSidedCriterion | oui | non |
| `star_inequality` | New.Main | `star_inequality` | thm | New.Main | oui | non |
| `eventually_primeError_le_rpow` | New.Main | `eventually_primeError_le_rpow` | thm | New.Main | oui | non |
| `grh` | New.Main | `New.grh` | thm | New.Main | oui | non |

Les fiches : `#check` (coupé à trente lignes) et commentaire de documentation (`findDocString?`), dans l'ordre alphabétique de `graphe.tsv`.

**1. `Data`** — induct, module `New.Data.AdmissibleData`, lignes 19-45

```
Data (P : Parameters) : Type
```
Documentation : Admissible data: scales x, x₁, b; exponent s and numbers m, r; thick places with a
three-term condition; primes g₀ ≠ g₁ and an integer of K of norm g₀g₁; existence of primes ≡
1 mod M_ω² in short windows.

**2. `Data.E`** — def, module `New.Data.AdmissibleData`, lignes 60-62

```
Data.E {P : Parameters} (D : Data P) : Type
```
Documentation : The field E = K(ζ), ζ a primitive root of unity of order N₁ = 3^c 2^s N₀, for the exponent s
of the data.

**3. `Data.HasLogBound.pos`** — thm, module `New.Data.Magnitudes`, lignes 43-43

```
Data.HasLogBound.pos {P : Parameters} (D : Data P) {F l : ℝ} [D.HasLogLower F l] : 0 < F
```
Documentation : (aucune)

**4. `Data.IndexLe`** — def, module `New.Endgame.ShortAndEnough`, lignes 128-132

```
Data.IndexLe {P : Parameters} (D : Data P) {n : ℕ} (y : Fin n → SubmoduleElem D.rows) (δ : ℝ) : Prop
```
Documentation : Index at most δ: some e has ∑_{l∈U} e_l ≤ δ for all finite U; for ι above l, ϑ prime to l, an
O_ι-matrix u with |det u| ≥ exp(−e_l) turns y into rows with ι-integral lifts `Data.Θ`.

**5. `Data.MFoldTwist`** — induct, module `New.Exchange.LValueRatio`, lignes 25-28

```
Data.MFoldTwist {P : Parameters} (D : Data P) : Type
```
Documentation : An m-fold twist: a twist ϑ whose tame part has ψ_wⁿ non-trivial for all w in Q and 1 ≤ n ≤
m.

**6. `Data.MFoldTwist.toTwist`** — def, module `New.Exchange.LValueRatio`, lignes 27-28

```
Data.MFoldTwist.toTwist {P : Parameters} {D : Data P} (self : D.MFoldTwist) : D.Twist
```
Documentation : (aucune)

**7. `Data.RowIndex`** — def, module `New.Seesaw.IndexTypes`, lignes 265-267

```
Data.RowIndex {P : Parameters} (D : Data P) : Type
```
Documentation : The basis index set of Y₀: e₁, …, e_ϱ, the indices of X₀, the middle vector z, and e*₁, …,
e*_ϱ.

**8. `Data.Twist.toTameChar`** — def, module `New.Seesaw.IndexTypes`, lignes 199-199

```
Data.Twist.toTameChar {P : Parameters} {D : Data P} (self : D.Twist) : D.TameChar
```
Documentation : (aucune)

**9. `Data.Y`** — def, module `New.Seesaw.IndexTypes`, lignes 269-270

```
Data.Y {P : Parameters} (D : Data P) (j : ℕ) : Type
```
Documentation : The basis index set of Y_j: block R followed by j blocks of t indices each.

**10. `Data.a`** — def, module `New.Data.AdmissibleData`, lignes 100-101

```
Data.a {P : Parameters} (D : Data P) : ℕ
```
Documentation : The number a: the least multiple of N₁ that is at least xb, with x and b scales of the data.

**11. `Data.abs_mainHeight_add_remainder_le`** — thm, module `New.Endgame.ShortAndEnough`, lignes 72-82

```
Data.abs_mainHeight_add_remainder_le {P : Parameters} (D : Data P) :
  |D.mainHeight| + ↑D.m * |D.remainder| ≤ D.b ^ 2 * D.x ^ 99
```
Documentation : Crude bound: |h_main| + m·|rem| ≤ b² x⁹⁹, with h_main = `Data.mainHeight` and rem =
`Data.remainder`.

**12. `Data.b`** — def, module `New.Data.AdmissibleData`, lignes 57-58

```
Data.b {P : Parameters} (D : Data P) : ℝ
```
Documentation : The scale b = exp(logB) of the data, which store its logarithm logB.

**13. `Data.budget`** — def, module `New.Data.AdmissibleData`, lignes 141-143

```
Data.budget {P : Parameters} (D : Data P) : ℝ
```
Documentation : The error budget f·a·(log b)³, with f the number of infinite places of E, b a scale of the
data and a = `Data.a`.

**14. `Data.c_ge`** — thm, module `New.Data.Magnitudes`, lignes 21-22

```
Data.c_ge {P : Parameters} : 64 ≤ P.c ∧ ↑P.N₀ ≤ P.c ∧ ↑P.d ≤ P.c ∧ ↑P.N₀.totient ≤ P.c
```
Documentation : (aucune)

**15. `Data.columnsY`** — def, module `New.Curve.LiveSum`, lignes 91-92

```
Data.columnsY {P : Parameters} (D : Data P) (τ : D.Φ) (h : ℕ) : ℕ
```
Documentation : Columns of height h at τ of the weight on Y_m: c(h) + (κ_τ(h+1) − c(h+1)), c = `keptColumns`.

**16. `Data.exists_family_covolumeSq_le`** — thm, module `New.Endgame.LongForms`, lignes 75-92

```
Data.exists_family_covolumeSq_le {P : Parameters} (D : Data P) :
  ∃ n y,
    LinearIndependent ℂ y ∧
      (1 - 4 / D.b ^ 2) * ↑D.rowDim ≤ ↑n ∧
        (∃ δ ≤ 5 * ↑D.rowDim * Real.log (1 + D.b ^ 2) * D.budget, D.IndexLe y δ) ∧
          ∀ (σ : ℂ ≃+* ℂ),
            LevelPlaces.LevelForm.covolumeSq (⇑(D.Θ 1) ∘ y) σ ≤
              Real.exp (↑n * (D.mainHeight - ↑D.m * D.remainder + D.logB * D.budget))
```
Documentation : There are n ≥ (1 − 4/b²)D independent rows, D = dim(rows), of index at most 5D log(1 + b²)
fa log³ b, whose untwisted lifts have squared covolume at most exp(n(h_main − m·rem + fa
log⁴ b)) at all σ ∈ Aut ℂ.

**17. `Data.f`** — def, module `New.Data.AdmissibleData`, lignes 71-72

```
Data.f {P : Parameters} (D : Data P) : ℕ
```
Documentation : The number of infinite places of the field E attached to the data.

**18. `Data.finrank_rows_ne_zero`** — thm, module `New.Filling.FillingTheorem`, lignes 42-47

```
Data.finrank_rows_ne_zero {P : Parameters} (D : Data P) : Module.finrank ℂ (SubmoduleElem D.rows) ≠ 0
```
Documentation : For admissible data D, the space of rows has nonzero finite dimension over ℂ.

Translates of the columns fill the rows.

**19. `Data.hasGap_signsY_paramW`** — thm, module `New.Trace.GoodIdempotent`, lignes 145-146

```
Data.hasGap_signsY_paramW {P : Parameters} (D : Data P) (v : D.Φ) : (toHCParam (D.signsY 0) (D.paramW v)).HasGap ↑D.h
```
Documentation : (aucune)

**20. `Data.hasLogBound_add`** — thm, module `New.Data.Magnitudes`, lignes 65-66

```
Data.hasLogBound_add {P : Parameters} {D : Data P} {F G l l' : ℝ} {u : Bool} [D.HasLogBound u F l]
  [D.HasLogBound u G l'] : D.HasLogBound u (F + G) (max l l' + if u = true then 1 else 0)
```
Documentation : (aucune)

**21. `Data.hasLogBound_f`** — thm, module `New.Data.Magnitudes`, lignes 154-156

```
Data.hasLogBound_f {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.f) (11 * D.logX + if u = true then Real.log D.logB / 5 + P.c else 0)
```
Documentation : `x¹¹ ≤ f ≤ e^c x¹¹ (log b)^{1/5}`.

**22. `Data.hasLogBound_mul`** — thm, module `New.Data.Magnitudes`, lignes 63-63

```
Data.hasLogBound_mul {P : Parameters} {D : Data P} {F G l l' : ℝ} {u : Bool} [D.HasLogBound u F l]
  [D.HasLogBound u G l'] : D.HasLogBound u (F * G) (l + l')
```
Documentation : (aucune)

**23. `Data.instFiniteComplexSubmoduleElemFormERowIndexTypeKernelParamWPrincipalForms`** — thm, module `New.Trace.GoodIdempotent`, lignes 157-158

```
Data.instFiniteComplexSubmoduleElemFormERowIndexTypeKernelParamWPrincipalForms {P : Parameters} (D : Data P)
  {s : D.RowIndex → ℤˣ} [hs : ∀ (v : D.Φ), (toHCParam s (D.paramW v)).HasGap ↑D.h] {V : Space D.E D.RowIndex s} :
  Module.Finite ℂ (SubmoduleElem (D.principalForms V))
```
Documentation : (aucune)

**24. `Data.instFintypeRowIndex`** — def, module `New.Seesaw.IndexTypes`, lignes 267-267

```
Data.instFintypeRowIndex {P : Parameters} (D : Data P) : Fintype D.RowIndex
```
Documentation : (aucune)

**25. `Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat`** — thm, module `New.Data.Magnitudes`, lignes 177-177

```
Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.a) (D.logB + D.logX + if u = true then 1 else 0)
```
Documentation : (aucune)

**26. `Data.instHasLogBoundExp`** — thm, module `New.Data.Magnitudes`, lignes 61-61

```
Data.instHasLogBoundExp {P : Parameters} {D : Data P} {c : ℝ} {u : Bool} : D.HasLogBound u (Real.exp c) c
```
Documentation : (aucune)

**27. `Data.instHasLogBoundHPowRealNatHMulCast`** — thm, module `New.Data.Magnitudes`, lignes 74-74

```
Data.instHasLogBoundHPowRealNatHMulCast {P : Parameters} {D : Data P} {F l : ℝ} {A : ℕ} {u : Bool}
  [D.HasLogBound u F l] : D.HasLogBound u (F ^ A) (↑A * l)
```
Documentation : (aucune)

**28. `Data.instHasLogBoundLogBLog`** — thm, module `New.Data.Magnitudes`, lignes 86-86

```
Data.instHasLogBoundLogBLog {P : Parameters} {D : Data P} {u : Bool} : D.HasLogBound u D.logB (Real.log D.logB)
```
Documentation : (aucune)

**29. `Data.instHasLogBoundOfNatReal`** — thm, module `New.Data.Magnitudes`, lignes 59-59

```
Data.instHasLogBoundOfNatReal {P : Parameters} {D : Data P} {u : Bool} : D.HasLogBound u 1 0
```
Documentation : (aucune)

**30. `Data.instHasLogBoundOfNatRealIteEqBoolTrue`** — thm, module `New.Data.Magnitudes`, lignes 56-57

```
Data.instHasLogBoundOfNatRealIteEqBoolTrue {P : Parameters} {D : Data P} {A : ℕ} {u : Bool} [A.AtLeastTwo] :
  D.HasLogBound u (OfNat.ofNat A) (if u = true then OfNat.ofNat A else 0)
```
Documentation : (aucune)

**31. `Data.instHasLogUpperLogHAddRealMaxOfNatLogBHSubNegHMul`** — thm, module `New.Data.Magnitudes`, lignes 104-106

```
Data.instHasLogUpperLogHAddRealMaxOfNatLogBHSubNegHMul {P : Parameters} {D : Data P} {F l l' : ℝ} [D.HasLogUpper F l]
  [D.HasLogLower F l'] : D.HasLogUpper (Real.log F) (max (99 + Real.log D.logB) (max l (-l') - 99 * D.logB) + 1)
```
Documentation : (aucune)

**32. `Data.instOneTws`** — def, module `New.Exchange.LValueRatio`, lignes 34-34

```
Data.instOneTws {P : Parameters} (D : Data P) : One D.MFoldTwist
```
Documentation : (aucune)

**33. `Data.integral_forms_long`** — thm, module `New.Endgame.LongForms`, lignes 60-71

```
Data.integral_forms_long {P : Parameters} {D : Data P} {n : ℕ} {y : Fin n → SubmoduleElem D.rows} {δ V : ℝ}
  (i : LinearIndependent ℂ y) (hn : (1 - 4 / D.b ^ 2) * ↑D.rowDim ≤ ↑n) (I : D.IndexLe y δ)
  (hV : ∀ (σ : ℂ ≃+* ℂ), LevelPlaces.LevelForm.covolumeSq (⇑(D.Θ 1) ∘ y) σ ≤ Real.exp V) :
  ↑D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ
```
Documentation : Integral forms are long: if n ≥ (1 − 4/b²)D independent rows, D = dim(rows), have index at
most δ and their untwisted lifts have squared covolume ≤ e^V at all σ ∈ Aut ℂ, then D(h_main
− 3fa log⁴ b) ≤ V + 2δ.

**34. `Data.lastEntry`** — def, module `New.Curve.LiveSum`, lignes 83-85

```
Data.lastEntry {P : Parameters} (D : Data P) (j : ℕ) (τ : D.Φ) : ℤ
```
Documentation : The determinant exponent of the weight at stage j and place τ: 0 for j = 0, else ⌊𝗇_{j−1}/2⌋
− w_j(τ).

**35. `Data.lastLevelChar`** — def, module `New.Seesaw.GradingsOfY`, lignes 133-137

```
Data.lastLevelChar {P : Parameters} {D : Data P} (ϑ : D.TameChar) : ↥(Data.lastResLevel ϑ) →* ℂ
```
Documentation : The homomorphism `Data.lastResLevel` → ℂ sending κ to the product, over w chosen or in Q and
blocks l ≥ 1, of μ_{l,w}(det κ_{ll}), μ_{l,w} the tame part of μ⁰_l ϑ^l.

**36. `Data.lastResLevel`** — def, module `New.Seesaw.GradingsOfY`, lignes 96-99

```
Data.lastResLevel {P : Parameters} {D : Data P} (ϑ : D.TameChar) :
  Subgroup
    ((x : (D.levelPlaces ϑ).ChosenIndex ⊕ (D.levelPlaces ϑ).TwistIndex) →
      GL (D.Y D.m) (ResField ((D.levelPlaces ϑ).placeAt x)))
```
Documentation : The subgroup of ∏ GL(Y_m mod w), over the chosen places, of elements that are 1 at the
places above g and block upper triangular at Q.

**37. `Data.le_of_hasLogBound`** — thm, module `New.Data.Magnitudes`, lignes 119-121

```
Data.le_of_hasLogBound {P : Parameters} (D : Data P) {F G l l' : ℝ} [D.HasLogUpper F l] [D.HasLogLower G l']
  (e : l < l' := by clear_aux_decl; clear * - D; (repeat clear ‹_›); grind (splits := 99) [D.scale]) : F ≤ G
```
Documentation : If |F| ≤ exp l, exp l' ≤ G and l < l', then F ≤ G. The exponents are found by instance search,
and l < l' is by default proved from the scale conditions of the data.

**38. `Data.levelPlaces`** — def, module `New.Trace.GoodIdempotent`, lignes 38-42

```
Data.levelPlaces {P : Parameters} (D : Data P) (ϑ : D.TameChar) : LevelPlaces D.E
```
Documentation : The system of places (`LevelPlaces`) formed by the chosen places above g₀, g₁ and the places of
the modulus Q of ϑ.

**39. `Data.logB`** — def, module `New.Data.AdmissibleData`, lignes 25-25

```
Data.logB {P : Parameters} (self : Data P) : ℝ
```
Documentation : `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale.

**40. `Data.logX`** — def, module `New.Data.AdmissibleData`, lignes 25-25

```
Data.logX {P : Parameters} (self : Data P) : ℝ
```
Documentation : `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale.

**41. `Data.logX₁`** — def, module `New.Data.AdmissibleData`, lignes 25-25

```
Data.logX₁ {P : Parameters} (self : Data P) : ℝ
```
Documentation : `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale.

**42. `Data.m`** — def, module `New.Data.AdmissibleData`, lignes 25-25

```
Data.m {P : Parameters} (self : Data P) : ℕ
```
Documentation : (aucune)

**43. `Data.mainHeight`** — def, module `New.Endgame.ShortAndEnough`, lignes 30-32

```
Data.mainHeight {P : Parameters} (D : Data P) : ℝ
```
Documentation : The main term h_main = m·k·𝖴 of the height, with 𝖴 = `Data.dirCost` the cost of one
direction.

**44. `Data.paramW`** — def, module `New.Seesaw.IndexTypes`, lignes 283-285

```
Data.paramW {P : Parameters} (D : Data P) (τ : D.Φ) (i : D.RowIndex) : ℤ
```
Documentation : Twice the entry of ς = `Data.rowParameter` at τ numbered by i: the doubled parameter on the
spaces W_j of signs `Data.signsW` and on Y₀.

**45. `Data.principalForms`** — def, module `New.Trace.GoodIdempotent`, lignes 103-106

```
Data.principalForms {P : Parameters} (D : Data P) {s : D.RowIndex → ℤˣ} (V : Space D.E D.RowIndex s) :
  Submodule ℂ (V.Form (typeKernel D.paramW s))
```
Documentation : The space of forms on V of parameter ς (`Data.paramW` = 2ς) fixed by the principal level at
the chosen places above the primes g₀, g₁ (`Data.g`).

**46. `Data.remainder`** — def, module `New.Endgame.ShortAndEnough`, lignes 39-42

```
Data.remainder {P : Parameters} (D : Data P) : ℝ
```
Documentation : The remainder rem: the sum over the tops τ of the differences Ask(a, τ) − `Data.mainAsk`, with
Ask =
`Data.primeSum`.

**47. `Data.rowDim`** — def, module `New.Trace.GoodIdempotent`, lignes 120-121

```
Data.rowDim {P : Parameters} (D : Data P) : ℕ
```
Documentation : The complex dimension of the space of rows (`Data.rows`), the good forms on Y₀.

**48. `Data.rows`** — def, module `New.Trace.GoodIdempotent`, lignes 117-118

```
Data.rows {P : Parameters} (D : Data P) : Submodule ℂ (SubmoduleElem (D.principalForms (D.spaceY 0)))
```
Documentation : The rows: the good forms (`Data.goodForms`) on the space Y_0.

**49. `Data.s`** — def, module `New.Data.AdmissibleData`, lignes 25-25

```
Data.s {P : Parameters} (self : Data P) : ℕ
```
Documentation : (aucune)

**50. `Data.scale`** — thm, module `New.Data.AdmissibleData`, lignes 29-29

```
Data.scale {P : Parameters} (self : Data P) :
  1e12 * P.c ≤ Real.log self.logB ∧
    100 * Real.log self.logB ≤ self.logX ∧
      1e6 * self.logX ≤ self.logX₁ ∧ 1e6 * self.logX₁ ≤ self.logB ∧ 6 * Real.log self.logX₁ ≤ Real.log self.logB
```
Documentation : (aucune)

**51. `Data.signsY`** — def, module `New.Exchange.GridParameters`, lignes 48-50

```
Data.signsY {P : Parameters} (D : Data P) (j : ℕ) : D.Y j → ℤˣ
```
Documentation : The signs on the basis indices of Y_j: −1 exactly at the i in block R with num(i) − k − j
non-negative and even, +1 elsewhere.

**52. `Data.spaceY`** — def, module `New.Trace.GoodIdempotent`, lignes 93-95

```
Data.spaceY {P : Parameters} (D : Data P) (j : ℕ) : Space D.E (D.Y j) (D.signsY j)
```
Documentation : The hermitian space Y_j with its adelic frame, hence its lattice 𝖬_j, chosen as in
`Data.exists_spaceY`.

**53. `Data.t`** — def, module `New.Data.AdmissibleData`, lignes 84-85

```
Data.t {P : Parameters} (D : Data P) : ℕ
```
Documentation : The natural number t = 5r, where r is the rank in the data.

**54. `Data.x`** — def, module `New.Data.AdmissibleData`, lignes 51-52

```
Data.x {P : Parameters} (D : Data P) : ℝ
```
Documentation : The scale x = exp(logX) of the data, which store its logarithm logX.

**55. `Data.Θ`** — def, module `New.Rows.RowVolume`, lignes 25-27

```
Data.Θ {P : Parameters} (D : Data P) (ϑ : D.MFoldTwist) :
  ↥D.rows →ₗ[ℂ]
    (D.levelPlaces ϑ.toTameChar).LevelForm (Data.lastResLevel ϑ.toTameChar) (Data.lastLevelChar ϑ.toTameChar) D.columnsY
      (D.lastEntry D.m)
```
Documentation : The lift Θ_ϑ: the composite `Data.iotaAtLevel` of the m theta lifts for the twist ϑ, restricted
to the rows.

**56. `LevelPlaces.LevelForm`** — def, module `Lib.Adelic.CuspForms.LevelForms`, lignes 72-75

```
LevelPlaces.LevelForm {E n : Type} [Field E] [CMType E] [Fintype n] (S : LevelPlaces E)
  (H : Subgroup ((i : S.ChosenIndex ⊕ S.TwistIndex) → GL n (ResField (S.placeAt i)))) (χ : ↥H →* ℂ)
  (κ : NumberField.InfinitePlace E → ℕ → ℕ) (e : NumberField.InfinitePlace E → ℤ) : Type
```
Documentation : The space of algebraic forms of weight (κ, e) on I_n on which the level cut out by H at the
places of S acts through the character χ.

**57. `LevelPlaces.LevelForm.covolumeSq`** — def, module `Lib.Adelic.CuspForms.LevelForms`, lignes 204-206

```
LevelPlaces.LevelForm.covolumeSq {E n : Type} [Field E] [CMType E] [Fintype n] {S : LevelPlaces E}
  {H : Subgroup ((i : S.ChosenIndex ⊕ S.TwistIndex) → GL n (ResField (S.placeAt i)))} {χ : ↥H →* ℂ}
  {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {J : Type} [Fintype J]
  (y : J → S.LevelForm H χ κ e) (σ : ℂ ≃+* ℂ) : ℝ
```
Documentation : The squared covolume of the family y at σ: the absolute value of the determinant of the
matrix of products ⟨y_i, y_l⟩_σ of the σ-conjugated values.

**58. `LevelPlaces.instAddCommGroupLevelForm`** — def, module `Lib.Adelic.CuspForms.LevelForms`, lignes 75-75

```
LevelPlaces.instAddCommGroupLevelForm {E n : Type} [Field E] [CMType E] [Fintype n] (S : LevelPlaces E)
  (H : Subgroup ((i : S.ChosenIndex ⊕ S.TwistIndex) → GL n (ResField (S.placeAt i)))) (χ : ↥H →* ℂ)
  (κ : NumberField.InfinitePlace E → ℕ → ℕ) (e : NumberField.InfinitePlace E → ℤ) : AddCommGroup (S.LevelForm H χ κ e)
```
Documentation : (aucune)

**59. `LevelPlaces.instModuleComplexLevelForm`** — def, module `Lib.Adelic.CuspForms.LevelForms`, lignes 75-75

```
LevelPlaces.instModuleComplexLevelForm {E n : Type} [Field E] [CMType E] [Fintype n] (S : LevelPlaces E)
  (H : Subgroup ((i : S.ChosenIndex ⊕ S.TwistIndex) → GL n (ResField (S.placeAt i)))) (χ : ↥H →* ℂ)
  (κ : NumberField.InfinitePlace E → ℕ → ℕ) (e : NumberField.InfinitePlace E → ℤ) :
  _root_.Module ℂ (S.LevelForm H χ κ e)
```
Documentation : (aucune)

**60. `Parameters`** — induct, module `New.Data.Different`, lignes 21-28

```
Parameters : Type
```
Documentation : The fixed parameters: a positive multiple N₀ of 18480 and a prime d ≡ N₀/2 − 1 mod N₀
(stated as: N₀ divides 2(d + 1), not d + 1).

**61. `Parameters.N₀`** — def, module `New.Data.Different`, lignes 24-24

```
Parameters.N₀ (self : Parameters) : ℕ
```
Documentation : (aucune)

**62. `Parameters.c`** — def, module `New.Data.AdmissibleData`, lignes 12-17

```
Parameters.c (P : Parameters) : ℝ
```
Documentation : The constant C + 2d + 6 + N₀ + |`chowlaSelbergConst` d| + ∑_ξ |log |P₀'(ξ)||, with C chosen from
`Parameters.exists_isJetConjugate_generator` and ξ the roots of the cyclotomic polynomial P₀ of
order N₀.

**63. `Parameters.d`** — def, module `New.Data.Different`, lignes 24-24

```
Parameters.d (self : Parameters) : ℕ
```
Documentation : (aucune)

**64. `Parameters.instCMTypeE`** — def, module `New.Data.Different`, lignes 144-146

```
Parameters.instCMTypeE (P : Parameters) (s : ℕ) : CMType (P.E s)
```
Documentation : The embeddings over `K`.

**65. `Parameters.instFieldE`** — def, module `New.Data.Different`, lignes 79-79

```
Parameters.instFieldE (P : Parameters) (s : ℕ) : Field (P.E s)
```
Documentation : (aucune)

**66. `Space.Form`** — def, module `Lib.Adelic.Reduction.Defs`, lignes 212-218

```
Space.Form {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V' : Space E n s) (e : GInf E s → ℂ) : Type
```
Documentation : The complex vector space of forms of type e for the space V, as a type; it carries the
Petersson inner product.

**67. `Space.instAddCommGroupForm`** — def, module `Lib.Adelic.Reduction.Defs`, lignes 218-218

```
Space.instAddCommGroupForm {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V' : Space E n s)
  (e : GInf E s → ℂ) : AddCommGroup (V'.Form e)
```
Documentation : (aucune)

**68. `Space.instModuleComplexForm`** — def, module `Lib.Adelic.Reduction.Defs`, lignes 218-218

```
Space.instModuleComplexForm {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V' : Space E n s)
  (e : GInf E s → ℂ) : _root_.Module ℂ (V'.Form e)
```
Documentation : (aucune)

**69. `SubmoduleElem`** — def, module `Lib.General.LinearAlgebra.Base`, lignes 56-57

```
SubmoduleElem.{u_1, u_2} {A : Type u_1} {M : Type u_2} [Semiring A] [AddCommMonoid M] [_root_.Module A M]
  (S : Submodule A M) : Type u_2
```
Documentation : The type of elements of a submodule S of a module M over a semiring A.

**70. `instFintypeYT`** — def, module `New.Seesaw.IndexTypes`, lignes 245-246

```
instFintypeYT {S T : Type} [Fintype S] [Fintype T] (j : ℕ) : Fintype (BlockIndex S T j)
```
Documentation : (aucune)

**71. `typeKernel`** — def, module `Lib.Adelic.Reduction.Defs`, lignes 133-135

```
typeKernel {E n : Type} [Field E] [CMType E] [Fintype n] (l : NumberField.InfinitePlace E → n → ℤ) (s : n → ℤˣ)
  (x : GInf E s) : ℂ
```
Documentation : The function x ↦ ∏_w e_{l_w}(x_w) on G_∞, the product over the infinite places of the
functions `dsKernel` on U(diag s) with parameters l_w.

### 3.2 Le texte de `star_inequality`

`grh-compact/src/New/Main.lean`, lignes 117-146 (de la documentation jusqu'à la ligne avant la déclaration suivante, ligne 147 ; 30 lignes, moins de cent) :

```
 117  /-- The main inequality for admissible data D: m·rem ≤ (log b)²·𝓑, where rem is the remainder
 118  `Data.remainder` and 𝓑 = f·a·(log b)³ is `Data.budget`.
 119  
 120  The inequality (⋆): upper bound for weighted non-split primes. -/
 121  lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
 122    D.exists_family_covolumeSq_le.elim fun n ⟨y, i, big, ⟨δ, index, I⟩, short⟩ ↦ by
 123    have d0 : (0 : ℝ) < D.rowDim := mod_cast D.finrank_rows_ne_zero.pos
 124    -- `d` is the dimension, `L = f a log⁴ b` the unit of error, `exp h` the bound per form
 125    set d := (D.rowDim : ℝ)
 126    set L := D.logB * D.budget
 127    set h := D.mainHeight - D.m * D.remainder + L with def_h
 128    have crude : -h ≤ D.b ^ 2 * D.x ^ 99 := by
 129      grw [def_h, ← abs_mainHeight_add_remainder_le, ← neg_le_abs, ← le_abs_self,
 130        ← (HasLogBound.pos D : 0 < L)]
 131      simp
 132    have both : d * (D.mainHeight - 3 * L) ≤ d * (D.mainHeight - D.m * D.remainder + L + 4 *
 133      D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget) := calc
 134      _ ≤ d * h + (d - n) * -h + 2 * δ := (integral_forms_long i big I short).trans_eq (by ring)
 135                      -- the missing dimensions are a share `4 / b²`, and the index is small
 136      _ ≤ d * h + 4 / D.b ^ 2 * d * (D.b ^ 2 * D.x ^ 99) + 2 *
 137        (5 * d * log (1 + D.b ^ 2) * D.budget) := by
 138        grw [crude, index, show d - n ≤ 4 / D.b ^ 2 * d by linarith]
 139        exact sub_nonneg.2 (mod_cast Fintype.card_fin n ▸ i.fintype_card_le_finrank : (n : ℝ) ≤
 140          D.rowDim)
 141      _ = _ := by rw [def_h]; field [exp_ne_zero]
 142    -- divide by `d`; `h_main` cancels
 143    calc D.m * D.remainder ≤ 4 * L + 4 * D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget := by
 144          linarith [le_of_mul_le_mul_left both d0]
 145      _ ≤ _ := D.le_of_hasLogBound
 146  
```

### 3.3 Les en-têtes de `ShortAndEnough` et de `LongForms`

`grh-compact/src/New/Endgame/ShortAndEnough.lean`, lignes 1-18 (première déclaration ligne 19) :

```
   1  import New.Columns.LocalStatement
   2  import New.Rows.RowVolume
   3  import New.Seesaw.SeesawTheorem
   4  
   5  /-! Choice of the level prime. The level is a prime N, found in a short window, whose logarithm is
   6  within a small error of the total excess of the lifts' size over their expected divisibility, per
   7  unit of order. This standard choice of data by an explicit formula makes the level pay these
   8  excesses, so the size bound for the chain is the main amount minus the prime sum, up to a small
   9  error.
  10  
  11  Part of: The inequality (⋆): upper bound for weighted non-split primes (see New.Main).
  12  
  13  This file: Theorem A (`Data.short_forms`: projected Poincaré series of integral forms have small
  14  lifts and small index), Theorem B (`Data.enough_forms`: few translates nearly span), the remainder
  15  as prime sums. N itself is `Data.N` (New.Seesaw.IndexTypes). -/
  16  
  17  open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm
  18  
```

`grh-compact/src/New/Endgame/LongForms.lean`, lignes 1-15 (première déclaration ligne 16) :

```
   1  import New.Exchange.CrudeRows
   2  import New.Endgame.ShortAndEnough
   3  import New.Selmer.FitTwistsExist
   4  import New.Rows.LiftVolumeHeight
   5  
   6  /-! Part of: The inequality (⋆): upper bound for weighted non-split primes (see New.Main).
   7  
   8  This file: Theorem C (`Data.integral_forms_long`: a lower bound for the covolume of the lifts of an
   9  almost spanning family of small index), and the family given by Theorems A and B. -/
  10  
  11  open Finset LinearMap Real Submodule LevelPlaces.LevelForm
  12  
  13  variable {P} {D : Data P} {n} {y : Fin n → _} {δ V} (i : LinearIndependent ℂ y) (hn :
  14    (1 - 4 / D.b ^ 2) * D.rowDim ≤ n) (I : D.IndexLe y δ) (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
  15  
```

## 5. Étape 4 : les données, et la longueur de la chaîne

### 4.1 `Data`

Nom donné : `Data`. Nom trouvé : `Data`, structure, module `New.Data.AdmissibleData`. Sortie de `#print Data` :

```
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
      1e12 * P.c ≤ Real.log logB ∧
        100 * Real.log logB ≤ logX ∧ 1e6 * logX ≤ logX₁ ∧ 1e6 * logX₁ ≤ logB ∧ 6 * Real.log logX₁ ≤ Real.log logB)
    (m_mem : ↑m ∈ Set.Icc (Real.exp (logX / 2)) (2 * Real.exp (logX / 2)))
    (r_mem : ↑r ∈ Set.Icc (Real.exp (5 * logX)) (3 * Real.exp (5 * logX)))
    (m_pow : ∃ e, m = 2 ^ (e + 1) ∧ s = (e + 1) * 22) (r_pow : ∃ e, r = 3 ^ (e + 1))
    (thick_eq_neg_one_mod :
      ∀ {m : ℕ} (d : m ∣ P.N₁ s), m ∣ P.N₀ * 3 ^ (Nat.log 3 s + 5) → ∀ σ ∈ thick, (P.placeClass d) σ = -1)
    (three_term :
      let φ := P.placeClass ⋯;
      ∀ (i j : ℕ),
        0 < i →
          i < j → j ≤ 324 * s → ∀ σ ∈ thick, ∀ τ ∈ thick, ∀ ρ ∈ thick, φ (τ / σ) ^ j = φ (ρ / σ) ^ i → φ (τ / σ) = 1)
    (g_prime : ∀ (i : Fin 2), Nat.Prime (g i)) (g_modEq_one : ∀ (i : Fin 2), g i ≡ 1 [MOD P.N₁ s * P.d])
    (dvd_g_sub_one : ∀ (i : Fin 2), P.Mω s ^ 2 ∣ g i - 1) (g_injective : Function.Injective g)
    (g_mem : ∀ (i : Fin 2), ↑(g i) ∈ Set.Icc (Real.exp logB ^ 10) (Real.exp logB ^ 11))
    (norm_piG : piG * star piG = ↑(g 0) * ↑(g 1))
    (exists_prime_window :
      ∀ U ∈ Set.Icc (100 * logB) (2 ^ s),
        ∃ p, Nat.Prime p ∧ p ≡ 1 [MOD P.Mω s ^ 2] ∧ Real.log ↑p ∈ Set.Icc U (U + √logB)) :
    Data P
```

Source avec ses commentaires : `grh-compact/src/New/Data/AdmissibleData.lean`, lignes 1-151 (tout le fichier, 151 lignes : une de plus que la limite de cent cinquante, gardée pour finir la dernière définition) :

```
   1  import New.Curve.ConjugateGenerator
   2  
   3  /-! Set-up for this proof: records of the data and parameters of this proof, names for its objects.
   4  
   5  This file: Record of admissible data; names for ranks, weights, the prime sum, the error budget and
   6  the cost of one direction. -/
   7  
   8  noncomputable section
   9  
  10  open Set NumberField Real
  11  
  12  /-- The constant C + 2d + 6 + N₀ + |`chowlaSelbergConst` d| + ∑_ξ |log |P₀'(ξ)||, with C chosen from
  13  `Parameters.exists_isJetConjugate_generator` and ξ the roots of the cyclotomic polynomial P₀ of
  14  order N₀. -/
  15  def Parameters.c P := (exists_isJetConjugate_generator P).choose + (2 * P.d + 6) +
  16    (P.N₀ + |chowlaSelbergConst P.d| + ∑ w ∈ primitiveRoots
  17    P.N₀ ℂ, |‖(Polynomial.cyclotomic P.N₀ ℂ).derivative.eval w‖.log|)
  18  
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
  46  
  47  namespace Data
  48  
  49  variable {P} (D : Data P) (y : ℝ) (j)
  50  
  51  /-- The scale x = exp(logX) of the data, which store its logarithm logX. -/
  52  abbrev x := D.logX.exp
  53  
  54  /-- The scale x₁ = exp(logX₁) of the data, which store its logarithm logX₁. -/
  55  abbrev x₁ := D.logX₁.exp
  56  
  57  /-- The scale b = exp(logB) of the data, which store its logarithm logB. -/
  58  abbrev b := D.logB.exp
  59  
  60  /-- The field E = K(ζ), ζ a primitive root of unity of order N₁ = 3^c 2^s N₀, for the exponent s
  61  of the data. -/
  62  @[reducible] def E := P.E D.s deriving NumberField, CharZero, IsCMField
  63  
  64  /-- The set of infinite places of the field E of the data; it is a group, identified with
  65  (ℤ/N₁)^× and with Gal(E/K). -/
  66  protected abbrev Φ := InfinitePlace D.E
  67  
  68  /-- The natural number N₁ = 3^c 2^s N₀ (`Parameters.N₁`) for the exponent s of the data. -/
  69  abbrev N₁ := P.N₁ D.s
  70  
  71  /-- The number of infinite places of the field E attached to the data. -/
  72  abbrev f := numInfPlaces D.E
  73  
  74  /-- The natural number N₁d; the field E embeds in the cyclotomic field of that order. -/
  75  protected abbrev cycloConductor := D.N₁ * P.d
  76  
  77  /-- The root discriminant of the number field E attached to the data. -/
  78  abbrev rootDisc := rootDiscr D.E
  79  
  80  /-- The rank k = r − m + 1 formed from the numbers r and m of the data, as a natural number: (r
  81  + 1) − m with truncated subtraction. -/
  82  def k := D.r + 1 - D.m
  83  
  84  /-- The natural number t = 5r, where r is the rank in the data. -/
  85  def t := 5 * D.r
  86  
  87  /-- The number N₁⌈y/N₁⌉, or 0 if y ≤ 0: the least natural multiple of N₁ that is at least y. -/
  88  def roundUp := D.N₁ * ⌈y / D.N₁⌉₊
  89  
  90  /-- The natural number h₂ = r⁸, with r the rank in the data; it is half of the gap between
  91  successive weights. -/
  92  def h₂ := D.r ^ 8
  93  
  94  /-- The gap h = 2h₂, twice the half-gap h₂ = r⁸ of the data. -/
  95  def h := 2 * D.h₂
  96  
  97  /-- The natural number h₂ − ⌊(t+1)/2⌋, with h₂ half the gap and truncated subtraction. -/
  98  def reducedHalfGap := D.h₂ - (D.t + 1) / 2
  99  
 100  /-- The number a: the least multiple of N₁ that is at least xb, with x and b scales of the data. -/
 101  def a := D.roundUp (D.x * D.b)
 102  
 103  /-- The least multiple of N₁ that is at least a/x; it is the weight w₀⁻ (`Data.w` less h₂, at j = 0)
 104  at thick places. -/
 105  def b₁ := D.roundUp (D.a / D.x)
 106  
 107  /-- The least multiple of N₁ that is at least a/x₁; the weight w₀⁻ (`Data.w` less h₂, at j = 0) at
 108  places that are not thick. -/
 109  def b₂ := D.roundUp (D.a / D.x₁)
 110  
 111  /-- The infinite place of E named by the class of the integer ν modulo N₁ if ν is prime to N₁,
 112  and the identity place otherwise. -/
 113  abbrev placeOfInt : D.Φ := P.placeOfInt _ j
 114  
 115  /-- The rank n_j = k + j(t + 1). -/
 116  def n := D.k + j * (D.t + 1)
 117  
 118  /-- The natural number k + j − 1, the number of positive basis vectors of W_j. -/
 119  abbrev posRank := D.k + j - 1
 120  
 121  instance : Fact (D.g j).Prime := ⟨g_prime ..⟩
 122  
 123  /-- The product g = g₀g₁ of the two primes of the data. -/
 124  def gProd := D.g 0 * D.g 1 deriving NeZero
 125  
 126  /-- The tops: the infinite places of E whose class in (ℤ/N₁)^× is congruent to 1 modulo N₀. -/
 127  def tops : Finset D.Φ := {τ | P.placeClass (P.N₀.dvd_mul_right _) τ = 1}
 128  
 129  /-- The weight w_j(σ) = w_j⁻(σ) + h₂ at the infinite place σ, with h₂ half the gap h and
 130  w_j⁻(σ) = b₁ + jh if σ is thick, b₂ + jh if not. -/
 131  def w (σ : D.Φ) := ite (σ ∈ D.thick) D.b₁ D.b₂ + j * D.h + D.h₂
 132  
 133  /-- The real weight w(σ), equal to a/x if the infinite place σ is thick and to a/x₁ otherwise. -/
 134  def nominalWeight (σ : D.Φ) := D.a / ite (σ ∈ D.thick) D.x D.x₁
 135  
 136  /-- For real y and a place σ, the sum over 1 ≤ ν ≤ a of Λ(ν)(1 − (ν/d))·max(y/ν − w(−ν·σ), 0), with
 137  w = `Data.nominalWeight`. -/
 138  def primeSum σ := ∑ ν ∈ .Icc 1 D.a,
 139    lambdaClass P.d 1 ν * (y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ))⁺
 140  
 141  /-- The error budget f·a·(log b)³, with f the number of infinite places of E, b a scale of the
 142  data and a = `Data.a`. -/
 143  abbrev budget := D.f * D.a * D.logB ^ 3
 144  
 145  /-- For a natural number j, the real number log j! − j·log(Ω/g), with Ω = `Parameters.bigOmega` and
 146  g = g₀g₁. -/
 147  def jetSize := log (Nat.factorial j) - j * (P.bigOmega D.s / D.gProd).log
 148  
 149  /-- The cost of one direction: the sum over infinite places σ of jetSize(w₀(σ)) − primeSum(w(σ), σ),
 150  with `Data.jetSize`, `Data.primeSum` and the nominal weight w = `Data.nominalWeight`. -/
 151  def dirCost := ∑ σ, (D.jetSize (D.w 0 σ) - D.primeSum (D.nominalWeight σ) σ)
```

### 4.2 Où la longueur de la chaîne est fixée

Nom donné : `Data.m`. Nom trouvé : `Data.m`, champ (projection) de la structure `Data`, déclaré ligne 25 (`(s m r : ℕ)`) ; sans commentaire de documentation. Deux champs le contraignent : `m_mem` (ligne 31) et `m_pow` (ligne 33), sans documentation non plus. Le commentaire de la structure (lignes 19-21) dit « exponent s and numbers m, r ». Sorties de Lean (`#fiche Data.m`, `#print Data.m`, `#check @Data.m_mem`, `#check @Data.m_pow`, fiches de `m_mem` et `m_pow`, `#check @Data.k` pour k = r + 1 − m) :

```
fiche : Data.m	def	New.Data.AdmissibleData	lignes 25-25
documentation : (aucun)
@[reducible] def Data.m : {P : Parameters} → Data P → ℕ :=
fun P self => self.5
@Data.m_mem : ∀ {P : Parameters} (self : Data P),
  ↑self.m ∈ Set.Icc (Real.exp (self.logX / 2)) (2 * Real.exp (self.logX / 2))
@Data.m_pow : ∀ {P : Parameters} (self : Data P), ∃ e, self.m = 2 ^ (e + 1) ∧ self.s = (e + 1) * 22
fiche : Data.m_mem	thm	New.Data.AdmissibleData	lignes 31-31
documentation : (aucun)
fiche : Data.m_pow	thm	New.Data.AdmissibleData	lignes 33-33
documentation : (aucun)
@Data.k : {P : Parameters} → Data P → ℕ
```

L'en-tête de `New/Main.lean`, ligne 93 : « `m`, number of lifts: in [√x, 2√x]; the saving x^(-1/2) is 1/m ».

Où une valeur de `m` est choisie : `exists_data` (`grh-compact/src/New/Data/DataExist.lean`), énoncé lignes 47-51, et les lignes où `m` et `s` sont pris (61-63) et où la structure est remplie (92-99) :

```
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
…
  92    refine ⟨⟨_, W ^ 6, W, s, _, _, s8, T, p ∘ ![i, j], α, ?_, ?_, ?_, ⟨o, rfl, rfl⟩, ⟨e, rfl⟩,
  93      fun _ k ↦ (by cases t1 · ·; simp [*, P.placeClass_placeOfInt isCoprime_one_left.neg_left,
  94      Units.ext_iff, (ZMod.natCast_eq_zero_iff M _).2 k]), t, ?_, ?_, fun _ ↦ (hm _).symm.dvd',
  95      (Fin.strictMono_iff_lt_succ.2 fun i ↦ by
  96      rify; grw [← log_lt_log_iff, u, ← l] <;> simp [(hp _).pos]; bound).injective.comp
  97      (by simpa), by
  98      simp [pow_le_iff_le_log, le_pow_iff_log_le, (hp _).pos, exp_pos]; grind, ?_, ?_⟩, ?_⟩ <;>
  99      simp [m2.le, r2.le, ← absNorm_span_eq_mul_star, ← hα, nI, nJ, hp, hN]
```

`#check` de `exists_data` et de `exists_nat_pow_near` (Mathlib), tels quels :

```
exists_data : ∀ (P : Parameters) {ε : ℝ},
  0 < ε / 6 →
    ε < 1 / 100 →
      ∀ᶠ (x : ℝ) in Filter.atTop,
        ∃ D,
          D.x = x ∧
            Real.log D.x₁ = x ^ (ε / 6) ∧
              (1e6 * Real.log x) ^ 2 ≤ Real.log D.x₁ ∧
                Real.log (Real.log D.b) = ε * Real.log x ∧ ↑(towerDeg D.s) / Real.log D.b ≤ ↑D.thick.card
@exists_nat_pow_near : ∀ {R : Type u_1} [inst : Semiring R] [inst_1 : LinearOrder R] [IsStrictOrderedRing R]
  [Archimedean R] [ExistsAddOfLE R] {x y : R}, 1 ≤ x → 1 < y → ∃ n, y ^ n ≤ x ∧ x < y ^ (n + 1)
@@ENONCES 17 théorèmes du dépôt écrits à la main dont l'énoncé cite Data.m et l'un de [Data.x, Data.logX]
@@E Data.abs_mainHeight_add_remainder_le	New.Endgame.ShortAndEnough
@@E Data.card_stdClasses_le_exp	New.Columns.SizeEstimates
@@E Data.card_stdClasses_le_exp_mul_log	New.Columns.SizeEstimates
@@E Data.depth_indicator_jet	New.Rows.GluedFormTheta
@@E Data.endPeriod_le	New.Exchange.CrudeRows
@@E Data.exists_mul_endPeriod_mem_embValRing	New.Exchange.CrudeRows
@@E Data.heightLe_inv_heckeValueProd_div	New.Rows.HeckeValueHeight
@@E Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	New.Data.Magnitudes
@@E Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat	New.Data.Magnitudes
@@E Data.log_filling_besselDegree_mem_Icc	New.Filling.DegreeBounds
@@E Data.log_w_le	New.Data.Weights
@@E Data.lowColumns_lowBoxes_bounds	New.Columns.JetExponentBound
@@E Data.m_mem	New.Data.AdmissibleData
@@E Data.normSqAt_goodProjTranslate_le	New.Rows.MonomialCoefficientVector
@@E Data.w_le_nominalWeight_add	New.Data.Weights
@@E Data.weylNormSq_restrictToY_le	New.Seesaw.LiftCharacters
@@E Data.IsMarked.hasType_markOperator	New.Columns.MarkedPrimeType
@@ENONCES 14 théorèmes du dépôt écrits à la main dont l'énoncé cite Data.m et l'un de [Data.x]
@@E Data.abs_mainHeight_add_remainder_le	New.Endgame.ShortAndEnough
@@E Data.card_stdClasses_le_exp	New.Columns.SizeEstimates
@@E Data.card_stdClasses_le_exp_mul_log	New.Columns.SizeEstimates
@@E Data.depth_indicator_jet	New.Rows.GluedFormTheta
@@E Data.endPeriod_le	New.Exchange.CrudeRows
@@E Data.exists_mul_endPeriod_mem_embValRing	New.Exchange.CrudeRows
@@E Data.heightLe_inv_heckeValueProd_div	New.Rows.HeckeValueHeight
@@E Data.log_filling_besselDegree_mem_Icc	New.Filling.DegreeBounds
@@E Data.log_w_le	New.Data.Weights
@@E Data.lowColumns_lowBoxes_bounds	New.Columns.JetExponentBound
@@E Data.normSqAt_goodProjTranslate_le	New.Rows.MonomialCoefficientVector
@@E Data.w_le_nominalWeight_add	New.Data.Weights
@@E Data.weylNormSq_restrictToY_le	New.Seesaw.LiftCharacters
@@E Data.IsMarked.hasType_markOperator	New.Columns.MarkedPrimeType
@@ENONCES 3 théorèmes du dépôt écrits à la main dont l'énoncé cite Data.m et l'un de [Data.logX]
@@E Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	New.Data.Magnitudes
@@E Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat	New.Data.Magnitudes
@@E Data.m_mem	New.Data.AdmissibleData
```

### 4.3 Théorèmes dont l'énoncé cite `Data.m` et `Data.x` ou `Data.logX`

Règle : théorèmes du dépôt (modules `Lib`, `New`, `Main`, `Statements`), écrits à la main (position dans la source, nom hors AUTO), dont le type cite la constante `Data.m` et au moins une des constantes `Data.x`, `Data.logX` (`#enonces_avec_un`, `Expr.getUsedConstants` sur le type). Sortie :

```
17 théorèmes du dépôt écrits à la main dont l'énoncé cite Data.m et l'un de [Data.x, Data.logX]
  Data.abs_mainHeight_add_remainder_le	New.Endgame.ShortAndEnough
  Data.card_stdClasses_le_exp	New.Columns.SizeEstimates
  Data.card_stdClasses_le_exp_mul_log	New.Columns.SizeEstimates
  Data.depth_indicator_jet	New.Rows.GluedFormTheta
  Data.endPeriod_le	New.Exchange.CrudeRows
  Data.exists_mul_endPeriod_mem_embValRing	New.Exchange.CrudeRows
  Data.heightLe_inv_heckeValueProd_div	New.Rows.HeckeValueHeight
  Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	New.Data.Magnitudes
  Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat	New.Data.Magnitudes
  Data.log_filling_besselDegree_mem_Icc	New.Filling.DegreeBounds
  Data.log_w_le	New.Data.Weights
  Data.lowColumns_lowBoxes_bounds	New.Columns.JetExponentBound
  Data.m_mem	New.Data.AdmissibleData
  Data.normSqAt_goodProjTranslate_le	New.Rows.MonomialCoefficientVector
  Data.w_le_nominalWeight_add	New.Data.Weights
  Data.weylNormSq_restrictToY_le	New.Seesaw.LiftCharacters
  Data.IsMarked.hasType_markOperator	New.Columns.MarkedPrimeType
```

(Avec `Data.x` seul : 14 ; avec `Data.logX` seul : 3, à savoir `Data.m_mem` et deux instances de `HasLogBound`.) Les dix retenus : d'abord les cinq du dossier `New/Data`, puis les cinq premiers des autres dans l'ordre alphabétique.

**1. `Data.m_mem`** — thm, module `New.Data.AdmissibleData`, lignes 31-31

```
Data.m_mem {P : Parameters} (self : Data P) :
  ↑self.m ∈ Set.Icc (Real.exp (self.logX / 2)) (2 * Real.exp (self.logX / 2))
```
Documentation : (aucune)

**2. `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`** — thm, module `New.Data.Magnitudes`, lignes 131-131

```
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
```
Documentation : (aucune)

**3. `Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat`** — thm, module `New.Data.Magnitudes`, lignes 161-161

```
Data.instHasLogBoundCastRealNMHAddHMulOfScientificTrueLogXIteEqBoolOfNat {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑(D.n D.m)) (5.5 * D.logX + if u = true then 12 else 0)
```
Documentation : (aucune)

**4. `Data.log_w_le`** — thm, module `New.Data.Weights`, lignes 49-54

```
Data.log_w_le {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) :
  Real.log ↑(D.w j σ) ≤ Real.log (D.nominalWeight σ) + D.x⁻¹
```
Documentation : For j ≤ 2m and every infinite place σ of E, log w_j(σ) ≤ log w(σ) + 1/x, where w_j is the j-th
weight and w = `Data.nominalWeight` is the nominal weight.

**5. `Data.w_le_nominalWeight_add`** — thm, module `New.Data.Weights`, lignes 34-37

```
Data.w_le_nominalWeight_add {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) :
  ↑(D.w j σ) ≤ D.nominalWeight σ + D.x ^ 42
```
Documentation : For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight
w(σ) by at most x^42.

**6. `Data.abs_mainHeight_add_remainder_le`** — thm, module `New.Endgame.ShortAndEnough`, lignes 72-82

```
Data.abs_mainHeight_add_remainder_le {P : Parameters} (D : Data P) :
  |D.mainHeight| + ↑D.m * |D.remainder| ≤ D.b ^ 2 * D.x ^ 99
```
Documentation : Crude bound: |h_main| + m·|rem| ≤ b² x⁹⁹, with h_main = `Data.mainHeight` and rem =
`Data.remainder`.

**7. `Data.card_stdClasses_le_exp`** — thm, module `New.Columns.SizeEstimates`, lignes 75-79

```
Data.card_stdClasses_le_exp {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (h : principalLevel n (D.piGBar * D.π) ≤ K)
  (hn : Fintype.card n ≤ D.n D.m := by simpa using D.nat_le_of_hasLogBound) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 30)
```
Documentation : (aucune)

**8. `Data.card_stdClasses_le_exp_mul_log`** — thm, module `New.Columns.SizeEstimates`, lignes 62-73

```
Data.card_stdClasses_le_exp_mul_log {P : Parameters} (D : Data P) {n : Type} [Fintype n] {K : Subgroup (Gf D.E n)}
  (G : ℕ) [NeZero G] (hn : Fintype.card n ≤ 2 * D.n D.m) (h : principalLevel n ↑G ≤ K) :
  ↑(Nat.card (StdClasses K)) ≤ Real.exp (D.x ^ 29 * (1 + Real.log ↑G))
```
Documentation : Let G ≥ 1 be an integer and n an index set of size at most 2𝗇_m. If K contains the principal
level K(G), then I_n has at most exp(x^29(1 + log G)) classes at level K.

**9. `Data.depth_indicator_jet`** — thm, module `New.Rows.GluedFormTheta`, lignes 27-143

```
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
Documentation : Let w(σ) ≤ m_σ ≤ w(σ) + x^42. Some t ≠ 0, with conjugates at most exp(fmb/k), works for all
moduli (ϖ) and ι: ℂ → ℂ_p: some indicator datum on Hom(I_1, I_12) has a scaled Taylor coefficient a
of degrees m_σ with |ι(κ₀^12·∏m_σ!·a/t)| ≥ p^{−F(p)}. Here w = `Data.nominalWeight`, F =
`Data.forcedPart`, κ₀ = `Parameters.vacuumScale`, ϖ = `Data.piGBar`; x, f, m, b, k are the data's.

Some jet is no more divisible than predicted.

**10. `Data.endPeriod_le`** — thm, module `New.Exchange.CrudeRows`, lignes 153-184

```
Data.endPeriod_le {P : Parameters} (D : Data P) {Λ : Data.GridDatum 1}
  {y : (x : Bool) → (Data.gridSpace 0 x 0 D.m).Form (typeKernel (-D.gridParam x 0 0 D.m) (D.gridSigns x 0 0 D.m))}
  (h : Data.IsTidy (4 * D.m + 2 * D.m * D.m) (Data.path D.m) Λ) (hy : Data.FixedByEndLevels 1 y) (σ : ℂ ≃+* ℂ)
  {B : Bool → ℝ}
  (k : ∀ (z : Bool) (g : Gf D.E (D.GridIndex z 0 D.m)), weylNormSq (⇑σ ∘ ↑((Data.endToAlgForm z) (y z)) g) ≤ B z) :
  ‖σ (Data.endPeriod Λ y)‖ ≤ Real.exp (D.x ^ 200 * D.b ^ 2) * √(B false) * √(B true)
```
Documentation : For the trivial twist, let Λ be tidy of order 4m + 2m² on `Data.path` m, y a pair of
forms as in `Data.FixedByEndLevels`, σ an automorphism of ℂ. If the σ-conjugate values have squared
norms at most B, B′, then |σ(`Data.endPeriod`(Λ, y))| ≤ exp(x²⁰⁰b²)√B√B′.

### 4.4 Les autres noms

Nom donné : `Data.remainder`. Nom trouvé : `Data.remainder`.

```
def Data.remainder : {P : Parameters} → Data P → ℝ :=
fun {P} D => ∑ τ ∈ D.tops, (D.primeSum (↑D.a) τ - D.mainAsk)
fiche : Data.remainder	def	New.Endgame.ShortAndEnough	lignes 39-42
documentation : The remainder rem: the sum over the tops τ of the differences Ask(a, τ) − `Data.mainAsk`, with
Ask =
`Data.primeSum`.
```

Nom donné : `Data.budget`. Nom trouvé : `Data.budget`.

```
@[reducible] def Data.budget : {P : Parameters} → Data P → ℝ :=
fun {P} D => ↑D.f * ↑D.a * D.logB ^ 3
fiche : Data.budget	def	New.Data.AdmissibleData	lignes 141-143
documentation : The error budget f·a·(log b)³, with f the number of infinite places of E, b a scale of the
data and a = `Data.a`.
```

Nom donné : `Data.logB`. Nom trouvé : `Data.logB`.

```
@[reducible] def Data.logB : {P : Parameters} → Data P → ℝ :=
fun P self => self.2
fiche : Data.logB	def	New.Data.AdmissibleData	lignes 25-25
documentation : `logX = log x`, `logB = log b`, `logX₁ = log x₁`: the sizes are chosen on the logarithmic
scale.
```

Nom donné : `Data.a`. Nom trouvé : `Data.a`.

```
def Data.a : {P : Parameters} → Data P → ℕ :=
fun {P} D => D.roundUp (D.x * D.b)
fiche : Data.a	def	New.Data.AdmissibleData	lignes 100-101
documentation : The number a: the least multiple of N₁ that is at least xb, with x and b scales of the data.
```

Nom donné : `Data.thick`. Nom trouvé : `Data.thick`.

```
@[reducible] def Data.thick : {P : Parameters} → (self : Data P) → Finset (P.Φ self.s) :=
fun P self => self.8
fiche : Data.thick	def	New.Data.AdmissibleData	lignes 26-26
documentation : (aucun)
```

Nom donné : `Data.tops`. Nom trouvé : `Data.tops`.

```
def Data.tops : {P : Parameters} → (D : Data P) → Finset D.Φ :=
fun {P} D => {τ | (P.placeClass ⋯) τ = 1}
fiche : Data.tops	def	New.Data.AdmissibleData	lignes 126-127
documentation : The tops: the infinite places of E whose class in (ℤ/N₁)^× is congruent to 1 modulo N₀.
```

Nom donné : `Data.liftChainY`. Nom trouvé : `Data.liftChainY`.

```
def Data.liftChainY : {P : Parameters} →
  {D : Data P} → D.TameChar → (j : ℕ) → SubmoduleElem (D.principalForms (D.spaceY 0)) →ₗ[ℂ] Data.FormY j :=
fun {P} {D} ϑ j => compUpTo (Data.liftY ϑ) j ∘ₗ (D.principalForms (D.spaceY 0)).subtype
fiche : Data.liftChainY	def	New.Seesaw.GradingsOfY	lignes 101-104
documentation : The composite of the first j theta lifts along Y₀, …, Y_j for the twist ϑ, from forms of
principal level g on Y₀ to forms on Y_j. 
```

## 6. Étape 5 : le plan dans la version lisible (`grh/`, texte seulement)

### 5.1 L'en-tête de `grh/src/New/Reduction/MainInequality.lean`

fichier : 158 lignes ; première déclaration ligne 82 ; en-tête = lignes 1 à 81.

```
   1  import New.Determinant.Twist.LongForms
   2  import New.Reduction.ShortAndEnough
   3  
   4  /-!
   5  # The main inequality
   6  
   7  One covolume, corrected by an index, is bounded from both sides. Write `dim` for the dimension of
   8  the target (`targetDim`), `mainAmount` for the main amount and `rem` for the total remainder
   9  (`totalRemainder`), weighted sums over primes less their expected values. Theorems A and B give a
  10  family of `n ≤ dim` target forms, a bound `V` for the logarithm of the squared covolume of its lifts
  11  (`TwistedLattice.CovolumeLe`) and a bound `δ` for its index (`TwistedLattice.IndexLe`). Up to
  12  errors,
  13  
  14      mainAmount ≤ (V + 2 δ) / dim ≤ mainAmount - (n / dim) m rem,
  15  
  16  where the lower bound is Theorem C. The main amount cancels.
  17  
  18  Notions from other files:
  19  
  20  * `Data P`: the data for the parameters `P` (a modulus `q₀` and a prime `d`). They bundle
  21    scales `x`, `x₁`, `b` in prescribed ranges (`D.logB = log b`), the number `D.m` of lifts, a set
  22    of places of the CM field `D.E`, the `b`-places, which carry the weight `b`, and primes for the
  23    levels. `D.a = x b`, and `D.f` is the number of infinite places of `D.E`.
  24  * `D.normalizedPoincare g`: the translate `g 𝔭` by `g : D.chosenGL` of a fixed linear map `𝔭` from
  25    the source `D.ramifiedSourceForms` to the target `D.targetForms`.
  26  * `D.integralRamified`: the source forms that are integral at every `ι : PrimePadicIso`.
  27  * `D.errorUnit`: the unit of loss `f a log³ b`.
  28  
  29  ## The inputs
  30  
  31  * Theorem A: (a) `span_short_integralRamified_eq_top` (size) and (b) `indexLe_normalizedPoincare`
  32    (index).
  33  * Theorem B: `enough_forms`.
  34  * Theorem C: `integral_forms_long`, from a twist for each prime
  35    (`TwistedLattice.covolume_add_index_nonneg`) and the height of `Z(1) / Z(ξ_ι)`
  36    (`heightLe_chainDeterminant_one_div`).
  37  * Hadamard's bound for the covolume: `TwistedLattice.covolumeLe_of_normSqAt_le`.
  38  * The sign of the main amount: `mainAmount_nonneg`.
  39  
  40  ## What cancels, and where
  41  
  42  * The main amount, between the upper and the lower bound: the comparison step of
  43    `star_inequality`.
  44  * The gains `∑ gain_l log l` in the size of the chain, against `log c_B`:
  45    `span_short_integralRamified_eq_top`.
  46  * The constant `c₁ = (logDerivMean d 1 1).re`, between the period and the expected value
  47    `a (log (a / κ̄) + c₁)` of the prime sums:
  48    `jetSize_sub_mainPrimeSum_le`.
  49  * The excesses `a log (κ̄ M rd_E / 2π)` of the `m` lifts, against `a log N`, up to `O(a log b)`.
  50    Here `κ̄` is the geometric mean of the weights `κ` over the `f` places and `rd_E` is the root
  51    discriminant of `E`:
  52    `mul_jetSize_sub_mainPrimeSum_sub_le`.
  53  * The main terms `log x`, `log x₁` and `c₁` of the prime sums, against their expected value:
  54    `totalRemainder_eq`.
  55  * A constant that depends on `q₀`, between the two cut-offs: `sum_aPlaces_primeSum`.
  56  
  57  ## The errors per dimension
  58  
  59  | source   | where             | amount                              |
  60  |----------|-------------------|-------------------------------------|
  61  | size     | Theorem A (a)     | `f a log⁴ b`                        |
  62  | index    | Theorems A (b), B | `20 log (1 + 2 b²) · f a log³ b`    |
  63  | covolume | Theorem C         | `3 f a log⁴ b`                      |
  64  
  65  The index enters twice, and the table shows the doubled amount. The family has `n ≥ dim / 2`
  66  members, so `m rem` is at most twice the sum, and twice the sum is at most `f a log⁵ b`. The scales
  67  are listed in `New.Reduction.Data.Sizes`.
  68  
  69  ## Relation to the literature
  70  
  71  Earlier bounds for sums over primes by size against divisibility: Pritsker, The Gelfond–Schnirelman
  72  method in prime number theory, 2005; Granville–Stark, ABC implies no Siegel zeros for L-functions of
  73  characters with negative discriminant, 2000; Bombieri, Counting points on curves over finite fields,
  74  Sém. Bourbaki 430, 1973; van Frankenhuijsen, The Riemann hypothesis for function fields over a
  75  finite field, 2008.
  76  -/
  77  
  78  namespace New
  79  
  80  open Real Finset Data Module Submodule
  81  
```

### 5.2 Un fichier qui donne le plan d'ensemble ?

- grh/src/New.lean : absent
- grh/src/Main.lean : présent, 22 lignes
- grh/src/Lib.lean : absent
- grh/src/Statements.lean : présent, 16 lignes
- grh/src/GRH.lean : absent
- grh/src/Grh.lean : absent
- grh/src/Proof.lean : absent
fichiers .lean à la racine de grh/src et de grh/src/New :
- grh/src/Main.lean
- grh/src/Statements.lean
- grh/src/New/Main.lean
sous-dossiers de grh/src/New : Appendix, Congruences, Derivatives, Determinant, OneLift, Reduction, Spanning, UpperBound
en-têtes de grh/src qui contiennent « plan », « outline », « overview », « roadmap », « strategy » ou « proof of the main theorem » (insensible à la casse), dix premiers :
- grh/src/Lib/ClassField/Global/ArtinReciprocity.lean : « Overview »
- grh/src/Lib/Cohomology/WoodsHole.lean : « Overview »
- grh/src/Lib/Cyclotomic/OddSha.lean : « Overview »
- grh/src/Lib/GaloisRep/Main/AllRanks.lean : « Overview »
- grh/src/Lib/PadicComparison/CrystallineFrobenius.lean : « Overview »
- grh/src/Lib/PadicHodge/Kisin/FrameTheorem.lean : « Overview »
- grh/src/Lib/PadicHodge/Limit/TraceLimit.lean : « Overview »
- grh/src/Lib/Shimura/Eigenspace.lean : « Overview »
  total : 8

Aucun `grh/src/New.lean`. `grh/src/Main.lean` (22 lignes) et `grh/src/New/Main.lean` (65 lignes) ne donnent pas de plan d'ensemble : le second traite le dernier pas (des zéros hors de Re s > 1/2 à la droite critique). Son en-tête, lignes 1-17 :

```
   1  import New.Reduction.OneSidedBound
   2  
   3  /-!
   4  # From non-vanishing in Re s > 1/2 to zeros on the critical line
   5  
   6  The last step: the usual forms of the hypothesis follow from `DirichletLNonvanishingRightOfHalf`,
   7  the non-vanishing of all Dirichlet L-functions in `re s > 1 / 2`, by the symmetry `s ↦ 1 - s` of the
   8  zeros.
   9  
  10  * `New.zeros_on_line`: the zeros of `L(s, χ)` in `0 < re s < 1` have `re s = 1 / 2`.
  11  * `New.zeta_zeros_on_line`: the nontrivial zeros of `ζ` have `re s = 1 / 2`.
  12  
  13  ## Relation to the literature
  14  
  15  Known result: the passage from the half-plane to the critical line by the functional equation. The
  16  non-vanishing itself is `New.grh`.
  17  -/
```

Le plan d'ensemble de la version lisible est donné hors de `src/`, dans `grh/GUIDE.md` (5.3).

### 5.3 Les fichiers de documentation hors de `src/`

- LICENSE : 201 lignes
- README.md : 39 lignes
- grh/.gitignore : 3 lignes
- grh/ATTRIBUTION.md : 253 lignes
- grh/CONTENTS.md : 1232 lignes
- grh/GUIDE.md : 155 lignes
- grh/INDEX.md : 371 lignes
- grh/LICENSE : 201 lignes
- grh/NOTICE : 18 lignes
- grh/README.md : 44 lignes
- grh/REFERENCES.md : 368 lignes
- grh/comparator.json : 18 lignes
- grh/lake-manifest.json : 117 lignes
- grh/lakefile.toml : 32 lignes
- grh/lean-toolchain : 1 lignes
- grh-compact/.gitignore : 3 lignes
- grh-compact/ATTRIBUTION.md : 194 lignes
- grh-compact/GUIDE.md : 24 lignes
- grh-compact/LICENSE : 201 lignes
- grh-compact/NOTICE : 21 lignes
- grh-compact/README.md : 43 lignes
- grh-compact/REFERENCES.md : 290 lignes
- grh-compact/comparator.json : 18 lignes
- grh-compact/lake-manifest.json : 117 lignes
- grh-compact/lakefile.toml : 32 lignes
- grh-compact/lean-toolchain : 1 lignes

Aucun README ne décrit le plan en détail ; ils renvoient à `GUIDE.md` et à `src/New/Main.lean`. Parties recopiées (124 lignes en tout) :

`grh-compact/README.md`, lignes 32-37 :

```
  32  ## Layout
  33  The proofs are written to be short, not to be easy to read. About 76,000 lines of code; 95,000 non-blank lines with comments; 113,000 lines in all.
  34  - `src/Lib` (573 files): background results, classed as known in the literature, that Mathlib lacks, with the steps of their proofs. It imports nothing from `src/New`.
  35  - `src/New` (219 files): the set-up and the steps of the argument. Start at `GUIDE.md`, which gives the reading order and the letters, and at `src/New/Main.lean`. A comment near the top of that file lists the inputs, what cancels, the scales and the errors. It proves the main inequality `star_inequality`, the one-sided bound `eventually_primeError_le_rpow` and `New.grh`.
  36  - `src/Lib/General/LinearAlgebra/Base.lean` holds settings that apply to all of `src/Lib` and `src/New`: instance priorities, classical decidability, and `simp` lemmas taken out of the default set or added to it. They add no axiom, and `src/Statements.lean` does not import them.
  37  - `REFERENCES.md` lists the citations and says which were compared with their sources.
```

`grh/README.md`, lignes 32-38 :

```
  32  ## Layout
  33  About 300,000 lines of code; 433,000 non-blank lines with comments; 477,000 lines in all.
  34  - `src/Lib` (495 files): background results, classed as known in the literature, that Mathlib lacks, with the steps of their proofs. It imports nothing from `src/New`.
  35  - `src/New` (306 files): the set-up and the steps of the argument, in folders that follow its order. The main inequality is in `src/New/Reduction/MainInequality.lean`, the theorem in half-plane form in `src/New/Reduction/OneSidedBound.lean`.
  36  - `src/Lib/Speed.lean` holds the main settings that apply to the whole development (instance priorities, `simp` lemmas taken out of the default set, one added `simp` lemma). With the file emptied, everything still compiled on Lean 4.33.1. `GUIDE.md` explains them.
  37  - `GUIDE.md`: start here. It gives the reading order, a glossary, sizes and conventions. `CONTENTS.md`: every file with its title. `INDEX.md`: the results, with sources or related work and files.
  38  - `REFERENCES.md` lists the citations and says which were compared with their sources.
```

`grh-compact/GUIDE.md`, en entier (lignes 1-24) :

```
   1  # Guide to the compact edition
   2  
   3  The proof is Levent Alpöge's, with Claude. This project is a shorter rewriting of Levent Alpöge's Lean proof (see <https://alpo.ge/remark.pdf>). It follows that proof's method; many steps are proved by other arguments, and parts of it, mostly background material, were ported from there and then rewritten.
   4  
   5  ## 1. The theorem, and what to read to trust it
   6  `New.grh` states that L(s, χ) ≠ 0 for re s > 1/2 and every Dirichlet character χ, the pole s = 1 of principal χ excepted. The functional equation gives RH and GRH for Dirichlet L-functions. To trust this, read `src/Statements.lean` (it imports only Mathlib), the five theorems of `src/Main.lean`, and, after a build, their `#print axioms` output (expected: `propext`, `Classical.choice`, `Quot.sound`). One trusts Lean's kernel and Mathlib's definitions of ζ and L. Lean checks neither comments nor this guide.
   7  
   8  ## 2. Folders and reading order
   9  The three main theorems are A, short forms (`Data.short_forms`, in Endgame/ShortAndEnough), B, enough forms (`Data.enough_forms`, same file), and C, integral forms are long (`Data.integral_forms_long`, in Endgame/LongForms). The main inequality `star_inequality`, in `src/New/Main.lean`, combines them; a comment near the top of that file lists the inputs. Short and long refer to the norms and the covolume of theta lifts.
  10  
  11  Read `src/New` in this order: Main; Endgame; then the definitions in Data, Seesaw/IndexTypes and Trace/GoodIdempotent. The other folders serve mainly A (Curve, Columns, TwistedHecke, Core, Seesaw), B (Filling, RealPlace, DiscreteSeries) and C (Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil; for the twists, Selmer, Patching and Lift). `src/Lib` proves background missing from Mathlib, in the forms needed here. It ranges from class field theory to Galois representations of eigenforms (`sphericalCompat_std`).
  12  
  13  ## 3. Letters (`P : Parameters`, `D : Data P`; x → ∞)
  14  |letter|meaning|
  15  |-|-|
  16  |N₀, d|18480 ∣ N₀; d a prime ≡ N₀/2−1 mod N₀ (`Parameters`)|
  17  |E, f|E = K(ζ), K = ℚ(√−d); tops are the infinite places ≡ 1 mod N₀; ζ has order N₁, N₀ ∣ N₁; f = φ(N₀)·#tops infinite places, #tops ≈ x¹¹; rd_E the root discriminant of E|
  18  |x, x₁, b|scales; the error term `primeError` is bounded above at x; (log b)¹⁰⁰ ≤ x, x^(10⁶) ≤ x₁, x₁^(10⁶) ≤ b|
  19  |m|number of theta lifts, in [√x, 2√x]|
  20  |k, r, t|k, r the ranks of columns and rows; r = k+m−1 ≈ x⁵; t = 5r (not the finite set `t` in the Lean statements of A and B)|
  21  |a|least multiple of N₁ that is at least xb; `Data.primeSum` runs up to a|
  22  |N, g|levels: the prime N; g = g₀g₁ ≤ b²², below the places v of 𝖦 = ∏_v GL_r(𝔽_v); rows have level g only|
  23  |ϑ|weight-0 character of U(1), tame, conductor prime to gN (`Data.Twist`); in the chain Θ_ϑ (`Data.Θ`) also ϑ², …, ϑ^m have that conductor (`Data.MFoldTwist`)|
  24  |row, column|rows: good forms on an indefinite U(r) (`Data.rows`); columns: algebraic forms on a definite U(k) (`Data.Column`); in Selmer also Galois representations (`IsRow`, `IsColumn`)|
```

`grh/GUIDE.md`, lignes 1-31 (titre et section « 1. Where to start » ; le fichier a 155 lignes) :

```
   1  # Reading guide
   2  
   3  Names below omit the prefix `New.`. Throughout, `P : Parameters` and `D : Data P`. So `D.targetForms` is the space of target forms of the data `D`.
   4  
   5  ## 1. Where to start
   6  
   7  To trust the result, read `Statements.lean`, the five statements of `Main.lean` and the list of axioms that `#print axioms` gives. All other definitions occur only inside the proof. The rest of this guide is for reading the proof.
   8  
   9  `Statements.lean` states the theorems in Mathlib's terms. `Main.lean` derives them from `grh` (no Dirichlet L-function vanishes in re s > 1/2, the pole excepted), with the two lemmas of `New/Main`. First read the files that fix the data: `New/Reduction/Data/FieldsAndPlaces`, `New/Reduction/Data/AdmissibleData` (a table near its top translates letters into names), `New/Reduction/Data/LevelAndTwists` and `New/Reduction/Data/Sizes`. Then read `New/Reduction/Lattices/Heights` for heights, `New/Reduction/Lattices/TwistedLattice` for index and covolume, `New/Reduction/PrimeSums` and `New/Reduction/IntegralTargetForms` for the quantities compared, `New/Reduction/ShortAndEnough` for Theorems A and B (named below), `New/Determinant/Twist/LongForms` for Theorem C, and `New/Reduction/MainInequality`. Its head lists the inputs, what cancels and the errors. `New/Reduction/OneSidedBound` ends with `grh`.
  10  
  11  The spaces and maps, with ranks (words and letters: sections 2 and 3): source forms on X₀ (k) go by the Poincaré series to forms of principal level on Y₀ (r), which `D.e₀` projects to the target forms, and from Y₀ by m lifts to Y_m (r + mt). Source forms also go by m lifts to X_m (r + mt + 1) and by restriction to Y_m. The single lifts are W_j (r) → V_j (r + t).
  12  
  13  The three main theorems are A, short forms (`D.span_short_integralRamified_eq_top`, `D.indexLe_normalizedPoincare`), B, enough forms (`D.enough_forms`), and C, integral forms are long (`D.integral_forms_long`). The main inequality `star_inequality` combines them. The first table of `INDEX.md` says each in a line.
  14  
  15  `New/UpperBound/Objects/LabelsAndIndexTypes`, `New/UpperBound/Objects/Rows` (target forms), `New/UpperBound/Objects/Columns` (source forms, chain data, composite lift), `New/UpperBound/Objects/RowChain` (the chain Y₀ → Y_m) and `New/UpperBound/Objects/PoincareMap` define the main objects. Ramified source forms, local prime sums, gains and exceptional primes are in `New/UpperBound/Size/ShortColumns`. `New/Determinant/Chain/NormOfChain` defines the two determinants. `New/Determinant/Twist/FitTwists` defines regular families of twists.
  16  
  17  The folders of `New` follow the order of the argument. The background results that it uses are in `Lib`. Folders are not layers: files of different folders import each other in both directions. `CONTENTS.md` lists every file with its title.
  18  
  19  | Topic | Folder | Subfolders and files, in order |
  20  |---|---|---|
  21  | The theorem and its reduction | `New/Reduction` | From a one-sided bound to the zeros (`Zeros`); Lattices, colength and heights (`Lattices`); The data (`Data`); Three theorems and the main inequality (`PrimeSums`, `IntegralTargetForms`, `ShortAndEnough`, `MainInequality`, `OneSidedBound`) |
  22  | Derivatives of theta functions | `New/Derivatives` | Derivatives that count primes (`Divisibility`); The field and its characters (`Field`); The formal group and the exponential factor (`FormalGroup`); The integral vacuum (`Vacuum`); The bound is attained (`Sharpness`) |
  23  | Upper bound: a composite lift | `New/UpperBound` | Theta kernels between definite spaces (`Kernels`); Source forms, target forms and chains of lifts (`Objects`); The seesaw identity (`Seesaw`); Divisibility of the composite lift (`Divisibility`); Size of the composite lift; short source forms (`Size`); Elementary divisors of a Hecke operator (`ElementaryDivisors`) |
  24  | Spanning: a second moment | `New/Spanning` | The second moment and the spanning theorem (`SecondMoment`); Equality of multiplicities (`Multiplicities`); Measures and Bessel functions (`Bessel`); Unfolding, and the proof of the moments (`Unfolding`); The remaining terms (`RemainingTerms`); The main term (`MainTerm`); Two frames at one place (`Frames`) |
  25  | Lower bound: the determinant | `New/Determinant` | A twist for each prime (`Twist`); Norms of theta lifts (`Norms`); The exchange identity (`Exchange`); The norm of a chain of lifts (`Chain`); Auxiliary forms (`AuxiliaryForms`) |
  26  | Lower bound: one lift | `New/OneLift` | One lift and Hecke values (`TestedForms`, `LiftVolumeHeight`); The comparison operator (`ComparisonOperator`); Periods of false lifts (`FalseLifts`); Hecke L-values as squared norms, and their valuations (`HeckeValues`) |
  27  | Lower bound: congruences | `New/Congruences` | Congruences and the choice of twists (`FitTwistsExist`); Congruences and Galois representations (`GaloisRepresentations`); Congruences to first order (`FirstOrder`); Anticyclotomic twists with small Selmer groups (`Selmer`); The local loss (`LocalLoss`); Lifting crystalline extension classes in large weight (`Lifting`) |
  28  | Supplement | `New/Appendix` | Discrete series with a large gap (`DiscreteSeries`) |
  29  
  30  `Lib` proves parts of several standard theories, often in a weaker form that suffices here and with its own definitions. For example, Galois representations match the Hecke polynomials for most Frobenii only, up to each η > 0 (`GaloisRep.Attached`), local polynomials only kill and need not be characteristic, and no Weil–Deligne representation is built. Each has an overview in the head of the file that holds the theorem named here: class field theory and duality, `artin_reciprocity`; ℓ-adic and Hodge cohomology, `Variety.ellAdicCohom.woods_hole`; odd classes over cyclotomic fields, `exists_length_shaOdd_le`; Galois representations of eigenforms, `GaloisRep.sphericalCompat_std`; p-adic comparison, `Variety.ellAdicCohom.isCrystalline_and_linearFrob_rel`; p-adic Hodge theory, `GaloisRep.local_clauses_of_trace_limit`; Kisin modules, `Lift.KummerChart.JumpLattice.frame_theorem`; Shimura varieties, `Variety.Model.exists_galois_rep`. Other inputs: the Siegel–Weil and Rallis formulas in `Lib/SiegelWeil`, a simple trace formula in `Lib/Adelic/TraceFormula`, a Chowla–Selberg formula in `Lib/CM/ChowlaSelberg`, primes in progressions in `Lib/Analytic/PrimeNumberTheorem`, and the choice of d, a zero-density count from Pólya–Vinogradov, in `Lib/Analytic/QuadraticTwist`.
  31  
```

## 7. Étape 6 : quelques mots dans les commentaires

Règle : un commentaire est le texte d'un `-- …` (jusqu'au bout de la ligne) ou d'un bloc `/- … -/` (emboîtable ; `/--` et `/-!` compris), hors chaînes `"…"` ; tout le fichier, pas seulement l'en-tête. Majuscules ignorées. « Mot entier » : ni lettre, ni chiffre, ni `_` juste avant ou juste après (ainsi `chains` ne compte pas pour `chain`, `Poincaré` compte) ; « sous-chaîne » : n'importe où. L'espace de `theta lift` accepte tout blanc, saut de ligne compris. `Taylor–Wiles` : tiret demi-cadratin ou trait d'union. Fichiers de `grh-compact/src/New` (219) et `grh-compact/src/Lib` (573). Les cinq noms : les premiers dans l'ordre alphabétique, `New` puis `Lib`, pour le mot entier.


| mot | New, mot entier | Lib, mot entier | New, sous-chaîne | Lib, sous-chaîne | cinq fichiers au plus (mot entier, New puis Lib) |
|-|-|-|-|-|-|
| Stepanov | 1 | 0 | 1 | 0 | `New/TwistedHecke/RootLemma.lean` |
| Chebyshev | 2 | 0 | 2 | 0 | `New/Endgame/OneSidedCriterion.lean`, `New/Main.lean` |
| Landau | 2 | 1 | 2 | 1 | `New/Endgame/OneSidedCriterion.lean`, `New/Main.lean`, `Lib/Analytic/Landau/PolarLandau.lean` |
| multiplicity | 3 | 23 | 4 | 26 | `New/Lift/LongGap.lean`, `New/Seesaw/SeesawTheorem.lean`, `New/Trace/GoodFormTransfer.lean`, `Lib/Adelic/Reduction/MinkowskiSecond.lean`, `Lib/Cohomology/Hodge/PointClass.lean` |
| determinant | 31 | 44 | 36 | 54 | `New/Columns/ChainValuation.lean`, `New/Columns/ColumnDefs.lean`, `New/Core/ModuleIndex.lean`, `New/Curve/JetDivisibility.lean`, `New/Curve/LiveSum.lean` |
| chain | 38 | 4 | 40 | 16 | `New/Columns/ChainValuation.lean`, `New/Columns/JetExponentBound.lean`, `New/Columns/LocalStatement.lean`, `New/Columns/SizeEstimates.lean`, `New/Columns/TwistedHeckeType.lean` |
| theta lift | 18 | 19 | 49 | 25 | `New/Columns/TwistedHeckeType.lean`, `New/Curve/ConjugatesOfJets.lean`, `New/Exchange/AlgebraicPartDefs.lean`, `New/Exchange/CharacterLiftNorm.lean`, `New/Exchange/TriangleArrows.lean` |
| seesaw | 18 | 19 | 18 | 19 | `New/Curve/IntegralVacuum.lean`, `New/Endgame/ShortAndEnough.lean`, `New/Exchange/CrudeRows.lean`, `New/Exchange/OneSquare.lean`, `New/Filling/DegreeBounds.lean` |
| Siegel | 13 | 13 | 15 | 27 | `New/Exchange/ExchangeTheorem.lean`, `New/Exchange/TriangleArrows.lean`, `New/Filling/BoxPartition.lean`, `New/Filling/CrudeEnergy.lean`, `New/Filling/FiniteSystem.lean` |
| Liouville | 2 | 0 | 2 | 0 | `New/Filling/BoxPartition.lean`, `New/Filling/GramLiouville.lean` |
| Hadamard | 0 | 2 | 0 | 2 | `Lib/Adelic/CuspForms/LevelForms.lean`, `Lib/General/LinearAlgebra/ExpSurjective.lean` |
| Poincaré | 13 | 28 | 13 | 28 | `New/DiscreteSeries/RestrictionLemma.lean`, `New/Endgame/ShortAndEnough.lean`, `New/Exchange/RowsReached.lean`, `New/Filling/AmplitudeSums.lean`, `New/Filling/BoxPartition.lean` |
| Selmer | 31 | 6 | 31 | 6 | `New/Columns/ChainValuation.lean`, `New/Exchange/TriangleLevelExponent.lean`, `New/Lift/ExponentTheorems.lean`, `New/Lift/LongGap.lean`, `New/Lift/SparseThickLetters.lean` |
| Taylor–Wiles ou Taylor-Wiles | 3 | 3 | 3 | 3 | `New/Selmer/DenominatorBound.lean`, `New/Selmer/ReciprocityLaw.lean`, `New/Selmer/TrianglePrimes.lean`, `Lib/Adelic/CuspForms/BaseLevel.lean`, `Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean` |
| Ribet | 10 | 1 | 16 | 1 | `New/Patching/OnePrimeTie.lean`, `New/Selmer/Corepresentable.lean`, `New/Selmer/DenominatorBound.lean`, `New/Selmer/FitTwistsExist.lean`, `New/Selmer/RibetCramer.lean` |

## 8. Programmes et fichiers d'appoint

Hors du conteneur (dossier de ce rapport, sous-dossier `plan/`) :
- `lire_plan.py` : étapes 1.1, 2, 5, 6 (lecture seule des sources) → `sortie_plan.txt` ;
- `appuis_star.py` : étape 3.1, sur `graphe.tsv` du 19 décembre → `appuis_star.txt` ;
- `noms_entete.py` : noms de la liste « Inputs », sur `graphe.tsv` → `noms_entete.txt` ;
- `ecrire_rapport.py` : assemble ce rapport.

Dans le volume, `<volume>/appoint/plan/` : `Plan.lean` (commandes `#table_module`, `#fiche`, `#enonces_avec_un`, puis `#check`, `#print` ; étapes 1.2, 3.1, 4), `Plan2.lean` (les dix théorèmes de 4.3), `Plan3.lean` (les fiches de 3.1 et 4.3 avec un repère de fin de documentation). Journaux : `<volume>/journaux/plan_etape0.log`, `plan_lean.log`, `plan_lean2.log`, `plan_lean3.log`, `plan_final.log`. Lancement : `lake env bash -c "cd /travail/appoint/plan && lean Plan.lean"`, depuis `grh-compact`, dans le conteneur.

## 9. Ce qui n'a pas été fait, écarts, surprises

- Rien n'a été comparé au dossier `Riemann_Other_Ways` (la comparaison sera faite ailleurs) ; le plan n'est ni résumé ni interprété ici.
- Écart : l'en-tête de `New/Main.lean` va jusqu'à la ligne 116 (vide), pas 115 ; la première déclaration est ligne 117.
- Écart : la source de `Data` est recopiée sur 151 lignes (tout le fichier), une de plus que la limite.
- Écart : pour 4.3, dix théorèmes sur 17 ; la règle du choix est donnée, les 17 noms sont listés.
- Écart : le premier lancement de `Plan.lean` s'est arrêté sur une erreur dans mon fichier d'appoint (« mutable variable `r` cannot be shadowed ») ; corrigé dans `<volume>/appoint/plan/Plan.lean`, relancé ; le journal garde le second lancement seulement.
- Surprise : le bloc « The spine of the proof » de `New/Main.lean` (lignes 26-115) est un commentaire ordinaire `/-`, pas une documentation de module `/-!`.
- Surprise : `star_inequality` ne cite pas directement `Data.short_forms` ni `Data.enough_forms` (A et B) ; il passe par `Data.exists_family_covolumeSq_le`, que l'en-tête présente comme « A and B together ». Parmi les noms de la liste « Inputs », trois seulement sont cités directement par `star_inequality` ; tous les noms de la liste existent, au module annoncé.
- Surprise : les champs `Data.m`, `Data.m_mem`, `Data.m_pow`, `Data.thick` n'ont pas de commentaire de documentation ; la longueur de la chaîne est décrite dans le commentaire de la structure (« numbers m, r ») et dans l'en-tête de `New/Main.lean` (je n'ai pas cherché d'autres commentaires qui la décrivent).
- Surprise : 83 des 219 fichiers de `New` n'ont pas de ligne « Part of » ; 7 n'ont pas de ligne « This file ».
- Surprise : la version lisible a d'autres noms de dossiers (`Reduction`, `Derivatives`, `UpperBound`, `Spanning`, `Determinant`, `Congruences`, `OneLift`, `Appendix`) ; son théorème A y porte d'autres noms (`D.span_short_integralRamified_eq_top`, `D.indexLe_normalizedPoincare`, selon `grh/GUIDE.md`) ; non vérifiés dans Lean (version lisible non construite).
- Le `git status --short` final du dépôt, dans le conteneur, et la sortie qui l'entoure :

```
commit: 72fead102f663d5c7a407964a13dc0cf9d977207
status:
fin status
mathlib status:
fin mathlib status
```

Ce rapport recopie le plan que les auteurs ont écrit, et compte. Il ne dit pas que ce plan est compris.
