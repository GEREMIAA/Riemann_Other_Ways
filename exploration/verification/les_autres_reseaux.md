# Les autres réseaux

Rapport écrit le 27 décembre 2026 en suivant `les_autres_reseaux_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit. Aucun fichier d'appoint des séances précédentes n'a été touché, ni la copie `<volume>/essai_chaine/`.

**En bref.**
- **G3b, G5 et G6 sont démontrés, sans adaptation d'énoncé et sans hypothèse ajoutée.** Les trois sont acceptés dès la première lecture de `Perte6.lean`. La seconde lecture a seulement servi à retirer des variantes de tactique que Lean signalait comme jamais exécutées.
- **G6 dit donc, dans Lean : pour la ligne (x = 1) comme pour les autres réseaux du lemme (x = t), la perte locale permise, divisée par x, vaut au moins 400·log b/log x fois le besoin**, cas cristallin et cas modéré ensemble.
- **G5 est prouvé comme G4**, avec six lemmes d'appoint propres aux autres réseaux. Les constantes intermédiaires sont celles de G4 : 1,77·10⁷ et trois fois 10⁵, soit 1,8·10⁷, contre 2·10⁷ à droite.
- **Les deux comparaisons de tailles** sont démontrées par `D.le_of_hasLogBound`, sans rien d'autre :
  - la plus serrée, 280 000 000·(log b + 3)² ≤ 100 000·m, est sans le facteur t ;
  - celle du cas modéré prend un facteur t de plus.
- **Limite de calcul.** Je ne l'ai pas relevée, et aucune preuve ne l'a dépassée.
- **Axiomes.** Chaque énoncé démontré dépend seulement de `propext`, `Classical.choice` et `Quot.sound`. `Perte6.lean` ne contient ni `sorry`, ni `axiom`, ni `native_decide`. La sortie finale de Lean n'a ni erreur ni avertissement.
- **Étapes 0 et 2.** Le dossier vérifié est inchangé : commit, `git status`, Mathlib et les cinq `#print axioms`. Les deux empreintes et la copie sont inchangées aussi.
- **Machine.** La lecture d'un fichier qui ne contient que `import Mathlib` a pris **244,50 s**, entre deux et cinq minutes. Comme le veut la règle 10, je le dis ici et j'ai continué.

## 1. État, bac à sable, durées, licence

État retrouvé à l'étape 0 (`<volume>/journaux/reseaux_etape0.log`). La ligne `"rev"` est celle de Mathlib dans `lake-manifest.json` :
```
19:04:42
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 291.22 s
```
Empreintes, dans `<volume>/appoint/perte/`, toutes deux conformes au tableau des consignes :
```
9b858aeb083dcdcccc9a385650415d41cbd5912aac4e9e765b5cff94b344a7c1  Perte5.lean
7cc704a0701b0b6821f11f3e854160253bfe7216e640a4b4b720c7d313e49ac7  Modere.lean
```

- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). `Perte6.lean` a été écrit hors du conteneur, dans `<volume>/appoint/perte/`. Toutes les lectures se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : les empreintes, et la taille et le `diff -rq` de la copie. Je n'ai pas eu à relire la source pour cette séance.
- **Licence.** `Perte6.lean` importe `Main` et dépend du dépôt `lsernau/grh-lean` (dossier `grh-compact`), sous licence **Apache 2.0** (`LICENSE`, `NOTICE`). Il n'est pas publié à part. **Cette séance ne recopie aucune ligne de ce dépôt.** La partie neuve cite seulement des noms qui en viennent : `Data`, `_root_.loss`, `D.le_of_hasLogBound`, `D.nat_le_of_hasLogBound`, `D.k_pos`, `D.t_odd`.

**Durées.** Les lectures :

| Lecture | Début | Durée | Code |
|---|---|---|---|
| `import Mathlib` seul | 18:59:47 | 244,50 s | 0 |
| étape 0 | 19:04:42 | 291,22 s | 0 |
| Perte6.lean, 1re lecture | 19:09:38 | 306,64 s | 0 |
| Perte6.lean, 2e lecture (finale) | 19:14:53 | 337,51 s | 0 |
| étape 2 | 19:20:40 | 313,07 s | 0 |

