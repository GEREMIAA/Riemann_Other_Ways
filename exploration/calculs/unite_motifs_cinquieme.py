#!/usr/bin/env python3
"""unite_motifs_cinquieme.py : pour un triplet ou un quadruplet, un cinquième point du calcul d'après Hardy et Littlewood.

unite_motifs_modele.py calcule la variance du compte recentré sur toute la route, jusqu'à x = 10^5,5, 10^6, 10^6,5 et 10^7. Pour les
paires, ces quatre valeurs s'alignent sur une droite en 1 / ln x (unite_modele_cinquieme.py). Ici on calcule un cinquième point, en
10^7,5, pour un motif de deux, trois ou quatre nombres ; on regarde si la droite des quatre premiers l'annonce, puis on cherche quelle
puissance de 1 / ln x rend le mieux compte des cinq points.

usage : python unite_motifs_cinquieme.py 2          (la paire (q - 2, q) : les jumeaux)
        python unite_motifs_cinquieme.py 4 6        (le triplet (q - 6, q - 4, q), c'est-à-dire (p, p + 2, p + 6))
        python unite_motifs_cinquieme.py 2 6 8      (le quadruplet (p, p + 2, p + 6, p + 8))
        à côté de unite_motifs_modele.py ; quelques minutes et 5 Go de mémoire.

HONNÊTETÉ : c'est un contrôle à l'intérieur du modèle, pas une preuve que le modèle soit juste.
"""
import sys, os, math
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np
import unite_motifs_modele as MM

if __name__ == "__main__":
    T = tuple(int(v) for v in sys.argv[1:]) or (4, 6)
    ds = (0,) + T; k = len(ds)
    xr = [round(10 ** (5.5 + i / 2) / 128) * 128 for i in range(5)]           # 10^5,5 ... 10^7,5
    P = MM.crible(4 * 10 ** 7); L = xr[-1]
    s2 = MM.series_paire(L, P); sv = MM.series_deux(ds, L, P); sp = MM.series_plus(ds, L, P)
    print(f"MOTIF {T} ({k} nombres) : la route entière, de 0 à x, d'après Hardy et Littlewood")
    v = []
    for i, x in enumerate(xr):
        r = MM.route(ds, x, sv, sp, s2, P); v.append(r[0])
        print(f"   x = 10^{5.5 + i / 2:.1f} : variance du compte recentré / moyenne {r[0]:.5f} ; sans recentrer {r[1]:+.5f} ; pente / {k} S {r[2]:.5f}", flush=True)
    lx = np.log(np.array(xr, dtype=np.float64)); v = np.array(v)
    b1, a1 = np.polyfit(1 / lx[:4], v[:4], 1)
    print(f"   droite ajustée sur les quatre premiers points : {a1:.4f} - {-b1:.3f} / ln x ; plus grand écart à la droite : {np.abs(v[:4] - (a1 + b1 / lx[:4])).max():.5f}")
    print(f"   en 10^7,5 elle annonce {a1 + b1 / lx[4]:.5f} ; le calcul donne {v[4]:.5f} ; différence {v[4] - (a1 + b1 / lx[4]):+.5f}")
    # une autre forme : a - b / ln^p x, avec p libre (on balaie p ; pour chaque p, a et b par moindres carrés sur les cinq points)
    meilleur = None
    for p in np.arange(0.5, 6.001, 0.01):
        A = np.vstack([np.ones(5), -1 / lx ** p]).T
        (a, b), *_ = np.linalg.lstsq(A, v, rcond=None)
        e = float(np.abs(A @ np.array([a, b]) - v).max())
        if meilleur is None or e < meilleur[0]:
            meilleur = (e, float(p), float(a), float(b))
    e, p, a, b = meilleur
    print(f"   les cinq points, ajustés par a - b / ln^p x : p = {p:.1f}, a = {a:.2f} (à {e:.4f} près) : la variance tendrait vers {a:.2f}, l'unité vers {math.sqrt(a):.2f}")
    print("   (trois réglages pour cinq points : une indication, pas plus)")
