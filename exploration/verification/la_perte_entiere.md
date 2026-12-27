# La perte entière

Rapport écrit le 27 décembre 2026 en suivant `la_perte_entiere_pour_claude_code.md`. Le dossier vérifié a été lu en lecture seule. Rien n'a été reconstruit. `Perte.lean`, `SommePremiers.lean`, `Perte3.lean`, `Minoration.lean`, `Perte4.lean` et la copie `<volume>/essai_chaine/` n'ont pas été touchés.

**En bref.**
- **`Perte5.lean`.** Les cinq énoncés E1, G1, G2, G3 et G4 sont **démontrés, sans adaptation d'énoncé et sans hypothèse ajoutée**.
  - E1, G1, G2 et G3 sont acceptés dès la première lecture.
  - G4 est accepté à la troisième lecture. À la première, sa démonstration d'un seul tenant dépassait la limite de calcul que Lean accorde à une déclaration (200 000 « heartbeats »). Je l'ai découpée en neuf lemmes d'appoint, sans changer l'énoncé de G4 (sections 3 et 7).
  - **G4 dit donc, dans Lean : pour la ligne, la perte permise additionnée vaut au moins 400·log b/log x fois le besoin additionné, cas cristallin et cas modéré ensemble.** Les constantes intermédiaires sont 1,77·10⁷ et trois fois 10⁵, soit 1,8·10⁷ en tout, contre 2·10⁷ à droite (section 6).
- **`Modere.lean` (facultatif).** Le témoin et M1 sont acceptés, avec un **énoncé de M1 inchangé**.
  - **Le témoin** est le lemme `block_defect_le_at_place` des auteurs, recopié sous un autre nom. Il ne passait pas « tel quel » pour deux raisons de forme, sans rapport avec la preuve. D'abord, `Main` rend le nom `loss` ambigu, car `Data.loss` existe aussi : je l'ai écrit `_root_.loss`, à trois endroits. Ensuite, `lake env lean` ne transmet pas les options du `lakefile.toml` du dossier : je les ai recopiées en tête du fichier (section 5).
  - **Dans la preuve de M1**, j'ai ajouté une ligne `have` pour fixer une inconnue que seule la branche cristalline, retirée ici, déterminait (section 5).
- **Axiomes.** Chaque énoncé démontré dépend seulement de `propext`, `Classical.choice` et `Quot.sound`. Aucun des deux fichiers ne contient `sorry`, `axiom` ou `native_decide`. La sortie finale de Lean sur `Perte5.lean` n'a ni erreur ni avertissement. Celle sur `Modere.lean` n'a ni erreur ni avertissement, mais un message d'information de la tactique `field` des auteurs, à l'intérieur du témoin (section 7).
- **Étapes 0 et 3.** Le dossier vérifié est inchangé : commit, `git status`, Mathlib, les cinq `#print axioms`. Les quatre empreintes et la copie aussi.
- **Machine.** La lecture d'un fichier qui ne contient que `import Mathlib` a pris 230 s, puis 258 s, au-dessus des deux minutes de la règle 10. Je l'ai signalé et j'ai attendu. Vous m'avez répondu « continue ».

## 1. État, bac à sable, durées, licence

État retrouvé à l'étape 0 (`<volume>/journaux/entiere_etape0.log`). La ligne `"rev"` est celle de Mathlib dans `lake-manifest.json` :
```
16:23:56
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 376.97 s
```
Empreintes, dans `<volume>/appoint/perte/` et sous `grh-compact/src/`. Toutes les quatre sont conformes aux tableaux des consignes. Les trois autres fichiers d'appoint sont donnés en plus, pour mémoire :
```
a426265d5ebe50ac64c8a103403d8693c9d02cf0a7deea2f6b16b0e060f8c84b  Minoration.lean
170a88b828ac938fdd8f26a5dddc60d85c8b8195c37accbd2861573f0a8db5ee  Perte4.lean
b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c  Perte.lean
ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b  SommePremiers.lean
2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251  Perte3.lean
cdafa0781aea616d2f1945466a8638746806f6bbcf1b782862bb7c1015c3881f  New/Selmer/OnePlaceDefect.lean
8734252446cfa1053d5f24b34af1e68540d9fae72c2388d02773d25ecc165977  New/Data/Magnitudes.lean
```
**La ligne 221 de `Perte4.lean`**, telle quelle (la ligne 220 est vide) :
```lean
-- Partie 1 bis : le premier fichier de cette séance, de `namespace Minoration` à `end Minoration`, recopié tel quel.
```

- **Image.** `localhost/grh-verif:1`, sans bubblewrap.
- **Réseau.** `--network none` à chaque lancement. Rien n'a été téléchargé ni tiré.
- **Montages et variables.** Aucun dossier personnel n'est monté et aucune variable d'environnement n'est transmise. Dans le conteneur, seules `HOME`, `ELAN_HOME`, `PATH` et `LEAN_NUM_THREADS=8` sont posées.
- **Droits et limites.** podman tourne sans droits d'administrateur, et l'utilisateur du conteneur n'est pas administrateur. Mémoire : `--memory 9g --memory-swap 9g`. Processeur : `taskset -c 0-7`.
- **Lecture seule.** Le volume entier est monté en lecture seule à chaque lancement (`verifie_ro.sh`). Les deux fichiers ont été écrits hors du conteneur, dans `<volume>/appoint/perte/`. Toutes les lectures se font par `lake env lean`, sans rien reconstruire.
- **Hors du conteneur**, en lecture seule : la lecture des sources du dossier vérifié citées par les consignes (`DeterminantBound.lean`, `Magnitudes.lean`, `AdmissibleData.lean`, `OnePlaceDefect.lean`, `CrystallineRank.lean`, `ExponentTheorems.lean`, `lakefile.toml`), les empreintes, et la taille et le `diff -rq` de la copie.
- **Licence.** Les deux fichiers importent `Main` et dépendent du dépôt `lsernau/grh-lean` (dossier `grh-compact`), sous licence **Apache 2.0** (`LICENSE`, `NOTICE`). Ils ne sont pas publiés à part. Ce qu'ils recopient de ce dépôt est dit en sections 4 et 5.

**Durées.** La lecture d'un fichier qui ne contient que `import Mathlib` (`<volume>/appoint/perte/Vide.lean`) a pris **230,31 s** à partir de 15:53:26, puis **257,61 s** à un second essai à 15:57:19, code 0 les deux fois. C'est au-dessus des deux minutes de la règle 10 : je l'ai dit et j'ai attendu la consigne, qui a été « continue ». À ce moment, il restait environ 5 Go de mémoire libre sur la machine. Les lectures :

| Lecture | Début | Durée | Code |
|---|---|---|---|
| `import Mathlib` seul | 15:53:26 | 230,31 s | 0 |
| `import Mathlib` seul, 2e essai | 15:57:19 | 257,61 s | 0 |
| étape 0 | 16:23:56 | 376,97 s | 0 |
| Perte5.lean, 1re lecture | 16:39:19 | 304,30 s | 1 |
| Perte5.lean, 2e lecture | 16:45:52 | 277,56 s | 1 |
| Perte5.lean, 3e lecture | 16:50:52 | 356,22 s | 0 |
| Modere.lean, 1re lecture | 16:58:25 | 308,63 s | 1 |
| Modere.lean, 2e lecture | 17:04:24 | 291,58 s | 0 |
| Modere.lean, 3e lecture (finale) | 17:09:22 | 371,05 s | 0 |
| étape 3 | 17:15:46 | 339,06 s | 0 |

Chaque lecture passe l'essentiel de son temps à charger `Main` et Mathlib. Le temps de rédaction de chaque énoncé est resté sous sa limite :
- **`Perte5.lean`** a été écrit après l'étape 0 (finie vers 16:30) et accepté à 16:56. G4 a donc pris moins de 30 minutes, pour 45 permises.
- **M1** a été écrit vers 16:57 et accepté à 17:09, en 12 minutes environ, pour 30 permises.

