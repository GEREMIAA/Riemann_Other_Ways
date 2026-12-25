# La perte locale, cas par cas

Rapport écrit le 24 décembre 2026 en suivant `la_perte_locale_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

**En bref.**
- **Étape 1.** Les lignes 1 à 10 du fichier et les deux fiches sont recopiées. Les deux noms existent tels quels. `crystalline_defect_le` dépend des trois axiomes ordinaires.
- **Étape 2.** Le témoin est accepté tel quel. **P1 est démontré après une adaptation** : dans le deuxième cas, Lean ne s'est pas contenté de `2 * 10 ^ 4 * (rang * (K * (ℓ.log (2 * b) + 1)))`. Le lemme `scaledCupBounds_two_sizes` y est appliqué à la fenêtre b + δ, et son exposant cite `ℓ.log (2 * (b + δ))`, qui peut valoir `ℓ.log (2 * b) + 1`. J'ai donc multiplié par 2 la constante de ce cas (2·10⁴ devient 4·10⁴), comme la règle 8 le permet. Les autres cas sont tels que vous les avez écrits : **aucun cas n'a demandé le terme μ · v hors du troisième, et le quatrième n'a rien demandé.** P2 est démontré à la première lecture, à partir de P1, avec la constante 4·10⁴.
- **Étape 3.** P3 n'est pas démontré dans les trois quarts d'heure. Deux lemmes d'appoint, les pas 1 et 2 de votre démonstration en mots, sont démontrés. L'énoncé P3 reste en commentaire.
- **Axiomes.** Tous les énoncés démontrés dépendent seulement de `propext`, `Classical.choice` et `Quot.sound`. Le fichier final ne contient ni `sorry`, ni `axiom`, ni `native_decide`.
- **Étape 4.** Le dossier vérifié est inchangé, et la copie aussi.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/perte_etape0.log`) :
```
16:04:18
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 505.46 s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits recopiés ici et une partie du fichier d'appoint viennent de ce dépôt : la section 5 dit quelles lignes.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/perte/`.
- **Lectures Lean.** Toutes se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la lecture des sources (le fichier du lemme, `SparseThickLetters.lean`, `CrystallineRank.lean`, `DeterminantBound.lean`), la recherche dans `graphe.tsv`, la lecture des sources de Mathlib pour vérifier le nom des lemmes, et la taille et le `diff -rq` de la copie.
- **Durées.** Chaque lecture par Lean a pris de 7 à 15 minutes, au lieu de 15 secondes aux séances précédentes : la mémoire de la machine était occupée par d'autres programmes ; sans doute les fichiers de Mathlib étaient-ils relus depuis le disque à chaque fois. Le temps des énoncés est donc surtout du temps d'attente :
  - étape 0 : 505,46 s, à partir de 16:04:18 ;
  - étape 1 : 430,81 s ;
  - étape 2 : quatre lectures (556,98, 540,95, 561,96 et 739,42 s), de 16:21:49 à environ 17:04 ;
  - étape 3 : deux lectures (647,23 et 691,73 s), de 17:12:39 à environ 17:37 ;
  - fichier final : 895,34 s ; étape 4 : 662,98 s.

Dans les sorties recopiées, le chemin `/travail/appoint/...` vu du conteneur est écrit `<volume>/appoint/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : quelques lignes à recopier

### 2.1 Le début de `src/New/Selmer/CrystallineBound.lean`

Le lemme `crystalline_defect_le` commence ligne 17. Son commentaire de documentation occupe les lignes 11 à 16, que je compte avec le lemme, comme vos consignes (« lignes 11 à 74 »). Ce qui précède, lignes 1 à 10 :
```lean
import New.Selmer.CrystallineRank
import New.Lift.ExponentTheorems

/-! Part of: Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement).

This file: Case analysis on ℓ bounding crystalline classes modulo those orthogonal to congruent
lattices. -/

open Lift Nat Module Finset Real

```
Le fichier compte 74 lignes ; le lemme est le seul qu'il contient.

### 2.2 Les deux fiches et les axiomes

Le fichier `<volume>/appoint/perte/Etape1_perte.lean` reprend les 203 premières lignes de `<volume>/appoint/enonces/Enonces.lean` sans changement, c'est-à-dire tout ce qui précède sa ligne `-- Étape 1`. Il se termine par :
```
#fiche CoeffRing.normLength_natCast_mul
#fiche Lift.KummerChart.IsUnramified
#print axioms crystalline_defect_le
```
Les deux noms existent tels quels (`graphe.tsv` : `CoeffRing.normLength_natCast_mul`, thm, `Lib.General.NumberTheory.Valuation` ; `Lift.KummerChart.IsUnramified`, def, `Lib.PadicHodge.WachKisin.KummerChartExists`). Sortie de Lean, telle quelle :
```
16:12:56
@@FICHE CoeffRing.normLength_natCast_mul	thm	Lib.General.NumberTheory.Valuation	lignes 62-63
@@CHECK
CoeffRing.normLength_natCast_mul {ℓ : ℕ} [ThePrime ℓ] {O : CoeffRing ℓ} (k : ℕ) (g : ℕ∞) :
  CoeffRing.normLength (↑k * g) = ↑k * CoeffRing.normLength g
@@DOC
(aucun)
@@FINFICHE
@@FICHE Lift.KummerChart.IsUnramified	def	Lib.PadicHodge.WachKisin.KummerChartExists	lignes 164-165
@@CHECK
Lift.KummerChart.IsUnramified {p : outParam ℕ} [ThePrime p] {Γ : outParam (GroupOverGp p)} [k : Lift.KummerChart Γ] :
  Prop
