#!/usr/bin/env python3
"""unite_limite.py : le calcul d'après Hardy et Littlewood, poussé de 10^7 à 10^11, et la limite de l'unité de hasard.

unite_modele.py et unite_motifs_modele.py calculent la variance prévue d'un compte de paires, de triplets ou de quadruplets sur la
route de 0 à x, mais ils s'arrêtent vers x = 10^7,5 : ils gardent en mémoire un tableau aussi long que la route. Ici le même calcul est
coupé en deux :
    - unite_series.c fait, au fil de l'eau, les sommes de séries singulières par blocs de décalages j (rien n'est gardé en mémoire) ;
    - ce programme y ajoute les poids. Un poids comme « somme des w(t) w(t + j) » varie lentement avec j : on le calcule aux bords et
      au milieu de chaque bloc (par une intégrale, plus la formule d'Euler et Maclaurin pour passer de l'intégrale à la somme), et on
      l'interpole dans le bloc par une parabole. Pour les petits j et pour la fin de la route, on prend les j un par un.
C'est le même modèle, sans approximation nouvelle : on le contrôle en retrouvant les nombres des anciens programmes.

Le modèle (voir unite_motifs_modele.py). Un motif est noté par ses écarts au plus grand nombre q. Sur la route de 0 à x, N est le
nombre de fois où le motif se présente, M la somme des 1 / ln^(k-1) p sur les nombres premiers. Hardy et Littlewood donnent Var(N),
Var(M) et Cov(N, M) ; on en tire Var(N - k S M) / moyenne, le carré de l'unité de hasard (un tirage au hasard : 1).

usage : python unite_limite.py [--json f.json] [--series dossier [--valeurs f.txt]]
        à côté de unite_motifs_modele.py, de unite_de_hasard.py, de unite_motifs.py et des fichiers des cribles.
        Avec --series : « dossier » contient les sorties de unite_series.c (voir FAIRE plus bas : deux heures et demie de calcul) ;
        le programme y ajoute les poids (dix minutes), et avec --valeurs il écrit dans f.txt les valeurs du modèle qu'il en tire.
        Sans --series : il relit ces valeurs dans unite_limite_valeurs.txt, à côté de lui, et refait les tables en une minute.

HONNÊTETÉ : le modèle est une conjecture, employée ici bien au-delà des fenêtres étroites où on la croit sûre, et ce n'est pas un vrai
tirage : pour les nombres premiers eux-mêmes il donne une variance négative. La limite annoncée (partie 3) est la limite du modèle,
obtenue par un raisonnement qui n'est pas une démonstration, et contrôlée par le calcul ; ce n'est pas un théorème sur les nombres
premiers. Rien ici ne touche à l'hypothèse de Riemann, ni ne prouve qu'il y a une infinité de jumeaux.
"""
import sys, os, math, json, glob
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np

J0, TZ = 4096, 2048                                # comme dans unite_series.c
GLX, GLW = np.polynomial.legendre.leggauss(10)
NPAN = 16
_U = ((np.arange(NPAN)[:, None] + (GLX[None, :] + 1) / 2) / NPAN).ravel()
_W = np.tile(GLW / 2 / NPAN, NPAN)


def jalon(n):
    """le jalon 10^(n/2), arrondi au multiple de 128 comme dans les autres programmes"""
    return round(10 ** (n / 2) / 128) * 128


# ---------------------------------------------------------------------------------------------------------------------------------
# sommes de fonctions lisses : un produit de 1 / ln(t + e)^m est noté par la liste de ses (e, m)

def valeur(termes, t):
    f = 1.0
    for e, m in termes:
        f = f / np.log(t + e) ** m
    return f


def valeur_et_derivee(termes, t):
    f = 1.0; l = 0.0
    for e, m in termes:
        y = t + e; ly = np.log(y); f = f / ly ** m; l = l + m / (y * ly)
    return f, -f * l


def integrale(termes, A, B):
    """intégrale de A à B (tableau) du produit ; par Gauss et Legendre en s = ln t. Les e peuvent être des tableaux, comme B."""
    B = np.asarray(B, dtype=np.float64); sa = math.log(A); sb = np.log(B)
    t = np.exp(sa + (sb - sa)[:, None] * _U[None, :]); f = t.copy()
    for e, m in termes:
        f /= np.log(t + (e[:, None] if isinstance(e, np.ndarray) else e)) ** m
    return (sb - sa) * (f @ _W)


def somme_lisse(termes, m, n):
    """somme du produit pour t = m..n (n : tableau, entier ou non), m assez grand : intégrale de m - 1/2 à n + 1/2, plus le premier
    terme d'Euler et Maclaurin (le suivant est négligeable dès m = 500)"""
    n = np.asarray(n, dtype=np.float64)
    fa, da = valeur_et_derivee(termes, m - 0.5); fb, db = valeur_et_derivee(termes, n + 0.5)
    return integrale(termes, m - 0.5, n + 0.5) - (db - da) / 24


def somme(termes, lo, hi, T1=None):
    """somme du produit pour t = lo..hi (entiers) : les premiers termes un par un, la suite par somme_lisse"""
    T1 = max(lo + 600, 2000) if T1 is None else T1
    if hi <= T1:
        return float(valeur(termes, np.arange(lo, hi + 1, dtype=np.float64)).sum())
    return float(valeur(termes, np.arange(lo, T1 + 1, dtype=np.float64)).sum()) + float(somme_lisse(termes, T1 + 1, np.array([float(hi)]))[0])


