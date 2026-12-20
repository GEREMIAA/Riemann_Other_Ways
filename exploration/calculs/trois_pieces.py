#!/usr/bin/env python3
"""trois_pieces.py : ce que disent les trois pièces qui manquaient au relevé du facteur m, et le second arrondi

Suite de facteur_m.py, dont ce programme reprend les points d'essai et les comptes d'indices (notations : en tête de
chaine_tendue.py). Il lit :
  verification/les_trois_pieces.md           les trois pièces, la fin de cinq preuves, cinq comptes soumis à Lean ;
  verification/d_ou_vient_le_facteur_m.md    le relevé précédent ;
  verification/longueur_de_la_chaine.md      l'essai « borne haute » (pour les comparaisons elles-mêmes) ;
  verification/les_cinq_comparaisons.md      le but retrouvé, et l'arrondi déjà connu.
Et il fait six choses :
  1. il vérifie que chaque ligne de Lean citée dans notre lecture figure mot pour mot dans le rapport ;
  2. la perte permise au niveau N : il relit l'exposant de la preuve, et le compare à m ;
  3. les rapports de valeurs de Hecke : il mesure la définition qui manquait, sur de petits exemples exacts, puis
     en exposants ; et il cherche jusqu'où la comparaison tiendrait si le lemme disait cette taille au lieu de l'arrondir ;
  4. les budgets de ligne : il suit, par les citeurs, le chemin qui va des « sauts bas » d'une ligne à la comparaison ;
     et il cherche m dans la fin des cinq preuves que le relevé précédent avait coupées ;
  5. il relit ce que Lean a répondu aux cinq comptes, et les rapproche de ceux de facteur_m.py ;
  6. il dresse le bilan des six comparaisons.

usage : python trois_pieces.py [les_trois_pieces.md d_ou_vient_le_facteur_m.md longueur_de_la_chaine.md les_cinq_comparaisons.md] [--json sortie.json]
Sans argument, il lit les quatre rapports dans ../verification/. La sortie publiée est trois_pieces.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture. Il ne dit pas pourquoi le ½ est le bon exposant."""
import sys, os, re, json, math
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct                                          # la lecture des expressions, les points d'essai
import chaine_deux_cotes as cdc                                     # le but retrouvé, l'arrondi déjà connu
import facteur_m as fm                                              # les comptes d'indices, les points à ε donné

fr = lambda v, n=3: "aucun" if v is None else f"{float(v):.{n}f}".replace(".", ",")

