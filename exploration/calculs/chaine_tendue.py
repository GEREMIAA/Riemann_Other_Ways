#!/usr/bin/env python3
"""chaine_tendue.py : relit les comparaisons que l'essai « chaîne plus longue » a fait céder, et les classe

Le rapport verification/longueur_de_la_chaine.md décrit un essai fait dans une copie de la preuve
(dépôt lsernau/grh-lean, dossier grh-compact). Dans cette copie, le calcul des grandeurs ne sait plus que
m ≤ 2√x : il sait seulement m ≤ e²·x^(3/5). Quinze preuves ne se ferment plus. Pour quatorze, Lean a
affiché la comparaison d'exposants « l < l' » (ou « l' ≤ c ») qu'il n'arrivait plus à prouver.

Ce programme relit ces comparaisons dans le rapport et, pour chacune :
  1. vérifie qu'elle passe avec la borne d'origine et qu'elle cède avec la borne affaiblie, comme Lean l'a constaté ;
  2. la réessaie en déplaçant les DEUX bornes de m (m = x^θ exactement, connu des deux côtés) ;
     si elle passe encore pour θ = 0,6, elle ne cédait que parce que m était comparé à lui-même : artefact de l'essai ;
     si elle cède, c'est une vraie contrainte sur la longueur de la chaîne ;
  3. cherche le plus grand θ pour lequel elle passe (« exposant critique ») ;
  4. écrit les deux côtés comme des sommes d'exposants, pour qu'on lise ce qui est comparé.

Notations : X = log x, X1 = log x₁, B = log b, L = log log b, l1 = log log x₁, c = la constante P.c,
M↑ = l'exposant de la borne haute de m, M↓ = celui de la borne basse (à l'origine X/2 + 2 et X/2).

Le modèle : comme la preuve par défaut de Lean, on ne se sert que des conditions d'échelle du champ « scale »
(10¹²·c ≤ L, 100·L ≤ X, 10⁶·X ≤ X1, 10⁶·X1 ≤ B, 6·l1 ≤ L) et de 64 ≤ c. Les comparaisons sont linéaires par
morceaux ; on les évalue en arithmétique exacte sur une grille de points qui respectent ces conditions.
Ce n'est pas une démonstration : c'est un contrôle de lecture, qui doit redonner les constats de Lean.

usage : python chaine_tendue.py [longueur_de_la_chaine.md] [--json sortie.json]
Sans argument, il lit ../verification/longueur_de_la_chaine.md. La sortie publiée est chaine_tendue.txt."""
import sys, os, re, json, itertools
from fractions import Fraction as Fr

# ------------------------------------------------------------------ lecture des expressions de Lean
JETON = re.compile(r"\s*(?:(\d+(?:\.\d+)?)|([A-Za-z_ϱ][\w.₀-₉']*)|(⁻¹|[↑()+\-*/<≤=¬]))")


def jetons(texte):
    out, i = [], 0
    texte = texte.strip()
    while i < len(texte):
        m = JETON.match(texte, i)
        if not m:
            raise ValueError("jeton inconnu : " + texte[i:i + 30])
        out.append(m.group(1) or m.group(2) or m.group(3)); i = m.end()
    return out