Dans les sorties recopiées, le chemin `/travail/...` vu du conteneur est écrit `<volume>/...`, car `/travail` est le volume. Rien d'autre n'est changé.

## 2. Tableau des énoncés

Les lignes de la preuve vont de `theorem` à la dernière ligne de la démonstration.

| Énoncé | Théorème | Résultat | Lectures | Lignes de la preuve |
|---|---|---|---|---|
| E1 | `somme_elargie` | démontré, énoncé inchangé | 1 | 9 |
| G1 | `somme_de_la_perte` | démontré, énoncé inchangé | 1 | 17 |
| G2 | `perte_entiere_minoree` | démontré, énoncé inchangé | 1 | 18 |
| G3 | `besoin_de_la_ligne` | démontré, énoncé inchangé | 1 | 8 |
| G4 | `la_ligne_comparee` | démontré, énoncé inchangé | 3 | 29 |
| témoin | `block_defect_le_at_place_temoin` | accepté (deux changements de forme, section 5) | 2 | 70 |
| M1 | `defaut_modere_au_besoin` | démontré, énoncé inchangé | 2 (+1 pour nettoyer) | 34 |

Les neuf lemmes d'appoint de G4 font ensemble 150 lignes. « Lectures » compte les lectures de Lean sur le fichier entier jusqu'à l'acceptation de l'énoncé.
- E1, G1, G2 et G3 étaient acceptés dès la première lecture de `Perte5.lean`. Pour G1 et G2, j'ai retiré ensuite des variantes de tactique que Lean signalait comme jamais exécutées.
- La troisième lecture de `Modere.lean` n'a servi qu'à retirer de M1 deux variantes de tactique inutiles, après son acceptation à la deuxième.

## 3. Adaptations d'énoncé

**Aucune.** Les énoncés E1, G1, G2, G3, G4 et M1 et la définition `besoinModere` sont ceux des consignes, au caractère près, et Lean les a acceptés sous cette forme. Je n'ai ajouté aucune hypothèse. G4 ne prend aucun autre énoncé en hypothèse.
- **G4** a été découpé : sa démonstration appelle neuf lemmes d'appoint (section 6). Son énoncé ne change pas.
- **Le témoin du fichier facultatif** a reçu deux changements de forme. Ce n'est pas un énoncé de la séance, et je les donne en section 5.

## 4. `Perte5.lean`

**D'où viennent ses lignes.**
- **Lignes 1 à 799** : les lignes 1 à 799 de `Perte4.lean`, sans changement (vérifié par programme). Ce sont les fichiers des séances précédentes :
  - le bloc `SommePremiers` et le bloc `Minoration`, qui n'importent que Mathlib ;
  - deux lemmes de `Perte.lean` ;
  - P3 et la partie neuve de « Fermer la comparaison ».
  Rien n'y est recopié directement du dépôt `grh-lean`. Ces lignes citent `lambdaLoss`, défini dans `grh-compact/src/New/Selmer/DeterminantBound.lean`.
- **Lignes 800 à 1096** : la partie neuve, donnée en entier ci-dessous.
  - Les sept définitions sont recopiées des consignes : `besoinModere`, `SommeElargie`, `SommeDeLaPerte`, `PerteEntiereMinoree`, `BesoinDeLaLigne`, `LaLigneComparee`.
  - Les démonstrations sont écrites ici.
  - Rien n'est recopié de `grh-lean`. La partie neuve cite des noms de ce dépôt : `Data`, `_root_.loss`, `Data.HasLogBound`, `D.scale`, `Data.c_ge`, `D.le_of_hasLogBound`, `D.nat_le_of_hasLogBound`, `D.le_m`, `D.k_pos`, `D.t_odd`.
- **Lignes 1098 à 1108** : les onze `#print axioms` de `Perte4.lean`, inchangés.
- **Lignes 1109 à 1113** : les cinq `#print axioms` neufs. Ensuite une ligne vide, puis `end Perte`.

**Le fichier final.** `<volume>/appoint/perte/Perte5.lean`, 1115 lignes, 53953 octets. Empreinte :
```
9b858aeb083dcdcccc9a385650415d41cbd5912aac4e9e765b5cff94b344a7c1  Perte5.lean
```
La copie de travail est identique à celle du volume (`cmp`).

