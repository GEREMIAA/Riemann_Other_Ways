# Mesurer le fond et le neuf dans la version courte (dépôt lsernau/grh-lean, `grh-compact`)

## 1. État retrouvé, bac à sable, durées

- Date : 19 décembre 2026 (~14:45 à ~15:25 UTC).
- Dépôt : commit `72fead102f663d5c7a407964a13dc0cf9d977207`, `git status --short` vide avant et après chaque lancement. Mathlib : commit `56a005855ea17e0b0958f73ec801ae140b0a1679`, `git status --short` vide.
- Les cinq `#print axioms` répondent avec les mêmes cinq lignes (code 0, 55 s) :

```
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0 durée 55 s
```

- Bac à sable : même volume que la vérification des 18 et 19 décembre ; image `localhost/grh-verif:1` (sans bubblewrap) ; podman sans droits d'administrateur ; `--network none` pour chaque lancement ; aucun dossier personnel monté ; aucune variable d'environnement transmise ; utilisateur non administrateur ; `--memory 9g --memory-swap 9g` ; `LEAN_NUM_THREADS=8`, `taskset -c 0-7`. Rien téléchargé, aucune image tirée ; `lake` n'a rien reconstruit.
- Ce qui a tourné **hors du conteneur**, en lecture seule des fichiers, sans lancer `lake` ni `lean` : `compter_lignes.py` (étape 1) et `analyse.py` (étapes 2 à 6, sur le fichier `graphe.tsv` écrit par Lean dans le conteneur).
- Durées : étape 0, 55 s ; `Graphe.lean` (export du graphe, une seule passe pour les étapes 2 à 6), 829 s, sous la limite de quinze minutes ; `analyse.py`, 6 s ; `Appuis.lean`, 17 s ; `compter_lignes.py`, quelques secondes. Aucun arrêt pour manque de mémoire ; le pic n'a pas été relevé (l'image n'a pas d'outil de mesure). Le conteneur de l'export utilisait 3,0 Go au bout d'une dizaine de minutes (`podman stats`).
- Sortie de l'export : `déclarations du dépôt : 51804 ; constantes extérieures citées : 31932`, `code 0 durée 829 s`.

## 2. Tableau de tête

| Quoi | Valeur publiée | La nôtre | Mot | Notre convention |
|---|---|---|---|---|
| Version courte : fichiers, lignes | 794 ; 112 827 | 794 ; 112 827 | identique | fichiers `.lean` de `grh-compact/src/`, toutes les lignes |
| Version courte : lignes de code | 76 149 | 76 149 | identique | règle de l'étape 1 (commentaires `--`, `/- -/` emboîtés, docstrings ; ligne mixte = code) |
| Version courte : déclarations | 41 089 | 51 804 en tout ; 13 720 avec une position dans la source ; 12 727 « à la main » | différent | constantes de l'environnement dont le module commence par `Lib`, `New`, `Main`, `Statements` ; voir l'étape 2 |
| Atteint par le théorème racine : déclarations | 29 836 | 37 557 en tout depuis `New.grh` (37 561 depuis `riemannHypothesis`) ; 12 547 « à la main » | différent | type et corps, preuves comprises ; déclarations du dépôt seulement |
| Atteint : lignes | ~71 000 de code (80 900 dans un tableau) | 76 142 de code, 112 814 lignes | différent | lignes des fichiers qui contiennent au moins une déclaration atteinte (793 fichiers sur 794) |
| Dont `Lib` : déclarations | 20 110 | 25 707 en tout ; 9 461 « à la main » | différent | comme ci-dessus |
| Dont `Lib` : lignes de code | ~48 000 | 51 280 | proche | les 573 fichiers de `Lib` sont tous « utilisés » |
| Dont `New` : lignes de code | ~23 000 | 24 850 | proche | les 219 fichiers de `New` sont tous « utilisés » |
| Résultats cités (texte pour humains) | 867 | 4 242 déclarations de `Lib` à la main citées directement par `New` | différent | citation directe dans le type ou le corps ; ce n'est pas la même chose qu'une citation dans un texte |
| Version lisible : fichiers, lignes | 803 ; ~477 000, dont 300 000 de code | 803 ; 477 124, dont 299 902 de code | identique ; proche | `grh/src/`, même règle |
| Version lisible : `Lib` | 495 fichiers ; 285 088 lignes | 495 ; 285 088 | identique |  |
| Version lisible : le reste | 307 fichiers ; ~192 000 lignes | 308 fichiers (`New` 306, `Main.lean`, `Statements.lean`) ; 192 036 lignes | proche | un fichier d'écart |

## 3. Étape 1 : les lignes

Règle : une ligne vide ne contient que des blancs. Une ligne de commentaire est non vide, et tout ce qui n'est pas blanc y est dans un commentaire : `--` jusqu'au bout de la ligne, ou un bloc `/- … -/` (emboîtable ; donc aussi `/-- … -/` et `/-! … -/`). Toute autre ligne est du code ; une ligne qui porte du code et un commentaire compte comme du code. Les chaînes `"…"` sont suivies, pour qu'un `--` écrit dans une chaîne ne compte pas. Programme : `compter_lignes.py` (section 9).

`grh-compact/src/` :

```
dossier              fichiers   lignes    vides comment.     code
Lib                       573    77850    13443    13127    51280
Main.lean                   1       13        5        1        7
New                       219    34948     4345     5753    24850
Statements.lean             1       16        4        0       12
TOTAL                     794   112827    17797    18881    76149
```

`grh/src/` (version lisible) :

```
dossier              fichiers   lignes    vides comment.     code
Lib                       495   285088    28511    79085   177492
Main.lean                   1       22        5       10        7
New                       306   191998    16077    53530   122391
Statements.lean             1       16        4        0       12
TOTAL                     803   477124    44597   132625   299902
```

Hors de `src/`, chaque version a aussi `Challenge.lean` et un fichier `.lean` dans `scripts/`, non comptés ici (comme dans le compte du MIT, qui donne 794).

## 4. Étape 2 : les déclarations

Règles :

- Déclaration du dépôt : constante de l'environnement de `Main` dont le module commence par `Lib`, `New`, `Main` ou `Statements`.
- Sortes : `def` (définitions, instances, abréviations), `thm` (théorèmes), `induct` (types inductifs et structures), `ctor` (constructeurs), `rec` (récurseurs), et les autres sortes de Lean.
- « pos. » : `Lean.findDeclarationRanges?` donne une position dans la source.
- « main » (écrite à la main) : « pos. », **sauf** si le dernier composant du nom est `rec`, `recOn`, `casesOn`, `noConfusion`, `noConfusionType`, `below`, `brecOn`, `binductionOn` ou `ibelow`. Ces noms, fabriqués par Lean pour chaque type, ont une position dans la source mais ne sont pas écrits. Écart : la piste de la marche à suivre, seule, compte 13 720 ; avec cette règle, 12 727.
- « auxil. » : tout le reste (auxiliaires fabriquées par Lean).

```
règle : constante de l'environnement dont le module commence par Lib, New, Main ou Statements ;
        « à la main » = Lean.findDeclarationRanges? donne une position dans la source.
        « main » = position dans la source, sans les récurseurs et noConfusion fabriqués (AUTO).
dossier      total   pos.   main auxil. |     def     thm  induct    ctor     rec  opaque   axiom    quot | main par sorte
Lib          34326  10357   9607  24719 |    5989   27782     185     185     185       0       0       0 | def=2542 thm=6695 induct=185 ctor=185
New          17468   3354   3111  14357 |    2099   15170      66      67      66       0       0       0 | def=961 thm=2017 induct=66 ctor=67
Main             5      5      5      0 |       0       5       0       0       0       0       0       0 | thm=5
Statements       5      4      4      1 |       4       1       0       0       0       0       0       0 | def=4
TOTAL        51804  13720  12727  39077 |    8092   42958     251     252     251       0       0       0 | def=3507 thm=8717 induct=251 ctor=252
```

Auxiliaires, par forme de nom (dernier composant, chiffres remplacés par N) :

