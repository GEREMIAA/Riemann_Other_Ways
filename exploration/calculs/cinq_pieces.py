#!/usr/bin/env python3
"""cinq_pieces.py : cinq pièces de la preuve lues (le prix d'une paire de relèvements, les trois cas du défaut cristallin),
et sept énoncés de la méthode de Stepanov acceptés par Lean

Suite de deux_enonces.py (notations : en tête de chaine_tendue.py). Il lit :
  verification/les_cinq_pieces.md                          le rapport : la preuve d'un lemme, l'énoncé de sept autres, et un
                                                           fichier Lean de sept énoncés sur des polynômes modulo p ;
  verification/les_deux_enonces.md, le_second_arrondi.md   les relevés précédents, pour les lignes qu'on rapproche ;
  verification/lire_les_cinq_pieces_pour_claude_code.md    la marche à suivre, pour le texte proposé à Lean ;
  lean/Stepanov.lean, lean/Riemann.lean                    les deux fichiers Lean du dossier, tels que Lean les a acceptés.
Et il fait cinq choses :
  1. il vérifie que chaque ligne citée figure mot pour mot dans le rapport nommé, et recompte ;
  2. le prix d'une paire de relèvements : ce que Lean énonce du dernier tiers, et ce qui reste à lire ;
  3. les trois cas du défaut cristallin : ce que chaque énoncé borne, et ce que la longueur de la chaîne y remplace ;
  4. Stepanov : le fichier accepté est le fichier proposé, à une ligne près ; ce que les sept énoncés couvrent des sept pas ;
  5. le bilan.

usage : python cinq_pieces.py [--json sortie.json]
Il lit les rapports dans ../verification/ et les fichiers Lean dans ../lean/. La sortie publiée est cinq_pieces.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture."""
import sys, os, re, json, math, random
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct
import chaine_deux_cotes as cdc
import second_arrondi as sa
import deux_enonces as de                                             # les petits polynômes exacts, la lecture des blocs Lean

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",")
mil = lambda v: f"{v:,}".replace(",", " ")

