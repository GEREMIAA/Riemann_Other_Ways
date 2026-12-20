#!/usr/bin/env python3
"""facteur_m.py : d'où vient le facteur m dans les comparaisons qui tiennent la chaîne à √x, et la dernière ligne recalculée

Suite de chaine_tendue.py et de chaine_deux_cotes.py, dont ce programme reprend la lecture des expressions de Lean,
les points d'essai et le modèle (voir l'en-tête de chaine_tendue.py pour les notations X, X1, B, L, l1, c, M↑, M↓).

Il lit trois rapports :
  verification/d_ou_vient_le_facteur_m.md   les énoncés et les définitions par où m entre dans cinq comparaisons,
                                            l'inégalité de la dernière ligne de la preuve, et la passe témoin de la sonde ;
  verification/longueur_de_la_chaine.md     l'essai « borne haute » (pour les comparaisons elles-mêmes) ;
  verification/les_cinq_comparaisons.md     le but retrouvé et l'essai « borne basse ».
Et il fait six choses :
  1. il recompte les appuis de chaque déclaration, tels que le rapport les liste ;
  2. il vérifie que chaque ligne de Lean citée dans notre lecture figure mot pour mot dans le rapport, et range ces lignes
     en deux colonnes : le m qui vient du partage du budget, et le m qui vient d'un compte ;
  3. il refait les comptes d'indices : les tailles des ensembles que les définitions donnent, la bijection que Lean pose
     entre deux d'entre eux, et le degré des déterminants ;
  4. il relit l'inégalité de la dernière ligne (New/Main.lean, ligne 167) et cherche le plus petit θ pour lequel elle
     tient quand m = x^θ ;
  5. il calcule la fenêtre laissée à θ, des deux côtés, en fonction de ε = log log b / log x ;
  6. il relit le but de la passe témoin.

usage : python facteur_m.py [d_ou_vient_le_facteur_m.md longueur_de_la_chaine.md les_cinq_comparaisons.md] [--json sortie.json]
Sans argument, il lit les trois rapports dans ../verification/. La sortie publiée est facteur_m.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture. Il ne dit pas pourquoi le ½ est le bon exposant."""
import sys, os, re, json
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct                                          # la lecture des expressions, les points d'essai
import chaine_deux_cotes as cdc                                     # le but retrouvé, la borne basse, le plus petit θ

fr = lambda v, n=3: "aucun" if v is None else f"{float(v):.{n}f}".replace(".", ",")
oui = lambda v: "passe" if v else "cède"
CINQ = ["Data.sum_allowedLoss_mul_log_le", "exists_isFitFamily", "Data.heightLe_inv_ratio", "normSqAt_comparisonForm_le",
        "Data.lineMultiplier_integral_and_small"]
CIBLES = ["Data.m", "Data.ϱ", "Data.n", "Data.LiftIndex", "Data.B₀", "Data.N", "Data.allowedLoss", "Data.loss"]


# ------------------------------------------------------------------ 1. les appuis
def appuis(R):
    """pour chaque déclaration : ce que dit le tableau du rapport, la liste des noms, et les appuis gardés avec ce qu'ils citent"""
    tab = {m.group(1): tuple(int(m.group(k)) for k in (2, 3, 4))
           for m in re.finditer(r"^\| `(\S+?)` \| `New/\S+?` \| (\d+) \| (\d+) \| (\d+) \|$", R, re.M)}
    debut = R.index("### Étape 1 : les appuis dont l'énoncé cite m"); fin = R.index("### Étape 2 : les noms que les preuves citent")
    morceaux = re.split(r"^#### (\S+)\n", R[debut:fin], flags=re.M)
    out = {}
    for nom, corps in zip(morceaux[1::2], morceaux[2::2]):
        tete = re.search(r"^(\d+) appuis directs écrits à la main, (\d+) gardés", corps, re.M)
        noms = re.search(r"<details><summary>.*?</summary>\n\n```\n(.*?)\n```\n</details>", corps, re.S).group(1)
        noms = [n.strip() for n in noms.split(",")]
        gardes = re.findall(r"^\d+\. énoncé cite : (.*)\n\n\*\*`([^`]+)`\*\* — sorte `(\w+)`", corps, re.M)
        nommes = re.search(r"^\((\d+) appui\(s\) gardé\(s\) non recopié\(s\) : (.*?)\.\)$", corps, re.M)
        out[nom] = {"tableau": tab[nom], "annonce": (int(tete.group(1)), int(tete.group(2))), "noms": noms,
                    "gardes": [(g[1], g[0].split(", "), g[2]) for g in gardes],
                    "seulement_nommes": re.findall(r"`([^`]+)`", nommes.group(2)) if nommes else []}
    return out