J'ai écrit `Perte6.lean` pendant l'étape 0. Les trois énoncés étaient acceptés à 19:14, soit environ un quart d'heure après le début de la séance. Aucun n'a approché sa limite : vingt minutes, et quarante-cinq pour G5. Chaque lecture passe presque tout son temps à charger `Main` et Mathlib.

Dans les sorties recopiées, le chemin `/travail/...` vu du conteneur est écrit `<volume>/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Tableau des énoncés

| Énoncé | Théorème | Résultat | Lectures | Lignes de la preuve |
|---|---|---|---|---|
| G3b | `besoin_des_autres_reseaux` | démontré, énoncé inchangé | 1 | 8 |
| G5 | `les_autres_reseaux_compares` | démontré, énoncé inchangé | 1 | 44 |
| G6 | `la_perte_comparee` | démontré, énoncé inchangé | 1 | 6 |

Les six lemmes d'appoint de G5 font ensemble 100 lignes. Les lignes de la preuve vont de `theorem` à la dernière ligne de la démonstration.

## 3. Adaptations d'énoncé

**Aucune.** Les trois définitions `BesoinDesAutresReseaux`, `LesAutresReseauxCompares` et `LaPerteComparee` sont celles des consignes, au caractère près (vérifié par programme). Lean les a acceptées sous cette forme. Je n'ai ajouté aucune hypothèse, et aucun énoncé n'en prend un autre en hypothèse.

## 4. `Perte6.lean`

**D'où viennent ses lignes** (vérifié par programme) :
- **Lignes 1 à 1097** : les lignes 1 à 1097 de `Perte5.lean`, sans changement.
- **Lignes 1098 à 1299** : la partie neuve, donnée en entier ci-dessous.
  - Les trois définitions sont recopiées des consignes.
  - Les démonstrations et les six lemmes d'appoint sont écrits ici.
- **Lignes 1301 à 1316** : les seize `#print axioms` de `Perte5.lean`, inchangés.
- **Lignes 1317 à 1319** : les trois `#print axioms` neufs, placés après `#print axioms la_ligne_comparee`.
- **Lignes 1320 à 1321** : la ligne vide et `end Perte`, comme dans `Perte5.lean`.

**Le fichier final.** `<volume>/appoint/perte/Perte6.lean`, 1321 lignes, 65351 octets. La copie de travail est identique à celle du volume (`cmp`). Empreinte :
```
474dbfaff9b7d053a9a1e1eaf855b514377d0bd0f64ba9238189a41020980fe1  Perte6.lean
```