**La partie neuve, en entier :**
```lean
-- Partie neuve : la perte entière.

/-- Le besoin du cas modéré, par unité de rang : deux fois l'exposant de `Lift.tame_types_exponent`
pour r, N = (r + t)·r, η = h² + 1 et W = 4·t. -/
def besoinModere (r t h : ℕ) : ℕ :=
  2 * (3 * (r ^ 2 * ((r + t) * r + 1) ^ 2) + 150 * (h ^ 2 + 1 + 4 * t + 1))

/-- E1. Sur un ensemble de nombres premiers qui contient ceux de N, les valuations pondérées donnent log N. -/
def SommeElargie : Prop :=
  ∀ (N : ℕ) (T : Finset ℕ), N ≠ 0 → (∀ p ∈ T, p.Prime) → N.primeFactors ⊆ T →
    (∑ p ∈ T, (padicValNat p N : ℝ) * Real.log p) = Real.log N

/-- G1. La perte locale de la preuve, additionnée sur les nombres premiers. -/
def SommeDeLaPerte : Prop :=
  ∀ {P} (D : Data P) (T : Finset ℕ), (∀ p ∈ T, p.Prime) →
    (D.gProd * grandProduit D.h₂ D.b₁).primeFactors ⊆ T →
    (∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l)
      = 10 ^ 6 * ((D.m : ℝ) / D.k * (D.b₁ * Real.log D.gProd + Real.log (grandProduit D.h₂ D.b₁)))

/-- G2. Elle vaut au moins 10⁶·(m/k)·b₁·(20·log b + 2·log(2b₁) − 2). -/
def PerteEntiereMinoree : Prop :=
  ∀ {P} (D : Data P) (T : Finset ℕ), (∀ p ∈ T, p.Prime) →
    (D.gProd * grandProduit D.h₂ D.b₁).primeFactors ⊆ T →
    10 ^ 6 * ((D.m : ℝ) / D.k * (D.b₁ * (20 * D.logB + 2 * Real.log (2 * D.b₁) - 2)))
      ≤ ∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l

/-- G3. Le besoin de la ligne, additionné : T4 aux grandeurs de la preuve. -/
def BesoinDeLaLigne : Prop :=
  ∀ {P} (D : Data P) (rang W : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime) →
    ∑ l ∈ T, (besoin (D.k * D.t) D.h₂ (rang * D.m / D.k) rang W D.b₁ l : ℝ) * Real.log l
      ≤ 1100 * ((rang * D.m / D.k : ℕ) : ℝ) * D.b₁ * Real.log D.h₂
        + 200 * rang * (W + 1) * ((D.b₁ : ℝ) / D.h₂)
        + 700000 * ((rang : ℝ) / ((D.k * D.t : ℕ) : ℝ)) * D.b₁ * Real.log (2 * D.b₁) ^ 2

/-- G4. La comparaison, pour la ligne : la perte permise vaut au moins 400·log b / log x fois le
besoin, cas cristallin et cas modéré ensemble. -/
def LaLigneComparee : Prop :=
  ∀ {P} (D : Data P) (rang W : ℕ) (T : Finset ℕ), (∀ l ∈ T, l.Prime) →
    (D.gProd * grandProduit D.h₂ D.b₁).primeFactors ⊆ T →
    99 * ((W + 1) * (D.k * D.t)) ≤ D.h₂ →
    (∑ l ∈ T, (besoin (D.k * D.t) D.h₂ (rang * D.m / D.k) rang W D.b₁ l : ℝ) * Real.log l
        + rang * besoinModere D.r D.t D.h₂ * Real.log D.gProd) * (400 * D.logB / D.logX)
      ≤ rang * ∑ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l

theorem somme_elargie : SommeElargie := by
  intro N T hN hT hsub
  rw [← Minoration.log_par_valuations N hN]
  symm
  apply Finset.sum_subset hsub
  intro p hpT hpN
  have hp := hT p hpT
  have hnd : ¬ p ∣ N := fun hd => hpN (Nat.mem_primeFactors.2 ⟨hp, hd, hN⟩)
  rw [padicValNat.eq_zero_of_not_dvd hnd, Nat.cast_zero, zero_mul]

theorem somme_de_la_perte : SommeDeLaPerte := by
  intro P D T hT hsub
  have hg : D.gProd ≠ 0 := NeZero.ne _
  have hG := grandProduit_ne_zero D.h₂ D.b₁
  rw [Nat.primeFactors_mul hg hG, Finset.union_subset_iff] at hsub
  have e1 := somme_elargie _ T hg hT hsub.1
  have e2 := somme_elargie _ T hG hT hsub.2
  have hl : ∀ l ∈ T, ((_root_.loss D l : NNReal) : ℝ) * Real.log l
      = 10 ^ 6 * ((D.m : ℝ) / D.k) * (D.b₁ * ((padicValNat l D.gProd : ℝ) * Real.log l)
        + (padicValNat l (grandProduit D.h₂ D.b₁) : ℝ) * Real.log l) := by
    intro l _
    unfold _root_.loss
    push_cast
    rw [valuation_du_grand_produit]
    ring
  rw [Finset.sum_congr rfl hl, ← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum, e1, e2]
  ring

theorem perte_entiere_minoree : PerteEntiereMinoree := by
  intro P D T hT hsub
  rw [somme_de_la_perte D T hT hsub]
  have h1 := permis_minore D.h₂ D.b₁
  have hgpos : (0 : ℝ) < D.gProd := Nat.cast_pos.2 (Nat.pos_of_ne_zero (NeZero.ne _))
  have jg : Real.exp (20 * D.logB) ≤ (D.gProd : ℝ) := by
    have i : Data.HasLogBound D false (D.gProd : ℝ) (ite false 22 20 * D.logB) := inferInstance
    exact i.out
  have h2 : 20 * D.logB ≤ Real.log D.gProd := by
    have := Real.log_le_log (Real.exp_pos _) jg
    rwa [Real.log_exp] at this
  have hmk : (0 : ℝ) ≤ (D.m : ℝ) / D.k := by positivity
  have hb : (0 : ℝ) ≤ (D.b₁ : ℝ) := Nat.cast_nonneg _
  have key : (D.b₁ : ℝ) * (20 * D.logB + 2 * Real.log (2 * D.b₁) - 2)
      ≤ D.b₁ * Real.log D.gProd + Real.log (grandProduit D.h₂ D.b₁) := by
    have := mul_le_mul_of_nonneg_left h2 hb
    linarith
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left key hmk) (by norm_num)

theorem besoin_de_la_ligne : BesoinDeLaLigne := by
  intro P D rang W T hT
  have h1 : 20 ≤ D.h₂ := D.nat_le_of_hasLogBound
  have h2 : 9801 * D.h₂ ^ 6 ≤ D.b₁ := D.nat_le_of_hasLogBound
  have h3 : 1 ≤ D.k * D.t := by
    have := Nat.mul_pos D.k_pos D.t_odd.pos
    omega
  exact besoin_total (D.k * D.t) D.h₂ (rang * D.m / D.k) rang W D.b₁ T h1 h2 h3 hT

/-- Appoint : les grandeurs entières de la preuve, sous la forme employée ici. -/
theorem entiers_de_la_ligne {P} (D : Data P) :
    20 ≤ D.h₂ ∧ 9801 ≤ D.b₁ ∧ 1 ≤ D.m ∧ 1 ≤ D.t ∧ 0 < D.k := by
  have h1 : 20 ≤ D.h₂ := D.nat_le_of_hasLogBound
  have h2 : 9801 * D.h₂ ^ 6 ≤ D.b₁ := D.nat_le_of_hasLogBound
  have h6 : 1 ≤ D.h₂ ^ 6 := Nat.one_le_pow _ _ (by omega)
  have hm := D.le_m
  exact ⟨h1, by omega, by omega, D.t_odd.pos, D.k_pos⟩

/-- Appoint : l'échelle de la preuve, sous la forme employée ici. -/
theorem echelle_de_la_ligne {P} (D : Data P) : (110 : ℝ) ≤ D.logX ∧ (0 : ℝ) < D.logB := by
  obtain ⟨s1, s2, s3, s4, -⟩ := D.scale
  have c1 := (Data.c_ge (P := P)).1
  norm_num at s1 s3 s4
  constructor
  · linarith
  · linarith

/-- Appoint : quatre tailles, lues dans les instances de la preuve. -/
theorem tailles_de_la_ligne {P} (D : Data P) :
    Real.log D.h₂ ≤ 40 * D.logX + 25 ∧ Real.log D.gProd ≤ 22 * D.logB ∧
      Real.log (2 * D.b₁) ≤ D.logB + 3 ∧ 1 ≤ Real.log (2 * D.b₁) := by
  obtain ⟨h1, hb, -, -, -⟩ := entiers_de_la_ligne D
  have hh20 : (20 : ℝ) ≤ D.h₂ := by exact_mod_cast h1
  have hb9801 : (9801 : ℝ) ≤ D.b₁ := by exact_mod_cast hb
  have hgpos : (0 : ℝ) < D.gProd := Nat.cast_pos.2 (Nat.pos_of_ne_zero (NeZero.ne _))
  have jh : |(D.h₂ : ℝ)| ≤ Real.exp (40 * D.logX + 25) := by
    have i : Data.HasLogBound D true (D.h₂ : ℝ) (40 * D.logX + ite true 25 0) := inferInstance
    exact i.out
  have jg : |(D.gProd : ℝ)| ≤ Real.exp (22 * D.logB) := by
    have i : Data.HasLogBound D true (D.gProd : ℝ) (ite true 22 20 * D.logB) := inferInstance
    exact i.out
  have jb : |(D.b₁ : ℝ)| ≤ Real.exp (D.logB + 2) := by
    have i : Data.HasLogBound D true (D.b₁ : ℝ) (D.logB + ite true 2 (-2)) := inferInstance
    exact i.out
  have hlh : Real.log D.h₂ ≤ 40 * D.logX + 25 := by
    have := Real.log_le_log (by linarith) (le_trans (le_abs_self _) jh)
    rwa [Real.log_exp] at this
  have hlgg : Real.log D.gProd ≤ 22 * D.logB := by
    have := Real.log_le_log hgpos (le_trans (le_abs_self _) jg)
    rwa [Real.log_exp] at this
  have hlb : Real.log D.b₁ ≤ D.logB + 2 := by
    have := Real.log_le_log (by linarith) (le_trans (le_abs_self _) jb)
    rwa [Real.log_exp] at this
  have hlg : Real.log (2 * D.b₁) ≤ D.logB + 3 := by
    rw [Real.log_mul (by norm_num) (ne_of_gt (by linarith))]
    have := Real.log_two_lt_d9
    linarith
  have hlg1 : 1 ≤ Real.log (2 * D.b₁) := by
    have e : Real.exp 1 ≤ 2 * D.b₁ := by linarith [Real.exp_one_lt_d9]
    have := Real.log_le_log (Real.exp_pos 1) e
    rwa [Real.log_exp] at this
  exact ⟨hlh, hlgg, hlg, hlg1⟩

/-- Appoint : une comparaison de tailles, par les instances de la preuve (pas 3). -/
theorem comparaison_des_premiers_cas {P} (D : Data P) :
    (280000000 : ℝ) * (D.logB + 3) ^ 2 ≤ 100000 * D.m * D.t :=
  D.le_of_hasLogBound

/-- Appoint : une comparaison de tailles, par les instances de la preuve (pas 4). -/
theorem comparaison_du_cas_modere {P} (D : Data P) :
    (8800 : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * D.logB * D.k ≤ 100000 * D.m * D.b₁ := by
  unfold besoinModere
  exact D.le_of_hasLogBound

/-- Appoint, pas 1 et 2 : le terme principal. -/
theorem terme_principal {P} (D : Data P) (rang : ℕ) :
    400 * (1100 * ((rang * D.m / D.k : ℕ) : ℝ) * D.b₁ * Real.log D.h₂)
      ≤ 17700000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨hlh, -, -, -⟩ := tailles_de_la_ligne D
  obtain ⟨h1, -, -, -, -⟩ := entiers_de_la_ligne D
  have hh20 : (20 : ℝ) ≤ D.h₂ := by exact_mod_cast h1
  have hb0 : (0 : ℝ) ≤ D.b₁ := Nat.cast_nonneg _
  have hlh0 : 0 ≤ Real.log D.h₂ := Real.log_nonneg (by linarith)
  have hdiv : ((rang * D.m / D.k : ℕ) : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / D.k) := by
    calc ((rang * D.m / D.k : ℕ) : ℝ) ≤ ((rang * D.m : ℕ) : ℝ) / (D.k : ℝ) := Nat.cast_div_le
      _ = (rang : ℝ) * ((D.m : ℝ) / D.k) := by push_cast; ring
  have hrm : (0 : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / D.k) := by positivity
  have e1 := mul_le_mul hdiv hlh hlh0 hrm
  have e2 := mul_le_mul_of_nonneg_left e1 hb0
  have e3 := mul_le_mul_of_nonneg_left hL110 (mul_nonneg hb0 hrm)
  linarith only [e2, e3]

/-- Appoint, pas 3 : la part en rang. -/
theorem part_en_rang {P} (D : Data P) (rang W : ℕ) (hW : 99 * ((W + 1) * (D.k * D.t)) ≤ D.h₂) :
    400 * (200 * rang * (W + 1) * ((D.b₁ : ℝ) / D.h₂))
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨h1, -, hmN, htN, hkN⟩ := entiers_de_la_ligne D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have ht1 : (1 : ℝ) ≤ D.t := by exact_mod_cast htN
  have hm1 : (1 : ℝ) ≤ D.m := by exact_mod_cast hmN
  have hh20 : (20 : ℝ) ≤ D.h₂ := by exact_mod_cast h1
  have hW' : (99 : ℝ) * ((W + 1) * (D.k * D.t)) ≤ D.h₂ := by exact_mod_cast hW
  have hh0 : (D.h₂ : ℝ) ≠ 0 := ne_of_gt (by linarith)
  have hk0 : (D.k : ℝ) ≠ 0 := hk.ne'
  have hA0 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) := by positivity
  have c1 : ((W : ℝ) + 1) * 99 * D.k ≤ D.h₂ := by
    have := mul_le_mul_of_nonneg_left ht1 (by positivity : (0 : ℝ) ≤ ((W : ℝ) + 1) * 99 * D.k)
    linarith only [this, hW']
  have c2 : ((W : ℝ) + 1) * 99 ≤ (D.h₂ : ℝ) / D.k := by
    rw [le_div_iff₀ hk]
    exact c1
  have hq0 : (0 : ℝ) ≤ (D.h₂ : ℝ) / D.k := by positivity
  have c3 : ((W : ℝ) + 1) * 99 ≤ (D.m : ℝ) / D.k * D.h₂ := by
    have e : (D.m : ℝ) / D.k * D.h₂ = D.m * ((D.h₂ : ℝ) / D.k) := by ring
    rw [e]
    have := mul_le_mul_of_nonneg_right hm1 hq0
    linarith only [this, c2]
  have c4 := mul_le_mul_of_nonneg_left c3 hA0
  have hZ0 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((D.m : ℝ) / D.k * D.h₂) := by positivity
  have c5 := mul_le_mul_of_nonneg_left hL110 hZ0
  have e : (rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX
      = (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((D.m : ℝ) / D.k * D.h₂) * D.logX := by
    field_simp
  have c6 : 0 ≤ (rang : ℝ) * ((D.b₁ : ℝ) / D.h₂) * ((W : ℝ) + 1) := by positivity
  linarith only [c4, c5, e, c6]

/-- Appoint, pas 3 : le terme des deux premiers cas. -/
theorem terme_des_premiers_cas {P} (D : Data P) (rang : ℕ) :
    400 * (700000 * ((rang : ℝ) / ((D.k * D.t : ℕ) : ℝ)) * D.b₁ * Real.log (2 * D.b₁) ^ 2)
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨-, -, hlg, hlg1⟩ := tailles_de_la_ligne D
  obtain ⟨-, -, -, htN, hkN⟩ := entiers_de_la_ligne D
  have cc := comparaison_des_premiers_cas D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have ht1 : (1 : ℝ) ≤ D.t := by exact_mod_cast htN
  have ht0 : (D.t : ℝ) ≠ 0 := ne_of_gt (by linarith)
  have hk0 : (D.k : ℝ) ≠ 0 := hk.ne'
  have e : (rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX
      = (rang : ℝ) / ((D.k * D.t : ℕ) : ℝ) * D.b₁ * (D.m * D.t * D.logX) := by
    push_cast
    field_simp
  have hsq : Real.log (2 * D.b₁) ^ 2 ≤ (D.logB + 3) ^ 2 := by
    exact pow_le_pow_left₀ (by linarith) hlg 2
  have hmt : (0 : ℝ) ≤ 100000 * D.m * D.t := by positivity
  have c1 : (280000000 : ℝ) * Real.log (2 * D.b₁) ^ 2 ≤ 100000 * (D.m * D.t * D.logX) := by
    have := mul_le_mul_of_nonneg_left (by linarith : (1 : ℝ) ≤ D.logX) hmt
    linarith only [this, hsq, cc]
  have hW0 : 0 ≤ (rang : ℝ) / ((D.k * D.t : ℕ) : ℝ) * D.b₁ := by positivity
  have c2 := mul_le_mul_of_nonneg_left c1 hW0
  linarith only [c2, e]

/-- Appoint, pas 4 : le cas modéré. -/
theorem terme_modere {P} (D : Data P) (rang : ℕ) :
    400 * ((rang : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * Real.log D.gProd)
      ≤ 100000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX) := by
  obtain ⟨hL110, -⟩ := echelle_de_la_ligne D
  obtain ⟨-, hlgg, -, -⟩ := tailles_de_la_ligne D
  obtain ⟨-, -, -, -, hkN⟩ := entiers_de_la_ligne D
  have cd := comparaison_du_cas_modere D
  have hk : (0 : ℝ) < D.k := by exact_mod_cast hkN
  have hr : (0 : ℝ) ≤ rang := Nat.cast_nonneg _
  have hbM : (0 : ℝ) ≤ (besoinModere D.r D.t D.h₂ : ℝ) := Nat.cast_nonneg _
  have d1 : (8800 : ℝ) * (besoinModere D.r D.t D.h₂ : ℝ) * D.logB
      ≤ 100000 * D.m * D.b₁ / D.k := by
    rw [le_div_iff₀ hk]
    exact cd
  have e : (100000 : ℝ) * D.m * D.b₁ / D.k = 100000 * ((D.m : ℝ) / D.k * D.b₁) := by ring
  rw [e] at d1
  have d2 := mul_le_mul_of_nonneg_left hlgg (mul_nonneg hr hbM)
  have d3 := mul_le_mul_of_nonneg_left d1 hr
  have hX0 : (0 : ℝ) ≤ (rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ := by positivity
  have d4 := mul_le_mul_of_nonneg_left (by linarith : (1 : ℝ) ≤ D.logX) hX0
  linarith only [d2, d3, d4]

theorem la_ligne_comparee : LaLigneComparee := by
  intro P D rang W T hT hsub hW
  have hG3 := besoin_de_la_ligne D rang W T hT
  have hG2 := perte_entiere_minoree D T hT hsub
  have ha := terme_principal D rang
  have hb := part_en_rang D rang W hW
  have hc := terme_des_premiers_cas D rang
  have hd := terme_modere D rang
  obtain ⟨hL110, hB0⟩ := echelle_de_la_ligne D
  obtain ⟨-, -, -, hlg1⟩ := tailles_de_la_ligne D
  have hr : (0 : ℝ) ≤ rang := Nat.cast_nonneg _
  have hLpos : (0 : ℝ) < D.logX := by linarith
  -- 5. Le côté gauche, divisé par log x.
  have hdivL : ∀ X : ℝ, X * 400 ≤ 18000000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX) →
      X * (400 * D.logB / D.logX) ≤ 18000000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁) * D.logB := by
    intro X hX
    rw [show X * (400 * D.logB / D.logX) = (X * 400) * D.logB / D.logX by ring, div_le_iff₀ hLpos]
    calc (X * 400) * D.logB
        ≤ (18000000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX)) * D.logB :=
          mul_le_mul_of_nonneg_right hX hB0.le
      _ = 18000000 * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁) * D.logB * D.logX := by ring
  -- 6. Le côté droit, par G2.
  have hR1 := mul_le_mul_of_nonneg_left hG2 hr
  have P1 : 0 ≤ (rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * (2 * Real.log (2 * D.b₁) - 2) :=
    mul_nonneg (by positivity) (by linarith)
  have Q1 : 0 ≤ (rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logB := by positivity
  refine le_trans (hdivL _ ?_) ?_
  · linarith only [hG3, ha, hb, hc, hd]
  · linarith only [hR1, P1, Q1]
```