# ------------------------------------------------------------------ 2. les lignes de Lean sur lesquelles repose la lecture
# Pour chaque comparaison : ce que Lean compare (lu dans le rapport précédent), puis deux listes de lignes recopiées du rapport.
# « partage » : par où le budget est divisé entre les relèvements ; « compte » : par où un nombre voisin de m entre dans le coût.
LECTURE = [
    {"nom": "Data.sum_allowedLoss_mul_log_le", "petit": "4·m·f·b·log N", "grand": "6·f·a·(log b)²·log x₁",
     "partage": [("la perte permise, par définition", "ite (p ∈ D.nonsplitPrimes) (3 * D.loss p) (ite (p = D.N) (4 * D.m * D.f * D.b) 0)"),
                 ("au niveau N, la preuve qui s'en sert", "D.le_of_hasLogBound; peel D.exists_indexDvd_fourierOp_pow")],
     "compte": [("le logarithme du niveau", "D.HasLogBound u (Real.log ↑D.N) (D.logX / 2 + Real.log D.logB + if u = true then 32 else 0)")],
     "dit": "la perte permise au niveau N vaut m fois 4·f·b, et log N vaut à peu près m·log b",
     "vu": "la définition ; le lemme `exists_indexDvd_fourierOp_pow` qui la justifie n'est pas recopié"},
    {"nom": "exists_isFitFamily", "petit": "4·10⁶·f·(m/k)·(b₁·log g + …)", "grand": "B₀/2",
     "partage": [("une somme d'au plus B₀ pour chaque relèvement j", "(∀ (T : Finset ℕ), (∀ l ∈ T, Nat.Prime l) → T.sum γ ≤ D.B₀) ∧")],
     "compte": [("la perte locale, par définition", "NNReal := 10 ^ 6 * (D.m / D.k * (D.b₁ * padicValNat l D.gProd + lambdaLoss D.h₂ D.b₁ l))"),
                ("le budget de ligne, par unité de rang", "(exists_length_shaOdd_le _ D.t _ D.algebraMap_mem_cycloField).choose) + 4 * D.f * loss D ℓ"),
                ("les poids bas d'une ligne de rang r", "(card_low_le : ∀ (σ : D.E →+* ℂ), Multiset.countP (fun x => x.natAbs ≤ 2 * D.h₂ ^ 2) (J σ) * D.k ≤ r * D.m)")],
     "dit": "une ligne de rang r a au plus r·m/k poids bas : à peu près m",
     "vu": "la définition et le champ de la structure ; le pas qui relie les deux n'est pas dans les quarante lignes recopiées"},
    {"nom": "Data.heightLe_inv_ratio", "petit": "f·(m/k)·b + 3·x³⁴", "grand": "B₀",
     "partage": [("la hauteur de la norme d'un relèvement de rang un", "HeightLe (D.B₀ - ∑ τ, D.jetSize (D.w 0 τ)) fun x => ↑‖Data.Pair.trivialLift ⋯ Data.TameChar.one‖ ^ 2")],
     "compte": [("le lemme sur les jets, énoncé", "(∀ (σ : ℂ ≃+* ℂ), ‖σ t‖ ≤ Real.exp (↑D.f * ↑D.m / ↑D.k * D.b)) ∧"),
                ("le même lemme, preuve", "let Q := D.gProd ^ (2 * (D.f * 12)) * ∏ σ, D.depthLossInt (m σ)")],
     "dit": "un nombre t dont les conjugués valent au plus exp(f·m·b/k)",
     "vu": "l'énoncé ; la définition de `depthLossInt`, d'où vient le m/k, n'est pas recopiée"},
    {"nom": "normSqAt_comparisonForm_le", "petit": "6·f·m·W·log g + …", "grand": "r·B₀",
     "partage": [("l'échelle d'une ligne", "(ϑ.Q = ∅ → ∀ (φ : ℂ ≃+* ℂ), weylNormSq (⇑φ ∘ y) ≤ Real.exp (↑D.r * D.B₀)) }")],
     "compte": [("l'exposant de g dans la forme de comparaison", "noncomputable def loss := ∑ τ, (#(univ.map V.dividedEmb) * (range (card N)).sum (O.colsPlus τ) +"),
                ("la décomposition choisie pour le relèvement j", "DividedSplitting (Data.BigIndex j) D.SmallIndex D.CarrierIndex (D.auxPair ϑ.toTameChar ↑j) Function.Embedding.inl"),
                ("l'ensemble porteur", "fun {P} D => Fin (2 * D.m) ⊕ Fin D.m"),
                ("le nombre de déterminants en une place", "Fintype.card (Data.DetIndex j τ) ≤ D.b₁ + D.b₂ + D.h + D.m * D.h")],
     "dit": "3m coordonnées choisies (un espace de signature (2m, m)), fois le nombre de colonnes du poids",
     "vu": "les définitions : c'est un compte de coordonnées"},
    {"nom": "Data.lineMultiplier_integral_and_small", "petit": "465·m·f·W·log g + …", "grand": "r·B₀",
     "partage": [("l'échelle d'une ligne", "(ϑ.Q = ∅ → ∀ (φ : ℂ ≃+* ℂ), weylNormSq (⇑φ ∘ y) ≤ Real.exp (↑D.r * D.B₀)) }")],
     "compte": [("le degré des coordonnées de ligne", "∃ d ≤ 31 * D.m * ∑ τ, Fintype.card (Data.DetIndex j τ),"),
                ("leur norme", "weylNormSq y ≤ ↑(D.gProd ^ 9) ^ (31 * D.m * ∑ τ, Fintype.card (Data.DetIndex j τ)))"),
                ("le degré, dans la preuve", "refine ⟨∑ τ, ∑ h ∈ range (card (BigIndex j)), (card (BigIndex j) - h) *"),
                ("les longueurs de colonne en jeu", "have ⟨H, A, B⟩ : h ≤ D.posRank j ∧ D.posRank j - h ≤ j ∧"),
                ("les matrices dont on prend le déterminant", "Data.DetIndex j τ → Matrix (Fin (2 * D.m)) (Fin (D.posRank ↑j) ⊕ Data.LPlusIndex j) ℂ")],
     "dit": "un produit de déterminants, chacun de degré au plus 31·m",
     "vu": "les énoncés et le début des preuves : c'est un compte de lignes et de colonnes"},
]
# les ensembles d'indices et les rangs, tels que le rapport les recopie
INDICES = [
    ("les relèvements : j de 1 à m", "fun {P} D => Set.Icc 1 D.m"),
    ("l'ensemble porteur : 2m + m", "fun {P} D => Fin (2 * D.m) ⊕ Fin D.m"),
    ("le remplissage de W_j : j + (3m − j)", "(h : Gf D.E ((D.RowIndex ⊕ Fin ↑j ⊕ Fin (2 * D.m + (D.m - ↑j))) ⊕ D.FlatIndex)),"),
    ("le grand ensemble : lignes, remplissage, indices plats", "fun {P} {D} j => (D.RowIndex ⊕ Data.PadIndex j) ⊕ D.FlatIndex"),
    ("l'espace défini L⁺", "fun {P} {D} j => Fin (2 * D.m + (D.m - ↑j)) ⊕ D.FlatIndex ⊕ D.CarrierIndex"),
    ("L⁺, d'après son commentaire", "The index set of the definite space L⁺ = I_{3m−j} ⊕ I_{6m+1} ⊕ I_{3m}."),
    ("les rangs : r + 1 = k + m", "D.r + 1 = D.k + D.m ∧"),
    ("les rangs : 100·m + 9 < k", "100 * D.m + 9 < D.k ∧"),
    ("la taille du grand ensemble", "D.t = 5 * D.r ∧ Fintype.card D.RowIndex = D.r ∧ Fintype.card (Data.BigIndex j) = D.r + 9 * D.m + 1"),
    ("la bijection que Lean pose", "Fin (2 * D.m) ⊕ Data.BigIndex j ≃ Fin (D.posRank ↑j) ⊕ Data.LPlusIndex j"),
    ("le rang positif : k + j − 1", "those of V″ to k + j − 1 indices together with those of L⁺."),
    ("les déterminants : un par colonne de longueur h < k + j − 1", "The index set of determinants at τ: one for each column of length h < k+j−1 of the weight k⁺"),
]