**La partie neuve, en entier :**
```lean
-- Partie neuve : les autres réseaux.

/-- G3b. Le besoin des autres réseaux, additionné : T4 aux grandeurs de la preuve, avec μ divisé par t. -/
def BesoinDesAutresReseaux : Prop :=
  ∀ {P} (D : Data P) (rang W : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime) →
    ∑ l ∈ T, (besoin (D.k * D.t) D.h₂ (rang * D.m / (D.k * D.t)) rang W D.b₁ l : ℝ) * Real.log l
      ≤ 1100 * ((rang * D.m / (D.k * D.t) : ℕ) : ℝ) * D.b₁ * Real.log D.h₂
        + 200 * rang * (W + 1) * ((D.b₁ : ℝ) / D.h₂)
        + 700000 * ((rang : ℝ) / ((D.k * D.t : ℕ) : ℝ)) * D.b₁ * Real.log (2 * D.b₁) ^ 2

/-- G5. La comparaison, pour les autres réseaux : la perte permise, divisée par t, vaut au moins
400·log b / log x fois le besoin, cas cristallin et cas modéré ensemble. -/
def LesAutresReseauxCompares : Prop :=
  ∀ {P} (D : Data P) (rang W : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime) →
    (D.gProd * grandProduit D.h₂ D.b₁).primeFactors ⊆ T →
    99 * ((W + 1) * (D.k * D.t)) ≤ D.h₂ →
    (∑ l ∈ T, (besoin (D.k * D.t) D.h₂ (rang * D.m / (D.k * D.t)) rang W D.b₁ l : ℝ) * Real.log l
        + rang * besoinModere D.r D.t D.h₂ * Real.log D.gProd) * (400 * D.logB / D.logX)
      ≤ rang * ((∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l) / D.t)

/-- G6. Les deux ensemble, comme dans le lemme des auteurs : x vaut 1 pour la ligne, t pour les
autres réseaux. -/
def LaPerteComparee : Prop :=
  ∀ {P} (D : Data P) (rang W x : ℕ) (T : Finset ℕ), (x = 1 ∨ x = D.t) → (∀ l ∈ T, l.Prime) →
    (D.gProd * grandProduit D.h₂ D.b₁).primeFactors ⊆ T →
    99 * ((W + 1) * (D.k * D.t)) ≤ D.h₂ →
    (∑ l ∈ T, (besoin (D.k * D.t) D.h₂ (rang * D.m / (D.k * x)) rang W D.b₁ l : ℝ) * Real.log l
        + rang * besoinModere D.r D.t D.h₂ * Real.log D.gProd) * (400 * D.logB / D.logX)
      ≤ rang * ((∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l) / x)

theorem besoin_des_autres_reseaux : BesoinDesAutresReseaux := by
  intro P D rang W T hT
  have h1 : 20 ≤ D.h₂ := D.nat_le_of_hasLogBound
  have h2 : 9801 * D.h₂ ^ 6 ≤ D.b₁ := D.nat_le_of_hasLogBound
  have h3 : 1 ≤ D.k * D.t := by
    have := Nat.mul_pos D.k_pos D.t_odd.pos
    omega
  exact besoin_total (D.k * D.t) D.h₂ (rang * D.m / (D.k * D.t)) rang W D.b₁ T h1 h2 h3 hT

/-- Appoint : une comparaison de tailles, par les instances de la preuve (G5, pas 3, sans le facteur t). -/
theorem comparaison_premiers_cas_reseaux {P} (D : Data P) :
    (280000000 : ℝ) * (D.logB + 3) ^ 2 ≤ 100000 * D.m :=
  D.le_of_hasLogBound

/-- Appoint : une comparaison de tailles, par les instances de la preuve (G5, pas 4, avec le facteur t). -/
theorem comparaison_modere_reseaux {P} (D : Data P) :
    (8800 : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * D.logB * D.k * D.t ≤ 100000 * D.m * D.b₁ := by
  unfold besoinModere
  exact D.le_of_hasLogBound

/-- Appoint, G5 pas 1 : le terme principal. -/
theorem terme_principal_reseaux {P} (D : Data P) (rang : ℕ) :
    400 * (1100 * ((rang * D.m / (D.k * D.t) : ℕ) : ℝ) * D.b₁ * Real.log D.h₂)
      ≤ 17700000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨hlh, -, -, -⟩ := tailles_de_la_ligne D
  obtain ⟨h1, -, -, -, -⟩ := entiers_de_la_ligne D
  have hh20 : (20 : ℝ) ≤ D.h₂ := by exact_mod_cast h1
  have hb0 : (0 : ℝ) ≤ D.b₁ := Nat.cast_nonneg _
  have hlh0 : 0 ≤ Real.log D.h₂ := Real.log_nonneg (by linarith)
  have hdiv : ((rang * D.m / (D.k * D.t) : ℕ) : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) := by
    calc ((rang * D.m / (D.k * D.t) : ℕ) : ℝ)
        ≤ ((rang * D.m : ℕ) : ℝ) / ((D.k * D.t : ℕ) : ℝ) := Nat.cast_div_le
      _ = (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) := by push_cast; ring
  have hrm : (0 : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) := by positivity
  have e1 := mul_le_mul hdiv hlh hlh0 hrm
  have e2 := mul_le_mul_of_nonneg_left e1 hb0
  have e3 := mul_le_mul_of_nonneg_left hL110 (mul_nonneg hb0 hrm)
  linarith only [e2, e3]

/-- Appoint, G5 pas 2 : la part en rang. -/
theorem part_en_rang_reseaux {P} (D : Data P) (rang W : ℕ)
    (hW : 99 * ((W + 1) * (D.k * D.t)) ≤ D.h₂) :
    400 * (200 * rang * (W + 1) * ((D.b₁ : ℝ) / D.h₂))
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨h1, -, hmN, htN, hkN⟩ := entiers_de_la_ligne D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have ht : (0 : ℝ) < D.t := Nat.cast_pos.2 (by omega)
  have hkt : (0 : ℝ) < D.k * D.t := mul_pos hk ht
  have hm1 : (1 : ℝ) ≤ D.m := by exact_mod_cast hmN
  have hh20 : (20 : ℝ) ≤ D.h₂ := by exact_mod_cast h1
  have hW' : (99 : ℝ) * ((W + 1) * (D.k * D.t)) ≤ D.h₂ := by exact_mod_cast hW
  have hh0 : (D.h₂ : ℝ) ≠ 0 := ne_of_gt (by linarith)
  have hk0 : (D.k : ℝ) ≠ 0 := hk.ne'
  have ht0 : (D.t : ℝ) ≠ 0 := ht.ne'
  have hA0 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) := by positivity
  have c2 : ((W : ℝ) + 1) * 99 ≤ (D.h₂ : ℝ) / (D.k * D.t) := by
    rw [le_div_iff₀ hkt]
    linarith only [hW']
  have hq0 : (0 : ℝ) ≤ (D.h₂ : ℝ) / (D.k * D.t) := by positivity
  have c3 : ((W : ℝ) + 1) * 99 ≤ (D.m : ℝ) / (D.k * D.t) * D.h₂ := by
    have e : (D.m : ℝ) / (D.k * D.t) * D.h₂ = D.m * ((D.h₂ : ℝ) / (D.k * D.t)) := by ring
    rw [e]
    have := mul_le_mul_of_nonneg_right hm1 hq0
    linarith only [this, c2]
  have c4 := mul_le_mul_of_nonneg_left c3 hA0
  have hZ0 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((D.m : ℝ) / (D.k * D.t) * D.h₂) := by positivity
  have c5 := mul_le_mul_of_nonneg_left hL110 hZ0
  have e : (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX
      = (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((D.m : ℝ) / (D.k * D.t) * D.h₂) * D.logX := by
    field_simp
  have c6 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((W : ℝ) + 1) := by positivity
  linarith only [c4, c5, e, c6]

/-- Appoint, G5 pas 3 : le terme des deux premiers cas. -/
theorem premiers_cas_reseaux {P} (D : Data P) (rang : ℕ) :
    400 * (700000 * ((rang : ℝ) / ((D.k * D.t : ℕ) : ℝ)) * D.b₁ * Real.log (2 * D.b₁) ^ 2)
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨-, -, hlg, hlg1⟩ := tailles_de_la_ligne D
  have cc := comparaison_premiers_cas_reseaux D
  have e : (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX
      = (rang : ℝ) / ((D.k * D.t : ℕ) : ℝ) * D.b₁ * (D.m * D.logX) := by
    push_cast
    ring
  have hsq : Real.log (2 * D.b₁) ^ 2 ≤ (D.logB + 3) ^ 2 := pow_le_pow_left₀ (by linarith) hlg 2
  have hm0 : (0 : ℝ) ≤ 100000 * D.m := by positivity
  have c1 : (280000000 : ℝ) * Real.log (2 * D.b₁) ^ 2 ≤ 100000 * (D.m * D.logX) := by
    have := mul_le_mul_of_nonneg_left (by linarith : (1 : ℝ) ≤ D.logX) hm0
    linarith only [this, hsq, cc]
  have hW0 : 0 ≤ (rang : ℝ) / ((D.k * D.t : ℕ) : ℝ) * D.b₁ := by positivity
  have c2 := mul_le_mul_of_nonneg_left c1 hW0
  linarith only [c2, e]

/-- Appoint, G5 pas 4 : le cas modéré. -/
theorem terme_modere_reseaux {P} (D : Data P) (rang : ℕ) :
    400 * ((rang : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * Real.log D.gProd)
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨-, hlgg, -, -⟩ := tailles_de_la_ligne D
  obtain ⟨-, -, -, htN, hkN⟩ := entiers_de_la_ligne D
  have cd := comparaison_modere_reseaux D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have ht : (0 : ℝ) < D.t := Nat.cast_pos.2 (by omega)
  have hkt : (0 : ℝ) < D.k * D.t := mul_pos hk ht
  have hr : (0 : ℝ) ≤ rang := Nat.cast_nonneg _
  have hbM : (0 : ℝ) ≤ (besoinModere D.r D.t D.h₂ : ℝ) := Nat.cast_nonneg _
  have d1 : (8800 : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * D.logB
      ≤ 100000 * D.m * D.b₁ / (D.k * D.t) := by
    rw [le_div_iff₀ hkt]
    linarith only [cd]
  have e : (100000 : ℝ) * D.m * D.b₁ / (D.k * D.t) = 100000 * ((D.m : ℝ) / (D.k * D.t) * D.b₁) := by
    ring
  rw [e] at d1
  have d2 := mul_le_mul_of_nonneg_left hlgg (mul_nonneg hr hbM)
  have d3 := mul_le_mul_of_nonneg_left d1 hr
  have hX0 : (0 : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ := by positivity
  have d4 := mul_le_mul_of_nonneg_left (by linarith : (1 : ℝ) ≤ D.logX) hX0
  linarith only [d2, d3, d4]

theorem les_autres_reseaux_compares : LesAutresReseauxCompares := by
  intro P D rang W T hT hsub hW
  have hG3 := besoin_des_autres_reseaux D rang W T hT
  have hG2 := perte_entiere_minoree D T hT hsub
  have ha := terme_principal_reseaux D rang
  have hb := part_en_rang_reseaux D rang W hW
  have hc := premiers_cas_reseaux D rang
  have hd := terme_modere_reseaux D rang
  obtain ⟨hL110, hB0⟩ := echelle_de_la_ligne D
  obtain ⟨-, -, -, hlg1⟩ := tailles_de_la_ligne D
  obtain ⟨-, -, -, htN, hkN⟩ := entiers_de_la_ligne D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have ht : (0 : ℝ) < D.t := Nat.cast_pos.2 (by omega)
  have hk0 : (D.k : ℝ) ≠ 0 := hk.ne'
  have ht0 : (D.t : ℝ) ≠ 0 := ht.ne'
  have hr : (0 : ℝ) ≤ rang := Nat.cast_nonneg _
  have hLpos : (0 : ℝ) < D.logX := by linarith
  -- 5. Le côté gauche, divisé par log x.
  have hdivL : ∀ X : ℝ,
      X * 400 ≤ 18000000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX) →
      X * (400 * D.logB / D.logX)
        ≤ 18000000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁) * D.logB := by
    intro X hX
    rw [show X * (400 * D.logB / D.logX) = (X * 400) * D.logB / D.logX by ring, div_le_iff₀ hLpos]
    calc (X * 400) * D.logB
        ≤ (18000000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX)) * D.logB :=
          mul_le_mul_of_nonneg_right hX hB0.le
      _ = 18000000 * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁) * D.logB * D.logX := by ring
  -- 6. Le côté droit : G2 divisé par t.
  have hq : 18000000 * ((D.m : ℝ) / (D.k * D.t) * D.b₁) * D.logB
      ≤ (∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l) / D.t := by
    rw [le_div_iff₀ ht]
    have e : 18000000 * ((D.m : ℝ) / (D.k * D.t) * D.b₁) * D.logB * D.t
        = 18000000 * ((D.m : ℝ) / D.k * D.b₁ * D.logB) := by
      field_simp
    rw [e]
    have P1 : 0 ≤ (D.m : ℝ) / D.k * D.b₁ * (2 * Real.log (2 * D.b₁) - 2) :=
      mul_nonneg (by positivity) (by linarith)
    have Q1 : 0 ≤ (D.m : ℝ) / D.k * D.b₁ * D.logB := by positivity
    linarith only [hG2, P1, Q1]
  have hR := mul_le_mul_of_nonneg_left hq hr
  refine le_trans (hdivL _ ?_) ?_
  · linarith only [hG3, ha, hb, hc, hd]
  · linarith only [hR]

theorem la_perte_comparee : LaPerteComparee := by
  intro P D rang W x T hx hT hsub hW
  rcases hx with rfl | rfl
  · have h := la_ligne_comparee D rang W T hT hsub hW
    simpa only [mul_one, Nat.cast_one, div_one] using h
  · exact les_autres_reseaux_compares D rang W T hT hsub hW
```

