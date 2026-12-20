#!/usr/bin/env python3
"""deux_enonces.py : les deux énoncés qui manquaient (la valuation au niveau N, le défaut cristallin), le compte des sauts bas,
et trois phrases sur les zéros de ζ acceptées par Lean

Suite de second_arrondi.py (notations : en tête de chaine_tendue.py). Il lit :
  verification/les_deux_enonces.md                         le rapport : deux énoncés, leurs preuves, des citeurs, les comparaisons
                                                           de tailles de trois autres lemmes, et un fichier de trois énoncés ;
  verification/le_second_arrondi.md, d_ou_vient_le_facteur_m.md, les_cinq_comparaisons.md, longueur_de_la_chaine.md
                                                           les relevés précédents, pour les lignes qu'on rapproche ;
  verification/lire_les_deux_enonces_pour_claude_code.md   la marche à suivre, pour le texte des trois énoncés proposés.
Et il fait sept choses :
  1. il vérifie que chaque ligne citée figure mot pour mot dans le rapport nommé, recompte les comparaisons, et relit les quatre
     qui sont recopiées (l < l' aux 193 points, comme dans Lean) ;
  2. la valuation au niveau N : ce que Lean énonce, ce qui est permis, et la seule comparaison qui les sépare ;
  3. le défaut cristallin : à quoi sert « 2·log(4·b₁) < m », ce que m y majore, et le poids des deux termes de la borne ;
  4. le compte des sauts bas : qui l'établit, et ce qu'il vaut ;
  5. la perte locale est-elle au plus juste ? Ce que Lean affiche, et une estimation qui reste une lecture ;
  6. les trois phrases sur les zéros de ζ : le texte accepté est celui qui était proposé ;
  7. le bilan des six comparaisons.

usage : python deux_enonces.py [--json sortie.json]
Il lit les rapports dans ../verification/. La sortie publiée est deux_enonces.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture. Il ne dit pas pourquoi le ½ est le bon exposant."""
import sys, os, re, json, math, random
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct                                          # la lecture des expressions, les points d'essai
import chaine_deux_cotes as cdc                                     # l'écriture de l'exposant de m dans les exposants de Lean
import second_arrondi as sa                                         # la lecture des comparaisons recopiées, les seuils

fr = lambda v, n=3: "aucun" if v is None else f"{float(v):.{n}f}".replace(".", ",")
mil = lambda v: f"{v:,}".replace(",", " ")
N0 = 18480

