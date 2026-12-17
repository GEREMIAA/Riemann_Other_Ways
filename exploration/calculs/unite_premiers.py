#!/usr/bin/env python3
"""unite_premiers.py : le premier barreau de l'échelle. L'unité de hasard des nombres premiers seuls (k = 1), mesurée avec les comptes
de unite_ecarts.c, à côté de ce que donne l'hypothèse de Riemann.

Pour les paires, les triplets et les quadruplets, unite_limite.py ne connaît que la limite d'un modèle (une conjecture). Pour les
nombres premiers seuls, on en sait plus : l'hypothèse de Riemann donne la taille de pi(x) - li(x). Posons
        y(x) = (pi(x) - li(x)) ln x / racine(x).
Sous l'hypothèse de Riemann :
    - y(x) = - li(racine(x)) ln x / (2 racine(x)) - somme sur les zéros de x^(i gamma) / rho + des termes plus petits ;
      le premier terme vaut - (1 + 2/ln x + ...) : c'est le biais de Tchebychev (pi(x) est le plus souvent sous li(x)) ;
    - la somme sur les zéros oscille autour de 0, et son carré vaut en moyenne (sur une échelle logarithmique) la somme des
      1/|rho|^2, c'est-à-dire 2 + gamma - ln 4 pi = 0,0462 si tous les zéros sont simples (Cramér, 1922) ;
    - |pi(x) - li(x)| < racine(x) ln x / (8 pi) dès que x >= 2657 (Schoenfeld, 1976).
L'unité de hasard (un tirage au hasard : 1) est la racine de (pi(x) - li(x))^2 / li(x) : elle vaut donc à peu près
racine((1 + 0,046) / ln x), et tend vers zéro. C'est le barreau k = 1 de la formule 1 - 1/k! = 0.

STATUT (17 décembre 2026) : une démonstration formelle de l'hypothèse de Riemann a été publiée le 20 novembre 2026 (L. Alpöge, avec
Claude) et vérifiée par plusieurs programmes indépendants ; elle n'a pas encore été lue en entier par des mathématiciens. Si elle
tient, ce qui précède est un théorème. Ce programme ne vérifie rien de cette démonstration : il compare des comptes à des formules.
Le modèle de Hardy et Littlewood, lui, se trompe ici : il donne pour k = 1 variance / moyenne = - (gamma + ln 2 pi) / ln x, une variance négative.

usage : python unite_premiers.py [--json f.json]   (à côté de unite_de_hasard.py, des fichiers de unite_ecarts.c, et de zeros150.json
        deux dossiers plus haut)
"""
import sys, os, math, json
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np

GAMMA = 0.5772156649015329


def li(x):
    """logarithme intégral (valeur principale, de 0 à x) : gamma + ln ln x + somme des (ln x)^n / (n n!)"""
    u = math.log(x); t = 1.0; s = []
    for n in range(1, 400):
        t *= u / n; s.append(t / n)
        if t / n < 1e-18 * s[0] and n > u:
            break
    return GAMMA + math.log(u) + math.fsum(s)