**La sortie de Lean sur le fichier entier** (`<volume>/journaux/reseaux_p6_2.log`) : aucune erreur, aucun avertissement.
```
19:14:53
'Perte.quotient_le_lambdaLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.lambdaLoss_le_quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_du_troisieme_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.valuation_du_grand_produit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_permise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.permis_minore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.permis_majore' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.premier_au_plus_2b' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.terme_des_deux_premiers_cas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.un_terme_du_besoin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.besoin_total' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_elargie' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.somme_de_la_perte' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.perte_entiere_minoree' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.besoin_de_la_ligne' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.la_ligne_comparee' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.besoin_des_autres_reseaux' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.les_autres_reseaux_compares' depends on axioms: [propext, Classical.choice, Quot.sound]
'Perte.la_perte_comparee' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 337.51 s
```

## 5. Lemmes d'appoint, comparaisons de tailles, constantes de G5

**Réemployés tels quels** depuis `Perte5.lean`, comme le proposaient les consignes : `entiers_de_la_ligne`, `echelle_de_la_ligne`, `tailles_de_la_ligne`, et pour G6, `la_ligne_comparee`.

**Ajoutés :**
- `comparaison_premiers_cas_reseaux` et `comparaison_modere_reseaux` : les deux comparaisons de tailles ci-dessous.
- `terme_principal_reseaux`, `part_en_rang_reseaux`, `premiers_cas_reseaux` et `terme_modere_reseaux` : les quatre termes du côté gauche de G5, chacun fois 400.

