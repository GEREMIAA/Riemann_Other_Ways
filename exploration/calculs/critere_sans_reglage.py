#!/usr/bin/env python3
"""critere_sans_reglage.py : l'erreur que majore la démonstration, avec sa constante calculée à part

D'après la définition lue dans la preuve en Lean (dépôt lsernau/grh-lean, voir verification/definition_de_l_erreur.md) :
    primeError d M x = somme des l(n)/n pour n <= x  -  (somme des l(n) pour n <= x) / x  -  ln x / phi(M)  -  C(d, M)
    l(n) = Lambda(n) (1 - (n/d)) si n est congru à 1 modulo M, 0 sinon ; (n/d) est le symbole de Legendre.
La preuve majore cette erreur, d'un seul côté, par x^(-1/2 + 8 eps) pour x assez grand, et pour chaque d permis.

Jusqu'ici la constante C(d, M) était réglée sur la dernière décade du calcul : les deux dernières décades ne testaient rien.
Elle est maintenant calculée à part, par constante_erreur.c, à partir des 7 680 fonctions L qui la définissent dans Lean.
On relit donc toute la route, de 10^3 à 10^15, sans aucun réglage : r(y) = racine(y) fois l'erreur.

Fichiers lus, à côté de ce programme :
    constante_erreur.txt     la sortie de constante_erreur.c (les cinq constantes)
    critere_premiers.txt     les sommes pour d = 9239, jusqu'à 10^15 (sortie de critere_premiers.c)
    critere_d46199.txt …     les mêmes sommes pour les quatre d suivants, jusqu'à 10^15, réduites aux jalons de la grille
                             (./critere_premiers 15 46199 > brut.txt ; python critere_sans_reglage.py --extrait brut.txt > critere_d46199.txt)

usage : python critere_sans_reglage.py [--json f.json]

HONNÊTETÉ : ce calcul ne démontre rien. Cinq d sur une infinité, un seul module, et une borne finie. Il aurait pu contredire
notre lecture de la définition, ou nos sommes : il ne le fait pas.
"""
import sys, os, re, json, math
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
PHI = 3840
D5 = (9239, 46199, 64679, 138599, 230999)


def fr(v, n=3, signe=False):
    s = f"{v:+.{n}f}" if signe else f"{v:.{n}f}"
    return s.replace(".", ",")


def lire(nom):
    tete = open(nom, encoding="utf-8").readline()
    m = re.search(r"Q = (\d+), d = (\d+), jusqu'à 10\^(\d+)", tete)
    assert m and int(m.group(1)) == 18480, tete
    return int(m.group(2)), int(m.group(3)), np.loadtxt(nom)


def grille(e):
    return np.array([round(10 ** (i / 100)) for i in range(300, 100 * e + 1)], dtype=np.float64)


def sur_la_grille(M, e):
    """M : colonnes y, Psi, A, termes. Rend les jalons de la grille (100 par décade, de 10^3 à 10^e) et U = A - Psi/y - ln y/phi."""
    y, psi, A, nt = M.T
    gv = grille(e)
    pos = np.clip(np.searchsorted(y, gv), 1, len(y) - 1)
    pos = np.where(np.abs(y[pos - 1] - gv) < np.abs(y[pos] - gv), pos - 1, pos)
    assert np.all(np.abs(y[pos] - gv) <= 2) and len(set(pos)) == len(pos)
    return y[pos], (A - psi / y - np.log(y) / PHI)[pos], int(nt[-1])


def constantes(nom):
    C = {}; h = {}
    for ligne in open(nom, encoding="utf-8"):
        m = re.search(r"CONSTANTE C\((\d+), 18480\) = (-?\d+\.\d+)", ligne)
        if m: C[int(m.group(1))] = float(m.group(2))
        m = re.search(r"racine\(d\)/pi = (\d+\.\d+)\s+\(un entier : le nombre de classes de Q\(racine\(-(\d+)\)\)\)", ligne)
        if m: h[int(m.group(2))] = float(m.group(1))
    return C, h