@@DOC
The Kummer chart is unramified: E = z + p, the index e is 1, and d = 0. 
@@FINFICHE
'crystalline_defect_le' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 430.81 s
```

## 3. Étape 2 : le défaut cristallin, cas par cas

### 3.1 Le témoin

Le préambule est celui de la source, sans rien d'autre : `import Main`, puis `open Lift Nat Module Finset Real` (la ligne 9 de la source), puis `namespace Perte`. La source n'a ni `variable` ni `namespace`. Le témoin, lignes 13 à 71 du fichier final, recopie les lignes 11 à 74 de la source ; seul le nom change (`crystalline_defect_le` devient `temoin`). **Lean l'a accepté à la première lecture, sans rien ajouter au préambule.** Il affiche deux fois « Try this: ring_nf », comme pour la source : ce sont les deux `ring` des lignes 46 et 73 de la source, qui ne ferment pas leur but et laissent la suite à `omega`. Ces messages ne sont pas des erreurs.

### 3.2 Le tableau

| Énoncé | Résultat | Temps passé | Lectures par Lean | Lignes de la preuve |
|---|---|---|---|---|
| P1 `defaut_cristallin_cas_par_cas` | démontré après adaptation de l'énoncé (constante du deuxième cas multipliée par 2) | 16:21 → 16:51, environ 30 min | 3 | 61 |
| P2 `defaut_cristallin_origine` | démontré, avec la constante adaptée de P1 | 16:51 → 17:04, environ 13 min | 1 | 20 |
| P3 `SommeDuTroisiemeCas` | non démontré ; deux lemmes d'appoint démontrés | 17:12 → 17:38, environ 26 min de travail, arrêté avant la fin des trois quarts d'heure faute de pouvoir finir dans le temps restant | 2 (pour les lemmes) | — |

Les temps sont surtout des temps d'attente : chaque lecture a pris 9 à 12 minutes.

### 3.3 P1 : l'énoncé, et la constante changée

L'énoncé de P1 est celui des lignes 17 à 30 de la source, avec trois changements : le mot-clé (`theorem` au lieu de `lemma`, sans effet sur le sens), le nom, et l'hypothèse `hy`. Voici `hy` telle qu'elle est dans le fichier final :
```lean
  U' g ⊆ Icc (-η) 0) {y : NNReal} (hy : (if ℓ ≤ Q then 2 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b ℓ then
    4 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b ℓ then
    11 * (μ * (2 * lambdaLoss h b ℓ + 3) + finrank O L * (W + 1))
  else 0 : ℕ) ≤ y) (k : KummerChart Γ) (ζ : k.LetterRoot O) (T s : _ → _) (hj :
```
**Ce qui a changé par rapport à vos consignes :** la constante du deuxième cas, `2 * 10 ^ 4`, est devenue `4 * 10 ^ 4`. Rien d'autre.

**Pourquoi.** Au deuxième cas, la preuve d'origine applique `scaledCupBounds_two_sizes` à la fenêtre épaisse `b + δ` (c'est la fenêtre de `hv`). L'énoncé de ce lemme (`src/New/Lift/SparseThickLetters.lean`, lignes 273 à 275, extrait sous licence Apache 2.0) :
```lean
lemma SidePairing.scaledCupBounds_two_sizes (hk : IsUnramified) (hp : 7 ≤ p) (h₀ : 5 * W ≤ G) (hG :
  G ≤ b) (hb : b < K * p ^ 2 ∧
  2 * G < K * p ∧ W ≤ K) c c' : h.ScaledCupBounds (10 ^ 4 * (K * (p.log (2 * b) + 1))) c c' := by
```
Son `b` est le `b + δ` de notre lemme : l'exposant qu'il donne est `10 ^ 4 * (K * (ℓ.log (2 * (b + δ)) + 1))`, et non `… ℓ.log (2 * b) …`. Votre lecture du tableau (« `ℓ.log (2 * b)` ») oublie ce δ. Dans la preuve d'origine, cela ne se voyait pas : `M` majore `ℓ.log H` par m pour tout H ≤ 4b, et H = 2(b + δ) convient.

**Ce que Lean a refusé.** À la deuxième lecture (`<volume>/journaux/perte_essai2.log`), j'ai fourni l'exposant de `two_sizes` à partir de `hy` en gardant 2·10⁴, en passant par `ℓ.log (2 * (b + δ)) ≤ ℓ.log (2 * b) + 1`. Le dernier pas, `ℓ.log (2 * (b + δ)) + 1 ≤ ℓ.log (2 * b) + 1`, est refusé : `omega` répond qu'il ne peut pas le prouver, avec `b_1 := ↑(Nat.log ℓ (2 * b))` et `c_1 := ↑(Nat.log ℓ (2 * (b + δ)))` parmi ses atomes (sortie recopiée en 3.6). C'est faux en général : si une puissance de ℓ tombe entre 2b et 2(b + δ), les deux logarithmes diffèrent de 1. À la première lecture, en donnant directement `hy` à `ex`, Lean s'était arrêté sur une limite de temps (`deterministic timeout`) à cet endroit, sans dire pourquoi. Mon interprétation, non vérifiée : il cherchait à identifier `ℓ.log (2 * b)` avec `ℓ.log (2 * (b + δ))`.

**Pourquoi un facteur 2 suffit.** Comme δ ≤ b et ℓ ≥ 2, on a 2(b + δ) ≤ 2b·ℓ, donc `ℓ.log (2 * (b + δ)) ≤ ℓ.log (2 * b) + 1` (`Nat.log_mono_right`, puis `Nat.log_mul_base`), donc `ℓ.log (2 * (b + δ)) + 1 ≤ 2 * (ℓ.log (2 * b) + 1)`. C'est la seule constante changée, et le facteur est 2, sous le plafond de 10 de la règle 8.

**Ce qui n'a pas changé :** aucun des deux premiers cas n'a demandé le terme μ · v, et le quatrième cas ne se sert pas de `hy`. Le premier et le troisième cas sont passés avec vos constantes exactes.

### 3.4 P1 : les lignes de la preuve d'origine que j'ai changées

La preuve de P1 reprend les lignes 31 à 74 de la source. Voici chaque changement, avec le numéro de ligne de la source :

1. **Lignes 45 et 46** (`ex`). Ancien texte :
```lean
  have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
    (hy.trans' (mod_cast by grw [e]; ring; omega)) ∘ forall₂_imp
```
Nouveau texte :
```lean
  have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
    (hy.trans' (mod_cast by grw [e]; ring; omega)) ∘ forall₂_imp
    (k.mem_cupOrthogonal_of_scaledCupBounds ζ hj le_top le_rfl hL (U := U) _ ⟨·, ·⟩)
```
`ex` prend maintenant l'inégalité du cas, au lieu de `x ≤ m` et de `hy` commune. La ligne 47 est inchangée.
2. **Ligne 49** (premier cas). Une ligne ajoutée avant elle : `simp only [hl, ↓reduceIte] at hy`, qui garde la branche du premier cas. La ligne 49 elle-même est inchangée.
3. **Ligne 52.** `refine ex M fun …` devient `refine ex hy fun …`. Le reste de la ligne et les lignes 53 à 59 sont inchangés.
4. **Ligne 63** (deuxième cas). Ancien texte :
```lean
  · refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
```
Nouveau texte (lignes ajoutées avant, puis la ligne 63 avec `ex e` au lieu de `ex M`) :
```lean
  · simp only [hl, Z, ↓reduceIte] at hy
    -- Le lemme `scaledCupBounds_two_sizes` est appliqué ici avec b + δ : son exposant cite
    -- `ℓ.log (2 * (b + δ))`. On le relie à `ℓ.log (2 * b)` de l'hypothèse : il y a au plus 1 d'écart.
    have e : ((2 * 10 ^ 4 * (finrank O L * (K * (ℓ.log (2 * (b + δ)) + 1))) : ℕ) : NNReal) ≤ y := by
      refine hy.trans' (mod_cast ?_)
      have hb0 : 0 < b := by have := pow_pos (by omega : 0 < h) 3; omega
      have h1 : ℓ.log (2 * (b + δ)) ≤ ℓ.log (2 * b * ℓ) :=
        Nat.log_mono_right (by have := Nat.mul_le_mul_left (2 * b) hp.out.two_le; omega)
      rw [Nat.log_mul_base hp.out.one_lt (by omega)] at h1
      calc _ ≤ 2 * 10 ^ 4 * (finrank O L * (K * (2 * (ℓ.log (2 * b) + 1)))) := by gcongr; omega
        _ = 4 * 10 ^ 4 * (finrank O L * (K * (ℓ.log (2 * b) + 1))) := by ring
    refine ex e fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
```
La ligne 64 est inchangée.
5. **Lignes 71 à 73** (troisième cas). Ancien texte :
```lean
  exact if n : h / 5 ≤ v ∧ _ then by
    grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),
      ← (M bot_le).succ_le, @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀]
    simp [hu.1.2]; norm_cast; ring; omega
```
Nouveau texte :
```lean
  exact if n : h / 5 ≤ v ∧ _ then by
    grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),
      ← (M bot_le).succ_le, @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀]
    simp [hu.1.2]; norm_cast; ring; omega
  else by simp [relLength_eq_zero.2 (F (by clear * - n c; grind))]

