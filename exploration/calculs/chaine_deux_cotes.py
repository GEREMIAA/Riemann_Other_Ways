#!/usr/bin/env python3
"""chaine_deux_cotes.py : les deux essais sur la longueur de la chaîne, recoupés, et les grandeurs que Lean compare

Suite de chaine_tendue.py, dont ce programme reprend la lecture des expressions de Lean et le modèle
(voir l'en-tête de chaine_tendue.py pour les notations X, X1, B, L, l1, c, M↑, M↓ et pour les limites).

Il lit deux rapports :
  verification/longueur_de_la_chaine.md   l'essai « borne haute » : le calcul des grandeurs ne sait plus que m ≤ e²·x^(3/5) ;
  verification/les_cinq_comparaisons.md   ce que Lean compare aux endroits relevés (les grandeurs F et G, dans le dossier
                                          vérifié), le but qui manquait au premier rapport, et l'essai « borne basse » :
                                          le calcul des grandeurs ne sait plus que m ≥ x^(2/5).
Et il fait quatre choses :
  1. il classe le but qui manquait, comme chaine_tendue.py classe les autres ;
  2. pour chaque vraie contrainte de la borne haute, il retrouve dans le second rapport l'application de la règle de
     comparaison qui lui correspond (mêmes exposants, évalués en arithmétique exacte), et recopie les deux grandeurs
     que Lean y compare ;
  3. il classe les signalements de l'essai « borne basse », avec le plus PETIT θ pour lequel chaque comparaison tient
     quand m = x^θ des deux côtés ;
  4. il recoupe les deux essais : une comparaison de m à lui-même doit céder dans les deux, une vraie contrainte dans un seul.

usage : python chaine_deux_cotes.py [longueur_de_la_chaine.md les_cinq_comparaisons.md] [--json sortie.json]
Sans argument, il lit les deux rapports dans ../verification/. La sortie publiée est chaine_deux_cotes.txt.
Ce n'est pas une démonstration : c'est un contrôle de lecture, qui doit redonner les constats de Lean."""
import sys, os, re, json
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct                                          # la lecture des expressions, les points d'essai, le classement du premier essai

# l'exposant de m dans les buts de l'essai « borne basse » : if u then X/2 + 2 else 2·X/5
M_SI_BAS = (ct.lire("0 < D.logX / 2 + 2")[3], ct.lire("0 < 2 * D.logX / 5")[3])
AFFAIBLI_BAS = {"haut": lambda p: p["X"] / 2 + 2, "bas": lambda p: 2 * p["X"] / 5}
ct.NOMS["Nat.log 3 s"] = "s3"                                        # ⌊log₃ s⌋ : n'apparaît que multiplié par zéro
for _pt in ct.PTS + [ct.LOINTAIN]:
    _pt["s3"] = Fr(30)
MAGNITUDES = "New/Data/Magnitudes.lean"                              # ses lignes sont décalées dans les copies : +2 (premier essai), +7 (second)
fr = lambda v, n=3: "aucun" if v is None else f"{v:.{n}f}".replace(".", ",")
oui = lambda v: "passe" if v else "cède"


def marques(R):
    """les signalements d'une sonde : position, sonde, déclaration, texte de chaque but affiché"""
    out = []
    for m in re.finditer(r"^#### (New/\S+?):(\d+):\d+ — sonde (\S+) — (.*?) \(ligne \d+ de la copie\)\nbut affiché :\n(.*?)\nsource \(copie\) :", R, re.S | re.M):
        buts = [b.strip() for b in re.split(r"\n(?=⊢)|^(?=⊢)", m.group(5), flags=re.M)]
        buts = [re.split(r"\n(?=P : Parameters|case )", b[1:])[0].strip() for b in buts if b.startswith("⊢")]
        out.append({"fichier": m.group(1), "ligne": int(m.group(2)), "sonde": m.group(3), "decl": re.sub(r"^(lemma|theorem) ", "", m.group(4)), "buts": buts})
    return out


