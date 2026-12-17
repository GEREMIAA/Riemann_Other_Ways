#!/usr/bin/env python3
"""unite_suite.py : le terme suivant de la limite de l'unité de hasard, calculé à la main, puis confronté aux sommes de unite_series.c.

unite_limite.py a trouvé la limite : dans le modèle de Hardy et Littlewood, la variance du compte d'un motif de k nombres, divisée
par celle d'un tirage au hasard, tend vers 1 - 1/k!. Ici on calcule le terme suivant :

        variance / moyenne  =  1 - 1/k!  -  B / ln x  +  ...          avec   B = (k gamma + lambda) / (k - 1)!

gamma est la constante d'Euler (0,5772...) et lambda un nombre attaché au motif, qui ne dépend que de ses petits nombres premiers :
        lambda = ln 2 pi + somme sur p de (k - nu_p) ln p / (p - 1)        (nu_p : nombre de restes occupés par le motif modulo p)
lambda = ln 2 pi pour les nombres premiers seuls (on retrouve la constante de Montgomery et Soundararajan), ln 4 pi pour les jumeaux.

D'où cela vient. T(J) est la somme, sur les décalages j non nuls (des deux signes, sauf ceux où deux exemplaires du motif se touchent),
de (1 - |j|/J) (RN(j) - 1), où RN(j) = S(deux exemplaires décalés de j) / S(motif)^2. On écrit RN comme une constante, fois une table
périodique t(j) de période Q (les petits nombres premiers), fois un produit de fonctions de la forme « somme sur les diviseurs d de n
de g(d) », prises en j - delta. Quand un seul de ces diviseurs est grand, une transformée de Mellin donne sa part : un résidu en s = 0.
    - Si le grand diviseur est seul (il divise j), le décalage nul manque à l'appel : c'est le terme principal, - (ln J)^k / (k! S),
      et un second terme qui contient gamma, la table t et les nombres premiers ordinaires.
    - S'il a un petit compagnon p (qui divise un j - delta), il vient un autre terme en (ln J)^(k-1), fait de ln p / (p - 1).
    Pour chaque nombre premier ordinaire p, les deux parts s'annulent exactement : il ne reste que gamma et les petits nombres premiers.
Résultat (somme lissée m fois, c'est-à-dire pesée par (1 - |j|/J)^m ; H_m = 1 + 1/2 + ... + 1/m) :

    T(J) = - [ (ln J)^k / k!  +  (k gamma - H_m + lambda) (ln J)^(k-1) / (k-1)! ] / S  +  termes plus petits
    lambda = somme sur p | Q de k ln p / (p - 1)  -  Z' / t(0)
    Z'     = t(0) ln Q - Q ln 2 pi + moyenne sur les u premiers à Q de la somme, pour a = 1 .. Q-1, de t(u a) ln( pi / sin(pi a / Q) )

Ce n'est PAS une démonstration : on a échangé des sommes sans le justifier, et négligé les cas où deux diviseurs sont grands à la fois.
Trois contrôles : (1) pour k = 1 la formule redonne exactement le résultat démontré de Montgomery et Soundararajan ; (2) lambda ne
change pas si l'on range un nombre premier de plus parmi les « petits » ; (3) les sommes de unite_series.c, jusqu'à 10^11, suivent
le polynôme annoncé.

usage : python unite_suite.py [--json f.json]     (à côté de unite_limite.py et de unite_limite_valeurs.txt)

HONNÊTETÉ : tout ceci se passe à l'intérieur du modèle de Hardy et Littlewood, qui est une conjecture, employée bien au-delà de ce
qu'on sait. Rien ici ne touche à l'hypothèse de Riemann, ni ne prouve qu'il y a une infinité de jumeaux.
"""
import sys, os, math, json
from math import gcd, log, pi, factorial
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np

GAMMA = 0.5772156649015329
H = {0: 0.0, 1: 1.0, 2: 1.5}


def facteurs(n):
    f = set(); p = 2
    while p * p <= n:
        while n % p == 0:
            f.add(p); n //= p
        p += 1
    if n > 1:
        f.add(n)
    return f


def table(T, Q):
    """t(a), a = 0 .. Q-1 : produit, sur les p qui divisent Q, de (1 - nu(deux exemplaires décalés de a)/p) / (1 - nu(motif)/p)^2"""
    base = [0] + [-d for d in T]; t = np.ones(Q)
    for p in sorted(facteurs(Q)):
        n1 = len({b % p for b in base})
        loc = np.array([(1 - len({b % p for b in base} | {(r + b) % p for b in base}) / p) / (1 - n1 / p) ** 2 for r in range(p)])
        t *= loc[np.arange(Q) % p]
    return t