# (rapport, sujet, ce que c'est, la ligne)
CITATIONS = [
    ("R", "paire", "l'appui lu : sa borne (énoncé affiché par Lean)", "    ‖ιₚ t‖ ≤ ↑D.N ^ (2 * ↑D.m * ↑D.f * D.b) ∧"),
    ("R", "paire", "la fin de sa preuve, lignes 103 à 106 : d'où vient la borne", "  103    simp; grw [norm_detCharAt_diagN_le, norm_detCharAt_diagN_le,"),
    ("R", "paire", "", "  104      IsUltrametricDist.norm_natCast_le_one, mul_inv_le_one_of_le₀] <;>"),
    ("R", "paire", "", "  105      (try gcongr) <;> simp [← rpow_mul_natCast, ← sq, m_eq_two_mul_varrho_add_two, prod_nonneg,"),
    ("R", "paire", "", "  106      norm_detCharAt_diagN_anti, D.n_mono _] <;> grind"),
    ("R", "paire", "le lemme employé deux fois : son nom, et les constantes que son énoncé cite", "- `Data.norm_detCharAt_diagN_le` — [Data.m, Data.n, Data.N]"),
    ("R", "paire", "le lemme sur la jauge de la chaîne : sa conclusion", "  GaugeLe (d D.m) (↑p ^ ∑ j ∈ Finset.range D.m, r j)"),
    ("R", "paire", "son hypothèse sur chaque relèvement", "      ∀ j < D.m, (t j) (Data.translateDatum x j) ∈ (Data.liftKernel ϑ.toTameChar j).raises (d j) (d (j + 1)) (↑p ^ r j))"),
    ("R", "paire", "son commentaire", "data. If each modified datum multiplies gauges by at most p^{r_j} from d_j to d_{j+1}, the"),
    ("R", "paire", "", "modified chain sends columns integral at d_0 to forms of gauge ≤ p^{∑r_j} at d_m. "),
    ("P", "paire", "où ses exposants r_j sont fournis (relevé précédent, ligne 120 de la preuve de la valuation)", "  120      (fun x _ _ h _ _ _ ↦ by simpa [Kernel.ω_ω] using name_lastColDatum_mem_raises _ _ x h ..) hφ.2 g"),
    ("R", "paire", "ce lemme-là : son nom, et les constantes que son énoncé cite", "- `Data.name_lastColDatum_mem_raises` — [Data.m, Data.n, Data.N]"),
    ("R", "paire", "la chaîne de 2·(ϱ + 1) relèvements est une somme de chaînes de ϱ + 1 paires", "  (Data.chainComb ϑ.toTameChar Ψ Data.translateDatum (2 * (D.ϱ + 1))) φ ="),
    ("R", "cas", "premier cas (ℓ ≤ Q) : ce que Lean énonce", "  Lift.Pairing.ScaledCupBounds h (10 ^ 4 * (X * (J + 1))) c c'"),
    ("R", "cas", "", "Under size inequalities `Lift.Pairing.ScaledCupBounds` holds with exponent 10⁴X(J + 1)."),
    ("P", "cas", "le J qu'on lui donne (relevé précédent, ligne 51)", "   51      have := (lt_pow_succ_log_self hp.out.one_lt (h ^ 3)).le"),
    ("R", "cas", "deuxième cas (h³ ≤ λ) : ce que Lean énonce", "  Lift.Pairing.ScaledCupBounds h (10 ^ 4 * (K * (Nat.log p (2 * b) + 1))) c c'"),
    ("R", "cas", "le lemme qui change cet exposant en longueur", "  (hk : ↑(Module.finrank (↥↑O) L.Carrier) * (2 * ↑k) ≤ y) (h : ∀ c ∈ crysCocycles L.ρ, ↑ℓ ^ k • c ∈ S) :"),
    ("R", "cas", "", "Let L be potentially crystalline, ℓ^k Z_f(L) ⊆ S for a submodule S, and 2k·rank L ≤ y. Then"),
    ("R", "cas", "la ligne 45 de la preuve, qui l'emploie avec un nombre x d'au plus m", "   45    have ex {x} (e : x ≤ m) := normLength_defect_le hL.isPotCrys (k := 10 ^ 4 * (K * x))"),
    ("R", "cas", "troisième cas : ce que Lean énonce (ici m est le nombre de sauts bas, pas la longueur de la chaîne)", "    ∀ (m : ℕ),"),
    ("R", "cas", "", "      (∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]), ∑ u ∈ Finset.Icc (-↑η) ↑η, jump L.ρ g u ≤ m) →"),
    ("R", "cas", "", "          ↑(11 * (↑k.f * (m * (a + 1) + Module.finrank O L.Carrier * (W + 1)))) * Module.length O (O ⧸ Ideal.span {↑p})"),
    ("R", "cas", "et le défaut y est nul si aucun saut n'est dans [−a, 0)", "  (((∀ (g : O →ₐ[ℤ_[p]] ℂ_[p]) (u : ℤ), u ∈ U g ∨ u ∈ U' g → u ∉ Finset.Ico (-↑a) 0) ∨"),
    ("R", "cas", "", "      crysCocycles L.ρ ≤ Lift.cupOrthogonal (InClass ⊤ ⊥ U) L) ∧"),
    ("R", "cas", "sa condition sur le nombre premier", "  (hs : ∀ (n : Lift.KummerChart.Letter), Lift.NoMultipleNear p (6 * (a + η + W)) ↑(b n)) (hL : InClass ⊤ ⊥ U' L)"),
    ("R", "cas", "les lignes 65 et 71 de la preuve, qui l'emploient avec a = 2·(λ + 1) et le nombre μ", "   65    obtain ⟨F, B⟩ := k.few_low_jumps ζ hj hu.1 (by omega) (a := 2 * (v + 1)) (by"),
    ("R", "cas", "", "   71      grw [B μ n.2, O.normLength_natCast_mul, ← hy, ← hf, (by omega : _ + 1 ≤ 6 * v),"),
    ("R", "cas", "le cas modéré (ℓ est l'un des nombres g) : ce que Lean énonce", "  a ∈ crysCocycles L.ρ → ↑p ^ (3 * (r ^ 2 * (N + 1) ^ 2) + 150 * (η + W + 1)) • a ∈ Lift.cupOrthogonal (InClass F K U) L"),
    ("R", "cas", "", "Tame types: exponent independent of the ramification index. "),
    ("S", "cas", "le r et le N qu'on lui donne (relevé « le second arrondi », ligne 18 de l'énoncé)", "   18    (∃ n, ℓ = D.g n ∧ ∀ s, IsWeilPair (toGp s) 0 → Lift.IsTameType ℓ D.r ((D.r + D.t) * D.r) (K s)) ∨"),
    ("S", "cas", "et le besoin que Lean affichait", "  F  = (92 car.) 2 * (3 * (↑D.r ^ 2 * ((↑D.r + ↑D.t) * ↑D.r + 1) ^ 2) + 150 * (↑D.h₂ ^ 2 + 1 + 4 * ↑D.t + 1))"),
    ("R", "lean", "la seule erreur du premier essai", "<volume>/appoint/pieces/Stepanov.lean:11:66: error: Application type mismatch: The argument"),
    ("R", "lean", "la seule ligne changée", ">   ⟨ZMod.pow_div_two_eq_neg_one_or_one p ha, (ZMod.euler_criterion p ha).symm⟩"),
    ("R", "lean", "la réponse de Lean au second essai", "BorneDeStepanov : Prop"),
    ("R", "lean", "", "'Dossier.gain_de_stepanov' depends on axioms: [propext, Classical.choice, Quot.sound]"),
]
ZERO = {"Data.chain₂_pairTranslates_eq_smul_chain": 41, "Data.IsGoodDatum.gaugeLe_chain": 8,
        "Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick": 27,
        "Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes": 23, "Lift.KummerChart.few_low_jumps": 57}