def position(r, decalage):
    """(fichier, ligne dans le dossier vérifié)"""
    return (r["fichier"], r["ligne"] - (decalage if r["fichier"] == MAGNITUDES else 0))


def but_manquant(R2):
    m = re.search(r"=== essai_chaine_passe2\.log\n.*?info: src/(New/Rows/LineArithmetic\.lean):(\d+):\d+: P : Parameters\nD : Data P\n⊢ (.*?)\ntotal : 2 message\(s\)", R2, re.S)
    return {"fichier": m.group(1), "ligne": int(m.group(2)), "sonde": "le_of_hasLogBound", "decl": "Data.lineMultiplier_integral_and_small", "buts": [m.group(3).strip()]}


def applications(R2):
    """les applications des règles de comparaison recopiées à l'étape 1 : déclaration -> liste (règle, F, G, l, l')"""
    out = {}
    for bloc in re.finditer(r"^@@DECL (\S+) : (\d+) applications, dont (\d+) avec l'instance de m.*?\n(.*?)\n@@CONSTS_NEW", R2, re.S | re.M):
        apps = []
        for a in re.split(r"^@@APP ", bloc.group(4), flags=re.M)[1:]:
            tete, reste = a.split("\n", 1)
            ch = re.split(r"^  (F |G |l |l') = \((\d+) car\.(?:, coupé à \d+)?\) ", reste, flags=re.M)
            d = {"regle": tete.split("\t")[0]}
            for k in range(1, len(ch), 3):
                d[ch[k].strip()] = ch[k + 2].rstrip()
                d["long_" + ch[k].strip()] = int(ch[k + 1])
            apps.append(d)
        assert len(apps) == int(bloc.group(3)), bloc.group(1)
        out[bloc.group(1)] = {"total": int(bloc.group(2)), "apps": apps}
    return out


def exposant(texte):
    """l'expression d'un exposant recopié par #comparaisons, lue comme celles des buts"""
    return ct.lire("0 < (" + texte.replace("↑(1, 0).1", "1") + ")")[3]


def debut(texte, n=400):
    """le début d'une expression, sans espaces ni parenthèses, dans l'écriture du dossier vérifié"""
    t = re.sub(r"[\s()]+", "", texte.replace("Real.log", "log"))
    for u in ("true", "false"):
        t = t.replace(f"if{u}=truethen3*D.logX/5+2elseD.logX/2", f"D.logX/2+if{u}=truethen2else0")
    return t[:n]


def application_de(prop, texte_but, apps):
    """parmi les applications recopiées, celle dont les exposants sont ceux du but (à la borne d'origine)"""
    pts = ct.PTS[::16]
    cote = lambda i: [ct.tient(prop, pt, ct.ORIGINE)[i][0] for pt in pts]
    vaut = lambda texte: [ct.val(exposant(texte), pt, ct.ORIGINE)[0] for pt in pts]
    memes = [a for a in apps if vaut(a["l'"]) == cote(2)]
    if len(memes) > 1 and all(a["long_l"] <= 1500 for a in memes):  # même grand côté, petits côtés recopiés en entier : on les évalue
        memes = [a for a in memes if vaut(a["l"]) == cote(1)]
    elif len(memes) > 1:                                            # petits côtés coupés : on départage par leur début
        g = debut(texte_but.rsplit(" <\n", 1)[0])
        memes = [a for a in memes if debut(a["l"])[:len(g)] == g[:len(debut(a["l"]))]]
    assert len(memes) == 1, (len(memes), [a["F"][:40] for a in memes])
    return memes[0]