```
   11836  _simp_N_N
   11793  _proof_N_N
    6159  _proof_N
    2366  match_N_N
    1768  eq_N
    1653  _simp_N
     587  congr_simp
     335  _auto_N
     251  (rec) rec
     251  (def) recOn
     251  (def) casesOn
     246  _flat_ctor
```

Valeur publiée : 41 089. Aucun de nos comptes ne la donne ; notre convention est à côté.

## 5. Étape 3 : ce que le théorème central utilise vraiment

Règle : on part de `New.grh` ; pour toute déclaration atteinte, on suit les constantes de son type et de son corps (preuves comprises). Un type inductif cite aussi ses constructeurs ; un constructeur ou un récurseur cite son type. On ne garde que les déclarations du dépôt (Mathlib et Lean ne sont pas suivis : ils ne peuvent pas citer le dépôt). Un fichier est « utilisé » s'il contient au moins une déclaration atteinte ; le fichier d'une déclaration est déduit de son module.

```
dossier     atteintes / total main att.  / main
Lib             25707   34326      9461    9607
New             11848   17468      3085    3111
Main                0       5         0       5
Statements          2       5         1       4
TOTAL           37557   51804     12547   12727
```

Fichiers (lignes et code avec les comptes de l'étape 1) :

```
dossier     utilisés / total lignes ut. code ut. lignes non code non
Lib              573     573      77850    51280          0        0
New              219     219      34948    24850          0        0
Main.lean          0       1          0        0         13        7
Statements.lean        1       1         16       12          0        0
TOTAL            793     794     112814    76142         13        7
```

Ce qui ne sert pas à `New.grh` :

```
  Lib         déclarations non atteintes   8619 (dont à la main 146) ; fichiers sans aucune déclaration atteinte 0
  New         déclarations non atteintes   5620 (dont à la main 26) ; fichiers sans aucune déclaration atteinte 0
  Main        déclarations non atteintes      5 (dont à la main 5) ; fichiers sans aucune déclaration atteinte 1
  Statements  déclarations non atteintes      3 (dont à la main 3) ; fichiers sans aucune déclaration atteinte 0
  vingt noms pris au hasard parmi les déclarations écrites à la main non atteintes (random.seed(0)) :
    Space.ratCoordMatrix_eq  [thm, Lib.Weil.Periods.FiniteBesselGroup]
    blockFlattenAlgEquiv_symm_apply  [thm, New.Selmer.RibetCramer]
    G.mat_onHom  [thm, Lib.Weil.DualPair.PairSplitting]
    Lift.KummerChart.instCoeSortCoeffsType  [def, Lib.PadicHodge.WachGamma.KisinModuleDefs]
    flipSpace_J  [thm, Lib.Weil.DualPair.Flip]
    finAdele_neg_apply  [thm, Lib.Adelic.Adeles.AdeleIdempotent]
    addCommGrp_tensor_hom_ext_iff  [thm, Lib.Cohomology.Hodge.CupProduct]
    PrimitiveDirichletLZerosOnLine  [def, Statements]
    finAdele_mul_apply  [thm, Lib.Adelic.Adeles.AdeleTopology]
    Space.VacuumExpansion.multiplier  [def, Lib.Weil.Construction.ConjugateJetDefs]
    instCoeTypeForall_lib  [def, Lib.General.Algebra.ZerosCostDegree]
    LFunction_ne_zero_of_half_lt_re  [thm, Main]
    finAdele_zero_apply  [thm, Lib.Adelic.Adeles.AdeleIdempotent]
    Heisenberg.instCoeFunModelForallComplex  [def, Lib.Weil.Construction.Model]
    LineBundle.pull_id  [thm, Lib.General.Geometry.ProjectiveSpace]
    Hall.neg_apply  [thm, Lib.LocalGL.Green.MackeyFormula]
    matToVec_smul  [thm, Lib.Weil.DualPair.PairSplitting]
    Lift.KummerChart.JumpLattice.S_smul  [thm, Lib.PadicHodge.WachGamma.Letters]
    instCoeFunHomFunctorForallObj_lib  [def, Lib.Cohomology.Etale.Defs]
    instPolishSpaceGeneralLinearGroup𝔸f  [thm, Lib.Adelic.Unitary.SpaceDefs]
```

Ce que `riemannHypothesis` atteint de plus :

```
  37561 atteintes par riemannHypothesis ; 4 de plus que New.grh :
    New.zeta_zeros_on_line  [thm, New.Main, main]
    New.zeta_zeros_on_line._proof_1_2  [thm, New.Main, aux]
    RiemannZetaZerosOnLine  [def, Statements, main]
    riemannHypothesis  [thm, Main, main]
  atteintes par New.grh mais pas par riemannHypothesis : 0
```

Comparaison : 29 836 publiées contre 37 557 (toutes) ou 12 547 (à la main) ici ; pour `Lib`, 20 110 contre 25 707 ou 9 461.

## 6. Étape 4 : la frontière

Règle : A cite B si B apparaît dans le type ou le corps de A (citation directe). Pour 4.1 et 4.2, seulement les déclarations atteintes par `New.grh`. La « variante » de 4.1 part des déclarations de `New` écrites à la main et traverse leurs auxiliaires (une preuve `New.x` qui cite `New.x._proof_1` qui cite `Lib.y` compte comme `New.x` cite `Lib.y`). Grand dossier de Mathlib : le deuxième composant du module.

### 4.1 Du neuf vers le fond

```
  déclarations de Lib, écrites à la main, citées directement par New : 4242
  par sorte : {'def': 1364, 'induct': 85, 'thm': 2732, 'ctor': 61}
  variante (déclarations de New écrites à la main, en traversant leurs auxiliaires) : 4333
  les trente plus citées (nombre de déclarations de New qui les citent directement) :
    2333  CMType.toNumberField  [thm, Lib.Adelic.Adeles.CoprimeValuation]
    1851  Shape  [induct, Lib.General.LinearAlgebra.ExtendColumns]
    1774  CMType  [induct, Lib.Adelic.Adeles.CoprimeValuation]
    1754  CMType.toIsCMField  [thm, Lib.Adelic.Adeles.CoprimeValuation]
    1729  Shape.ϱ  [def, Lib.General.LinearAlgebra.ExtendColumns]
    1581  Shape.κ  [def, Lib.General.LinearAlgebra.ExtendColumns]
    1470  FinPlace  [def, Lib.Adelic.Adeles.CoprimeValuation]
    1392  Shape.fintypeIndex  [def, Lib.General.LinearAlgebra.ExtendColumns]
    1387  Shape.MiddleIndex  [def, Lib.General.LinearAlgebra.ExtendColumns]
    1313  Shape.BesselIndex  [def, Lib.General.LinearAlgebra.ExtendColumns]
    1101  𝔸f  [def, Lib.Adelic.Adeles.CoprimeValuation]
    1005  U  [def, Lib.General.Groups.ValuationPair]
     879  ThePrime  [induct, Lib.General.Algebra.AdicRingHomExt]
     854  ThePrime.toFact  [thm, Lib.General.Algebra.AdicRingHomExt]
     828  Gf  [def, Lib.Adelic.Unitary.SpaceDefs]
     781  instMulOneClassSubtypeMemSubgroup_lib  [def, Lib.General.LinearAlgebra.Base]
     756  Shape.Form.splitGram  [def, Lib.General.LinearAlgebra.ExtendColumns]
     755  instStarRing𝔸f  [def, Lib.Adelic.Adeles.AdeleTopology]
     738  ResField  [def, Lib.Adelic.Adeles.CoprimeValuation]
     732  instGroupGf  [def, Lib.Adelic.Unitary.SpaceDefs]
     718  instFieldResField  [def, Lib.Adelic.Adeles.CoprimeValuation]
     707  Shape.Form.G  [def, Lib.General.LinearAlgebra.ExtendColumns]
     589  Shape.Form  [def, Lib.General.LinearAlgebra.ExtendColumns]
     573  Space  [induct, Lib.Adelic.Unitary.SpaceDefs]
     558  GroupOverGp  [induct, Lib.PadicHodge.Crystalline.Defs]
     525  Lift.KummerChart  [induct, Lib.PadicHodge.WachKisin.KummerChartExists]
     453  SubmoduleElem  [def, Lib.General.LinearAlgebra.Base]
     442  stdSpace  [def, Lib.Adelic.Unitary.SpaceDefs]
     400  SplitIndex  [def, Lib.General.LinearAlgebra.ExtendColumns]
     384  𝔸  [def, Lib.Adelic.Adeles.CoprimeValuation]
```

Comparé, sans conclure, aux 867 résultats cités du texte pour humains : 4 242 ici, avec une autre notion de « citer ».

### 4.2 Du dépôt vers Mathlib

```
  cité par Lib : 28469 constantes extérieures, dont Mathlib 26540 ; autres dépendances : {'Init': 1908, 'Batteries': 19, 'Aesop': 1, 'Std': 1}
  par sorte (Mathlib) : {'def': 6863, 'thm': 18590, 'induct': 710, 'ctor': 370, 'rec': 7}
  cité par New : 15292 constantes extérieures, dont Mathlib 13547 ; autres dépendances : {'Init': 1722, 'Batteries': 21, 'Aesop': 1, 'Std': 1}
  par sorte (Mathlib) : {'def': 3551, 'thm': 9514, 'induct': 372, 'ctor': 110}
  cité par TOUT : 31528 constantes extérieures, dont Mathlib 29302 ; autres dépendances : {'Init': 2201, 'Batteries': 23, 'Aesop': 1, 'Std': 1}
  Mathlib par grand dossier :
      8138  Mathlib.Algebra
      3189  Mathlib.RingTheory
      2589  Mathlib.Data
      2554  Mathlib.Analysis
      2508  Mathlib.Topology
      1950  Mathlib.LinearAlgebra
      1482  Mathlib.MeasureTheory
      1291  Mathlib.CategoryTheory
      1214  Mathlib.Order
       866  Mathlib.NumberTheory
       810  Mathlib.Basic
       677  Mathlib.GroupTheory
       536  Mathlib.AlgebraicGeometry
       390  Mathlib.Logic
       382  Mathlib.FieldTheory
       346  Mathlib.Tactic
       106  Mathlib.SetTheory
        98  Mathlib.RepresentationTheory
        48  Mathlib.Dynamics
        48  Mathlib.Geometry
        40  Mathlib.Probability
        22  Mathlib.Combinatorics
         9  Mathlib.AlgebraicTopology
         5  Mathlib.Lean
         2  Mathlib.Computability
         1  Mathlib.Control
         1  Mathlib.ModelTheory
  les trente constantes de Mathlib les plus citées (nombre de déclarations du dépôt qui les citent) :
    19469  CommSemiring.toSemiring  [def, Mathlib.Algebra.Ring.Defs]
    15768  CommRing.toCommSemiring  [def, Mathlib.Algebra.Ring.Defs]
    14706  DFunLike.coe  [def, Mathlib.Basic.FunLike.Basic]
    13941  SetLike.instMembership  [def, Mathlib.Basic.SetLike.Basic]
    12825  Semiring.toMonoid  [def, Mathlib.Algebra.Ring.Defs]
    12480  Semiring.toNonAssocSemiring  [def, Mathlib.Algebra.Ring.Defs]
    10781  Field  [induct, Mathlib.Algebra.Field.Defs]
    10745  Complex  [induct, Mathlib.Basic.Complex.Basic]
    10275  Field.toSemifield  [def, Mathlib.Algebra.Field.Defs]
     9953  CommRing.toRing  [def, Mathlib.Algebra.Ring.Defs]
     9240  Fintype  [induct, Mathlib.Data.Fintype.Defs]
     9130  AddMonoid.toAddZeroClass  [def, Mathlib.Algebra.Group.Monoid]
     9108  MulOneClass.toMulOne  [def, Mathlib.Algebra.Group.Monoid]
     9101  Semifield.toCommSemiring  [def, Mathlib.Algebra.Field.Defs]
     8893  Matrix  [def, Mathlib.LinearAlgebra.Matrix.Defs]
     8619  Distrib.toMul  [def, Mathlib.Algebra.Ring.Defs]
     8605  MulZeroClass.toZero  [def, Mathlib.Algebra.GroupWithZero.Defs]
     8524  Classical.decEq  [def, Mathlib.Basic.Logic.Basic]
     8388  AddZeroClass.toAddZero  [def, Mathlib.Algebra.Group.Monoid]
     8318  AddCommGroup.toAddGroup  [def, Mathlib.Algebra.Group.Defs]
     8127  Units  [induct, Mathlib.Algebra.Group.Units.Defs]
     7868  AddGroup.toSubNegMonoid  [def, Mathlib.Algebra.Group.Defs]
     7819  AddCommMonoid.toAddMonoid  [def, Mathlib.Algebra.Group.Monoid]
     7719  Semiring.toAddCommMonoid  [def, Mathlib.Algebra.Ring.Defs]
     7471  Ring.toAddGroupWithOne  [def, Mathlib.Algebra.Ring.Defs]
     7423  instDistribOfSemiring  [def, Mathlib.Algebra.Ring.Defs]
     7385  AddGroupWithOne.toAddMonoidWithOne  [def, Mathlib.Data.Int.Cast.Defs]
     7289  Monoid.toMulOneClass  [def, Mathlib.Algebra.Group.Monoid]
     6945  NonUnitalCommRing.toNonUnitalNonAssocCommRing  [def, Mathlib.Algebra.Ring.Defs]
     6941  Complex.instSemiring  [def, Mathlib.Basic.Complex.Basic]
  par sorte (Mathlib) : {'def': 7197, 'thm': 20986, 'induct': 734, 'ctor': 378, 'rec': 7}
```

### 4.3 Dans l'autre sens

```
  citations Lib → New : 77 ; déclarations de Lib concernées : 74
  cibles écrites à la main : 0 ; cibles auxiliaires : 77
  formes des cibles : {'_simp_N': 59, '.eq_N': 18}
    Lift.Chart.z_dvd_of_dvd_E_pow_mul → NeZero.ne._simp_3
    pairWeil_boxProd_target → Matrix.ext_iff._simp_2
    Lift.card_flatFq → NeZero.ne._simp_2
    theta_boxProd_target → Matrix.ext_iff._simp_2
    Lift.KummerChart.not_frobE_dvd_frobE_of_ne → NeZero.ne._simp_4
    exists_model → QuotientGroup.eq._simp_2
    Space.omega_mem_finitePart → AddMemClass.add_mem._simp_1
    exists_eq_formReflection → Matrix.dotProduct_mulVec._simp_1
    galRep_of_parahoric_type → Finset.prod_eq_zero_iff._simp_3
    exists_analytic_path → MulMemClass.mul_mem._simp_1
```

Attendu : zéro. Obtenu : 77 citations, de 74 déclarations de `Lib`, toutes vers des **auxiliaires** (59 de forme `_simp_N`, 18 de forme `.eq_N`), aucune vers une déclaration de `New` écrite à la main. Contrôle fait à côté : aucun fichier de `grh-compact/src/Lib/` ne contient de ligne qui commence par `import New` (`grep -rl -E '^import New'` : 0 fichier). Ces auxiliaires portent souvent un nom de Mathlib (`NeZero.ne._simp_3`, `Matrix.ext_iff._simp_2`), mais `getModuleIdxFor?` les range dans un module de `New`. C'est montré, pas expliqué.

## 7. Étape 5 : la forme

### 5.1 Les appuis directs

Citées directement par `New.grh`, déclarations du dépôt : 26, dont des auxiliaires de `New.grh` lui-même. Liste brute :

```
['Parameters.d', 'eventually_primeError_le_rpow', 'Parameters.N₀', 'instFactPrimeValNat_lib', 'New.grh._simp_1_16', 'New.grh._proof_1_5', 'entireL.eq_1', 'primeError', 'New.grh._simp_1_14', 'New.grh._proof_1_19', 'Parameters', 'Parameters.mk', 'RiemannZetaZerosOnLine._proof_1', 'New.grh._proof_1_8', 'New.grh._simp_1_13', 'towerDeg', 'DirichletLNonvanishingRightOfHalf', 'Parameters.coprime_N₁_d', 'NeZero.ne._simp_1', 'New.grh._proof_1_11', 'entireL_ne_zero_of_primeError_le', 'New.grh._proof_1_12', 'PrimeSevenModEight.mod_eight', 'Parameters.instHeegD', 'New.grh._simp_1_15', 'entireL']
```

En traversant les auxiliaires et en ne gardant que les déclarations écrites à la main : 14. Énoncés (`#check`, aucun ne dépasse quinze lignes) et modules :

```
DirichletLNonvanishingRightOfHalf : Prop
DirichletLNonvanishingRightOfHalf : module Statements
Parameters : Type
Parameters : module New.Data.Different
Parameters.N₀ : Parameters → ℕ
Parameters.N₀ : module New.Data.Different
Parameters.coprime_N₁_d : ∀ (P : Parameters) (s : ℕ), (P.N₁ s).Coprime P.d
Parameters.coprime_N₁_d : module New.Data.Different
Parameters.d : Parameters → ℕ
Parameters.d : module New.Data.Different
Parameters.instHeegD : ∀ (P : Parameters), PrimeSevenModEight P.d
Parameters.instHeegD : module New.Data.Different
Parameters.mk : (N₀ d : ℕ) → 18480 ∣ N₀ → Nat.Prime d → N₀ ∣ 2 * (d + 1) ∧ ¬N₀ ∣ d + 1 → Parameters
Parameters.mk : module New.Data.Different
@PrimeSevenModEight.mod_eight : ∀ {d : ℕ} [self : PrimeSevenModEight d], d % 8 = 7
PrimeSevenModEight.mod_eight : module Lib.General.NumberTheory.QuadField
@entireL : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ
entireL : module Lib.General.NumberTheory.QuadField
@entireL_ne_zero_of_primeError_le : ∀ {M : ℕ} [inst : NeZero M] {a : ZMod M} {β : ℝ},
  1 / 2 < β →
    IsUnit a →
      (∀ (d : Nat.Primes),
          ↑↑d = a → (↑d % 8 = 7 ∧ M.Coprime ↑d) ∧ ∀ᶠ (x : ℝ) in Filter.atTop, primeError (↑d) M x ≤ x ^ (β - 1)) →
        ∀ (ρ : ℂ), β < ρ.re → ∀ (χ : DirichletCharacter ℂ M), entireL χ ρ ≠ 0
entireL_ne_zero_of_primeError_le : module New.Endgame.OneSidedCriterion
eventually_primeError_le_rpow : ∀ (P : Parameters) {ε : ℝ},
  0 < ε / 6 ∧ ε < 1 / 100 → ∀ᶠ (x : ℝ) in Filter.atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1)
eventually_primeError_le_rpow : module New.Main
instFactPrimeValNat_lib : ∀ (d : Nat.Primes), Fact (Nat.Prime ↑d)
instFactPrimeValNat_lib : module Lib.General.NumberTheory.QuadField
primeError : (d : ℕ) → [Fact (Nat.Prime d)] → (M : ℕ) → [NeZero M] → ℝ → ℝ
primeError : module New.Endgame.PrimeError
towerDeg : ℕ → ℕ
towerDeg : module New.Data.Different
code 0 durée 17 s
```

### 5.2 et 5.3 La plus longue chaîne et les étages

Règle : graphe des déclarations du dépôt écrites à la main et atteintes par `New.grh` ; A → B si A cite B directement, ou à travers des auxiliaires. Les cycles (un type et ses constructeurs, des définitions mutuelles) sont réduits : chaque composante fortement connexe compte pour un. Plus long chemin calculé sur le graphe réduit ; les étages sont la distance la plus courte depuis `New.grh`.

```
  déclarations à la main atteintes : 12547 ; composantes : 12295 ; plus grande composante : 3 ; composantes de taille > 1 : 251
  plus long chemin depuis New.grh : 97 déclarations, soit 96 citations (une composante compte pour une déclaration)
      0  New.grh  [thm, New.Main]
      1  eventually_primeError_le_rpow  [thm, New.Main]
      2  star_inequality  [thm, New.Main]
      3  Data.integral_forms_long  [thm, New.Endgame.LongForms]
      4  Data.heightLe_volume_ratio_sq  [thm, New.Endgame.LongForms]
      5  Data.heightLe_liftVolume_ratio  [thm, New.Rows.LiftVolumeHeight]
      6  exists_comparison_forms  [thm, New.Rows.ComparisonForms]
      7  Data.finrank_rows_ne_zero  [thm, New.Filling.FillingTheorem]
      8  Data.ramifiedColumns_fill_rows  [thm, New.Filling.FillingTheorem]
      9  Data.finrank_rows_le_mass  [thm, New.Filling.RowDimension]
     10  Data.finrank_rows_eq_finrank_goodForms  [thm, New.Trace.GoodFormTransfer]
     11  Data.hasRigidLabels_spaceY_zero  [thm, New.Trace.LabelRigidity]
     12  Data.iotaAtLevel_injective  [thm, New.Exchange.ChainNorms]
     13  Data.inner_iotaAtLevel  [thm, New.Exchange.ChainNorms]
     14  Data.iotaAtLevel  [def, New.Seesaw.GradingsOfY]
     15  Data.algFormRep_iota  [thm, New.Seesaw.GradingsOfY]
     16  Data.ι  [def, New.Seesaw.GradingsOfY]
     17  Data.liftChainY  [def, New.Seesaw.GradingsOfY]
     18  Data.liftY  [def, New.Seesaw.GradingsOfY]
     19  Data.datumY  [def, New.Seesaw.GradingsOfY]
     20  Data.upsilonY  [def, New.Seesaw.GradingsOfY]
     21  Data.spaceY  [def, New.Trace.GoodIdempotent]
     22  Data.exists_spaceY  [thm, New.Trace.GoodIdempotent]
     23  Data.piIdele_spec  [thm, New.Trace.GoodIdempotent]
     24  Data.isSplitLevel_piPlaces  [thm, New.Columns.ColumnDefs]
     25  Data.mem_piPlaces  [thm, New.Columns.ColumnDefs]
     26  Data.piPlaces  [def, New.Columns.ColumnDefs]
     27  Data.π_ne_zero  [thm, New.Columns.ColumnDefs]
     28  Data.π  [def, New.Seesaw.IndexTypes]
     29  Data.exists_pi_mul_star  [thm, New.Seesaw.IndexTypes]
     30  Data.instFactPrimeN  [thm, New.Seesaw.IndexTypes]
     31  Data.N_prime  [thm, New.Seesaw.IndexTypes]
     32  Data.N  [def, New.Seesaw.IndexTypes]
     33  Data.logLevelTarget_mem_Icc  [thm, New.Seesaw.IndexTypes]
     34  Data.instHasLogBoundNominalWeightHAddRealLogBIteEqBoolTrueOfNatNegLogX₁  [thm, New.Data.Weights]
     35  Data.nominalWeight_mem_Icc  [thm, New.Data.Weights]
     36  Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat  [thm, New.Data.Magnitudes]
     37  Data.roundUp_mem_Icc  [thm, New.Data.Magnitudes]
     38  Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB  [thm, New.Data.Magnitudes]
     39  Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue  [thm, New.Data.Magnitudes]
     40  Data.HasLogBound.of_mem_Icc  [thm, New.Data.Magnitudes]
     41  Data.HasLogLower  [def, New.Data.Magnitudes]
     42  Data.HasLogBound  [induct, New.Data.Magnitudes]  (composante de 2)
     43  Data  [induct, New.Data.AdmissibleData]  (composante de 2)
     44  Parameters.c  [def, New.Data.AdmissibleData]
     45  Parameters.exists_isJetConjugate_generator  [thm, New.Curve.ConjugateGenerator]
     46  Parameters.exists_finitePart_of_isTightFrame  [thm, New.Curve.FrameSections]
     47  Space.jetSeries_eq_prod  [thm, New.Curve.FrameSections]
     48  Space.taylor_line_eq_subst_jetSeries  [thm, New.Curve.FrameSections]
     49  Space.projReal_of_mem_finitePart  [thm, Lib.Weil.Construction.FinitePart]
     50  Space.projReal_vacElem  [thm, Lib.Weil.Construction.Projections]
     51  Space.projOn_vacElem  [thm, Lib.Weil.Construction.Projections]
     52  Space.finHeisOp_vacElem  [thm, Lib.Weil.Construction.Projections]
     53  Space.finHeisOp_projOn  [thm, Lib.Weil.Construction.Projections]
     54  Space.finHeisOp_add  [thm, Lib.Weil.Construction.Projections]
     55  Space.finHeisOp_finHeisOp  [thm, Lib.Weil.Construction.Projections]
     56  Space.rho_finVec  [thm, Lib.Weil.Construction.Projections]
     57  Space.heisRep_right_rho  [thm, Lib.Weil.Construction.Projections]
     58  Space.ϱ  [def, Lib.Weil.Construction.PairDefs]
     59  Space.heisRep  [def, Lib.Weil.Construction.PairDefs]
     60  instNormedSpaceComplex𝒮  [def, Lib.Weil.Construction.PairDefs]
     61  instNormedAddCommGroup𝒮  [def, Lib.Weil.Construction.PairDefs]
     62  𝒮  [def, Lib.Weil.Construction.PairDefs]
     63  isVacuum_vacuumFn  [thm, Lib.Weil.Construction.ThetaFunctional]
     64  vacuumMeasure  [def, Lib.Weil.Construction.ThetaFunctional]
     65  adelicSum  [def, Lib.Weil.MixedModel.AdelicSum]
     66  stdLattice.isVacuum_finVac  [thm, Lib.Weil.Construction.FiniteVacuum]
     67  stdLattice.semichar_mul_self  [thm, Lib.Weil.Construction.FiniteVacuum]
     68  stdLattice.finVac_add  [thm, Lib.Weil.Construction.FiniteVacuum]
     69  stdLattice.semichar_add  [thm, Lib.Weil.Construction.FiniteVacuum]
     70  stdLattice.finHeis  [def, Lib.Weil.Construction.FiniteHeisenberg]
     71  stdLattice.psi₀_congr  [thm, Lib.Weil.Construction.FiniteHeisenberg]
     72  stdLattice.psi₀_eq_one_of_mem  [thm, Lib.Weil.Construction.FiniteHeisenberg]
     73  stdLattice.forall_psi₀_mul_eq_one_iff  [thm, Lib.Weil.Construction.FiniteHeisenberg]
     74  stdLattice.psi₀  [def, Lib.Weil.Construction.FiniteHeisenberg]
     75  WeilData.α  [def, Lib.General.NumberTheory.UpsilonValues]
     76  WeilData  [induct, Lib.General.NumberTheory.UpsilonValues]  (composante de 2)
     77  SplittingChar.υ  [def, Lib.General.NumberTheory.UpsilonValues]
     78  SplittingChar  [induct, Lib.General.NumberTheory.UpsilonValues]  (composante de 2)
     79  instStarRing𝔸f  [def, Lib.Adelic.Adeles.AdeleTopology]
     80  instPolishSpace𝔸f  [thm, Lib.Adelic.Adeles.AdeleTopology]
     81  denseRange_algebraMap_finAdele  [thm, Lib.Adelic.Adeles.AdeleTopology]
     82  dense_Ô  [thm, Lib.Adelic.Adeles.AdeleTopology]
     83  mem_nhds_zero_finAdele_iff  [thm, Lib.Adelic.Adeles.AdeleTopology]
     84  exists_natCast_smul_mem_of_isCompact  [thm, Lib.Adelic.Adeles.AdeleTopology]
     85  isCompact_Ô  [thm, Lib.Adelic.Adeles.AdeleTopology]
     86  compactSpace_LocInt  [thm, Lib.Adelic.Adeles.AdeleTopology]
     87  instProperSpaceLocField  [thm, Lib.Adelic.Adeles.AdeleTopology]
     88  instFiniteResField  [thm, Lib.Adelic.Adeles.AdeleTopology]
     89  card_ResField  [thm, Lib.Adelic.Adeles.AdeleTopology]
     90  algebraMap_ResField_eq_zero  [thm, Lib.Adelic.Adeles.AdeleTopology]
     91  instAlgebraRingOfIntegersResField  [def, Lib.Adelic.Adeles.CoprimeValuation]
     92  instFieldResField  [def, Lib.Adelic.Adeles.CoprimeValuation]
     93  ResField  [def, Lib.Adelic.Adeles.CoprimeValuation]
     94  instIsLocalRingSubtypeAdicCompletionRingOfIntegersMemValuationSubringLocInt  [thm, Lib.Adelic.Adeles.CoprimeValuation]
     95  LocInt  [def, Lib.Adelic.Adeles.CoprimeValuation]
     96  FinPlace  [def, Lib.Adelic.Adeles.CoprimeValuation]
  étages (distance la plus courte depuis New.grh, déclarations à la main) :
    dist     Lib     New    MainStatements   total
       0       0       1       0       0       1
       1       3      10       0       1      14
       2      10      66       0       0      76
       3      56      86       0       0     142
       4     270     145       0       0     415
       5     541     299       0       0     840
       6    1016     528       0       0    1544
       7    1516     625       0       0    2141
       8    1621     550       0       0    2171
       9    1048     282       0       0    1330
      10     629     170       0       0     799
      11     611     148       0       0     759
      12     848     101       0       0     949
      13     641      57       0       0     698
      14     355      16       0       0     371
      15     174       1       0       0     175
      16      91       0       0       0      91
      17      28       0       0       0      28
      18       3       0       0       0       3
```

## 8. Étape 6 : où est le poids

Mesure : nombre de constantes distinctes (du dépôt, de Mathlib ou de Lean) citées dans la preuve d'un théorème du dépôt (`Expr.getUsedConstants` sur le terme de preuve).

```
     1889  classSum_norm_eq  [Lib.SiegelWeil.OneVector.OneVector, main, atteint]
     1674  Data.depth_indicator_jet  [New.Rows.GluedFormTheta, main, atteint]
     1658  exists_constant_term_thetaLarge  [Lib.SiegelWeil.Tower.LargeSideConstantTerm, main, atteint]
     1615  siegel_weil  [Lib.SiegelWeil.Formula.SiegelWeilFormula, main, atteint]
     1553  denominatorLe_rowBudget  [New.Selmer.DenominatorBound, main, atteint]
     1495  Data.exists_fNatural_approx  [New.Rows.NaturalFormNear, main, atteint]
     1469  period_eq_zero  [Lib.Shimura.ComplexTheta.PeriodVanishing, main, atteint]
     1431  centreCoeff_eq_zero_of_not_negative  [New.Exchange.NonnegativeVanishing, main, atteint]
     1429  Data.lineMultiplier_integral_and_small  [New.Rows.LineArithmetic, main, atteint]
     1419  exists_unfold_constant_term  [Lib.SiegelWeil.Tower.ConstantTerm, main, atteint]
     1414  Filling.tsum_schurIntegral_le  [New.Filling.ThinClasses, main, atteint]
     1413  stdExchange_of_periods  [New.Exchange.LowRankIdentity, main, atteint]
     1412  exists_rep_of_cuspidal_type  [Lib.GaloisRep.Main.SeedRepresentation, main, atteint]
     1403  Orbital.exists_laurent_orbital_integral  [Lib.DiscreteSeries.Character.FormalDegree, main, atteint]
     1394  norm_poincare_period_sub_le  [New.DiscreteSeries.RestrictionLemma, main, atteint]
     1378  Filling.lintegral_classCutoff_eq_unipCovolume  [New.Filling.UnipotentCovolume, main, atteint]
     1378  exists_torusModel  [Lib.Shimura.Uniformisation.LiftedIsogenies, main, atteint]
     1377  hasBandLimits_of_isCutBessel  [New.RealPlace.BandLimits, main, atteint]
     1348  Filling.IsFillingLevel.siegel_sum_le_lintegral_quadric  [New.Filling.FiniteSystem, main, atteint]
     1341  exists_theta_lift_heckePoly  [Lib.GaloisRep.EvenRank.ThetaLift, main, atteint]
```

## 9. Les programmes

### `compter_lignes.py` (hors conteneur, lecture seule)

```python
"""Compte les lignes des fichiers .lean (lecture seule, sans lancer lake ni lean).
Règle : ligne vide = seulement des blancs. Ligne de commentaire = non vide, et tout ce qui
n'est pas blanc est dans un commentaire (`--` jusqu'au bout de la ligne ; blocs `/- … -/`
emboîtables, dont `/-- … -/` et `/-! … -/`). Toute autre ligne est du code (une ligne qui porte
du code et un commentaire compte comme du code). Les chaînes "…" sont suivies pour qu'un `--`
ou un `/-` écrit dans une chaîne ne compte pas comme un commentaire.
Usage : compter_lignes.py <racine src> [sortie.json]"""
import os, sys, json
from collections import defaultdict

def classer(texte):
    vides = comm = code = 0
    prof = 0          # profondeur des blocs /- -/
    chaine = False
    for ligne in texte.split("\n"):
        a_code = a_comm = False
        i, n = 0, len(ligne)
        while i < n:
            c = ligne[i]; d = ligne[i:i+2]
            if prof > 0:
                a_comm = True
                if d == "/-": prof += 1; i += 2; continue
                if d == "-/": prof -= 1; i += 2; continue
                i += 1; continue
            if chaine:
                a_code = True
                if c == "\\": i += 2; continue
                if c == '"': chaine = False
                i += 1; continue
            if d == "--": a_comm = True; break
            if d == "/-": prof = 1; a_comm = True; i += 2; continue
            if c == '"': chaine = True; a_code = True; i += 1; continue
            if not c.isspace(): a_code = True
            i += 1
        if a_code: code += 1
        elif a_comm: comm += 1
        elif ligne.strip() == "": vides += 1
        else: code += 1
    return vides, comm, code

racine = sys.argv[1]
par_dossier = defaultdict(lambda: [0, 0, 0, 0, 0])  # fichiers, lignes, vides, commentaires, code
par_fichier = {}
for dp, dn, fn in os.walk(racine):
    dn[:] = [x for x in dn if x != ".lake"]
    for f in fn:
        if not f.endswith(".lean"): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, racine)
        t = open(p, encoding="utf-8").read()
        nl = len(t.split("\n")) - (1 if t.endswith("\n") else 0)
        v, cm, cd = classer(t)
        if t.endswith("\n"): v -= 1   # la ligne fantôme après le dernier saut de ligne
        haut = rel.split(os.sep)[0]
        par_fichier[rel] = (nl, v, cm, cd)
        s = par_dossier[haut]; s[0] += 1; s[1] += nl; s[2] += v; s[3] += cm; s[4] += cd
tot = [sum(x[i] for x in par_dossier.values()) for i in range(5)]
print(f"{'dossier':<20}{'fichiers':>9}{'lignes':>9}{'vides':>9}{'comment.':>9}{'code':>9}")
for k in sorted(par_dossier):
    print(f"{k:<20}" + "".join(f"{x:>9}" for x in par_dossier[k]))
print(f"{'TOTAL':<20}" + "".join(f"{x:>9}" for x in tot))
if len(sys.argv) > 2:
    json.dump(par_fichier, open(sys.argv[2], "w"), ensure_ascii=False)
```

### `Graphe.lean` (dans le conteneur ; écrit `graphe.tsv` dans le dossier d'appoint)

```lean
import Main
open Lean Elab Command

/-- Racine du module d'une constante (`none` si déclarée dans ce fichier). -/
def moduleDe (env : Environment) (n : Name) : Option Name :=
  (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!

def duDepot (m : Name) : Bool :=
  match m.components with
  | r :: _ => r == `Lib || r == `New || r == `Main || r == `Statements
  | [] => false

def sorte : ConstantInfo → String
  | .defnInfo _ => "def" | .thmInfo _ => "thm" | .inductInfo _ => "induct"
  | .ctorInfo _ => "ctor" | .recInfo _ => "rec" | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot"

/-- Ce que cite une déclaration : son type et son corps (preuves comprises) ;
un type inductif cite aussi ses constructeurs, un constructeur ou un récurseur son type. -/
def citees (ci : ConstantInfo) : NameSet := Id.run do
  let mut s : NameSet := {}
  for c in ci.type.getUsedConstants do s := s.insert c
  match ci with
  | .defnInfo d => for c in d.value.getUsedConstants do s := s.insert c
  | .thmInfo d => for c in d.value.getUsedConstants do s := s.insert c
  | .opaqueInfo d => for c in d.value.getUsedConstants do s := s.insert c
  | .inductInfo d => for c in d.ctors do s := s.insert c
  | .ctorInfo d => s := s.insert d.induct
  | .recInfo d => for c in d.all do s := s.insert c
  | _ => pure ()
  return s.erase ci.name

/-- Nombre de constantes distinctes citées dans la seule preuve (pour l'étape 6). -/
def taillePreuve : ConstantInfo → Nat
  | .thmInfo d => d.value.getUsedConstants.toList.eraseDups.length
  | _ => 0

elab "#graphe " : command => do
  let env ← getEnv
  let h ← IO.FS.Handle.mk "graphe.tsv" .write
  let mut ext : NameSet := {}
  let mut n : Nat := 0
  for (nom, ci) in env.constants.toList do
    let some m := moduleDe env nom | continue
    unless duDepot m do continue
    let main ← liftCoreM <| (Lean.findDeclarationRanges? nom : CoreM _)
    let cs := citees ci
    let cites := cs.toList.map toString
    for c in cs do
      if let some mc := moduleDe env c then
        unless duDepot mc do ext := ext.insert c
    h.putStrLn s!"D\t{nom}\t{m}\t{sorte ci}\t{if main.isSome then 1 else 0}\t{taillePreuve ci}\t{String.intercalate "\x1f" cites}"
    n := n + 1
  for c in ext do
    let m := (moduleDe env c).getD `inconnu
    let k := match env.find? c with | some ci => sorte ci | none => "?"
    h.putStrLn s!"X\t{c}\t{m}\t{k}"
  logInfo m!"déclarations du dépôt : {n} ; constantes extérieures citées : {ext.size}"

#graphe
```

### `analyse.py` (hors conteneur, lecture seule de `graphe.tsv` et des comptes de lignes)

```python
"""Comptes des étapes 2 à 6 à partir de graphe.tsv (produit par Graphe.lean dans le conteneur).
Lecture seule ; ne lance ni lake ni lean. Usage : analyse.py graphe.tsv lignes_compact.json"""
import sys, json, random
from collections import defaultdict, Counter, deque
# Règle « écrite à la main » : une position dans la source (findDeclarationRanges?) ET un dernier
# composant qui n'est pas celui d'un récurseur ou d'un noConfusion fabriqué par Lean pour chaque type.
AUTO = {"rec", "recOn", "casesOn", "noConfusion", "noConfusionType", "below", "brecOn", "binductionOn", "ibelow"}
G = sys.argv[1]; L = json.load(open(sys.argv[2]))
D = {}; X = {}
for l in open(G, encoding="utf-8"):
    p = l.rstrip("\n").split("\t")
    if p[0] == "D":
        dern = p[1].split(".")[-1]
        D[p[1]] = dict(mod=p[2], k=p[3], pos=p[4] == "1", main=p[4] == "1" and dern not in AUTO, taille=int(p[5]),
                       cites=[c for c in p[6].split("\x1f") if c] if len(p) > 6 else [])
    else:
        X[p[1]] = dict(mod=p[2], k=p[3])
haut = lambda n: D[n]["mod"].split(".")[0]
fich = lambda n: D[n]["mod"].replace(".", "/") + ".lean"
SORTES = ["def", "thm", "induct", "ctor", "rec", "opaque", "axiom", "quot"]
HAUTS = ["Lib", "New", "Main", "Statements"]
def P(*a): print(*a)
def titre(t): P("\n### " + t)

titre("Étape 2 : déclarations du dépôt")
P("règle : constante de l'environnement dont le module commence par Lib, New, Main ou Statements ;")
P("        « à la main » = Lean.findDeclarationRanges? donne une position dans la source.")
P("        « main » = position dans la source, sans les récurseurs et noConfusion fabriqués (AUTO).")
P(f"{'dossier':<11}{'total':>7}{'pos.':>7}{'main':>7}{'auxil.':>7} | " + " ".join(f"{s:>7}" for s in SORTES) + " | main par sorte")
for h in HAUTS + ["TOTAL"]:
    ns = [n for n in D if h == "TOTAL" or haut(n) == h]
    c = Counter(D[n]["k"] for n in ns); m = sum(D[n]["main"] for n in ns); po = sum(D[n]["pos"] for n in ns)
    cm = Counter(D[n]["k"] for n in ns if D[n]["main"])
    P(f"{h:<11}{len(ns):>7}{po:>7}{m:>7}{len(ns)-m:>7} | " + " ".join(f"{c[s]:>7}" for s in SORTES) + " | " + " ".join(f"{s}={cm[s]}" for s in SORTES if cm[s]))
titre("Étape 2 : auxiliaires, par forme du dernier composant (les 12 plus fréquentes)")
aux = Counter()
for n, d in D.items():
    if not d["main"]:
        last = n.split(".")[-1]
        import re
        aux[re.sub(r"_\d+$", "_N", re.sub(r"\d+", "N", last)) if last.startswith("_") or last[:1].islower() and "_" in last[:6] else ("(" + d["k"] + ") " + re.sub(r"\d+", "N", last))] += 1
for k, v in aux.most_common(12): P(f"  {v:>6}  {k}")

def atteint(dep):
    vu = {dep}; f = deque([dep])
    while f:
        n = f.popleft()
        for c in D[n]["cites"]:
            if c in D and c not in vu: vu.add(c); f.append(c)
    return vu
R = atteint("New.grh"); RH = atteint("riemannHypothesis")
titre("Étape 3 : ce qu'atteint New.grh (type et corps, preuves comprises ; déclarations du dépôt seulement)")
P(f"{'dossier':<11}{'atteintes':>10}{'/ total':>8}{'main att.':>10}{'/ main':>8}")
for h in HAUTS + ["TOTAL"]:
    ns = [n for n in D if h == "TOTAL" or haut(n) == h]
    a = [n for n in ns if n in R]
    P(f"{h:<11}{len(a):>10}{len(ns):>8}{sum(D[n]['main'] for n in a):>10}{sum(D[n]['main'] for n in ns):>8}")
fichiers_tous = {f for f in L}
util = {fich(n) for n in R}
titre("Étape 3 : fichiers utilisés par New.grh (au moins une déclaration atteinte)")
P(f"{'dossier':<11}{'utilisés':>9}{'/ total':>8}{'lignes ut.':>11}{'code ut.':>9}{'lignes non':>11}{'code non':>9}")
for h in ["Lib", "New", "Main.lean", "Statements.lean", "TOTAL"]:
    fs = [f for f in fichiers_tous if h == "TOTAL" or f.split("/")[0] == h]
    u = [f for f in fs if f in util]; nu = [f for f in fs if f not in util]
    P(f"{h:<11}{len(u):>9}{len(fs):>8}{sum(L[f][0] for f in u):>11}{sum(L[f][3] for f in u):>9}{sum(L[f][0] for f in nu):>11}{sum(L[f][3] for f in nu):>9}")
manq = util - fichiers_tous
if manq: P("fichiers de module introuvables dans le compte des lignes :", sorted(manq)[:5])
titre("Étape 3 : ce qui ne sert pas à New.grh")
for h in HAUTS:
    ns = [n for n in D if haut(n) == h and n not in R]
    P(f"  {h:<11} déclarations non atteintes {len(ns):>6} (dont à la main {sum(D[n]['main'] for n in ns)}) ; fichiers sans aucune déclaration atteinte {len([f for f in fichiers_tous if f.split('/')[0].replace('.lean','') == h and f not in util])}")
random.seed(0)
pool = sorted(n for n in D if n not in R and D[n]["main"])
P("  vingt noms pris au hasard parmi les déclarations écrites à la main non atteintes (random.seed(0)) :")
for n in random.sample(pool, min(20, len(pool))): P(f"    {n}  [{D[n]['k']}, {D[n]['mod']}]")
titre("Étape 3 : ce que riemannHypothesis atteint de plus que New.grh")
plus = sorted(RH - R)
P(f"  {len(RH)} atteintes par riemannHypothesis ; {len(plus)} de plus que New.grh :")
for n in plus[:60]: P(f"    {n}  [{D[n]['k']}, {D[n]['mod']}, {'main' if D[n]['main'] else 'aux'}]")
moins = R - RH
P(f"  atteintes par New.grh mais pas par riemannHypothesis : {len(moins)}")

titre("Étape 4.1 : du neuf vers le fond (dans ce qu'atteint New.grh ; citation directe)")
citants = defaultdict(set)
for n in R:
    if haut(n) == "New":
        for c in D[n]["cites"]:
            if c in D and haut(c) == "Lib" and D[c]["main"]: citants[c].add(n)
P(f"  déclarations de Lib, écrites à la main, citées directement par New : {len(citants)}")
P("  par sorte :", dict(Counter(D[c]["k"] for c in citants)))
# même chose en passant par les auxiliaires de New (New.x → New.x._proof_1 → Lib.y)
def cites_eff(n, cache={}):
    if n in cache: return cache[n]
    out = set(); pile = [n]; vu = {n}
    while pile:
        a = pile.pop()
        for c in D[a]["cites"]:
            if c in D:
                if D[c]["main"]: out.add(c)
                elif c not in vu: vu.add(c); pile.append(c)
            else: out.add(c)
    cache[n] = out; return out
cit2 = defaultdict(set)
for n in R:
    if haut(n) == "New" and D[n]["main"]:
        for c in cites_eff(n):
            if c in D and haut(c) == "Lib" and D[c]["main"]: cit2[c].add(n)
P(f"  variante (déclarations de New écrites à la main, en traversant leurs auxiliaires) : {len(cit2)}")
P("  les trente plus citées (nombre de déclarations de New qui les citent directement) :")
for c, s in sorted(citants.items(), key=lambda x: (-len(x[1]), x[0]))[:30]:
    P(f"    {len(s):>4}  {c}  [{D[c]['k']}, {D[c]['mod']}]")

titre("Étape 4.2 : du dépôt vers Mathlib (dans ce qu'atteint New.grh ; citation directe)")
def ext_dossier(c):
    m = X[c]["mod"].split(".")
    return "Mathlib." + m[1] if m[0] == "Mathlib" and len(m) > 1 else m[0]
for grp in ["Lib", "New", "TOUT"]:
    s = defaultdict(set)
    for n in R:
        if grp == "TOUT" or haut(n) == grp:
            for c in D[n]["cites"]:
                if c in X: s[c].add(n)
    math = {c for c in s if X[c]["mod"].startswith("Mathlib")}
    autres = Counter(ext_dossier(c) for c in s if c not in math)
    P(f"  cité par {grp} : {len(s)} constantes extérieures, dont Mathlib {len(math)} ; autres dépendances : {dict(autres.most_common())}")
    if grp == "TOUT":
        P("  Mathlib par grand dossier :")
        for k, v in Counter(ext_dossier(c) for c in math).most_common(): P(f"    {v:>6}  {k}")
        P("  les trente constantes de Mathlib les plus citées (nombre de déclarations du dépôt qui les citent) :")
        for c, ss in sorted(((c, s[c]) for c in math), key=lambda x: (-len(x[1]), x[0]))[:30]:
            P(f"    {len(ss):>5}  {c}  [{X[c]['k']}, {X[c]['mod']}]")
    P("  par sorte (Mathlib) :", dict(Counter(X[c]["k"] for c in math)))

titre("Étape 4.3 : Lib qui cite New (toutes les déclarations du dépôt)")
lnew = [(n, c) for n in D if haut(n) == "Lib" for c in D[n]["cites"] if c in D and haut(c) == "New"]
P(f"  citations Lib → New : {len(lnew)} ; déclarations de Lib concernées : {len({a for a, _ in lnew})}")
P("  cibles écrites à la main : %d ; cibles auxiliaires : %d" % (sum(D[b]["main"] for _, b in lnew), sum(not D[b]["main"] for _, b in lnew)))
P("  formes des cibles :", dict(Counter(("_simp_N" if "._simp_" in b else ".eq_N" if ".eq_" in b else "autre") for _, b in lnew)))
for a, b in lnew[:10]: P(f"    {a} → {b}")

titre("Étape 5.1 : appuis directs de New.grh (déclarations du dépôt citées directement)")
ap = [c for c in D["New.grh"]["cites"] if c in D]
P(f"  {len(ap)} :", ap)
ap2 = sorted(c for c in cites_eff("New.grh") if c in D)
P(f"  en traversant les auxiliaires de New.grh : {len(ap2)}")
json.dump(ap2, open("appuis.json", "w"))

titre("Étape 5.2 et 5.3 : graphe des déclarations écrites à la main (auxiliaires traversées)")
M = {n for n in R if D[n]["main"]}
succ = {n: sorted(c for c in cites_eff(n) if c in M) for n in M}
# composantes fortement connexes (Tarjan, itératif), puis plus long chemin en nombre de déclarations
idx = {}; low = {}; on = set(); st = []; comp = {}; ncomp = 0; i = 0
for s0 in sorted(M):
    if s0 in idx: continue
    work = [(s0, 0)]
    while work:
        v, pi = work.pop()
        if pi == 0:
            idx[v] = low[v] = i; i += 1; st.append(v); on.add(v)
        rec = False
        for j in range(pi, len(succ[v])):
            w = succ[v][j]
            if w not in idx:
                work.append((v, j + 1)); work.append((w, 0)); rec = True; break
            elif w in on: low[v] = min(low[v], idx[w])
        if rec: continue
        if low[v] == idx[v]:
            while True:
                w = st.pop(); on.discard(w); comp[w] = ncomp
                if w == v: break
            ncomp += 1
        if work:
            u = work[-1][0]; low[u] = min(low[u], low[v])
tailles = Counter(comp.values())
P(f"  déclarations à la main atteintes : {len(M)} ; composantes : {ncomp} ; plus grande composante : {max(tailles.values())} ; composantes de taille > 1 : {sum(1 for v in tailles.values() if v > 1)}")
csucc = defaultdict(set)
for v in M:
    for w in succ[v]:
        if comp[v] != comp[w]: csucc[comp[v]].add(comp[w])
memo = {}
import sys as _s; _s.setrecursionlimit(100000)
def plus_long(c):
    if c in memo: return memo[c]
    best = (0, None)
    for d in csucc[c]:
        l, _ = plus_long(d)
        if l > best[0] or (l == best[0] and best[1] is not None and d < best[1]): best = (l, d)
    memo[c] = (best[0] + 1, best[1]); return memo[c]
rep = {}
for v in sorted(M): rep.setdefault(comp[v], v)
L0, _ = plus_long(comp["New.grh"])
P(f"  plus long chemin depuis New.grh : {L0} déclarations, soit {L0-1} citations (une composante compte pour une déclaration)")
c = comp["New.grh"]; k = 0
while c is not None:
    v = rep[c] if c != comp["New.grh"] else "New.grh"
    P(f"    {k:>3}  {v}  [{D[v]['k']}, {D[v]['mod']}]" + (f"  (composante de {tailles[c]})" if tailles[c] > 1 else ""))
    c = memo[c][1]; k += 1
dist = {"New.grh": 0}; f = deque(["New.grh"])
while f:
    v = f.popleft()
    for w in succ[v]:
        if w not in dist: dist[w] = dist[v] + 1; f.append(w)
P("  étages (distance la plus courte depuis New.grh, déclarations à la main) :")
P(f"    {'dist':>4}" + "".join(f"{h:>8}" for h in HAUTS) + f"{'total':>8}")
for dd in range(max(dist.values()) + 1):
    c = Counter(haut(v) for v in dist if dist[v] == dd)
    P(f"    {dd:>4}" + "".join(f"{c[h]:>8}" for h in HAUTS) + f"{sum(c.values()):>8}")

titre("Étape 6 : les vingt théorèmes du dépôt dont la preuve cite le plus de constantes distinctes")
for n in sorted((n for n in D if D[n]["k"] == "thm"), key=lambda n: (-D[n]["taille"], n))[:20]:
    P(f"    {D[n]['taille']:>5}  {n}  [{D[n]['mod']}, {'main' if D[n]['main'] else 'aux'}{', atteint' if n in R else ', non atteint'}]")
```

### `Appuis.lean` (dans le conteneur ; `Module.lean` est la commande `#module_of` de la lecture des définitions)

```lean
import Main
import «Module»

#check @DirichletLNonvanishingRightOfHalf
#module_of DirichletLNonvanishingRightOfHalf
#check @Parameters
#module_of Parameters
#check @Parameters.N₀
#module_of Parameters.N₀
#check @Parameters.coprime_N₁_d
#module_of Parameters.coprime_N₁_d
#check @Parameters.d
#module_of Parameters.d
#check @Parameters.instHeegD
#module_of Parameters.instHeegD
#check @Parameters.mk
#module_of Parameters.mk
#check @PrimeSevenModEight.mod_eight
#module_of PrimeSevenModEight.mod_eight
#check @entireL
#module_of entireL
#check @entireL_ne_zero_of_primeError_le
#module_of entireL_ne_zero_of_primeError_le
#check @eventually_primeError_le_rpow
#module_of eventually_primeError_le_rpow
#check @instFactPrimeValNat_lib
#module_of instFactPrimeValNat_lib
#check @primeError
#module_of primeError
#check @towerDeg
#module_of towerDeg
```

## 10. Ce qui n'a pas été fait, écarts, surprises

- Tout a été fait, étape 6 comprise.
- Écart : `Graphe.lean` a échoué une première fois à la compilation (une variable sans type, 15 s) ; corrigé, relancé une fois.
- Écart : la règle « écrite à la main » ajoute à la piste donnée (`findDeclarationRanges?`) l'exclusion des récurseurs et `noConfusion` fabriqués par Lean ; les deux comptes sont donnés.
- Écart : le fichier d'une déclaration est déduit de son module (`Lib.A.B` → `Lib/A/B.lean`). Tous les modules atteints correspondent à un fichier compté.
- Écart : `analyse.py` a été corrigé deux fois pendant le travail (règle « à la main », puis traversée de toutes les auxiliaires) ; les sorties ci-dessus sont celles de la dernière version, donnée en section 9.
- Montré, sans explication : 77 citations de `Lib` vers des auxiliaires rangées dans `New` alors qu'aucun fichier de `Lib` n'importe `New` (section 6.3).
- Montré : tous les fichiers de `Lib` et de `New` contiennent au moins une déclaration atteinte par `New.grh` (793 fichiers sur 794 ; le seul autre est `Main.lean`). Non atteintes par `New.grh` : dans `Lib`, 8 619 déclarations dont 146 écrites à la main ; dans `New`, 5 620 dont 26 écrites à la main (section 5).
- Aucun axiome en plus, aucun `sorryAx` : les cinq `#print axioms` de l'étape 0 sont inchangés.
- `git status --short` final du dépôt : vide.

Ce rapport compte des lignes et des déclarations. Il ne dit pas quelles idées sont neuves : cela, seul un lecteur peut le dire.
