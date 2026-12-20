#!/usr/bin/env python3
"""second_arrondi.py : le second arrondi tel que Lean l'affiche, et ce qui reste à voir des autres comparaisons

Suite de trois_pieces.py (notations : en tête de chaine_tendue.py). Il lit :
  verification/le_second_arrondi.md          les comparaisons de tailles que Lean fait dans six lemmes, des énoncés,
                                             des citeurs, et une taille soumise à Lean ;
  verification/les_trois_pieces.md           le relevé précédent ;
  verification/longueur_de_la_chaine.md      l'essai « borne haute » (pour les comparaisons elles-mêmes).
Chaque comparaison est une application d'une des quatre règles de la preuve : F ≤ G (ou F < G) dès que l < l', où l est
l'exposant que Lean connaît pour F (par excès) et l' celui qu'il connaît pour G (par défaut). Le programme relit l et l'.
Et il fait six choses :
  1. il vérifie que chaque ligne citée dans notre lecture figure mot pour mot dans le rapport, et il recompte les comparaisons ;
  2. le lemme sur les jets : il relit la comparaison que Lean fait avec f·m·b/k, cherche le plus petit θ pour lequel elle
     tiendrait encore si m valait x^θ, et recalcule la comparaison qui s'en sert, sans l'arrondi, avec les exposants de Lean ;
  3. il relit la taille que Lean a acceptée, et l'énoncé qui borne l'autre facteur ;
  4. le lemme de l'opérateur de Fourier : il mesure la marge de sa seule comparaison, ce qui corrige le relevé précédent ;
  5. le chemin des budgets de ligne : les citeurs, et les sept comparaisons du lemme où m figure ;
  6. il dresse le bilan des six comparaisons.

usage : python second_arrondi.py [le_second_arrondi.md les_trois_pieces.md longueur_de_la_chaine.md] [--json sortie.json]
Sans argument, il lit les trois rapports dans ../verification/. La sortie publiée est second_arrondi.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture. Il ne dit pas pourquoi le ½ est le bon exposant."""
import sys, os, re, json, math
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct                                          # la lecture des expressions, les points d'essai
import chaine_deux_cotes as cdc                                     # l'écriture de l'exposant de m dans les exposants de Lean
import trois_pieces as tp                                           # la comparaison sans son arrondi, la mesure de la définition

fr = lambda v, n=3: "aucun" if v is None else f"{float(v):.{n}f}".replace(".", ",")
STRICTES = {"Data.le_of_hasLogBound": "≤", "Data.lt_of_hasLogBound": "<", "Data.nat_le_of_hasLogBound": "≤", "Data.nat_lt_of_hasLogBound": "<"}
N0 = 18480                                                           # le plus petit N₀ permis : un multiple de 18 480