class Lecteur:
    def __init__(self, toks): self.t, self.i = toks, 0
    def vu(self): return self.t[self.i] if self.i < len(self.t) else None
    def prend(self, attendu=None):
        x = self.vu()
        if attendu is not None and x != attendu:
            raise ValueError(f"attendu {attendu}, lu {x}")
        self.i += 1; return x

    def prop(self):
        if self.vu() == "if":                      # « if u then (… ≤ …) else (… ≤ …) » : le but de of_mem_Icc
            j = self.i
            try:
                self.prend("if"); c = self.cond(); self.prend("then"); a = self.prop(); self.prend("else"); b = self.prop()
                return ("sip", c, a, b)
            except ValueError:
                self.i = j
        g = self.expr(); op = self.prend()
        if op not in ("<", "≤"):
            raise ValueError("comparaison attendue, lu " + str(op))
        return ("cmp", op, g, self.expr())

    def cond(self):
        v = self.prend(); self.prend("="); self.prend("true")
        if v not in ("true", "false"):
            raise ValueError("condition inattendue")
        return v == "true"

    def expr(self):
        e = self.terme()
        while self.vu() in ("+", "-"):
            e = (self.prend(), e, self.terme())
        return e

    def terme(self):
        e = self.unaire()
        while self.vu() in ("*", "/"):
            e = (self.prend(), e, self.unaire())
        return e

    def unaire(self):
        if self.vu() == "-":
            self.prend(); return ("neg", self.unaire())
        if self.vu() == "↑":
            self.prend(); return self.unaire()
        e = self.appli()
        while self.vu() == "⁻¹":
            self.prend(); e = ("inv", e)
        return e

    def arg(self):
        if self.vu() == "↑":
            self.prend()
        if self.vu() == "(":
            self.prend(); e = self.expr(); self.prend(")"); return e
        return self.atome()

    def appli(self):
        x = self.vu()
        if x == "max":
            self.prend(); a = self.arg(); return ("max", a, self.arg())
        if x in ("log", "Real.log"):
            self.prend(); return ("log", self.arg())
        if x == "Nat.log":
            self.prend(); self.arg(); self.arg(); return ("id", "Nat.log 3 s")
        if x == "if":
            self.prend(); c = self.cond(); self.prend("then"); a = self.expr(); self.prend("else"); return ("si", c, a, self.expr())
        if x == "(":
            self.prend(); e = self.expr(); self.prend(")"); return e
        return self.atome()

    def atome(self):
        x = self.prend()
        if x is None:
            raise ValueError("fin inattendue")
        if re.fullmatch(r"\d+(\.\d+)?", x):
            return ("num", Fr(x))
        if re.match(r"[A-Za-zϱ_]", x) and x not in ("then", "else", "if", "max"):
            return ("id", x)
        raise ValueError("atome inattendu : " + x)


def lire(texte):
    L = Lecteur(jetons(texte)); p = L.prop()
    if L.vu() is not None:
        raise ValueError("reste non lu : " + " ".join(L.t[L.i:L.i + 8]))
    return p


# les trois écritures où l'exposant de m apparaît dans les buts de la copie
M_SI = (lire("0 < 3 * D.logX / 5 + 2")[3], lire("0 < D.logX / 2")[3])        # if u then 3·X/5 + 2 else X/2
M_HAUT_NU = lire("0 < 3 * D.logX * 5⁻¹ + 2")[3]                               # la même borne haute, après simplification
LOGN = (lire("0 < D.logX / 2 + log D.logB")[3], lire("0 < D.logX * 2⁻¹ + Real.log D.logB")[3])  # l'exposant de log N
NOMS = {"D.logX": "X", "D.logX₁": "X1", "D.logB": "B", "P.c": "c", "D.ϱ": "ϱ"}


