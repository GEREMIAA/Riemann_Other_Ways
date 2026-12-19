# Rapport de vérification : version courte (« compact ») de la démonstration, dépôt lsernau/grh-lean

## 1. Date, machine, bac à sable

- Dates : du 18 décembre 2026 (~19:00 UTC) au 19 décembre 2026 (~12:05 UTC).
- Machine : processeur AMD Ryzen 7 5700X (Zen 3), 8 cœurs / 16 fils, x86_64 ; mémoire 15,5 Gio ; échange sur disque 2 Gio ; Ubuntu 22.04.5 LTS, noyau Linux 6.8.
- Conteneur : podman 3.4.4, sans droits d'administrateur (« rootless »), cgroups v2.
- Image : construite localement à partir de `docker.io/library/debian:bookworm-slim` (empreinte `sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e`), à laquelle sont ajoutés git, ca-certificates, curl et un utilisateur non administrateur.
- Règles du bac à sable : aucun dossier personnel monté, un seul volume dédié et inscriptible, aucune variable d'environnement transmise, utilisateur non administrateur, mémoire plafonnée sans échange sur disque. Le réseau est ouvert pour les téléchargements seulement, et coupé (`--network none`) pour la construction et les vérifications.

## 2. Versions

| Outil | Version |
|---|---|
| git (dans le conteneur) | 2.39.5 |
| elan | 4.5.0 (36ddaff58 2026-11-30) |
| Lean | 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release |
| Lake | 5.0.0-src+eb6cafb (Lean version 4.35.0) |

## 3. Comparaisons