def citations(R):
    """toutes les lignes citées, avec leur présence mot pour mot dans le rapport"""
    out = []
    for c in LECTURE:
        for cote in ("partage", "compte"):
            out += [(c["nom"], cote, quoi, ligne, ligne in R) for quoi, ligne in c[cote]]
    out += [("indices", "", quoi, ligne, ligne in R) for quoi, ligne in INDICES]
    return out


# ------------------------------------------------------------------ 3. les comptes d'indices
def tailles(m, k, j):
    """les tailles des ensembles d'indices du relèvement j, d'après les définitions recopiées (r + 1 = k + m ; 6m + 1 indices plats)"""
    r = k + m - 1
    plat, porteur, rempl = 6 * m + 1, 2 * m + m, j + (2 * m + (m - j))
    grand = r + rempl + plat
    lplus = (2 * m + (m - j)) + plat + porteur
    return {"r": r, "plat": plat, "porteur": porteur, "remplissage": rempl, "grand": grand, "L+": lplus, "rang_positif": k + j - 1}


def comptes():
    """vérifie, sur une grille de valeurs de (m, k, j), les identités que Lean énonce ; rend le nombre de cas et le pire degré"""
    cas, pire = 0, Fr(0)
    for e in range(1, 8):
        m = 2 ** e
        for k in (100 * m + 10, 100 * m + 11, 250 * m, 10 ** 4 * m + 7):
            for j in range(1, m + 1):
                t = tailles(m, k, j); cas += 1
                assert t["remplissage"] == 3 * m and t["porteur"] == 3 * m
                assert t["grand"] == t["r"] + 9 * m + 1                          # Lean : card (BigIndex j) = r + 9m + 1
                assert t["L+"] == 12 * m + 1 - j
                assert 2 * m + t["grand"] == t["rang_positif"] + t["L+"]         # la bijection posEquiv compte juste
                # le degré d'un déterminant : card(BigIndex) − h, pour une colonne de longueur h entre k − 1 et k + j − 1
                degres = [t["grand"] - h for h in range(t["rang_positif"] - j, t["rang_positif"] + 1)]
                assert max(degres) == 10 * m + 1 and min(degres) == 10 * m + 1 - j and max(degres) <= 31 * m
                pire = max(pire, Fr(max(degres), m))
    return cas, pire