def val(e, pt, reg):
    """valeur exacte et forme linéaire (dictionnaire base -> coefficient) de l'expression e au point pt, sous le réglage reg"""
    k = e[0]
    if k == "num":
        return e[1], {"1": e[1]}
    if k == "id":
        n = NOMS[e[1]]; return pt[n], {n: Fr(1)}
    if k == "log":
        n = {"D.logB": "L", "D.logX₁": "l1"}[e[1][1]]; return pt[n], {n: Fr(1)}
    if k == "si":
        if (e[2], e[3]) == M_SI:
            return (reg["haut"](pt), {"M↑": Fr(1)}) if e[1] else (reg["bas"](pt), {"M↓": Fr(1)})
        return val(e[2] if e[1] else e[3], pt, reg)
    if e == M_HAUT_NU:
        return reg["haut"](pt), {"M↑": Fr(1)}
    if reg.get("logN") and e in LOGN:                 # variante : log N suit la longueur de la chaîne
        return reg["bas"](pt) + pt["L"], {"M↓": Fr(1), "L": Fr(1)}
    if k == "neg":
        v, f = val(e[1], pt, reg); return -v, (None if f is None else {b: -q for b, q in f.items()})
    if k == "inv":
        v, f = val(e[1], pt, reg); assert set(f) <= {"1"}; return 1 / v, {"1": 1 / v}
    if k == "max":
        a, b = val(e[1], pt, reg), val(e[2], pt, reg); return a if a[0] >= b[0] else b
    (va, fa), (vb, fb) = val(e[1], pt, reg), val(e[2], pt, reg)
    if k in ("+", "-"):
        s = 1 if k == "+" else -1
        f = None if fa is None or fb is None else {b: fa.get(b, 0) + s * fb.get(b, 0) for b in set(fa) | set(fb)}
        return va + s * vb, f
    if k == "/":
        assert set(fb) <= {"1"}; return va / vb, (None if fa is None else {b: q / vb for b, q in fa.items()})
    if k == "*":
        if fa is not None and set(fa) <= {"1"}:
            return va * vb, (None if fb is None else {b: va * q for b, q in fb.items()})
        if fb is not None and set(fb) <= {"1"}:
            return va * vb, (None if fa is None else {b: vb * q for b, q in fa.items()})
        return va * vb, None
    raise ValueError(k)


def tient(p, pt, reg):
    """la comparaison p est-elle vraie au point pt ? rend aussi les deux côtés"""
    if p[0] == "sip":
        return tient(p[2] if p[1] else p[3], pt, reg)
    g, d = val(p[2], pt, reg), val(p[3], pt, reg)
    return (g[0] < d[0] if p[1] == "<" else g[0] <= d[0]), g, d


# ------------------------------------------------------------------ les points d'essai et les réglages
def points():
    for c, a, b, d, e, l in itertools.product((64, 1000), (1, 3), (1, 2, 100, 10 ** 4), (1, 5), (1, 7, 10 ** 6), (Fr(1, 6), Fr(1, 60))):
        Lg = Fr(10 ** 12 * c * a); X = 100 * Lg * b; X1 = 10 ** 6 * X * d; B = 10 ** 6 * X1 * e
        yield {"c": Fr(c), "L": Lg, "l1": Lg * l, "X": X, "X1": X1, "B": B, "ϱ": Fr(4999)}


PTS = list(points())
FAVORABLE = PTS[0]                                   # X = 100·L : log b aussi grand que l'échelle le permet
LOINTAIN = dict(FAVORABLE, X=FAVORABLE["X"] * 10 ** 6, X1=FAVORABLE["X1"] * 10 ** 6, B=FAVORABLE["B"] * 10 ** 6)
ORIGINE = {"haut": lambda p: p["X"] / 2 + 2, "bas": lambda p: p["X"] / 2}
AFFAIBLI = {"haut": lambda p: 3 * p["X"] / 5 + 2, "bas": lambda p: p["X"] / 2}


def deplace(theta, logN=False):
    return {"haut": lambda p: theta * p["X"] + 2, "bas": lambda p: theta * p["X"], "logN": logN}


def partout(p, reg): return all(tient(p, pt, reg)[0] for pt in PTS)


def critique(p, pt, logN=False):
    """le plus grand θ (entre 0 et 3) pour lequel la comparaison tient au point pt quand m = x^θ des deux côtés"""
    if tient(p, pt, deplace(Fr(3), logN))[0]:
        return None
    a, b = Fr(0), Fr(3)
    if not tient(p, pt, deplace(a, logN))[0]:
        return Fr(0)
    for _ in range(40):
        m = (a + b) / 2
        a, b = (m, b) if tient(p, pt, deplace(m, logN))[0] else (a, m)
    return a