**La sortie de Lean sur le fichier entier** (`<volume>/journaux/entiere_p5_3.log`) : aucune erreur, aucun avertissement.
```
16:50:52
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
code 0
duree 356.22 s
```

## 5. `Modere.lean`

**D'où viennent ses lignes.**
- **Lignes 1 à 8.** Ligne 1 : `import Main`. Lignes 3 à 7 : un commentaire, puis les quatre options de la section `[leanOptions]` de `grh-compact/lakefile.toml`, recopiées : `autoImplicit false`, `relaxedAutoImplicit false`, `maxSynthPendingDepth 3`, `maxHeartbeats 4000000`. L'option `pp.unicode.fun` ne change que l'affichage, et je ne l'ai pas recopiée. Ligne 8 : la ligne `open` de `OnePlaceDefect.lean` (sa ligne 7), recopiée telle quelle. Ensuite `namespace Modere`.
- **Lignes 15 à 84, le témoin.** Ce sont les lignes 15 à 84 de `grh-compact/src/New/Selmer/OnePlaceDefect.lean`, avec deux changements, et seulement ceux-là (vérifié par programme : oui) :
  - le nom `block_defect_le_at_place` devient `block_defect_le_at_place_temoin` ;
  - `loss` devient `_root_.loss`, sur les lignes 23, 44, 62 (lignes 23, 44, 62 de la source).