def noyau(tf, tg, a, x, j, T0):
    """K(j) = somme pour t = a+1 .. x-j de f(t) g(t + j), pour un tableau de j (entiers ou non)"""
    j = np.asarray(j, dtype=np.float64); n = x - j
    t = np.arange(a + 1, T0 + 1, dtype=np.float64); ft = valeur(tf, t)
    K = np.zeros(len(j))
    for i0 in range(0, len(j), 4000):                                                  # par tranches, pour la mémoire
        jj = j[i0:i0 + 4000]; G = np.ones((len(jj), len(t)))
        for e, m in tg:
            G /= np.log(t[None, :] + jj[:, None] + e) ** m
        G[t[None, :] > n[i0:i0 + 4000, None] + 1e-9] = 0.0
        K[i0:i0 + 4000] = G @ ft
    ok = n >= T0 + 1 - 1e-9
    if ok.any():
        K[ok] += somme_lisse(list(tf) + [(e + j[ok], m) for e, m in tg], T0 + 1, n[ok])
    return K


# ---------------------------------------------------------------------------------------------------------------------------------
# les sorties de unite_series.c

class Serie:
    """pour un motif : les sommes par blocs et les valeurs de détail de RN, RC (j > 0, j < 0) et RM"""

    def __init__(self, motif):
        self.motif = tuple(motif); self._b = []; self._p = []

    def ajoute(self, E, F, mom, pj, val):
        self._b.append((E, F, mom)); self._p.append((pj, val))

    def ferme(self):
        E = np.concatenate([b[0] for b in self._b]); o = np.argsort(E)
        self.Ei = E[o]; self.Fi = np.concatenate([b[1] for b in self._b])[o]
        assert self.Ei[0] == 1 and np.all(self.Ei[1:] == self.Fi[:-1]), f"motif {self.motif} : les blocs ne se suivent pas"
        self.E = self.Ei.astype(np.float64); self.F = self.Fi.astype(np.float64); self.Jmax = int(self.Fi[-1])
        self.mom = {c: np.concatenate([b[2][c] for b in self._b])[o] for c in ("N", "C+", "C-", "M")}
        pj = np.concatenate([p[0] for p in self._p]); o = np.argsort(pj); self.pj = pj[o]
        assert len(np.unique(self.pj)) == len(self.pj)
        self.val = {c: np.concatenate([p[1][c] for p in self._p])[o] for c in ("N", "C+", "C-", "M")}
        del self._b, self._p
        return self

    def points(self, serie, lo, hi):
        """les j pairs de [lo, hi[ gardés en détail, et les valeurs de la série"""
        a, b = np.searchsorted(self.pj, [lo, hi])
        return self.pj[a:b].astype(np.float64), self.val[serie][a:b]


def charge(lots):
    """lots : liste de (préfixes des fichiers de unite_series.c, motifs donnés à ce passage). Renvoie {motif: Serie} ; un même motif
    peut venir de plusieurs passages qui couvrent des j différents."""
    S = {}
    for prefixes, motifs in lots:
        motifs = [tuple(m) for m in motifs]; n = len(motifs)
        tb = np.dtype([("E", "<i8"), ("F", "<i8"), ("v", "<f8", (3 + 9 * n,))]); tp = np.dtype([("j", "<i8"), ("v", "<f8", (1 + 3 * n,))])
        for p in prefixes:
            B = np.fromfile(p + ".blocs", dtype=tb); P = np.fromfile(p + ".points", dtype=tp)
            for im, T in enumerate(motifs):
                mom = {"M": B["v"][:, 0:3]}; val = {"M": P["v"][:, 0]}
                for i, c in enumerate(("N", "C+", "C-")):
                    mom[c] = B["v"][:, 3 + 9 * im + 3 * i: 6 + 9 * im + 3 * i]; val[c] = P["v"][:, 1 + 3 * im + i]
                S.setdefault(T, Serie(T)).ajoute(B["E"], B["F"], mom, P["j"], val)
    return {T: se.ferme() for T, se in S.items()}


def somme_ponderee(se, serie, x, a, K, exclus=()):
    """somme, pour j = 1 .. x - a - 1 (sauf les j exclus), de (R(j) - 1) K(j) ; K : fonction d'un tableau de j"""
    L = x - a; total = 0.0
    # 1. les petits j, un par un ; 3. la fin de la route, un par un. R est nul pour les j impairs, qui comptent donc pour -K(j).
    for lo, hi in ((1, J0 + 1), (x - TZ, L)):
        tous = np.arange(lo, hi, dtype=np.float64); Kt = K(tous)
        jp, rp = se.points(serie, lo, hi); ip = (jp - lo).astype(int)
        garde = np.ones(len(tous), dtype=bool)
        for e in exclus:
            if lo <= e < hi:
                garde[e - lo] = False
        total += float(np.dot(rp[garde[ip]], Kt[ip][garde[ip]])) - float(Kt[garde].sum())
    # 2. les blocs entiers, de J0 + 1 à x - TZ : le poids est interpolé par une parabole (bords et milieu du bloc)
    b0 = int(np.searchsorted(se.Ei, J0 + 1)); b1 = int(np.searchsorted(se.Ei, x - TZ))
    assert se.Ei[b0] == J0 + 1 and se.Ei[b1] == x - TZ, "le jalon n'est pas un bord de bloc"
    E, F = se.E[b0:b1], se.F[b0:b1]; s = se.mom[serie][b0:b1]
    Kb = K(np.concatenate([E, [F[-1]], (E + F) / 2])); K0, K1, Km = Kb[:len(E)], Kb[1:len(E) + 1], Kb[len(E) + 1:]
    total += float(np.sum(s[:, 0] * K0 + s[:, 1] * (-3 * K0 + 4 * Km - K1) + s[:, 2] * (2 * K0 - 4 * Km + 2 * K1)))
    return total


