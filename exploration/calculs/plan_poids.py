#!/usr/bin/env python3
"""plan_poids.py : où est le poids de la preuve, d'après le rapport verification/plan_des_auteurs.md

Le rapport donne, pour la version courte de la preuve (dépôt lsernau/grh-lean, dossier grh-compact),
le nombre de fichiers et de lignes de code de chaque sous-dossier de New (l'argument neuf) et de Lib (le fond).
Le guide des auteurs, recopié dans le même rapport, dit à quel théorème « servent surtout » les dossiers de New.
Ce programme relit les deux, contrôle les totaux, et range les lignes de code par théorème.

usage : python plan_poids.py [plan_des_auteurs.md] [--json sortie.json]
Sans argument, il lit ../verification/plan_des_auteurs.md. La sortie publiée est plan_poids.txt.
Compter des lignes n'est pas peser des idées : ce tableau dit où est le texte, pas où est la difficulté."""
import sys, os, re, json


def tableau(R, debut, fin):
    d = {}
    for l in R[R.index(debut):R.index(fin)].split("\n"):
        p = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(p) >= 4 and p[1].isdigit():
            d[p[0]] = {"fichiers": int(p[1]), "lignes": int(p[2]), "code": int(p[3])}
    return d


def lire(chemin):
    R = open(chemin, encoding="utf-8").read()
    New = tableau(R, "### Étape 2.3 : regroupement de New par sous-dossier de premier niveau", "### Étape 2.4 : `Lib`")
    Lib = tableau(R, "#### Étape 2.4 : Lib, regroupement par sous-dossier de premier niveau", "### Étape 2.5")
    for T in (New, Lib):                      # chaque tableau du rapport finit par une ligne TOTAL : on la recalcule
        for k in ("fichiers", "lignes", "code"):
            assert sum(v[k] for n, v in T.items() if n != "TOTAL") == T["TOTAL"][k], k
    # la phrase du guide (grh-compact/GUIDE.md, section 2) qui range les dossiers sous les trois théorèmes
    m = re.search(r"The other folders serve mainly A \((.*?)\), B \((.*?)\) and C \((.*?); for the twists, (.*?) and (\w+)\)\.", R)
    assert m, "phrase du guide introuvable"
    parts = [("A", "Théorème A : des formes courtes", m.group(1).split(", ")),
             ("B", "Théorème B : assez de formes", m.group(2).split(", ")),
             ("C", "Théorème C : la minoration", m.group(3).split(", ")),
             ("C_torsions", "Théorème C : une torsion par nombre premier", m.group(4).split(", ") + [m.group(5)]),
             ("assemblage", "Assemblage, données, critère", ["(racine)", "Endgame", "Data"])]
    # le guide dit de lire d'abord Main (la racine), Endgame, puis les définitions de Data : c'est la dernière ligne
    assert "Read `src/New` in this order: Main; Endgame; then the definitions in Data" in R
    assert sorted(sum((p[2] for p in parts), [])) == sorted(n for n in New if n != "TOTAL"), "un dossier de New n'est rangé nulle part, ou l'est deux fois"
    P = {c: {"nom": nom, "dossiers": ds, "fichiers": sum(New[n]["fichiers"] for n in ds), "code": sum(New[n]["code"] for n in ds)} for c, nom, ds in parts}
    assert sum(v["code"] for v in P.values()) == New["TOTAL"]["code"] and sum(v["fichiers"] for v in P.values()) == New["TOTAL"]["fichiers"]
    # les deux fichiers que le dossier a regardés de près : le critère de Landau et la définition de l'erreur
    crit = {}
    for f in ("OneSidedCriterion", "PrimeError"):
        m = re.search(r"\| `New/Endgame/" + f + r"\.lean` \| (\d+) \| (\d+) \|", R)
        crit[f] = int(m.group(2))
    crit["code"] = crit["OneSidedCriterion"] + crit["PrimeError"]
    return {"New": New, "Lib": Lib, "parts": P, "critere": crit}


if __name__ == "__main__":
    a = [x for x in sys.argv[1:]]
    sortie = None
    if "--json" in a:
        i = a.index("--json"); sortie = a[i + 1]; del a[i:i + 2]
    chemin = a[0] if a else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verification", "plan_des_auteurs.md")
    M = lire(chemin)
    New, Lib, P = M["New"], M["Lib"], M["parts"]
    ent = lambda n: f"{n:,}".replace(",", " ")
    pc = lambda v, tot: f"{100 * v / tot:.0f} %"
    print("Où est le poids de la preuve (version courte, dépôt lsernau/grh-lean, dossier grh-compact)")
    print("Source : verification/plan_des_auteurs.md. Lignes de code = lignes ni vides ni de commentaire, comptées par le rapport.")
    print()
    print(f"L'argument neuf (New) : {ent(New['TOTAL']['fichiers'])} fichiers, {ent(New['TOTAL']['code'])} lignes de code")
    print(f"  {'partie':<46}{'fichiers':>9}{'code':>8}{'part':>7}   dossiers")
    for c, v in P.items():
        print(f"  {v['nom']:<46}{v['fichiers']:>9}{ent(v['code']):>8}{pc(v['code'], New['TOTAL']['code']):>7}   {', '.join(v['dossiers'])}")
    c = M["critere"]
    print(f"  dont le critère de Landau ({c['OneSidedCriterion']} lignes) et la définition de l'erreur ({c['PrimeError']} lignes) : {c['code']} lignes,"
          f" soit {100 * c['code'] / New['TOTAL']['code']:.1f} % du neuf".replace(".", ","))
    print(f"  le théorème B pèse {P['B']['code'] / c['code']:.0f} fois ces {c['code']} lignes")
    print()
    print(f"Le fond (Lib) : {ent(Lib['TOTAL']['fichiers'])} fichiers, {ent(Lib['TOTAL']['code'])} lignes de code")
    print(f"  {'dossier':<46}{'fichiers':>9}{'code':>8}{'part':>7}")
    for n in sorted((n for n in Lib if n != "TOTAL"), key=lambda n: -Lib[n]["code"]):
        print(f"  {n:<46}{Lib[n]['fichiers']:>9}{ent(Lib[n]['code']):>8}{pc(Lib[n]['code'], Lib['TOTAL']['code']):>7}")
    print()
    print("Le rangement des dossiers de New sous A, B et C est celui du guide des auteurs, qui dit « servent surtout à ».")
    print("Compter des lignes n'est pas peser des idées.")
    if sortie:
        json.dump(M, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
