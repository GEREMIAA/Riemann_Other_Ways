"""liens_des_cases.py : les écarts des jumeaux, des cousins et de l'écart 6 se suivent-ils, ou est-ce un mirage ?

phrase_ecarts.py mesure, sur les fins de case du grand crible (au-delà de 10^6), la corrélation entre les trois écarts à leur vraie
échelle, n_h(x) = D_h(x) ln x / racine(x). Ce programme reprend les mêmes cases et pose trois questions.

 1. Les accroissements. D'une fin de case à la suivante, de combien D_h a-t-il bougé ? On divise par la racine du nombre de paires
    attendu dans la case (l'écart-type d'un tirage au hasard). On regarde la variance de ces accroissements et leurs corrélations
    d'un écart à l'autre : c'est là que se verrait un vrai lien, case après case.
 2. Les niveaux. Deux marches au hasard indépendantes montrent souvent une forte corrélation entre leurs niveaux (Yule, 1926).
    Épreuve : on garde les accroissements de chaque écart, à leur place, mais on tire leur signe à pile ou face. Les trois marches
    n'ont alors plus aucun lien. On refait la corrélation des niveaux, vingt mille fois.
 3. Le verdict : la corrélation observée sort-elle de ce que donne le tirage ?

usage : python liens_des_cases.py phrase_ecarts_morceau_a.txt phrase_ecarts_morceau_b.txt ... [--json f.json]      (à côté de phrase_ecarts.py)
"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import phrase_ecarts as E

TIRAGES = 20000
G1, G2 = 0.21132486540518711775, 0.78867513459481288225
COUPLES = ((2, 4), (2, 6), (4, 6))
NOM = {2: "jumeaux", 4: "cousins", 6: "écart 6"}


def li2(a, b, n=8):
    """intégrale de dt / ln² t de a à b"""
    h = (b - a) / n; s = 0.0
    for j in range(n):
        x0 = a + j * h
        s += 1 / math.log(x0 + G1 * h) ** 2 + 1 / math.log(x0 + G2 * h) ** 2
    return 0.5 * h * s


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def dit(*a):
    print(*a)


if __name__ == "__main__":
    noms = [a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".json")]
    morceaux = []
    for nom in noms:
        morceaux += E.lire(nom)
    cases = {h: {} for h in E.ECARTS}                       # les cases recollées : la fin de case est celle du dernier morceau qui la touche
    for m in morceaux:
        for h in E.ECARTS:
            for b, v in m["cases"][str(h)].items():
                cases[h][b] = {"fin": v["fin"], "xfin": v["xfin"]}
    bs = [b for b in sorted(set(cases[2]) & set(cases[4]) & set(cases[6])) if b >= 2 * E.PAR_DECADE]
    assert bs == list(range(bs[0], bs[-1] + 1))
    X = max(m["B"] for m in morceaux); nX = round(math.log10(X)); assert X == 10 ** nX
    S = {h: float(E.S[h]) for h in E.ECARTS}
    D = {h: np.array([cases[h][b]["fin"] for b in bs]) for h in E.ECARTS}
    x = {h: np.array([float(cases[h][b]["xfin"]) for b in bs]) for h in E.ECARTS}
    w = {h: np.log(x[h]) / np.sqrt(x[h]) for h in E.ECARTS}
    n = {h: D[h] * w[h] for h in E.ECARTS}
    B = {"X": X, "cases": len(bs)}
    dit(f"LES TROIS ÉCARTS SE SUIVENT-ILS ?   {len(bs)} fins de case, de 10^6 à 10^{nX} (cases de {1 / E.PAR_DECADE} en log10 x : chacune couvre {100 * (10 ** (1 / E.PAR_DECADE) - 1):.2f} % de x)")
    dit("")
    dit("1. LES NIVEAUX : corrélation des n_h(x) = D_h(x) ln x / racine(x), relevés en fin de case")
    niv = {c: corr(n[c[0]], n[c[1]]) for c in COUPLES}
    dit("   " + " ; ".join(f"{NOM[a]} et {NOM[b]} : {niv[(a, b)]:+.3f}" for a, b in COUPLES))
    B["niveaux"] = {f"{a}-{b}": niv[(a, b)] for a, b in COUPLES}

    dit("")
    dit("2. LES ACCROISSEMENTS d'une fin de case à la suivante, divisés par la racine du nombre de paires attendu")
    z = {}
    for h in E.ECARTS:
        mu = np.array([S[h] * li2(x[h][i], x[h][i + 1]) for i in range(len(bs) - 1)])
        z[h] = np.diff(D[h]) / np.sqrt(mu)
    dec = 4 + np.array(bs[1:]) / E.PAR_DECADE
    dit("   décade            cases    variance (1 pour un tirage au hasard)       corrélation des accroissements")
    dit("                              jumeaux  cousins  écart 6                  jum.-cou.  jum.-éc. 6  cou.-éc. 6")
    B["accroissements"] = {"decades": []}
    for d in range(6, nX):
        k = (dec >= d) & (dec < d + 1)
        var = {h: float(z[h][k].var()) for h in E.ECARTS}; co = {c: corr(z[c[0]][k], z[c[1]][k]) for c in COUPLES}
        dit(f"   10^{d:<2d} à 10^{d + 1:<2d}   {int(k.sum()):6d}     {var[2]:.3f}    {var[4]:.3f}    {var[6]:.3f}                    {co[(2, 4)]:+.3f}     {co[(2, 6)]:+.3f}      {co[(4, 6)]:+.3f}")
        B["accroissements"]["decades"].append({"n": d, "cases": int(k.sum()), "variance": {str(h): var[h] for h in E.ECARTS}, "correlation": {f"{a}-{b}": co[(a, b)] for a, b in COUPLES}})
    var = {h: float(z[h].var()) for h in E.ECARTS}; co = {c: corr(z[c[0]], z[c[1]]) for c in COUPLES}; et = 1 / math.sqrt(len(dec))
    dit(f"   ensemble         {len(dec):6d}     {var[2]:.3f}    {var[4]:.3f}    {var[6]:.3f}                    {co[(2, 4)]:+.3f}     {co[(2, 6)]:+.3f}      {co[(4, 6)]:+.3f}     (erreur type des corrélations : {et:.3f})")
    auto = {h: corr(z[h][:-1], z[h][1:]) for h in E.ECARTS}
    dit("   d'une case à la suivante, les accroissements d'un même écart sont presque indépendants : corrélation " + ", ".join(f"{auto[h]:+.3f}" for h in E.ECARTS))
    B["accroissements"].update({"variance": {str(h): var[h] for h in E.ECARTS}, "correlation": {f"{a}-{b}": co[(a, b)] for a, b in COUPLES}, "erreur_type": et,
                                "autocorrelation": {str(h): auto[h] for h in E.ECARTS}, "nombre": len(dec)})

    dit("")
    dit(f"3. L'ÉPREUVE : mêmes accroissements, signes tirés à pile ou face ({TIRAGES} tirages, même point de départ en 10^6)")
    rng = np.random.default_rng(20261205)
    dD = {h: np.diff(D[h]) for h in E.ECARTS}
    tir = {c: np.empty(TIRAGES) for c in COUPLES}
    lot = 1000
    for t0 in range(0, TIRAGES, lot):
        s = {}
        for h in E.ECARTS:
            sg = rng.choice([-1.0, 1.0], size=(lot, len(dD[h])))
            niveaux = (D[h][0] + np.concatenate([np.zeros((lot, 1)), np.cumsum(sg * dD[h], axis=1)], axis=1)) * w[h]
            s[h] = niveaux - niveaux.mean(axis=1, keepdims=True)
        for a, b in COUPLES:
            tir[(a, b)][t0:t0 + lot] = (s[a] * s[b]).sum(axis=1) / np.sqrt((s[a] ** 2).sum(axis=1) * (s[b] ** 2).sum(axis=1))
    B["epreuve"] = {"tirages": TIRAGES, "couples": {}}
    for c in COUPLES:
        v = tir[c]; q05, q50, q95 = (float(np.quantile(v, q)) for q in (0.05, 0.5, 0.95)); part = float(np.mean(np.abs(v) >= abs(niv[c])))
        dit(f"   {NOM[c[0]]} et {NOM[c[1]]} : 9 tirages sur 10 entre {q05:+.2f} et {q95:+.2f} (médiane {q50:+.2f}, écart-type {v.std():.2f}) ;"
            f" aussi loin de zéro que la valeur observée ({niv[c]:+.2f}) : {100 * part:.1f} % des tirages")
        B["epreuve"]["couples"][f"{c[0]}-{c[1]}"] = {"q05": q05, "q50": q50, "q95": q95, "ecart_type": float(v.std()), "part": part,
                                                    "histogramme": [int(k) for k in np.histogram(v, bins=40, range=(-1, 1))[0]]}
    plus_forte = max(abs(v) for v in niv.values())
    une = float(np.mean(np.maximum.reduce([np.abs(tir[c]) for c in COUPLES]) >= plus_forte))
    dit(f"   au moins une des trois corrélations aussi forte que la plus forte observée ({plus_forte:.2f}) : {100 * une:.1f} % des tirages")
    B["epreuve"]["au_moins_une"] = une; B["epreuve"]["plus_forte"] = plus_forte
    dit("")
    dit("4. VERDICT")
    dit(f"   La corrélation des niveaux ({max(niv.values()):+.2f} au plus) ne se retrouve pas dans les accroissements ({max(co.values()):+.2f} au plus) ; des marches sans aucun lien")
    dit(f"   en donnent d'aussi fortes une fois sur {round(1 / une)}. Ce n'est donc pas une loi. Le petit lien qui reste dans les accroissements est étudié par liens_entre_ecarts.py.")
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
