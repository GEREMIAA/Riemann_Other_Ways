# Les poids, et la borne dite avec le caractère quadratique

Rapport écrit le 21 décembre 2026 en suivant `poids_et_caracteres_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit et la copie n'a pas été touchée.

**En bref.**
- **Étape 1.** Les deux lemmes sur les poids existent sous les noms donnés. Leurs fiches et leurs sources sont recopiées plus bas.
- **Étape 2.** Lean est en version 4.35.0, et Mathlib au commit `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- **Étape 3.** Lean a accepté les quatre énoncés C1 à C4, le facultatif C4 compris, sans en adapter aucun. Les quatre dépendent seulement de `propext`, `Classical.choice` et `Quot.sound`. Le fichier final ne contient ni `sorry`, ni `axiom`, ni `native_decide`.

## 1. État, bac à sable, durées, licence

État retrouvé (`<volume>/journaux/poids_etape0.log`) :
```
15:08:24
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
duree 92.43 s
```
- **Dépôt et licence.** Dépôt `lsernau/grh-lean`, dossier `grh-compact`, licence **Apache 2.0** (`LICENSE`, `NOTICE`). Les extraits des étapes 1 et 2 en dépendent. Le fichier Lean de l'étape 3 n'en contient aucun extrait.
- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les fichiers d'appoint ont été écrits hors du conteneur, dans `<volume>/appoint/stepanov/`.
- **Lectures Lean.** Toutes se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : les sources de l'étape 1.2, la recherche dans `graphe.tsv`, `lean-toolchain` et `lake-manifest.json`, l'empreinte de `Stepanov3.lean`, la lecture des sources de Mathlib (pour vérifier le nom des lemmes), et la taille et le `diff -rq` de la copie.
- **Durées** :
  - étape 0 : 92,43 s, à partir de 15:08:24 ;
  - étape 1 : 15,06 s ;
  - étape 2 : une lecture de fichiers, et un `lean --version` ;
  - étape 3 : de 15:11:07 (énoncés seuls) à 15:15:06 (fin de la lecture du fichier final), soit environ 4 minutes ;
  - étape 4 : 14,25 s.

Dans les sorties recopiées, le chemin `/travail/appoint/...` vu du conteneur est écrit `<volume>/appoint/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Étape 1 : deux lemmes sur les poids

### 2.1 Les fiches

Le fichier `<volume>/appoint/stepanov/Etape1_poids.lean` reprend les 203 premières lignes de `Enonces.lean` sans changement (vérifié par `cmp`). Il se termine par ces lignes :
```
#fiche Data.w_le_nominalWeight_add
#fiche Data.nominalWeight_add_le
#comparaisons Data.w_le_nominalWeight_add
#comparaisons Data.nominalWeight_add_le
#appuis Data.w_le_nominalWeight_add
#appuis Data.nominalWeight_add_le
```
Les deux `#appuis` servent à l'étape 1.3.

**Noms.** Les deux existent tels quels dans `graphe.tsv`, chacun sur une seule ligne, dans le module `New.Data.Weights` :
- nom donné `Data.w_le_nominalWeight_add` / nom trouvé `Data.w_le_nominalWeight_add` ;
- nom donné `Data.nominalWeight_add_le` / nom trouvé `Data.nominalWeight_add_le`.