# ------------------------------------------------------------------ 1. les lignes de Lean sur lesquelles repose la lecture
CITATIONS = [
    # la perte permise au niveau N
    ("perte en N", "l'énoncé : l'opérateur F élevé à la puissance ϱ + 1", "((fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)).restrictScalars _)) (D.N ^ e) := by"),
    ("perte en N", "l'énoncé : la borne de l'exposant", "D.isSplitLevel_nonInducedPlaces) : ∃ e : ℕ, e ≤ 4 * D.m * D.f * D.b * Module.finrank ℂ D.Column ∧"),
    ("perte en N", "la preuve : l'exposant choisi", "use t (.inr ()) * (D.ϱ + 1 + 1), ?_"),
    ("perte en N", "la preuve : une récurrence sur le nombre d'applications", "induction _ + 1; simpa [d] using! h D.piPlaces"),
    ("perte en N", "la preuve : t est une somme de poids de tableaux", "let t a := ∑ i : StdClasses (D.columnLevel 0) × WeylIndex (D.X 0) D.κ, ∑ τ, tableauWeight i.2 τ a"),
    ("perte en N", "le lemme qui s'en sert", "D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow"),
    # les rapports de valeurs de Hecke
    ("valeurs de Hecke", "la définition qui manquait", "noncomputable def Data.depthLossInt n := let c := ⌈60 * D.b / D.k⌉₊; (n - c + 1).ascFactorial c ^ 2"),
    ("valeurs de Hecke", "son commentaire", "The square of ∏_{i=1}^{c} (l + i), where c = ⌈60b/k⌉ and l = max(n_s − c, 0)."),
    ("valeurs de Hecke", "le lemme sur les jets : le nombre Q", "let Q := D.gProd ^ (2 * (D.f * 12)) * ∏ σ, D.depthLossInt (m σ)"),
    ("valeurs de Hecke", "le lemme sur les jets : la majoration de Q", "simp [Q, depthLossInt]; grw [ascFactorial_le_pow_add, tsub_le_self, le_floor (hm _).2,"),
    ("valeurs de Hecke", "le lemme sur les jets : la comparaison finale", "simpa using D.le_of_hasLogBound, fun 𝔪 hS p o _ ↦ ?_⟩"),
    ("valeurs de Hecke", "le lemme sur les jets : ce qu'il annonce", "(∀ (σ : ℂ ≃+* ℂ), ‖σ t‖ ≤ Real.exp (↑D.f * ↑D.m / ↑D.k * D.b)) ∧"),
    ("valeurs de Hecke", "le poids nominal vaut au plus 2b", "Data.nominalWeight_add_le {P : Parameters} (D : Data P) (σ : D.Φ) : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b"),
    # les budgets de ligne
    ("budgets de ligne", "le compte des sauts bas", "card_low_le σ : (J σ).countP (·.natAbs ≤ 2 * D.h₂ ^ 2) * D.k ≤ r * D.m"),
    ("budgets de ligne", "le commentaire de la structure", "j ≤ m; at most rm/k per embedding with |u| ≤ 2h₂²; at most r negative at σ, σ̄ together. -/"),
    ("budgets de ligne", "le seul endroit où ce compte sert", "exact fun g ↦ ⟨by grind [Int.units_natAbs], (hJ.card_low_le _).trans' (by"),
    ("budgets de ligne", "ce que ce lemme conclut : une longueur en « loss »", "↑toGp.range.index * ↑(↑(Module.finrank (↥↑O) (L c).Carrier) * (loss D ℓ / ↑x))"),
    ("budgets de ligne", "la somme des pertes des blocs", "∑ i, CoeffRing.normLength (blockLoss (blockRep T i) u (M i)) ≤ 4 * ↑(Fintype.card r) * ↑D.f * ↑(loss D ℓ)"),
    ("budgets de ligne", "la méthode de Ribet : au plus rang × budget de ligne", "ellVal (↑Data.chosenGroupOrder ^ 3 * d) ≤ ↑(Fintype.card r) * ↑(rowBudget D ℓ)"),
    ("budgets de ligne", "le dénominateur : une exponentielle de dim × rang × β", "(of fun a b ↦ inner ℂ (y a) (Z.starProjection (y' b))).det‖ ≤ .exp (d * (Fintype.card r * β))"),
    # les ensembles d'indices, maintenant lus dans leur définition
    ("indices", "le remplissage", "abbrev PadIndex := Fin j ⊕ Fin (2 * D.m + (D.m - j))"),
    ("indices", "les indices plats", "abbrev FlatIndex {P : Parameters} (D : Data P) := Fin (6 * D.m + 1)"),
    ("indices", "le rang positif", "abbrev posRank := D.k + j - 1"),
    ("indices", "le rang k", "def k := D.r + 1 - D.m"),
]
CHEMIN = [  # des sauts bas à la comparaison : (déclaration, ce qu'elle dit, la déclaration suivante qui la cite)
    ("IsRowType.card_low_le", "une ligne de rang r a au plus r·m/k sauts bas par plongement", "block_defect_le_at_place"),
    ("block_defect_le_at_place", "la perte en une place vaut au plus rang × loss", "sum_blockLoss_le"),
    ("sum_blockLoss_le", "les pertes des blocs font au plus 4·r·f·loss", "ribet_columns"),
    ("ribet_columns", "la valuation d'un déterminant vaut au plus r × rowBudget", "denominatorLe_rowBudget"),
    ("denominatorLe_rowBudget", "le dénominateur vaut au plus r·β·log ℓ, avec β = rowBudget", "exists_isFitFamily"),
    ("exists_isFitFamily", "la somme des rowBudget·log ℓ doit tenir dans B₀", None),
]
COMPTES = [  # les cinq énoncés soumis à Lean, et le compte correspondant de facteur_m.py
    ("card_porteur", "Fintype.card D.CarrierIndex = 3 * D.m", "porteur"),
    ("card_remplissage", "Fintype.card (Data.PadIndex j) = 3 * D.m", "remplissage"),
    ("card_plat", "Fintype.card D.FlatIndex = 6 * D.m + 1", "plat"),
    ("card_lplus", "Fintype.card (Data.LPlusIndex j) + ↑j = 12 * D.m + 1", "L+"),
    ("degre_le", "D.posRank ↑j - h ≤ ↑j → Fintype.card (Data.BigIndex j) - h ≤ 10 * D.m + 1", "degré"),
]