- **Lignes 87 à 90** : la définition `besoinModere`, avec son commentaire. Elle est identique, au caractère près, à celle de `Perte5.lean` (vérifié : oui).
- **Lignes 92 à 101** : l'énoncé de M1, recopié des consignes, au caractère près.
- **Lignes 102 à 122 : la preuve de M1**, recopiée de la source avec les changements suivants (vérifié par programme : oui) :
  - Les lignes 102 à 105 sont les lignes 24 à 27 de la source, et les lignes 107 à 115 sont ses lignes 28 à 36. À la ligne 28 de la source, j'ai retiré le nom `x` de `... rfl c x H` : M1 n'a pas de `let x`.
  - La ligne 106, `have N : ℓ ∣ D.N₁ * P.d → _ := N`, est **ajoutée** (voir plus bas).
  - La ligne 116, `obtain ⟨hD, ⟨n, ⟨⟩, Y⟩⟩ := H.dual, Y`, remplace la ligne 37 de la source. M1 n'a qu'un cas, et il n'y a pas de `x`.
  - Les lignes 117 à 122 sont les lignes 38 à 43 de la source, la branche modérée, sans la puce `·` et décalées de deux espaces vers la gauche.
- **Lignes 123 à 126** : la fin de M1, écrite ici. Elle vient à la place des lignes 44 à 46 de la source, où les auteurs comparent à la perte.
- **Ensuite** : deux `#print axioms` et `end Modere`.

**Les deux changements de forme du témoin.**
1. **`_root_.loss`.** À la première lecture, les trois `loss` du lemme recopié étaient ambigus. Lean le dit ainsi :
```
<volume>/appoint/perte/Modere.lean:17:46: error: Ambiguous term
  loss
Possible interpretations:
  _root_.loss D ℓ : NNReal
  
```
   `OnePlaceDefect.lean` n'importe pas le fichier où `Data.loss` est défini, alors que `Main` l'importe. Comme la ligne `open` ouvre `Data`, le nom devient ambigu.
2. **Les options du `lakefile.toml`.** Toujours à la première lecture, le témoin s'est arrêté sur `(deterministic) timeout at whnf, maximum number of heartbeats (200000)`. Le dossier vérifié règle `maxHeartbeats = 4000000` dans `lakefile.toml`. Les fichiers du dépôt sont construits avec ce réglage, mais `lake env lean` ne le transmet pas à un fichier lu à part. Avec les options recopiées, le témoin passe.

**La ligne ajoutée dans M1.** Le premier `obtain` des auteurs contient une fonction dont le type cite `P.N₁ s` pour un `s` qu'il ne fixe pas. Dans leur lemme, c'est la branche cristalline qui le fixe, à la ligne 69 de la source (`... .inr ⟨N h, ...⟩`). M1 n'a pas cette branche. Sans elle, Lean refusait l'`obtain` (`don't know how to synthesize implicit argument`). La ligne `have N : ℓ ∣ D.N₁ * P.d → _ := N` fixe `s` à celui des données : c'est ce que fait la branche cristalline. Elle ne change rien d'autre.

**La fin de M1.** Après le `refine` des auteurs, il reste `finrank × (2 × exposant) ≤ finrank × besoinModere`, dans `NNReal`. `grw [finrank_linearMap_self]` est le premier pas de leur ligne 44. Il ramène le rang du dual à celui de `L c`. Ensuite, `unfold besoinModere`, `push_cast` et une égalité par `ring` finissent la preuve. **Le rang, fois deux fois l'exposant de `tame_types_exponent` pris en r = `D.r`, N = (`D.r` + `D.t`)·`D.r`, η = `D.h₂`² + 1 et W = 4·`D.t`, est exactement `besoinModere` fois le rang.**