# (rapport, sujet, ce que c'est, la ligne)
CITATIONS = [
    ("R", "valuation", "l'énoncé de Data.gaugeLe_Bmu_at_N : sa conclusion", "  GaugeLe 1 (↑D.N ^ (3 * ↑D.m * ↑D.f * D.b)) ((Data.Bμ ϑ.toTameChar Ψ) φ)"),
    ("R", "valuation", "son hypothèse", "  (hφ : (IsSplitLevel.fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) ↑φ ∈ integralFormsAt D.Column (D.diagPointN 0)) :"),
    ("R", "valuation", "ce que dit GaugeLe", "  ∀ (g : Gf E n), weylGauge κ e (g * d) (↑φ g) ≤ c"),
    ("R", "valuation", "ce qu'est B_μ, d'après son commentaire", "The map B_μ from columns to algebraic forms on Y_m: the combination ∑_x Ψ(x)·(chain of m"),
    ("R", "valuation", "l'appui Data.chain₂_pairTranslates_eq_smul_chain : sa borne", "    ‖ιₚ t‖ ≤ ↑D.N ^ (2 * ↑D.m * ↑D.f * D.b) ∧"),
    ("R", "valuation", "son commentaire", "Some t with ‖ι t‖ ≤ N^{4fb(ϱ+1)} serves all data v_j and ramified columns φ: the chain of ϱ+1"),
    ("R", "valuation", "la preuve, ligne 118 : un lemme dont l'énoncé n'est pas recopié", "  118    have b := H.gaugeLe_chain ϑ.1.7.coprime_mul_left (fun j ↦ (D.liftKernel ϑ j).ω (_,"),
    ("R", "valuation", "la preuve, ligne 122 : m = 2·(ϱ + 1)", "  122      simp [weylGauge_smul, @id (_ = 2 * (_ + 1)) D.m_eq_two_mul_varrho_add_two ▸ this] at *"),
    ("R", "valuation", "la preuve, ligne 123 : les deux bornes réunies", "  123      grw [b, h.1]; simp [← rpow_add, NeZero.pos]; grind"),
    ("R5", "valuation", "la perte permise (relevé « les cinq comparaisons »)", "   84    ite (p ∈ D.nonsplitPrimes) (3 * D.loss p) (ite (p = D.N) (4 * D.m * D.f * D.b) 0)"),
    ("R", "valuation", "le citeur : la condition sur β", "  {β : ℤ} (hc : ↑β < (if p ∈ D.nonsplitPrimes then D.gain p else 0) - D.allowedLoss p + 1) :"),
    ("R", "valuation", "le citeur, ligne 289 : ce qu'il faut à la valuation", "  289    have k {ϑ Ψ φ} {c : ℝ} (h : GaugeLe 1 (p ^ c) (D.Bμ ϑ Ψ φ)) (e : c ≤ -β := by linarith) :"),
    ("R", "valuation", "le citeur, lignes 293 et 294 : la seule comparaison de tailles", "  293    · subst hN; have : 1 ≤ D.m * D.f * D.b :="),
    ("R", "valuation", "", "  294        D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow"),
    ("R", "valuation", "le citeur, ligne 296", "  296        k (D.gaugeLe_Bmu_at_N _ G r c)⟩"),
    ("R", "cristallin", "l'énoncé de crystalline_defect_le : ses quatre nombres", "  {L : Lift.GalLattice (↥↑O) GroupOverGp.G} (Q m h μ : ℕ) {G b δ η W : ℕ} {th : (↥↑O →ₐ[ℤ_[ℓ]] ℂ_[ℓ]) → Prop}"),
    ("R", "cristallin", "ses conditions de taille", "  (hQ : 99 * (Q * Q + (W + 1) * Q + Q + W + m) ≤ h) (hG : 99 * h ^ 3 ≤ G) (hb : 99 * (G * h ^ 3 + G) ≤ b)"),
    ("R", "cristallin", "la condition sur le logarithme", "(hm : 2 * Real.log (4 * ↑b) < ↑m)"),
    ("R", "cristallin", "la borne", "  (hy : ↑(10 ^ 5 * (Module.finrank (↥↑O) L.Carrier * (2 * lambdaLoss h b ℓ / Q * m) + μ * lambdaLoss h b ℓ)) ≤ y)"),
    ("R", "cristallin", "la borne, dans le commentaire", "j(Γ)]·y if y ≥ 10⁵(rk L·⌊2λ/Q⌋·m + μλ), λ = `lambdaLoss`. "),
    ("R", "cristallin", "le nombre de sauts, dans l'énoncé", "        (∀ u < 0, u ∈ U g ∨ u ∈ U' g → 2 * u ≤ -↑h) ∧ ∑ u ∈ Finset.Icc (-↑η) ↑η, jump L.ρ g u ≤ μ) ∨"),
    ("R", "cristallin", "la preuve, lignes 31 et 32 : le seul emploi de la condition", "   31    have M {H} (h : H ≤ 4 * b := by omega) : ℓ.log H < m := by grw [← @cast_lt ℝ, ← hm, h,"),
    ("R", "cristallin", "", "   32      natLog_le_logb, logb, ← hp.out.two_le, ← one_sub_inv_le_log_of_pos] <;> norm_num; linarith"),
    ("R", "cristallin", "la preuve, ligne 45 : un nombre x d'au plus m", "   45    have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))"),
    ("R", "cristallin", "ligne 52 : premier cas (ℓ ≤ Q)", "   52      refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_sparse_thick (by omega : _ ≤ 9 * G) hv (by"),
    ("R", "cristallin", "ligne 57 : trois valuations majorées par m", "   57      grw [KummerChart.differentExp, ite_le_sup, padicValNat_le_nat_log, M, M, M,"),
    ("R", "cristallin", "lignes 60 à 62 : le commentaire des auteurs, et le deuxième cas", "   60    -- If `h³ ≤ v`, then `v` pays for the general bound. If not, `ℓ` is at least `9 G` and divides no"),
    ("R", "cristallin", "", "   62    by_cases Z : h ^ 3 ≤ v"),
    ("R", "cristallin", "ligne 63", "   63    · refine ex M fun _ _ _ _ P _ ↦ P.scaledCupBounds_two_sizes le_rfl hv ?_ rfl hu.1 hu.2 ?_ ?_ (by"),
    ("R", "cristallin", "lignes 65 à 74 : le troisième cas, le seul où figure μ", "   65    obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by"),
    ("R", "cristallin", "", "   70    exact if n : h / 5 ≤ v ∧ _ then by"),
    ("R", "cristallin", "", "   71      grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),"),
    ("R", "cristallin", "", "   72        ← (M bot_le).succ_le, @Nat.le_of_mul_le_mul_right (W + 1) K _ (by omega) Q₀]"),
    ("R", "cristallin", "", "   74    else by simp [relLength_eq_zero.2 (F (by clear * - n c; grind))]"),
    ("R", "cristallin", "l'emploi du lemme, ligne 57 de OnePlaceDefect.lean", "   57    refine crystalline_defect_le (Γ := ⟨Γ⟩) _ D.m D.h₂ (finrank O (L c) * D.m / (D.k * x))"),
    ("R", "cristallin", "ce que conclut le lemme qui l'emploie", "                    ↑toGp.range.index * ↑(↑(Module.finrank (↥↑O) (L c).Carrier) * (loss D ℓ / ↑x))"),
    ("R", "cristallin", "", "                have x := if c = none then 1 else D.t;"),
    ("R2", "cristallin", "la condition de taille telle que Lean l'affichait (relevé « le second arrondi »)", "  F  = (88 car.) 99 * (D.k * D.t * (D.k * D.t) + (4 * D.t + 1) * (D.k * D.t) + D.k * D.t + 4 * D.t + D.m)"),
    ("R2", "cristallin", "la condition sur le logarithme telle que Lean l'affichait", "  F  = (24 car.) 2 * Real.log (4 * ↑D.b₁)"),
    ("R4", "cristallin", "la perte locale (relevé « d'où vient le facteur m »)", "   79    NNReal := 10 ^ 6 * (D.m / D.k * (D.b₁ * padicValNat l D.gProd + lambdaLoss D.h₂ D.b₁ l))"),
    ("R4", "cristallin", "λ = lambdaLoss", "   75      ((2 * b).factorial * (∏ k ∈ .Ioc (b - 30 * h ^ 3) (b + 30 * h ^ 3), k) ^ h ^ 3)"),
    ("R", "sauts", "le champ de IsRowType", "  (σ : D.E →+* ℂ) : Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ r * D.m"),
    ("R", "sauts", "le commentaire de IsRowType", "j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. "),
    ("R", "sauts", "le lemme isRowType_auxPair : son énoncé", "isRowType_auxPair {P : Parameters} {D : Data P} {j : ℕ} (hj : j ∈ D.LiftIndex) :"),
    ("R", "sauts", "", "  IsRowType D D.r D.t fun σ =>"),
    ("R", "sauts", "sa preuve, lignes 39 et 40 : le compte", "   39      (D.nat_le_of_hasLogBound (B := D.h₂ ^ 2))]⟩, fun σ ↦ (mul_le_mul' (?_ : _ ≤ D.r + 1 - D.k)"),
    ("R", "sauts", "", "   40      D.k_le_r).trans (by grind), fun σ ↦ ?_ <;> induction D.r <;> simp_all [countP_cons] <;> grind"),
    ("R1", "sauts", "r + 1 = k + m (relevé « longueur de la chaîne »)", "  139  @[grind! .] lemma r_add : D.r + 1 = D.k + D.m := (Nat.sub_add_cancel D.nat_le_of_hasLogBound).symm"),
    ("R1", "sauts", "100·m ≤ k", "  195  lemma hundred_mul_m_le_k : 100 * D.m ≤ D.k := D.nat_le_of_hasLogBound"),
    ("R1", "sauts", "t vaut au moins x⁵", "  146  instance : HasLogBound D u D.t (5 * D.logX + ite u 8 0) := t.eq_1 D ▸ .of_mem_Icc"),
    ("R", "sauts", "où le compte sert : ligne 81 de OnePlaceDefect.lean", "src/New/Selmer/OnePlaceDefect.lean:81:  exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by"),
    ("R", "sauts", "l'autre fabricant, exists_isFitFamily, lignes 30 à 32 : les paires de rang un", "   32      Int.units_natAbs, !(D.nat_lt_of_hasLogBound : 2 * D.h₂ ^ 2 + D.t < D.w _ _)])"),
    ("R", "sauts", "exists_isFitFamily, lignes 38 et 39 : les budgets, sommés sur les nombres premiers", "   38    choose s s' using fun T (hT : ∀ l ∈ T, Nat.Prime l) ↦ show ∑ l ∈ T, rowBudget D l * log l ≤ D.B₀ ∧"),
    ("R2", "juste", "aux nombres premiers qui divisent g : le besoin (relevé « le second arrondi »)", "  F  = (92 car.) 2 * (3 * (↑D.r ^ 2 * ((↑D.r + ↑D.t) * ↑D.r + 1) ^ 2) + 150 * (↑D.h₂ ^ 2 + 1 + 4 * ↑D.t + 1))"),
    ("R2", "juste", "et la part de perte permise qui le paie", "  G  = (43 car.) 10 ^ 6 * (↑D.m / ↑D.k * (↑D.b₁ * 1)) / ↑D.t"),
    ("R2", "juste", "la ligne de preuve qui les oppose (ligne 44 de OnePlaceDefect.lean)", "   44      grw [finrank_linearMap_self, loss, ← one_le_padicValNat_of_dvd out, ← le_self_add, X]"),
    ("R", "phrases", "premier énoncé", "theorem zeta_sans_zero_a_droite (s : ℂ) (hs : 1 / 2 < s.re) : riemannZeta s ≠ 0 := by"),
    ("R", "phrases", "deuxième énoncé", "theorem zeros_de_zeta_sur_la_droite (s : ℂ) (h0 : riemannZeta s = 0) (hs : 0 < s.re) : s.re = 1 / 2 := by"),
    ("R", "phrases", "troisième énoncé", "theorem zeros_de_zeta (s : ℂ) (h0 : riemannZeta s = 0) :"),
    ("R", "phrases", "", "    (∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) ∨ s.re = 1 / 2 := by"),
    ("R", "phrases", "la réponse de Lean", "'Dossier.zeta_sans_zero_a_droite' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("R", "phrases", "", "'Dossier.zeros_de_zeta_sur_la_droite' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("R", "phrases", "", "'Dossier.zeros_de_zeta' depends on axioms: [propext, Classical.choice, Quot.sound]"),
]
ATTENDU = {"Data.gaugeLe_Bmu_at_N": (0, 0, 57), "crystalline_defect_le": (0, 0, 77), "exists_isFitFamily": (7, 3, 90),
           "isRowType_auxPair": (3, 0, 17), "IsLabelledColumn.isRow": (2, 1, 55)}
CITEURS = {"Data.gaugeLe_Bmu_at_N": ["Data.exists_indexDvd_Bmu_divisible"], "crystalline_defect_le": ["block_defect_le_at_place"],
           "IsRowType.mk": ["IsRowType", "exists_isFitFamily", "isRowType_auxPair"], "IsRow.mk": ["IsLabelledColumn.isRow", "IsRow"],
           "IsRow.toIsRowType": ["IsRow.eventually_isBalanced", "ribet_columns", "sum_blockLoss_le"]}


# ------------------------------------------------------------------ de petits polynômes exacts, pour rapprocher deux écritures
class Poly:
    """polynôme à coefficients entiers : dictionnaire monôme -> coefficient, un monôme étant un tuple trié de (variable, degré)"""
    def __init__(self, d): self.d = {k: v for k, v in d.items() if v}
    def __eq__(self, o): return self.d == o.d
    def __add__(self, o):
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return Poly(d)
    def __mul__(self, o):
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                m = dict(k1)
                for x, e in k2:
                    m[x] = m.get(x, 0) + e
                k = tuple(sorted(m.items()))
                d[k] = d.get(k, 0) + v1 * v2
        return Poly(d)


def poly(texte, subst):
    """lit une expression faite de +, *, parenthèses, entiers et noms ; chaque nom est remplacé par le polynôme subst[nom]"""
    T = re.findall(r"\d+|[A-Za-z_.₀-₉]+|[()+*]", texte)
    assert "".join(T) == texte.replace(" ", ""), texte
    pos = [0]

    def atome():
        t = T[pos[0]]; pos[0] += 1
        if t == "(":
            v = somme(); assert T[pos[0]] == ")"; pos[0] += 1; return v
        return Poly({(): int(t)}) if t.isdigit() else subst[t]

    def produit():
        v = atome()
        while pos[0] < len(T) and T[pos[0]] == "*":
            pos[0] += 1; v = v * atome()
        return v

    def somme():
        v = produit()
        while pos[0] < len(T) and T[pos[0]] == "+":
            pos[0] += 1; v = v + produit()
        return v

    v = somme(); assert pos[0] == len(T)
    return v


def citeurs(R, nom):
    m = re.search(r"^Citeurs de `" + re.escape(nom) + r"` \(`citeurs\.py`, `graphe\.tsv` ; `" + re.escape(nom) + r"` présent dans `graphe\.tsv` : oui\) : \*\*(\d+)\*\*\.\n\n((?:- `[^`]+` \([^)]*\)\n)+)", R, re.M)
    noms = re.findall(r"^- `([^`]+)`", m.group(2), re.M)
    assert len(noms) == int(m.group(1))
    return noms


def bloc_lean(texte, debut):
    """le premier bloc ```lean qui suit le repère `debut`"""
    i = texte.index(debut); i = texte.index("```lean\n", i) + 8
    return texte[i:texte.index("\n```", i)]


def crible(n):
    import numpy as np
    c = np.ones(n + 1, dtype=bool); c[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if c[p]:
            c[p * p::p] = False
    return np.flatnonzero(c)


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = None
    if "--json" in arg:
        i = arg.index("--json"); sortie = arg[i + 1]; del arg[i:i + 2]
    V = os.path.join(ICI, "..", "verification")
    lis = lambda n: open(os.path.join(V, n), encoding="utf-8").read()
    RAP = {"R": lis("les_deux_enonces.md"), "R2": lis("le_second_arrondi.md"), "R4": lis("d_ou_vient_le_facteur_m.md"),
           "R5": lis("les_cinq_comparaisons.md"), "R1": lis("longueur_de_la_chaine.md")}
    R, R2 = RAP["R"], RAP["R2"]
    MARCHE = lis("lire_les_deux_enonces_pour_claude_code.md")
    J = {}
    ct.NOMS["P.N₀"] = "N0"; ct.NOMS["P.d"] = "d0"
    ct.M_SI = cdc.M_SI_BAS
    TOUS = ct.PTS + [ct.LOINTAIN]
    for pt in TOUS:
        pt["N0"] = Fr(N0); pt["d0"] = Fr(9239)
    print("Les deux énoncés qui manquaient, le compte des sauts bas, et trois phrases sur les zéros de ζ")
    print("Source : verification/les_deux_enonces.md, et quatre relevés précédents. Notations : en tête de chaine_tendue.py.")

    # ---------------------------------------------------------------- 1. citations, comptes, comparaisons recopiées
    manquantes = [c for c in CITATIONS if c[3] not in RAP[c[0]]]
    assert not manquantes, manquantes
    comptes = {m.group(1): (int(m.group(2)), int(m.group(3)), int(m.group(4)))
               for m in re.finditer(r"^`#comparaisons (\S+)` : \*\*(\d+) applications, (\d+) retenues?\*\* ; déclarations parcourues : (\d+)\.$", R, re.M)}
    tableau = {m.group(1): (int(m.group(2)), int(m.group(3)), int(m.group(4))) for m in re.finditer(r"^\| `(\S+)` \| (\d+) \| (\d+) \| (\d+) \|$", R, re.M)}
    assert {**tableau, **comptes} == ATTENDU and all(tableau[n] == ATTENDU[n] for n in tableau), (comptes, tableau)
    A = sa.applications(R)
    par = {n: [a for a in A if a["decl"] == n] for n in ATTENDU}
    assert [len(par[n]) for n in ATTENDU] == [0, 0, 3, 0, 1] and all(a["retenue"] for a in A)
    assert all(a["retenue"] == (a["inst_m"] or a["cite_m"] or a["cite_rho"]) for a in A) and all(a["regle"] in sa.STRICTES for a in A)
    assert all(sa.tient(a, pt, ct.ORIGINE) for a in A for pt in TOUS), "une comparaison acceptée par Lean ne passe pas ici"
    assert all(citeurs(R, n) == c for n, c in CITEURS.items())
    assert "Il l'accepte au **premier essai**, sans aucun changement." in R and "Ni erreur ni avertissement. Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide`" in R
    axiomes = re.findall(r"^'(\S+)' depends on axioms: \[propext, Classical\.choice, Quot\.sound\]$", R, re.M)
    cinq = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
    assert axiomes == cinq + ["Dossier.zeta_sans_zero_a_droite", "Dossier.zeros_de_zeta_sur_la_droite", "Dossier.zeros_de_zeta"] + cinq
    assert "sorryAx" not in R.replace("sans `sorryAx`", "") and R.count("commit: 72fead102f663d5c7a407964a13dc0cf9d977207") == 2
    print()
    print(f"1. CONTRÔLE : les {len(CITATIONS)} lignes citées ci-dessous figurent mot pour mot dans le rapport nommé.")
    print("  Comparaisons de tailles (les quatre règles de la preuve) dans cinq déclarations :")
    print("      " + ", ".join(f"{n} {c[0]}" for n, c in ATTENDU.items()) + ".")
    print(f"  Celles où m ou ϱ figure : {sum(c[1] for c in ATTENDU.values())}, toutes recopiées. Relues ici : l < l' aux {len(TOUS)} points, comme dans Lean.")
    print("  Citeurs, d'après le rapport :")
    for n, c in CITEURS.items():
        print(f"      {n:<28} cité par : {', '.join(c)}")
    print("  État du dossier vérifié, au début et à la fin : même commit, statut vide, cinq théorèmes, mêmes trois axiomes.")
    J["citations"] = len(CITATIONS); J["comparaisons"] = {n: {"total": c[0], "retenues": c[1]} for n, c in ATTENDU.items()}
    montre = lambda sujet: [print(f"    {q + ' :' if q else ''}\n        {l.strip()}" if q else f"        {l.strip()}") for _, s, q, l in CITATIONS if s == sujet]

    # ---------------------------------------------------------------- 2. la valuation au niveau N
    print()
    print("2. LA VALUATION AU NIVEAU N (Data.gaugeLe_Bmu_at_N)")
    montre("valuation")
    for rho in list(range(0, 50)) + [4999, 10 ** 6]:                 # m = 2ϱ + 2 : l'exposant du commentaire est celui de l'énoncé
        m = 2 * rho + 2
        assert 4 * (rho + 1) == 2 * m and 3 * m - 2 * m == m == 2 * (rho + 1)
    random.seed(20261220)
    serre = 0
    for _ in range(20000):                                            # β entier, β < 1 − 4·A, et A ≥ 1 : alors 3·A ≤ −β
        a = Fr(random.randint(1, 10 ** 6), random.randint(1, 10 ** 3))
        if a < 1:
            continue
        beta = math.ceil(1 - 4 * a) - 1
        assert beta < 1 - 4 * a and 3 * a <= -beta
        serre = max(serre, Fr(3 * a, -beta))
    a = Fr(1, 10); beta = math.ceil(1 - 4 * a) - 1
    assert beta == 0 and not 3 * a <= -beta                           # sans A ≥ 1, la conclusion peut manquer : la comparaison sert bien à cela
    fo = [a for a in sa.applications(R2) if a["decl"] == "Data.exists_indexDvd_fourierOp_pow"]
    assert len(fo) == 1 and fo[0]["F"] == "↑D.a * (↑D.ϱ + 1 + 1)"
    marge_f = min((ct.val(sa.exposant(fo[0]["l'"]), pt, ct.ORIGINE)[0] - ct.val(sa.exposant(fo[0]["l"]), pt, ct.ORIGINE)[0]) / pt["X"] for pt in TOUS)
    print("  lecture :")
    print("    Lean énonce : la jauge de B_μφ au niveau N vaut au plus N^(3·m·f·b). La perte permise au niveau N est 4·m·f·b.")
    print("    Dans le lemme qui cite celui-ci, β est un entier plus petit que 1 − 4·m·f·b, et il faut 3·m·f·b ≤ −β. La seule comparaison")
    print("    de tailles de cette branche est 1 ≤ m·f·b : elle suffit (refait ici sur 20 000 cas tirés au hasard), et il la faut")
    print("    (pour m·f·b = 1/10, β = 0 serait permis, et 3/10 ≤ 0 est faux).")
    print(f"    Entre ce que Lean démontre et ce qui est permis, la marge est donc de 4/3. Dans l'autre emploi de cette perte (l'indice,")
    print(f"    par le lemme de l'opérateur de Fourier), elle était de x^{fr(marge_f, 2)} d'après les exposants de Lean.")
    print("    D'où vient l'exposant 3·m·f·b ? Deux tiers d'un facteur t dont la norme vaut au plus N^(2·m·f·b) : son commentaire l'écrit")
    print("    N^(4·f·b·(ϱ + 1)), pour « la chaîne de ϱ + 1 paires » ; c'est le même nombre, puisque m = 2·(ϱ + 1). Le dernier tiers vient,")
    print("    d'après les lignes 118 à 123, d'un lemme sur la jauge de la chaîne, dont l'énoncé n'est pas recopié. Dans ce lemme-ci, aucune")
    print("    des quatre règles de comparaison n'est appliquée (0 sur 57 déclarations parcourues) : le m de l'énoncé n'y majore aucun")
    print("    logarithme par ces règles.")
    print("    Ce m est donc un compte : celui des relèvements de la chaîne, deux par paire. Ce que coûte une paire, N^(4·f·b), n'est pas expliqué.")
    J["valuation"] = {"enonce": 3, "permis": 4, "tiers_affiches": 2, "marge_indice_X": float(marge_f), "applications": 0}

    # ---------------------------------------------------------------- 3. le défaut cristallin
    print()
    print("3. LE DÉFAUT CRISTALLIN (crystalline_defect_le)")
    montre("cristallin")
    # 3a. le rapprochement des deux écritures : Q = k·t, W = 4·t, m = D.m, h = D.h₂, b = D.b₁
    k_, t_, m_ = (Poly({((x, 1),): 1}) for x in "ktm")
    gabarit = poly("99 * (Q * Q + (W + 1) * Q + Q + W + m)", {"Q": k_ * t_, "W": Poly({(): 4}) * t_, "m": m_})
    affiche = poly("99 * (D.k * D.t * (D.k * D.t) + (4 * D.t + 1) * (D.k * D.t) + D.k * D.t + 4 * D.t + D.m)", {"D.k": k_, "D.t": t_, "D.m": m_})
    assert gabarit == affiche and len(gabarit.d) == 5
    assert "2 * Real.log (4 * ↑b)".replace("↑b", "↑D.b₁") == "2 * Real.log (4 * ↑D.b₁)"
    bd = [a for a in sa.applications(R2) if a["decl"] == "block_defect_le_at_place"]
    logm = [a for a in bd if a["G"] == "↑D.m"]
    assert len(logm) == 1 and logm[0]["F"] == "2 * Real.log (4 * ↑D.b₁)" and logm[0]["regle"] == "Data.lt_of_hasLogBound"
    assert "`hm` figure sur **2 lignes** de la source de `crystalline_defect_le`" in R and "`src/New/Selmer/CrystallineBound.lean`) : 20, 31." in R
    assert "`#appuisLog crystalline_defect_le` : appuis directs écrits à la main 80 ; énoncé citant Real.log 0 ; déclarations parcourues 77." in R
    enonce = bloc_lean(R, "**Nom donné : `crystalline_defect_le` ; nom trouvé : `crystalline_defect_le`**")
    ou_m = [l.strip() for l in enonce.split("\n") for _ in re.findall(r"(?<![\w.'])m(?![\w'])", l)]
    assert len(ou_m) == 4 and "(Q m h μ : ℕ)" in ou_m[0] and "(hQ : " in ou_m[1] and ou_m[2].startswith("(hm : ") and ou_m[3].startswith("(hy : "), ou_m
    src = bloc_lean(R, "Source (énoncé et preuve, 64 lignes) :")
    lignes = {int(l[:5]): l[7:] for l in src.split("\n")}
    assert sorted(lignes) == list(range(11, 75))
    preuve = {n: l for n, l in lignes.items() if n >= 31}
    ou_M = [n for n, l in preuve.items() if re.search(r"(?<![A-Za-z_.])M(?![A-Za-z_])", l)]
    ou_mu = [n for n, l in preuve.items() if "μ" in l]
    ou_ex = [n for n, l in preuve.items() if re.search(r"(?<![A-Za-z_.])ex (?:M|\{x\})", l)]
    assert ou_M == [31, 52, 57, 63, 72] and ou_mu == [71] and ou_ex == [45, 52, 63], (ou_M, ou_mu, ou_ex)
    assert [n for n, l in lignes.items() if "hm" in re.findall(r"[A-Za-zδηε_]+", l)] == [20, 31]
    # 3b. le logarithme : pour tout nombre premier ℓ et tout H de 1 à 4b, la partie entière de log_ℓ H est plus petite que 2·log(4b)
    pire = 0
    for _ in range(20000):
        b = random.randint(1, 10 ** random.randint(1, 40)); H = random.randint(1, 4 * b); l = random.choice([2, 2, 2, 3, 5, 7, 11, 101, 10007])
        e = 0
        while l ** (e + 1) <= H:
            e += 1
        assert e < 2 * math.log(4 * b) and e <= math.log(4 * b) / math.log(2) + 1e-9
        assert e + 1 <= math.floor(2 * math.log(4 * b)) + 1               # le nombre x de la preuve tiendrait sous ⌊2·log(4b)⌋ + 1
        pire = max(pire, e / (2 * math.log(4 * b)))
    ecart = min((ct.ORIGINE["bas"](pt) - ct.val(sa.exposant(logm[0]["l"]), pt, ct.ORIGINE)[0]) / pt["X"] for pt in TOUS)
    en_L = [ct.val(sa.exposant(logm[0]["l"]), pt, ct.ORIGINE)[0] / pt["L"] for pt in ct.PTS]
    s_log = sa.seuil(logm[0], ct.FAVORABLE)
    assert s_log[0] == "≥" and s_log[1] < Fr(2, 100) and max(en_L) - min(en_L) < Fr(1, 10 ** 6)
    # 3c. les deux termes de la borne, à l'emploi : Q = k·t ; la ligne (x = 1, rang r, μ = ⌊r·m/k⌋) et les réseaux de rang un (x = t, μ = ⌊m/(k·t)⌋)
    pire_ligne, pire_paye, cas = Fr(0), {1: Fr(0), 0: Fr(0)}, 0
    for _ in range(4000):
        m = 2 * random.randint(5000, 10 ** 6); k = random.randint(100 * m, 10 ** 4 * m); r = k + m - 1; t = r + 6 + 2 * random.randint(0, 10 ** 6)
        lam = random.randint(0, 10 ** random.randint(1, 30))
        K = 2 * lam // (k * t)
        for rang, x in ((r, 1), (1, t)):
            mu = rang * m // (k * x)
            besoin = 10 ** 5 * (rang * (K * m) + mu * lam)
            permis = rang * (10 ** 6 * (Fr(m, k) * lam)) / x                    # la perte locale, sans même son terme en b₁·v(g)
            assert besoin <= permis
            if x == 1:
                assert mu >= m and rang * K * m <= Fr(2, t) * Fr(r * m, k) * lam
                if lam:
                    pire_ligne = max(pire_ligne, Fr(rang * K * m, mu * lam) * t)
            else:
                assert mu == 0                                                  # m < k·t : aucun saut bas n'est permis à un réseau de rang un
            if lam:
                pire_paye[x == 1] = max(pire_paye[x == 1], Fr(besoin) / permis)
        cas += 1
    print("  lecture :")
    print("    3a. L'emploi. Avec Q = k·t, W = 4·t, m = D.m et h = D.h₂, la première condition de taille de l'énoncé devient, terme à terme,")
    print("        la comparaison que Lean affichait dans le relevé précédent (égalité de deux polynômes, vérifiée ici). Avec b = D.b₁, la condition")
    print("        sur le logarithme devient 2·log(4·b₁) < m, celle du relevé précédent. Le rapport le dit aussi, en comptant les arguments.")
    print("    3b. À quoi sert la condition. Elle figure sur deux lignes : l'énoncé, et la ligne 31. Là, elle donne le fait M : pour tout H d'au")
    print("        plus 4·b, le logarithme entier de H en base ℓ est plus petit que m. C'est juste, car ce logarithme vaut au plus log(4b)/log 2,")
    print(f"        soit 1,443·log(4b) : vérifié ici sur 20 000 cas, où ce logarithme atteint au plus {fr(pire, 3)} fois 2·log(4b).")
    print("        M sert ensuite quatre fois : lignes 52 et 63, pour un nombre x d'au plus m (la preuve écrit « ex M » : notre lecture est que")
    print("        x vaut un logarithme en base ℓ, plus un) ; ligne 57, pour majorer trois valuations par m ; ligne 72, pour dire 1 ≤ m.")
    print("        L'énoncé suffit à conclure. Le lemme vaut pour tout entier m, et m n'y figure qu'à quatre endroits : sa déclaration, deux")
    print("        conditions (99·(… + m) ≤ h, et 2·log(4·b) < m) et la borne, qui grandit avec lui. Le lemme qui l'emploie lui donne la longueur")
    print("        de la chaîne. Il pourrait lui donner ⌊2·log(4·b₁)⌋ + 1 : les deux conditions tiendraient encore, et le premier terme de la")
    print("        borne serait plus petit. C'est un arrondi, du même genre que les deux premiers : m y majore un logarithme.")
    print(f"        En exposants, d'après Lean : 2·log(4·b₁) a pour exposant {fr(max(en_L), 2)}·L environ, et m a pour exposant X/2 ; l'écart vaut")
    print(f"        au moins {fr(ecart, 2)}·X. Si m valait x^θ, la condition tiendrait dès θ = {fr(s_log[1])} à l'échelle favorable.")
    print("    3c. Le poids des deux termes. La borne est 10⁵·(rang·⌊2λ/Q⌋·m + μ·λ). Le premier terme porte l'arrondi ; le second, le nombre μ")
    print("        de sauts bas permis. Dans la preuve, μ ne figure que ligne 71, dans le troisième cas.")
    print(f"        Sur {mil(cas)} jeux de tailles tirés au hasard (r + 1 = k + m, 100·m ≤ k, t ≥ r + 6, λ quelconque) :")
    print(f"          pour la ligne (rang r, μ = ⌊r·m/k⌋) : le premier terme vaut au plus 2/t fois (r·m/k)·λ, donc 2/t fois le second à très peu près")
    print(f"          (au pire {fr(pire_ligne, 4)}/t) ;")
    print("          pour les réseaux à un seul saut, de rang un (μ = ⌊m/(k·t)⌋ = 0) : il ne reste que le premier terme ;")
    print(f"          dans les deux cas la perte locale, 10⁶·(m/k)·λ par unité de rang (divisée par t au rang un), paie la borne : celle-ci en")
    print(f"          vaut au plus {fr(pire_paye[1] * 100, 1)} % pour la ligne, et {fr(pire_paye[0] * 100, 1)} % au rang un.")
    print("        D'après Lean, t vaut au moins x⁵. Pour la ligne, l'arrondi pèse donc au plus 2/x⁵ du terme du compte : le m/k de la perte")
    print("        locale y est bien celui des sauts bas. Pour les réseaux de rang un, c'est l'arrondi qui le porte ; ils sont au plus t, chacun")
    print("        reçoit la perte divisée par t, et la ligne la reçoit r fois : ils pèsent au plus 1/(r + 1) du total.")
    J["cristallin"] = {"lignes_M": ou_M, "lignes_mu": ou_mu, "ecart_X": float(ecart), "exposant_L": float(max(en_L)), "seuil": float(s_log[1]), "pire_ligne_fois_t": float(pire_ligne)}

    # ---------------------------------------------------------------- 4. le compte des sauts bas
    print()
    print("4. LE COMPTE DES SAUTS BAS")
    montre("sauts")
    nb, large = 0, Fr(0)
    for m in (10 ** 4, 10 ** 4 + 2, 31622, 10 ** 5, 10 ** 6, 2 * 10 ** 6):
        for q in (100, 101, 150, 1000, 10 ** 5):
            k = q * m; r = k + m - 1
            assert r + 1 - k == m and k <= r and (r + 1 - k) * r == r * m and m * k <= r * m
            large = max(large, Fr(r, k)); nb += 1
            assert (1 * m) // k == 0                                   # au rang un, le champ ne permet aucun saut bas
    il = par["IsLabelledColumn.isRow"][0]
    s_il = sa.seuil(il, ct.FAVORABLE)
    assert il["F"] == "D.m * (4 * D.r + 2)" and il["G"] == "2 ^ D.s" and s_il[0] == "≥"
    fit = par["exists_isFitFamily"]
    assert [a["G"] for a in fit] == ["D.m", "D.B₀ / 2", "D.B₀ / 2"] and fit[0]["F"] == "1"
    assert re.sub(r"\s+", " ", fit[2]["F"]) == ("4 * (↑D.f * (10 ^ 6 * (↑D.m / ↑D.k * (↑D.b₁ * Real.log ↑D.gProd + Real.log (↑(2 * D.b₁).factorial * "
                                                "((↑D.b₁ + 30 * ↑D.h₂ ^ 3) ^ (30 * D.h₂ ^ 3 + 30 * D.h₂ ^ 3)) ^ D.h₂ ^ 3)))))")
    s_fit = [[sa.seuil(a, pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)] for a in fit]
    assert s_fit[1] == [None, None] and s_fit[2][0][0] == "≤" and abs(s_fit[2][0][1] - Fr(509, 1000)) < Fr(1, 10 ** 6)
    lf, lg = (ct.val(sa.exposant(fit[2][c]), ct.FAVORABLE, ct.ORIGINE)[1] for c in ("l", "l'"))
    assert lf.get("M↑") == 1 and lg.get("M↑") == -1 and lg.get("L") - lf.get("L") == Fr(9, 5) and lg.get("X") - lf.get("X") == 1
    assert lf.get("1") - lg.get("1") == 177 and lf.get("c") == 1 and "c" not in lg and lf.get("B") == lg.get("B") == 1
    print("  lecture :")
    print("    Le champ dit : par plongement, (nombre de sauts d'au plus 2·h₂² en valeur absolue) × k ≤ r × m. Deux déclarations fabriquent")
    print("    un « type de ligne » : isRowType_auxPair, pour les lignes des m relèvements, et exists_isFitFamily, pour des paires de rang un.")
    print("    Dans le premier, la preuve établit : au plus r + 1 − k sauts bas par plongement ; comme k ≤ r, leur nombre fois k vaut au")
    print("    plus (r + 1 − k)·r ; et ce produit vaut r·m, puisque r + 1 = k + m. Il y a donc au plus m sauts bas par plongement : exactement")
    print(f"    la longueur de la chaîne. Refait ici sur {nb} couples (m, k) ;")
    print(f"    le champ en permet r·m/k, soit au plus {fr(large, 4)} fois plus (k vaut au moins 100·m). Au rang un, le champ n'en permet aucun.")
    print("    Les comparaisons de tailles de ces déclarations où m figure :")
    for a, s in zip(fit + [il], s_fit + [[s_il]]):
        sens = {"≥": "à partir de", "≤": "jusqu'à"}
        dit = "tient pour tout θ de 0 à 100" if s[0] is None else f"tient {sens[s[0][0]]} θ = {fr(s[0][1], 3)}"
        F = re.sub(r"\s+", " ", a["F"]); F = F if len(F) < 90 else F[:86] + " …"
        print(f"        {a['decl']:<24}{sa.STRICTES[a['regle']]}  G = {a['G']:<10} {dit}")
        print(f"           F = {F}")
    print("    La troisième est la comparaison des budgets de ligne elle-même : d'après ses exposants, 2·(exposant de m) < X + 1,8·L − c − 177.")
    print(f"    Elle tient jusqu'à θ = {fr(s_fit[2][0][1])} à l'échelle favorable ({fr(s_fit[2][1][1], 9)} à l'échelle lointaine) : c'est le bord de la fenêtre,")
    print("    comme dans les relevés précédents.")
    J["sauts"] = {"compte": "m = r + 1 − k", "large": float(large), "seuil_budgets": float(s_fit[2][0][1]), "seuil_isRow": float(s_il[1])}

    # ---------------------------------------------------------------- 5. la perte locale est-elle au plus juste ?
    print()
    print("5. LA PERTE LOCALE EST-ELLE AU PLUS JUSTE ?")
    montre("juste")
    mod = [a for a in bd if a["G"] == "10 ^ 6 * (↑D.m / ↑D.k * (↑D.b₁ * 1)) / ↑D.t"]
    assert len(mod) == 1 and mod[0]["F"].startswith("2 * (3 * (↑D.r ^ 2") and mod[0]["regle"] == "Data.le_of_hasLogBound"
    lb = ct.val(sa.exposant(mod[0]["l"]), ct.FAVORABLE, ct.ORIGINE)[1]
    besoin_X = max(ct.val(sa.exposant(mod[0]["l"]), pt, ct.ORIGINE)[0] / pt["X"] for pt in TOUS)
    lp = ct.val(sa.exposant(mod[0]["l'"]), ct.FAVORABLE, ct.ORIGINE)[1]
    marge_B = min((ct.val(sa.exposant(mod[0]["l'"]), pt, ct.ORIGINE)[0] - ct.val(sa.exposant(mod[0]["l"]), pt, ct.ORIGINE)[0]) / pt["B"] for pt in TOUS)
    assert lb.get("X") == 80 and "B" not in lb and "M↑" not in lb and "M↓" not in lb and lp.get("B") == 1 and lp.get("M↓") == 1 and marge_B > Fr(999, 1000)
    part_g = (Fr(20, 22), Fr(22, 24))
    print("  5a. Ce que Lean affiche (relevé précédent). Aux nombres premiers ℓ qui divisent g, la preuve oppose un besoin, 2·(3·r²·((r + t)·r + 1)²")
    print(f"      + 150·(h₂² + 4·t + 2)), à la perte 10⁶·(m/k)·b₁/t. Le besoin a pour exposant {lb.get('X')}·X + {lb.get('1')} : une puissance de x, sans b ni m.")
    print(f"      La perte porte b₁ : l'écart d'exposants vaut au moins {fr(marge_B, 3)}·B. En ces nombres premiers, la perte locale dépasse donc le")
    print("      besoin d'un facteur voisin de b lui-même. Dans la somme des pertes sur tous les nombres premiers (le petit côté de la comparaison")
    print(f"      des budgets de ligne), ce terme vaut b₁·log g, avec g entre b²⁰ et b²², contre log((2b₁)!) ≈ 2·b₁·log b pour l'autre : entre")
    print(f"      {fr(part_g[0], 3)} et {fr(part_g[1], 3)} du total. Mais l'autre terme reste : la somme ne change que d'un facteur constant, et aucun exposant ne bouge.")
    # 5b. une estimation, sur de petits exemples : la part des nombres premiers où le terme du compte sert
    import numpy as np
    print("  5b. Notre lecture des lignes 62 à 74 (elle n'est pas affichée par Lean) : le terme du compte, μ·λ, ne sert que si ℓ > Q et")
    print("      h/5 ≤ λ < h³. Pour ces ℓ, λ = ⌊2b/ℓ⌋ : ce sont les nombres premiers de 2b/h³ à 10b/h qui ne divisent aucun entier voisin de b.")
    print("      Que pèsent-ils dans la somme des λ·log ℓ, qui vaut log((2b)!) + h³·(somme des log k pour k voisin de b) ?")
    print("      De petits exemples, calculés exactement, avec la plus petite taille que le lemme permette à peu près (b ≥ 9 801·h⁶) :")
    print(f"        {'b':>14}{'h':>5}{'nombres premiers':>19}{'leur part':>12}{'log(5h²) / (log(2b) − 1)':>28}")
    J["part"] = []
    for b, h in ((7200000, 3), (41 * 10 ** 6, 4), (16 * 10 ** 7, 5)):
        assert b >= 9801 * h ** 6
        bas, haut = 2 * b // h ** 3, min(10 * b // h, 2 * b)
        P = crible(haut); P = P[P > bas]
        lam = (2 * b) // P
        assert (P.astype(np.int64) * P > 2 * b).all()                  # v_ℓ((2b)!) = ⌊2b/ℓ⌋
        voisins = (b + 30 * h ** 3) // P - (b - 30 * h ** 3) // P
        garde = (voisins == 0) & (5 * lam >= h) & (lam < h ** 3)
        num = float((lam[garde] * np.log(P[garde])).sum())
        total = math.lgamma(2 * b + 1) + h ** 3 * float(np.log(np.arange(b - 30 * h ** 3 + 1, b + 30 * h ** 3 + 1, dtype=np.float64)).sum())
        est = math.log(5 * h * h) / (math.log(2 * b) - 1)
        print(f"        {mil(b):>14}{h:>5}{mil(int(garde.sum())):>19}{fr(num / total, 4):>12}{fr(est, 4):>28}")
        J["part"].append({"b": b, "h": h, "part": num / total, "estimation": est})
        assert 0.75 * est < num / total < est
    part_preuve = max((2 * (40 * pt["X"] + 25) + Fr(161, 100)) / (pt["B"] - 2 + Fr(69, 100) - 1) for pt in TOUS)
    assert part_preuve < Fr(1, 10 ** 10)
    print("      La part reste sous l'estimation, et s'en approche quand h grandit (les parties entières comptent moins).")
    print(f"      Aux tailles de la preuve (h = h₂, au plus e²⁵·x⁴⁰ ; b = b₁, au moins b/e²), l'estimation donne au plus {float(part_preuve):.1e}".replace(".", ",").replace("e-", "·10^−") + " aux 193 points :")
    print("      de l'ordre de 80·log x / log b. Si cette lecture est juste, la perte locale, définie de la même façon pour tous les nombres")
    print("      premiers, serait plus large que ce que le compte des sauts bas demande, d'un facteur de l'ordre de log b / log x ; et la")
    print("      comparaison des budgets de ligne laisserait à la chaîne une demi-puissance de log b de plus. Ce n'est PAS établi : Lean n'affiche")
    print("      aucune de ces grandeurs, et l'énoncé des lemmes des trois cas n'est pas recopié. Le bord de la fenêtre n'en dépend pas : deux")
    print("      autres comparaisons le tiennent au même endroit.")
    J["juste"] = {"besoin": {"X": int(lb.get("X")), "1": int(lb.get("1"))}, "besoin_X": float(besoin_X), "marge_B": float(marge_B), "part_g": [float(x) for x in part_g],
                  "part_preuve": float(part_preuve)}

    # ---------------------------------------------------------------- 6. les trois phrases
    print()
    print("6. TROIS PHRASES SUR LES ZÉROS DE ζ, ACCEPTÉES PAR LEAN")
    montre("phrases")
    propose = bloc_lean(MARCHE, "## Étape 4 : trois phrases à faire vérifier par Lean")
    accepte = bloc_lean(R, "Texte final du fichier, identique au texte proposé")
    assert propose == accepte and accepte.count("theorem ") == 4 and "sorry" not in accepte and "axiom " not in accepte.replace("#print axioms", "")
    appuis = sorted(set(re.findall(r"riemannZeta_[A-Za-z_]+", accepte)))
    assert appuis == ["riemannZeta_eq_zero_re", "riemannZeta_ne_zero_of_one_le_re"]
    print(f"  Le texte accepté est, caractère pour caractère, celui que proposait la marche à suivre ({len(accepte.splitlines())} lignes, quatre énoncés dont un lemme d'appui).")
    print("  Lean l'a accepté au premier essai, en 6 secondes, sans erreur ni avertissement ; mêmes trois axiomes que la preuve.")
    print("  Ces preuves ne citent que deux théorèmes sur ζ : riemannZeta_eq_zero_re, l'un des cinq théorèmes de la preuve de novembre, et")
    print("  riemannZeta_ne_zero_of_one_le_re, de Mathlib (pas de zéro de partie réelle ≥ 1). Le reste est de la logique : écarter le point 1")
    print("  et les zéros triviaux. Ce sont des reformulations du théorème des autres, pas une démonstration nouvelle.")
    J["phrases"] = {"identique": True, "lignes": len(accepte.splitlines()), "appuis": appuis}

    # ---------------------------------------------------------------- 7. le bilan
    BILAN = [
        ("formes de comparaison", "partage du budget, et un compte (3m coordonnées)", "vraie contrainte", "compte accepté par Lean"),
        ("multiplicateurs de ligne", "partage du budget, et un compte (degré ≤ 10m + 1)", "vraie contrainte", "compte accepté par Lean"),
        ("budgets de ligne", "partage du budget, et un compte (m sauts bas)", "vraie contrainte, réserve", "compte établi par un lemme lu ; la perte est peut-être large (5b)"),
        ("pertes permises au niveau N", "log N, et un compte (m relèvements)", "vraie contrainte, réserve", "énoncé affiché : N^(3·m·f·b) pour 4·m·f·b permis ; prix d'une paire non expliqué"),
        ("rapports de valeurs de Hecke", "partage du budget, et un ARRONDI", "arrondi", "comparaison affichée par Lean"),
        ("taille des colonnes", "un compte, et un ARRONDI", "arrondi", "comparaison affichée par Lean"),
    ]
    print()
    print("7. LE BILAN DES SIX COMPARAISONS qui cèdent quand la chaîne s'allonge")
    print(f"    {'comparaison':<30}{'origine de son m²':<52}{'statut':<28}appui")
    for l in BILAN:
        print(f"    {l[0]:<30}{l[1]:<52}{l[2]:<28}{l[3]}")
    print("  Vraies contraintes : 4, dont 2 avec une réserve. Arrondis : 2, affichés par Lean. Indécise : 0.")
    print("  Un troisième arrondi (2·log(4·b₁) majoré par m) est établi par un énoncé ; il est dans un terme qui ne porte aucune des six comparaisons.")
    print("  Les trois comparaisons qui forment le bord de la fenêtre laissée à la chaîne (½ + 0,9·ε) sont inchangées : la fenêtre ne change pas.")
    J["bilan"] = {"vraies": 4, "avec_reserve": 2, "arrondis": 2, "indecises": 0, "troisieme_arrondi": True}

    print()
    print("Ce relevé est une lecture, pas une démonstration : il dit ce que Lean énonce et compare, pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