def petits(T):
    """les nombres premiers que la table doit traiter : ceux jusqu'à 2k, et ceux qui divisent la différence de deux différences du motif"""
    ds = [0] + list(T); k = len(ds); D = {a - b for a in ds for b in ds}
    P = {p for p in range(2, 2 * k + 1) if all(p % q for q in range(2, p))}
    for a in D:
        for b in D:
            if a > b:
                P |= facteurs(a - b)
    return P


def lam_table(T, en_plus=()):
    """lambda du motif T par la table (formule de l'en-tête) ; en_plus : nombres premiers ordinaires qu'on range quand même dans la table.
    Lent dès que Q est grand : ne sert qu'à contrôler lam()."""
    k = len(T) + 1; P = petits(T) | set(en_plus); Q = 1
    for p in P:
        Q *= p
    t = table(T, Q); assert abs(t.mean() - 1) < 1e-10, "la table doit valoir 1 en moyenne"
    a = np.arange(1, Q); lg = np.log(pi / np.sin(pi * a / Q)); u = [v for v in range(1, Q + 1) if gcd(v, Q) == 1]
    Z = t[0] * log(Q) - Q * log(2 * pi) + sum(float(np.dot(t[(v * a) % Q], lg)) for v in u) / len(u)
    return sum(k * log(p) / (p - 1) for p in P) - Z / t[0]


def lam(T):
    """lambda du motif T, sous sa forme simple. En faisant la moyenne sur u dans la table, tout se réduit à :
           lambda = ln 2 pi + somme sur p de (k - nu_p) ln p / (p - 1),
    nu_p étant le nombre de restes que les k nombres du motif occupent modulo p. Seuls comptent les p où deux nombres du motif
    se confondent : ceux qui divisent une différence. Pour les autres, k - nu_p = 0."""
    ds = [0] + list(T); k = len(ds); P = set()
    for a in ds:
        for b in ds:
            if a > b:
                P |= facteurs(a - b)
    return log(2 * pi) + sum((k - len({d % p for d in ds})) * log(p) / (p - 1) for p in P)


def polynome(T, ens, m=1):
    """les deux premiers coefficients de T(J) (deux signes de j) : celui de (ln J)^k et celui de (ln J)^(k-1), pour un lissage d'ordre m"""
    k = len(T) + 1; ds = (0,) + tuple(T); base = [-d for d in ds]; S = ens(base); l = lam(T)
    c1 = -(k * GAMMA - H[m] + l) / (factorial(k - 1) * S)
    for delta in sorted({a - b for a in ds for b in ds if a != b}):                    # deux exemplaires qui partagent k - 1 nombres
        if sum(1 for a in ds for b in ds if a - b == delta) == k - 1:
            c1 -= ens(sorted(set(base) | {delta + b for b in base})) / (S * S * factorial(k - 1))
    return -1 / (factorial(k) * S), c1, S, l