ORDRE = ["M↑", "M↓", "X", "X1", "B", "L", "l1", "c", "1"]


def forme(f):
    if f is None:
        return "(non linéaire)"
    out = []
    for b in ORDRE:
        q = f.get(b, 0)
        if q == 0:
            continue
        n = abs(q); s = str(n.numerator) if n.denominator == 1 else f"{float(n):g}".replace(".", ",")
        t = s if b == "1" else (b if n == 1 else f"{s}·{b}")
        out.append(("− " if q < 0 else "+ ") + t)
    r = " ".join(out) or "0"
    return r[2:] if r.startswith("+ ") else "−" + r[2:]


# ------------------------------------------------------------------ extraction du rapport
def blocs(R):
    """les comparaisons relevées : (position, sonde, déclaration, texte de chaque but affiché)"""
    out = []
    for m in re.finditer(r"^#### (New/\S+?):(\d+):\d+ — sonde (\S+) — (.*?) \(ligne \d+ de la copie\)\nbut affiché :\n(.*?)\nsource \(copie\) :", R, re.S | re.M):
        buts = [b.strip() for b in re.split(r"\n(?=⊢)|^(?=⊢)", m.group(5), flags=re.M)]
        buts = [re.split(r"\n(?=P : Parameters|case )", b[1:])[0].strip() for b in buts if b.startswith("⊢")]
        out.append({"fichier": m.group(1), "ligne": int(m.group(2)), "sonde": m.group(3), "decl": re.sub(r"^(lemma|theorem) ", "", m.group(4)), "buts": buts})
    # la seule erreur de la reconstruction : un appel à preuve explicite ; Lean y affiche la négation du but
    m = re.search(r"error: src/(New/\S+?):(\d+):\d+: `grind` failed\n.*?\nh_5 :\n\s*¬(.*?)\nleft :", R, re.S)
    d = re.search(r"déclaration `(\S+?)`, l'appel `D\.le_of_hasLogBound \(by grind", R).group(1)
    out.append({"fichier": m.group(1), "ligne": int(m.group(2)), "sonde": "preuve explicite", "decl": d, "buts": [m.group(3).strip()]})
    return out


def analyse(R):
    res = []
    for b in blocs(R):
        r = {k: b[k] for k in ("fichier", "ligne", "sonde", "decl")}
        formes = [t for t in b["buts"] if "?m." not in t]
        r["buts"], r["meta"] = len(b["buts"]), len(b["buts"]) - len(formes)
        if not formes:
            r["classe"] = "non relevé"; res.append(r); continue
        assert len(formes) == 1
        p = lire(formes[0])
        r["origine"], r["affaibli"], r["deplace"] = partout(p, ORIGINE), partout(p, AFFAIBLI), partout(p, deplace(Fr(3, 5)))
        _, g, d = tient(p, FAVORABLE, ORIGINE)
        r["petit"], r["grand"] = forme(g[1]), forme(d[1])
        for nom, pt in (("critique", FAVORABLE), ("critique_loin", LOINTAIN)):
            t = critique(p, pt); r[nom] = None if t is None else float(t)
        if g[1] is not None and d[1] is not None:
            pm = lambda f: f.get("M↑", 0) + f.get("M↓", 0)
            r["degre"] = int(pm(g[1]) - pm(d[1]))                             # puissance de m du petit côté, moins celle du grand
            r["marge_L"] = float((d[0] - g[0]) / FAVORABLE["L"])              # marge à l'origine, en multiples de log log b
        if r["meta"]:
            r["classe"] = "chemin changé par la sonde"
        elif b["sonde"] == "of_mem_Icc":
            r["classe"] = "taille dérivée de m"
        elif r["deplace"]:
            r["classe"] = "m comparé à m"
        else:
            r["classe"] = "vraie contrainte"
            if b["sonde"] == "preuve explicite":                              # ici log N figure du petit côté : variante où il suit m
                t = critique(p, FAVORABLE, logN=True); r["critique_logN"] = float(t)
                f2 = tient(p, FAVORABLE, deplace(Fr(1, 2), True))[1][1]
                r["petit_logN"], r["degre_logN"] = forme(f2), int(pm(f2) - pm(d[1]))
        res.append(r)
    return res