if __name__ == "__main__":
    if "--extrait" in sys.argv:                                  # réduit une sortie brute du crible aux jalons de la grille
        nom = sys.argv[sys.argv.index("--extrait") + 1]
        d, e, M = lire(nom); y = M[:, 0]; gv = grille(e)
        pos = np.clip(np.searchsorted(y, gv), 1, len(y) - 1)
        pos = np.where(np.abs(y[pos - 1] - gv) < np.abs(y[pos] - gv), pos - 1, pos)
        assert np.all(np.abs(y[pos] - gv) <= 2) and len(set(pos)) == len(pos)
        garde = set(int(k) for k in pos)
        donnees = [l for l in open(nom, encoding="utf-8") if not l.startswith("#")]
        assert len(donnees) == len(y)
        print(open(nom, encoding="utf-8").readline().rstrip())
        print("# extrait : seuls les jalons de la grille (100 par décade, de 10^3 à 10^" + str(e) + ") sont gardés")
        for k, ligne in enumerate(donnees):
            if k in garde:
                print(ligne.rstrip())
        sys.exit(0)
    nom_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    C, h = constantes(os.path.join(ICI, "constante_erreur.txt"))
    assert set(C) == set(D5) and set(h) == set(D5)
    print("L'ERREUR QUE MAJORE LA DÉMONSTRATION, SANS RÉGLAGE : M = 18480 (phi = 3840), cinq nombres d, jusqu'à 10^15")
    print("=" * 112)
    print(__doc__.split("Fichiers lus")[0].split("\n", 2)[2].rstrip())
    print()

    # ------------------------------------------------------------------ 1. les constantes
    print("1. LES CONSTANTES, calculées à part (constante_erreur.c) et comparées au réglage")
    print("   Contrôle du calcul : pour chaque d, L(1, (·/d)) racine(d)/pi doit être un entier, le nombre de classes h de Q(racine(-d)).")
    print("   Le réglage : la moyenne de U sur la dernière décade, chaque jalon pesé par y (comme dans critere.py).")
    print()
    print(f"   {'d':>7} {'h calculé':>18} {'constante calculée':>22} {'réglée jusqu à 10^14':>22} {'écart':>10} {'réglée jusqu à 10^15':>22} {'écart':>10}".replace("jusqu à", "jusqu'à"))
    S = {}; B = {"d": []}
    for d in D5:
        nom = "critere_premiers.txt" if d == 9239 else f"critere_d{d}.txt"
        dd, e, M = lire(os.path.join(ICI, nom)); assert dd == d and e == 15
        y, U, nt = sur_la_grille(M, e)
        reg = {}
        for n in (14, 15):
            k = (y >= 10.0 ** (n - 1)) & (y <= 10.0 ** n * (1 + 1e-12))
            reg[n] = float((y[k] * U[k]).sum() / y[k].sum())
        assert abs(h[d] - round(h[d])) < 1e-9 and round(h[d]) % 2 == 1
        S[d] = (y, U, nt, reg)
        print(f"   {d:>7} {h[d]:>18.12f} {C[d]:>22.15f} {reg[14]:>22.11f} {reg[14] - C[d]:>+10.1e} {reg[15]:>22.11f} {reg[15] - C[d]:>+10.1e}".replace(".", ","))
    print()
    print("   Les cinq nombres de classes sont entiers à douze décimales : 139, 337, 405, 567, 651.")
    print("   Le réglage tombait à quelques cent-millionièmes de la vraie constante : assez pour la forme de la courbe, pas pour sa fin.")
    print()

    # ------------------------------------------------------------------ 2. r(y) sans réglage
    print("2. r(y) = racine(y) fois l'erreur, de 10^3 à 10^15, SANS RÉGLAGE")
    print()
    tr = [(3, 6), (6, 9), (9, 12), (12, 13), (13, 14), (14, 15)]
    print(f"   {'d':>7} {'termes':>12} {'r : min':>9} {'max':>8} | moyenne de r : " + " ".join(f"{f'10^{a}–10^{b}':>11}" for a, b in tr) + f" | {'r(10^15)':>9}")
    lo, hi = 0.0, 0.0
    for d in D5:
        y, U, nt, reg = S[d]
        r = np.sqrt(y) * (U - C[d])
        moy = [float(r[(y >= 10.0 ** a) & (y < 10.0 ** b * (1 + 1e-12))].mean()) for a, b in tr]
        lo, hi = min(lo, float(r.min())), max(hi, float(r.max()))
        # ce que donnait le réglage jusqu'à 10^15 : la même courbe, décalée
        r_reg = np.sqrt(y) * (U - reg[15])
        haut = y >= 1e13
        B["d"].append({"d": d, "termes": nt, "C": C[d], "reglee14": reg[14], "reglee15": reg[15], "min": float(r.min()), "max": float(r.max()),
                       "moyennes": moy, "fin": float(r[-1]), "log10_y": [float(v) for v in np.log10(y)], "r": [float(v) for v in r],
                       "r_regle": [float(v) for v in r_reg], "min_haut": float(r[haut].min()), "max_haut": float(r[haut].max())})
        print(f"   {d:>7} {nt:>12} {fr(r.min(), 3, True):>9} {fr(r.max(), 3, True):>8} |                " + " ".join(f"{fr(m, 3, True):>11}" for m in moy) + f" | {fr(r[-1], 3, True):>9}")
    B["bande"] = [lo, hi]
    print()
    print(f"   En tout : pour ces 5 valeurs de d, r(y) reste entre {fr(lo, 3, True)} et {fr(hi, 3, True)} de 10^3 à 10^15,")
    print("   pendant que racine(y) est multiplié par un million. Les deux dernières décades, que le réglage rendait illisibles, sont lues.")
    hh = [(x["d"], x["min_haut"], x["max_haut"]) for x in B["d"]]
    print(f"   De 10^13 à 10^15 : r reste entre {fr(min(v[1] for v in hh), 3, True)} et {fr(max(v[2] for v in hh), 3, True)}.")
    print()

    # ------------------------------------------------------------------ 3. ce que demande la preuve, et ce qu'un zéro fautif ferait
    print("3. CE QUE DEMANDE LA PREUVE, ET CE QU'UN ZÉRO FAUTIF FERAIT")
    print("   La preuve demande r(y) <= y^(8 eps) pour y assez grand, avec 0 < eps < 1/100 : une quantité qui dépasse 1.")
    print(f"   Ici r ne dépasse jamais {fr(hi, 3)} : la marge est large, et elle ne dépend plus d'aucun réglage.")
    print("   Un zéro s = b + i g d'une des 7 680 fonctions L, avec b > 1/2, ajouterait à r une onde d'amplitude")
    print("   2 y^(b - 1/2) / (3840 |s| |s - 1|). Pour qu'elle atteigne 1 en y = 10^15 :")
    B["zero_fautif"] = []
    for b in (0.6, 0.75, 0.9):
        amp = lambda g: 2 * 10 ** (15 * (b - 0.5)) / (PHI * math.hypot(b, g) * math.hypot(1 - b, g))
        if amp(0.0) < 1:
            print(f"      b = {fr(b, 2)} : aucune hauteur ne convient ; même en g = 0, l'onde ne dépasse pas {fr(amp(0.0), 2)}"); B["zero_fautif"].append((b, None, amp(0.0)))
        else:
            lo_, hi_ = 0.0, 1e6
            for _ in range(200):
                mi = (lo_ + hi_) / 2
                if amp(mi) >= 1: lo_ = mi
                else: hi_ = mi
            print(f"      b = {fr(b, 2)} : il faudrait une hauteur g d'au plus {fr(lo_, 1)}"); B["zero_fautif"].append((b, lo_, amp(0.0)))
    print("   Ce contrôle ne verrait donc qu'un zéro fautif très bas et très loin de la droite. Il teste autre chose : que la grandeur")
    print("   lue dans Lean, sa constante comprise, est bien celle que nous calculons, et qu'elle se tient où le théorème le dit.")
    print()
    print("Ce que cela ne dit pas : rien pour les autres d, rien pour les autres modules, rien au-delà de 10^15.")
    if nom_json:
        json.dump(B, open(nom_json, "w"))