**Le fichier final.** `<volume>/appoint/perte/Modere.lean`, 131 lignes, 9033 octets. Empreinte :
```
7cc704a0701b0b6821f11f3e854160253bfe7216e640a4b4b720c7d313e49ac7  Modere.lean
```
**En entier :**
```lean
import Main

-- Les options du dossier vérifié (grh-compact/lakefile.toml, [leanOptions]), que « lake env lean » ne transmet pas.
set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3
set_option maxHeartbeats 4000000

open Lift CoeffRing Module Nat Classical NeZero NumberField Data Finset

namespace Modere

-- Recopié de grh-compact/src/New/Selmer/OnePlaceDefect.lean, lignes 15 à 84, sous un autre nom : le témoin.

lemma block_defect_le_at_place_temoin {P ℓ Γ} {D : Data P} [hp : ThePrime ℓ] [PadicIso ℓ] [Group Γ] [𝒥 :
  OverGp Γ ℓ] [TopologicalSpace Γ] {e r t J} (hJ : IsRowType D r t J) (hj :
  IsCompletionGroup e 𝒥.toGp) : ∀ᶠ O : CoeffRing ℓ in .atTop, ∀ {L : _ → GalLattice O Γ} {F K U},
  (∃ n, ℓ = D.g n ∧ ∀ s, IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) ∨
  F = ⊤ ∧ K = ⊥ → (∀ g, ∀ a ∈ U g, ∃ i, jump (L i).ρ g a ≠ 0) →
  (∀ i g, HasJumps (L i).ρ (coeffEmb O g) (i.elim (J (complexEmbOf e g)) fun c : Fin t ↦ {↑c})) →
  finrank O (L none) = r → ∀ c, let x := ite (c = none) 1 D.t; InClass F K U (L c) →
    O.normLength (relLength (crysCocycles (L c).tateDual.ρ) (cupOrthogonal (InClass F K U) _)) ≤
    𝒥.toGp.range.index * ↑(finrank O (L c) * (_root_.loss D ℓ / x)) := by
  obtain ⟨⟨k, -, he, un, y, A, hy⟩, N, ⟨i, a, m⟩⟩ := exists_kummer_chart Γ,
    D.nat_le_of_hasLogBound (B := D.k * D.t).trans' ∘
    le_of_dvd one_le ∘ hp.out.dvd_of_dvd_pow ∘ (dvd_trans · P.N₁_mul_d_dvd_M_omega), hJ.low_or_high,
    D.t_odd.pos, D.k_pos, hJ.t_le, (D.nat_le_of_hasLogBound : 3 * D.t ≤ D.h₂), D.h₂.le_mul_self
  filter_upwards [eventually_primitiveRoot (ℓ ^ k.f.val - 1)] with O ⟨ζ, z⟩ L F K U Y B T rfl c x H
  choose r R using @coeffEmb_surjective _ _ O; replace T i g a := R g ▸ T i _ a
  simp [T, Option.exists, Fin.exists_iff] at B
  have W g : let σ := complexEmbOf e (r g)
    let v := (IsInJumpWindow (D.h₂ ^ 2 + 1) · (ite (id (.mk σ ∈ D.thick)) D.b₁ D.b₂ + (i * D.h +
      D.h₂ - 2 * D.t)) (4 * D.t)); v (-cmSign σ) (U g) ∧ v (cmSign σ) ((U g).image (-· - 1)) := by
    intro σ; simpa [IsInJumpWindow, ← forall_and] using
      fun u h ↦ by obtain ⟨h, ⟨⟩⟩ := (B g u h).imp_left (m σ u),
      Int.units_eq_one_or (cmSign σ) <;> simp [*, w, abs_le] at h ⊢ <;> lia
  obtain ⟨hD, ⟨X⟩, ⟨n, ⟨⟩, Y⟩ | ⟨⟨⟩, ⟨⟩⟩⟩ := H.dual, (by lia : x ≤ D.t ∧ 0 < x), Y
  · have G g := (hj.2 g).2 (fixes_emb_of_fixes_rootsOfUnity fun z hz ↦
      (exists_apply_eq_pow (P.not_dvd_N₁_mul_d_of_modEq_one (D.g_modEq_one _)) hz
      g).elim (by simp [pow_eq_pow_of_modEq ((D.g_modEq_one _).pow _) hz]))
    refine normLength_defect_le hD.isPotCrys ?_ (tame_types_exponent (Γ :=
      ⟨Γ⟩) hj.1 G hD Y (hj.complexEmbOf_eq_iff.2
      (G (_ / 1)) ▸ W ·) (by grw [sub_le, a]; split <;> use D.nat_lt_of_hasLogBound))
    grw [finrank_linearMap_self, _root_.loss, ← one_le_padicValNat_of_dvd out, ← le_self_add, X]
    gcongr; rify; use D.le_of_hasLogBound
    clear * -; revert n; simp [gProd]
  let F := (coeffEmb O · ζ)
  have C {g g' k} (this : F g' = F g ^ k) :=
    cycCharMod_eq_iff.1 (cycCharMod_eq_of_isPrimitiveRoot (g := g' * g⁻¹) (.map_of_injective
    (.coe_submonoidClass_iff.2 z) g.injective) (by simpa [coeffEmb, F, ← map_pow]))
  let w z g := ite (ℓ ∣ D.cycloConductor) (.mk (complexEmbOf e g) ∈ D.thick) (F g = z)
  have u h := un fun _ ↦
    (hj.2 _).2 ∘ fixes_emb_of_fixes_rootsOfUnity ∘ apply_eq_self_of_mem_inertiaGroup h
  have σ h g g' (H : F g = F g' ^ 1) :=
    hj.complexEmbOf_eq_iff.2 (k.chart_isChartOf _ ⟨(fixes_roots_iff_fixesLambda (g * g'⁻¹)).1
    (by simpa using C H), sub_eq_iff_eq_add.2 (u h).1 ▸ by simp [k.theta_E]⟩)
  refine crystalline_defect_le (Γ := ⟨Γ⟩) _ D.m D.h₂ (finrank O (L c) * D.m / (D.k * x))
    D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound D.nat_le_of_hasLogBound
    D.nat_le_of_hasLogBound D.lt_of_hasLogBound (by grw [sub_le, a]; use D.nat_lt_of_hasLogBound)
    D.nat_le_of_hasLogBound (W · |>.1) (fun g _ h ↦ (W g).2 _
    (filter_subset (jump (L c).tateDual.ρ g · ≠ 0) _ h)) (hD.imp_right (by simp +contextual)) ?_ (by
    simp [_root_.loss, finrank_linearMap]; grw [cast_div_le, cast_div_le, ← X]; field
    norm_cast; clear * -
    lia) k ⟨ζ, by erw [card_units, card_flatFq, z.1]⟩ (∃ g, .mk (complexEmbOf e g) ∈ D.thick ∧
    F g = ·) (cmSign ∘ complexEmbOf e ∘ epsilon ∘ w) hj.1 he (by
    grw [Nat.le_mul_of_pos_right k.e k.f.pos, he, hj.index_eq_card_range, Finite.card_subtype_le]
    simpa [Embeddings.card, finrank_eq_two_mul_card_infinitePlace] using D.nat_le_of_hasLogBound)
    (fun g H ↦ by clear * - R σ H N C; grind [cmSign_eq_of_thick, @epsilon_spec _ (w (g ζ)) (by
    grind)]) (if h : _ then .inr ⟨N h, by simp [w, h]⟩ else .inl ⟨u h, le_of_not_ge (h ∘ (dvd_trans
    · (.trans (by cbv) ((P.3.mul_right _).mul_right _))) ∘ hp.out.dvd_primorial_iff.2)⟩) (by
    rintro h _ a p b q ⟨_, c, ⟨⟩⟩ ⟨_, _, E⟩ ⟨_, v, B⟩
    rcases (pow_sub_one_mul out _).trans (apply_eq_pow_of_isFrob hy (not_dvd_ordCompl hp.out out)
      ((P.isPrimitiveRoot_zeta.pow_of_dvd out (ordProj_dvd ..)).map_of_injective
      e.injective).1).symm,
      log_mono .refl hp.out.one_lt (D.nat_le_of_hasLogBound : D.h₂ ^ 3 ≤ (2 ^ D.s) ^ 12) with X
    simp [(hj.2 _).1 A, P.isPrimitiveRoot_zeta.ne_zero out, ← pow_mul 2] at *
    apply not_thick_of_short_arc c v (C B _ X) (C (by rwa [E, ← pow_mul, ← pow_add]) _ X)
      h <;> omega)
  cases c <;> [left; right] <;> simp [jump_tateDual H.isPotCrys, x,
    le_div_iff_mul_le, *] <;> clear W T H hD C
  exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by
    gcongr; induction J _ using Multiset.induction <;> simp [Multiset.count_cons,
    Multiset.countP_cons, sub_eq_iff_eq_add, neg_eq_iff_eq_neg]; lia)⟩
  grind

-- Recopié de Perte5.lean, au caractère près.
/-- Le besoin du cas modéré, par unité de rang : deux fois l'exposant de `Lift.tame_types_exponent`
pour r, N = (r + t)·r, η = h² + 1 et W = 4·t. -/
def besoinModere (r t h : ℕ) : ℕ :=
  2 * (3 * (r ^ 2 * ((r + t) * r + 1) ^ 2) + 150 * (h ^ 2 + 1 + 4 * t + 1))

/-- M1. Le cas modéré, avec son besoin au lieu de la perte. -/
theorem defaut_modere_au_besoin {P ℓ Γ} {D : Data P} [hp : ThePrime ℓ] [PadicIso ℓ] [Group Γ] [𝒥 :
  OverGp Γ ℓ] [TopologicalSpace Γ] {e r t J} (hJ : IsRowType D r t J) (hj :
  IsCompletionGroup e 𝒥.toGp) : ∀ᶠ O : CoeffRing ℓ in .atTop, ∀ {L : _ → GalLattice O Γ} {F K U},
  (∃ n, ℓ = D.g n ∧ ∀ s, IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) →
  (∀ g, ∀ a ∈ U g, ∃ i, jump (L i).ρ g a ≠ 0) →
  (∀ i g, HasJumps (L i).ρ (coeffEmb O g) (i.elim (J (complexEmbOf e g)) fun c : Fin t ↦ {↑c})) →
  finrank O (L none) = r → ∀ c, InClass F K U (L c) →
    O.normLength (relLength (crysCocycles (L c).tateDual.ρ) (cupOrthogonal (InClass F K U) _)) ≤
    𝒥.toGp.range.index * ↑(finrank O (L c) * (besoinModere D.r D.t D.h₂ : NNReal)) := by
  obtain ⟨⟨k, -, he, un, y, A, hy⟩, N, ⟨i, a, m⟩⟩ := exists_kummer_chart Γ,
    D.nat_le_of_hasLogBound (B := D.k * D.t).trans' ∘
    le_of_dvd one_le ∘ hp.out.dvd_of_dvd_pow ∘ (dvd_trans · P.N₁_mul_d_dvd_M_omega), hJ.low_or_high,
    D.t_odd.pos, D.k_pos, hJ.t_le, (D.nat_le_of_hasLogBound : 3 * D.t ≤ D.h₂), D.h₂.le_mul_self
  have N : ℓ ∣ D.N₁ * P.d → _ := N
  filter_upwards [eventually_primitiveRoot (ℓ ^ k.f.val - 1)] with O ⟨ζ, z⟩ L F K U Y B T rfl c H
  choose r R using @coeffEmb_surjective _ _ O; replace T i g a := R g ▸ T i _ a
  simp [T, Option.exists, Fin.exists_iff] at B
  have W g : let σ := complexEmbOf e (r g)
    let v := (IsInJumpWindow (D.h₂ ^ 2 + 1) · (ite (id (.mk σ ∈ D.thick)) D.b₁ D.b₂ + (i * D.h +
      D.h₂ - 2 * D.t)) (4 * D.t)); v (-cmSign σ) (U g) ∧ v (cmSign σ) ((U g).image (-· - 1)) := by
    intro σ; simpa [IsInJumpWindow, ← forall_and] using
      fun u h ↦ by obtain ⟨h, ⟨⟩⟩ := (B g u h).imp_left (m σ u),
      Int.units_eq_one_or (cmSign σ) <;> simp [*, w, abs_le] at h ⊢ <;> lia
  obtain ⟨hD, ⟨n, ⟨⟩, Y⟩⟩ := H.dual, Y
  have G g := (hj.2 g).2 (fixes_emb_of_fixes_rootsOfUnity fun z hz ↦
    (exists_apply_eq_pow (P.not_dvd_N₁_mul_d_of_modEq_one (D.g_modEq_one _)) hz
    g).elim (by simp [pow_eq_pow_of_modEq ((D.g_modEq_one _).pow _) hz]))
  refine normLength_defect_le hD.isPotCrys ?_ (tame_types_exponent (Γ :=
    ⟨Γ⟩) hj.1 G hD Y (hj.complexEmbOf_eq_iff.2
    (G (_ / 1)) ▸ W ·) (by grw [sub_le, a]; split <;> use D.nat_lt_of_hasLogBound))
  grw [finrank_linearMap_self]
  unfold besoinModere
  push_cast
  exact le_of_eq (by ring)

#print axioms block_defect_le_at_place_temoin
#print axioms defaut_modere_au_besoin

end Modere
```