NOMS = {"Data.chain₂_pairTranslates_eq_smul_chain": "Data.chain₂_pairTranslates_eq_smul_chain",
        "gaugeLe_chain": "Data.IsGoodDatum.gaugeLe_chain", "chain_at_N": "Data.IsGoodDatum.chain_at_N",
        "P.scaledCupBounds_sparse_thick": "Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick",
        "P.scaledCupBounds_two_sizes": "Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes",
        "k.few_low_jumps": "Lift.KummerChart.few_low_jumps", "normLength_defect_le": "normLength_defect_le",
        "tame_types_exponent": "Lift.tame_types_exponent"}
BRIQUES = [  # (nom, pas, ce que l'énoncé dit)
    ("pas_un", "1", "le critère d'Euler : pour a non nul, a^((p−1)/2) vaut 1 ou −1, et 1 exactement pour les carrés"),
    ("pas_trois_puissances", "3", "modulo p, la dérivée de x^(p·j) est nulle"),
    ("pas_trois_regle", "3", "avec g = f^((p−1)/2) : 2·f·g′ = −f′·g"),
    ("pas_quatre_fermat", "4", "le petit théorème de Fermat : x^p = x"),
    ("pas_quatre_multiplicite", "4", "si F et ses dérivées d'ordre plus petit que ℓ s'annulent en a, avec ℓ ≤ p : a est racine d'ordre ℓ au moins"),
    ("pas_sept_compte", "7", "ℓ fois le nombre de racines d'ordre ℓ au moins ne dépasse pas le degré"),
    ("gain_de_stepanov", "4 et 7", "les deux précédents réunis : le « gain » de la méthode"),
]


def poly(texte, subst):
    """lit une expression faite de +, *, ^ (exposant entier), parenthèses, entiers et noms ; ↑ est ignoré"""
    texte = texte.replace("↑", "")
    T = re.findall(r"\d+|[A-Za-z_.₀-₉]+|[()+*^]", texte)
    assert "".join(T) == texte.replace(" ", ""), texte
    pos = [0]

    def atome():
        t = T[pos[0]]; pos[0] += 1
        if t == "(":
            v = somme(); assert T[pos[0]] == ")"; pos[0] += 1
        else:
            v = de.Poly({(): int(t)}) if t.isdigit() else subst[t]
        if pos[0] < len(T) and T[pos[0]] == "^":
            n = int(T[pos[0] + 1]); pos[0] += 2; w = de.Poly({(): 1})
            for _ in range(n):
                w = w * v
            v = w
        return v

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


