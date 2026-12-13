#!/usr/bin/env python3
"""unite_modele_cinquieme.py : la droite de unite_modele.py tient-elle une demi-décade plus loin ?

unite_modele.py calcule, d'après Hardy et Littlewood, la variance du compte des paires recentré sur toute la route, jusqu'à
x = 10^5,5, 10^6, 10^6,5 et 10^7, et constate que ces quatre valeurs s'alignent sur une droite en 1 / ln x. Ici on calcule un cinquième
point, en 10^7,5, pour un seul écart, et on le compare à ce qu'annonce la droite des quatre premiers.

usage : python unite_modele_cinquieme.py h        (à côté de unite_modele.py ; quelques minutes et 6 Go de mémoire)

HONNÊTETÉ : c'est un contrôle de la droite à l'intérieur du modèle, pas une preuve que le modèle soit juste, ni que la droite continue.
"""
import sys, os, math
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np
import unite_modele as UM
import unite_de_hasard as U

if __name__ == "__main__":
    h = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    gr = U.GRILLE; P = UM.crible(4 * 10 ** 7)                # gr[k] = 10^(5 + k/200)
    ks = (100, 200, 300, 400, 500); L = gr[500]
    s2 = UM.series2(L, P); sv = UM.series(h, L, P); s3 = UM.series3(h, L, P)
    print(f"ÉCART {h} : la route entière, de 0 à x, d'après Hardy et Littlewood")
    v = []
    for k in ks:
        r = UM.fenetre(h, h + 2, gr[k], sv, s3, s2); v.append(r[3])
        print(f"   x = 10^{5 + k / 200:.1f} : variance du compte recentré / moyenne {r[3]:.5f} ; sans recentrer {r[0]:+.5f} ; pente / 2 S(h) {r[1] / (2 * sv[1]):.5f} ; variance de M {r[2]:+.1f}", flush=True)
    lx = np.array([math.log(gr[k]) for k in ks]); v = np.array(v)
    b1, a1 = np.polyfit(1 / lx[:4], v[:4], 1)
    print(f"   droite ajustée sur les quatre premiers points : {a1:.4f} - {-b1:.3f} / ln x")
    print(f"   en 10^7,5 elle annonce {a1 + b1 / lx[4]:.5f} ; le calcul donne {v[4]:.5f} ; différence {v[4] - (a1 + b1 / lx[4]):+.5f}")
