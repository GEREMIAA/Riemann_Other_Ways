#!/usr/bin/env python3
"""critere.py : la grandeur que majore la démonstration de l'hypothèse de Riemann, regardée avec les sommes de critere_premiers.c.

Le premier chaînon de la démonstration d'Alpöge et Claude (novembre 2026) est lisible par un humain. D'après la note d'O. Holtz
(arXiv:2612.03144), il tient en un critère : avec Q = 18480, d premier congru à 9239 modulo Q, chi_d le symbole de Legendre,

    R_d(y) = somme, sur les a <= y congrus à 1 modulo Q, de Lambda(a) (1 - chi_d(a)) (1/a - 1/y)  -  ln y / phi(Q)  -  c_d,

si pour tout epsilon > 0 les sommes S(T) = somme pour j <= T de 4 j^3 R_d(j^4) vérifient S(T) <= C T^(2 + epsilon), alors l'hypothèse
de Riemann est vraie. La majoration n'est demandée que d'un côté : un théorème de Landau fait le reste (si un zéro était à droite de
la droite critique, une certaine intégrale d'une fonction positive aurait une singularité là où elle ne peut pas en avoir).
Le reste de la démonstration, que personne n'a encore lu en entier, établit cette majoration.

Ici on ne démontre rien : on regarde R_d(y) jusqu'à 10^15 pour le plus petit d admissible, d = 9239.
    - Si l'hypothèse (généralisée) est vraie, racine(y) R_d(y) reste dans une bande ; un zéro de partie réelle b > 1/2 y ajouterait
      une onde qui grandit comme y^(b - 1/2).
    - S(T) / T^2 doit rester borné.
La constante c_d n'est pas calculée à part : elle est réglée sur la dernière décade (moyenne de U, chaque jalon pesé par y).
Une erreur e sur c_d ajoute e racine(y) à racine(y) R_d(y) : elle pèse tout en haut de la route, dix fois moins deux décades plus bas.
On ne lit donc le résultat que jusqu'à 10^(n - 2), et les deux dernières décades ne testent rien : elles servent au réglage.
Un contrôle sans aucun réglage est donné à côté : D(y) = racine(y) (U(y) - U(y')), y' étant le jalon deux décades plus haut,
où U est la somme sans la constante. Si l'hypothèse est vraie, D reste borné comme racine(y) R_d(y).
Le calcul ne teste que la forme de R_d, pas sa limite.

usage : python critere.py [--json f.json]    (à côté de critere_premiers.txt)
"""
import sys, os, math, json
ICI = os.path.dirname(os.path.abspath(__file__))
import numpy as np


