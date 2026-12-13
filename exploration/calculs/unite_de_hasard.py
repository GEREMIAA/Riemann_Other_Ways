#!/usr/bin/env python3
"""unite_de_hasard.py : que vaut vraiment la « taille d'un tirage au hasard » pour l'écart d'un compte de paires ?

Les sections sur la phrase des jumeaux et sur les cousins comparent l'écart D_h(x) = pi_h(x) - (compte de Hardy et Littlewood) à la
taille qu'il aurait si les paires tombaient au hasard avec la densité prévue (un tirage de Poisson) : la racine du compte prévu.
La section sur les liens entre écarts a montré que les paires fluctuent moins que cela. Ici on mesure de combien, non plus sur trois
écarts mais sur tous les écarts pairs h = 2, 4, ..., 2G (G = 500 dans le calcul du dépôt), suivis ensemble par unite_ecarts.c.

Pour chaque écart h et chaque jalon x :
    pi_h(x)  = nombre de paires de nombres premiers (q - h, q) avec q <= x                               (compté par le crible)
    P_h(x)   = S(h) * intégrale de h + 3 à x de dt / (ln t * ln(t - h))                                  (Hardy et Littlewood)
    z_h(x)   = (pi_h(x) - P_h(x)) / racine(P_h(x))                         l'écart, en unités de Poisson : un tirage au hasard donnerait 1
S(h) = 2 C2 * produit, sur les p impairs qui divisent h, de (p - 1) / (p - 2). L'intégrale part de la première paire possible et prend
les deux logarithmes là où sont les deux nombres. Pour h = 2, 4, 6, elle ne diffère du compte S(h) * Li2(x) des autres sections que de
quelques unités (Li2 part de 2), ce qui ne compte plus au-delà de 10^6 ; pour h = 1000 la différence serait d'une centaine de paires.

LE CENTRE DU NUAGE. Une paire, c'est deux nombres premiers. Le compte de Hardy et Littlewood suppose que chacun des deux se présente
avec la densité 1 / ln t. Or les nombres premiers eux-mêmes s'écartent un peu de cette densité : c'est l'écart entre pi(x) et le
logarithme intégral, celui que décrit la formule de Riemann. Cet écart se reporte sur toutes les paires à la fois, une fois pour chacun
des deux nombres. Avec le poids qui convient, il vaut
    M(x)   = (somme des 1 / ln p, pour p premier <= x)  -  (intégrale de 2 à x de dt / ln² t)
et le centre attendu de l'écart h est   c_h(x) = 2 S(h) M(x).
Le crible donne la somme des 1 / ln p à chaque jalon : le centre attendu ne dépend donc d'aucun réglage. Par la formule de Riemann,
M(x) se compose d'un retard régulier, - Li2(racine(x)) / 4 (les carrés des nombres premiers), et d'une oscillation portée par les
zéros de zêta. C'est la formule que Korevaar et te Riele ont proposée et essayée en 2010 pour la moyenne des écarts de 2 à 5 000,
jusqu'à 10^12 (Mathematics of Computation 79, pages 1209 à 1229) ; nous n'avons fait que la retrouver, puis la suivre jusqu'à 10^13.
C'est une heuristique, pas un théorème. unite_modele.py montre qu'elle sort aussi de la conjecture de Hardy et Littlewood prise pour
deux, trois et quatre nombres premiers, et que la même conjecture prévoit l'unité mesurée ici.

L'UNITÉ MESURÉE est la largeur du nuage autour de ce centre : la racine de la moyenne des carrés de
    zc_h(x) = (pi_h(x) - P_h(x) - c_h(x)) / racine(P_h(x)).

Ce que le programme sort :
  1. les contrôles (les comptes des écarts 2, 4, 6 et le nombre de nombres premiers, aux puissances de dix, contre les tables publiées) ;
  2. les écarts en unités de Poisson, sans rien corriger ;
  3. le centre du nuage : mesuré, attendu d'après les nombres premiers, attendu d'après les zéros ;
  4. l'unité mesurée, décade par décade, écart par écart, famille par famille ;
  5. les pas d'un jalon au suivant ;
  6. le plus grand écart de chaque route, et la place des jumeaux, des cousins et de l'écart 6 parmi les autres ;
  7. ce que deviennent la barre de 2 et les « unités de hasard » des sections précédentes.

usage : python unite_de_hasard.py [fichiers de unite_ecarts.c] [--json f.json] [--debut 1000000]
        sans fichier : unite_ecarts_paires.txt et unite_ecarts_premiers.txt, à côté du programme (et de phrase_ecarts.py).

HONNÊTETÉ : c'est une mesure, pas une démonstration. Personne ne sait démontrer que ces écarts ont une taille typique, encore moins
laquelle. Rien ici ne touche à l'hypothèse de Riemann, et rien ne dit qu'il y a une infinité de jumeaux.
"""
import sys, os, math, json
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from decimal import Decimal
import numpy as np
import phrase_ecarts as E

