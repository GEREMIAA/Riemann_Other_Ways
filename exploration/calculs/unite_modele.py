#!/usr/bin/env python3
"""unite_modele.py : d'où vient la « moitié d'un tirage au hasard » ? Ce que prévoient Hardy et Littlewood.

unite_de_hasard.py mesure que l'écart d'un compte de paires, autour de son centre, vaut à peu près la moitié de ce que donnerait un
tirage au hasard. Ici on calcule ce que prévoit, pour la même quantité, la conjecture de Hardy et Littlewood prise pour deux, trois et
quatre nombres premiers à la fois : c'est le calcul de liens_entre_ecarts.py (section « Pourquoi l'écart 6 suit-il les cousins ? »),
refait pour tous les écarts jusqu'à 1 000 et pour des fenêtres bien plus larges, jusqu'à la route entière, où la densité 1 / ln t
change d'un bout à l'autre.

Le modèle. Dans une fenêtre a < q <= b, soit N le nombre de paires (q - h, q) de nombres premiers, et M la somme des 1 / ln p sur les
nombres premiers p de la fenêtre. Si l'on croit Hardy et Littlewood (la probabilité que les nombres n + t, pour t dans un ensemble T de
k entiers, soient tous premiers est S(T) fois le produit des 1 / ln(n + t)), on sait écrire :
    moyenne de N = S(h) * somme des w(t),                              w(t) = 1 / (ln t * ln(t - h))
    Var(N)    = moyenne + 2 * somme sur j >= 1 de [ S4(j) - S(h)² ] * (somme des w(t) w(t + j))              deux paires, décalées de j
                (pour j = h les deux paires partagent un nombre : trois nombres, série S3 ; et on retire le terme j = 0)
    Var(M)    = somme des (1 / ln³ t)(1 - 1 / ln t) + 2 * somme sur j >= 1 de [ S2(j) - 1 ] * (somme des u(t) u(t + j)),     u(t) = 1 / ln² t
    Cov(N, M) = somme sur j de [ S3'(j) - S(h) ] * (somme des w(q) u(q + j)) + les deux cas où le nombre premier est l'un des deux de la paire
où S4(j), S3'(j), S2(j) sont les séries singulières de {-h, 0, j - h, j}, {-h, 0, j} et {0, j}. Un tirage au hasard donnerait Var(N) = moyenne.
Les termes en S(...) - (produit) sont petits un par un, de moyenne nulle, mais il y en a autant que la fenêtre est large.

Ce qu'on en tire :
    Var(N) / moyenne                      la variance du compte, à comparer à 1 ;
    Cov(N, M) / Var(M)                    de combien le compte des paires suit les nombres premiers : la formule du centre dit 2 S(h) ;
    Var(N - 2 S(h) M) / moyenne           la variance du compte une fois le centre retiré : c'est le carré de l'unité mesurée.

Ce que le programme sort :
  1. un contrôle : pour une fenêtre étroite à densité fixe, il retrouve les nombres de liens_entre_ecarts.txt ;
  2. pour des fenêtres de plus en plus larges, la variance prévue à côté de la variance mesurée sur les 500 écarts de unite_ecarts.c,
     pour les écarts que 3 divise et pour les autres, sans retirer le centre puis en le retirant ;
  3. la route entière (de 0 à x), pour x = 10^5,5, 10^6, 10^6,5 et 10^7 : là le modèle se trompe sur les nombres premiers eux-mêmes
     (il leur donne une variance négative), mais ce qu'il dit du compte recentré garde un sens, et c'est ce qu'on compare à la mesure ;
  4. un essai de prolongement : la valeur prévue pour la route suit de près une droite en 1 / ln x ; on la prolonge jusqu'à 10^13,
     où le modèle n'est plus calculable ici, et on la compare à l'unité mesurée décade par décade.

usage : python unite_modele.py [fichiers de unite_ecarts.c] [--json f.json] [--garde f.npz]       (à côté de unite_de_hasard.py)
        une demi-heure sur un cœur, 3 Go. Avec --garde, les valeurs du modèle (qui ne dépendent pas des comptes du crible) sont
        écrites dans f.npz, et relues au passage suivant.

HONNÊTETÉ : le modèle est une conjecture, et ce n'est pas un vrai tirage : ses « variances » peuvent être négatives. Pour les nombres
premiers eux-mêmes, Montgomery et Soundararajan (2004) ne l'emploient que pour des fenêtres bien plus étroites que x. Un accord avec la
mesure, même serré, n'est pas une démonstration. Rien ici ne touche à l'hypothèse de Riemann.
"""
import sys, os, math, json, random, time
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np
import unite_de_hasard as U
import phrase_ecarts as E
from decimal import Decimal