if __name__ == "__main__":
    a = sys.argv[1:]; sortie = None
    if "--json" in a:
        i = a.index("--json"); sortie = a[i + 1]; del a[i:i + 2]
    chemin = a[0] if a else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verification", "longueur_de_la_chaine.md")
    res = analyse(open(chemin, encoding="utf-8").read())
    fr = lambda v, n=3: "aucun jusqu'à 3" if v is None else f"{v:.{n}f}".replace(".", ",")
    oui = lambda v: "passe" if v else "cède"
    print("Les comparaisons que l'essai « chaîne plus longue » a fait céder, relues et classées")
    print("Source : verification/longueur_de_la_chaine.md. Notations et modèle : en tête de chaine_tendue.py.")
    print(f"Points d'essai : {len(PTS)}, tous conformes aux conditions d'échelle. Exposant critique : le plus grand θ tel que")
    print("la comparaison passe quand m = x^θ des deux côtés ; « favorable » : X = 100·L ; « lointain » : X un million de fois plus grand.")
    print()
    classes = ["vraie contrainte", "taille dérivée de m", "m comparé à m", "chemin changé par la sonde", "non relevé"]
    for c in classes:
        print(f"  {c:<28}{sum(r['classe'] == c for r in res):>3}")
    print(f"  {'TOTAL':<28}{len(res):>3}")
    for c in classes:
        print(); print("=" * 8, c, "=" * 8)
        for r in (r for r in res if r["classe"] == c):
            print(); print(f"{r['fichier']}:{r['ligne']}  {r['decl']}  [{r['sonde']}]")
            if "origine" not in r:
                print("  but vide dans le rapport : rien à relire"); continue
            if r["meta"]:
                print(f"  {r['buts']} buts affichés, dont {r['meta']} sans exposants (« ?m < ?m ») ; le seul but formé :")
            print(f"  borne d'origine : {oui(r['origine'])} ; borne haute affaiblie : {oui(r['affaibli'])} ; m = x^0,6 des deux côtés : {oui(r['deplace'])}")
            print(f"  petit côté : {r['petit']}")
            print(f"  grand côté : {r['grand']}")
            if "degre" in r:
                print(f"  exposant critique : {fr(r['critique'])} (favorable), {fr(r['critique_loin'], 4)} (lointain) ; marge à l'origine : {fr(r['marge_L'], 2)} × L ; degré en m : {r['degre']}")
            if "critique_logN" in r:
                print(f"  variante où log N suit m (log N ≈ m·log b) : petit côté {r['petit_logN']} ; degré en m : {r['degre_logN']} ; exposant critique {fr(r['critique_logN'])}")
    # les constats de Lean, que la relecture doit redonner
    lus = [r for r in res if "origine" in r and not r["meta"]]
    assert all(r["origine"] and not r["affaibli"] for r in lus), "la relecture ne redonne pas les constats de Lean"
    faux = [r for r in res if r["meta"]]
    assert all(not r["origine"] for r in faux), "le but formé de la sonde déroutée devrait être faux aussi à l'origine"
    print()
    print(f"Contrôle : les {len(lus)} comparaisons relues passent avec la borne d'origine et cèdent avec la borne affaiblie, comme dans Lean.")
    print(f"Le but formé du chemin changé par la sonde est faux même à l'origine : c'était une alternative que la preuve d'origine écartait.")
    print("Ce classement est une lecture, pas une démonstration : il ne dit pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump(res, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