def route(se, x, ens):
    """la route de 0 à x pour le motif de la série se : renvoie Var(N - k S M) / moyenne, Var(N) / moyenne, Cov(N, M) / Var(M) / (k S), Var(M).
    ens(U) : série singulière d'un ensemble d'entiers."""
    T = se.motif; ds = (0,) + T; k = len(ds); a = max(ds) + 2; T0 = a + 300
    assert T0 < TZ and x <= se.Jmax
    S = ens([-d for d in ds])
    w = [(-d, 1) for d in ds]; u = [(0, k)]
    mu = S * somme(w, a + 1, x)
    Kww = lambda j: noyau(w, w, a, x, j, T0)
    Kwu = lambda j: noyau(w, u, a, x, j, T0)
    Kuw = lambda j: noyau(u, w, a, x, j, T0)
    Kuu = lambda j: noyau(u, u, a, x, j, T0)
    # Var(N)
    speciaux = sorted({d2 - d1 for d1 in ds for d2 in ds if d2 > d1})
    varN = mu + 2 * S * S * somme_ponderee(se, "N", x, a, Kww, exclus=speciaux) - S * S * float(Kww(np.array([0.0]))[0])
    for delta in speciaux:                                                             # deux exemplaires qui partagent au moins un nombre
        Uq = sorted({-d for d in ds} | {delta - d for d in ds})
        varN += 2 * (ens(Uq) * somme([(e, 1) for e in Uq], a + 1, x - delta) - S * S * float(Kww(np.array([float(delta)]))[0]))
    # Var(M)
    varM = somme([(0, 2 * k - 1)], a + 1, x) - somme([(0, 2 * k)], a + 1, x) + 2 * somme_ponderee(se, "M", x, a, Kuu)
    # Cov(N, M)
    cov = S * (somme_ponderee(se, "C+", x, a, Kwu) + somme_ponderee(se, "C-", x, a, Kuw, exclus=[d for d in ds if d]))
    for d in ds:                                                                       # le nombre premier de M est l'un des nombres du motif
        cov += S * (somme(w + [(-d, k - 1)], a + 1 + d, x) - somme(w + [(-d, k)], a + 1 + d, x))
    beta = k * S
    return (varN - 2 * beta * cov + beta * beta * varM) / mu, varN / mu, cov / varM / beta, varM


# ---------------------------------------------------------------------------------------------------------------------------------
# le programme

ECH_PAIRES = {"3 ne divise pas h": [2, 4, 158, 182, 344, 490, 646, 772, 788, 854, 880, 922, 956, 994],
              "3 divise h": [6, 126, 156, 174, 372, 444, 678, 696, 756, 846, 906, 948]}                  # l'échantillon de unite_modele.py
ECH_TRIPLETS = [(2, 6), (4, 6), (6, 36), (6, 52), (12, 44), (18, 40), (32, 42), (32, 56), (36, 60), (42, 60), (48, 50), (54, 58)]      # celui de unite_motifs_modele.py
ECH_QUADRUPLETS = [(2, 6, 8), (8, 20, 36), (10, 22, 36), (12, 18, 28), (12, 22, 34), (18, 28, 34), (22, 24, 34), (22, 28, 36), (24, 26, 30)]
P26 = [(h,) for h in ECH_PAIRES["3 ne divise pas h"] + ECH_PAIRES["3 divise h"]]
# les passages de unite_series.c : nom, parts, motifs (dans l'ordre de la ligne de commande)
LOTS = [("p26", range(0, 2), P26), ("p3", range(1, 10), [(2,), (4,), (6,)]),
        ("t12", range(0, 2), ECH_TRIPLETS), ("t2", range(1, 10), [(2, 6), (4, 6)]),
        ("q9", range(0, 2), ECH_QUADRUPLETS), ("q1", range(1, 10), [(2, 6, 8)])]
FAIRE = """   gcc -O3 -march=native -o unite_series unite_series.c -lm ; mkdir series
   ./unite_series 2 10000000000 P 2 series/p26_P 2 4 158 182 344 490 646 772 788 854 880 922 956 994 6 126 156 174 372 444 678 696 756 846 906 948     (P = 0, 1)
   ./unite_series 2 100000000000 P 10 series/p3_P 2 4 6                                                                                             (P = 1 à 9)
   ./unite_series 3 10000000000 P 2 series/t12_P 2,6 4,6 6,36 6,52 12,44 18,40 32,42 32,56 36,60 42,60 48,50 54,58                                   (P = 0, 1)
   ./unite_series 3 100000000000 P 10 series/t2_P 2,6 4,6                                                                                           (P = 1 à 9)
   ./unite_series 4 10000000000 P 2 series/q9_P 2,6,8 8,20,36 10,22,36 12,18,28 12,22,34 18,28,34 22,24,34 22,28,36 24,26,30                         (P = 0, 1)
   ./unite_series 4 100000000000 P 10 series/q1_P 2,6,8                                                                                             (P = 1 à 9)
   (deux heures et demie de calcul en tout sur un cœur, ou la moitié sur deux ; 20 Mo de fichiers)"""