C2 = float(E.C2)
TROIS = (2, 4, 6)
NOM = {2: "jumeaux", 4: "cousins", 6: "écart 6"}
PI = {6: 78498, 7: 664579, 8: 5761455, 9: 50847534, 10: 455052511, 11: 4118054813, 12: 37607912018, 13: 346065536839}     # A006880
GL_X, GL_W = np.polynomial.legendre.leggauss(8)
GRILLE = [round(10 ** (5 + k / 200) / 128) * 128 for k in range(1601)]         # 200 jalons par décade, de 10^5 à 10^13, multiples de 128


def serie(h):
    """la série singulière S(h) de Hardy et Littlewood pour la paire (q - h, q), h pair"""
    s, n, p = 2 * C2, h, 3
    while n % 2 == 0:
        n //= 2
    while p * p <= n:
        if n % p == 0:
            s *= (p - 1) / (p - 2)
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        s *= (n - 1) / (n - 2)
    return s


def quadrature(f, a, b, n):
    """intégrale de f de a à b (tableaux possibles pour b), par 8 points de Gauss sur n tronçons égaux"""
    a = np.asarray(a, dtype=np.float64); b = np.asarray(b, dtype=np.float64)
    pas = (b - a) / n; tot = np.zeros(np.broadcast(a, b).shape)
    for i in range(n):
        m = a + (i + 0.5) * pas
        for xg, wg in zip(GL_X, GL_W):
            tot = tot + wg * f(m + 0.5 * pas * xg)
    return 0.5 * pas * tot


def correction(h, xs):
    """intégrale de h + 3 à x de [ 1 / (ln t ln(t - h)) - 1 / ln² t ] dt, pour chaque x de xs (croissants) ; variable v = ln(t - h)"""
    def g(v):                                              # dt = e^v dv
        t = np.exp(v) + h; lt = np.log(t)
        return np.exp(v) * (lt - v) / (lt * lt * v)
    v = np.log(np.asarray(xs, dtype=np.float64) - h); v0 = math.log(3.0)
    c0 = float(quadrature(g, v0, v[0], 400))               # du début au premier jalon
    pas = quadrature(g, v[:-1], v[1:], 2)                  # puis de jalon en jalon
    return c0 + np.concatenate([[0.0], np.cumsum(pas)])


def lire(noms):
    """les fichiers de unite_ecarts.c (paires et premiers, en un ou plusieurs morceaux). Renvoie les jalons x, les comptes de paires
    cumulés depuis zéro (un par écart), le nombre de nombres premiers <= x et la somme des 1 / ln p pour p <= x (2 compris)"""
    paires, premiers = {}, {}
    for nom in noms:
        sorte, fini = None, False
        for l in open(nom, encoding="utf-8"):
            if l.startswith("#"):
                sorte = "premiers" if "les premiers" in l else "paires"; fini = False; continue
            if l.startswith("fini"):
                fini = True; continue
            t = l.split()
            if sorte == "premiers":
                premiers[int(t[0])] = (int(t[1]), float(t[2]))
            else:
                paires[int(t[0])] = np.array(t[1:], dtype=np.int64)
        assert fini, nom
    xs = sorted(paires)
    assert xs == sorted(premiers), "les jalons des paires et ceux des premiers ne sont pas les mêmes"
    cum = np.cumsum(np.array([paires[x] for x in xs]), axis=0)
    npr = 1 + np.cumsum(np.array([premiers[x][0] for x in xs], dtype=np.int64))                  # le crible ne voit que les impairs : on ajoute 2
    s1 = 1 / math.log(2) + np.cumsum(np.array([premiers[x][1] for x in xs], dtype=np.float64))
    return np.array(xs, dtype=np.int64), cum, npr, s1


def comptes_prevus(xs, hs):
    """P_h(x) pour chaque jalon et chaque écart : S(h) * [ Li2(x) - Li2(h + 3) + correction ], avec Li2 exact (60 chiffres) puis arrondi.
    Renvoie aussi les S(h) et Li2(x)."""
    S = np.array([serie(int(h)) for h in hs])
    Li = np.array([float(E.Li2(int(x))) for x in xs])
    P = np.empty((len(xs), len(hs)))
    for j, h in enumerate(hs):
        P[:, j] = S[j] * (Li - float(E.Li2(int(h) + 3)) + correction(int(h), xs))
    return P, S, Li


def zeros():
    """les 150 premiers zéros de zêta (leurs parties imaginaires), s'ils sont là : le fichier zeros150.json de la racine du dépôt"""
    for nom in (os.path.join(ICI, "zeros150.json"), os.path.join(ICI, "..", "..", "zeros150.json")):
        if os.path.exists(nom):
            return np.array(json.load(open(nom)), dtype=np.float64)
    return None