Sortie de Lean, telle quelle (`<volume>/journaux/poids_etape1.log`) :
```
15:09:57
@@FICHE Data.w_le_nominalWeight_add	thm	New.Data.Weights	lignes 34-37
@@CHECK
Data.w_le_nominalWeight_add {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) :
  ↑(D.w j σ) ≤ D.nominalWeight σ + D.x ^ 42
@@DOC
For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight
w(σ) by at most x^42. 
@@FINFICHE
@@FICHE Data.nominalWeight_add_le	thm	New.Data.Weights	lignes 23-27
@@CHECK
Data.nominalWeight_add_le {P : Parameters} (D : Data P) (σ : D.Φ) : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b
@@DOC
At every infinite place σ of E, the nominal weight w(σ) = `Data.nominalWeight` σ satisfies w(σ)
+ x⁴² ≤ 2b. 
@@FINFICHE
@@CMP Data.w_le_nominalWeight_add : 1 applications, dont 1 retenues ; déclarations parcourues : 3
@@APP Data.le_of_hasLogBound	dans Data.w_le_nominalWeight_add	retenue : oui	instance de m : oui	F ou G cite m : oui	F ou G cite ϱ : non
  F  = (51 car.) ↑P.N₀ * ↑(towerDeg D.s) + (2 * ↑D.m * ↑D.h + ↑D.h₂)
  G  = (8 car.) D.x ^ 42
  l  = (384 car.) max ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0))
    (max
        ((if true = true then 2 else 0) + (D.logX / 2 + if true = true then 2 else 0) +
          (40 * D.logX + if true = true then 27 else 0))
        (40 * D.logX + if true = true then 25 else 0) +
      if true = true then 1 else 0) +
  if true = true then 1 else 0
  l' = (12 car.) ↑42 * D.logX
@@FINCMP
@@CMP Data.nominalWeight_add_le : 1 applications, dont 0 retenues ; déclarations parcourues : 4
@@APP Data.le_of_hasLogBound	dans Data.nominalWeight_add_le	retenue : non	instance de m : non	F ou G cite m : non	F ou G cite ϱ : non
  F  = (40 car.) ↑P.N₀ * ↑(towerDeg D.s) / D.x + D.x ^ 42
  G  = (3 car.) D.b
  l  = (167 car.) max ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) + -D.logX)
    (↑42 * D.logX) +
  if true = true then 1 else 0
  l' = (6 car.) D.logB
@@FINCMP
@@DECL Data.w_le_nominalWeight_add : appuis directs écrits à la main 41 ; gardés 1 ; déclarations parcourues 3
@@LISTE [Data,
 Parameters,
 towerDeg,
 Data.N₁,
 Data.a,
 Data.c_ge,
 Data.h,
 Data.hasLogBound_add,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.h₂,
 Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat,
 Data.instHasLogBoundCastRealHHAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealH₂HAddHMulOfNatLogXIteEqBoolTrue,
 Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue,
 Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogBoundOfNatRealIteEqBoolTrue,
 Data.instHasLogLowerInvRealNegOfHasLogUpper,
 Data.le_of_hasLogBound,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.m,
 Data.nominalWeight,
 Data.roundUp,
 Data.roundUp_mem_Icc,
 Data.s,
 Data.scale,
 Data.thick,
 Data.w,
 Data.x,
 Data.x₁,
 Data.Φ,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instNeZeroNatN₀,
 Parameters.Φ]
@@APPUI Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	cite : [Data.m]
@@FICHE Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue	thm	New.Data.Magnitudes	lignes 131-131
@@CHECK
Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue {P : Parameters} (D : Data P) {u : Bool} :
  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)
@@DOC
(aucun)
@@FINFICHE
@@FINDECL
@@DECL Data.nominalWeight_add_le : appuis directs écrits à la main 32 ; gardés 0 ; déclarations parcourues 4
@@LISTE [Data,
 Parameters,
 towerDeg,
 Data.N₁,
 Data.a,
 Data.b,
 Data.c_ge,
 Data.hasLogBound_add,
 Data.hasLogBound_mul,
 Data.hasLogBound_natCast,
 Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB,
 Data.instHasLogBoundExp,
 Data.instHasLogBoundHDivRealHAddOfInv,
 Data.instHasLogBoundHPowRealNatHMulCast,
 Data.instHasLogUpperInvRealNegOfHasLogLower,
 Data.le_of_hasLogBound,
 Data.logB,
 Data.logX,
 Data.logX₁,
 Data.nominalWeight,
 Data.nominalWeight_mem_Icc,
 Data.roundUp,
 Data.roundUp_mem_Icc,
 Data.s,
 Data.scale,
 Data.x,
 Data.x₁,
 Data.Φ,
 Parameters.N₀,
 Parameters.c,
 Parameters.d,
 Parameters.instNeZeroNatN₀]

@@FINDECL
code 0
duree 15.06 s
```
**Les sources**, recopiées de `src/New/Data/Weights.lean` (Apache 2.0).

Lignes 34 à 37, `Data.w_le_nominalWeight_add`, avec son commentaire :
```lean
/-- For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight
w(σ) by at most x^42. -/
lemma w_le_nominalWeight_add : D.w j σ ≤ D.nominalWeight σ + D.x ^ 42 := by
  simp; split <;> grw [hj, D.roundUp_mem_Icc.2] <;> simpa [add_assoc] using D.le_of_hasLogBound
```
Lignes 23 à 27, `Data.nominalWeight_add_le`, avec son commentaire :
```lean
/-- At every infinite place σ of E, the nominal weight w(σ) = `Data.nominalWeight` σ satisfies w(σ)
+ x⁴² ≤ 2b. -/
lemma nominalWeight_add_le : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b := by
  grw [(nominalWeight_mem_Icc ..).2, a, D.roundUp_mem_Icc.2, two_mul, add_div,
    add_assoc]; simpa using D.le_of_hasLogBound
```
**Les trois nombres de `#comparaisons`.**
- `Data.w_le_nominalWeight_add` : **1 application, 1 retenue**, 3 déclarations parcourues.
  - C'est `Data.le_of_hasLogBound`, retenue par « instance de m : oui » et « F ou G cite m : oui ».
  - F = ↑P.N₀ * ↑(towerDeg D.s) + (2 * ↑D.m * ↑D.h + ↑D.h₂), G = D.x ^ 42.
- `Data.nominalWeight_add_le` : **1 application, 0 retenue**, 4 déclarations parcourues.
  - L'application est `Data.le_of_hasLogBound`, avec F = ↑P.N₀ * ↑(towerDeg D.s) / D.x + D.x ^ 42 et G = D.b. Les trois indicateurs valent « non ».