CITATIONS = [
    ("jets", "ce que Lean compare, ligne 48 : le grand côté", "  G  = (24 car.) ↑D.f * ↑D.m / ↑D.k * D.b"),
    ("jets", "le petit côté, première ligne", "    (↑D.gProd ^ (2 * (D.f * 12)) *"),
    ("jets", "le petit côté, deuxième ligne", "      (((↑⌈2 * D.b⌉₊ + ↑⌈60 * D.b / ↑D.k⌉₊) ^ ⌈60 * D.b / ↑D.k⌉₊) ^ 2) ^ Fintype.card D.Φ) +"),
    ("jets", "le petit côté, troisième ligne", "  12 * (P.c * (↑P.N₀ * ↑(towerDeg D.s)) ^ 2)"),
    ("jets", "la ligne de la preuve", "   48      simpa using D.le_of_hasLogBound, fun 𝔪 hS p o _ ↦ ?_⟩"),
    ("jets", "le lemme de Mathlib", "Nat.ascFactorial_le_pow_add (n k : ℕ) : (n + 1).ascFactorial k ≤ (n + k) ^ k"),
    ("autre facteur", "l'énoncé qui le borne", "‖σ ((Parameters.intVacuum V) (finVec x))‖ ≤ Real.exp (↑⋯.choose * ↑(P.N₁ s) ^ 2) ^ Fintype.card n"),
    ("autre facteur", "sa définition", "noncomputable def Parameters.intVacuum := P.vacuumScale s ^ card n • V.vacElem"),
    ("taille", "l'énoncé accepté par Lean", "    D.depthLossInt n ≤ (n + ⌈60 * D.b / (D.k : ℝ)⌉₊) ^ (2 * ⌈60 * D.b / (D.k : ℝ)⌉₊) := by"),
    ("taille", "ses axiomes", "'Taille.taille_depthLossInt' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("Fourier", "ce que Lean compare : le petit côté", "  F  = (21 car.) ↑D.a * (↑D.ϱ + 1 + 1)"),
    ("Fourier", "le grand côté", "  G  = (21 car.) ↑D.k * 4 * ↑D.m * D.b"),
    ("Fourier", "le poids d'une place vaut au plus a", "  ∑ h ∈ Finset.range (Fintype.card (D.X 0)), h * D.κ τ h ≤ D.a"),
    ("Fourier", "la somme des poids des lignes", "  ∑ a, tableauWeight i τ a = ∑ h ∈ Finset.range (rankAt n τ), h * κ τ h"),
    ("budgets de ligne", "le troisième maillon cite le deuxième", "   88    filter_upwards [Eventually.all (block_defect_le_at_place hT.2 <| he ·)] with O h T _ u M hπ Z Y H"),
    ("budgets de ligne", "le deuxième maillon : le nombre de sauts bas passé au lemme suivant", "   57    refine crystalline_defect_le (Γ := ⟨Γ⟩) _ D.m D.h₂ (finrank O (L c) * D.m / (D.k * x))"),
    ("budgets de ligne", "le deuxième maillon : un logarithme comparé à m", "  F  = (24 car.) 2 * Real.log (4 * ↑D.b₁)"),
    ("budgets de ligne", "le deuxième maillon : la perte locale, en m/k", "  G  = (43 car.) 10 ^ 6 * (↑D.m / ↑D.k * (↑D.b₁ * 1)) / ↑D.t"),
]
ATTENDU = {"Data.depth_indicator_jet": (3, 1, 133), "Data.exists_indexDvd_fourierOp_pow": (1, 1, 63), "block_defect_le_at_place": (14, 7, 114),
           "sum_blockLoss_le": (0, 0, 34), "ribet_columns": (3, 0, 83), "denominatorLe_rowBudget": (2, 0, 94)}


def applications(R):
    """les comparaisons recopiées dans le rapport, dans l'ordre : règle, déclaration, indicateurs, F, G, l, l'"""
    out = []
    for b in re.split(r"^@@APP ", R, flags=re.M)[1:]:
        tete, reste = b.split("\n```")[0].split("\n", 1)
        t = tete.split("\t")
        d = {"regle": t[0], "decl": t[1][len("dans "):], "retenue": t[2].endswith("oui"), "inst_m": t[3].endswith("oui"),
             "cite_m": t[4].endswith("oui"), "cite_rho": t[5].endswith("oui")}
        ch = re.split(r"^  (F |G |l |l') = \((\d+) car\.(?:, coupé à \d+)?\) ", reste, flags=re.M)
        for k in range(1, len(ch), 3):
            d[ch[k].strip()] = ch[k + 2].rstrip()
            assert len(d[ch[k].strip()]) == int(ch[k + 1]), (d["decl"], ch[k])        # recopié sans coupe ni retouche
        out.append(d)
    return out


def exposant(texte):
    """un exposant affiché par Lean, où l'exposant de m (X/2 + 2 par excès, X/2 par défaut) est récrit dans l'écriture de
    chaine_deux_cotes.py, pour qu'on puisse le déplacer. L'exposant de ϱ, qui finit par « else -4 », n'est pas touché."""
    for u in ("true", "false"):
        texte = re.sub(r"D\.logX / 2 \+ if " + u + r" = true then 2 else 0(?=\)|$)", "(if " + u + " = true then D.logX / 2 + 2 else 2 * D.logX / 5)", texte)
    return cdc.exposant(texte)


def tient(a, pt, reg):
    """la règle s'applique-t-elle au point pt ? (les quatre règles demandent l < l')"""
    return ct.val(exposant(a["l"]), pt, reg)[0] < ct.val(exposant(a["l'"]), pt, reg)[0]


def seuil(a, pt, plafond=Fr(100)):
    """(« ≥ », θ) si la comparaison ne tient qu'à partir de θ ; (« ≤ », θ) si elle ne tient que jusqu'à θ ; None si elle
    tient de θ = 0 à θ = plafond, quand m = x^θ"""
    en0, enp = tient(a, pt, ct.deplace(Fr(0))), tient(a, pt, ct.deplace(plafond))
    if en0 and enp:
        return None
    assert en0 != enp
    lo, hi = Fr(0), plafond
    for _ in range(60):
        mi = (lo + hi) / 2
        if tient(a, pt, ct.deplace(mi)) == en0:
            lo = mi
        else:
            hi = mi
    return ("≤", lo) if en0 else ("≥", hi)


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = None
    if "--json" in arg:
        i = arg.index("--json"); sortie = arg[i + 1]; del arg[i:i + 2]
    V = os.path.join(ICI, "..", "verification")
    chemins = arg if arg else [os.path.join(V, n) for n in ("le_second_arrondi.md", "les_trois_pieces.md", "longueur_de_la_chaine.md")]
    R, R3, R1 = (open(c, encoding="utf-8").read() for c in chemins)
    J = {}
    ct.NOMS["P.N₀"] = "N0"; ct.NOMS["P.d"] = "d0"
    ct.M_SI = cdc.M_SI_BAS
    TOUS = ct.PTS + [ct.LOINTAIN]
    for pt in TOUS:
        pt["N0"] = Fr(N0); pt["d0"] = Fr(9239)
    print("Le second arrondi tel que Lean l'affiche, et ce qui reste à voir des autres comparaisons")
    print("Source : verification/le_second_arrondi.md, et deux rapports précédents. Notations : en tête de chaine_tendue.py.")

    # ---------------------------------------------------------------- 1. citations et comptes
    manquantes = [c for c in CITATIONS if c[2] not in R]
    assert not manquantes, manquantes
    A = applications(R)
    comptes = {m.group(1): (int(m.group(2)), int(m.group(3)), int(m.group(4)))
               for m in re.finditer(r"^`#comparaisons (\S+)` : \*\*(\d+) applications, (\d+) retenues\*\* ; déclarations parcourues : (\d+)\.$", R, re.M)}
    assert comptes == ATTENDU, comptes
    par = {n: [a for a in A if a["decl"] == n] for n in ATTENDU}
    assert [len(par[n]) for n in ATTENDU] == [3, 1, 7, 0, 3, 2] and sum(a["retenue"] for a in A) == 9
    assert all(a["retenue"] == (a["inst_m"] or a["cite_m"] or a["cite_rho"]) for a in A) and all(a["regle"] in STRICTES for a in A)
    assert all(tient(a, pt, ct.ORIGINE) for a in A for pt in TOUS), "une comparaison acceptée par Lean ne passe pas ici"
    print()
    print(f"1. CONTRÔLE : les {len(CITATIONS)} lignes citées ci-dessous figurent mot pour mot dans le rapport.")
    print(f"  Comparaisons de tailles dans six lemmes : {sum(c[0] for c in ATTENDU.values())} ; où m ou ϱ figure : {sum(c[1] for c in ATTENDU.values())} ; recopiées : {len(A)}.")
    print(f"  Les {len(A)} recopiées, relues ici : l < l' aux {len(TOUS)} points, comme dans Lean.")
    J["citations"] = len(CITATIONS); J["comparaisons"] = {n: {"total": c[0], "retenues": c[1]} for n, c in ATTENDU.items()}
    cite = lambda sujet: [(q, l) for s, q, l in CITATIONS if s == sujet]
    montre = lambda sujet: [print(f"    {q} :\n        {l.strip()}") for q, l in cite(sujet)]

    # ---------------------------------------------------------------- 2. le lemme sur les jets
    jets = [a for a in par["Data.depth_indicator_jet"] if a["retenue"]]
    assert len(jets) == 1 and jets[0]["G"] == "↑D.f * ↑D.m / ↑D.k * D.b" and "D.m" not in jets[0]["F"] and jets[0]["regle"] == "Data.le_of_hasLogBound"
    j = jets[0]
    el, el2 = exposant(j["l"]), exposant(j["l'"])
    f2 = ct.val(el2, ct.FAVORABLE, ct.ORIGINE)[1]
    assert f2.get("M↓") == 1 and "M↑" not in ct.val(el, ct.FAVORABLE, ct.ORIGINE)[1]
    s_jets = [seuil(j, pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    assert all(s[0] == "≥" for s in s_jets)
    # ce que m remplace, d'après les exposants de Lean : l − (l' − exposant de m)
    remplace = lambda pt: ct.val(el, pt, ct.ORIGINE)[0] - (ct.val(el2, pt, ct.ORIGINE)[0] - ct.ORIGINE["bas"](pt))
    en_L = [remplace(pt) / pt["L"] for pt in ct.PTS]
    ecart = min((ct.ORIGINE["bas"](pt) - remplace(pt)) / pt["X"] for pt in TOUS)
    for pt in TOUS:                                                   # N₀ plus grand d'un million : rien ne change à la précision affichée
        assert abs(ct.val(el, dict(pt, N0=Fr(N0 * 10 ** 6)), ct.ORIGINE)[0] - ct.val(el, pt, ct.ORIGINE)[0]) == 0
    print()
    print("2. LE LEMME SUR LES JETS (Data.depth_indicator_jet) : la comparaison de la ligne 48, telle que Lean l'affiche")
    montre("jets")
    print("  lecture : le petit côté est le logarithme de g^(24f) fois ((⌈2b⌉ + c)^c)², ce dernier élevé à la puissance du nombre de places,")
    print("  avec c = ⌈60·b/k⌉, plus un terme qui ne dépend ni de b ni de m. Son terme principal vaut 2·c·f·log(2b + c), soit 120·f·(b/k)·log(2b)")
    print("  à peu près. Le grand côté est f·m·b/k. Lean compare donc bien 120·log(2b), à peu près, à m.")
    assert max(en_L) - min(en_L) < Fr(1, 10 ** 6)
    print(f"  En exposants, d'après Lean lui-même : ce que m remplace a pour exposant {fr(max(en_L), 2)}·L environ (une puissance de log b, à une constante près) ;")
    print(f"  m a pour exposant X/2. L'écart vaut au moins {fr(ecart, 2)}·X : m dépasse ce qu'il remplace d'un facteur x^{fr(ecart, 2)} au moins.")
    print(f"  Si m valait x^θ, cette comparaison tiendrait dès θ = {fr(s_jets[0][1])} à l'échelle favorable, et plus tôt encore ailleurs.")
    assert s_jets[1][1] < s_jets[0][1]
    # la comparaison qui s'en sert, sans l'arrondi, avec l'exposant que Lean donne au petit côté
    ct.M_SI = (ct.lire("0 < 3 * D.logX / 5 + 2")[3], ct.lire("0 < D.logX / 2")[3])           # l'écriture du premier essai
    blocs1 = {(b["fichier"], b["ligne"]): b for b in ct.blocs(R1)}
    vraies = [r for r in ct.analyse(R1) if r["classe"] == "vraie contrainte"]
    hecke = [r for r in vraies if r["decl"].split(".")[-1] == "heightLe_inv_ratio"]
    assert len(vraies) == 5 and len(hecke) == 1
    p = ct.lire(blocs1[(hecke[0]["fichier"], hecke[0]["ligne"])]["buts"][0])
    avec = [ct.critique(p, pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    # dans cette comparaison, le terme en m a pour exposant (exposant de f par excès) + (exposant de m) − (exposant de k par défaut) + B ;
    # si le lemme annonçait son propre petit côté, ce terme aurait pour exposant l : l'exposant de m y devient l − base
    base = lambda q: 11 * q["X"] + q["L"] / 5 + q["c"] - (5 * q["X"] - 2) + q["B"]
    assert ct.val(p[2], ct.FAVORABLE, ct.ORIGINE)[1].get("M↑") == 1
    assert 0 <= ct.val(p[2], ct.FAVORABLE, ct.ORIGINE)[0] - (base(ct.FAVORABLE) + ct.ORIGINE["haut"](ct.FAVORABLE)) <= 3
    ct.M_SI = cdc.M_SI_BAS
    lean = {id(pt): ct.val(el, pt, ct.ORIGINE)[0] - base(pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)}
    ct.M_SI = (ct.lire("0 < 3 * D.logX / 5 + 2")[3], ct.lire("0 < D.logX / 2")[3])
    sans = [tp.critique_petit_cote(p, pt, lambda q, v=lean[id(pt)]: v) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    ct.M_SI = cdc.M_SI_BAS
    print("  La comparaison qui se sert de ce lemme (Data.heightLe_inv_ratio) :  f·(m/k)·b + 3·x³⁴  <  B₀")
    print(f"      telle que Lean la vérifie : elle tient jusqu'à θ = {fr(avec[0])} (favorable), {fr(avec[1], 4)} (lointain)")
    print(f"      si le lemme annonçait le petit côté de sa propre comparaison : jusqu'à θ = {fr(sans[0])} (favorable), {fr(sans[1], 4)} (lointain)")
    print("  Le second arrondi ne repose donc plus sur notre calcul : Lean affiche la grandeur que m majore.")
    J["jets"] = {"remplace_en_L": float(max(en_L)), "ecart_X": float(ecart), "seuil": float(s_jets[0][1]), "seuil_loin": float(s_jets[1][1]),
                 "avec": float(avec[0]), "sans": float(sans[0]), "sans_loin": float(sans[1])}

    # ---------------------------------------------------------------- 3. la taille acceptée par Lean, et l'autre facteur
    essais = re.findall(r"^\*\*Essai (\d)\*\*", R[R.index("## 5. Étape 4"):R.index("## 6. Étape 5")], re.M)
    assert essais == ["1", "2", "3"] and "**Verdict : accepté** (au troisième essai, preuve changée, énoncé inchangé ; aucune adaptation de l'énoncé)." in R
    assert "Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide`" in R
    print()
    print("3. UNE TAILLE ACCEPTÉE PAR LEAN, ET L'AUTRE FACTEUR")
    montre("taille")
    print("  Lean accepte l'énoncé tel qu'il était proposé, au troisième essai : la preuve a changé deux fois, l'énoncé jamais.")
    print("  Les mêmes petits exemples que dans trois_pieces.py, pour voir de combien cette borne dépasse la définition :")
    print(f"      {'b':>18}{'k':>10}{'n':>18}{'log depthLossInt(n)':>22}{'2·c·log(n + c)':>18}{'rapport':>10}")
    mil = lambda v: f"{v:,}".replace(",", " ")
    J["exemples"] = []
    for b, k, n in ((10 ** 3, 50, 2 * 10 ** 3), (10 ** 6, 10 ** 3, 10 ** 6), (10 ** 6, 10 ** 3, 2 * 10 ** 6), (10 ** 9, 10 ** 4, 2 * 10 ** 9), (10 ** 12, 10 ** 5, 10 ** 12)):
        c = math.ceil(Fr(60 * b, k)); vrai = tp.log_depth(n, c); borne = 2 * c * math.log(n + c)
        assert vrai <= borne and vrai >= 0.7 * borne
        print(f"      {mil(b):>18}{mil(k):>10}{mil(n):>18}" + f"{vrai:>22.6e}{borne:>18.6e}{vrai / borne:>10.3f}".replace(".", ","))
        J["exemples"].append(vrai / borne)
    montre("autre facteur")
    autre = "(if true = true then 12 else 0) +\n      (Real.log D.logB +\n        ↑2 * ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0)))"
    assert autre in j["l"]
    ea = cdc.exposant(autre)
    part = max(ct.val(ea, pt, ct.ORIGINE)[0] / ct.val(el, pt, ct.ORIGINE)[0] for pt in TOUS)
    assert part < Fr(1, 10 ** 9)
    print("  lecture : le nombre que construit le lemme sur les jets est un produit. Le premier facteur est celui du point 2. Le second est borné")
    print("  par exp(12·c·(N₀·towerDeg s)²) : une puissance de x, sans b ni m. Son exposant, d'après Lean, vaut moins d'un milliardième de celui du premier.")
    J["autre_facteur_part"] = float(part)

    # ---------------------------------------------------------------- 4. le lemme de l'opérateur de Fourier
    fo = par["Data.exists_indexDvd_fourierOp_pow"][0]
    assert fo["F"] == "↑D.a * (↑D.ϱ + 1 + 1)" and fo["G"] == "↑D.k * 4 * ↑D.m * D.b" and fo["cite_rho"] and fo["regle"] == "Data.le_of_hasLogBound"
    marge = [(ct.val(exposant(fo["l'"]), pt, ct.ORIGINE)[0] - ct.val(exposant(fo["l"]), pt, ct.ORIGINE)[0]) / pt["X"] for pt in TOUS]
    assert "some e ≤ 4mfb·dim(columns), relative to the smooth forms that F^{ϱ+1} sends to columns" in R3
    assert "Le m de 4·m·f·b compte donc" not in R                                              # la phrase à corriger est du dossier, pas du rapport
    print()
    print("4. LE LEMME DE L'OPÉRATEUR DE FOURIER (Data.exists_indexDvd_fourierOp_pow) : sa seule comparaison")
    montre("Fourier")
    print("  lecture : la somme des poids d'une place vaut au plus a, et les lignes ont toutes le même poids ; la preuve ramène donc")
    print("  « e ≤ 4·m·f·b·dim » à la comparaison  a·(ϱ + 2)  ≤  4·k·m·b.")
    print(f"  En exposants, d'après Lean : l' − l vaut {fr(min(marge), 3)}·X. La comparaison tient avec une marge de x⁴, à une constante près.")
    print("  Les deux côtés portent un facteur voisin de m (ϱ + 2 = m/2 + 1) : la longueur de la chaîne n'y joue pas.")
    print("  CORRECTION du relevé précédent. Il disait : « 4·f·b majore le prix de chaque application, à un facteur 2 près ». C'est faux :")
    print("  le prix d'une application vaut au plus f·a/k par unité de dimension, soit 4·f·b divisé par x⁴ environ. Ce lemme n'explique donc pas")
    print("  pourquoi la perte permise au niveau N vaut 4·m·f·b. Elle sert aussi à borner une valuation, par un lemme que le rapport ne recopie pas")
    print("  (Data.gaugeLe_Bmu_at_N, cité à la ligne 296 de LocalStatement.lean) : c'est peut-être là qu'elle est nécessaire. On ne le sait pas.")
    assert "k (D.gaugeLe_Bmu_at_N _ G r c)⟩" in R3
    J["fourier"] = {"marge_X": float(min(marge))}

    # ---------------------------------------------------------------- 5. le chemin des budgets de ligne
    C = {n: tp.citeurs(R, n) for n in ("block_defect_le_at_place", "sum_blockLoss_le")}
    assert C == {"block_defect_le_at_place": ["sum_blockLoss_le"], "sum_blockLoss_le": ["ribet_columns"]}
    assert "Citeurs de `IsRowType.card_low_le`" in R3 and "fun S _ hS ↦ ribet_columns hc hq hh tri S" in R3
    bd = par["block_defect_le_at_place"]
    assert all(a["retenue"] for a in bd) and [a["G"] for a in bd].count("↑D.m") == 1
    print()
    print("5. LE CHEMIN DES BUDGETS DE LIGNE")
    montre("budgets de ligne")
    print("  5a. Les citeurs : block_defect_le_at_place n'est cité que par sum_blockLoss_le, et sum_blockLoss_le que par ribet_columns.")
    print("      Avec le relevé précédent, les cinq liens du chemin sont maintenant attestés par un citeur ou par une ligne de preuve.")
    print("  5b. Les comparaisons de tailles des quatre lemmes du chemin : " + ", ".join(f"{n} {ATTENDU[n][0]} (dont {ATTENDU[n][1]} avec m)" for n in ("block_defect_le_at_place", "sum_blockLoss_le", "ribet_columns", "denominatorLe_rowBudget")) + ".")
    print("      Les sept du premier, avec ce que deviendrait chacune si m valait x^θ (échelle favorable) :")
    J["block_defect"] = []
    for a in bd:
        s = seuil(a, ct.FAVORABLE)
        sens = {"≥": "à partir de", "≤": "jusqu'à"}
        dit = "tient pour tout θ de 0 à 100" if s is None else f"tient {sens[s[0]]} θ = {fr(s[1], 3 if s[1] < 3 else 1)}"
        F, G = (re.sub(r"\s+", " ", a[k]) for k in ("F", "G"))
        print(f"        {STRICTES[a['regle']]}  G = {G:<46} {dit}")
        print(f"           F = {F}")
        J["block_defect"].append({"G": G, "sens": None if s is None else s[0], "seuil": None if s is None else float(s[1])})
    logm = [a for a in bd if a["G"] == "↑D.m"][0]
    sl = seuil(logm, ct.FAVORABLE)
    assert logm["F"] == "2 * Real.log (4 * ↑D.b₁)" and sl[0] == "≥" and sl[1] < Fr(2, 100)
    hauts = [x for x in J["block_defect"] if x["sens"] == "≤"]
    assert all(x["seuil"] > 30 for x in hauts) and sorted(round(x["seuil"], 3) for x in J["block_defect"] if x["sens"] == "≥") == [0.01, 0.455]
    print("      Aucune ne limite la chaîne près de √x : les seules bornes par le haut sont au-delà de x³⁰. Une borne par le bas est la")
    print("      contrainte déjà connue (θ ≥ 5/11). L'autre est nouvelle : Lean y vérifie 2·log(4·b₁) < m. C'est une condition du lemme")
    print("      crystalline_defect_le, auquel la preuve passe m, h₂ et le nombre de sauts bas permis ; son énoncé n'est pas recopié.")
    print("      On ne sait donc pas si m n'y sert qu'à compter, ou s'il y majore encore un logarithme.")
    J["chemin_atteste"] = True

    # ---------------------------------------------------------------- 6. le bilan
    BILAN = [
        ("formes de comparaison", "partage du budget, et un compte (3m coordonnées)", "établi", "compte accepté par Lean"),
        ("multiplicateurs de ligne", "partage du budget, et un compte (degré ≤ 10m + 1)", "établi", "compte accepté par Lean"),
        ("budgets de ligne", "partage du budget, et un compte (sauts bas)", "établi, avec une réserve", "chemin attesté ; un logarithme comparé à m, rôle inconnu"),
        ("pertes permises au niveau N", "inconnue", "INDÉCIS", "le lemme lu laisse une marge de x⁴ ; l'autre n'est pas lu"),
        ("rapports de valeurs de Hecke", "partage du budget, et un ARRONDI", "établi", "comparaison affichée par Lean"),
        ("taille des colonnes", "un compte, et un ARRONDI", "établi", "comparaison affichée par Lean"),
    ]
    print()
    print("6. LE BILAN DES SIX COMPARAISONS qui cèdent quand la chaîne s'allonge")
    print(f"    {'comparaison':<30}{'origine de son m²':<52}{'statut':<26}appui")
    for l in BILAN:
        print(f"    {l[0]:<30}{l[1]:<52}{l[2]:<26}{l[3]}")
    print("  Vraies contraintes établies : 3. Arrondis : 2, tous deux affichés par Lean. Indécise : 1.")
    print("  Les trois établies sont celles qui forment le bord de la fenêtre laissée à la chaîne (½ + 0,9·ε) : la fenêtre ne change pas.")
    J["bilan"] = {"etablies": 3, "arrondis": 2, "indecises": 1}

    print()
    print("Ce relevé est une lecture, pas une démonstration : il dit ce que Lean compare, pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