**La sortie de Lean sur le fichier entier** (`<volume>/journaux/entiere_m1_3.log`). Elle n'a ni erreur ni avertissement. Elle contient un message d'information, `Try this: [apply] field_simp`, qui vient de la tactique `field` des auteurs à la ligne 62 du fichier, ligne 61 de la source. `choice` y est écrit sans préfixe parce que la ligne `open` ouvre `Classical` : c'est `Classical.choice`.
```
17:09:22
Try this:
  [apply] field_simp
'Modere.block_defect_le_at_place_temoin' depends on axioms: [propext, choice, Quot.sound]
'Modere.defaut_modere_au_besoin' depends on axioms: [propext, choice, Quot.sound]
code 0
duree 371.05 s
```

## 6. Lemmes d'appoint, noms, constantes de G4

**Les lemmes d'appoint**, tous dans `Perte5.lean`, avant G4 :
- `entiers_de_la_ligne` : 20 ≤ `D.h₂`, 9801 ≤ `D.b₁`, 1 ≤ `D.m`, 1 ≤ `D.t` et 0 < `D.k`.
  - Les deux premiers viennent de `D.nat_le_of_hasLogBound`, appliqué à `20 ≤ D.h₂` et à `9801 * D.h₂ ^ 6 ≤ D.b₁`.
  - Les trois autres viennent de `D.le_m`, `D.t_odd.pos` et `D.k_pos`.
- `echelle_de_la_ligne` : 110 ≤ log x et 0 < log b, par `D.scale` et `Data.c_ge` (c ≥ 64).
- `tailles_de_la_ligne` : log h₂ ≤ 40·log x + 25, log gProd ≤ 22·log b, log(2b₁) ≤ log b + 3 et 1 ≤ log(2b₁).
  - Les bornes du haut sont lues dans les instances `HasLogBound` de `Magnitudes.lean` (lignes 165, 167 et 177), prises par en haut.
  - S'y ajoutent `Real.log_two_lt_d9` et `Real.exp_one_lt_d9`.
- `comparaison_des_premiers_cas` : 280 000 000·(log b + 3)² ≤ 100 000·m·t, par `D.le_of_hasLogBound`.
- `comparaison_du_cas_modere` : 8 800·besoinModere·log b·k ≤ 100 000·m·b₁, par `D.le_of_hasLogBound`, après `unfold besoinModere`.
- `terme_principal`, `part_en_rang`, `terme_des_premiers_cas` et `terme_modere` : les quatre termes du côté gauche, chacun fois 400, majorés par une constante fois rang·(m/k)·b₁·log x.

Les deux comparaisons de tailles sont démontrées par le mécanisme des auteurs : les instances donnent les exposants, et `grind` avec `D.scale` les ordonne. Je n'ai rien écrit de plus pour elles.

**Pour G2**, la minoration exp(20·log b) ≤ gProd est l'instance de la ligne 165, prise par en bas, comme les consignes le disaient.

**Noms de Mathlib et de la preuve.** Les noms donnés par les consignes ont tous servi tels quels :
- `padicValNat.eq_zero_of_not_dvd`, `Finset.sum_subset`, `Minoration.log_par_valuations` ;
- `Nat.primeFactors_mul`, `valuation_du_grand_produit`, `grandProduit_ne_zero`, `permis_minore`, `besoin_total` ;
- `D.nat_le_of_hasLogBound`, `D.le_of_hasLogBound`, `finrank_linearMap_self`.