# ------------------------------------------------------------------ 4. la dernière ligne de la preuve
def derniere_ligne(R):
    """le but affiché à New/Main.lean:167 (étape 4 du rapport), et ses hypothèses"""
    m = re.search(r"Message : \*\*`src/New/Main\.lean:167:38`\*\*.*?\n```\n(.*?)\n```", R, re.S)
    etat = m.group(1); hyp, but = etat.split("\n⊢ ")
    return hyp, but


def lire_derniere(but):
    """le but dans l'écriture que lit chaine_tendue : D' porte les mêmes log x et log b que D ; 1e6 = 1 000 000 ; ε devient un nom"""
    return ct.lire(but.replace("D'.", "D.").replace("1e6", "1000000").replace("ε", "D.eps"))


def point(eps, c=64, part_l1=Fr(1, 6)):
    """un point de l'échelle où log log b = ε·log x, avec x₁ et b au plus près de x (comme le point favorable)"""
    Lg = Fr(10 ** 12 * c); X = Lg / eps; X1 = 10 ** 6 * X; B = 10 ** 6 * X1
    assert 100 * Lg <= X and 6 * Lg * part_l1 <= Lg
    return {"c": Fr(c), "L": Lg, "l1": Lg * part_l1, "X": X, "X1": X1, "B": B, "ϱ": Fr(4999), "s3": Fr(30), "ε": Fr(eps)}