def dit(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    import unite_limite as UL
    import unite_motifs_modele as MM
    nom_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    P = MM.crible(2 * 10 ** 7); memo = {}

    def ens(U):
        c = tuple(sorted(set(U)))
        if c not in memo:
            memo[c] = MM.serie_ensemble(list(c), P)
        return memo[c]

    prev = UL.lit_valeurs(os.path.join(ICI, "unite_limite_valeurs.txt")); B = {}
    dit("LE TERME SUIVANT DE LA LIMITE : variance / moyenne = 1 - 1/k! - B / ln x + ..., avec B = (k gamma + lambda) / (k - 1)!")
    dit("")
    dit("1. LAMBDA, pour quelques motifs")
    dit(f"   nombres premiers seuls (k = 1)        : lambda = {lam(()):.10f}   (ln 2 pi = {log(2 * pi):.10f})")
    dit(f"   jumeaux                                : lambda = {lam((2,)):.10f}   (ln 4 pi = {log(4 * pi):.10f})")
    for T in ((4,), (6,), (30,), (4, 6), (2, 6), (2, 6, 8)):
        dit(f"   {UL.NOMS.get(T, 'écart ' + str(T[0])):38s} : lambda = {lam(T):.10f}")
    pire = max(abs(lam_table(T, e) - lam(T)) for T in ((), (2,), (4,), (6,), (10,), (30,), (4, 6), (2, 6), (2, 6, 8)) for e in ((), (5,), (7,), (11,)) if not set(e) & petits(T))
    dit(f"   contrôle : la table (formule de l'en-tête), avec ou sans un nombre premier ordinaire de plus, redonne la forme simple de lambda")
    dit(f"   pour neuf motifs (plus grand écart : {pire:.1e})")
    assert pire < 1e-9 and abs(lam(()) - log(2 * pi)) < 1e-12 and abs(lam((2,)) - log(4 * pi)) < 1e-12
    dit("   pour k = 1 : T(J) = 1 - (ln J + gamma - 1 + ln 2 pi) = - ln J + 2 - gamma - ln 2 pi, et B = gamma + ln 2 pi : c'est le résultat")
    dit("   démontré de Montgomery et Soundararajan (somme des (J - h) S(h), et variance H (ln(N/H) - gamma - ln 2 pi) pour une fenêtre H)")
    B["lambda"] = {"premiers": lam(()), "jumeaux": lam((2,)), "ecart_ajout": pire}

    dit("")
    dit("2. LES SOMMES DE unite_series.c CONTRE LE POLYNÔME ANNONCÉ (un seul signe de j : la moitié de T(J) ; J de 10^5 à 10^11)")
    dit("   a) on impose le premier coefficient, on laisse libres les autres : le deuxième, mesuré, à côté de celui qu'on annonce")
    dit("   b) on impose les deux premiers : ce qui reste doit être un polynôme de degré k - 2 (une constante pour les paires)")
    B["sommes"] = {}
    for T in ((2,), (4,), (6,), (4, 6), (2, 6), (2, 6, 8)):
        k = len(T) + 1; F, C0, C1, C2 = prev[("cumul", T)]; lj = np.log(F); g = F >= 1e5; rec = {}
        dit(f"   {UL.NOMS[T]}")
        for m, y in ((1, C1), (2, C2)):
            c0, c1, S, l = polynome(T, ens, m)
            co = np.polyfit(lj[g], y[g] - c0 / 2 * lj[g] ** k, k - 1); mesure = 2 * co[0]
            reste = y[g] - (c0 * lj[g] ** k + c1 * lj[g] ** (k - 1)) / 2
            cr = np.polyfit(lj[g], reste, k - 2); ecart = float(np.abs(np.polyval(cr, lj[g]) - reste).max())
            dit(f"      lissée {m} fois : coefficient de (ln J)^{k - 1} mesuré {mesure:+.4f}, annoncé {c1:+.4f} (rapport {mesure / c1:.4f}) ;"
                f" les deux imposés, le reste suit un polynôme de degré {k - 2} à {ecart:.3f} près (la somme va jusqu'à {y[g].min():.0f})")
            rec[m] = {"mesure": float(mesure), "annonce": float(c1), "ecart": ecart, "constante": [float(v) for v in cr]}
        B["sommes"][",".join(map(str, T))] = {"S": S, "lambda": l, "c0": c0, "lissages": rec}

    dit("")
    dit("3. LA VARIANCE : B annoncé, à côté de ce que donnent les routes calculées par unite_limite.py (x de 10^5,5 à 10^11, ou à 10^10)")
    dit("   mesuré : on impose la limite 1 - 1/k! et on ajuste b / ln x + c / ln² x + d / ln³ x ; -b est à comparer à B")
    dit("   puis on impose aussi B, on ajuste c / ln² x + d / ln³ x : écart aux points, et épreuve (sans les deux derniers points, on les annonce)")
    val = lambda T, n: prev[("route", T, n)]
    a_n = lambda T: [n for n in range(11, 23) if ("route", T, n) in prev]
    Bde = lambda T: (len(T) * GAMMA + GAMMA + lam(T)) / factorial(len(T))
    series = [(UL.NOMS[T], len(T) + 1, a_n(T), [val(T, n)[0] for n in a_n(T)], Bde(T)) for T in ((2,), (4,), (6,), (4, 6), (2, 6), (2, 6, 8))]
    fam = {"paires": ([(h,) for h in UL.ECH_PAIRES["3 ne divise pas h"]], [(h,) for h in UL.ECH_PAIRES["3 divise h"]]), "triplets": (UL.ECH_TRIPLETS, []), "quadruplets": (UL.ECH_QUADRUPLETS, [])}
    for nom, (A, Bb) in fam.items():
        ns = [n for n in range(11, 23) if all(("route", T, n) in prev for T in A + Bb)]
        moy = lambda Ts, f: float(np.mean([f(T) for T in Ts]))
        if Bb:                                                                         # les deux familles de paires, pesées 334 et 166 comme parmi les 500 écarts
            v = [(334 * moy(A, lambda T: val(T, n)[0]) + 166 * moy(Bb, lambda T: val(T, n)[0])) / 500 for n in ns]; b = (334 * moy(A, Bde) + 166 * moy(Bb, Bde)) / 500
        else:
            v = [moy(A, lambda T: val(T, n)[0]) for n in ns]; b = moy(A, Bde)
        series.append((nom + " (moyenne de l'échantillon)", len(A[0]) + 1, ns, v, b))
    B["variance"] = {}; loin = (13, 15, 20, 30, 50, 100)
    for nom, k, ns, v, b in series:
        lx = np.array(ns) / 2 * log(10); v = np.array(v); lim = UL.LIMITE[k]
        (_, cl), _ = UL.ajuste(lx, v, lim, 3)
        def deux(lx_, v_):                                                             # limite et B imposés
            A = np.vstack([lx_ ** -2, lx_ ** -3]).T; c, *_ = np.linalg.lstsq(A, v_ - lim + b / lx_, rcond=None)
            return lambda l: lim - b / l + c[0] / l ** 2 + c[1] / l ** 3
        f = deux(lx, v); ec = float(np.abs(f(lx) - v).max()); g = deux(lx[:-2], v[:-2]); ep = g(lx[-2:]) - v[-2:]
        dit(f"   {nom:40s} : B annoncé {b:.3f}, mesuré {-cl[0]:.3f}   |   limite et B imposés : à {ec:.5f} près ; épreuve {ep[0]:+.4f} et {ep[1]:+.4f}"
            f"   |   unité en 10^13, 10^20, 10^100 : {math.sqrt(f(13 * log(10))):.3f}, {math.sqrt(f(20 * log(10))):.3f}, {math.sqrt(f(100 * log(10))):.3f}")
        B["variance"][nom] = {"k": k, "B": b, "mesure": -cl[0], "ecart": ec, "epreuve": [float(u) for u in ep], "loin": {str(d): math.sqrt(f(d * log(10))) for d in loin},
                              "un_terme": {str(d): math.sqrt(max(0.0, lim - b / (d * log(10)))) for d in loin}}
    dit("   Pour les paires, B annoncé et B mesuré s'accordent à 1 ou 3 % près, et l'ajustement reste aussi bon quand on impose B.")
    dit("   Pour les triplets et les quadruplets, B ne se lit pas dans les routes : les termes suivants (en 1 / ln² x, 1 / ln³ x) sont trop gros,")
    dit("   et l'ajustement à trois réglages n'est pas fiable. Leur second coefficient n'est contrôlé que par les sommes (partie 2).")
    dit("")
    dit("4. LA FORMULE À DEUX TERMES, 1 - 1/k! - B / ln x, à côté du calcul complet de unite_limite.py (variance / moyenne, route de 0 à x)")
    B["deux_termes"] = {}
    for T in ((2,), (6,), (4, 6), (2, 6, 8)):
        k = len(T) + 1; b = Bde(T); lig = []; rec = {}
        for n in (12, 14, 16, 18, 20, 22):
            f = UL.LIMITE[k] - b / (n / 2 * log(10)); lig.append(f"10^{n // 2} : {f:.4f} ({val(T, n)[0]:.4f})"); rec[str(n // 2)] = [f, val(T, n)[0]]
        dit(f"   {UL.NOMS[T]:38s} " + " ; ".join(lig)); B["deux_termes"][",".join(map(str, T))] = rec
    dit("   (entre parenthèses : le calcul complet)")
    dit("")
    dit(f"   Pour les jumeaux : variance / moyenne = 1/2 - (2 gamma + ln 4 pi) / ln x + ... ; 2 gamma + ln 4 pi = {2 * GAMMA + log(4 * pi):.5f}.")
    dit("   Ce que cela dit : dans le modèle, on connaît maintenant la limite et la vitesse à laquelle on s'en approche.")
    dit("   Ce que cela ne dit pas : que le calcul soit une démonstration, ni que les nombres premiers suivent le modèle.")
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