On note Y = rang·(m/(k·t))·b₁·log x. Les quatre termes ont les bornes suivantes.

| Terme, fois 400 | Borne | Ce qui sert |
|---|---|---|
| terme principal | 1,77·10⁷·Y | ⌊rang·m/(k·t)⌋ ≤ rang·m/(k·t), log h₂ ≤ 40·log x + 25, log x ≥ 110 |
| part en rang | 10⁵·Y | (W+1)·99 ≤ h₂/(k·t) par l'hypothèse, m ≥ 1, log x ≥ 110 ; t ≥ 1 ne sert plus |
| deux premiers cas | 10⁵·Y | log(2b₁) ≤ log b + 3, la première comparaison, log x ≥ 1 |
| cas modéré | 10⁵·Y | log gProd ≤ 22·log b, la seconde comparaison, log x ≥ 1 |

Au total, le côté gauche de G5, fois log x, vaut au plus 1,8·10⁷·rang·(m/(k·t))·b₁·log b·log x. Le côté droit, G2 divisé par t, vaut au moins 2·10⁷·rang·(m/(k·t))·b₁·log b, puisque log(2b₁) ≥ 1.

**Les deux comparaisons de tailles**, telles qu'elles sont écrites et démontrées :
```lean
/-- Appoint : une comparaison de tailles, par les instances de la preuve (G5, pas 3, sans le facteur t). -/
theorem comparaison_premiers_cas_reseaux {P} (D : Data P) :
    (280000000 : ℝ) * (D.logB + 3) ^ 2 ≤ 100000 * D.m :=
  D.le_of_hasLogBound

/-- Appoint : une comparaison de tailles, par les instances de la preuve (G5, pas 4, avec le facteur t). -/
theorem comparaison_modere_reseaux {P} (D : Data P) :
    (8800 : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * D.logB * D.k * D.t ≤ 100000 * D.m * D.b₁ := by
  unfold besoinModere
  exact D.le_of_hasLogBound
```
La première ne garde que m à droite. Elle passe quand même, parce que l'exposant de m vaut log x/2, et que log x dépasse cent fois log log b. La seconde est celle de `comparaison_du_cas_modere`, avec un facteur `D.t` de plus à gauche.