def dit(*a):
    print(*a)


def rms(a):
    return float(np.sqrt(np.mean(np.square(a))))


def droite(a, b):
    """pente de a sur b (par l'origine) et corrélation"""
    return float(np.sum(a * b) / np.sum(b * b)), float(np.corrcoef(a, b)[0, 1])


if __name__ == "__main__":
    args = list(sys.argv[1:]); DEBUT = 10 ** 6; nom_json = None
    if "--debut" in args:
        i = args.index("--debut"); DEBUT = int(float(args[i + 1])); del args[i:i + 2]
    if "--json" in args:
        i = args.index("--json"); nom_json = args[i + 1]; del args[i:i + 2]
    noms = args or [os.path.join(ICI, "unite_ecarts_paires.txt"), os.path.join(ICI, "unite_ecarts_premiers.txt")]
    xs, cum, npr, s1 = lire(noms); G = cum.shape[1]; hs = 2 * np.arange(1, G + 1)
    X = int(xs[-1]); nX = round(math.log10(X)); assert X == 10 ** nX
    nD = round(math.log10(DEBUT)); assert DEBUT == 10 ** nD
    assert set(g for g in GRILLE if g <= X) <= set(int(x) for x in xs), "il manque des jalons de la grille"
    xf = xs.astype(np.float64); lnx = np.log(xf); lx = np.log10(xf)
    P, S, Li = comptes_prevus(xs, hs)                                                  # le compte prévu P_h(x), à chaque jalon
    D = cum - P
    rP = np.sqrt(P)
    z = D / rP
    # ---- les nombres premiers eux-mêmes : M(x), son retard régulier, et ce que donnent les zéros
    Mx = s1 - Li
    lisse = -np.array([float(E.Li2(Decimal(int(x)).sqrt())) for x in xs]) / 4          # - Li2(racine(x)) / 4
    gam = zeros()
    if gam is not None:                                                                # - somme sur les zéros de x^rho / (rho ln² x) * (1 + 2 / (rho ln x))
        rho = 0.5 + 1j * gam
        osc = np.array([-2 * float(np.sum((np.exp(1j * gam * L) / rho * (1 + 2 / (rho * L))).real)) for L in lnx]) * np.sqrt(xf) / lnx ** 2
        Mz = lisse + osc
    centre = 2 * S[None, :] * Mx[:, None]                                              # c_h(x)
    zc = (D - centre) / rP                                                             # les écarts, recentrés
    B = {"X": X, "G": G, "ecart_max": int(hs[-1]), "jalons": len(xs), "debut": DEBUT}
    dit(f"L'UNITÉ DE HASARD, MESURÉE SUR {G} ÉCARTS (h = 2, 4, ..., {hs[-1]}), JUSQU'À {X:.0e}")
    dit("")
    dit("1. CONTRÔLES")
    for n in range(7, nX + 1):
        i = int(np.searchsorted(xs, 10 ** n)); assert xs[i] == 10 ** n
        for j, h in enumerate(TROIS):
            assert int(cum[i, j]) == E.OEIS[h][n - 1], (n, h)
        assert int(npr[i]) == PI[n], (n, int(npr[i]))
    dit(f"   aux puissances de dix, de 10^7 à 10^{nX}, les comptes des écarts 2, 4 et 6 sont ceux des tables publiées (A007508, A080840, A080841),")
    dit(f"   et le nombre de nombres premiers est celui de la table A006880 (en {X:.0e} : {int(npr[-1])})")
    iX = len(xs) - 1
    dit(f"   en x = {X:.0e} : " + " ; ".join(f"{NOM[h]} : {int(cum[iX, j])} paires, prévu {P[iX, j]:.1f} (avec Li2 depuis 2 : {float(E.S[h] * E.Li2(X)):.1f})" for j, h in enumerate(TROIS)))
    tot = int(cum[iX].sum()); dit(f"   en tout : {tot} paires comptées, pour {G} écarts ; S(h) vaut en moyenne {S.mean():.4f} sur ces écarts (de {S.min():.4f} à {S.max():.4f})")
    dit(f"   somme des 1 / ln p jusqu'à {X:.0e} : {s1[-1]:.3f} ; intégrale de 2 à x de dt / ln² t : {Li[-1]:.3f} ; M = {Mx[-1]:+.3f}")
    B["paires_en_tout"] = tot; B["S_moyen"] = float(S.mean()); B["pi_X"] = int(npr[-1]); B["M_X"] = float(Mx[-1])
    B["difference_de_convention"] = {str(h): float(E.S[h] * E.Li2(X)) - float(P[iX, j]) for j, h in enumerate(TROIS)}

    # ---- la grille régulière (200 jalons par décade), à partir de DEBUT : les jalons ajoutés aux bornes des morceaux n'en font pas partie
    grille = set(GRILLE)
    sel = np.array([int(x) in grille and x >= DEBUT for x in xs])
    xg, zg, Dg, Pg, lg, zcg, cg, Mg, lisg, lng = xs[sel], z[sel], D[sel], P[sel], lx[sel], zc[sel], centre[sel], Mx[sel], lisse[sel], lnx[sel]
    rPg = np.sqrt(Pg); xgf = xg.astype(np.float64)
    dec = np.minimum(np.floor(lg + 1e-9).astype(int), nX - 1)                          # la décade de chaque jalon (10^13 va avec la dernière)
    decades = list(range(nD, nX))
    nom_dec = lambda d: f"10^{d:<2d} à 10^{d + 1:<2d}"
    B["jalons_de_la_grille"] = int(sel.sum())

    dit("")
    dit("2. EN UNITÉS DE POISSON, SANS RIEN CORRIGER : z = (compte - prévu) / racine(prévu) ; un tirage au hasard donnerait une taille de 1, centrée sur 0")
    dit("   décade            jalons    taille (racine de la moyenne des z²)    moyenne des z    centre attendu (voir 3)    part des z négatifs")
    B["brut"] = []; czg = cg / rPg
    for d in decades:
        k = dec == d; a = zg[k]
        dit(f"   {nom_dec(d)}   {int(k.sum()):6d}            {rms(a):.3f}                             {a.mean():+.3f}            {czg[k].mean():+.3f}                  {100 * np.mean(a < 0):.1f} %")
        B["brut"].append({"n": d, "jalons": int(k.sum()), "taille": rms(a), "moyenne": float(a.mean()), "centre_attendu": float(czg[k].mean()), "part_negative": float(np.mean(a < 0))})
    dit(f"   ensemble                             {rms(zg):.3f}                             {zg.mean():+.3f}            {czg.mean():+.3f}                  {100 * np.mean(zg < 0):.1f} %")
    B["brut_ensemble"] = {"taille": rms(zg), "moyenne": float(zg.mean()), "centre_attendu": float(czg.mean()), "part_negative": float(np.mean(zg < 0))}

    dit("")
    dit("3. LE CENTRE DU NUAGE")
    dit("   mesuré : la moyenne, sur les écarts, de D_h(x) / S(h) ; attendu d'après les nombres premiers : 2 M(x) ; dont le retard régulier : - Li2(racine(x)) / 2")
    dit("   (tous trois multipliés par ln² x / racine(x), l'échelle où ils restent de taille fixe)")
    ech = lng ** 2 / np.sqrt(xgf)
    mes = (Dg / S[None, :]).mean(axis=1) * ech; att = 2 * Mg * ech; reg = 2 * lisg * ech
    if gam is not None:
        zer = 2 * Mz[sel] * ech
    dit("        x              mesuré     attendu (premiers)    retard régulier" + ("    attendu (150 zéros)" if gam is not None else ""))
    B["centre_aux_puissances"] = []
    for n in range(nD, nX + 1):
        i = int(np.argmin(np.abs(lg - n)))
        dit(f"   {int(xg[i]):>15d}   {mes[i]:+.3f}        {att[i]:+.3f}               {reg[i]:+.3f}" + (f"              {zer[i]:+.3f}" if gam is not None else ""))
        B["centre_aux_puissances"].append({"x": int(xg[i]), "mesure": float(mes[i]), "attendu": float(att[i]), "regulier": float(reg[i]), "zeros": float(zer[i]) if gam is not None else None})
    p1, c1 = droite(mes, att); p2, c2 = droite(mes - reg, att - reg); p3, c3 = droite(mes, reg)
    dit(f"   sur les {len(xg)} jalons de la grille : le centre mesuré suit le centre attendu avec une pente de {p1:.3f} (1 si l'heuristique est juste) et une corrélation de {c1:+.3f}")
    dit(f"   une fois le retard régulier retiré des deux (il ne reste que l'oscillation) : pente {p2:.3f}, corrélation {c2:+.3f}")
    dit(f"   le retard régulier seul : pente {p3:.3f} ; ce qu'il laisse : {rms(mes - reg):.3f} ; ce que laisse le centre attendu complet : {rms(mes - att):.3f}"
        f" (taille du centre mesuré : {rms(mes):.3f} ; de l'oscillation attendue : {rms(att - reg):.3f})")
    B["centre"] = {"pente": p1, "correlation": c1, "pente_oscillation": p2, "correlation_oscillation": c2, "pente_regulier": p3, "reste_regulier": rms(mes - reg), "reste_complet": rms(mes - att),
                   "taille_mesure": rms(mes), "taille_oscillation": rms(att - reg), "moyenne_mesure": float(mes.mean()), "moyenne_attendu": float(att.mean()), "moyenne_regulier": float(reg.mean())}
    if gam is not None:
        p4, c4 = droite(att - reg, zer - reg); p5, c5 = droite(mes - reg, zer - reg)
        dit(f"   avec les {len(gam)} premiers zéros de zêta à la place de la somme sur les nombres premiers : l'oscillation de 2 M(x) suit celle des zéros avec une pente de {p4:.3f}"
            f" et une corrélation de {c4:+.3f} ; le centre mesuré : pente {p5:.3f}, corrélation {c5:+.3f}")
        B["centre"].update({"pente_premiers_zeros": p4, "correlation_premiers_zeros": c4, "pente_mesure_zeros": p5, "correlation_mesure_zeros": c5, "zeros": int(len(gam))})
    # le centre est-il bien proportionnel à S(h) ?  moyenne de D_h sur une famille d'écarts, contre M
    dit("   le centre est-il proportionnel à S(h) ? pour chaque famille : pente de la moyenne des D_h(x) sur M(x), divisée par le S(h) moyen de la famille (2 attendu)")
    familles = [("tous les écarts", lambda h: True), ("ni 3, ni 5, ni 7 ne divise h", lambda h: h % 3 and h % 5 and h % 7), ("3 divise h", lambda h: h % 3 == 0),
                ("3 ne divise pas h", lambda h: h % 3 != 0), ("5 divise h", lambda h: h % 5 == 0), ("h multiple de 30", lambda h: h % 30 == 0), ("h <= 100", lambda h: h <= 100),
                ("h > 900", lambda h: h > 900)]
    masques = [(nom, np.array([bool(f(int(h))) for h in hs])) for nom, f in familles]
    B["centre_par_famille"] = []
    for nom, m in masques:
        p, c = droite(Dg[:, m].mean(axis=1) * ech, Mg * ech)
        dit(f"      {nom:<30s} {int(m.sum()):4d} écarts, S moyen {S[m].mean():.3f} : pente / S = {p / S[m].mean():.3f}, corrélation {c:+.3f}")
        B["centre_par_famille"].append({"nom": nom, "nombre": int(m.sum()), "S": float(S[m].mean()), "pente_sur_S": p / float(S[m].mean()), "correlation": c})
    zm = zg.mean(axis=1); zcm = zcg.mean(axis=1)
    dit(f"   en unités de Poisson : le centre mesuré (moyenne des z sur les écarts, à x fixé) a pour taille {rms(zm):.3f} le long de la route ; une fois le centre attendu retiré, {rms(zcm):.3f}")
    B["centre"]["taille_z"] = rms(zm); B["centre"]["taille_z_recentre"] = rms(zcm)

    dit("")
    dit("4. L'UNITÉ MESURÉE : la largeur du nuage autour de son centre attendu (racine de la moyenne des zc²) ; un tirage au hasard donnerait 1")
    dit("   décade            unité     variance     moyenne des zc    part des zc négatifs    (avec le seul retard régulier : unité, moyenne)")
    zrg = (Dg - 2 * S[None, :] * lisg[:, None]) / rPg                                   # recentrés avec le seul retard régulier
    B["par_decade"] = []
    for d in decades:
        k = dec == d; a = zcg[k]; b = zrg[k]
        dit(f"   {nom_dec(d)}    {rms(a):.3f}     {rms(a) ** 2:.3f}        {a.mean():+.3f}             {100 * np.mean(a < 0):.1f} %                        {rms(b):.3f}   {b.mean():+.3f}")
        B["par_decade"].append({"n": d, "unite": rms(a), "moyenne": float(a.mean()), "part_negative": float(np.mean(a < 0)), "unite_regulier": rms(b), "moyenne_regulier": float(b.mean())})
    U = rms(zcg)
    dit(f"   ensemble          {U:.3f}     {U * U:.3f}        {zcg.mean():+.3f}             {100 * np.mean(zcg < 0):.1f} %                        {rms(zrg):.3f}   {zrg.mean():+.3f}")
    B["unite"] = U; B["moyenne_recentree"] = float(zcg.mean()); B["part_negative_recentree"] = float(np.mean(zcg < 0)); B["unite_regulier"] = rms(zrg)
    # la variance grandit-elle régulièrement ? droite des moindres carrés sur les décades
    vd = np.array([b["unite"] ** 2 for b in B["par_decade"]]); md = np.array(decades) + 0.5
    pv = float(np.polyfit(md, vd, 1)[0])
    dit(f"   d'une décade à la suivante, la variance grandit en moyenne de {pv:+.3f} (droite des moindres carrés sur les {len(decades)} décades)")
    B["pente_de_la_variance"] = pv
    # la forme du nuage : en unités mesurées (zc divisé par l'unité de sa décade), quelle part des points dépasse 1, 2, 3 ?
    unite_dec = np.array([B["par_decade"][int(d) - nD]["unite"] for d in dec])
    w = np.abs(zcg) / unite_dec[:, None]
    parts = [float(np.mean(w > k)) for k in (1, 2, 3)]
    dit(f"   la forme du nuage : {100 * parts[0]:.1f} % des points (un par écart et par jalon) sont à plus d'une unité du centre, {100 * parts[1]:.2f} % à plus de deux, {100 * parts[2]:.3f} % à plus de trois"
        f" (courbe en cloche : 31,7 %, 4,55 %, 0,270 %)")
    B["forme"] = {"plus_de_1": parts[0], "plus_de_2": parts[1], "plus_de_3": parts[2]}
    # la mémoire : ce que vaut l'écart d'une route une décade plus loin (200 jalons), et un dixième de décade plus loin (20 jalons)
    mem = {}
    for nom, k in (("un dixième de décade", 20), ("une demi-décade", 100), ("une décade", 200), ("deux décades", 400)):
        if k < len(xg) - 50:
            a = (zcg[:-k] / unite_dec[:-k, None]).ravel(); b = (zcg[k:] / unite_dec[k:, None]).ravel()
            mem[nom] = float(np.corrcoef(a, b)[0, 1])
    dit("   la mémoire d'une route : corrélation entre son écart en x et son écart plus loin : " + " ; ".join(f"{nom} plus loin, {v:+.2f}" for nom, v in mem.items()))
    B["memoire"] = mem
    par_ecart = np.sqrt(np.mean(zcg ** 2, axis=0))
    dit(f"   d'un écart à l'autre, la taille typique sur toute la route (racine de la moyenne des zc² de cet écart) va de {par_ecart.min():.2f} (écart {int(hs[np.argmin(par_ecart)])})"
        f" à {par_ecart.max():.2f} (écart {int(hs[np.argmax(par_ecart)])}) ;")
    dit(f"   médiane {np.median(par_ecart):.3f} ; la moitié des écarts entre {np.quantile(par_ecart, 0.25):.2f} et {np.quantile(par_ecart, 0.75):.2f}")
    B["par_ecart"] = {"min": float(par_ecart.min()), "ecart_du_min": int(hs[np.argmin(par_ecart)]), "max": float(par_ecart.max()), "ecart_du_max": int(hs[np.argmax(par_ecart)]),
                      "mediane": float(np.median(par_ecart)), "q25": float(np.quantile(par_ecart, 0.25)), "q75": float(np.quantile(par_ecart, 0.75)),
                      "valeurs": [round(float(v), 4) for v in par_ecart]}
    dit("   à x fixé, le nuage des écarts : sa largeur autour du centre attendu, puis la moyenne et l'écart-type des z bruts")
    B["a_x_fixe"] = []
    for n in range(nD, nX + 1):
        i = int(np.argmin(np.abs(lg - n))); a = zg[i]; c = zcg[i]
        dit(f"      x = {int(xg[i]):>15d} : {rms(c):.3f}   (z bruts : moyenne {a.mean():+.3f}, centre attendu {(cg[i] / rPg[i]).mean():+.3f}, écart-type {a.std():.3f}, à {a.std() / math.sqrt(2 * G):.3f} près)")
        B["a_x_fixe"].append({"x": int(xg[i]), "unite": rms(c), "moyenne": float(a.mean()), "centre_attendu": float((cg[i] / rPg[i]).mean()), "ecart_type": float(a.std())})
    dit("   l'unité dépend-elle de l'écart ?")
    dit("      famille d'écarts                  nombre    S(h) moyen    unité     moyenne des zc")
    B["familles"] = []
    for nom, m in masques:
        a = zcg[:, m]
        dit(f"      {nom:<30s}   {int(m.sum()):4d}      {S[m].mean():.3f}       {rms(a):.3f}      {a.mean():+.3f}")
        B["familles"].append({"nom": nom, "nombre": int(m.sum()), "S": float(S[m].mean()), "unite": rms(a), "moyenne": float(a.mean())})
    c = float(np.corrcoef(S, par_ecart)[0, 1]); dit(f"      corrélation entre S(h) et la taille typique de l'écart h : {c:+.3f} (erreur type {1 / math.sqrt(G):.3f})")
    B["correlation_S_taille"] = c
    # les écarts voisins se suivent-ils ? corrélation moyenne entre les routes recentrées de deux écarts
    R = np.corrcoef(zcg.T); hors = R[~np.eye(G, dtype=bool)]
    dit(f"      deux écarts se suivent-ils ? corrélation moyenne entre deux routes recentrées : {hors.mean():+.3f} (sans recentrer : {np.corrcoef(zg.T)[~np.eye(G, dtype=bool)].mean():+.3f})")
    B["correlation_entre_routes"] = {"recentrees": float(hors.mean()), "brutes": float(np.corrcoef(zg.T)[~np.eye(G, dtype=bool)].mean())}

    dit("")
    dit("5. LES PAS d'un jalon au suivant (cases de 1/200 de décade, soit 1,16 % de x), divisés par la racine du nombre de paires attendu")
    dz = np.diff(Dg, axis=0) / np.sqrt(np.diff(Pg, axis=0)); dzc = np.diff(Dg - cg, axis=0) / np.sqrt(np.diff(Pg, axis=0)); dd = dec[1:]
    dit("   décade            variance des pas (1 pour un tirage au hasard)    une fois le centre retiré    d'un pas au suivant, corrélation")
    B["pas"] = []
    for d in decades:
        k = dd == d; a = dz[k]; au = float(np.mean([np.corrcoef(a[:-1, j], a[1:, j])[0, 1] for j in range(G)]))
        dit(f"   {nom_dec(d)}            {a.var():.3f}                                         {np.mean(dzc[k] ** 2):.3f}                        {au:+.3f}")
        B["pas"].append({"n": d, "variance": float(a.var()), "variance_recentree": float(np.mean(dzc[k] ** 2)), "autocorrelation": au})
    dit(f"   ensemble                    {dz.var():.3f}                                         {np.mean(dzc ** 2):.3f}")
    B["variance_des_pas"] = float(dz.var()); B["variance_des_pas_recentree"] = float(np.mean(dzc ** 2))

    dit("")
    dit(f"6. LE PLUS GRAND ÉCART DE CHAQUE ROUTE (jalons de la grille, de {DEBUT:.0e} à {X:.0e})")
    Mu = np.max(np.abs(zcg) / unite_dec[:, None], axis=0)                              # en unités mesurées : écart au centre, divisé par l'unité de sa décade
    Mb = np.abs(zg).max(axis=0)                                                        # brut, en unités de Poisson
    dit(f"   en unités mesurées (écart au centre attendu, divisé par l'unité de sa décade), sur les {G} écarts : le plus petit {Mu.min():.2f}, la médiane {np.median(Mu):.2f},"
        f" neuf sur dix en dessous de {np.quantile(Mu, 0.9):.2f}, le plus grand {Mu.max():.2f} (écart {int(hs[np.argmax(Mu)])})")
    dit(f"   en unités de Poisson, sans recentrer : le plus petit {Mb.min():.2f}, la médiane {np.median(Mb):.2f}, neuf sur dix en dessous de {np.quantile(Mb, 0.9):.2f},"
        f" le plus grand {Mb.max():.2f} (écart {int(hs[np.argmax(Mb)])})")
    B["maxima"] = {"min": float(Mu.min()), "mediane": float(np.median(Mu)), "q90": float(np.quantile(Mu, 0.9)), "max": float(Mu.max()), "ecart_du_max": int(hs[np.argmax(Mu)]),
                   "valeurs": [round(float(v), 4) for v in Mu]}
    B["maxima_bruts"] = {"min": float(Mb.min()), "mediane": float(np.median(Mb)), "q90": float(np.quantile(Mb, 0.9)), "max": float(Mb.max()), "ecart_du_max": int(hs[np.argmax(Mb)])}
    B["trois"] = {}
    for j, h in enumerate(TROIS):
        i = int(np.argmax(np.abs(zcg[:, j]) / unite_dec))
        dit(f"   {NOM[h]:8s} : plus grand écart = {Mu[j]:.2f} unités mesurées (en x = {int(xg[i])}) : {int(np.sum(Mu < Mu[j]))} écarts sur {G} font moins ;"
            f" taille typique sur la route {par_ecart[j]:.2f} ({int(np.sum(par_ecart < par_ecart[j]))} écarts sur {G} font moins) ; brut : {Mb[j]:.2f} ({int(np.sum(Mb < Mb[j]))} font moins)")
        B["trois"][str(h)] = {"max": float(Mu[j]), "x_du_max": int(xg[i]), "rang_du_max": int(np.sum(Mu < Mu[j])), "taille": float(par_ecart[j]), "rang_de_la_taille": int(np.sum(par_ecart < par_ecart[j])),
                              "max_brut": float(Mb[j]), "rang_du_max_brut": int(np.sum(Mb < Mb[j])), "S": float(S[j])}

    dit("")
    dit("7. CE QUE DEVIENNENT LES NOMBRES DES AUTRES SECTIONS")
    # la vraie échelle des sections : n = D ln x / racine(x) ; l'unité de Poisson y vaut racine(P) ln x / racine(x), un peu plus que racine(S)
    fact = rPg[:, 0] / math.sqrt(S[0]) * lng / np.sqrt(xgf)
    dit(f"   à l'échelle n = D ln x / racine(x), un tirage au hasard a pour taille racine(S) fois {fact[0]:.3f} en x = {DEBUT:.0e} et fois {fact[-1]:.3f} en x = {X:.0e} (et non racine(S) tout court)")
    B["facteur_poisson"] = {"debut": float(fact[0]), "fin": float(fact[-1]), "par_decade": [float(fact[dec == d].mean()) for d in decades]}
    dit("   l'unité mesurée, à l'échelle n, décade par décade (unité de la décade fois racine(S) fois ce facteur), et la taille typique de n (racine de la moyenne des n², aux jalons) :")
    B["echelle_n"] = {}
    for j, h in enumerate(TROIS):
        nh = Dg[:, j] * lng / np.sqrt(xgf)
        cn = cg[:, j] * lng / np.sqrt(xgf)                                             # le centre attendu, à l'échelle n
        un = [B["par_decade"][d - nD]["unite"] * math.sqrt(S[j]) * float(fact[dec == d].mean()) for d in decades]
        tn = [rms(nh[dec == d]) for d in decades]
        dit(f"   {NOM[h]:8s} : racine(S) = {math.sqrt(S[j]):.3f} ; unité mesurée : " + ", ".join(f"{v:.2f}" for v in un) + f" (de {min(un):.2f} à {max(un):.2f}) ; taille de n : " + ", ".join(f"{v:.2f}" for v in tn))
        dit(f"              centre attendu de n : de {cn.min():+.2f} à {cn.max():+.2f} ({cn[0]:+.2f} en {DEBUT:.0e}, {cn[-1]:+.2f} en {X:.0e}) ; en {X:.0e} la barre de +2 est à {(2 - cn[-1]) / un[-1]:.1f} unités mesurées du centre,"
            f" celle de -2 à {(2 + cn[-1]) / un[-1]:.1f} ; le plus grand |n| aux jalons depuis {DEBUT:.0e} : {np.abs(nh).max():.2f}")
        B["echelle_n"][str(h)] = {"racine_S": math.sqrt(S[j]), "unite_par_decade": un, "unite_min": min(un), "unite_max": max(un), "taille_par_decade": tn, "centre_min": float(cn.min()),
                                  "centre_max": float(cn.max()), "centre_debut": float(cn[0]), "centre_fin": float(cn[-1]), "barre_haute": (2 - float(cn[-1])) / un[-1],
                                  "barre_basse": (2 + float(cn[-1])) / un[-1], "max_n": float(np.abs(nh).max()), "poisson_debut": math.sqrt(S[j]) * float(fact[0]), "poisson_fin": math.sqrt(S[j]) * float(fact[-1])}
    # combien d'écarts franchissent la barre qui vaut 2 pour les jumeaux, c'est-à-dire |n| > 2 racine(S(h) / S(2)) ?
    barre = 2 / math.sqrt(S[0])
    dehors = np.abs(zg) * fact[:, None] > barre
    franchi = dehors.any(axis=0)
    dit(f"   la barre de 2 des jumeaux vaut {barre:.2f} fois racine(S). La même barre pour chaque écart (|n| > {barre:.2f} racine(S(h))) est franchie par {int(franchi.sum())} écarts sur {G}"
        f" à un jalon au moins entre {DEBUT:.0e} et {X:.0e}")
    pd = [int(dehors[dec == d].any(axis=0).sum()) for d in decades]
    dit("   décade par décade, le nombre d'écarts qui la franchissent à un jalon au moins : " + ", ".join(str(v) for v in pd) + f" (en moyenne {np.mean(pd):.1f} sur {G}, soit {100 * np.mean(pd) / G:.1f} % par décade)")
    dit(f"   part des points (un par écart et par jalon) au-delà de la barre : {100 * dehors.mean():.2f} % ; les jumeaux : {int(dehors[:, 0].sum())} jalons, les cousins : {int(dehors[:, 1].sum())}, l'écart 6 : {int(dehors[:, 2].sum())}")
    B["barre"] = {"en_racine_S": barre, "franchie_par": int(franchi.sum()), "par_decade": pd, "moyenne_par_decade": float(np.mean(pd)), "part_des_points": float(dehors.mean()),
                  "jalons_dehors": {str(h): int(dehors[:, j].sum()) for j, h in enumerate(TROIS)}}
    pas4 = slice(None, None, 2)
    B["courbes"] = {"log10_x": [round(float(v), 5) for v in lg[pas4]],
                    "quantiles": {str(q): [round(float(v), 4) for v in np.quantile(zg[pas4], q / 100, axis=1)] for q in (5, 25, 50, 75, 95)},
                    "trois": {str(h): [round(float(v), 4) for v in zg[pas4, j]] for j, h in enumerate(TROIS)},
                    "centre_z": [round(float(v), 4) for v in (cg / rPg).mean(axis=1)[pas4]], "moyenne_z": [round(float(v), 4) for v in zm[pas4]],
                    "log10_x_centre": [round(float(v), 5) for v in lg], "centre_mesure": [round(float(v), 4) for v in mes], "centre_attendu": [round(float(v), 4) for v in att],
                    "centre_regulier": [round(float(v), 4) for v in reg], "centre_zeros": [round(float(v), 4) for v in zer] if gam is not None else None}
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