def sans_arrondi(p, log_arrondi):
    """le plus grand θ pour lequel le but p tiendrait si, dans chaque terme en m², l'un des deux m était remplacé
    par la grandeur que la preuve a majorée par m (log_arrondi : l'exposant que Lean lui connaît)"""
    origine = ct.val

    def val2(e, pt, reg):
        if e[0] == "*" and e[1] == ("num", Fr(2)) and e[2][0] == "si" and (e[2][2], e[2][3]) == ct.M_SI:
            return origine(e[2], pt, reg)[0] + origine(log_arrondi, pt, ct.ORIGINE)[0], None
        return origine(e, pt, reg)
    ct.val = val2
    try:
        return [ct.critique(p, pt) for pt in (ct.FAVORABLE, ct.LOINTAIN)]
    finally:
        ct.val = origine


def critique_bas(p, pt):
    """le plus petit θ (entre 0 et 3) pour lequel la comparaison tient au point pt quand m = x^θ des deux côtés"""
    if ct.tient(p, pt, ct.deplace(Fr(0)))[0]:
        return None
    a, b = Fr(0), Fr(3)
    assert ct.tient(p, pt, ct.deplace(b))[0]
    for _ in range(40):
        m = (a + b) / 2
        a, b = (a, m) if ct.tient(p, pt, ct.deplace(m))[0] else (m, b)
    return b


def classe_bas(b):
    """un signalement de l'essai « borne basse »"""
    r = {k: b[k] for k in ("fichier", "ligne", "sonde", "decl")}
    assert len(b["buts"]) == 1 and "?m." not in b["buts"][0]
    p = ct.lire(b["buts"][0])
    r["origine"], r["affaibli"], r["deplace"] = ct.partout(p, ct.ORIGINE), ct.partout(p, AFFAIBLI_BAS), ct.partout(p, ct.deplace(Fr(2, 5)))
    _, g, d = ct.tient(p, ct.FAVORABLE, ct.ORIGINE)
    r["petit"], r["grand"] = ct.forme(g[1]), ct.forme(d[1])
    if not r["origine"]:
        r["classe"] = "chemin changé par la sonde"
        return r
    for nom, pt in (("critique", ct.FAVORABLE), ("critique_loin", ct.LOINTAIN)):
        t = critique_bas(p, pt); r[nom] = None if t is None else float(t)
    r["classe"] = "taille dérivée de m" if b["sonde"] == "of_mem_Icc" else ("m comparé à m" if r["deplace"] else "vraie contrainte")
    return r


