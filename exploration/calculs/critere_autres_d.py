#!/usr/bin/env python3
"""critere_autres_d.py : l'erreur que majore la démonstration, pour plusieurs nombres premiers d permis.

D'après la définition lue dans la preuve en Lean (dépôt lsernau/grh-lean, voir verification/definition_de_l_erreur.md) :
    primeError d M x = somme des l(n)/n pour n <= x  -  (somme des l(n) pour n <= x) / x  -  ln x / phi(M)  -  constante
    l(n) = Lambda(n) (1 - (n/d)) si n est congru à 1 modulo M, 0 sinon ; (n/d) est le symbole de Legendre.
Pour la fonction zêta, M = 18480 et d parcourt les nombres premiers congrus à 9239 modulo 18480 : 9239, 46199, 64679, 138599, 230999...
La preuve majore cette erreur, d'un seul côté, par x^(-1/2 + 8 eps) pour x assez grand, et pour CHACUN de ces d.

La constante n'est pas calculée ici : elle est réglée sur la dernière décade (moyenne pesée par y), comme dans critere.py.
Une erreur e sur elle ajoute e racine(y) : on ne lit donc le résultat que jusqu'à 10^(n - 2).

usage : gcc -O2 -o critere_premiers critere_premiers.c -lm
        ./critere_premiers 14 46199 > d46199.txt      (une à deux minutes ; de même pour 64679, 138599, 230999)
        python critere_autres_d.py critere_premiers.txt d46199.txt d64679.txt d138599.txt d230999.txt > critere_autres_d.txt

HONNÊTETÉ : ce calcul ne démontre rien. Cinq d sur une infinité, un seul module, et une borne finie.
"""
import sys, re, json, math
import numpy as np

PHI = 3840


def lire(nom):
    tete = open(nom, encoding="utf-8").readline()
    m = re.search(r"Q = (\d+), d = (\d+), jusqu'à 10\^(\d+)", tete)
    assert m and int(m.group(1)) == 18480, tete
    return int(m.group(2)), int(m.group(3)), np.loadtxt(nom)


def etude(M, e):
    """M : colonnes y, Psi, A, termes, jusqu'à 10^e. Rend la grille, U (la somme sans la constante), la constante réglée."""
    M = M[M[:, 0] <= 10.0 ** e * (1 + 1e-12)]
    y, psi, A, nt = M.T
    gv = np.array([round(10 ** (i / 100)) for i in range(300, 100 * e + 1)], dtype=np.float64)
    pos = np.clip(np.searchsorted(y, gv), 1, len(y) - 1)
    pos = np.where(np.abs(y[pos - 1] - gv) < np.abs(y[pos] - gv), pos - 1, pos)
    assert np.all(np.abs(y[pos] - gv) <= 2) and len(set(pos)) == len(pos)
    y, U = y[pos], (A - psi / y - np.log(y) / PHI)[pos]
    k = y >= 10.0 ** (e - 1)
    c = float((y[k] * U[k]).sum() / y[k].sum())
    return y, U, c, int(nt[-1])


if __name__ == "__main__":
    args = sys.argv[1:]; sortie = None
    if args and args[0] == "--json":
        sortie = args[1]; args = args[2:]
    F = [lire(a) for a in args]
    e = min(f[1] for f in F); L = e - 2
    print(f"L'ERREUR QUE MAJORE LA DÉMONSTRATION, POUR {len(F)} NOMBRES d PERMIS : M = 18480 (phi = {PHI}), jusqu'à 10^{e}")
    print("=" * 110)
    print(__doc__.split("usage")[0].split("\n", 2)[2].rstrip())
    print()
    print(f"Lecture de 10^3 à 10^{L} ; les deux dernières décades servent au réglage de la constante.")
    print("r(y) = racine(y) fois l'erreur. D(y) = racine(y) (U(y) - U(y')), y' deux décades plus haut : le même contrôle sans aucun réglage.")
    print()
    print(f"{'d':>8} {'termes':>12} {'constante réglée':>18} {'r : min':>9} {'max':>8} {'D : min':>9} {'max':>8}   moyenne de r par tranche de deux décades")
    B = {"exposant": e, "lecture": L, "d": []}
    for d, ed, M in sorted(F):
        y, U, c, nt = etude(M, e)
        r = np.sqrt(y) * (U - c); x = np.log10(y)
        lu = y <= 10.0 ** L * (1 + 1e-12)
        ig = np.arange(len(y)); n2 = len(y) - 200
        D = np.sqrt(y[:n2]) * (U[:n2] - U[200:]); assert np.all(np.abs(y[200:] / y[:n2] - 100) < 1)
        tr = [float(r[(x >= a) & (x < a + 2)].mean()) for a in range(3, L, 2)]
        print(f"{d:>8} {nt:>12} {c:>18.11f} {r[lu].min():>+9.3f} {r[lu].max():>+8.3f} {D.min():>+9.3f} {D.max():>+8.3f}   " + " ".join(f"{v:+.3f}" for v in tr))
        rec = {"d": d, "termes": nt, "c": c, "r_min": float(r[lu].min()), "r_max": float(r[lu].max()), "D_min": float(D.min()), "D_max": float(D.max()), "tranches": tr,
               "log10_y": [float(v) for v in x], "r": [float(v) for v in r]}
        if ed > e:                                    # le même d poussé plus loin : ce que vaut le réglage
            y2, U2, c2, _ = etude(M, ed)
            rec["c_loin"] = c2; rec["exposant_loin"] = ed; rec["ecart_lecture"] = (c - c2) * math.sqrt(10.0 ** L)
        B["d"].append(rec)
    print()
    for rec in B["d"]:
        if "c_loin" in rec:
            print(f"Ce que vaut le réglage : pour d = {rec['d']}, la constante réglée jusqu'à 10^{rec['exposant_loin']} vaut {rec['c_loin']:.11f}.")
            print(f"   L'écart avec le réglage jusqu'à 10^{e} déplace r de {rec['ecart_lecture']:+.3f} en 10^{L}, et dix fois moins en 10^{L - 2}.")
    hauts = max(rec["r_max"] for rec in B["d"]); bas = min(rec["r_min"] for rec in B["d"])
    print()
    print(f"En tout : pour ces {len(F)} valeurs de d, r(y) reste entre {bas:+.3f} et {hauts:+.3f} de 10^3 à 10^{L}.")
    print(f"La preuve demande r(y) <= y^(8 eps) pour y assez grand, avec 0 < eps < 1/100 : une quantité qui dépasse 1.")
    print("Ce que cela ne dit pas : rien pour les autres d, rien pour les autres modules, rien au-delà de la borne.")
    B["bande"] = [bas, hauts]
    if sortie:
        json.dump(B, open(sortie, "w", encoding="utf-8"))