-- P1
```
La réécriture `← hy` vient maintenant avant les majorations `2·(v+1)+1 ≤ 6v` et `W + 1 ≤ K` : la branche du troisième cas de `hy` contient déjà `2 * v + 3` et `W + 1`, il ne reste qu'à fermer par `ring_nf; omega`. La branche `else` après `split_ifs` est impossible (elle contredit `n.1`). J'ai employé `split_ifs` parce que `simp only [n.1]` ne réécrivait pas la condition du troisième `if` dans `hy` (lecture 2 : « This simp argument is unused »). Je n'ai pas cherché pourquoi.
6. **Ligne 74** (quatrième cas) : inchangée. Elle ne se sert pas de `hy`.

Les lignes 31 à 44, 47, 50, 51, 53 à 62, 64 à 70 et 74 sont recopiées telles quelles.

### 3.5 P1 : l'inégalité demandée à `hy`, cas par cas

J'ai fait deux lectures à part de `<volume>/appoint/perte/Etats.lean` : P1 seul, avec des `run_tac … logInfo` aux endroits où `hy` sert. Ce fichier n'est pas le fichier final. Mes sondes sur `hy` elles-mêmes ont échoué les deux fois (« Unknown identifier `hy✝` », puis « unknown free variable ») ; à la seconde lecture, leurs erreurs ont fait échouer la suite du fichier. Je n'ai pas fait de troisième essai. Voici ce que ces deux lectures montrent, tel que Lean l'affiche.

**`hy` après `generalize`**, et **`ex`** (seconde lecture, `<volume>/journaux/perte_etats.log`, contexte affiché par l'erreur du troisième cas ; `v` et `K` sont les noms donnés par `generalize`) :
```
hy :
  ↑(if ℓ ≤ Q then 2 * 10 ^ 4 * (finrank (↥↑O) L.Carrier * (K * (Nat.log ℓ (h ^ 3) + 1)))
      else
        if h ^ 3 ≤ v then 4 * 10 ^ 4 * (finrank (↥↑O) L.Carrier * (K * (Nat.log ℓ (2 * b) + 1)))
        else if h / 5 ≤ v then 11 * (μ * (2 * v + 3) + finrank (↥↑O) L.Carrier * (W + 1)) else 0) ≤
    y