J'en ai employé d'autres :
- **Mathlib :** `Finset.union_subset_iff`, `Finset.mul_sum`, `Finset.sum_add_distrib`, `Nat.mem_primeFactors`, `Nat.cast_div_le`, `Real.log_le_log`, `Real.log_exp`, `Real.log_mul`, `div_le_iff₀`, `le_div_iff₀`, `pow_le_pow_left₀`, `mul_le_mul` et `mul_le_mul_of_nonneg_left/right`.
- **La preuve :** `Data.c_ge`, `D.le_m`, `D.k_pos` et `D.t_odd`.

Dans `Perte5.lean`, `unfold _root_.loss` déplie la perte. Je n'ai eu besoin d'aucun autre nom que ceux des consignes.

**Les constantes intermédiaires de G4.** On note X = rang·(m/k)·b₁·log x.
- **Terme principal :** 400·(1 100·⌊rang·m/k⌋·b₁·log h₂) ≤ **1,77·10⁷**·X. On emploie ⌊rang·m/k⌋ ≤ rang·m/k, log h₂ ≤ 40·log x + 25 et log x ≥ 110.
- **Part en rang :** 400·(200·rang·(W+1)·b₁/h₂) ≤ **10⁵**·X. On emploie l'hypothèse 99·(W+1)·k·t ≤ h₂, m ≥ 1 et log x ≥ 110.
- **Terme des deux premiers cas :** 400·(700 000·(rang/(k·t))·b₁·log(2b₁)²) ≤ **10⁵**·X. On emploie log(2b₁) ≤ log b + 3, la comparaison 280 000 000·(log b + 3)² ≤ 100 000·m·t et log x ≥ 1.
- **Cas modéré :** 400·(rang·besoinModere·log gProd) ≤ **10⁵**·X. On emploie log gProd ≤ 22·log b, la comparaison 8 800·besoinModere·log b·k ≤ 100 000·m·b₁ et log x ≥ 1.

Au total, (besoin + rang·besoinModere·log gProd)·400 ≤ **1,8·10⁷**·X. Après division par log x, le côté gauche de G4 vaut au plus 1,8·10⁷·rang·(m/k)·b₁·log b.

Le côté droit vaut au moins rang·10⁶·(m/k)·b₁·(20·log b + 2·log(2b₁) − 2), par G2. Comme log(2b₁) ≥ 1, c'est au moins **2·10⁷**·rang·(m/k)·b₁·log b.

Les consignes suggéraient 1,77·10⁷ + 10⁵ + 10⁵ = 1,79·10⁷. J'ai séparé la part en rang et le terme des deux premiers cas, chacun avec 10⁵, d'où 1,8·10⁷. Le facteur 400 et l'énoncé ne changent pas.

## 7. Étape 3

Le contrôle de l'étape 0 a été refait à la fin (`<volume>/journaux/entiere_etape3.log`) :
```
17:15:46
72fead102f663d5c7a407964a13dc0cf9d977207
status:[]
   "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
code 0
duree 339.06 s
```
Les quatre empreintes de l'étape 0, et les trois autres, n'ont pas changé (comparaison des deux relevés : identiques) :
```
a426265d5ebe50ac64c8a103403d8693c9d02cf0a7deea2f6b16b0e060f8c84b  Minoration.lean
170a88b828ac938fdd8f26a5dddc60d85c8b8195c37accbd2861573f0a8db5ee  Perte4.lean
b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c  Perte.lean
ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b  SommePremiers.lean
2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251  Perte3.lean
cdafa0781aea616d2f1945466a8638746806f6bbcf1b782862bb7c1015c3881f  New/Selmer/OnePlaceDefect.lean
8734252446cfa1053d5f24b34af1e68540d9fae72c2388d02773d25ecc165977  New/Data/Magnitudes.lean
```
La copie `<volume>/essai_chaine/` : même taille qu'aux séances précédentes. Le `diff -rq` de sa `src` avec celle du dossier vérifié ne trouve que `Magnitudes.lean` :
```
15078128659	<volume>/essai_chaine
15G	<volume>/essai_chaine
Les fichiers <volume>/grh-lean/grh-compact/src/New/Data/Magnitudes.lean et <volume>/essai_chaine/grh-compact/src/New/Data/Magnitudes.lean sont différents
```

## 8. Ce qui n'a pas été fait, les écarts, les surprises

- **Rien n'a été laissé de côté.** Les cinq énoncés de `Perte5.lean` et M1 sont démontrés. Aucun ne prend d'énoncé non démontré en hypothèse.
- **La machine était occupée.** `import Mathlib` seul prenait 230 s, puis 258 s. Je l'ai dit et j'ai attendu. Après le « continue », chaque lecture a pris entre 4 min 30 et 6 min 20, presque tout pour charger `Main` et Mathlib.
- **G4, première lecture.** La démonstration d'un seul tenant dépassait la limite de 200 000 « heartbeats » par déclaration. Lean l'a signalé deux fois : dans le calcul de `linarith`, et sur la déclaration entière.
  - E1, G1, G2 et G3 étaient déjà acceptés à cette lecture.
  - Je n'ai pas relevé la limite dans `Perte5.lean`. J'ai découpé la preuve en neuf lemmes d'appoint et employé `linarith only` avec la liste exacte des faits.
- **G4, deuxième lecture.** Une seule erreur, dans `terme_modere`. `linarith` traite `100000 * m * b₁ / k` comme un seul bloc, et ne pouvait pas le multiplier par `rang`. J'ai récrit cette inégalité en `100000 * (m / k * b₁)` avant de la multiplier. G4 est passé à la troisième lecture.
- **`Modere.lean`.** Il y a eu trois surprises de forme, toutes trois données en section 5 :
  - `Main` rend `loss` ambigu ;
  - `lake env lean` ne lit pas les options du `lakefile.toml` ;
  - une inconnue que seule la branche cristalline fixait.
  Aucune ne touche un énoncé.
- **Le message `Try this: [apply] field_simp`** de la sortie finale de `Modere.lean` vient du code des auteurs, recopié dans le témoin. Il apparaît aussi quand le dossier vérifié est construit. Je n'y ai pas touché.
- **G4 ne dit rien des autres réseaux, ni de ζ.** Il compare, pour la ligne, deux sommes écrites avec les grandeurs de la preuve. M1 dit seulement que le cas modéré du lemme des auteurs passe avec `besoinModere` à la place de la perte.

## 9. Programmes et fichiers d'appoint

- **Dans `<volume>/appoint/perte/`** : `Perte5.lean`, `Modere.lean` et `Vide.lean`.
- **Journaux** : `<volume>/journaux/entiere_*.log`.
- **Dans `<travail>/`** :
  - les lanceurs : `run.sh`, et `verifie_ro.sh` des séances précédentes ;
  - les morceaux des fichiers : `partie_neuve.lean`, `ecrire_modere.py`, `m1_enonce.txt`, `m1_fin.txt` ;
  - les états intermédiaires : `Perte5_essai1.lean`, `Perte5_essai2.lean`, `Modere_essai1.lean`, `Modere_essai2.lean` ;
  - les relevés : `empreintes_avant.txt`, `empreintes_apres.txt`, `ligne221.txt`, `sortie_etape3_copie.txt` ;
  - ce rapport, écrit par `ecrire_rapport.py`.

Ce rapport dit si Lean accepte que, pour la ligne, la perte locale permise dépasse le besoin d'un facteur 400·log b/log x. Il ne démontre rien sur ζ, il ne récrit pas la preuve de novembre, et il ne dit pas que sa chaîne pouvait être plus longue : deux autres comparaisons la tiennent au même endroit.