PT = 500                                   # jusqu'à 500 : on compte les restes un par un ; au-delà, p ne divise aucun écart h <= 1000
LIENS = {(2, 10 ** 4): 0.9086, (2, 10 ** 6): 0.8231, (2, 10 ** 7): 0.7705, (6, 10 ** 4): 0.9970, (6, 10 ** 6): 0.8822}      # liens_entre_ecarts.txt, colonne « prévue »


def crible(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def queue(m, P):
    """produit, sur les nombres premiers p > PT, de (1 - m/p) / (1 - 1/p)^m : celui d'un ensemble de m nombres qui ne se confondent pas
    modulo p. La liste P s'arrête ; au-delà, le logarithme du produit vaut - m (m - 1) / 2 fois la somme des 1/p², qu'on estime par
    l'intégrale de dt / (t² ln t). Ce reste est minuscule (quelques milliardièmes), mais les variances de N et de M sont des différences
    de très grands nombres, et il y compte ; la variance du compte recentré, elle, n'en dépend pas."""
    g = P[P > PT].astype(np.float64); n = float(P[-1]); z = math.log(n)
    reste = (1 - 1 / z + 2 / z ** 2 - 6 / z ** 3 + 24 / z ** 4) / (n * z)
    return math.exp(float(np.sum(np.log1p(-m / g) - m * np.log1p(-1 / g))) - m * (m - 1) / 2 * reste)


def series(h, J, P):
    """S4(j), série singulière de {-h, 0, j - h, j}, pour j = 0..J (les cases 0 et h ne servent pas) ; puis S(h) et S3, celle de {-h, 0, h}.
    Série singulière d'un ensemble de k entiers : produit sur p de (1 - nu_p / p) / (1 - 1/p)^k, nu_p = nombre de restes distincts modulo p."""
    val = np.ones(J + 1); S2 = S3 = 1.0
    for p in P[P <= PT]:
        p = int(p); d = 1 - 1 / p
        tab = np.array([(1 - len({(-h) % p, 0, (r - h) % p, r}) / p) / d ** 4 for r in range(p)])
        val *= np.resize(tab, J + 1)                                                   # le facteur ne dépend que de j modulo p
        S2 *= (1 - len({(-h) % p, 0}) / p) / d ** 2
        S3 *= (1 - len({(-h) % p, 0, h % p}) / p) / d ** 3
    val *= queue(4, P)                                                                 # au-delà : quatre restes distincts, sauf si p divise j, j - h ou j + h
    S2 *= queue(2, P)
    S3 *= queue(3, P)
    for p in P[(P > PT) & (P <= J + h)]:
        p = int(p); f2 = (1 - 2 / p) / (1 - 4 / p); f3 = (1 - 3 / p) / (1 - 4 / p)
        val[p::p] *= f2                                                                # p divise j : deux restes
        val[h % p::p] *= f3                                                            # p divise j - h : trois restes
        val[(-h) % p::p] *= f3                                                         # p divise j + h : trois restes
    return val, S2, S3


def fenetre_fixe(h, L, l, sv):
    """variance / moyenne pour une fenêtre de largeur L où la densité ne change pas (l = ln x) : le calcul de liens_entre_ecarts.py"""
    val, S2, S3 = sv
    j = np.arange(1, L); a = val[1:L] - S2 * S2
    som = 2 * float(np.sum((L - j) * a)) / l ** 4
    if h < L:
        som += -2 * (L - h) * (val[h] - S2 * S2) / l ** 4 + 2 * (L - h) * (S3 / l ** 3 - S2 * S2 / l ** 4)
    return 1 + (som - L * S2 * S2 / l ** 4) / (S2 * L / l ** 2)


def series3(h, L, P):
    """S3'(j), série singulière de {-h, 0, j}, pour j = -L..L (rangée à l'indice j + L) ; les cases j = 0 et j = -h ne servent pas"""
    n = 2 * L + 1; val = np.ones(n)
    for p in P[P <= PT]:
        p = int(p); d = 1 - 1 / p
        tab = np.array([(1 - len({(-h) % p, 0, r}) / p) / d ** 3 for r in range(p)])
        val *= np.resize(np.roll(tab, L % p), n)                                       # l'indice i porte j = i - L
    val *= queue(3, P)
    for p in P[(P > PT) & (P <= L + h)]:
        p = int(p); f = (1 - 2 / p) / (1 - 3 / p)
        val[L % p::p] *= f                                                             # p divise j
        val[(L - h) % p::p] *= f                                                       # p divise j + h
    return val


def series2(L, P):
    """S2(j), série singulière de {0, j}, pour j = 0..L (nulle si j est impair)"""
    val = np.ones(L + 1)
    for p in P[P <= PT]:
        p = int(p); d = 1 - 1 / p
        val *= np.resize(np.array([(1 - len({0, r}) / p) / d ** 2 for r in range(p)]), L + 1)
    val *= queue(2, P)
    for p in P[(P > PT) & (P <= L)]:
        p = int(p); val[p::p] *= (1 - 1 / p) / (1 - 2 / p)
    return val


def fenetre(h, a, b, sv, s3, s2):
    """pour la fenêtre a < q <= b (a >= h + 2), la densité changeant avec t : renvoie Var(N) / moyenne, Cov(N, M) / Var(M), Var(M), et
    Var(N - 2 S(h) M) / moyenne"""
    L = b - a; val, S2, S3 = sv
    t = np.arange(a + 1, b + 1, dtype=np.float64); lt = np.log(t)
    w = 1 / (lt * np.log(t - h)); u = 1 / lt ** 2
    n = 1 << int(math.ceil(math.log2(2 * L)))
    Fw = np.fft.rfft(w, n); Fu = np.fft.rfft(u, n)
    Cww = np.fft.irfft(Fw * np.conj(Fw), n)[:L]                                        # Cww[j] = somme des w(t) w(t + j)
    Cuu = np.fft.irfft(Fu * np.conj(Fu), n)[:L]
    X = np.fft.irfft(np.conj(Fw) * Fu, n)                                              # X[j modulo n] = somme des w(q) u(q + j)
    del Fw, Fu
    mu = S2 * float(w.sum())
    # Var(N)
    aj = val[:L] - S2 * S2; aj[0] = 0.0
    partage = 0.0
    if h < L:
        aj[h] = 0.0
        c3 = float(np.sum(1 / (np.log(t[:-h] - h) * lt[:-h] * np.log(t[:-h] + h))))    # les trois nombres t - h, t, t + h
        partage = 2 * (S3 * c3 - S2 * S2 * float(Cww[h]))
    varN = mu + 2 * float(np.dot(aj, Cww)) + partage - S2 * S2 * float(Cww[0])
    # Var(M)
    bj = s2[:L] - 1.0; bj[0] = 0.0
    varM = float(np.sum(u / lt * (1 - 1 / lt))) + 2 * float(np.dot(bj, Cuu))
    # Cov(N, M)
    c = len(s3) // 2
    cj = s3[c - (L - 1):c + L] - S2                                                    # S3'(j) - S(h), pour j = -(L - 1)..L - 1
    cj[L - 1] = 0.0                                                                    # j = 0 : le nombre premier est q
    if h < L:
        cj[L - 1 - h] = 0.0                                                            # j = -h : c'est q - h
    cov = float(np.dot(cj, np.concatenate([X[n - (L - 1):], X[:L]])))
    cov += S2 * float(np.sum(w / lt * (1 - 1 / lt)))                                   # le nombre premier est q
    dans = t - h > a; lth = np.log(t[dans] - h)
    cov += S2 * float(np.sum(w[dans] / lth * (1 - 1 / lth)))                           # c'est q - h, s'il est dans la fenêtre
    beta = 2 * S2
    return varN / mu, cov / varM, varM, (varN - 2 * beta * cov + beta * beta * varM) / mu


def dit(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    args = list(sys.argv[1:]); nom_json = nom_garde = None
    if "--json" in args:
        i = args.index("--json"); nom_json = args[i + 1]; del args[i:i + 2]
    if "--garde" in args:
        i = args.index("--garde"); nom_garde = args[i + 1]; del args[i:i + 2]
    noms = args or [os.path.join(ICI, "unite_ecarts_paires.txt"), os.path.join(ICI, "unite_ecarts_premiers.txt")]
    t0 = time.time()
    xs, cum, npr, s1 = U.lire(noms); G = cum.shape[1]; hs = 2 * np.arange(1, G + 1)
    P, S, Li = U.comptes_prevus(xs, hs)
    Mx = s1 - Li                                                                       # M(x), d'après les nombres premiers du crible
    fam = {"3 ne divise pas h": hs % 3 != 0, "3 divise h": hs % 3 == 0}
    # l'unité mesurée, décade par décade et famille par famille (comme unite_de_hasard.py) : pour la partie 4
    X = int(xs[-1]); nX = round(math.log10(X)); grille = set(U.GRILLE)
    sel = np.array([int(x) in grille and x >= 10 ** 6 for x in xs])
    zc2 = ((cum - P - 2 * S[None, :] * Mx[:, None]) ** 2 / P)[sel]
    decs = np.minimum(np.floor(np.log10(xs[sel].astype(np.float64)) + 1e-9).astype(int), nX - 1)
    unite2 = {nom: [float(zc2[decs == d][:, m].mean()) for d in range(6, nX)] for nom, m in list(fam.items()) + [("tous", hs > 0)]}
    del zc2
    garde = xs <= 10 ** 8 + 1                                                          # le modèle n'est calculé que jusqu'à 10^7 : on ne garde que le début
    xs, cum, P, Mx = xs[garde], cum[garde], P[garde], Mx[garde]
    lisse = -np.array([float(E.Li2(Decimal(int(x)).sqrt())) for x in xs]) / 4
    Db = cum - P - 2 * S[None, :] * lisse[:, None]                                     # l'écart, une fois retiré le seul retard régulier (les carrés), que le modèle ignore
    Dc = cum - P - 2 * S[None, :] * Mx[:, None]                                        # l'écart, une fois retiré le centre attendu
    ix = {int(x): i for i, x in enumerate(xs)}
    gr = [g for g in U.GRILLE if g <= xs[-1]]                                          # gr[k] = 10^(5 + k/200)
    tir = random.Random(2026)
    ech = {"3 ne divise pas h": sorted({2, 4} | set(tir.sample([int(h) for h in hs if h % 3], 12))),
           "3 divise h": sorted({6} | set(tir.sample([int(h) for h in hs if h % 3 == 0], 12)))}
    Pr = crible(2 * 10 ** 7)
    B = {"echantillon": ech, "fenetres": [], "route": []}
    dit("CE QUE PRÉVOIENT HARDY ET LITTLEWOOD POUR LA VARIANCE D'UN COMPTE DE PAIRES (un tirage au hasard : 1)")
    dit("")
    dit("1. CONTRÔLE : fenêtre étroite, densité fixe (ln x = ln 10^12), contre liens_entre_ecarts.txt (qui aligne ses fenêtres sur les multiples de 10)")
    for h in (2, 6):
        sv = series(h, 10 ** 7 if h == 2 else 10 ** 6, Pr)
        for L in (10 ** 4, 10 ** 6, 10 ** 7):
            if (h, L) in LIENS:
                v = fenetre_fixe(h, L, math.log(1e12), sv)
                assert abs(v - LIENS[(h, L)]) < 2e-3
                dit(f"   écart {h}, largeur {L:>8d} : {v:.4f}   (là-bas : {LIENS[(h, L)]:.4f})")
    del sv
    dit("   avec les nombres premiers, pour une fenêtre de 10 000 qui part de 10^12 (là-bas : variance / moyenne des nombres premiers 0,6162 ; corrélations 0,3595 et 0,4856) :")
    s2c = series2(10 ** 4, Pr)
    for h, ref in ((2, 0.3595), (6, 0.4856)):
        sv = series(h, 10 ** 4, Pr); vN, pente, vM, rec = fenetre(h, 10 ** 12, 10 ** 12 + 10 ** 4, sv, series3(h, 10 ** 4, Pr), s2c)
        l = math.log(10 ** 12 + 5000); mu = sv[1] * 10 ** 4 / l ** 2
        vp, cor = vM * l ** 3 / 10 ** 4, pente * vM / math.sqrt(vN * mu * vM)
        assert abs(vp - 0.6162) < 2e-3 and abs(cor - ref) < 2e-3
        dit(f"   écart {h} : variance / moyenne des nombres premiers {vp:.4f} ; corrélation entre le compte des paires et celui des nombres premiers {cor:+.4f} ; pente / 2 S(h) = {pente / (2 * sv[1]):.4f}")
    del sv, s2c

    plans = [(300, (1, 5, 20, 50, 100)), (500, (1, 5, 20))]                            # départ 10^6,5 puis 10^7,5 ; largeurs en pas de la grille (200 pas = une décade)
    routes = [(100, "10^5,5"), (200, "10^6"), (300, "10^6,5"), (400, "10^7")]          # la route entière, jusqu'à gr[k]
    Lmax = max([gr[k0 + k] - gr[k0] for k0, ks in plans for k in ks] + [gr[k] for k, _ in routes])
    prev = {(k0, k, nom): [] for k0, ks in plans for k in ks for nom in ech}
    prte = {(k, nom): [] for k, _ in routes for nom in ech}
    cle = lambda c: "_".join(str(v) for v in c)
    if nom_garde and os.path.exists(nom_garde):                                        # les valeurs du modèle, déjà calculées pour ce même échantillon
        z = np.load(nom_garde)
        assert json.loads(str(z["echantillon"])) == ech
        for d in (prev, prte):
            for c in d:
                d[c] = [tuple(v) for v in z[cle(c)]]
    else:
        s2 = series2(Lmax, Pr)
        for nom in ech:
            for h in ech[nom]:
                sv = series(h, Lmax, Pr); s3 = series3(h, Lmax, Pr)
                for k0, ks in plans:
                    for k in ks:
                        prev[(k0, k, nom)].append(fenetre(h, gr[k0], gr[k0 + k], sv, s3, s2))
                for k, _ in routes:
                    prte[(k, nom)].append(fenetre(h, h + 2, gr[k], sv, s3, s2))
                del sv, s3
                print(f"      (écart {h} : fait, {time.time() - t0:.0f} s)", file=sys.stderr, flush=True)
        if nom_garde:
            np.savez(nom_garde, echantillon=json.dumps(ech), **{cle(c): np.array(v) for d in (prev, prte) for c, v in d.items()})

    def mesure(Dx, i0, i1, m):
        """moyenne sur les écarts de la famille du carré de l'écart dans la fenêtre, divisé par le compte prévu ; et les valeurs écart par écart"""
        return (Dx[i1][m] - (Dx[i0][m] if i0 is not None else 0)) ** 2 / (P[i1][m] - (P[i0][m] if i0 is not None else 0))

    dit("")
    dit("2. DES FENÊTRES DE PLUS EN PLUS LARGES : variance / moyenne du nombre de paires dans la fenêtre de a à b")
    dit("   mesurée : moyenne, sur les écarts de la famille et sur 21 fenêtres voisines (a de un quart de décade avant à un quart de décade après),")
    dit("             du carré de l'écart au compte prévu, divisé par le compte prévu ; l'erreur type vient de la dispersion entre écarts")
    dit("             « brute » : on n'a retiré que le retard régulier ; « recentrée » : on a retiré le centre attendu 2 S(h) M")
    dit(f"   prévue  : moyenne sur un échantillon d'écarts tirés au sort dans la famille ({len(ech['3 ne divise pas h'])} et {len(ech['3 divise h'])} écarts)")
    for nom in ech:
        dit(f"             {nom} : " + ", ".join(str(h) for h in ech[nom]))
    for nom, m in fam.items():
        dit("")
        dit(f"   {nom}")
        dit("   départ      largeur (b / a)        brute : mesurée       prévue (de ... à ...)        recentrée : mesurée       prévue (de ... à ...)")
        for k0, ks in plans:
            for k in ks:
                rec = next((r for r in B["fenetres"] if r["depart"] == 5 + k0 / 200 and r["pas"] == k), None)
                if rec is None:
                    rec = {"depart": 5 + k0 / 200, "pas": k, "rapport": gr[k0 + k] / gr[k0]}; B["fenetres"].append(rec)
                pr = np.array(prev[(k0, k, nom)]); ligne = f"   10^{5 + k0 / 200:.1f}   {k:4d} pas ({gr[k0 + k] / gr[k0]:6.3f})  "
                rec[nom] = {}
                for cle, Dx, col in (("brute", Db, 0), ("recentree", Dc, 3)):
                    pe = np.mean([mesure(Dx, ix[gr[k1]], ix[gr[k1 + k]], m) for k1 in range(k0 - 50, k0 + 51, 5)], axis=0)
                    mes, et = float(pe.mean()), float(pe.std() / math.sqrt(m.sum()))
                    ligne += f"      {mes:.3f} ± {et:.3f}       {pr[:, col].mean():.3f} ({pr[:, col].min():.3f} à {pr[:, col].max():.3f})    "
                    rec[nom][cle] = {"mesuree": mes, "erreur_type": et, "prevue": float(pr[:, col].mean()), "prevue_min": float(pr[:, col].min()), "prevue_max": float(pr[:, col].max())}
                dit(ligne)

    dit("")
    dit("3. LA ROUTE ENTIÈRE, de 0 à x")
    dit("   mesurée : moyenne, sur les écarts de la famille et sur les 41 jalons de x / 10^0,1 à x * 10^0,1, du carré de l'écart recentré divisé par le compte prévu")
    dit("   prévue  : sur le même échantillon d'écarts ; le modèle donne aussi la pente du compte des paires sur les nombres premiers, que la formule du centre dit égale à 2 S(h)")
    for k, nomx in routes:
        rec = {"x": nomx, "log10_x": 5 + k / 200}; B["route"].append(rec)
        dit(f"   x = {nomx}")
        for nom, m in fam.items():
            pr = np.array(prte[(k, nom)]); Se = np.array([U.serie(h) for h in ech[nom]])
            pe = np.mean([mesure(Dc, None, ix[gr[k1]], m) for k1 in range(k - 20, k + 21)], axis=0)
            mes, et = float(pe.mean()), float(pe.std() / math.sqrt(m.sum()))
            pente = pr[:, 1] / (2 * Se)
            dit(f"      {nom:18s} : recentrée, mesurée {mes:.3f} ± {et:.3f}, prévue {pr[:, 3].mean():.3f} (de {pr[:, 3].min():.3f} à {pr[:, 3].max():.3f}) ;"
                f" sans recentrer, prévue {pr[:, 0].mean():+.3f} (de {pr[:, 0].min():+.3f} à {pr[:, 0].max():+.3f}) ; pente prévue / 2 S(h) : de {pente.min():.4f} à {pente.max():.4f}")
            rec[nom] = {"mesuree": mes, "erreur_type": et, "prevue": float(pr[:, 3].mean()), "prevue_min": float(pr[:, 3].min()), "prevue_max": float(pr[:, 3].max()),
                        "brute_prevue": float(pr[:, 0].mean()), "brute_prevue_min": float(pr[:, 0].min()), "brute_prevue_max": float(pr[:, 0].max()),
                        "pente_sur_2S_min": float(pente.min()), "pente_sur_2S_max": float(pente.max()), "racine_mesuree": math.sqrt(mes), "racine_prevue": math.sqrt(float(pr[:, 3].mean()))}
        tr = {str(h): prte[(k, n)][ech[n].index(h)] for h, n in ((2, "3 ne divise pas h"), (4, "3 ne divise pas h"), (6, "3 divise h"))}
        dit("      jumeaux, cousins, écart 6 : prévue, recentrée " + ", ".join(f"{tr[h][3]:.3f}" for h in "246") + " ; sans recentrer " + ", ".join(f"{tr[h][0]:+.3f}" for h in "246")
            + f" ; variance prévue de M : {tr['2'][2]:+.1f} (négative : là le modèle se trompe)")
        rec["trois"] = {h: {"recentree": float(tr[h][3]), "brute": float(tr[h][0])} for h in "246"}; rec["variance_de_M"] = float(tr["2"][2])

    dit("")
    dit(f"4. UN ESSAI DE PROLONGEMENT : la valeur prévue pour la route recentrée, ajustée par une droite a - b / ln x sur ses {len(routes)} points, puis prolongée")
    dit("   (le modèle n'est calculé que jusqu'à 10^7 ; au-delà, c'est la droite qui parle, pas le modèle : un pari, pas un calcul)")
    lx = np.array([math.log(gr[k]) for k, _ in routes]); B["prolongement"] = {"decades": list(range(6, nX)), "mesuree": unite2}
    aj = {}
    for nom in fam:
        v = np.array([np.mean([p[3] for p in prte[(k, nom)]]) for k, _ in routes])
        b1, a1 = np.polyfit(1 / lx, v, 1); aj[nom] = (float(a1), float(-b1))
        B["prolongement"].setdefault("ecart_a_la_droite", {})[nom] = float(np.abs(v - (a1 + b1 / lx)).max())
        dit(f"      {nom:18s} : prévue " + ", ".join(f"{x:.4f}" for x in v) + f" ; droite : {a1:.3f} - {-b1:.2f} / ln x ; plus grand écart à la droite : {np.abs(v - (a1 + b1 / lx)).max():.4f}")
    na, nb = int(fam["3 ne divise pas h"].sum()), int(fam["3 divise h"].sum())
    aj["tous"] = tuple((na * aj["3 ne divise pas h"][i] + nb * aj["3 divise h"][i]) / (na + nb) for i in (0, 1))
    B["prolongement"]["droite"] = aj
    dit("   décade            3 ne divise pas h : mesurée, prolongée      3 divise h : mesurée, prolongée      tous les écarts : mesurée, prolongée     (en racine : unité mesurée, prolongée)")
    B["prolongement"]["prolongee"] = {nom: [] for nom in aj}
    for i, d in enumerate(range(6, nX)):
        l = (d + 0.5) * math.log(10); ligne = f"   10^{d:<2d} à 10^{d + 1:<2d}  "
        for nom in ("3 ne divise pas h", "3 divise h", "tous"):
            pv = aj[nom][0] - aj[nom][1] / l; B["prolongement"]["prolongee"][nom].append(pv)
            ligne += f"            {unite2[nom][i]:.3f}   {pv:.3f}              "
        dit(ligne + f"   {math.sqrt(unite2['tous'][i]):.3f}   {math.sqrt(aj['tous'][0] - aj['tous'][1] / l):.3f}")
    dit(f"   si la droite continuait sans fin, l'unité tendrait vers racine({aj['tous'][0]:.3f}) = {math.sqrt(aj['tous'][0]):.2f} fois un tirage au hasard, sans jamais l'atteindre : rien ne le garantit")
    B["prolongement"]["limite"] = math.sqrt(aj["tous"][0])
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