- Les valeurs de l et l' sont dans la sortie ci-dessus.

### 2.2 Les définitions de `nominalWeight` et de `w`, et l'en-tête

Ni l'une ni l'autre n'est dans `Weights.lean`. `graphe.tsv` les place dans le module `New.Data.AdmissibleData` (genre `def`). Elles sont recopiées de `src/New/Data/AdmissibleData.lean` (Apache 2.0), lignes 129 à 134 :

```lean
/-- The weight w_j(σ) = w_j⁻(σ) + h₂ at the infinite place σ, with h₂ half the gap h and
w_j⁻(σ) = b₁ + jh if σ is thick, b₂ + jh if not. -/
def w (σ : D.Φ) := ite (σ ∈ D.thick) D.b₁ D.b₂ + j * D.h + D.h₂

/-- The real weight w(σ), equal to a/x if the infinite place σ is thick and to a/x₁ otherwise. -/
def nominalWeight (σ : D.Φ) := D.a / ite (σ ∈ D.thick) D.x D.x₁
```
Le commentaire d'en-tête de `Weights.lean` (lignes 3 à 5) :
```lean
/-! Set-up for this proof: size bookkeeping for the data of this proof.

This file: Size comparisons among nominal weights and weights of the lifts. -/
```
Le `Weights.lean` déclare aussi (ligne 12) `attribute [local simp] w nominalWeight b₁ b₂` : les deux définitions y sont dépliées par `simp`.

### 2.3 Les lemmes écrits à la main que citent les preuves

Les noms viennent de `#appuis` (sortie ci-dessus, lignes `@@LISTE`) : 41 appuis directs pour `w_le_nominalWeight_add`, 32 pour `nominalWeight_add_le`. Les appuis mêlent des définitions, des structures et des lemmes. Je ne garde que ceux dont `graphe.tsv` donne le genre `thm`. Les noms d'instances sont gardés, parce que `graphe.tsv` les classe `thm`.

**`Data.w_le_nominalWeight_add`** : 18 lemmes.
`Data.c_ge`, `Data.hasLogBound_add`, `Data.hasLogBound_mul`, `Data.hasLogBound_natCast`, `Data.instHasLogBoundCastRealAHAddLogBLogXIteEqBoolTrueOfNat`, `Data.instHasLogBoundCastRealHHAddHMulOfNatLogXIteEqBoolTrue`, `Data.instHasLogBoundCastRealH₂HAddHMulOfNatLogXIteEqBoolTrue`, `Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue`, `Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB`, `Data.instHasLogBoundExp`, `Data.instHasLogBoundHDivRealHAddOfInv`, `Data.instHasLogBoundHPowRealNatHMulCast`, `Data.instHasLogBoundOfNatRealIteEqBoolTrue`, `Data.instHasLogLowerInvRealNegOfHasLogUpper`, `Data.le_of_hasLogBound`, `Data.roundUp_mem_Icc`, `Data.scale`, `Parameters.instNeZeroNatN₀`

**`Data.nominalWeight_add_le`** : 14 lemmes.
`Data.c_ge`, `Data.hasLogBound_add`, `Data.hasLogBound_mul`, `Data.hasLogBound_natCast`, `Data.instHasLogBoundCastRealTowerDegSHAddHMulOfNatLogXIteEqBoolTrueHDivLogLogB`, `Data.instHasLogBoundExp`, `Data.instHasLogBoundHDivRealHAddOfInv`, `Data.instHasLogBoundHPowRealNatHMulCast`, `Data.instHasLogUpperInvRealNegOfHasLogLower`, `Data.le_of_hasLogBound`, `Data.nominalWeight_mem_Icc`, `Data.roundUp_mem_Icc`, `Data.scale`, `Parameters.instNeZeroNatN₀`

Ni `w_le_nominalWeight_add` ni `nominalWeight_add_le` ne cite l'autre.

## 3. Étape 2 : la version de Lean et le commit de Mathlib

1. Le contenu de `lean-toolchain` (dossier `grh-compact`), tel quel :
```
leanprover/lean4:v4.35.0
```
2. Dans `lake-manifest.json`, l'entrée du paquet `mathlib`, réduite aux six champs demandés. Aucun ne contient de chemin de la machine ; rien n'est remplacé.
```json
{
  "name": "mathlib",
  "url": "https://github.com/leanprover-community/mathlib4",
  "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
  "inputRev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
  "scope": "",
  "type": "git"
}
```
3. La première ligne de `lean --version` dans le conteneur (`<volume>/journaux/poids_etape2.log`) :
```
Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)
```
Le fichier de projet n'a pas été créé.

## 4. Étape 3 : les quatre énoncés

### 4.1 Le tableau