NOMS = {(2,): "jumeaux", (4,): "cousins", (6,): "écart 6", (4, 6): "triplets (p, p + 2, p + 6)", (2, 6): "triplets (p, p + 4, p + 6)", (2, 6, 8): "quadruplets (p, p + 2, p + 6, p + 8)"}
LIMITE = {2: 1 / 2, 3: 5 / 6, 4: 23 / 24}                                              # 1 - 1 / k!


def cle(T, n=None):
    return ",".join(map(str, T)) + ("" if n is None else f" {n}")


def ecrit_valeurs(prev, nom):
    """les valeurs du modèle, en clair : une ligne par route, puis les sommes cumulées de RN - 1, puis le contrôle des séries une à une"""
    with open(nom, "w", encoding="utf-8") as f:
        f.write("# unite_limite_valeurs.txt : les valeurs du modèle de Hardy et Littlewood tirées des sorties de unite_series.c par unite_limite.py\n")
        f.write("# route  motif  n  (x = 10^(n/2), arrondi au multiple de 128)  Var(N - k S M) / moyenne   Var(N) / moyenne   Cov(N, M) / Var(M) / (k S)   Var(M)\n")
        f.write("# cumul  motif  J  somme des RN(j) - 1 pour 0 < j < J   la même, chaque j pesé par 1 - j / J   la même, pesé par (1 - j / J)^2\n")
        f.write("# detail  plus grand écart entre une série singulière de unite_series.c et le produit direct\n")
        for c in sorted((c for c in prev if c[0] == "route"), key=lambda c: (len(c[1]), c[1], c[2])):
            f.write(f"route {cle(c[1], c[2])} " + " ".join(repr(float(v)) for v in prev[c]) + "\n")
        for c in sorted((c for c in prev if c[0] == "cumul"), key=lambda c: (len(c[1]), c[1])):
            for F, C, C1, C2 in prev[c].T:
                f.write(f"cumul {cle(c[1])} {int(F)} {float(C)!r} {float(C1)!r} {float(C2)!r}\n")
        f.write(f"detail {float(prev[('detail',)])!r}\n")


def lit_valeurs(nom):
    prev = {}; cumul = {}
    for l in open(nom, encoding="utf-8"):
        m = l.split()
        if not m or m[0].startswith("#"):
            continue
        T = tuple(int(v) for v in m[1].split(",")) if m[0] != "detail" else None
        if m[0] == "route":
            prev[("route", T, int(m[2]))] = tuple(float(v) for v in m[3:])
        elif m[0] == "cumul":
            cumul.setdefault(T, []).append([float(v) for v in m[2:]])
        else:
            prev[("detail",)] = float(m[1])
    for T, v in cumul.items():
        prev[("cumul", T)] = np.array(v).T
    return prev


def serie_directe(U, P, ens):
    """série singulière de l'ensemble U par le produit direct. ens(U) compte un par un les restes modulo les nombres premiers de la
    liste P ; au-delà il suppose que les nombres de U ne se confondent pas. Si un nombre premier q plus grand que la liste divise une
    différence de deux nombres de U, on corrige son facteur ici."""
    U = sorted(set(U)); m = len(U); s = ens(U); vus = set()
    for a in U:
        for b in U:
            D = b - a
            if D <= int(P[-1]):
                continue
            petits = P[:int(np.searchsorted(P, math.isqrt(D) + 1))]
            for p in petits[D % petits == 0]:
                while D % int(p) == 0:
                    D //= int(p)
            if D > int(P[-1]) and D not in vus:                                        # ce qui reste est premier
                vus.add(D); s *= (1 - len({u % D for u in U}) / D) / (1 - m / D)
    return s


def calcule_valeurs(SS, ens, P, journal=None):
    """toutes les valeurs du modèle, à partir des séries {motif: Serie}"""
    import time
    prev = {}; t0 = time.time()
    # contrôle : quelques valeurs de détail de unite_series.c, contre le produit direct sur les nombres premiers
    tir = np.random.default_rng(2026); pire = 0.0; dir_ = lambda U: serie_directe(U, P, ens)
    for T in ((2,), (6,), (4, 6), (2, 6, 8)):
        if T not in SS:
            continue
        se = SS[T]; ds = (0,) + T; motif = [-d for d in ds]; S = ens(motif); spec = {d2 - d1 for d1 in ds for d2 in ds if d2 > d1}
        for j in list(range(2, 62, 2)) + [int(v) for v in tir.choice(se.pj, 30)]:
            i = int(np.searchsorted(se.pj, j))
            e = [abs(se.val["C+"][i] - dir_(motif + [j]) / S), abs(se.val["M"][i] - dir_([0, j]))]
            if j not in spec:
                e.append(abs(se.val["N"][i] - dir_(motif + [j - d for d in ds]) / S ** 2))
            if j not in ds:
                e.append(abs(se.val["C-"][i] - dir_(motif + [-j]) / S))
            pire = max(pire, max(e))
    prev[("detail",)] = pire
    for T, se in SS.items():
        for n in range(11, 23):
            if jalon(n) <= se.Jmax:
                prev[("route", T, n)] = route(se, jalon(n), ens)
        # les sommes de RN(j) - 1 (pour la partie 3), à chaque bord de bloc J : la somme brute pour 0 < j < J, et les sommes lissées,
        # où chaque j est pesé par 1 - j / J, ou par (1 - j / J)² (toutes se tirent des moments des blocs)
        ds = (0,) + T; spec = {d2 - d1 for d1 in ds for d2 in ds if d2 > d1}
        jp, rp = se.points("N", 1, J0 + 1); g = np.array([int(j) not in spec for j in jp])
        tous = np.array([j for j in range(1, J0 + 1) if j not in spec], dtype=np.float64)
        d0 = float(rp[g].sum()) - len(tous); d1 = float(np.dot(rp[g], jp[g])) - float(tous.sum()); d2 = float(np.dot(rp[g], jp[g] ** 2)) - float((tous ** 2).sum())
        b0 = int(np.searchsorted(se.Ei, J0 + 1)); m = se.mom["N"][b0:]; E = se.E[b0:]; F = se.F[b0:]; W = F - E
        c0 = d0 + np.cumsum(m[:, 0]); c1 = d1 + np.cumsum(m[:, 0] * E + m[:, 1] * W); c2 = d2 + np.cumsum(m[:, 0] * E ** 2 + 2 * E * W * m[:, 1] + W ** 2 * m[:, 2])
        if T in NOMS:
            prev[("cumul", T)] = np.vstack([F, c0, c0 - c1 / F, c0 - 2 * c1 / F + c2 / F ** 2])
        if journal:
            print(f"      ({T} : fait, {time.time() - t0:.0f} s)", file=journal, flush=True)
    return prev