**Le côté droit.** Le lemme `hq` de la preuve de G5 multiplie par t, puis applique G2. Il passe de (m/(k·t))·t à m/k par `field_simp`.

**G6.** La preuve procède par cas sur x = 1 ou x = t :
- **Si x = 1**, c'est `la_ligne_comparee`, après `simpa only [mul_one, Nat.cast_one, div_one]`.
- **Si x = t**, c'est G5.

**Noms.** Ce sont ceux de la séance précédente : `Nat.cast_div_le`, `le_div_iff₀`, `div_le_iff₀`, `pow_le_pow_left₀`, `mul_le_mul`, `mul_le_mul_of_nonneg_left/right` et `Nat.cast_pos`. Aucun nom des consignes n'a manqué.

## 6. Étape 2

Le contrôle de l'étape 0 a été refait à la fin (`<volume>/journaux/reseaux_etape2.log`) :
```
19:20:40
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 313.07 s
```
Les deux empreintes n'ont pas changé :
```
9b858aeb083dcdcccc9a385650415d41cbd5912aac4e9e765b5cff94b344a7c1  Perte5.lean
7cc704a0701b0b6821f11f3e854160253bfe7216e640a4b4b720c7d313e49ac7  Modere.lean
```
La copie `<volume>/essai_chaine/` a la même taille qu'aux séances précédentes. Le `diff -rq` de sa `src` avec celle du dossier vérifié ne trouve que `Magnitudes.lean` :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```