| Quoi | Attendu (page du MIT) | Obtenu | Identique ? |
|---|---|---|---|
| Commit | 72fead102f663d5c7a407964a13dc0cf9d977207 | 72fead102f663d5c7a407964a13dc0cf9d977207 (seul commit du dépôt) | oui |
| SHA-256 de `git archive HEAD` | 9138cf2f5862e64f823ed676e8d37333c0717e1a13cd8f74f6b735ab2d1ba57c | 9138cf2f5862e64f823ed676e8d37333c0717e1a13cd8f74f6b735ab2d1ba57c | oui |
| Lean (`grh-compact/lean-toolchain`) | v4.35.0 | leanprover/lean4:v4.35.0 | oui |
| Mathlib (`grh-compact/lake-manifest.json`) | 56a005855ea17e0b0958f73ec801ae140b0a1679 | 56a005855ea17e0b0958f73ec801ae140b0a1679 (rev et inputRev) | oui |
| Fichiers `.lean` | 794 | 794 dans `grh-compact/src/` (+ `Challenge.lean` et `scripts/PrintAxioms.lean` hors de `src/`) | oui |
| Lignes | 112 827 | 112 827 dans `grh-compact/src/` (`find src -name "*.lean"`, puis `wc -l` sur l'ensemble) | oui |
| Lignes de code | 76 149 | non compté (demande de reconnaître les commentaires Lean) ; lignes vides : 17 797 | non vérifié |
| Construction | 9 843 tâches, sans erreur | `Build completed successfully (9843 jobs).`, 0 erreur | oui |
| Axiomes des cinq théorèmes | propext, Classical.choice, Quot.sound | [propext, Classical.choice, Quot.sound] pour chacun | oui |
| Contrôle officiel | `Your solution is okay!`, code 0 | `Your solution is okay!`, code 0 (bac à sable assoupli, voir étape 4) | oui |
| Export « solution » | 5 172 274 528 octets, ab7b4223…2115b | produit dans le bac à sable de bubblewrap puis effacé : taille et empreinte non mesurées | non vérifié |
| Export « challenge » | 354 827 875 octets, 20eb99a0…41694 | idem | non vérifié |

## 4. Les énoncés

`grh-compact/src/Statements.lean`, en entier :

```lean
import Mathlib

def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2

def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

`grh-compact/src/Main.lean`, les cinq théorèmes (lignes 4 à 13) :

```lean
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh

theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis

theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh

theorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh

theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ
```

`RiemannHypothesis` n'est pas défini dans `Statements.lean` : c'est une définition de Mathlib. `Statements.lean` n'importe que Mathlib. `Challenge.lean` reprend les cinq mêmes énoncés avec `sorry` à la place des preuves, et `comparator.json` autorise exactement `propext`, `Quot.sound` et `Classical.choice`.

## 5. Étapes lancées

### Étape 1 : clonage et empreintes (réseau ouvert)

- Commande : `git clone https://github.com/lsernau/grh-lean`, `git checkout 72fead102f663d5c7a407964a13dc0cf9d977207`, `git rev-parse HEAD`, `git archive HEAD | sha256sum`
- Code de sortie : 0 ; durée : moins d'une minute ; place disque : 53 Mo.

```
git version 2.39.5
HEAD 72fead102f663d5c7a407964a13dc0cf9d977207
commits 1
archive 9138cf2f5862e64f823ed676e8d37333c0717e1a13cd8f74f6b735ab2d1ba57c  -
0
53M	<volume>/grh-lean
```

### Étape 3.1 : elan, Lean et cache de Mathlib (réseau ouvert)

- Commandes : `curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y --default-toolchain none --no-modify-path` (commande du README officiel d'elan, avec options pour une installation non interactive), puis dans `grh-compact/` : `lake exe cache get` (avec `ulimit -n 65536`).
- Code de sortie : 0 ; durée du cache : 561 s (9 031 fichiers) ; mémoire maximale du conteneur : 6,2 Go (cache disque du système compris) ; place disque après l'étape : elan 3,0 Go, dossier personnel du conteneur 453 Mo, dépôt avec `.lake` 7,3 Go.

```
Downloaded: 8966 file(s) [attempted 8966/9031 = 99%, 44 KB/s]
Downloaded: 8973 file(s) [attempted 8973/9031 = 99%, 128 KB/s]
Downloaded: 8980 file(s) [attempted 8980/9031 = 99%, 29 KB/s]
Downloaded: 8990 file(s) [attempted 8990/9031 = 99%, 13 KB/s]
Downloaded: 8997 file(s) [attempted 8997/9031 = 99%, 98 KB/s]
Downloaded: 9004 file(s) [attempted 9004/9031 = 99%, 61 KB/s]
Downloaded: 9011 file(s) [attempted 9011/9031 = 99%, 15 KB/s]
Downloaded: 9014 file(s) [attempted 9014/9031 = 99%, 60 KB/s]
Downloaded: 9024 file(s) [attempted 9024/9031 = 99%, 19 KB/s]
Downloaded: 9031 file(s) [attempted 9031/9031 = 100%, 19 KB/s]
Still decompressing downloaded files...
Decompressed 9031 file(s)
Already decompressed 9031 file(s)
code cache 0 durée 561 s
memoire_max_octets 6213644288
fichiers suivis modifiés : 0
3.0G	<volume>/elan
453M	<volume>/home
7.3G	<volume>/grh-lean
Fri Dec 18 19:13:27 UTC 2026
```

### Étape 3.2 : construction, 16 fils, plafond 11,5 Go (réseau coupé)

- Commande : `ulimit -s unlimited`, puis `lake build` dans `grh-compact/`.
- Résultat : **tuée faute de mémoire**, mais pas par le plafond du conteneur : par le gardien de mémoire du système (systemd-oomd), parce que la pression mémoire de toute la session dépassait 50 % pendant plus de 20 s. Aucun arrêt n'a été compté à l'intérieur du conteneur (`oom_kill 0`).
- Avancement : tâche 9 690 sur 9 843 (les 9 047 premières viennent du cache de Mathlib). Dernière progression vers 00:56 UTC ; arrêt à 02:02 UTC, soit environ 6 h 48 après le début. Temps processeur consommé : 14 h 32 min.
- Mémoire : environ 7,6 Go de mémoire propre au conteneur peu avant l'arrêt, plus le cache disque, jusqu'au plafond.
- Pas de code de sortie de `lake` (processus tué) ; code du conteneur : 137.

```
  [apply] field_simp
info: src/New/DiscreteSeries/RestrictionLemma.lean:178:4: Try this:
  [apply] field_simp
warning: src/New/DiscreteSeries/RestrictionLemma.lean:192:4: Unused tactic linter: `<;>` should be replaced with `;` or be removed.
Note: This linter can be disabled with `set_option linter.unusedTactic false`
✔ [9678/9843] Built Lib.Weil.Lift.Edge (95s)
✔ [9679/9843] Built Lib.Shimura.ComplexTheta.PeriodVanishing (106s)
✔ [9680/9843] Built Lib.Weil.Lift.Arrow (22s)
✔ [9681/9843] Built Lib.PadicHodge.WachGamma.GaloisOnFrames (73s)
✔ [9682/9843] Built Lib.GaloisRep.Main.SeedRepresentation (109s)
✔ [9683/9843] Built Lib.Weil.DualPair.ThetaIntegralLaws (74s)
⚠ [9684/9843] Built Lib.Weil.DualPair.TwoEdgesOnePair (124s)
warning: src/Lib/Weil/DualPair/TwoEdgesOnePair.lean:68:47: Unused tactic linter: `<;>` should be replaced with `;` or be removed.
Note: This linter can be disabled with `set_option linter.unusedTactic false`
✔ [9685/9843] Built New.Selmer.DeterminantBound (107s)
✔ [9686/9843] Built New.Seesaw.IndexTypes (112s)
✔ [9687/9843] Built Lib.ClassField.LocalDuality.CrystallineDuality (93s)
✔ [9688/9843] Built New.Curve.DepthPairs (122s)
✔ [9689/9843] Built New.Selmer.TiltingLemma (102s)
✔ [9690/9843] Built New.Lift.CupProductBound (124s)
```

### Étape 3.3 : relance unique, 8 fils, plafond 9 Go (réseau coupé)

- Commande : `ulimit -s unlimited`, puis `LEAN_NUM_THREADS=8 taskset -c 0-7 lake build` dans `grh-compact/`. Huit processus `lean` en même temps ont été comptés pendant la construction.
- Code de sortie : 0 ; durée : 2 345 s (39 min), en reprenant les tâches déjà faites à l'étape 3.2 ; mémoire maximale du conteneur : 9,0 Go, soit le plafond, cache disque compris ; arrêts faute de mémoire : 0 ; messages : 171 « info », 290 « warning », 0 erreur ; fichiers suivis du dépôt modifiés : 0 ; place disque totale du volume : 18 Go.

```
info: src/New/Endgame/ShortAndEnough.lean:153:38: Try this:
  [apply] ring_nf
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
⚠ [9836/9843] Built New.Rows.ComparisonForms (28s)
warning: src/New/Rows/ComparisonForms.lean:158:91: Unused tactic linter: `<;>` should be replaced with `;` or be removed.
Note: This linter can be disabled with `set_option linter.unusedTactic false`
✔ [9837/9843] Built New.Rows.HeckeValueHeight (82s)
✔ [9838/9843] Built New.Rows.LiftVolumeHeight (13s)
✔ [9839/9843] Built New.Endgame.LongForms (11s)
✔ [9840/9843] Built New.Main (9.0s)
✔ [9842/9843] Built Main (3.1s)
Build completed successfully (9843 jobs).
code build 0 durée 2345 s
memoire_max_octets 9663676416
oom 0
oom_kill 0
fichiers suivis modifiés : 0
18G	/travail
Sat Dec 19 08:00:35 UTC 2026
```

### Étape 3.4 : axiomes (réseau coupé)

- Fichier d'appoint, placé hors du dépôt dans le volume : `import Main` suivi des cinq `#print axioms`.
- Commande : `lake env lean <fichier d'appoint>` dans `grh-compact/`.
- Code de sortie : 0 ; durée : 7 s ; mémoire maximale : 1,0 Go.

```
import Main
#print axioms riemannHypothesis
#print axioms riemannZeta_eq_zero_re
#print axioms LFunction_ne_zero_of_half_lt_re
#print axioms LFunction_eq_zero_re
#print axioms LFunction_eq_zero_re_of_isPrimitive
---
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0 durée 7 s memoire_max_octets 1010581504
fichiers suivis modifiés : 0
```

### Étape 4 : contrôle officiel `lake comparator --paranoid` (réseau coupé)

- Image : la même, plus bubblewrap 0.8.0 (paquet Debian).
- Commande, dans `grh-compact/` : `PATH="$(dirname "$(elan which lean)"):$PATH" taskset -c 0-7 lake comparator --paranoid`, avec `LEAN_NUM_THREADS=8` et `ulimit -s unlimited`.
- Essai 1 (bac à sable inchangé) : bubblewrap refuse aussitôt : « bwrap: Can't mkdir /run/user: Read-only file system », puis « error: Child exited with 1 ».
- Essai 2 (avec l'accord explicite de l'utilisateur), trois réglages de podman ajoutés pour que bubblewrap puisse démarrer : `--security-opt unmask=/proc/*`, `--security-opt seccomp=unconfined` (filtre des appels au noyau retiré) et `--tmpfs /run/user` (un dossier vide en mémoire). Inchangé : réseau coupé, aucun dossier personnel monté, utilisateur non administrateur, mémoire plafonnée à 10 Go sans échange sur disque.
- Code de sortie : 0. Durée : 7 922 s (2 h 12) ; la construction a repris celle de l'étape 3, ce qui l'a raccourcie.
- Mémoire : aucun arrêt pour manque de mémoire. Au début de l'export, 3,0 Go de mémoire de calcul et 7,7 Go de cache disque (cgroup du conteneur). Le pic n'a pas été relevé.
- Disque : le volume reste à 18 Go. Les exports ont été écrits dans le bac à sable de bubblewrap, qui les a effacés à la fin : ni leur taille ni leur empreinte n'ont pu être comparées.
- Ce qui précède les dernières lignes : `Building Challenge` (9 049 tâches ; les cinq énoncés de `Challenge.lean` utilisent `sorry`, comme prévu), `Exporting #[…] from Challenge`, puis `Building Main` (9 841 tâches rejouées), `Exporting #[…] from Main`, puis les vérificateurs nanoda, Lean paranoïaque et lean4lean (142 déclarations ont pris plus d'une seconde, la plus longue 99 s).
- 20 dernières lignes :

```
[anonymous]:thmDecl Data.chain₂_pairTranslates_eq_smul_chain: lean4lean took 1706
[anonymous]:thmDecl Data.le_jetExponent._proof_1_42: lean4lean took 10456
[anonymous]:thmDecl Data.le_jetExponent._proof_1_37: lean4lean took 1897
[anonymous]:thmDecl Data.span_short_ramifiedColumns._proof_1_13: lean4lean took 1204
[anonymous]:thmDecl Data.weylNormSq_Bmu_le._proof_1_55: lean4lean took 1249
[anonymous]:thmDecl Data.weylNormSq_Bmu_le._proof_1_43: lean4lean took 1032
[anonymous]:thmDecl isPolar_primeError._proof_1_18: lean4lean took 1077
checked 204580 declarations
lean4lean kernel accepts the solution
Running nanoda kernel on solution
nanoda kernel accepts the solution
Running con-leche kernel on solution
con-leche: accepted 204583 declarations (--verified)
con-leche kernel accepts the solution
Running con-ron kernel on solution
con-ron: accepted 204583 declarations (--verified)
con-ron kernel accepts the solution
Running Lean default kernel on solution
Lean default kernel accepts the solution
Your solution is okay!
```

- Liste des vérifications acceptées : nanoda (deux fois), Lean paranoïaque, lean4lean (204 580 déclarations), con-leche et con-ron (204 583 déclarations chacun), Lean par défaut.
- Après l'étape, fichiers suivis du dépôt modifiés : 0 (le commit est toujours 72fead1).

## 6. Ce qui n'a pas été fait, et les écarts

- **Étape 4 lancée dans un bac à sable assoupli.** La marche à suivre ne la prévoyait que sur demande, car la machine a moins de 16 Go. Bubblewrap ne démarre pas dans le conteneur tel quel ; l'utilisateur a choisi d'ajouter les trois réglages décrits à l'étape 4, dont le retrait du filtre seccomp. Le premier lancement, parti par erreur du dossier racine du dépôt au lieu de `grh-compact/`, s'est arrêté au bout de 0 s (« no default toolchain configured ») sans rien construire.
- **Exports non conservés** : ils ont été écrits puis effacés dans le bac à sable de bubblewrap, donc leurs tailles et empreintes ne sont pas comparées à celles du MIT.
- **Lignes de code (76 149) non recomptées.**
- **Nombre de fils.** Sans droits d'administrateur, podman ne peut pas plafonner les cœurs (seuls les contrôleurs memory et pids sont délégués) : l'étape 3.2 a utilisé les 16 fils. `lake --help` ne donne pas d'option pour le nombre de fils ; la relance l'a limité avec `taskset -c 0-7` (affinité) et `LEAN_NUM_THREADS=8`.
- **elan** installé dans le volume avec `--default-toolchain none` et `--no-modify-path` ; le dossier personnel du conteneur est aussi placé dans le volume, pour garder Lean et le cache entre deux lancements.
- **Mémoire maximale** : lue dans `memory.peak` du cgroup du conteneur, qui compte aussi le cache disque. Ce n'est donc pas la mémoire strictement nécessaire.
- **Incident** pendant l'étape 3.1 : un second conteneur, lancé seulement pour lire `lake --help`, a déclenché chez elan l'installation de Lean pendant que le premier l'installait. Il a été arrêté au bout d'environ une minute ; il n'avait pas de réseau. L'étape 3.1 s'est terminée normalement (code 0).
- **Chemins** : dans les sorties recopiées, le chemin du volume à l'intérieur du conteneur est remplacé par `<volume>/`.
- **Fichiers du dépôt** : aucun fichier suivi n'a été modifié (`git status` vérifié après chaque étape) ; seuls les fichiers de construction de `.lake/` ont été créés, comme avec les commandes du MIT.
- **Résultat sur la mémoire**, que personne ne publiait : avec 15,5 Gio de mémoire, la construction passe avec 8 fils et un plafond de 9 Go. Avec 16 fils, elle a fait manquer de mémoire toute la machine.

Ce rapport dit que, sur cette machine, ces programmes ont accepté cette version. Il ne dit pas qu'un humain a lu la démonstration.