if __name__ == "__main__":
    a = sys.argv[1:]; sortie = None
    if "--json" in a:
        i = a.index("--json"); sortie = a[i + 1]; del a[i:i + 2]
    V = os.path.join(ICI, "..", "verification")
    c1, c2 = a if a else (os.path.join(V, "longueur_de_la_chaine.md"), os.path.join(V, "les_cinq_comparaisons.md"))
    R1, R2 = open(c1, encoding="utf-8").read(), open(c2, encoding="utf-8").read()

    # ---------------------------------------------------------------- 1. l'essai « borne haute », complété par le but manquant
    haut = [r for r in ct.analyse(R1) if r["classe"] != "non relevé"]
    blocs1 = {(b["fichier"], b["ligne"]): b for b in ct.blocs(R1)}
    bm = but_manquant(R2); pm = ct.lire(bm["buts"][0])
    r6 = {k: bm[k] for k in ("fichier", "ligne", "sonde", "decl")}
    r6["origine"], r6["affaibli"], r6["deplace"] = ct.partout(pm, ct.ORIGINE), ct.partout(pm, ct.AFFAIBLI), ct.partout(pm, ct.deplace(Fr(3, 5)))
    _, g, d = ct.tient(pm, ct.FAVORABLE, ct.ORIGINE)
    som = lambda f: f.get("M↑", 0) + f.get("M↓", 0)
    r6.update(petit=ct.forme(g[1]), grand=ct.forme(d[1]), degre=int(som(g[1]) - som(d[1])), marge_L=float((d[0] - g[0]) / ct.FAVORABLE["L"]),
              critique=float(ct.critique(pm, ct.FAVORABLE)), critique_loin=float(ct.critique(pm, ct.LOINTAIN)), meta=0, retrouve=True)
    r6["classe"] = "m comparé à m" if r6["deplace"] else "vraie contrainte"
    haut.append(r6)
    classes = ["vraie contrainte", "taille dérivée de m", "m comparé à m", "chemin changé par la sonde"]
    print("Les deux essais sur la longueur de la chaîne, recoupés")
    print("Sources : verification/longueur_de_la_chaine.md et verification/les_cinq_comparaisons.md. Notations : en tête de chaine_tendue.py.")
    print()
    print("1. L'ESSAI « BORNE HAUTE » (m ≤ e²·x^0,6 au lieu de m ≤ e²·√x), avec le but qui manquait")
    for c in classes:
        print(f"  {c:<28}{sum(r['classe'] == c for r in haut):>3}")
    print(f"  {'TOTAL':<28}{len(haut):>3}")
    print()
    print(f"  le but retrouvé : {r6['fichier']}:{r6['ligne']}  {r6['decl']}")
    print(f"    borne d'origine : {oui(r6['origine'])} ; borne haute affaiblie : {oui(r6['affaibli'])} ; m = x^0,6 des deux côtés : {oui(r6['deplace'])}")
    print(f"    petit côté : {r6['petit']}")
    print(f"    grand côté : {r6['grand']}")
    print(f"    exposant critique : {fr(r6['critique'])} (favorable), {fr(r6['critique_loin'], 4)} (lointain) ; marge à l'origine : {fr(r6['marge_L'], 2)} × L ; degré en m : {r6['degre']}")
    print(f"    classe : {r6['classe']}")

    # ---------------------------------------------------------------- 2. ce que Lean compare, pour chaque vraie contrainte
    A = applications(R2)
    vraies = [r for r in haut if r["classe"] == "vraie contrainte"]
    print()
    print("2. CE QUE LEAN COMPARE, pour chaque vraie contrainte de la borne haute")
    print("   (l'application retrouvée dans le dossier vérifié a les mêmes exposants que le but de la copie, à la borne d'origine)")
    for r in vraies:
        cle = (r["fichier"], r["ligne"])
        if r is r6:
            p, texte = pm, bm["buts"][0]
        else:
            b = blocs1[cle]; p = ct.lire(b["buts"][0]); texte = None if b["sonde"] == "preuve explicite" else b["buts"][0]
        nom = next(n for n in A if n.split(".")[-1] == r["decl"].split(".")[-1])
        app = application_de(p, texte, A[nom]["apps"])
        r.update(nom=nom, regle=app["regle"], F=app["F"], G=app["G"], applications=A[nom]["total"], avec_m=len(A[nom]["apps"]))
        print()
        print(f"  {r['fichier']}:{r['ligne']}  {nom}  [{app['regle'].split('.')[-1]} ; {A[nom]['total']} applications dans la preuve, dont {len(A[nom]['apps'])} avec l'instance de m]")
        print(f"    exposant critique : {fr(r['critique'])} (favorable) ; degré en m : {r['degre']}")
        print("    F = " + app["F"].replace("\n", "\n        "))
        print("    G = " + app["G"].replace("\n", "\n        "))
        autres = [x for x in A[nom]["apps"] if x["G"] == "↑D.m" and x is not app]
        if nom == "Data.weylNormSq_Bmu_le":                         # dans la même preuve, une grandeur est majorée par m : d'où le second m
            assert len(autres) == 1 and 3 == sum(1 for _ in re.finditer(r"↑D\.m \^ 2", app["F"]))
            e = exposant(autres[0]["l"]); v = ct.val(e, ct.FAVORABLE, ct.ORIGINE)
            t = sans_arrondi(p, e)
            r.update(arrondi_F=autres[0]["F"], arrondi_exposant=ct.forme(v[1]), critique_sans_arrondi=float(t[0]), critique_sans_arrondi_loin=float(t[1]))
            print("    dans la même preuve, Lean compare aussi :  F = " + autres[0]["F"] + "   G = ↑D.m")
            print(f"      exposant que Lean connaît à ce F : {r['arrondi_exposant']} ; les trois termes en m² de la comparaison ci-dessus sont m fois ce F, majoré par m")
            print(f"      si ce F gardait son exposant au lieu d'être majoré par m : exposant critique {fr(r['critique_sans_arrondi'])} (favorable), {fr(r['critique_sans_arrondi_loin'], 4)} (lointain)")
    assert len(vraies) == 6 and all(r["degre"] >= 1 for r in vraies)

    # ---------------------------------------------------------------- 3. l'essai « borne basse »
    ct.M_SI = M_SI_BAS                                              # à partir d'ici, les buts lus sont ceux du second essai
    bas = [classe_bas(b) for b in marques(R2)]
    print()
    print("3. L'ESSAI « BORNE BASSE » (m ≥ x^0,4 au lieu de m ≥ √x)")
    for c in classes:
        print(f"  {c:<28}{sum(r['classe'] == c for r in bas):>3}")
    print(f"  {'TOTAL':<28}{len(bas):>3}   (plus une erreur, à un appel à preuve explicite : New/Main.lean, ligne 167, dont le but n'est pas affiché)")
    for c in classes:
        print(); print("  ---", c, "---")
        for r in (r for r in bas if r["classe"] == c):
            print(f"  {r['fichier']}:{r['ligne']}  {r['decl']}  [{r['sonde']}]")
            if c == "chemin changé par la sonde":
                print("    ce but est faux même à la borne d'origine : c'est une alternative que la preuve d'origine écartait")
                continue
            print(f"    borne d'origine : {oui(r['origine'])} ; borne basse affaiblie : {oui(r['affaibli'])} ; m = x^0,4 des deux côtés : {oui(r['deplace'])}")
            print(f"    petit côté : {r['petit']}")
            print(f"    grand côté : {r['grand']}")
            print(f"    plus petit exposant qui tient : {fr(r['critique'])} (favorable), {fr(r['critique_loin'], 4)} (lointain)")
    lus = [r for r in bas if r["classe"] != "chemin changé par la sonde"]
    assert all(r["origine"] and not r["affaibli"] for r in lus), "la relecture ne redonne pas les constats de Lean"

    # ---------------------------------------------------------------- 4. le recoupement des deux essais
    ens = lambda L, c, dec: {position(r, dec) for r in L if r["classe"] == c}
    print()
    print("4. LE RECOUPEMENT")
    for c in ("taille dérivée de m", "m comparé à m", "chemin changé par la sonde"):
        h, b = ens(haut, c, 2), ens(bas, c, 7)
        assert h == b, (c, h ^ b)
        print(f"  {c} : {'le même endroit' if len(h) == 1 else f'les mêmes {len(h)} endroits'} dans les deux essais")
    vh, vb = ens(haut, "vraie contrainte", 2), ens(bas, "vraie contrainte", 7)
    assert not (vh & vb) and not (vh & {position(r, 7) for r in bas}) and not (vb & {position(r, 2) for r in haut})
    print(f"  vraie contrainte : {len(vh)} endroits dans l'essai « borne haute », {len(vb)} dans l'essai « borne basse », aucun en commun")
    print()
    print(f"Contrôle : les {len(lus)} comparaisons relues du second essai passent avec la borne d'origine et cèdent avec la borne affaiblie, comme dans Lean.")
    print("Le classement par le calcul et le recoupement par Lean disent la même chose : ce qui cède dans les deux essais compare m à lui-même.")
    print("Ce classement est une lecture, pas une démonstration : il ne dit pas pourquoi le ½ est le bon exposant.")
    if sortie:
        json.dump({"haut": haut, "bas": bas}, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