`Stepanov3.lean` a d'abord été vérifié : 1 680 lignes, 82 394 octets, empreinte `d837256d8fb11ef71c92a3e9a439faea8157bfc92fa1517a58112c95147072ff`, comme attendu. Ses lignes 1 à 1 659 (tout sauf les `#print axioms` et `end Dossier`) commencent `Stepanov4.lean`, vérifié par `cmp`.

Les énoncés ont d'abord été lus seuls, sans preuve (`Phrases4.lean`). Lean les a acceptés comme phrases du premier coup, code 0 (`<volume>/journaux/poids_phrases.log`, 15:11:07).

Ensuite C1, C2 et C3 ont été écrits ensemble, puis C4 seul. Le temps va de la fin de la lecture réussie précédente à la fin de la lecture réussie qui clôt l'énoncé.

| Énoncé | Résultat | Temps | Lectures par Lean | Lignes de la preuve | Se sert de |
|---|---|---|---|---|---|
| C1 `PointsEtCaractere` (`points_et_caractere`) | démontré | C1–C3 ensemble : 15:11:22 → 15:11:49, 27 s | 1 | 6 (lignes 1704–1709) | `compte_points_corps` ; appoint `racines_et_caractere` (par `nb_racines_corps`, `quadraticChar_eq_pow_of_char_ne_two`) |
| C2 `SommeDeCaracteres` (`somme_de_caracteres`) | démontré | C1–C3 ensemble | 1 | 11 (lignes 1712–1722) | C1, `exposant_un_demi` |
| C3 `ExposantUnDemiPremier` (`exposant_un_demi_premier`) | démontré | C1–C3 ensemble | 1 | 5 (lignes 1725–1729) | `exposant_un_demi`, `ZMod.ringChar_zmod_n`, `ZMod.card` |
| C4 `SommesDePuissances` (`sommes_de_puissances`) | démontré | 15:11:53 → 15:14:18, 2 min 25 s | 1 (puis une relecture dans le fichier final, voir 4.1) | 77 (lignes 1766–1842) | aucun énoncé du dossier ; appoints `norme_somme_geom`, `norme_carre_somme` |

Le nombre de lignes compte la ligne `theorem` et la preuve, sans les appoints. Les numéros sont ceux du fichier final.

**Ce qui a changé après la première lecture réussie.** Dans chaque cas, la preuve a changé ; l'énoncé, jamais.
- **C1–C3** : la lecture (`poids_essai1.log`) a été acceptée, avec cinq avertissements de style : deux arguments de `simp` inutiles, et un `<;> norm_num` qui ne servait pas. Je les ai retirés. Le texte corrigé a été relu avec C4, dans `Essai2.lean`, sans avertissement de style.
- **C4** : la lecture (`poids_essai2.log`) a été acceptée. La sortie avait un avertissement de plus que les douze hérités : `mul_le_one₀` est déprécié dans ce Mathlib, « No replacement ». Je ne l'ai vu qu'à la première lecture du fichier final, parce que mon filtre d'affichage masquait les lignes « deprecated ». Je l'ai remplacé par `mul_le_mul … |>.trans`, puis j'ai relu le fichier final. Le journal `poids_final.log` est celui de cette seconde lecture : la première a été écrasée.

**La preuve de C4**, en mots. Elle diffère des deux voies de la marche à suivre : elle n'emploie ni compacité ni fraction rationnelle.
- Par l'absurde, soit ρ le plus grand des ‖ω_i‖, atteint en i₁, avec ρ > R. On pose u_i = ω_i/ρ, puis t_n = Σ u_i^n, et q = R/ρ < 1.
- **Majoration.** ‖t_n‖ ≤ C·q^n pour n ≥ 1, donc Σ_{n=1}^{N} ‖t_n‖² ≤ C²/(1 − q²), quel que soit N.
- **Minoration.** ‖t_n‖² = Σ_{i,j} Re (u_i·ū_j)^n (`norme_carre_somme`). Pour chaque couple, w = u_i·ū_j est de module ≤ 1, et :
  - si w ≠ 1, |Σ_{n=1}^{N} w^n| ≤ 2/‖w − 1‖ (`norme_somme_geom`) ;
  - le couple (i₁, i₁) donne w = 1, donc une somme égale à N.
  - Ainsi Σ_{n=1}^{N} ‖t_n‖² ≥ N − B, où B = Σ_{couples} 2/‖w − 1‖ ne dépend pas de N.
- Avec N > B + C²/(1 − q²), on obtient la contradiction.

### 4.2 Énoncés adaptés

**Aucun.** Le bloc de code de la marche à suivre est recopié caractère pour caractère : les lignes 1 661 à 1 689 du fichier final, vérifiées par `cmp`.

### 4.3 Énoncés non démontrés

**Aucun.**

### 4.4 Les lemmes d'appoint