def dit(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    import unite_de_hasard as U
    nom_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    xs, cum, npr, s1 = U.lire([os.path.join(ICI, "unite_ecarts_paires.txt"), os.path.join(ICI, "unite_ecarts_premiers.txt")]); del cum
    pi_x = np.array([int(v) for v in npr], dtype=np.float64)
    if abs(pi_x[-1] - 346065536839) > 0.5:                                             # le fichier compte les premiers impairs : on ajoute 2
        pi_x += 1
    assert int(xs[-1]) == 10 ** 13 and pi_x[-1] == 346065536839, "pi(10^13) = 346 065 536 839"
    X = xs.astype(np.float64); L = np.log(X); LI = np.array([li(float(x)) for x in X]); D = pi_x - LI
    assert abs(D[-1] + 108971) < 1, D[-1]                                              # li(10^13) - pi(10^13) = 108 971 (valeur publiée)
    y = D * L / np.sqrt(X)
    biais = -np.array([li(math.sqrt(float(x))) for x in X]) * L / (2 * np.sqrt(X))
    zeros = np.array(json.load(open(os.path.join(ICI, "..", "..", "zeros150.json"))))
    rho = 0.5 + 1j * zeros
    onde = -2 * np.real(np.exp(1j * np.outer(L, zeros)) / rho[None, :]).sum(axis=1)   # - somme des x^(i gamma) / rho, zéros des deux signes
    somme = 2 + GAMMA - math.log(4 * math.pi)
    grille = set(U.GRILLE); g = np.array([int(x) in grille for x in xs])              # 200 jalons par décade, de 10^5 à 10^13
    B = {}
    dit("LE PREMIER BARREAU : l'unité de hasard des nombres premiers seuls (k = 1), et l'hypothèse de Riemann")
    dit(f"({int(g.sum())} jalons de 10^5 à 10^13, également espacés en logarithme ; comptes de unite_ecarts.c ; pi(10^13) et li(10^13) - pi(10^13) = 108 971 retrouvés)")
    dit("")
    dit("1. y(x) = (pi(x) - li(x)) ln x / racine(x)")
    dit(f"   mesuré   : moyenne {y[g].mean():+.3f} ; écart type {y[g].std():.3f} ; de {y[g].min():+.3f} à {y[g].max():+.3f}")
    dit(f"   annoncé  : moyenne {biais[g].mean():+.3f} (le biais, - li(racine x) ln x / (2 racine x)) ; écart type {math.sqrt(somme):.3f} (racine de 2 + gamma - ln 4 pi = {somme:.5f})")
    r = y - biais
    dit(f"   une fois le biais retiré : moyenne {r[g].mean():+.3f} ; carré moyen {np.mean(r[g] ** 2):.4f}, pour {somme:.4f} annoncé (Cramér ; les 150 premiers zéros en font {float(np.sum(2 / np.abs(rho) ** 2)):.4f})")
    c = float(np.corrcoef(r[g], onde[g])[0, 1])
    dit(f"   et la musique : corrélation entre ce reste et l'onde des 150 premiers zéros : {c:.3f} ; écart quadratique entre les deux : {float(np.sqrt(np.mean((r[g] - onde[g]) ** 2))):.3f}")
    B["y"] = {"moyenne": float(y[g].mean()), "ecart_type": float(y[g].std()), "biais": float(biais[g].mean()), "carre_reste": float(np.mean(r[g] ** 2)), "somme": somme, "correlation": c}
    ok = X >= 2657; borne = np.sqrt(X) * L / (8 * math.pi); part = float((np.abs(D[ok]) / borne[ok]).max())
    assert part < 1
    dit(f"   la borne de Schoenfeld, racine(x) ln x / (8 pi) : jamais atteinte ; |pi(x) - li(x)| en vaut au plus {100 * part:.1f} % (en x = {int(xs[ok][np.argmax(np.abs(D[ok]) / borne[ok])])}) et {100 * abs(D[-1]) / borne[-1]:.1f} % en 10^13")
    B["schoenfeld"] = {"part_max": part, "part_fin": float(abs(D[-1]) / borne[-1])}
    dit("")
    dit("2. L'UNITÉ DE HASARD, décade par décade : racine de la moyenne de (pi(x) - li(x))^2 / li(x) (un tirage au hasard : 1)")
    dit("   annoncée : racine de la moyenne de (biais^2 + 0,0462) racine(x)^2 / (ln^2 x li(x))")
    dec = np.floor(np.log10(X) + 1e-9).astype(int); dec[dec == 13] = 12
    B["decades"] = {"d": [], "mesuree": [], "annoncee": []}
    for d in range(5, 13):
        m = g & (dec == d)
        me = math.sqrt(float(np.mean(D[m] ** 2 / LI[m]))); an = math.sqrt(float(np.mean((biais[m] ** 2 + somme) * X[m] / (L[m] ** 2 * LI[m]))))
        dit(f"      10^{d:<2d} à 10^{d + 1:<2d} : mesurée {me:.3f} ; annoncée {an:.3f} ; à titre de repère, racine(1,046 / ln x) au milieu de la décade : {math.sqrt((1 + somme) / ((d + 0.5) * math.log(10))):.3f}")
        B["decades"]["d"].append(d); B["decades"]["mesuree"].append(me); B["decades"]["annoncee"].append(an)
    dit("")
    dit("3. À CÔTÉ DU MODÈLE DE HARDY ET LITTLEWOOD")
    dit(f"   pour k = 1, le modèle donne variance / moyenne = 0 - (gamma + ln 2 pi) / ln x = -{GAMMA + math.log(2 * math.pi):.3f} / ln x : une variance négative, impossible.")
    dit(f"   l'hypothèse de Riemann donne le vrai terme : (biais^2 + {somme:.4f}) / ln x, positif. La limite est la même, 0 ; le terme suivant, non.")
    dit("   C'est le seul barreau où l'on puisse comparer le modèle à un théorème (si la démonstration de novembre 2026 tient).")
    B["points"] = {"log10_x": [float(v) for v in np.log10(X[g])[::8]], "unite": [float(v) for v in np.sqrt(D[g] ** 2 / LI[g])[::8]]}
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