def liste_entre(R, debut):
    """la liste de noms, un par ligne, du premier bloc ``` qui suit le repère"""
    i = R.index(debut); i = R.index("```\n", i) + 4
    return R[i:R.index("\n```", i)].split("\n")


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = None
    if "--json" in arg:
        i = arg.index("--json"); sortie = arg[i + 1]; del arg[i:i + 2]
    V = os.path.join(ICI, "..", "verification"); L = os.path.join(ICI, "..", "lean")
    lis = lambda d, n: open(os.path.join(d, n), encoding="utf-8").read()
    RAP = {"R": lis(V, "les_cinq_pieces.md"), "P": lis(V, "les_deux_enonces.md"), "S": lis(V, "le_second_arrondi.md")}
    R = RAP["R"]; MARCHE = lis(V, "lire_les_cinq_pieces_pour_claude_code.md")
    J = {}
    print("Cinq pièces de la preuve, et sept énoncés de Stepanov acceptés par Lean")
    print("Source : verification/les_cinq_pieces.md, deux relevés précédents, et les fichiers du dossier lean/.")

    # ---------------------------------------------------------------- 1. citations et comptes
    manquantes = [c for c in CITATIONS if c[3] not in RAP[c[0]]]
    assert not manquantes, manquantes
    comptes = {m.group(1): (int(m.group(2)), int(m.group(3)), int(m.group(4)))
               for m in re.finditer(r"^`#comparaisons (\S+)` : \*\*(\d+) applications, (\d+) retenues?\*\* ; déclarations parcourues : (\d+)\.$", R, re.M)}
    assert comptes == {n: (0, 0, d) for n, d in ZERO.items()}, comptes
    for donne, trouve in NOMS.items():
        assert re.search(r"^- nom donné `" + re.escape(donne) + r"[^/]*/ nom trouvé `" + re.escape(trouve) + r"`$", R, re.M), donne
    assert "`#appuis Data.chain₂_pairTranslates_eq_smul_chain` : appuis directs écrits à la main 127 ; gardés 20 ; déclarations parcourues 41." in R
    assert "`#appuis Data.gaugeLe_Bmu_at_N`, relancé ici : appuis directs écrits à la main 170 ; gardés 25 ; déclarations parcourues 57." in R
    l127 = liste_entre(R, "Les 127 appuis directs écrits à la main, tous (ordre de Lean) :")
    l170 = liste_entre(R, "voici aussi les 170 appuis directs, tous :")
    g20 = re.findall(r"^- `(\S+)` — \[", R[R.index("Les 20 gardés (20 recopiés)"):R.index("Fiches (sans la source) des 10 premiers gardés :")], re.M)
    g25 = re.findall(r"^- `(\S+)` — \[", R[R.index("### 1.6 Les 25 appuis gardés"):R.index("Pour réparer la liste tronquée")], re.M)
    assert (len(l127), len(set(l127)), len(l170), len(set(l170)), len(g20), len(g25)) == (127, 127, 170, 170, 20, 25)
    assert set(g20) <= set(l127) and set(g25) <= set(l170) and l170[0] == "AlgForm"
    for n in ("Data.norm_detCharAt_diagN_le",):
        assert n in l127 and n in g20 and n not in l170
    for n in ("Data.name_lastColDatum_mem_raises", "Data.IsGoodDatum.gaugeLe_chain", "Data.IsGoodDatum.chain_at_N", "Data.chain₂_pairTranslates_eq_smul_chain"):
        assert n in l170 and n in g25
    axiomes = re.findall(r"^'(\S+)' depends on axioms: \[propext, Classical\.choice, Quot\.sound\]$", R, re.M)
    cinq = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
    sept = ["Dossier." + b[0] for b in BRIQUES]
    assert axiomes == cinq + sept[1:] + sept + cinq, axiomes             # au premier essai, pas_un portait sorryAx : il n'est pas compté
    assert R.count("sorryAx") == 4 and "'Dossier.pas_un' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]" in R
    assert R.count("commit: 72fead102f663d5c7a407964a13dc0cf9d977207") == 2 and R.count("mathlib: 56a005855ea17e0b0958f73ec801ae140b0a1679") == 2
    print()
    print(f"1. CONTRÔLE : les {len(CITATIONS)} lignes citées ci-dessous figurent mot pour mot dans le rapport nommé.")
    print("  Les huit noms donnés ont chacun un seul candidat ; six vivent sous un nom plus long.")
    print("  Comparaisons de tailles (les quatre règles de la preuve) : aucune dans les cinq déclarations lues")
    print("      (" + ", ".join(f"{d} déclarations parcourues" if i == 0 else str(d) for i, d in enumerate(ZERO.values())) + ").")
    print("  Les listes d'appuis sont cette fois entières : 127 noms pour l'appui lu, dont 20 gardés ; 170 pour le lemme de la valuation, dont 25 gardés.")
    print("  État du dossier vérifié, au début et à la fin : même commit, statut vide, cinq théorèmes, mêmes trois axiomes.")
    J["citations"] = len(CITATIONS)
    montre = lambda sujet: [print(f"    {q + ' :' if q else ''}\n        {l.strip()}" if q else f"        {l.strip()}") for _, s, q, l in CITATIONS if s == sujet]

    # ---------------------------------------------------------------- 2. le prix d'une paire de relèvements
    print()
    print("2. LE PRIX D'UNE PAIRE DE RELÈVEMENTS (les pertes permises au niveau N)")
    montre("paire")
    src = de.bloc_lean(R, "Source (énoncé et preuve, 29 lignes) :")
    lignes = {int(l[:5]): l[7:] for l in src.split("\n")}
    assert sorted(lignes) == list(range(78, 107))
    ou_norme = [n for n, l in lignes.items() if "norm_detCharAt_diagN_le" in l]
    assert ou_norme == [103] and lignes[103].count("norm_detCharAt_diagN_le") == 2
    assert not any(re.search(r"hasLogBound", l) for l in lignes.values())
    for rho in range(0, 2000):
        m = 2 * rho + 2
        assert 2 * m == 4 * (rho + 1) and 3 * m == 2 * m + sum(1 for j in range(m))   # 2·m·f·b = (ϱ+1) paires à 4·f·b ; le reste = m termes à f·b
    print("  lecture :")
    print("    Le dernier tiers. Lean énonce : si chaque relèvement multiplie la jauge par au plus p^(r_j), la chaîne de m relèvements")
    print("    la multiplie par au plus p^(somme des r_j pour j de 0 à m − 1). L'exposant est une somme de m termes : un par relèvement.")
    print("    Pour retrouver le tiers manquant (m·f·b), il suffit que chaque r_j vaille au plus f·b : c'est un autre lemme qui les fournit")
    print("    (name_lastColDatum_mem_raises), et son énoncé n'est pas recopié.")
    print("    Les deux premiers tiers. La borne N^(2·m·f·b) vient, à la ligne 103, de deux emplois d'un même lemme sur la norme d'un")
    print("    caractère au point diag(1, …, 1, N) (norm_detCharAt_diagN_le), puis d'un carré et d'une puissance (ligne 105).")
    print("    L'énoncé de ce lemme n'est pas recopié : on ne peut pas dire ce que vaut chacun des deux facteurs.")
    print("    Dans les deux preuves lues, aucune des quatre règles de comparaison n'est appliquée : rien n'y est arrondi par elles.")
    print("    Ce qui est donc établi : le m de N^(3·m·f·b) compte des relèvements. Pour un tiers, par une somme de m termes ; pour")
    print("    deux tiers, par un facteur dont le commentaire écrit la borne N^(4·f·b·(ϱ + 1)), soit 4·f·b par paire.")
    print("    Ce qui reste : le prix d'un seul relèvement, dans deux énoncés dont on n'a que le nom.")
    J["paire"] = {"emplois_ligne_103": 2, "reste": ["Data.norm_detCharAt_diagN_le", "Data.name_lastColDatum_mem_raises"]}

    # ---------------------------------------------------------------- 3. les trois cas du défaut cristallin
    print()
    print("3. LES TROIS CAS DU DÉFAUT CRISTALLIN (les budgets de ligne)")
    montre("cas")
    # 3a. le nombre x de la ligne 45, dans les deux premiers cas
    gabarit = "10 ^ 4 * (K * x)"
    assert gabarit.replace("x", "(Nat.log p (2 * b) + 1)") == "10 ^ 4 * (K * (Nat.log p (2 * b) + 1))"
    assert gabarit.replace("K", "X").replace("x", "(J + 1)") == "10 ^ 4 * (X * (J + 1))"
    assert "μ" not in de.bloc_lean(R, "**Nom donné : `P.scaledCupBounds_sparse_thick`") and "μ" not in de.bloc_lean(R, "**Nom donné : `P.scaledCupBounds_two_sizes`")
    for nom in ("P.scaledCupBounds_sparse_thick", "P.scaledCupBounds_two_sizes"):
        enonce = de.bloc_lean(R, f"**Nom donné : `{nom}`")
        assert "jump" not in enonce and "finrank" not in enonce            # ni nombre de sauts, ni rang : « rank-free »
    e3 = de.bloc_lean(R, "`#check Lift.KummerChart.few_low_jumps`, sans coupe (19 lignes) :")
    assert len(e3.split("\n")) == 19 and e3.count("jump L.ρ g u ≤ m") == 1 and "(a := 2 * (v + 1))" in R
    # 3b. ce que m remplace : ⌊log_ℓ(2b)⌋ + 1 et ⌊log_ℓ(h³)⌋ + 1, contre la longueur de la chaîne
    random.seed(20261220); pire = 0
    for _ in range(20000):
        b = random.randint(1, 10 ** random.randint(1, 40)); l = random.choice([2, 2, 3, 5, 7, 11, 101, 10007])
        e = 0
        while l ** (e + 1) <= 2 * b:
            e += 1
        assert e + 1 <= math.floor(2 * math.log(4 * b)) + 1                 # le nombre du deuxième cas tient sous ⌊2·log(4b)⌋ + 1
        pire = max(pire, (e + 1) / (math.floor(2 * math.log(4 * b)) + 1))
    # 3c. le cas modéré : l'énoncé donne l'exposant ; le lemme de longueur le double ; c'est le besoin que Lean affichait
    v = {n: de.Poly({((n, 1),): 1}) for n in ("r", "t", "h")}
    N_ = (v["r"] + v["t"]) * v["r"]
    enonce = poly("2 * (3 * (r ^ 2 * (N + 1) ^ 2) + 150 * (E + 1))", {"r": v["r"], "N": N_, "E": v["h"] * v["h"] + de.Poly({(): 1}) + de.Poly({(): 4}) * v["t"]})
    affiche = poly("2 * (3 * (↑D.r ^ 2 * ((↑D.r + ↑D.t) * ↑D.r + 1) ^ 2) + 150 * (↑D.h₂ ^ 2 + 1 + 4 * ↑D.t + 1))", {"D.r": v["r"], "D.t": v["t"], "D.h₂": v["h"]})
    assert enonce == affiche
    print("  lecture :")
    print("    3a. Dans les deux premiers cas, Lean énonce une borne qui ne contient ni le nombre de sauts bas, ni le rang : un exposant")
    print("        10⁴·X·(J + 1), puis 10⁴·K·(log_ℓ(2b) + 1), où log_ℓ est le logarithme entier en base ℓ. La ligne 45 de la preuve du")
    print("        défaut cristallin les reçoit sous la forme 10⁴·K·x, avec x ≤ m : en remplaçant x par (log_ℓ(2b) + 1), ou K par X et")
    print("        x par (J + 1), on retrouve mot pour mot les deux exposants. Le relevé précédent lisait que x valait « un logarithme en")
    print("        base ℓ, plus un » : c'est maintenant écrit en toutes lettres dans un énoncé. Dans le premier cas, J est le logarithme")
    print("        entier de h³ en base ℓ (ligne 51).")
    print("    3b. Ce que la longueur de la chaîne remplace, c'est donc le nombre de puissances de ℓ jusqu'à 2b (ou h³), plus un.")
    print(f"        Sur 20 000 tirages, ce nombre ne dépasse jamais ⌊2·log(4b)⌋ + 1 (il en vaut au plus {fr(pire, 2)} fois autant) : c'est le troisième")
    print("        arrondi, établi au relevé précédent par l'énoncé du lemme, et confirmé ici par ceux des deux cas.")
    print("    3c. Dans le troisième cas, la borne est 11·f·(m·(a + 1) + rang·(W + 1)), où m est le nombre de sauts bas (la preuve lui")
    print("        donne μ) et a = 2·(λ + 1) : c'est le terme du compte, μ·λ à une constante près. Et le défaut y est nul si aucun saut")
    print("        n'est dans [−a, 0). Les trois énoncés confirment donc la lecture du relevé précédent : le nombre de sauts bas ne")
    print("        coûte que dans le troisième cas, pour les nombres premiers ℓ plus grands que Q dont λ est plus petit que h³.")
    print("    3d. Le cas modéré. L'énoncé donne un exposant 3·κ + 150·(η + W + 1), avec κ = r²·(N + 1)², « indépendant de l'indice de")
    print("        ramification ». Doublé par le lemme de longueur, avec r, N = (r + t)·r et η + W = h₂² + 4·t + 1, c'est terme à terme")
    print("        le besoin que Lean affichait au relevé « le second arrondi » (égalité de polynômes, vérifiée ici). Il ne contient")
    print("        ni b ni m : le relevé précédent le disait d'après les exposants, l'énoncé le dit directement.")
    print("    Ce que cela n'établit PAS : que la somme des pertes locales sur tous les nombres premiers pourrait être plus petite.")
    print("    Lean vérifie la preuve telle qu'elle est écrite, avec une perte locale définie de la même façon pour tous les ℓ.")
    J["cas"] = {"sans_sauts": 2, "avec_sauts": 1, "pire": pire}

    # ---------------------------------------------------------------- 4. Stepanov
    print()
    print("4. SEPT ÉNONCÉS DE STEPANOV, ACCEPTÉS PAR LEAN")
    montre("lean")
    propose = de.bloc_lean(MARCHE, "## Étape 3 : six briques de Stepanov, et l'énoncé du but")
    accepte = de.bloc_lean(R, "Texte final du fichier :")
    a, b = propose.split("\n"), accepte.split("\n")
    diff = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    assert len(a) == len(b) == 109 and diff == [11]
    assert a[10].replace("euler_criterion ha", "euler_criterion p ha") == b[10]
    assert accepte + "\n" == lis(L, "Stepanov.lean")
    assert de.bloc_lean(RAP["P"], "Texte final du fichier, identique au texte proposé") + "\n" == lis(L, "Riemann.lean")
    assert "sorry" not in accepte and "axiom " not in accepte.replace("#print axioms", "") and "native_decide" not in accepte
    assert re.findall(r"^theorem (\S+)", accepte, re.M) == [x[0] for x in BRIQUES] and re.findall(r"^def (\S+)", accepte, re.M) == ["BorneDeStepanov"]
    verdicts = dict(re.findall(r"^\| `(\S+)` \| ([^|]+) \|", R[R.index("| énoncé | verdict | ce qui a changé |"):], re.M))
    assert {k: v.strip() for k, v in verdicts.items()} == {**{x[0]: "accepté" for x in BRIQUES}, "pas_un": "accepté, preuve changée", "BorneDeStepanov": "phrase bien formée"}
    assert "étape 3 : deux essais de 6 et 5 s, environ cinq minutes avec la recherche dans Mathlib, sous le plafond de trente minutes ;" in R
    assert "`import Mathlib` a marché tel quel" in R and "Ni erreur ni avertissement." in R
    print("  lecture :")
    print(f"    Le fichier accepté a {len(b)} lignes. Il ne diffère du fichier proposé que par la ligne 11 : un argument p de plus, dans la")
    print("    preuve du premier énoncé. Les six autres énoncés, et la phrase du théorème, sont passés au premier essai. Deux essais,")
    print("    de 6 et 5 secondes. Chaque énoncé ne dépend que des trois axiomes ordinaires. Le fichier publié dans lean/ est ce texte.")
    print("    Ce que les sept énoncés couvrent des sept pas de la démonstration du dossier :")
    for nom, pas, dit in BRIQUES:
        print(f"        pas {pas:<7} {nom:<26}{dit}")
    print("    Ce qu'ils ne couvrent pas : le polynôme auxiliaire (pas 2), la règle de dérivation appliquée ℓ fois (pas 3), le compte")
    print("    des équations et l'existence d'une solution (pas 5), le fait que F n'est pas nul (pas 6), le degré de F et l'arithmétique")
    print("    finale (pas 7), et le décompte des points (pas 1). La phrase du théorème est acceptée comme phrase ; elle n'est pas démontrée.")
    J["lean"] = {"lignes": len(b), "ligne_changee": diff[0], "enonces": len(BRIQUES), "sans_retouche": 6, "essais": 2}

    # ---------------------------------------------------------------- 5. le bilan
    print()
    print("5. LE BILAN")
    print("  Les six comparaisons : quatre vraies contraintes, dont deux avec une réserve, et deux arrondis. Le compte ne change pas.")
    print("  Les deux réserves sont plus étroites :")
    print("    pertes permises au niveau N : le compte des relèvements est énoncé par Lean pour le dernier tiers ; il reste le prix d'un")
    print("        relèvement, dans deux énoncés non recopiés ;")
    print("    budgets de ligne : les trois énoncés confirment que le nombre de sauts bas ne coûte que dans un cas sur trois ; ce que")
    print("        cela changerait à la somme des pertes n'est pas vérifié par Lean.")
    print("  Et le dossier a ses premiers énoncés à lui démontrés dans Lean : sept briques faciles d'un théorème connu, sur des courbes.")
    J["bilan"] = {"vraies": 4, "avec_reserve": 2, "arrondis": 2}
    print()
    print("Ce relevé est une lecture, pas une démonstration. Rien ici ne touche à ζ.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