- `racines_et_caractere` (lignes 1694–1701) :
```lean
theorem racines_et_caractere {L : Type*} [Field L] [Fintype L] [DecidableEq L]
    (hF : ringChar L ≠ 2) (c : L) :
    ((Finset.univ.filter fun y : L => y ^ 2 = c).card : ℤ) = 1 + quadraticChar L c
```
- `norme_somme_geom` (lignes 1732–1748) :
```lean
theorem norme_somme_geom (w : ℂ) (hw : ‖w‖ ≤ 1) (h1 : w ≠ 1) (N : ℕ) :
    ‖∑ n ∈ Finset.range N, w ^ (n + 1)‖ ≤ 2 / ‖w - 1‖
```
- `norme_carre_somme` (lignes 1751–1763) :
```lean
theorem norme_carre_somme {m : ℕ} (u : Fin m → ℂ) (k : ℕ) :
    ‖∑ i, u i ^ k‖ ^ 2 = ∑ p : Fin m × Fin m, ((u p.1 * (starRingEnd ℂ) (u p.2)) ^ k).re
```

### 4.5 La partie neuve du fichier final, en entier

`<volume>/appoint/stepanov/Stepanov4.lean` : 1849 lignes, 91309 octets, empreinte `d5355b8eafe4c901b58db682a82e2c1f56b18d6f4e1f828511089bc02fcc418d`.

Voici tout ce qui suit la ligne 1 659, c'est-à-dire la dernière preuve de `Stepanov3.lean`. Les lignes 1 à 1 659 sont celles de `Stepanov3.lean`, inchangées.