ex :
  ∀ {x : ℕ},
    ↑(2 * 10 ^ 4 * (finrank (↥↑O) L.Carrier * (K * x))) ≤ y →
      (∀ (a : GroupOverGp.G → L.Carrier) (b : a ∈ crysCocycles L.ρ) (Y : GalLattice (↥↑O) GroupOverGp.G)
          (a_1 : InClass ⊤ ⊥ U Y) (P : (k.universalSide ζ ⋯ ⋯).SidePairing (k.universalSide ζ ⋯ hL))
          (c : (k.universalSide ζ ⋯ ⋯).C.Carrier), Pairing.ScaledCupBounds P (10 ^ 4 * (K * x)) c ⟨a, b⟩) →
        CoeffRing.normLength (relLength (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ ↑toGp.range.index * ↑y
```
- **Premier cas.** `simp only [hl, ↓reduceIte] at hy` laisse la première branche, `↑(2 * 10 ^ 4 * (finrank (↥↑O) L.Carrier * (K * (Nat.log ℓ (h ^ 3) + 1)))) ≤ y`, qui est exactement l'argument de `ex` avec x = `Nat.log ℓ (h ^ 3) + 1`. Lean l'accepte tel quel ; il n'y a pas de but intermédiaire à relever.
- **Deuxième cas.** Le but de l'inégalité à fournir, juste avant le `calc` (première lecture, sortie gardée dans `<travail>/sortie_etats_1.txt`) ; `_fvar.44261.111362` est, d'après sa place, la variable `K`, que la sonde n'a pas su nommer :
```
@@CAS2 (inégalité à fournir pour e, après hy.trans') but : 2 * 10 ^ 4 *
    (finrank (↥↑O) L.Carrier * (_fvar.44261.111362 * (Nat.log ℓ (2 * (b + δ)) + 1))) ≤
  4 * 10 ^ 4 * (finrank (↥↑O) L.Carrier * (_fvar.44261.111362 * (Nat.log ℓ (2 * b) + 1)))
```
- **Troisième cas.** Après `grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf]`, puis après `simp [hu.1.2]; norm_cast` (première lecture) :
```
@@CAS3 (après grw) but : ↑(11 * (↑k.f * (μ * (2 * (v + 1) + 1) + finrank (↥↑O) L.Carrier * (W + 1)))) *
    CoeffRing.normLength (length (↥↑O) (↥↑O ⧸ Ideal.span {↑ℓ})) ≤
  ↑(k.e * ↑k.f) * ↑↑(11 * (μ * (2 * v + 3) + finrank (↥↑O) L.Carrier * (W + 1)))
@@CAS3 (après simp; norm_cast) but : 11 * (↑k.f * (μ * (2 * (v + 1) + 1) + finrank (↥↑O) L.Carrier * (W + 1))) ≤
  ↑k.f * (11 * (μ * (2 * v + 3) + finrank (↥↑O) L.Carrier * (W + 1)))
```
Le dernier but se ferme par `ring_nf; omega` : à gauche μ·(2·(v+1)+1), à droite μ·(2·v+3), qui sont égaux, et le même `finrank · (W + 1)`. Le terme μ · v n'y sert que par ce μ·(2v+3), comme vous l'aviez lu.
- **Quatrième cas.** La ligne 74 ne lit pas `hy`.

### 3.6 Ce que Lean a répondu à chaque lecture de P1

- **Lecture 1** (`perte_essai1.log`) : témoin accepté ; P1 refusé, limite de temps à la ligne 127 du fichier d'alors (le `refine ex hy` du deuxième cas). Le premier et le troisième cas n'ont pas donné d'erreur, mais l'arrêt du deuxième a pu empêcher Lean de les vérifier jusqu'au bout.
- **Lecture 2** (`perte_essai2.log`) : deuxième cas avec la constante 2·10⁴ ; `omega` refuse le dernier pas. Début du message, tel quel :
```
/appoint/perte/Perte.lean:136:81: error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  c_1 ≥ 0
  b_1 ≥ 0
  b_1 - c_1 ≥ -1
  a_1 ≥ 7
  z ≥ 0
  x ≥ 0
  w ≥ 0
  u ≥ 0
  t ≥ 0
  r ≥ 0
  q ≥ 0
  p ≥ 0
  p - q ≥ 1
  o ≥ 0
  n ≥ 1
  2*n - z ≤ -1
  l ≥ 0
  l - x ≤ 0
  j ≥ 0
  j - 99*l ≥ 0
  j + o ≥ 0
  99*j - n + 99*o ≤ 0
  i ≥ 0
  g ≥ 0
  f ≥ 0
  e ≥ 0
  d ≥ 0
  d - u ≥ 0
  d + p + r ≥ 0
  99*d - l + 99*p + 99*r ≤ 0
  a ≥ 1
  a - a_1 ≤ -1
  a + w - 2*x ≥ 1
  a + e + f + g + i ≥ 0
  99*a - d + 99*e + 99*f + 99*g + 99*i ≤ 0
where
 a := ↑Q
 d := ↑h
 e := ↑Q * ↑Q
 f := ↑(W + 1) * ↑Q
 g := ↑W
 i := ↑m
 j := ↑G
 l := ↑(h ^ 3)
 n := ↑b
 o := ↑G * ↑(h ^ 3)
 p := ↑η
 q := ↑δ
 r := ↑(η + W) * ↑Q
 t := ↑toGp.range.index
 u := ↑k.e
 w := ↑K * ↑Q
 x := ↑v
 z := ↑ℓ * ↑(v + 1)
 a_1 := ↑ℓ
 b_1 := ↑(Nat.log ℓ (2 * b))
 c_1 := ↑(Nat.log ℓ (2 * (b + δ)))
```
Dans la même lecture, le troisième cas échouait aussi (`omega`, ligne 147), parce que la condition du troisième `if` restait dans `hy`.
- **Lecture 3** (`perte_essai3.log`) : constante 4·10⁴, `split_ifs` au troisième cas : P1 accepté, code 0, axiomes ordinaires. Deux avertissements « tactique jamais exécutée » sur un `first | … | (ring_nf; omega)` de `ex` ; j'ai retiré la branche inutile dans le fichier final.

### 3.7 P2

L'énoncé de P2 est celui des lignes 17 à 30 de la source, au caractère près, sous le nom `defaut_cristallin_origine` (et `theorem` au lieu de `lemma`). Sa preuve applique `defaut_cristallin_cas_par_cas` et montre, cas par cas, que l'ancienne hypothèse entraîne la nouvelle. Elle n'appelle ni `crystalline_defect_le` ni `temoin`. Accepté à la première lecture (`perte_essai4.log`).
- Cas 1 et 2 : `ℓ.log (h ^ 3) < m` et `ℓ.log (2 * b) < m` viennent de `M` (lignes 31 et 32 de la source, recopiées), puis 2·10⁴ et 4·10⁴ sont sous 10⁵.
- Cas 3 : 2·v + 3 ≤ 6·v, car v ≥ h/5 ≥ 19 ; W + 1 ≤ K, par la même ligne que la source (`@Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀`, ligne 72) ; et 1 ≤ m. Au total 11·(μ·(2v+3) + rang·(W+1)) ≤ 66·μ·v + 11·rang·K·m.
- Cas 4 : zéro.

### 3.8 Lemmes d'appoint de l'étape 2

Aucun : P1 et P2 n'emploient que des lemmes du dépôt et de Mathlib (`Nat.log_mono_right`, `Nat.log_mul_base` en plus de ceux de la source).

## 4. Étape 3 : la somme du troisième cas

**P3 n'est pas démontré.** L'énoncé est recopié en commentaire dans le fichier final, sans théorème. Je n'ai pas trouvé de contre-exemple, et je n'en ai pas cherché par le calcul.

**Jusqu'où je suis allé.** Les pas 1 et 2 de votre démonstration en mots, pour un nombre premier l du troisième cas, sont démontrés comme lemmes d'appoint :

```lean
-- Lemmes d'appoint écrits pour P3 (pas 1 et 2 de la démonstration en mots).
/-- Appoint, pas 1 de la démonstration en mots : la valuation contient au moins ⌊2b/l⌋. -/
theorem quotient_le_lambdaLoss (h b l : ℕ) (hl : l.Prime) : 2 * b / l ≤ lambdaLoss h b l := by
  have := Fact.mk hl
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by simp at hk; omega
  have hne : (2 * b).factorial * (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3
      ≠ 0 := mul_ne_zero (Nat.factorial_ne_zero _) (pow_ne_zero _ hP)
  have h1 : l ^ (2 * b / l) ∣ (l * (2 * b / l)).factorial := by
    have := pow_padicValNat_dvd (p := l) (n := (l * (2 * b / l)).factorial)
    rw [padicValNat_factorial_mul] at this
    exact (pow_dvd_pow l (Nat.le_add_left _ _)).trans this
  have h2 : (l * (2 * b / l)).factorial ∣ (2 * b).factorial :=
    Nat.factorial_dvd_factorial (Nat.mul_div_le _ _)
  rw [lambdaLoss.eq_1]
  exact (padicValNat_dvd_iff_le hne).1 ((h1.trans h2).trans (dvd_mul_right _ _))


/-- Appoint, pas 1 et 2 : au troisième cas (v < h³), et pour b ≥ 9801·h⁶, la valuation vaut au plus
⌊2b/l⌋ : l² > 2b, et l ne divise aucun entier de la fenêtre. -/
theorem lambdaLoss_le_quotient (h b l : ℕ) (hl : l.Prime) (hh : 1 ≤ h) (hb : 9801 * h ^ 6 ≤ b)
    (hv : lambdaLoss h b l < h ^ 3) : lambdaLoss h b l ≤ 2 * b / l := by
  have := Fact.mk hl
  have q := quotient_le_lambdaLoss h b l hl
  have h1 : 2 * b < h ^ 3 * l := (Nat.div_lt_iff_lt_mul hl.pos).1 (q.trans_lt hv)
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by simp at hk; omega
  rw [lambdaLoss.eq_1] at hv ⊢
  rw [padicValNat.mul (Nat.factorial_ne_zero _) (pow_ne_zero _ hP), padicValNat.pow] at hv ⊢
  have hvP : padicValNat l (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) = 0 := by
    by_contra hne
    have : h ^ 3 ≤ h ^ 3 * padicValNat l (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) :=
      Nat.le_mul_of_pos_right _ (Nat.pos_of_ne_zero hne)
    omega
  rw [hvP, mul_zero, add_zero]
  have hH : 0 < h ^ 3 := pow_pos (by omega) 3
  have h6 : h ^ 6 = h ^ 3 * h ^ 3 := by ring
  have hHl : h ^ 3 < l := by
    by_contra hc
    have : h ^ 3 * l ≤ h ^ 3 * h ^ 3 := Nat.mul_le_mul_left _ (by omega)
    omega
  have hl2 : 2 * b < l ^ 2 := by
    have : h ^ 3 * l < l * l := Nat.mul_lt_mul_of_pos_right hHl hl.pos
    nlinarith
  have hlog : Nat.log l (2 * b) < 2 := (Nat.log_lt_iff_lt_pow hl.one_lt (by
    have : 0 < h ^ 6 := pow_pos (by omega) 6
    omega)).2 hl2
  rw [padicValNat_factorial hlog]
  simp
```
Ensemble, ils disent : pour b ≥ 9801·h⁶ et v < h³, v = ⌊2b/l⌋, comme votre pas 2. Le second a pour hypothèse 1 ≤ h, plus faible que 20 ≤ h.

**Ce qui bloque.** Le pas 3 (l ≤ 12,5·b/h) est court. Les pas 4 à 6 demandent la borne de Tchebychev découpée en blocs dyadiques ]2ʲ·A, 2ʲ⁺¹·A], et le passage aux logarithmes réels ; c'est une preuve de plusieurs dizaines de lignes. Avec des lectures de 10 à 12 minutes, il restait au plus une ou deux lectures dans les trois quarts d'heure : je me suis arrêté à 17:38.

Sortie des deux lectures : `perte_p3_essai1.log` (premier lemme, accepté), `perte_p3_essai2.log` (les deux, acceptés). Ces lectures se faisaient dans un fichier à part, `<volume>/appoint/perte/Essai_P3.lean`, où l'énoncé P3 était écrit comme une définition (`def SommeDuTroisiemeCas : Prop`), sans théorème ; Lean l'a accepté sans erreur.

## 5. Le fichier final

`<volume>/appoint/perte/Perte.lean` : **254 lignes, 17299 octets**, sha256 `b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c`.

Ce qui vient de la preuve des auteurs (dépôt `lsernau/grh-lean`, licence Apache 2.0) :
- lignes 8 à 71 : le témoin, lignes 11 à 74 de la source, recopiées sauf le nom ;
- lignes 74 à 152 : P1. L'énoncé est celui des lignes 17 à 30 de la source, avec `hy` remplacée par la vôtre (constante du deuxième cas doublée). La preuve est celle des lignes 31 à 74 de la source, avec les changements de la section 3.4 ;
- lignes 153 à 166 : l'énoncé de P2, lignes 17 à 30 de la source, nom changé. Dans sa preuve, les lignes 167 et 168 (`M`), 169 (`A`) et 172 (`generalize`) viennent des lignes 31, 32, 35 et 36 de la source, et le `@Nat.le_of_mul_le_mul_right …` du troisième cas de la ligne 72 ;
- la définition de P3, en commentaire (lignes 188 à 195), vient de vos consignes ; les lemmes d'appoint (lignes 198 à 246) sont de moi.

```lean
import Main

open Lift Nat Module Finset Real

namespace Perte

-- Témoin : lignes 11 à 74 de src/New/Selmer/CrystallineBound.lean, recopiées telles quelles (nom changé).
/-- Local loss, crystalline case. Let L be crystalline with jumps in U'; let U, U' lie in
opposite windows `Lift.IsInJumpWindow` at b + δ (thick) or G + δ (thin), with the listed conditions
on sizes and on a Kummer chart. Assume U' lies in [−η, 0], or negative members of U' and
negative members of U are ≤ −h/2 with ≤ μ jumps per embedding in [−η, η]. Then Z_f(L) modulo
`Lift.cupOrthogonal` for crystalline lattices with jumps in U has normalised length ≤ [G_ℓ :
j(Γ)]·y if y ≥ 10⁵(rk L·⌊2λ/Q⌋·m + μλ), λ = `lambdaLoss`. -/
lemma temoin {ℓ} [hp : ThePrime ℓ] [Γ : GroupOverGp ℓ] [TopologicalSpace Γ]
    {O : CoeffRing ℓ} {L : GalLattice O Γ} (Q m h μ : ℕ) {G b δ η W} {th ε : _ →
  _} {U U'} (Q₀ : 0 < Q) (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤
  G) (hb : 99 * (G * h ^ 3 + G) ≤ b) (hm : 2 * (4 * b : ℝ).log < m) (hδ : δ < η) (hη : 99 *
  ((η + W) * Q + η + h) ≤ h ^ 3) (hU : ∀ g, IsInJumpWindow η (-ε g) (ite (th g) b G + δ) W (U g))
  (hU' : ∀ g, IsInJumpWindow η (ε g) (ite (th g) b G + δ) W (U' g)) (hL : InClass ⊤ ⊥ U' L) (c :
  (∀ g, (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -h) ∧ ∑ u ∈ Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨ ∀ g,
  U' g ⊆ Icc (-η) 0) {y : NNReal} (hy : (10 ^ 5 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * m) +
  μ * lambdaLoss h b ℓ) : ℕ) ≤ y) (k : KummerChart Γ) (ζ : k.LetterRoot O) (T s : _ → _) (hj :
  Topology.IsOpenEmbedding Γ.overGp.toGp) (hf : k.e * k.f = Γ.overGp.toGp.range.index) (he : k.e ≤
  h) (hs : ∀ g, th g ∨ Q < ℓ → th g = T (g ζ) ∧ ε g = s (g ζ)) (hu : k.IsUnramified ∧ 7 ≤ ℓ ∨ ℓ ≤
  Q ∧ ∀ z z', s z = s z') (hT : ℓ ≤ Q → ∀ᵉ (z) (a ∈ Icc 1 (ℓ.log (h ^ 3)))
  (b ∈ Icc 1 (ℓ.log (h ^ 3))), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) : O.normLength (relLength
  (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ Γ.overGp.toGp.range.index * y := by
  have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,
    natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith
  have N {n} :=
    (lambdaLoss.eq_1 h b ℓ ▸ padicValNat_dvd_iff_le (n := n) (by simp [prod_eq_zero_iff])).1
  have A := (2 * lambdaLoss h b ℓ).lt_div_mul_add Q₀
  generalize lambdaLoss .. = v, _ / Q = K at *
  have Λ : 2 * b < ℓ * (v + 1) := (lt_mul_div_succ _ hp.out.pos).trans_le (by grw [← N (.mul_right
    pow_padicValNat_dvd _), ← padicValNat_mul_div_factorial, padicValNat_factorial_mul]; lia)
  have hv i : let z := ↑(theta (k.letterTeich i)); let w :=
        (IsInJumpWindow (ite (ℓ ≤ Q) (2 * G) η) · (ite (T z)
        (b + δ) (G + δ)) W); w (-s z) (k.letterJumps ζ U i) ∧ w (s z) (k.letterJumps ζ U' i) := by
    clear * - hs hU hU' hδ hη hG hQ
    simp [← ite_add, KummerChart.letterJumps, IsInJumpWindow, -cast_ite] at *
    generalize theta _ = z; grind
  have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
    (hy.trans' (mod_cast by grw [e]; ring; omega)) ∘ forall₂_imp
    (k.mem_cupOrthogonal_of_scaledCupBounds ζ hj le_top le_rfl hL (U := U) _ ⟨·, ·⟩)
  split_ifs at hv with hl <;> simp [hl] at hu
  · have D : 2 * (b + δ) < h ^ 2 * K := by
      nlinarith only [A, Λ, hl, hQ, h.le_mul_self, (by omega : h + δ ≤ b)]
    have := (lt_pow_succ_log_self hp.out.one_lt (h ^ 3)).le
    refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_sparse_thick (by omega : _ ≤ 9 * G) hv (by
      grw [← this, D, he]; linarith) (this.trans' (by omega)) (by omega) rfl
      (by clear * - hu; tauto) (by omega) (by grw [pow_log_le_self]; linarith; omega) (by
      simpa [(k.letterFrob.coe_pow · |>.trans (pow_iterate ..))] using hT hl <| theta <|
        k.letterTeich ·) ?_ ..
    grw [KummerChart.differentExp, ite_le_sup, padicValNat_le_nat_log, M, M, M,
      (by omega : _ + m ≤ h)]
    nlinarith only [D, hb]
  -- If `h³ ≤ v`, then `v` pays for the general bound. If not, `ℓ` is at least `9 G` and divides no
  -- integer near `b`, so it divides no nonzero integer near `0`, `± G` or `± b`.
  by_cases Z : h ^ 3 ≤ v
  · refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
      and_intros <;> nlinarith only [Λ, hl, hb, hη, hδ, Z, A, (by omega : Q ≤ h ^ 3)]) .. <;> omega
  obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by
    intro; grw [ite_le_sup, mul_left_comm, tsub_mul]; omega) (by omega) (by
    intro; split <;> omega) (fun _ y A d ↦ by_contra fun o ↦ Z (N (by
    obtain _ := Int.natAbs_le_of_dvd_ne_zero d o, (by nlinarith only [Λ, Z, hb] : 9 * G ≤ ℓ)
    grw [← dvd_prod_of_mem (a := y.natAbs), ← Int.natCast_dvd.1 d] <;> simp at A ⊢; omega))) hL hv
  exact if n : h / 5 ≤ v ∧ _ then by
    grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),
      ← (M bot_le).succ_le, @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀]
    simp [hu.1.2]; norm_cast; ring; omega
  else by simp [relLength_eq_zero.2 (F (by clear * - n c; grind))]

-- P1
theorem defaut_cristallin_cas_par_cas {ℓ} [hp : ThePrime ℓ] [Γ : GroupOverGp ℓ] [TopologicalSpace Γ]
    {O : CoeffRing ℓ} {L : GalLattice O Γ} (Q m h μ : ℕ) {G b δ η W} {th ε : _ →
  _} {U U'} (Q₀ : 0 < Q) (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤
  G) (hb : 99 * (G * h ^ 3 + G) ≤ b) (hm : 2 * (4 * b : ℝ).log < m) (hδ : δ < η) (hη : 99 *
  ((η + W) * Q + η + h) ≤ h ^ 3) (hU : ∀ g, IsInJumpWindow η (-ε g) (ite (th g) b G + δ) W (U g))
  (hU' : ∀ g, IsInJumpWindow η (ε g) (ite (th g) b G + δ) W (U' g)) (hL : InClass ⊤ ⊥ U' L) (c :
  (∀ g, (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -h) ∧ ∑ u ∈ Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨ ∀ g,
  U' g ⊆ Icc (-η) 0) {y : NNReal} (hy : (if ℓ ≤ Q then 2 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b ℓ then
    4 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b ℓ then
    11 * (μ * (2 * lambdaLoss h b ℓ + 3) + finrank O L * (W + 1))
  else 0 : ℕ) ≤ y) (k : KummerChart Γ) (ζ : k.LetterRoot O) (T s : _ → _) (hj :
  Topology.IsOpenEmbedding Γ.overGp.toGp) (hf : k.e * k.f = Γ.overGp.toGp.range.index) (he : k.e ≤
  h) (hs : ∀ g, th g ∨ Q < ℓ → th g = T (g ζ) ∧ ε g = s (g ζ)) (hu : k.IsUnramified ∧ 7 ≤ ℓ ∨ ℓ ≤
  Q ∧ ∀ z z', s z = s z') (hT : ℓ ≤ Q → ∀ᵉ (z) (a ∈ Icc 1 (ℓ.log (h ^ 3)))
  (b ∈ Icc 1 (ℓ.log (h ^ 3))), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) : O.normLength (relLength
  (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ Γ.overGp.toGp.range.index * y := by
  have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,
    natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith
  have N {n} :=
    (lambdaLoss.eq_1 h b ℓ ▸ padicValNat_dvd_iff_le (n := n) (by simp [prod_eq_zero_iff])).1
  have A := (2 * lambdaLoss h b ℓ).lt_div_mul_add Q₀
  generalize lambdaLoss .. = v, _ / Q = K at *
  have Λ : 2 * b < ℓ * (v + 1) := (lt_mul_div_succ _ hp.out.pos).trans_le (by grw [← N (.mul_right
    pow_padicValNat_dvd _), ← padicValNat_mul_div_factorial, padicValNat_factorial_mul]; lia)
  have hv i : let z := ↑(theta (k.letterTeich i)); let w :=
        (IsInJumpWindow (ite (ℓ ≤ Q) (2 * G) η) · (ite (T z)
        (b + δ) (G + δ)) W); w (-s z) (k.letterJumps ζ U i) ∧ w (s z) (k.letterJumps ζ U' i) := by
    clear * - hs hU hU' hδ hη hG hQ
    simp [← ite_add, KummerChart.letterJumps, IsInJumpWindow, -cast_ite] at *
    generalize theta _ = z; grind
  have ex {x} (e : ((2 * 10 ^ 4 * (finrank O L * (K * x)) : ℕ) : NNReal) ≤ y) :=
    normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))
    (e.trans' (mod_cast le_of_eq (by ring))) ∘ forall₂_imp
    (k.mem_cupOrthogonal_of_scaledCupBounds ζ hj le_top le_rfl hL (U := U) _ ⟨·, ·⟩)
  split_ifs at hv with hl <;> simp [hl] at hu
  · simp only [hl, ↓reduceIte] at hy
    have D : 2 * (b + δ) < h ^ 2 * K := by
      nlinarith only [A, Λ, hl, hQ, h.le_mul_self, (by omega : h + δ ≤ b)]
    have := (lt_pow_succ_log_self hp.out.one_lt (h ^ 3)).le
    refine ex hy fun _ _ _ _ P _ ↦ P.scaledCupBounds_sparse_thick (by omega : _ ≤ 9 * G) hv (by
      grw [← this, D, he]; linarith) (this.trans' (by omega)) (by omega) rfl
      (by clear * - hu; tauto) (by omega) (by grw [pow_log_le_self]; linarith; omega) (by
      simpa [(k.letterFrob.coe_pow · |>.trans (pow_iterate ..))] using hT hl <| theta <|
        k.letterTeich ·) ?_ ..
    grw [KummerChart.differentExp, ite_le_sup, padicValNat_le_nat_log, M, M, M,
      (by omega : _ + m ≤ h)]
    nlinarith only [D, hb]
  -- If `h³ ≤ v`, then `v` pays for the general bound. If not, `ℓ` is at least `9 G` and divides no
  -- integer near `b`, so it divides no nonzero integer near `0`, `± G` or `± b`.
  by_cases Z : h ^ 3 ≤ v
  · simp only [hl, Z, ↓reduceIte] at hy
    -- Le lemme `scaledCupBounds_two_sizes` est appliqué ici avec b + δ : son exposant cite
    -- `ℓ.log (2 * (b + δ))`. On le relie à `ℓ.log (2 * b)` de l'hypothèse : il y a au plus 1 d'écart.
    have e : ((2 * 10 ^ 4 * (finrank O L * (K * (ℓ.log (2 * (b + δ)) + 1))) : ℕ) : NNReal) ≤ y := by
      refine hy.trans' (mod_cast ?_)
      have hb0 : 0 < b := by have := pow_pos (by omega : 0 < h) 3; omega
      have h1 : ℓ.log (2 * (b + δ)) ≤ ℓ.log (2 * b * ℓ) :=
        Nat.log_mono_right (by have := Nat.mul_le_mul_left (2 * b) hp.out.two_le; omega)
      rw [Nat.log_mul_base hp.out.one_lt (by omega)] at h1
      calc _ ≤ 2 * 10 ^ 4 * (finrank O L * (K * (2 * (ℓ.log (2 * b) + 1)))) := by gcongr; omega
        _ = 4 * 10 ^ 4 * (finrank O L * (K * (ℓ.log (2 * b) + 1))) := by ring
    refine ex e fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by
      and_intros <;> nlinarith only [Λ, hl, hb, hη, hδ, Z, A, (by omega : Q ≤ h ^ 3)]) .. <;> omega
  obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by
    intro; grw [ite_le_sup, mul_left_comm, tsub_mul]; omega) (by omega) (by
    intro; split <;> omega) (fun _ y A d ↦ by_contra fun o ↦ Z (N (by
    obtain _ := Int.natAbs_le_of_dvd_ne_zero d o, (by nlinarith only [Λ, Z, hb] : 9 * G ≤ ℓ)
    grw [← dvd_prod_of_mem (a := y.natAbs), ← Int.natCast_dvd.1 d] <;> simp at A ⊢; omega))) hL hv
  exact if n : h / 5 ≤ v ∧ _ then by
    simp only [hl, Z, ↓reduceIte] at hy
    split_ifs at hy with h3
    · grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf]
      simp [hu.1.2]; norm_cast; ring_nf; omega
    · exact absurd n.1 h3
  else by simp [relLength_eq_zero.2 (F (by clear * - n c; grind))]

-- P2
theorem defaut_cristallin_origine {ℓ} [hp : ThePrime ℓ] [Γ : GroupOverGp ℓ] [TopologicalSpace Γ]
    {O : CoeffRing ℓ} {L : GalLattice O Γ} (Q m h μ : ℕ) {G b δ η W} {th ε : _ →
  _} {U U'} (Q₀ : 0 < Q) (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤
  G) (hb : 99 * (G * h ^ 3 + G) ≤ b) (hm : 2 * (4 * b : ℝ).log < m) (hδ : δ < η) (hη : 99 *
  ((η + W) * Q + η + h) ≤ h ^ 3) (hU : ∀ g, IsInJumpWindow η (-ε g) (ite (th g) b G + δ) W (U g))
  (hU' : ∀ g, IsInJumpWindow η (ε g) (ite (th g) b G + δ) W (U' g)) (hL : InClass ⊤ ⊥ U' L) (c :
  (∀ g, (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -h) ∧ ∑ u ∈ Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨ ∀ g,
  U' g ⊆ Icc (-η) 0) {y : NNReal} (hy : (10 ^ 5 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * m) +
  μ * lambdaLoss h b ℓ) : ℕ) ≤ y) (k : KummerChart Γ) (ζ : k.LetterRoot O) (T s : _ → _) (hj :
  Topology.IsOpenEmbedding Γ.overGp.toGp) (hf : k.e * k.f = Γ.overGp.toGp.range.index) (he : k.e ≤
  h) (hs : ∀ g, th g ∨ Q < ℓ → th g = T (g ζ) ∧ ε g = s (g ζ)) (hu : k.IsUnramified ∧ 7 ≤ ℓ ∨ ℓ ≤
  Q ∧ ∀ z z', s z = s z') (hT : ℓ ≤ Q → ∀ᵉ (z) (a ∈ Icc 1 (ℓ.log (h ^ 3)))
  (b ∈ Icc 1 (ℓ.log (h ^ 3))), T z → T (z ^ ℓ ^ a) → ¬T (z ^ ℓ ^ (a + b))) : O.normLength (relLength
  (crysCocycles L.ρ) (cupOrthogonal (InClass ⊤ ⊥ U) L)) ≤ Γ.overGp.toGp.range.index * y := by
  have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,
    natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith
  have A := (2 * lambdaLoss h b ℓ).lt_div_mul_add Q₀
  refine defaut_cristallin_cas_par_cas Q m h μ Q₀ hQ hG hb hm hδ hη hU hU' hL c
    (hy.trans' (Nat.cast_le.mpr ?_)) k ζ T s hj hf he hs hu hT
  generalize lambdaLoss .. = v, _ / Q = K at *
  have h99 : 99 ≤ h := by omega
  have M3 : ℓ.log (h ^ 3) < m := M
  have M2 : ℓ.log (2 * b) < m := M
  have M0 : ℓ.log 0 < m := M
  split_ifs with h1 h2 h3
  · calc _ ≤ 2 * 10 ^ 4 * (finrank O L * (K * m)) := by gcongr; omega
      _ ≤ _ := by omega
  · calc _ ≤ 4 * 10 ^ 4 * (finrank O L * (K * m)) := by gcongr; omega
      _ ≤ _ := by omega
  · have hWK : W + 1 ≤ K := @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀
    have hKm : W + 1 ≤ K * m := hWK.trans (Nat.le_mul_of_pos_right K (by omega))
    calc _ ≤ 11 * (μ * (6 * v) + finrank O L * (K * m)) := by gcongr; omega
      _ ≤ _ := by ring_nf; omega
  · exact Nat.zero_le _

-- P3 : non démontré dans le temps donné. L'énoncé reste en commentaire, sans théorème.
/-
/-- P3. Le besoin du troisième cas, additionné sur des nombres premiers : au plus 100·b·log h. -/
def SommeDuTroisiemeCas : Prop :=
  ∀ (h b : ℕ) (T : Finset ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b →
    (∀ l ∈ T, l.Prime ∧ h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3) →
    ∑ l ∈ T, ((2 * lambdaLoss h b l + 3 : ℕ) : ℝ) * Real.log l ≤ 100 * b * Real.log h
-/

-- Lemmes d'appoint écrits pour P3 (pas 1 et 2 de la démonstration en mots).
/-- Appoint, pas 1 de la démonstration en mots : la valuation contient au moins ⌊2b/l⌋. -/
theorem quotient_le_lambdaLoss (h b l : ℕ) (hl : l.Prime) : 2 * b / l ≤ lambdaLoss h b l := by
  have := Fact.mk hl
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by simp at hk; omega
  have hne : (2 * b).factorial * (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3
      ≠ 0 := mul_ne_zero (Nat.factorial_ne_zero _) (pow_ne_zero _ hP)
  have h1 : l ^ (2 * b / l) ∣ (l * (2 * b / l)).factorial := by
    have := pow_padicValNat_dvd (p := l) (n := (l * (2 * b / l)).factorial)
    rw [padicValNat_factorial_mul] at this
    exact (pow_dvd_pow l (Nat.le_add_left _ _)).trans this
  have h2 : (l * (2 * b / l)).factorial ∣ (2 * b).factorial :=
    Nat.factorial_dvd_factorial (Nat.mul_div_le _ _)
  rw [lambdaLoss.eq_1]
  exact (padicValNat_dvd_iff_le hne).1 ((h1.trans h2).trans (dvd_mul_right _ _))


/-- Appoint, pas 1 et 2 : au troisième cas (v < h³), et pour b ≥ 9801·h⁶, la valuation vaut au plus
⌊2b/l⌋ : l² > 2b, et l ne divise aucun entier de la fenêtre. -/
theorem lambdaLoss_le_quotient (h b l : ℕ) (hl : l.Prime) (hh : 1 ≤ h) (hb : 9801 * h ^ 6 ≤ b)
    (hv : lambdaLoss h b l < h ^ 3) : lambdaLoss h b l ≤ 2 * b / l := by
  have := Fact.mk hl
  have q := quotient_le_lambdaLoss h b l hl
  have h1 : 2 * b < h ^ 3 * l := (Nat.div_lt_iff_lt_mul hl.pos).1 (q.trans_lt hv)
  have hP : (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 fun k hk => by simp at hk; omega
  rw [lambdaLoss.eq_1] at hv ⊢
  rw [padicValNat.mul (Nat.factorial_ne_zero _) (pow_ne_zero _ hP), padicValNat.pow] at hv ⊢
  have hvP : padicValNat l (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) = 0 := by
    by_contra hne
    have : h ^ 3 ≤ h ^ 3 * padicValNat l (∏ k ∈ Finset.Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) :=
      Nat.le_mul_of_pos_right _ (Nat.pos_of_ne_zero hne)
    omega
  rw [hvP, mul_zero, add_zero]
  have hH : 0 < h ^ 3 := pow_pos (by omega) 3
  have h6 : h ^ 6 = h ^ 3 * h ^ 3 := by ring
  have hHl : h ^ 3 < l := by
    by_contra hc
    have : h ^ 3 * l ≤ h ^ 3 * h ^ 3 := Nat.mul_le_mul_left _ (by omega)
    omega
  have hl2 : 2 * b < l ^ 2 := by
    have : h ^ 3 * l < l * l := Nat.mul_lt_mul_of_pos_right hHl hl.pos
    nlinarith
  have hlog : Nat.log l (2 * b) < 2 := (Nat.log_lt_iff_lt_pow hl.one_lt (by
    have : 0 < h ^ 6 := pow_pos (by omega) 6
    omega)).2 hl2
  rw [padicValNat_factorial hlog]
  simp


#print axioms temoin
#print axioms defaut_cristallin_cas_par_cas
#print axioms defaut_cristallin_origine
#print axioms quotient_le_lambdaLoss
#print axioms lambdaLoss_le_quotient

end Perte
```

Sortie de Lean sur le fichier entier (`<volume>/journaux/perte_final.log`). Seuls les deux messages « Try this: ring_nf » du témoin sont retirés ici, ils sont décrits en 3.1 ; le reste est tel quel :
```
17:37:25
'Perte.temoin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.defaut_cristallin_cas_par_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.defaut_cristallin_origine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.quotient_le_lambdaLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.lambdaLoss_le_quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 895.34 s
```

## 6. Étape 4

Dans le dossier vérifié (`<volume>/journaux/perte_etape4.log`) :
```
18:00:46
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 662.98 s
```
La copie, hors du conteneur (`du -sb`, `du -sh`, `diff -rq` des deux `src`) :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
Seul `New/Data/Magnitudes.lean` diffère, comme attendu. Je n'ai rien changé.

## 7. Programmes et fichiers d'appoint

- `<volume>/appoint/perte/Etape1_perte.lean` : étape 1.
- `<volume>/appoint/perte/Perte.lean` : le fichier final (écrasé à chaque lecture de l'étape 2 ; les journaux gardent chaque sortie).
- `<volume>/appoint/perte/Essai_P3.lean` : l'étape 3, avec les deux lemmes d'appoint.
- `<volume>/appoint/perte/Etats.lean` : P1 seul, avec les sondes de la section 3.5 (version de la seconde lecture ; la première ne différait que par la façon de nommer `hy` dans les sondes).
- `<travail>/run.sh` : copie un fichier vers `<volume>/appoint/perte/` et le fait lire par `lake env lean` dans le bac à sable ; `<travail>/ecrire_rapport.py` : écrit ce rapport à partir des journaux. Les morceaux du fichier final sont gardés à part dans `<travail>/` (`temoin.lean`, `enonce_P1.txt`, `preuve_P1.txt`, `enonce_P2.txt`, `preuve_P2.txt`), ainsi que les versions des lectures 1 et 2 de la preuve de P1.
- Journaux : `<volume>/journaux/perte_*.log`.

## 8. Écarts, ce qui n'a pas été fait, ce qui m'a surpris

- **La constante du deuxième cas de P1 est doublée** (section 3.3). C'est la seule adaptation d'énoncé. Votre tableau écrit `ℓ.log (2 * b)` au deuxième cas ; la preuve d'origine passe par `ℓ.log (2 * (b + δ))`.
- **P2 est démontré avec cette constante adaptée** : il dit que l'ancienne hypothèse entraîne la nouvelle, avec 4·10⁴ au deuxième cas.
- **`theorem` au lieu de `lemma`** pour P1 et P2. Le témoin garde `lemma`.
- **P3 non démontré**, arrêté à 17:38, avant la fin des trois quarts d'heure, faute de temps pour une lecture de plus qui aurait pu aboutir.
- **Les lectures étaient lentes** (7 à 15 minutes chacune, contre 15 secondes aux séances précédentes), parce que la mémoire de la machine était prise par d'autres programmes. Je ne les ai pas arrêtés. Les temps du tableau sont surtout des attentes.
- **Le premier et le troisième cas de P1** sont passés avec vos constantes, sans le terme μ · v. Votre lecture est confirmée pour ces deux cas et pour le quatrième ; pour le deuxième, elle l'est à un facteur 2 près, et la raison est le δ, pas le μ · v.
- **`simp only [n.1]` n'a pas réécrit** la condition du troisième `if` de `hy`. Je l'ai remplacé par `split_ifs`, sans chercher la cause.
- **Le relevé des buts (section 3.5) est incomplet** : mes sondes sur `hy` ont échoué deux fois ; le type de `hy` vient du contexte affiché par une erreur de la seconde lecture. Le fichier final n'est pas concerné.
- Le préambule de l'étape 1 est celui de `Enonces.lean` (203 lignes) ; l'énoncé de P3 a été écrit dans le même espace de noms `Perte` que P1 et P2.

Ce rapport dit si Lean accepte un énoncé plus serré du défaut cristallin, écrit cas par cas, et une borne de la somme de son troisième cas. Il ne démontre rien sur ζ, et il ne dit pas que la chaîne de la preuve de novembre pouvait être plus longue : deux autres comparaisons la tiennent au même endroit.