def dit(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    nom_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    f = os.path.join(ICI, "critere_premiers.txt"); tete = open(f, encoding="utf-8").readline()
    Q = int(tete.split("Q = ")[1].split(",")[0]); d = int(tete.split("d = ")[1].split(",")[0]); e = int(tete.split("10^")[1].split()[0])
    phi = sum(1 for a in range(1, Q + 1) if math.gcd(a, Q) == 1)
    M = np.loadtxt(f); y, psi, A, nt = M[:, 0], M[:, 1], M[:, 2], M[:, 3]
    U = A - psi / y - np.log(y) / phi
    # les 100 jalons par décade (à une unité près : l'arrondi de 10^(i/100) peut différer d'une machine à l'autre)
    gv = np.array([round(10 ** (i / 100)) for i in range(300, 100 * e + 1)], dtype=np.float64); pos = np.clip(np.searchsorted(y, gv), 1, len(y) - 1)
    pos = np.where(np.abs(y[pos - 1] - gv) < np.abs(y[pos] - gv), pos - 1, pos); assert np.all(np.abs(y[pos] - gv) <= 2) and len(set(pos)) == len(pos)
    g = np.zeros(len(y), dtype=bool); g[pos] = True
    def regle(k):
        m = g & (y >= 10.0 ** (k - 1)) & (y <= 10.0 ** k)
        return float((y[m] * U[m]).sum() / y[m].sum())
    c = regle(e); R = U - c; r = R * np.sqrt(y); L = e - 2
    B = {"Q": Q, "d": d, "phi": phi, "exposant": e, "lecture": L, "c_d": c, "termes": int(nt[-1])}
    dit(f"LA GRANDEUR QUE MAJORE LA DÉMONSTRATION : R_d(y) pour Q = {Q} (phi(Q) = {phi}) et d = {d}, jusqu'à 10^{e} ({int(nt[-1])} termes)")
    dit(f"Psi(10^{e}) = {psi[-1]:.1f}, pour 10^{e} / phi(Q) = {y[-1] / phi:.1f} ; c_d réglée sur la dernière décade : {c:.11f}")
    dit("")
    dit("0. La constante, réglée sur des décades de plus en plus hautes (elle se pose comme 1 / racine(y))")
    B["reglages"] = []
    for k in range(e - 4, e + 1):
        ck = regle(k); B["reglages"].append([k, ck])
        dit(f"   sur la décade qui finit en 10^{k} : c_d = {ck:.11f} ; écart au dernier réglage, fois racine(10^{k}) : {(ck - c) * math.sqrt(10.0 ** k):+.3f}")
    dit("")
    dit("1. racine(y) R_d(y), deux décades par deux décades (les 100 jalons par décade)")
    B["bandes"] = []
    for a in range(3, L, 2):
        m = g & (y >= 10.0 ** a) & (y <= 10.0 ** (a + 2))
        dit(f"   y de 10^{a:<2d} à 10^{a + 2:<2d} : de {r[m].min():+.4f} à {r[m].max():+.4f} ; moyenne {r[m].mean():+.4f} ; |R_d| au plus {np.abs(R[m]).max():.2e}")
        B["bandes"].append([a, float(r[m].min()), float(r[m].max()), float(r[m].mean())])
    m = g & (y >= 1e3) & (y <= 10.0 ** L)
    dit(f"   en tout, de 10^3 à 10^{L} : racine(y) R_d(y) reste entre {r[m].min():+.3f} et {r[m].max():+.3f}, pendant que racine(y) est multiplié par {math.sqrt(10.0 ** (L - 3)):.0f}")
    dit(f"   un zéro de partie réelle 0,6 ajouterait une onde multipliée par {10 ** ((L - 3) * 0.1):.0f} sur ce trajet ; de partie réelle 0,75, par {10 ** ((L - 3) * 0.25):.0f}")
    B["bande"] = [float(r[m].min()), float(r[m].max())]
    mh = g & (y > 10.0 ** L)
    dit(f"   (zone de réglage, de 10^{L} à 10^{e} : de {r[mh].min():+.3f} à {r[mh].max():+.3f} ; ces valeurs dépendent du réglage et ne testent rien)")
    # sans réglage : la différence entre un jalon et celui situé deux décades plus haut
    ig = np.flatnonzero(g & (y >= 1e3)); n2 = len(ig) - 200; Dy = y[ig[:n2]]; Dv = np.sqrt(Dy) * (U[ig[:n2]] - U[ig[200:]])
    assert np.all(np.abs(y[ig[200:]] / Dy - 100) < 1)
    dit(f"   sans aucun réglage : D(y) = racine(y) (U(y) - U(y')), y' deux décades plus haut, reste entre {Dv.min():+.3f} et {Dv.max():+.3f} de 10^3 à 10^{L}")
    B["sans_reglage"] = [float(Dv.min()), float(Dv.max())]
    dit("")
    dit("2. Les sommes du critère : S(T) = somme pour j <= T de 4 j^3 R_d(j^4), à côté de T^2")
    quatre = {j ** 4: j for j in range(1, int(round(10.0 ** (L / 4))) + 2) if j ** 4 <= 10 ** L}
    idx = [i for i, v in enumerate(y) if int(v) in quatre]; jj = np.array([quatre[int(y[i])] for i in idx], dtype=np.float64); S = np.cumsum(4 * jj ** 3 * R[idx])
    for T in (10, 30, 100, 300, 1000, 3000, int(jj[-1])):
        if T <= jj[-1]:
            dit(f"   T = {T:5d} : S(T) = {S[T - 1]:+14.1f} ; S(T) / T^2 = {S[T - 1] / T ** 2:+.4f}")
    k = jj >= 10
    dit(f"   pour T de 10 à {int(jj[-1])}, S(T) / T^2 reste entre {(S[k] / jj[k] ** 2).min():+.3f} et {(S[k] / jj[k] ** 2).max():+.3f}")
    B["S"] = {"Tmax": int(jj[-1]), "min": float((S[k] / jj[k] ** 2).min()), "max": float((S[k] / jj[k] ** 2).max()), "fin": float(S[-1] / jj[-1] ** 2)}
    dit("")
    dit(f"   (une erreur de 1e-9 sur c_d déplace S(T) / T^2 de {1e-9 * jj[-1] ** 2:.3f} en T = {int(jj[-1])})")
    dit("   Ce que cela dit : jusqu'à cette borne, la grandeur se tient comme le veut l'hypothèse, et la majoration du critère est très large.")
    dit("   Ce que cela ne dit pas : rien au-delà de la borne. Un calcul fini ne majore pas une somme pour tout T ; c'est ce que fait la démonstration.")
    B["courbe"] = {"log10_y": [float(v) for v in np.log10(y[g])], "r": [float(v) for v in r[g]], "T": [float(v) for v in jj[::3]], "S_T2": [float(v) for v in (S / jj ** 2)[::3]], "D": [float(v) for v in Dv]}
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