if __name__ == "__main__":
    a = sys.argv[1:]; sortie = None
    if "--json" in a:
        i = a.index("--json"); sortie = a[i + 1]; del a[i:i + 2]
    V = os.path.join(ICI, "..", "verification")
    c3, c1, c2 = a if a else (os.path.join(V, "d_ou_vient_le_facteur_m.md"), os.path.join(V, "longueur_de_la_chaine.md"), os.path.join(V, "les_cinq_comparaisons.md"))
    R, R1, R2 = (open(c, encoding="utf-8").read() for c in (c3, c1, c2))
    J = {}
    print("D'où vient le facteur m, et la dernière ligne de la preuve")
    print("Sources : verification/d_ou_vient_le_facteur_m.md, et les deux rapports précédents pour les comparaisons. Notations : en tête de chaine_tendue.py.")

    # ---------------------------------------------------------------- 1. les appuis
    A = appuis(R)
    assert list(A) == CINQ
    print()
    print("1. LES APPUIS : ce que cite la preuve de chaque déclaration (elle et ses auxiliaires), parmi les déclarations écrites à la main")
    print(f"  {'déclaration':<42}{'appuis':>7}{'gardés':>8}   dont l'énoncé cite…")
    J["appuis"] = {}
    for nom in CINQ:
        d = A[nom]
        assert d["tableau"][:2] == d["annonce"] and len(d["noms"]) == d["annonce"][0], nom
        assert len(d["gardes"]) + len(d["seulement_nommes"]) == d["annonce"][1], nom
        assert all(g[0] in d["noms"] for g in d["gardes"]) and all(set(g[1]) <= set(CIBLES) for g in d["gardes"])
        par = {c: sum(c in g[1] for g in d["gardes"]) for c in CIBLES}
        print(f"  {nom:<42}{d['annonce'][0]:>7}{d['annonce'][1]:>8}   " + ", ".join(f"{c.split('.')[-1]} : {n}" for c, n in par.items() if n))
        J["appuis"][nom] = {"directs": d["annonce"][0], "gardes": d["annonce"][1], "parcourues": d["tableau"][2], "par_cible": par}
    tous = {}
    for nom in CINQ:
        for g in A[nom]["gardes"]:
            tous.setdefault(g[0], []).append(nom)
    partout5 = sorted(n for n, l in tous.items() if len(l) == 5)
    print(f"  appuis gardés distincts, recopiés : {len(tous)} ; cités par les cinq preuves : {len(partout5)} ({', '.join(partout5)})")
    print("  (gardé = l'énoncé cite m, ϱ, n, LiftIndex, B₀, N, allowedLoss ou loss ; un appui gardé de la cinquième déclaration est seulement nommé :")
    print(f"   {', '.join(A[CINQ[4]]['seulement_nommes'])}, dont la fiche est donnée à l'étape 2)")
    assert partout5 == ["Data.instHasLogBoundCastRealMHAddHDivLogXOfNatIteEqBoolTrue"]
    J["appuis_distincts"] = len(tous)

    # ---------------------------------------------------------------- 2. les deux m
    C = citations(R)
    manquantes = [c for c in C if not c[4]]
    assert not manquantes, manquantes
    print()
    print("2. LES DEUX m DE CHAQUE COMPARAISON, d'après les lignes recopiées de Lean")
    print("   « partage » : par où le budget est divisé entre les m relèvements ; « compte » : par où un nombre voisin de m entre dans le coût.")
    for c in LECTURE:
        print()
        print(f"  {c['nom']} :  {c['petit']}  ≤  {c['grand']}")
        for cote in ("partage", "compte"):
            for quoi, ligne in c[cote]:
                print(f"    {cote:<8} {quoi} :")
                print(f"             {ligne}")
        print(f"    ce que ça dit : {c['dit']}")
        print(f"    ce qu'on en voit : {c['vu']}")
    print()
    print(f"  Contrôle : les {len(C)} lignes citées ici et au point 3 figurent mot pour mot dans le rapport.")
    print("  B₀ est défini dans le rapport précédent : Data.B₀ := D.budget / (D.m * D.k), avec budget = f·a·(log b)³.")
    assert "noncomputable abbrev Data.B₀ := D.budget / (D.m * D.k)" in R2
    J["citations"] = len(C)

    # ---------------------------------------------------------------- 3. les comptes d'indices
    cas, pire = comptes()
    ex = tailles(16, 1610, 5)
    print()
    print("3. LES COMPTES D'INDICES du relèvement j (1 ≤ j ≤ m), d'après les définitions")
    print("  ensemble porteur                      2m + m           = 3m")
    print("  remplissage de W_j                    j + (3m − j)     = 3m")
    print("  indices plats                         6m + 1           (lu dans le commentaire de L⁺, et confirmé par la taille ci-dessous)")
    print("  grand ensemble (lignes + rempl. + plats)   r + 3m + 6m + 1  = r + 9m + 1   (Lean : card (BigIndex j) = r + 9m + 1)")
    print("  espace défini L⁺                      (3m − j) + (6m + 1) + 3m = 12m + 1 − j")
    print("  bijection posée par Lean              2m + (r + 9m + 1) = (k + j − 1) + (12m + 1 − j)   ⟺   r + 1 = k + m")
    print("  degré d'un déterminant                card (BigIndex j) − h, pour une colonne de longueur h entre k − 1 et k + j − 1 :")
    print("                                        entre 10m + 1 − j et 10m + 1 ; la preuve le majore par 31·m")
    print(f"  Contrôle : ces identités, vérifiées sur {cas} cas (m = 2, 4, …, 128 ; quatre valeurs de k ; tous les j). Degré maximal / m : au plus {fr(pire, 2)}.")
    print(f"  Exemple (m = 16, k = 1610, j = 5) : r = {ex['r']}, grand ensemble {ex['grand']}, L⁺ {ex['L+']}, rang positif {ex['rang_positif']} ; 32 + {ex['grand']} = {ex['rang_positif']} + {ex['L+']}.")
    print("  Ces tailles ne dépendent presque pas de j : pour chacun des m relèvements, les espaces ont 3m, 6m + 1 et 9m + 1 indices de plus")
    print("  que le rang r, et chaque déterminant ajoute environ 10m au degré.")
    J["comptes"] = {"cas": cas, "degre_max_sur_m": float(pire)}

    # ---------------------------------------------------------------- 4. la dernière ligne
    hyp, but = derniere_ligne(R)
    ct.NOMS["D.eps"] = "ε"
    for pt in ct.PTS + [ct.LOINTAIN]:
        pt["ε"] = pt["L"] / pt["X"]                                   # l'hypothèse e du but : log D.logB = ε * D.logX
    assert "e : log D.logB = ε * D.logX" in hyp and "h : 0 < ε / 6 ∧ ε < 1 / 100" in hyp
    assert all(0 < pt["ε"] <= Fr(1, 100) for pt in ct.PTS)
    ct.M_SI = cdc.M_SI_BAS                                            # l'exposant de m, dans l'écriture de la copie (borne basse affaiblie)
    p = lire_derniere(but)
    tient = lambda reg: [ct.tient(p, pt, reg)[0] for pt in ct.PTS]
    o, f = tient(ct.ORIGINE), tient(cdc.AFFAIBLI_BAS)
    assert all(o) and not any(f), "la relecture ne redonne pas le constat de Lean"
    _, g, d = ct.tient(p, ct.FAVORABLE, ct.ORIGINE)
    for pt in ct.PTS + [ct.LOINTAIN]:                                 # le grand côté, avec l'hypothèse e : X·(8ε − ½) = 8·L − X/2
        assert ct.tient(p, pt, ct.ORIGINE)[2][0] == 8 * pt["L"] - pt["X"] / 2
    marge = (d[0] - g[0]) / ct.FAVORABLE["L"]
    tmin, tmin_loin = cdc.critique_bas(p, ct.FAVORABLE), cdc.critique_bas(p, ct.LOINTAIN)
    print()
    print("4. LA DERNIÈRE LIGNE DE LA PREUVE (New/Main.lean, ligne 167), dont Lean affiche maintenant l'inégalité")
    print("  ce qu'elle majore, d'après son commentaire : f·(log b)⁵ / (m · #thick), par φ(N₀)·(log b)⁶ / √x ; et log b = x^ε")
    print(f"  petit côté (exposants) : {ct.forme(g[1])}")
    print("  grand côté (exposants) : 8·L − 0,5·X      (Lean écrit X·(8ε + ½ − 1) ; l'hypothèse e du but dit L = ε·X)")
    print(f"  borne d'origine : {oui(all(o))} sur les {len(ct.PTS)} points ; borne basse affaiblie (m ≥ x^0,4) : {oui(any(f))} sur les {len(ct.PTS)} points, comme dans Lean")
    print(f"  marge à l'origine : {fr(marge, 2)} × L, c'est-à-dire (log b)^{fr(marge, 1)} à peu près")
    print(f"  plus petit exposant qui tient : {fr(tmin)} (favorable), {fr(tmin_loin, 4)} (lointain)")
    print("  lecture : f / #thick vaut au plus (log b)^1,2 fois une constante ; il reste (log b)^6,2 / m, à loger sous (log b)^8 / √x.")
    print("  La ligne tient donc dès que m ≥ √x / (log b)^1,8, à une constante près : elle a de la marge, comme les autres.")
    J["derniere"] = {"petit": ct.forme(g[1]), "marge_L": float(marge), "critique": float(tmin), "critique_loin": float(tmin_loin)}

    # ---------------------------------------------------------------- 5. la fenêtre, en fonction de ε
    ct.M_SI = ORIG_M_SI = (ct.lire("0 < 3 * D.logX / 5 + 2")[3], ct.lire("0 < D.logX / 2")[3])   # l'écriture du premier essai
    vraies = [r for r in ct.analyse(R1) if r["classe"] == "vraie contrainte"]
    blocs1 = {(b["fichier"], b["ligne"]): b for b in ct.blocs(R1)}
    hautes = [(r["decl"].split(".")[-1], ct.lire(blocs1[(r["fichier"], r["ligne"])]["buts"][0]), r["sonde"] == "preuve explicite") for r in vraies]
    bm = cdc.but_manquant(R2)
    hautes.append((bm["decl"].split(".")[-1], ct.lire(bm["buts"][0]), False))
    assert len(hautes) == 6
    EPS = [Fr(1, 100), Fr(1, 200), Fr(1, 500), Fr(1, 1000), Fr(1, 10000)]
    print()
    print("5. LA FENÊTRE LAISSÉE À θ (m = x^θ), en fonction de ε = log log b / log x   (la preuve demande ε ≤ 0,01)")
    print(f"  {'':<50}" + "".join(f"{'ε = ' + f'{float(e):g}'.replace('.', ','):>11}" for e in EPS) + "   pente")
    J["fenetre"] = {"eps": [float(e) for e in EPS], "hautes": [], "basse": None}
    PETIT = Fr(1, 10 ** 9)                                             # log log x₁ négligeable devant log log b
    lignes = []
    for nom, q, explicite in hautes:
        for logN in ((False, True) if explicite else (False,)):
            pentes = {}
            for part in (Fr(1, 6), PETIT):
                th = [ct.critique(q, point(e, part_l1=part), logN) for e in EPS]
                pe = [(t - Fr(1, 2)) / e for t, e in zip(th, EPS)]
                assert max(pe) - min(pe) < Fr(1, 10 ** 6)                  # θ − ½ est proportionnel à ε, aux constantes près
                pentes[part] = (th, pe[0])
            depend = abs(pentes[Fr(1, 6)][1] - pentes[PETIT][1]) > Fr(1, 10 ** 6)
            assert depend == explicite                                    # log x₁ ne figure que dans la comparaison des pertes permises
            lignes.append((nom + (", si log N suit m" if logN else ""), pentes[Fr(1, 6)][0], pentes[Fr(1, 6)][1], pentes[PETIT][1] if depend else None))
    lignes.sort(key=lambda l: l[2])
    for etiquette, th, pente, pente2 in lignes:
        print(f"  θ ≤  {etiquette:<45}" + "".join(f"{fr(t, 5):>11}" for t in th) + f"   ½ + {fr(pente, 2)}·ε" + (f"   (½ + {fr(pente2, 2)}·ε si log log x₁ est négligeable)" if pente2 is not None else ""))
        J["fenetre"]["hautes"].append({"nom": etiquette, "theta": [float(t) for t in th], "pente": float(pente), "pente_l1_petit": None if pente2 is None else float(pente2)})
    ct.M_SI = cdc.M_SI_BAS
    tb = [cdc.critique_bas(p, point(e)) for e in EPS]
    pb = [(Fr(1, 2) - t) / e for t, e in zip(tb, EPS)]
    assert max(pb) - min(pb) < Fr(1, 10 ** 6)
    print(f"  θ ≥  {'la dernière ligne':<45}" + "".join(f"{fr(t, 5):>11}" for t in tb) + f"   ½ − {fr(pb[0], 2)}·ε")
    J["fenetre"]["basse"] = {"theta": [float(t) for t in tb], "pente": float(pb[0])}
    # la borne basse de m est aussi demandée par trois comparaisons du second essai : m^22 ≥ x^10
    bas = [cdc.classe_bas(b) for b in cdc.marques(R2)]
    autres = sorted(r["critique"] for r in bas if r["classe"] == "vraie contrainte")
    assert len(autres) == 3 and abs(autres[0] - 5 / 11) < 1e-3 and abs(autres[-1] - 5 / 11) < 1e-3
    print(f"  θ ≥  {'trois autres comparaisons (m²² ≥ x¹⁰)':<45}" + "".join(f"{fr(5 / 11, 5):>11}" for _ in EPS) + "   5/11, sans ε")
    ct.M_SI = ORIG_M_SI
    essayees = [l for l in lignes if "suit" not in l[0]]
    serre = min(l[2] for l in essayees); serre2 = min(l[3] if l[3] is not None else l[2] for l in essayees)
    suit = [l for l in lignes if "suit" in l[0]][0]
    print(f"  Aux tailles que les essais ont laissées telles quelles, la fenêtre va de ½ − {fr(pb[0], 2)}·ε à ½ + {fr(serre, 2)}·ε")
    print(f"  (à ½ + {fr(serre2, 2)}·ε si log log x₁ est négligeable devant log log b ; c'est le cas de la donnée finale de la preuve, où log x₁ ≤ (10⁶·log x)²).")
    print(f"  À l'échelle la plus favorable (ε = 0,01) : de {fr(tb[0])} à {fr(Fr(1, 2) + serre * EPS[0])}. Elle se referme sur ½ quand ε tend vers 0.")
    print(f"  Si le niveau N suit la longueur de la chaîne (log N ≈ m·log b), le bord haut descend à ½ + {fr(suit[2], 2)}·ε (½ + {fr(suit[3], 2)}·ε).")
    print("  Points d'essai : log log b = 64·10¹², x₁ et b au plus près de x, log log x₁ = (log log b)/6 sauf mention ; les constantes y sont négligeables.")
    assert "b : u ≤ (1e6 * D.logX) ^ 2" in hyp                         # la seconde échelle de la dernière ligne : log x₁ = u ≤ (10⁶·log x)²
    J["fenetre"].update(serre=float(serre), serre_l1_petit=float(serre2), suit=float(suit[2]), suit_l1_petit=float(suit[3]))

    # ---------------------------------------------------------------- 6. la passe témoin
    T = [b for b in cdc.marques(R) if b["fichier"].endswith("RowsReached.lean")]
    assert len(cdc.marques(R)) == 1 and len(T) == 1 and len(T[0]["buts"]) == 1 and "?m." not in T[0]["buts"][0]
    assert "Lignes contenant `COMPARAISON TENDUE` dans le journal : 1." in R and "**0 ligne `error`**" in R
    q = ct.lire(T[0]["buts"][0])
    assert "Data.le_m {P : Parameters} (D : Data P) : 10000 ≤ D.m" in R and "D.m = 2 * D.ϱ + 2" in R and all(pt["ϱ"] == 4999 for pt in ct.PTS)
    faux = not any(ct.tient(q, pt, ct.ORIGINE)[0] for pt in ct.PTS)
    plus_grand = not any(ct.tient(q, {**pt, "ϱ": Fr(10 ** 9)}, ct.ORIGINE)[0] for pt in ct.PTS)
    petit = all(ct.tient(q, {**pt, "ϱ": Fr(2)}, ct.ORIGINE)[0] for pt in ct.PTS) and not any(ct.tient(q, {**pt, "ϱ": Fr(3)}, ct.ORIGINE)[0] for pt in ct.PTS)
    assert faux and plus_grand and petit
    anciens = [b for b in cdc.marques(R2) if b["fichier"].endswith("RowsReached.lean")]
    meme = len(anciens) == 1 and anciens[0]["buts"] == T[0]["buts"] and anciens[0]["ligne"] == T[0]["ligne"]
    assert meme
    print()
    print("6. LA PASSE TÉMOIN : la sonde seule, sans rien affaiblir")
    print(f"  marques : 1, à {T[0]['fichier']}:{T[0]['ligne']} ({T[0]['decl']}) ; aucune erreur ; une seule déclaration avec « sorry »")
    print("  le but affiché est le même, mot pour mot, que dans l'essai « borne basse », au même endroit")
    print(f"  il est faux aux {len(ct.PTS)} points pour ϱ = 4 999, la plus petite valeur permise (m ≥ 10 000 et m = 2ϱ + 2), et pour ϱ plus grand ;")
    print("  il ne serait vrai que pour ϱ ≤ 2. La preuve par défaut ne peut donc pas le fermer : dans l'original, cette alternative échoue,")
    print("  et la ligne passe à la suivante. C'est une déduction du calcul ; Lean ne l'a pas vérifiée.")
    print("  Ce signalement vient donc de la sonde, pas des bornes de m : il ne compte dans aucun des deux essais.")
    J["temoin"] = {"marques": 1, "faux_a_l_origine": faux, "meme_but": meme}

    print()
    print("Ce relevé est une lecture, pas une démonstration : il dit par quelles lignes m entre dans les comparaisons, pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