def dit(*a):
    print(*a, flush=True)


def ajuste(lx, v, a=None, degre=2):
    """moindres carrés : v = a + c_1 / ln x + ... + c_degre / ln^degre x ; a est libre si on ne le donne pas.
    Renvoie (a, [c_1, ..., c_degre]) et le plus grand écart entre l'ajustement et les points."""
    lx = np.asarray(lx, dtype=np.float64); v = np.asarray(v, dtype=np.float64)
    A = np.vstack([lx ** -i for i in range(0 if a is None else 1, degre + 1)]).T
    c, *_ = np.linalg.lstsq(A, v if a is None else v - a, rcond=None)
    aj = (float(c[0]), [float(u) for u in c[1:]]) if a is None else (float(a), [float(u) for u in c])
    return aj, float(np.abs(courbe(aj, lx) - v).max())


def courbe(aj, lx):
    a, c = aj
    return a + sum(ci / lx ** (i + 1) for i, ci in enumerate(c))


def fr(v, n=3):
    return f"{v:.{n}f}"


if __name__ == "__main__":
    import time
    import unite_motifs_modele as MM
    import unite_de_hasard as U
    import unite_motifs as UM
    args = list(sys.argv[1:]); nom_json = nom_valeurs = dossier = None
    for c in ("--json", "--valeurs", "--series"):
        if c in args:
            i = args.index(c); v = args[i + 1]; del args[i:i + 2]
            if c == "--json": nom_json = v
            elif c == "--valeurs": nom_valeurs = v
            else: dossier = v
    P = MM.crible(2 * 10 ** 7)
    _memo = {}

    def ens(Uv):
        c = tuple(sorted(set(Uv)))
        if c not in _memo:
            _memo[c] = MM.serie_ensemble(list(c), P)
        return _memo[c]

    # ---- les valeurs du modèle : la route de 0 à x, pour x = 10^5,5 ... 10^11
    if dossier:
        manque = [os.path.join(dossier, f"{nom}_{p}.blocs") for nom, parts, _ in LOTS for p in parts if not os.path.exists(os.path.join(dossier, f"{nom}_{p}.blocs"))]
        if manque:
            sys.exit("il manque des sorties de unite_series.c (par exemple " + manque[0] + "). Pour les refaire :\n" + FAIRE)
        prev = calcule_valeurs(charge([([os.path.join(dossier, f"{nom}_{p}") for p in parts], motifs) for nom, parts, motifs in LOTS]), ens, P, sys.stderr)
        if nom_valeurs:
            ecrit_valeurs(prev, nom_valeurs)
    else:
        prev = lit_valeurs(os.path.join(ICI, "unite_limite_valeurs.txt"))
    val = lambda T, n: prev[("route", T, n)]
    a_n = lambda T: [n for n in range(11, 23) if ("route", T, n) in prev]
    B = {"limite": {str(k): v for k, v in LIMITE.items()}}

    dit("LE CALCUL D'APRÈS HARDY ET LITTLEWOOD, POUSSÉ DE 10^7 À 10^11, ET LA LIMITE DE L'UNITÉ DE HASARD")
    dit("(variance du compte recentré sur la route de 0 à x, divisée par le compte prévu ; un tirage au hasard : 1 ; l'unité en est la racine)")
    dit("")
    dit("1. CONTRÔLE : le nouveau calcul (sommes par blocs de unite_series.c, poids ajoutés ici) retrouve l'ancien (unite_motifs_cinquieme.txt)")
    ref = {}; T = None
    for l in open(os.path.join(ICI, "unite_motifs_cinquieme.txt"), encoding="utf-8"):
        if l.startswith("MOTIF"):
            T = tuple(int(v) for v in l[l.index("(") + 1:l.index(")")].replace(",", " ").split())
        elif l.strip().startswith("x = 10^"):
            m = l.split(); ref[(T, round(2 * float(m[2][3:])))] = (float(m[10]), float(m[14]), float(m[-1]))
    pire = 0.0
    for T in ((2,), (4, 6), (2, 6, 8)):
        for n in range(11, 16):
            r = val(T, n); o = ref[(T, n)]; pire = max(pire, abs(r[0] - o[0]), abs(r[1] - o[1]), abs(r[2] - o[2]))
        r = val(T, 15); o = ref[(T, 15)]
        dit(f"   {NOMS[T]:38s} x = 10^7,5 : recentrée {r[0]:.5f} (ancien calcul {o[0]:.5f}) ; sans recentrer {r[1]:+.5f} ({o[1]:+.5f}) ; pente / k S {r[2]:.5f} ({o[2]:.5f})")
    assert pire < 1.5e-5, pire
    dit(f"   sur les 15 routes communes (trois motifs, x = 10^5,5 à 10^7,5), plus grand écart entre les deux calculs : {pire:.1e} (l'ancien est écrit à 5 décimales)")
    pd = prev[("detail",)]; assert pd < 1e-8, pd
    dit(f"   et pour 240 décalages j pris un à un (quatre motifs ; j petits, ou tirés au sort jusqu'à 10^11), les séries RN, RC et RM de unite_series.c")
    dit(f"   et le produit direct sur les nombres premiers diffèrent d'au plus {pd:.1e}")
    B["controle"] = {"routes": pire, "detail": pd}

    dit("")
    dit("2. LE CALCUL POUSSÉ PLUS LOIN : la route de 0 à x")
    dit("   pour chaque x : variance du compte recentré / moyenne ; (sans recentrer) ; [pente du compte sur les nombres premiers, divisée par k S]")
    B["motifs"] = {}
    for T in ((2,), (4,), (6,), (4, 6), (2, 6), (2, 6, 8)):
        dit(f"   {NOMS[T]}")
        for n in a_n(T):
            r = val(T, n)
            dit(f"      x = 10^{n / 2:<4.1f} : {r[0]:.5f}   ({r[1]:+.5f})   [{r[2]:.5f}]      unité {math.sqrt(r[0]):.4f}")
        B["motifs"][",".join(map(str, T))] = {"nom": NOMS[T], "log10_x": [n / 2 for n in a_n(T)], "recentree": [float(val(T, n)[0]) for n in a_n(T)],
                                             "brute": [float(val(T, n)[1]) for n in a_n(T)], "pente": [float(val(T, n)[2]) for n in a_n(T)]}
    dit("   moyennes sur les échantillons (ceux de unite_modele.py et de unite_motifs_modele.py), calculées jusqu'à 10^10")
    fam = {"paires, 3 ne divise pas h": [(h,) for h in ECH_PAIRES["3 ne divise pas h"]], "paires, 3 divise h": [(h,) for h in ECH_PAIRES["3 divise h"]],
           "triplets": ECH_TRIPLETS, "quadruplets": ECH_QUADRUPLETS}
    moy = {}
    for nom, Ts in fam.items():
        ns = [n for n in range(11, 23) if all(n in a_n(T) for T in Ts)]
        m = np.array([[val(T, n)[0] for T in Ts] for n in ns]); moy[nom] = (ns, m.mean(axis=1))
        dit(f"   {nom} ({len(Ts)} motifs)")
        dit("      " + " ; ".join(f"10^{n / 2:.1f} : {v:.4f} (de {lo:.3f} à {hi:.3f})" for n, v, lo, hi in zip(ns, m.mean(axis=1), m.min(axis=1), m.max(axis=1))))
    na, nb = 334, 166                                                                  # parmi les 500 écarts de unite_ecarts.c : ceux que 3 ne divise pas, et les autres
    ns = moy["paires, 3 ne divise pas h"][0]
    moy["paires"] = (ns, (na * moy["paires, 3 ne divise pas h"][1] + nb * moy["paires, 3 divise h"][1]) / (na + nb))
    dit("   paires, les deux familles pesées comme parmi les 500 écarts (334 et 166)")
    dit("      " + " ; ".join(f"10^{n / 2:.1f} : {v:.4f}" for n, v in zip(*moy["paires"])))
    B["moyennes"] = {nom: {"log10_x": [n / 2 for n in ns], "recentree": [float(v) for v in vs]} for nom, (ns, vs) in moy.items()}

    dit("")
    dit("3. LA LIMITE")
    dit("   Le raisonnement (il est écrit dans le dossier, section « Où s'arrête l'unité de hasard ? ») : dans la variance du compte, les couples")
    dit("   d'exemplaires du motif décalés de j comptent pour S² (RN(j) - 1) fois un poids presque constant. RN vaut 1 en moyenne sur TOUS les j d'une")
    dit("   période, y compris j = 0, où il vaut bien plus que 1 ; or j = 0 n'est pas un couple. La somme sur les j non nuls, jusqu'à J, vaut donc")
    dit("   à peu près - (ln J)^k / (k! S) (les deux signes de j ensemble), et la variance, divisée par la moyenne, tend vers 1 - 1 / k!.")
    dit("   Pour k = 1 (les nombres premiers seuls), c'est le résultat connu : la somme des S({0, j}) - 1 jusqu'à J vaut - (ln J) / 2, et la limite est 0.")
    dit("   a) la somme des RN(j) - 1 pour 0 < j < J (un seul signe de j). Le raisonnement annonce un polynôme de degré k en ln J, dont le")
    dit("      premier terme est - (ln J)^k / (2 k! S). La somme brute saute à chaque j très divisible ; on regarde donc les sommes lissées,")
    dit("      où chaque j est pesé par 1 - j / J, ou par (1 - j / J)² : elles doivent suivre un polynôme de même premier terme.")
    dit("      On ajuste un polynôme de degré k, tous coefficients libres, et on donne le premier coefficient divisé par celui qu'on annonce (attendu : 1).")
    B["cumul"] = {}
    for T in ((2,), (4,), (6,), (4, 6), (2, 6), (2, 6, 8)):
        k = len(T) + 1; S = ens([0] + [-d for d in T]); F, C, C1, C2 = prev[("cumul", T)]; lj = np.log(F)
        c_ann = -1 / (2 * math.factorial(k) * S); dJ = int(round(math.log10(F[-1])))

        def premier(y, bas):
            g = F >= bas; co = np.polyfit(lj[g], y[g], k)
            return float(co[0] / c_ann), float(np.abs(np.polyval(co, lj[g]) - y[g]).max())

        rap = {(nom, bas): premier(y, 10.0 ** bas) for nom, y in (("brute", C), ("lissee", C1), ("lissee2", C2)) for bas in (5, 6, 7)}
        dit(f"      {NOMS[T]} (S = {S:.4f} ; premier terme annoncé : {c_ann:+.5f} (ln J)^{k}) ; sommes jusqu'à J = 10^{dJ}")
        dit("         somme lissée une fois : " + " ; ".join(f"J = 10^{d} : {C1[np.searchsorted(F, 10.0 ** d)]:+.2f}" for d in range(5, dJ + 1)))
        for nom, titre in (("lissee", "somme lissée une fois "), ("lissee2", "somme lissée deux fois")):
            dit(f"         {titre} : " + " ; ".join(f"J de 10^{bas} à 10^{dJ} : {rap[(nom, bas)][0]:.3f} (polynôme suivi à {rap[(nom, bas)][1]:.3f} près)" for bas in (5, 6, 7)))
        g = F >= 1e5; pes = {nom: float(np.polyfit(lj[g], y[g], k, w=np.sqrt(F[g] / 1e5))[0] / c_ann) for nom, y in (("lissee", C1), ("lissee2", C2))}
        dit(f"         si l'on pèse chaque point selon son bruit, qui diminue comme 1 / racine(J) (J de 10^5 à 10^{dJ}) : {pes['lissee']:.3f} (lissée une fois), {pes['lissee2']:.3f} (deux fois)")
        dit(f"         (somme brute, J de 10^5 à 10^{dJ} : {rap[('brute', 5)][0]:.2f} ; elle s'écarte de son polynôme de {rap[('brute', 5)][1]:.0f} : trop de bruit pour conclure)")
        pas = max(1, len(F) // 400)
        B["cumul"][",".join(map(str, T))] = {"S": S, "annonce": c_ann, "log10_J": [float(v) for v in np.log10(F[::pas])], "brute": [float(v) for v in C[::pas]], "lissee": [float(v) for v in C1[::pas]],
                                            "rapports": {f"{nom}_{bas}": rap[(nom, bas)][0] for nom, bas in rap}, "ecarts": {f"{nom}_{bas}": rap[(nom, bas)][1] for nom, bas in rap}, "peses": pes}
    dit("   b) la variance elle-même, ajustée sur tous les points calculés (x de 10^5,5 à 10^11, ou à 10^10 pour les moyennes) par a + b / ln x + c / ln² x (+ d / ln³ x)")
    dit("      d'abord la limite a laissée libre, avec deux puis trois termes ; ensuite a = 1 - 1 / k! imposé, avec trois termes ; enfin une épreuve :")
    dit("      on refait l'ajustement à limite imposée sans les deux derniers points, et on regarde de combien il les manque")
    B["ajustements"] = {}
    series_aj = [(NOMS[T], len(T) + 1, [n / 2 for n in a_n(T)], [val(T, n)[0] for n in a_n(T)]) for T in ((2,), (4,), (6,), (4, 6), (2, 6), (2, 6, 8))]
    series_aj += [(nom, {"p": 2, "t": 3, "q": 4}[nom[0]], [n / 2 for n in moy[nom][0]], list(moy[nom][1])) for nom in ("paires", "triplets", "quadruplets")]
    for nom, k, lg, v in series_aj:
        lx = np.array(lg) * math.log(10); v = np.array(v)
        (al, cl), el = ajuste(lx, v, None, 2); (al3, cl3), el3 = ajuste(lx, v, None, 3); (af, cf), ef = ajuste(lx, v, LIMITE[k], 3)
        (ap, cp), _ = ajuste(lx[:-2], v[:-2], LIMITE[k], 3); ann = courbe((ap, cp), lx[-2:])
        dit(f"      {nom:38s} : limite libre a = {al:.3f} (deux termes, à {el:.4f} près), {al3:.3f} (trois termes, à {el3:.4f} près)   |   a = {LIMITE[k]:.4f} imposé : à {ef:.5f} près"
            f"   |   épreuve : {ann[0] - v[-2]:+.4f} et {ann[1] - v[-1]:+.4f}")
        B["ajustements"][nom] = {"k": k, "log10_x": lg, "valeurs": [float(u) for u in v], "libre": [al] + cl, "ecart_libre": el, "libre3": [al3] + cl3, "ecart_libre3": el3,
                                 "impose": [af] + cf, "ecart_impose": ef, "epreuve": [float(ann[0] - v[-2]), float(ann[1] - v[-1])]}

    # ---- la mesure, décade par décade
    dit("")
    dit("4. LE MODÈLE À CÔTÉ DE LA MESURE, décade par décade (carré de l'unité ; entre parenthèses, l'unité)")
    dit("   mesurée : comme dans unite_de_hasard.py et unite_motifs.py (moyenne sur tous les motifs et les jalons de la décade ; ± : dispersion entre motifs)")
    dit("   prévue  : la moyenne de l'échantillon, calculée au milieu de la décade jusqu'à 10^9,5 ; au-delà (marqué *), prolongée par l'ajustement à limite imposée")
    xs, cum, npr, s1 = U.lire([os.path.join(ICI, "unite_ecarts_paires.txt"), os.path.join(ICI, "unite_ecarts_premiers.txt")])
    hs = 2 * np.arange(1, cum.shape[1] + 1); Pp, S, Li = U.comptes_prevus(xs, hs); Mx = s1 - Li
    nX = round(math.log10(int(xs[-1]))); grille = set(U.GRILLE)
    sel = np.array([int(x) in grille and x >= 10 ** 6 for x in xs])
    zc2 = ((cum - Pp - 2 * S[None, :] * Mx[:, None]) ** 2 / Pp)[sel]
    decs = np.minimum(np.floor(np.log10(xs[sel].astype(np.float64)) + 1e-9).astype(int), nX - 1)
    mesure = {"paires": {d: zc2[decs == d].mean(axis=0) for d in range(6, nX)}}
    del zc2, cum, Pp
    xs, tri, qua, cum, npr, sk = UM.lire([os.path.join(ICI, "unite_motifs_comptes.txt"), os.path.join(ICI, "unite_motifs_premiers.txt")])
    motifs = tri + qua; nT = len(tri); Pp, S, I = UM.comptes_prevus(xs, motifs); x0 = float(xs[0])
    Mk = {k: -math.sqrt(x0) / math.log(x0) ** k + (sk[k - 2] - sk[k - 2][0]) - (I[:, k - 3] - I[0, k - 3]) for k in (3, 4)}
    zc2 = np.empty(Pp.shape)
    for j, T in enumerate(motifs):
        k = len(T) + 1; zc2[:, j] = (cum[:, j] - Pp[:, j] - k * S[j] * Mk[k]) ** 2 / Pp[:, j]
    gm = set(UM.GRILLE); sel = np.array([int(x) in gm for x in xs]); zg = zc2[sel]
    dec = np.minimum(np.floor(np.log10(xs[sel].astype(np.float64)) + 1e-9).astype(int), nX - 1)
    mesure["triplets"] = {d: zg[dec == d][:, :nT].mean(axis=0) for d in range(6, nX)}
    mesure["quadruplets"] = {d: zg[dec == d][:, nT:].mean(axis=0) for d in range(7, nX)}
    B["comparaison"] = {}
    for nom in ("paires", "triplets", "quadruplets"):
        k = {"p": 2, "t": 3, "q": 4}[nom[0]]; aj = B["ajustements"][nom]["impose"]; aj = (aj[0], aj[1:])
        ns, vs = moy[nom]; exact = dict(zip(ns, vs))
        lx4 = np.array([n / 2 for n in ns[:4]]) * math.log(10); dr = np.polyfit(1 / lx4, vs[:4], 1)                # la droite des quatre premiers points (10^5,5 à 10^7) : le pari d'avant
        dit(f"   {nom} ({len(next(iter(mesure[nom].values())))} motifs mesurés ; limite du modèle : {LIMITE[k]:.4f}, unité {math.sqrt(LIMITE[k]):.3f})")
        dit("      décade            mesurée                    prévue                 (ancienne droite des quatre premiers points)")
        rec = {"decades": [], "mesuree": [], "erreur": [], "prevue": [], "calculee": [], "droite": []}
        for d, pe in mesure[nom].items():
            l = (d + 0.5) * math.log(10); me, et = float(pe.mean()), float(pe.std() / math.sqrt(len(pe)))
            calc = (2 * d + 1) in exact; pv = float(exact[2 * d + 1]) if calc else float(courbe(aj, l)); od = float(np.polyval(dr, 1 / l))
            dit(f"      10^{d:<2d} à 10^{d + 1:<2d}    {me:.3f} ± {et:.3f} ({math.sqrt(me):.3f})       {pv:.3f}{' ' if calc else '*'} ({math.sqrt(pv):.3f})          {od:.3f} ({math.sqrt(od):.3f})")
            for c, u in zip(("decades", "mesuree", "erreur", "prevue", "calculee", "droite"), (d, me, et, pv, calc, od)):
                rec[c].append(u)
        B["comparaison"][nom] = rec

    dit("")
    dit("5. ET PLUS LOIN ? l'unité prévue par le modèle (racine de l'ajustement à limite imposée ; au-delà de 10^11 c'est un prolongement, pas un calcul)")
    loin = (13, 15, 20, 30, 50, 100, 1000)
    dit("      x                                  " + "".join(f"10^{d:<8d}" for d in loin) + "limite")
    B["loin"] = {"log10_x": list(loin)}
    for nom, k, _, _ in series_aj:
        aj = B["ajustements"][nom]["impose"]; u = [math.sqrt(courbe((aj[0], aj[1:]), d * math.log(10))) for d in loin]
        dit(f"      {nom:38s} " + "".join(f"{v:<11.3f}" for v in u) + f"{math.sqrt(LIMITE[k]):.3f}")
        B["loin"][nom] = u
    dit("")
    dit("   Ce que cela dit : dans le modèle, l'unité des paires monte vers 0,707 (un sur racine de deux), celle des triplets vers 0,913, celle des")
    dit("   quadruplets vers 0,979 ; mais si lentement (l'écart à la limite diminue comme 1 / ln x) qu'aucun crible ne les y verra arriver.")
    dit("   Ce que cela ne dit pas : que les nombres premiers suivent le modèle jusque-là. C'est la limite d'une conjecture, pas un théorème.")
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