def citeurs(R, nom):
    """les citeurs de `nom`, tels que le rapport les liste : (total annoncé, noms)"""
    m = re.search(r"^Citeurs de `" + re.escape(nom) + r"[^\n]*: \*\*(\d+)\*\*\.\n\n((?:- `[^\n]+\n)+)", R, re.M)
    noms = re.findall(r"^- `([^`]+)`", m.group(2), re.M)
    assert len(noms) == int(m.group(1)), nom
    return noms


def log_depth(n, c):
    """log de depthLossInt(n) = ((n − c + 1)·…·(n − c + c))², la soustraction étant tronquée ; exact à l'arrondi flottant près"""
    l = max(n - c, 0)
    return 2 * (math.lgamma(l + c + 1) - math.lgamma(l + 1))


def critique_petit_cote(p, pt, exposant):
    """le plus grand θ (entre 0 et 3) pour lequel la comparaison p tient quand m = x^θ, si, du petit côté seulement,
    l'exposant de m est remplacé par exposant(pt)"""
    assert p[0] != "sip"

    def tient(theta):
        reg = ct.deplace(theta)
        g, d = ct.val(p[2], pt, dict(reg, haut=exposant))[0], ct.val(p[3], pt, reg)[0]
        return g < d if p[1] == "<" else g <= d
    if tient(Fr(3)):
        return None
    a, b = Fr(0), Fr(3)
    assert tient(a)
    for _ in range(40):
        m = (a + b) / 2
        a, b = (m, b) if tient(m) else (a, m)
    return a