```lean

/-! ## La même borne, dite avec le caractère quadratique -/

/-- C1. Le nombre de points, par le caractère quadratique χ de Mathlib : N = q + Σ χ(f(x)). -/
def PointsEtCaractere : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    (Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℤ)
      = (Fintype.card L : ℤ) + ∑ x : L, quadraticChar L (f.eval x)

/-- C2. La borne des sommes du caractère quadratique : celle de Weil, avec une constante plus
grande. -/
def SommeDeCaracteres : Prop :=
  ∀ (L : Type*) [Field L] [Fintype L] [DecidableEq L] (f : L[X]), ringChar L ≠ 2 →
    Odd f.natDegree →
      |((∑ x : L, quadraticChar L (f.eval x) : ℤ) : ℝ)|
        ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (Fintype.card L : ℝ)

/-- C3. La forme nette sur le corps à p éléments. -/
def ExposantUnDemiPremier : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (f : (ZMod p)[X]), p ≠ 2 → Odd f.natDegree →
    |(Nat.card {P : ZMod p × ZMod p // P.2 ^ 2 = f.eval P.1} : ℝ) - (p : ℝ)|
      ≤ 5 * (f.natDegree : ℝ) * Real.sqrt (p : ℝ)

/-! ## Une pièce pour plus tard (facultatif) -/

/-- C4. Si les sommes de puissances d'une famille finie de nombres complexes sont bornées par
C·R^n pour tout n ≥ 1, chacun de ces nombres est de module au plus R. -/
def SommesDePuissances : Prop :=
  ∀ (m : ℕ) (ω : Fin m → ℂ) (C R : ℝ), 0 < R →
    (∀ n : ℕ, 1 ≤ n → ‖∑ i, ω i ^ n‖ ≤ C * R ^ n) → ∀ i, ‖ω i‖ ≤ R

/-! ## Les preuves (quatrième séance) -/

/-- Appoint. Le nombre de racines carrées de c vaut 1 + χ(c). -/
theorem racines_et_caractere {L : Type*} [Field L] [Fintype L] [DecidableEq L]
    (hF : ringChar L ≠ 2) (c : L) :
    ((Finset.univ.filter fun y : L => y ^ 2 = c).card : ℤ) = 1 + quadraticChar L c := by
  rw [nb_racines_corps hF c]
  by_cases hc : c = 0
  · subst hc; simp
  · rw [quadraticChar_eq_pow_of_char_ne_two hF hc]
    by_cases hq : c ^ (Fintype.card L / 2) = 1 <;> simp [hc, hq]

/-- C1. -/
theorem points_et_caractere : PointsEtCaractere := by
  intro L _ _ _ f hF
  rw [compte_points_corps, Nat.cast_sum]
  simp only [racines_et_caractere hF]
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ]
  simp

/-- C2. -/
theorem somme_de_caracteres : SommeDeCaracteres := by
  intro L _ _ _ f hF hd
  have h1 := points_et_caractere L f hF
  have h2 := exposant_un_demi L f hF hd
  have h3 : ((∑ x : L, quadraticChar L (f.eval x) : ℤ) : ℝ)
      = (Nat.card {P : L × L // P.2 ^ 2 = f.eval P.1} : ℝ) - (Fintype.card L : ℝ) := by
    have := congrArg (fun z : ℤ => (z : ℝ)) h1
    push_cast at this ⊢
    linarith
  rw [h3]
  exact h2

/-- C3. -/
theorem exposant_un_demi_premier : ExposantUnDemiPremier := by
  intro p _ f hp hd
  have hc : ringChar (ZMod p) ≠ 2 := by rw [ZMod.ringChar_zmod_n]; exact hp
  have := exposant_un_demi (ZMod p) f hc hd
  rwa [ZMod.card] at this

/-- Appoint. Pour ‖w‖ ≤ 1 et w ≠ 1 : ‖Σ_{n<N} w^(n+1)‖ ≤ 2/‖w − 1‖. -/
theorem norme_somme_geom (w : ℂ) (hw : ‖w‖ ≤ 1) (h1 : w ≠ 1) (N : ℕ) :
    ‖∑ n ∈ Finset.range N, w ^ (n + 1)‖ ≤ 2 / ‖w - 1‖ := by
  have hne : w - 1 ≠ 0 := sub_ne_zero.mpr h1
  have hpos : 0 < ‖w - 1‖ := norm_pos_iff.mpr hne
  have e : ∑ n ∈ Finset.range N, w ^ (n + 1) = w * ((w ^ N - 1) / (w - 1)) := by
    rw [← geom_sum_eq h1, Finset.mul_sum]
    exact Finset.sum_congr rfl fun n _ => by ring
  have hN : ‖w ^ N - 1‖ ≤ 2 := by
    calc ‖w ^ N - 1‖ ≤ ‖w ^ N‖ + ‖(1 : ℂ)‖ := norm_sub_le _ _
      _ ≤ 1 + 1 := by
        rw [norm_pow, norm_one]
        exact add_le_add (pow_le_one₀ (norm_nonneg _) hw) le_rfl
      _ = 2 := by norm_num
  rw [e, norm_mul, norm_div]
  calc ‖w‖ * (‖w ^ N - 1‖ / ‖w - 1‖) ≤ 1 * (2 / ‖w - 1‖) :=
        mul_le_mul hw (by gcongr) (by positivity) zero_le_one
    _ = 2 / ‖w - 1‖ := one_mul _

/-- Appoint. Le carré du module d'une somme de puissances, développé sur les couples. -/
theorem norme_carre_somme {m : ℕ} (u : Fin m → ℂ) (k : ℕ) :
    ‖∑ i, u i ^ k‖ ^ 2 = ∑ p : Fin m × Fin m, ((u p.1 * (starRingEnd ℂ) (u p.2)) ^ k).re := by
  have e1 : ((‖∑ i, u i ^ k‖ ^ 2 : ℝ) : ℂ)
      = (∑ i, u i ^ k) * (starRingEnd ℂ) (∑ i, u i ^ k) := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have e2 : (∑ i, u i ^ k) * (starRingEnd ℂ) (∑ i, u i ^ k)
      = ∑ p : Fin m × Fin m, (u p.1 * (starRingEnd ℂ) (u p.2)) ^ k := by
    rw [map_sum, Finset.sum_mul_sum, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [map_pow, mul_pow]
  have := congrArg Complex.re (e1.trans e2)
  rw [Complex.ofReal_re, Complex.re_sum] at this
  exact this

/-- C4. -/
theorem sommes_de_puissances : SommesDePuissances := by
  intro m ω C R hR h
  by_contra hcon
  push Not at hcon
  obtain ⟨i0, hi0⟩ := hcon
  obtain ⟨i1, -, hi1⟩ := Finset.exists_max_image Finset.univ (fun i => ‖ω i‖)
    ⟨i0, Finset.mem_univ _⟩
  obtain ⟨ρ, hρ⟩ : ∃ ρ : ℝ, ρ = ‖ω i1‖ := ⟨_, rfl⟩
  have hρR : R < ρ := by rw [hρ]; exact lt_of_lt_of_le hi0 (hi1 i0 (Finset.mem_univ _))
  have hρ0 : 0 < ρ := hR.trans hρR
  obtain ⟨u, hu⟩ : ∃ u : Fin m → ℂ, ∀ i, u i = ω i / (ρ : ℂ) := ⟨_, fun i => rfl⟩
  have hnu : ∀ i, ‖u i‖ = ‖ω i‖ / ρ := fun i => by
    rw [hu i, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hρ0]
  have hu1 : ∀ i, ‖u i‖ ≤ 1 := fun i => by
    rw [hnu i, div_le_one hρ0, hρ]; exact hi1 i (Finset.mem_univ _)
  have hui1 : ‖u i1‖ = 1 := by rw [hnu i1, ← hρ]; exact div_self hρ0.ne'
  obtain ⟨q, hq⟩ : ∃ q : ℝ, q = R / ρ := ⟨_, rfl⟩
  have hq0 : 0 ≤ q := by rw [hq]; positivity
  have hq1 : q < 1 := by rw [hq]; exact (div_lt_one hρ0).mpr hρR
  have ht : ∀ n : ℕ, ‖∑ i, u i ^ (n + 1)‖ ≤ C * q ^ (n + 1) := by
    intro n
    have e : ∑ i, u i ^ (n + 1) = (∑ i, ω i ^ (n + 1)) / (ρ : ℂ) ^ (n + 1) := by
      rw [Finset.sum_div]
      exact Finset.sum_congr rfl fun i _ => by rw [hu i, div_pow]
    rw [e, norm_div, norm_pow, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hρ0, hq, div_pow,
      div_le_iff₀ (pow_pos hρ0 _), mul_assoc, div_mul_cancel₀ _ (pow_pos hρ0 _).ne']
    exact h (n + 1) (by omega)
  obtain ⟨w, hw⟩ : ∃ w : Fin m × Fin m → ℂ, ∀ p, w p = u p.1 * (starRingEnd ℂ) (u p.2) :=
    ⟨_, fun p => rfl⟩
  have hw1 : ∀ p, ‖w p‖ ≤ 1 := fun p => by
    rw [hw, norm_mul, Complex.norm_conj]
    exact (mul_le_mul (hu1 _) (hu1 _) (norm_nonneg _) zero_le_one).trans (mul_one 1).le
  have hwi1 : w (i1, i1) = 1 := by
    rw [hw, Complex.mul_conj, Complex.normSq_eq_norm_sq, hui1]; norm_num
  have hsomme : ∀ N : ℕ, ∑ n ∈ Finset.range N, ‖∑ i, u i ^ (n + 1)‖ ^ 2
      = ∑ p : Fin m × Fin m, (∑ n ∈ Finset.range N, w p ^ (n + 1)).re := by
    intro N
    simp only [norme_carre_somme, Complex.re_sum, ← hw]
    exact Finset.sum_comm
  have hbas : ∀ N : ℕ, ∀ p, -(2 / ‖w p - 1‖) ≤ (∑ n ∈ Finset.range N, w p ^ (n + 1)).re := by
    intro N p
    by_cases h1 : w p = 1
    · rw [h1, sub_self, norm_zero, div_zero, neg_zero]
      simp
    · exact le_trans (neg_le_neg (norme_somme_geom (w p) (hw1 p) h1 N))
        (neg_le_of_abs_le ((Complex.abs_re_le_norm _).trans le_rfl))
  have hq2 : q ^ 2 < 1 := by nlinarith
  have hhaut : ∀ N : ℕ, ∑ n ∈ Finset.range N, ‖∑ i, u i ^ (n + 1)‖ ^ 2 ≤ C ^ 2 / (1 - q ^ 2) := by
    intro N
    calc _ ≤ ∑ n ∈ Finset.range N, C ^ 2 * (q ^ 2) ^ n := by
          apply Finset.sum_le_sum
          intro n _
          have b : ‖∑ i, u i ^ (n + 1)‖ ^ 2 ≤ (C * q ^ (n + 1)) ^ 2 :=
            pow_le_pow_left₀ (norm_nonneg _) (ht n) 2
          calc _ ≤ (C * q ^ (n + 1)) ^ 2 := b
            _ = C ^ 2 * (q ^ 2) ^ n * q ^ 2 := by ring
            _ ≤ C ^ 2 * (q ^ 2) ^ n * 1 := mul_le_mul_of_nonneg_left hq2.le (by positivity)
            _ = _ := mul_one _
      _ = C ^ 2 * ∑ n ∈ Finset.range N, (q ^ 2) ^ n := by rw [Finset.mul_sum]
      _ ≤ C ^ 2 * (1 / (1 - q ^ 2)) := by
          apply mul_le_mul_of_nonneg_left _ (sq_nonneg C)
          have := geom_sum_Ico_le_of_lt_one (m := 0) (n := N) (sq_nonneg q) hq2
          rwa [← Finset.range_eq_Ico, pow_zero] at this
      _ = C ^ 2 / (1 - q ^ 2) := by ring
  obtain ⟨B, hB⟩ : ∃ B : ℝ, B = ∑ p : Fin m × Fin m, 2 / ‖w p - 1‖ := ⟨_, rfl⟩
  obtain ⟨N, hN⟩ : ∃ N : ℕ, B + C ^ 2 / (1 - q ^ 2) < N := exists_nat_gt _
  have hnn : ∀ p ∈ (Finset.univ : Finset (Fin m × Fin m)),
      0 ≤ (∑ n ∈ Finset.range N, w p ^ (n + 1)).re + 2 / ‖w p - 1‖ :=
    fun p _ => by linarith [hbas N p]
  have h0 : (∑ n ∈ Finset.range N, w (i1, i1) ^ (n + 1)).re + 2 / ‖w (i1, i1) - 1‖
      ≤ ∑ p : Fin m × Fin m, ((∑ n ∈ Finset.range N, w p ^ (n + 1)).re + 2 / ‖w p - 1‖) :=
    Finset.single_le_sum hnn (Finset.mem_univ _)
  have hN1 : (∑ n ∈ Finset.range N, w (i1, i1) ^ (n + 1)).re = N := by rw [hwi1]; simp
  rw [hN1, hwi1, sub_self, norm_zero, div_zero, add_zero, Finset.sum_add_distrib, ← hB] at h0
  have := hhaut N
  rw [hsomme N] at this
  linarith

#print axioms points_et_caractere
#print axioms somme_de_caracteres
#print axioms exposant_un_demi_premier
#print axioms sommes_de_puissances

end Dossier
```