## 7. Ce qui n'a pas été fait, les écarts, les surprises

- **Rien n'a été laissé de côté.** G3b, G5 et G6 sont démontrés. Aucun ne prend d'énoncé en hypothèse.
- **La machine était occupée** : `import Mathlib` seul prenait 244,50 s, entre deux et cinq minutes. Chaque lecture de `Perte6.lean` a pris un peu plus de cinq minutes, presque tout pour charger `Main` et Mathlib.
- **Aucune surprise de forme.** Les énoncés et les deux comparaisons de tailles sont passés à la première lecture. C'est aussi le cas de la comparaison sans le facteur t, que les consignes disaient plus serrée.
- **Ce que G6 ne dit pas.** G6 compare deux sommes écrites avec les grandeurs de la preuve, pour x = 1 et x = t. Il ne dit rien de ζ, et il ne refait pas le lemme des auteurs avec une perte plus petite.

## 8. Programmes et fichiers d'appoint

- **Dans `<volume>/appoint/perte/`** : `Perte6.lean`.
- **Journaux** : `<volume>/journaux/reseaux_*.log`.
- **Dans `<travail>/`** :
  - `run.sh` et `partie_neuve.lean` ;
  - `Perte6_essai1.lean`, le fichier de la première lecture ;
  - les relevés : `empreintes_avant.txt`, `empreintes_apres.txt`, `sortie_etape2_copie.txt` ;
  - ce rapport, écrit par `ecrire_rapport.py`.

Ce rapport dit si Lean accepte que la perte locale permise dépasse le besoin d'un facteur 400·log b/log x pour tous les réseaux du lemme. Il ne démontre rien sur ζ, il ne récrit pas la preuve de novembre, et il ne dit pas que sa chaîne pouvait être plus longue : deux autres comparaisons la tiennent au même endroit.