if __name__ == "__main__":
    a = sys.argv[1:]; sortie = None
    if "--json" in a:
        i = a.index("--json"); sortie = a[i + 1]; del a[i:i + 2]
    V = os.path.join(ICI, "..", "verification")
    chemins = a if a else [os.path.join(V, n) for n in ("les_trois_pieces.md", "d_ou_vient_le_facteur_m.md", "longueur_de_la_chaine.md", "les_cinq_comparaisons.md")]
    R, R0, R1, R2 = (open(c, encoding="utf-8").read() for c in chemins)
    J = {}
    print("Les trois pièces qui manquaient au relevé du facteur m")
    print("Source : verification/les_trois_pieces.md, et les trois rapports précédents. Notations : en tête de chaine_tendue.py.")

    # ---------------------------------------------------------------- 1. les citations
    manquantes = [c for c in CITATIONS if c[2] not in R]
    assert not manquantes, manquantes
    print()
    print(f"1. CONTRÔLE : les {len(CITATIONS)} lignes de Lean citées ci-dessous figurent mot pour mot dans le rapport.")
    J["citations"] = len(CITATIONS)
    cite = lambda sujet: [(q, l) for s, q, l in CITATIONS if s == sujet]

    # ---------------------------------------------------------------- 2. la perte permise au niveau N
    assert "D.m = 2 * D.ϱ + 2" in R0 and "Data.le_m {P : Parameters} (D : Data P) : 10000 ≤ D.m" in R0
    assert "**Appuis directs : 166 ; gardés : 16**" in R and "Non recopié(s) : `Data.sum_height_mul_kappa_le`." in R
    for rho in (4999, 10 ** 6, 10 ** 12):                             # ϱ + 2 = m/2 + 1 : toujours sous m, et plus de la moitié
        m = 2 * rho + 2
        assert 2 * (rho + 2) == m + 2 and rho + 2 <= m
    print()
    print("2. LA PERTE PERMISE AU NIVEAU N : d'où vient son facteur m")
    for q, l in cite("perte en N"):
        print(f"    {q} :")
        print(f"        {l}")
    print("  lecture : l'opérateur F est appliqué ϱ + 1 fois. Chaque application fait perdre N^t, où t est une somme de poids,")
    print("  et la preuve prend l'exposant e = t·(ϱ + 2). Or m = 2ϱ + 2 (relevé précédent) : ϱ + 2 = m/2 + 1.")
    print("  Le facteur m de 4·m·f·b compte donc les applications de F ; le reste, 4·f·b·dim, majore le poids t d'une application,")
    print("  à un facteur 2 près. Le lemme qui borne t, Data.sum_height_mul_kappa_le, est seulement nommé dans le rapport.")
    J["perte_N"] = {"appuis": 166, "gardes": 16}

    # ---------------------------------------------------------------- 3. les rapports de valeurs de Hecke
    v = re.search(r"Commande `#valeur` :[^\n]*Total : \*\*(\d+)\*\*", R)
    cites = re.findall(r"^\*\*Nom donné : `([^`]+)` ; nom trouvé : `[^`]+`\*\*", R[R.index("### 2.2 Ce que cite sa définition"):R.index("### 2.3 Quatre fiches")], re.M)
    assert int(v.group(1)) == 4 and cites == ["Data", "Parameters", "Data.b", "Data.k"] and "Data.m" not in cites
    assert "`Data.depthLossInt` ne cite pas `Data.m`." in R
    print()
    print("3. LES RAPPORTS DE VALEURS DE HECKE : la définition qui manquait ne contient pas m")
    for q, l in cite("valeurs de Hecke"):
        print(f"    {q} :")
        print(f"        {l}")
    print(f"  constantes écrites à la main que cite la définition : {', '.join(cites)} ; m n'y est pas.")
    print("  3a. Sa taille, sur de petits exemples (calcul exact du logarithme, comparé à 2·c·log(n + 1), avec c = ⌈60·b/k⌉) :")
    mil = lambda v: f"{v:,}".replace(",", " ")
    print(f"      {'b':>18}{'k':>10}{'n':>18}{'c':>14}{'log depthLossInt(n)':>22}{'2·c·log(n + 1)':>18}{'rapport':>10}")
    J["exemples"] = []
    for b, k, n in ((10 ** 3, 50, 2 * 10 ** 3), (10 ** 6, 10 ** 3, 10 ** 6), (10 ** 6, 10 ** 3, 2 * 10 ** 6), (10 ** 9, 10 ** 4, 2 * 10 ** 9), (10 ** 12, 10 ** 5, 10 ** 12)):
        c = math.ceil(Fr(60 * b, k)); vrai = log_depth(n, c); borne = 2 * c * math.log(n + 1)
        assert c < n and vrai <= borne and vrai >= 0.8 * borne
        print(f"      {mil(b):>18}{mil(k):>10}{mil(n):>18}{mil(c):>14}" + f"{vrai:>22.6e}{borne:>18.6e}{vrai / borne:>10.3f}".replace(".", ","))
        J["exemples"].append({"b": b, "k": k, "n": n, "rapport": vrai / borne})
    print("      Le logarithme de depthLossInt(n) vaut donc à peu près 2·c·log n : pour n ≤ 2b, au plus 120·(b/k)·log(2b), à peu près.")
    print("      Sur les f places, Q pèse au plus exp(120·f·(b/k)·log(2b)) environ. Le lemme annonce exp(f·m·b/k) :")
    print("      il remplace 120·log(2b) par m. C'est un arrondi, comme dans la comparaison sur la taille des colonnes.")
    # 3b. en exposants : ce que m remplace, et de combien il le dépasse
    remplace = lambda pt: pt["L"] + 5                                 # 120·log(3b) ≤ e⁵·log b : exposant L + 5
    assert 120 * 1.0001 <= math.exp(5)
    ecart = min((ct.ORIGINE["bas"](pt) - remplace(pt)) / pt["X"] for pt in ct.PTS + [ct.LOINTAIN])
    assert all(remplace(pt) <= Fr(2, 5) * pt["X"] for pt in ct.PTS + [ct.LOINTAIN])
    print(f"  3b. En exposants : 120·log(2b) a pour exposant L + 5 au plus ; m a pour exposant X/2 au moins. Aux {len(ct.PTS)} points,")
    print(f"      l'écart vaut au moins {fr(ecart, 2)}·X : m dépasse ce qu'il remplace d'un facteur x^{fr(ecart, 2)} au moins.")
    # 3c. la comparaison qui s'en sert, sans cet arrondi
    blocs1 = {(b["fichier"], b["ligne"]): b for b in ct.blocs(R1)}
    vraies = [r for r in ct.analyse(R1) if r["classe"] == "vraie contrainte"]
    hecke = [r for r in vraies if r["decl"].split(".")[-1] == "heightLe_inv_ratio"]
    assert len(vraies) == 5 and len(hecke) == 1
    p = ct.lire(blocs1[(hecke[0]["fichier"], hecke[0]["ligne"])]["buts"][0])
    g = ct.tient(p, ct.FAVORABLE, ct.ORIGINE)[1][1]
    assert g.get("M↑") == 1 and ct.tient(p, ct.FAVORABLE, ct.ORIGINE)[2][1].get("M↑") == -1   # un m de chaque côté
    avec = [ct.critique(p, pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    assert critique_petit_cote(p, ct.FAVORABLE, ct.deplace(avec[0])["haut"]) is not None           # sans remplacement : la même réponse
    assert abs(critique_petit_cote(p, ct.FAVORABLE, lambda q: avec[0] * q["X"] + 2) - Fr(3)) > 1
    sans = [critique_petit_cote(p, pt, remplace) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    EPS = [Fr(1, 100), Fr(1, 200), Fr(1, 1000)]
    pentes = [(critique_petit_cote(p, fm.point(e), remplace) - 1) / e for e in EPS]
    assert max(pentes) - min(pentes) < Fr(1, 10 ** 6)
    print("  3c. La comparaison qui s'en sert (Data.heightLe_inv_ratio) :  f·(m/k)·b + 3·x³⁴  <  B₀")
    print(f"      avec l'arrondi (ce que Lean vérifie) : elle tient jusqu'à θ = {fr(avec[0])} (favorable), {fr(avec[1], 4)} (lointain)")
    print(f"      si le lemme annonçait exp(120·f·(b/k)·log(2b)) : jusqu'à θ = {fr(sans[0])} (favorable), {fr(sans[1], 4)} (lointain) ; soit 1 + {fr(pentes[0], 2)}·ε")
    # l'arrondi déjà connu (section précédente du dossier) : la taille des colonnes
    colonnes = [r for r in vraies if r["decl"].split(".")[-1] == "weylNormSq_Bmu_le"]
    assert len(colonnes) == 1
    p6 = ct.lire(blocs1[(colonnes[0]["fichier"], colonnes[0]["ligne"])]["buts"][0])
    A = cdc.applications(R2)["Data.weylNormSq_Bmu_le"]["apps"]
    autres = [x for x in A if x["G"] == "↑D.m"]
    assert len(autres) == 1
    sixieme = cdc.sans_arrondi(p6, cdc.exposant(autres[0]["l"]))
    assert abs(sixieme[0] - sans[0]) < Fr(1, 100) and sixieme[0] > 1
    print(f"      pour mémoire, la comparaison sur la taille des colonnes, sans son arrondi : jusqu'à θ = {fr(sixieme[0])} (favorable), {fr(sixieme[1], 4)} (lointain)")
    print("      Ces deux comparaisons ne tiennent donc pas la chaîne à √x par nécessité : elles le font parce que la preuve a arrondi.")
    print("      C'est notre calcul, à partir de la définition ; Lean n'a pas affiché la comparaison de ce lemme.")
    J["hecke"] = {"avec": float(avec[0]), "sans": float(sans[0]), "sans_loin": float(sans[1]), "pente": float(pentes[0]), "ecart_X": float(ecart),
                  "sixieme_sans": float(sixieme[0]), "sixieme_sans_loin": float(sixieme[1])}

    # ---------------------------------------------------------------- 4. les budgets de ligne
    C = {n: citeurs(R, n) for n in ("IsRowType.card_low_le", "loss (New.Selmer.DeterminantBound)", "rowBudget")}
    assert C["IsRowType.card_low_le"] == ["block_defect_le_at_place"]
    assert sorted(C["loss (New.Selmer.DeterminantBound)"]) == ["block_defect_le_at_place", "exists_isFitFamily", "ribet_columns", "rowBudget", "sum_blockLoss_le"]
    assert sorted(C["rowBudget"]) == ["denominatorLe_rowBudget", "exists_isFitFamily", "ribet_columns"]
    assert "Recherche de `card_low_le`" in R and "**2 lignes** qui la contiennent (2 occurrences), sortie de 14 lignes." in R
    assert "fun S _ hS ↦ ribet_columns hc hq hh tri S" in R                                    # denominatorLe_rowBudget se sert de ribet_columns
    print()
    print("4. LES BUDGETS DE LIGNE : des « sauts bas » d'une ligne à la comparaison")
    for q, l in cite("budgets de ligne"):
        print(f"    {q} :")
        print(f"        {l}")
    print("  le chemin, lu dans les énoncés, les citeurs et les preuves recopiées :")
    for nom, dit, suivant in CHEMIN:
        print(f"    {nom:<28} {dit}")
    print(f"  citeurs de IsRowType.card_low_le : {len(C['IsRowType.card_low_le'])} ; de loss : {len(C['loss (New.Selmer.DeterminantBound)'])} ; de rowBudget : {len(C['rowBudget'])}.")
    print("  Le compte des sauts bas ne sert qu'en un endroit de toute la preuve : dans le lemme qui borne une perte par « loss »,")
    print("  la grandeur qui porte le facteur m/k. Le m/k des budgets de ligne est donc bien la part des sauts bas d'une ligne.")
    assert "denominatorLe_rowBudget" in R2                                                      # cité dans la preuve d'exists_isFitFamily
    print("  Des cinq liens, trois sont attestés : le premier (un seul citeur, et la ligne de preuve), le quatrième (une ligne de la preuve")
    print("  de denominatorLe_rowBudget cite ribet_columns) et le cinquième (la preuve d'exists_isFitFamily cite denominatorLe_rowBudget).")
    print("  Les deux du milieu sont lus dans les énoncés, où passent les mêmes grandeurs : les preuves de sum_blockLoss_le et de")
    print("  ribet_columns ne sont pas recopiées.")
    J["chemin"] = [c[0] for c in CHEMIN]

    # ---------------------------------------------------------------- 4 bis. la fin des cinq preuves
    suite = R[R.index("## 5. Étape 4 : la suite de cinq preuves"):R.index("## 6. Étape 5 : cinq comptes vérifiés par Lean")]
    longueurs = [(int(a), int(b)) for a, b in re.findall(r"^### `[^`]+` — `[^`]+`, lignes [\d–]+ \(suite, (\d+) lignes sur (\d+)\)", suite, re.M)]
    lignes = [l for l in suite.split("\n") if re.match(r"^\s+\d+  ", l)]
    assert len(longueurs) == 5 and sum(a for a, _ in longueurs) == len(lignes) == 207 and all(b - a == 40 for a, b in longueurs)
    nomme = {mot: sum(mot in l for l in lignes) for mot in ("D.m", "D.ϱ", "LiftIndex", "D.B₀", "hasLogBound")}
    assert nomme == {"D.m": 0, "D.ϱ": 0, "LiftIndex": 0, "D.B₀": 0, "hasLogBound": 3}
    print()
    print(f"   LA FIN DES CINQ PREUVES coupées la dernière fois : {len(lignes)} lignes ({', '.join(str(a) for a, _ in longueurs)}).")
    print("  m, ϱ, LiftIndex et B₀ n'y sont nommés nulle part. Trois comparaisons de tailles y figurent ; Lean n'en a pas affiché le contenu.")
    J["suite"] = {"lignes": len(lignes), "comparaisons": nomme["hasLogBound"]}

    # ---------------------------------------------------------------- 5. les cinq comptes soumis à Lean
    essai2 = R[R.index("Sortie de Lean en entier (`<volume>/journaux/pieces_comptes_essai2.log`)"):R.index("Contrôle : le fichier ne contient ni `sorry`")]
    assert "code 0" in essai2 and "sorryAx" not in essai2 and "error" not in essai2
    print()
    print("5. CINQ COMPTES SOUMIS À LEAN (fichier d'appoint, hors du dépôt ; ni sorry, ni axiome ajouté)")
    verdicts = {}
    for nom, enonce, cle in COMPTES:
        ligne = re.search(r"^\| `" + nom + r"` \| `" + re.escape(enonce) + r"` \| ([^|]+) \|$", R, re.M)
        assert ligne and ligne.group(1).startswith("accepté"), nom
        assert f"'Comptes.{nom}' depends on axioms: [propext, Classical.choice, Quot.sound]" in essai2
        verdicts[nom] = ligne.group(1).strip()
        print(f"    {nom:<18} {enonce:<84} {verdicts[nom]}")
    assert "Aucun énoncé n'a dû être « adapté »" in R
    cas = 0                                                           # les mêmes comptes, tels que facteur_m.py les faisait
    for e in range(1, 8):
        m = 2 ** e
        for k in (100 * m + 10, 250 * m, 10 ** 4 * m + 7):
            for j in range(1, m + 1):
                t = fm.tailles(m, k, j); cas += 1
                assert t["porteur"] == 3 * m and t["remplissage"] == 3 * m and t["plat"] == 6 * m + 1 and t["L+"] + j == 12 * m + 1
                assert all(t["grand"] - h <= 10 * m + 1 for h in range(t["rang_positif"] - j, t["rang_positif"] + 1))
    acceptes1 = sum(1 for v in verdicts.values() if "essai 1" in v)
    print(f"  Lean accepte les cinq énoncés tels qu'ils étaient proposés ; pour {5 - acceptes1}, la preuve proposée a dû être changée, pas l'énoncé.")
    print(f"  Ce sont les comptes que facteur_m.py faisait à la main (revérifiés ici sur {cas} cas) : ils sont maintenant vérifiés par Lean.")
    print("  Le cinquième vaut sous une hypothèse : la longueur h de la colonne est au moins k − 1. Elle est lue dans une preuve, pas vérifiée à part.")
    J["comptes"] = {"acceptes": len(verdicts), "preuves_changees": 5 - acceptes1, "cas": cas}

    # ---------------------------------------------------------------- 6. le bilan
    BILAN = [
        ("pertes permises au niveau N", "les applications d'un opérateur (ϱ + 2, soit m/2 + 1)", "log N, voisin de m·log b", "deux comptes", "énoncé et preuve lus"),
        ("budgets de ligne", "le budget partagé (B₀)", "au plus r·m/k sauts bas par ligne", "partage et compte", "le chemin des citeurs"),
        ("formes de comparaison", "le budget partagé (r·B₀)", "3m coordonnées", "partage et compte", "compte accepté par Lean"),
        ("multiplicateurs de ligne", "le budget partagé (r·B₀)", "le degré d'un déterminant, au plus 10m + 1", "partage et compte", "compte accepté par Lean"),
        ("rapports de valeurs de Hecke", "le budget partagé (B₀)", "120·log(2b), arrondi à m", "partage et ARRONDI", "définition lue, calcul de nous"),
        ("taille des colonnes", "une somme de m termes", "un logarithme, arrondi à m", "compte et ARRONDI", "comparaison affichée par Lean"),
    ]
    print()
    print("6. LE BILAN DES SIX COMPARAISONS qui cèdent quand la chaîne s'allonge")
    print(f"    {'comparaison':<30}{'un m':<56}{'l autre m':<44}{'nature':<21}appui")
    for l in BILAN:
        print(f"    {l[0]:<30}{l[1]:<56}{l[2]:<44}{l[3]:<21}{l[4]}")
    vraies_n = sum("ARRONDI" not in l[3] for l in BILAN)
    print(f"  Vraies contraintes en m² ≤ x : {vraies_n}. Comparaisons dont le m² vient d'un arrondi : {len(BILAN) - vraies_n} ; sans lui, elles tiendraient jusqu'à θ = {fr(sans[0])} environ.")
    print("  La fenêtre laissée à la chaîne ne change pas : ses bords sont de vraies contraintes (voir facteur_m.txt).")
    J["bilan"] = {"vraies": vraies_n, "arrondis": len(BILAN) - vraies_n}

    print()
    print("Ce relevé est une lecture, pas une démonstration : il dit ce que compte chaque m, pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