Sortie de Lean sur le fichier entier, en entier (`<volume>/journaux/poids_final.log`) :
```
15:14:52
BorneDeStepanov : Prop
<volume>/appoint/stepanov/Stepanov4.lean:430:8: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:434:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:437:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:453:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:699:6: warning: `dif_pos` has been deprecated: Use `dite_eq_left` instead

Hint: Replace the deprecated name:
  d̵i̵f̵_̵p̵o̵s̵d̲i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:704:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1189:8: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1193:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1196:10: warning: `if_pos` has been deprecated: Use `ite_eq_left` instead

Hint: Replace the deprecated name:
  i̵f̵_̵p̵o̵s̵i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1212:10: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1414:6: warning: `dif_pos` has been deprecated: Use `dite_eq_left` instead

Hint: Replace the deprecated name:
  d̵i̵f̵_̵p̵o̵s̵d̲i̲t̲e̲_̲e̲q̲_̲l̲e̲f̲t̲
<volume>/appoint/stepanov/Stepanov4.lean:1419:8: warning: `if_neg` has been deprecated: Use `ite_eq_right` instead

Hint: Replace the deprecated name:
  i̵f̵_̵n̵e̵g̵i̲t̲e̲_̲e̲q̲_̲r̲i̲g̲h̲t̲
'Dossier.points_et_caractere' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.somme_de_caracteres' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.exposant_un_demi_premier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Dossier.sommes_de_puissances' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 13.65 s
```
Les douze avertissements de dépréciation (`if_pos`, `if_neg`, `dif_pos`) sont tous dans les lignes héritées de `Stepanov3.lean`. Aucun ne vient de la partie neuve. Lean a accepté le fichier, code 0.

## 5. Étape 4 : pour finir

Dossier vérifié (`<volume>/journaux/poids_etape4.log`) :
```
15:15:14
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
duree 14.25 s
```
Copie, mesurée hors du conteneur sans rien y changer :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```
C'est la taille des fois précédentes (15 078 128 659 octets). Seul `New/Data/Magnitudes.lean` diffère, comme attendu.

## 6. Programmes et fichiers d'appoint

- `<volume>/appoint/stepanov/Etape1_poids.lean` : préambule de `Enonces.lean` et les six commandes de l'étape 1.
- `<volume>/appoint/stepanov/Phrases4.lean` : le texte de `Stepanov3.lean` et les énoncés, sans preuve.
- `<volume>/appoint/stepanov/Essai1.lean`, `Essai2.lean` : les fichiers d'essai, chacun accepté. Ils écrasent les fichiers de même nom de la séance 3.
- `<volume>/appoint/stepanov/Stepanov4.lean` : le fichier final.
- `<travail>/poids/` :
  - les morceaux assemblés : `base.lean`, `enonces.lean`, `preuves1.lean`, `preuves2.lean`, `axiomes.lean` ;
  - `preuves2_premier.lean`, la version de C4 avant le remplacement de `mul_le_one₀` ;
  - `run.sh`, `temps.txt`, `appuis_genres.txt`, `empreinte4.txt`, `sortie_etape4_copie.txt` ;
  - `ecrire_rapport.py`, qui écrit ce rapport.
- Journaux `<volume>/journaux/poids_*.log` : `etape0`, `etape1`, `etape2`, `phrases`, `essai1`, `essai2`, `final`, `etape4`.

## 7. Ce qui n'a pas été fait, écarts, surprises

- **Rien n'est resté non fait.** C4, facultatif, est démontré.
- **Écart 1 : C1, C2 et C3 ont été écrits ensemble.** L'ordre est respecté, mais le temps est celui des trois.
- **Écart 2 : des fichiers d'essai écrasés.** `Essai1.lean` et `Essai2.lean` remplacent, dans `<volume>/appoint/stepanov/`, les fichiers de même nom de la séance 3. Le journal de la première lecture du fichier final a lui aussi été écrasé (voir 4.1). C'était une erreur de ma part.
- **Écart 3 : deux commandes de plus à l'étape 1.** J'ai ajouté deux `#appuis` pour répondre à l'étape 1.3.
- **Surprise : les définitions ne sont pas dans `Weights.lean`.** `nominalWeight` et `w` sont définies dans `AdmissibleData.lean`, et seulement employées dans `Weights.lean`.
- **Surprise : `graphe.tsv` classe `thm` des noms d'instances, et `Data.scale`.** Je les ai gardés comme il les classe.
- **Surprise : tout est passé à la première lecture.** Les corrections n'ont porté que sur des avertissements.

Ce rapport dit ce que Lean affiche de deux lemmes sur les poids, et lesquels de quatre énoncés de plus il a acceptés. Il ne démontre rien sur ζ, et il ne dit pas pourquoi le ½ est le bon exposant dans la preuve de novembre.
