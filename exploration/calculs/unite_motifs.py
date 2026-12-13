#!/usr/bin/env python3
"""unite_motifs.py : l'unité de hasard des triplets et des quadruplets de nombres premiers.

unite_de_hasard.py a mesuré, sur 500 écarts, que l'écart d'un compte de PAIRES vaut à peu près la moitié de ce que donnerait un tirage
au hasard. Ici on fait la même mesure pour les triplets et les quadruplets, sur les centaines de motifs comptés par unite_motifs.c.

Un motif est noté par ses écarts au plus grand nombre q : le triplet (a, b) est (q - b, q - a, q), le quadruplet (a, b, c) est
(q - c, q - b, q - a, q). Pour chaque motif T de k nombres et chaque jalon x :
    N_T(x) = nombre de fois où le motif se présente avec q <= x                                          (compté par le crible)
    P_T(x) = S(T) * intégrale, du premier q possible à x, de dt / (ln(t - c) ... ln(t - a) ln t)         (Hardy et Littlewood)
    z_T(x) = (N_T(x) - P_T(x)) / racine(P_T(x))                            l'écart, en unités de Poisson : un tirage au hasard donnerait 1
S(T) est la série singulière du motif : le produit, sur les nombres premiers p, de (1 - nu_p / p) / (1 - 1/p)^k, où nu_p est le nombre
de restes distincts du motif modulo p. Pour (p, p + 2, p + 6) et (p, p + 4, p + 6) c'est C3 = 2,858..., pour (p, p + 2, p + 6, p + 8)
c'est C4 = 4,151...

LE CENTRE DU NUAGE. Comme pour les paires : chacun des k nombres du motif apporte l'écart des nombres premiers eux-mêmes. Avec le
poids qui convient, le centre attendu du motif T est   c_T(x) = k S(T) M_k(x)   (pour les paires : 2 S(h) M_2(x)), où M_k(x) est la
somme des 1 / ln^(k-1) p sur les nombres premiers p <= x, moins l'intégrale de dt / ln^k t. Pour les paires on pouvait partir de 2 :
M_2 se compte en milliers, et ce qui se passe parmi les tout petits nombres n'y change rien. Pour k = 3 ou 4, M_k reste de l'ordre de
l'unité, et les petits nombres (où 1 / ln^k t est énorme et la densité 1 / ln t fausse) le fausseraient. On part donc du premier jalon,
x0 = 10^6 :
    M_k(x) = - racine(x0) / ln^k x0  +  (somme des 1 / ln^(k-1) p, pour x0 < p <= x)  -  (intégrale de x0 à x de dt / ln^k t)
Le premier terme est le retard régulier accumulé avant x0, à son premier ordre (les carrés des nombres premiers). Ce centre est petit :
un dixième d'unité pour les triplets, quelques centièmes pour les quadruplets. Le retirer ou non change peu la mesure.
L'UNITÉ MESURÉE est la largeur du nuage autour de ce centre : la racine de la moyenne des carrés de (N_T - P_T - c_T) / racine(P_T).

Ce que le programme sort :
  1. les contrôles (les comptes des trois motifs du dossier contre les tables publiées et contre phrase_motifs.txt ; les nombres premiers) ;
  2. les écarts en unités de Poisson, sans rien corriger ;
  3. le centre du nuage, mesuré et attendu ;
  4. l'unité mesurée, décade par décade, pour les triplets puis pour les quadruplets ; ce dont elle dépend ;
  5. la place des trois motifs du dossier parmi les autres ;
  6. ce que deviennent les nombres de la section sur les triplets.

usage : python unite_motifs.py [fichiers de unite_motifs.c] [--json f.json]
        sans fichier : unite_motifs_comptes.txt et unite_motifs_premiers.txt, à côté du programme (et de phrase_motifs.py, unite_de_hasard.py).

HONNÊTETÉ : c'est une mesure, pas une démonstration. Personne ne sait même démontrer qu'il y a une infinité de triplets. Rien ici ne
touche à l'hypothèse de Riemann.
"""
import sys, os, math, json
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np
import phrase_motifs as PM
import unite_de_hasard as U

DOSSIER = {(4, 6): "triplets (p, p+2, p+6)", (2, 6): "triplets (p, p+4, p+6)", (2, 6, 8): "quadruplets (p, p+2, p+6, p+8)"}
COMPTES_10_13 = {(4, 6): 1189795268, (2, 6): 1189826966, (2, 6, 8): 60070590}          # phrase_motifs.txt
GRILLE = [round(10 ** (6 + k / 100) / 128) * 128 for k in range(701)]                   # 100 jalons par décade, de 10^6 à 10^13, multiples de 128
GL_X, GL_W = np.polynomial.legendre.leggauss(8)


def crible(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


_PREMIERS = None
_QUEUE = {}


def serie(T):
    """la série singulière du motif {0} + T : produit sur p de (1 - nu_p / p) / (1 - 1/p)^k. Au-delà de 126 (plus que tout écart du
    motif), nu_p = k : ce bout du produit ne dépend que de k ; on le pousse jusqu'à 10^7 et on estime le reste."""
    global _PREMIERS
    if _PREMIERS is None:
        _PREMIERS = crible(10 ** 7)
    t = (0,) + tuple(T); k = len(t)
    if k not in _QUEUE:
        g = _PREMIERS[_PREMIERS > 126].astype(np.float64)
        reste = -k * (k - 1) / 2 / (1e7 * math.log(1e7)) * (1 - 1 / math.log(1e7))       # somme des 1/p² au-delà de 10^7, environ 1 / (P ln P)
        _QUEUE[k] = math.exp(float(np.sum(np.log1p(-k / g) - k * np.log1p(-1 / g))) + reste)
    s = _QUEUE[k]
    for p in _PREMIERS[_PREMIERS <= 126]:
        p = int(p); nu = len({d % p for d in t})
        if nu == p:
            return 0.0
        s *= (1 - nu / p) / (1 - 1 / p) ** k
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


def correction(T, xs):
    """intégrale, de dmax + 3 à x, de [ 1 / (produit des ln(t - d)) - 1 / ln^k t ] dt, pour chaque x de xs (croissants), d parcourant
    {0} + T. Variable v = ln(t - dmax). La différence est calculée sans soustraire deux nombres presque égaux."""
    ds = (0,) + tuple(T); k = len(ds); dmax = max(ds)

    def g(v):
        t = np.exp(v) + dmax; L = np.log(t)
        diff = np.zeros_like(L); prod = np.ones_like(L); pu = np.ones_like(L)             # prod = produit des (L + e_i) ; diff = prod - L^m ; pu = L^m
        for d in ds:
            e = np.log1p(-d / t)                                                       # ln(t - d) - ln t
            diff = diff * (L + e) + pu * e
            prod = prod * (L + e); pu = pu * L
        return np.exp(v) * (-diff) / (prod * pu)                                       # dt = e^v dv
    v = np.log(np.asarray(xs, dtype=np.float64) - dmax); v0 = math.log(3.0)
    c0 = float(quadrature(g, v0, v[0], 600))
    pas = quadrature(g, v[:-1], v[1:], 2)
    return c0 + np.concatenate([[0.0], np.cumsum(pas)])


def lire(noms):
    """les fichiers de unite_motifs.c. Renvoie les jalons, la liste des triplets, celle des quadruplets, les comptes cumulés (une colonne
    par motif, triplets d'abord), le nombre de nombres premiers <= x et les sommes des 1 / ln^k p (k = 1, 2, 3) pour p <= x, 2 compris"""
    comptes, premiers = {}, {}; tri = qua = None
    for nom in noms:
        sorte, fini = None, False
        for l in open(nom, encoding="utf-8"):
            if l.startswith("# unite_motifs, les premiers"):
                sorte = "premiers"; fini = False
            elif l.startswith("# unite_motifs A"):
                sorte = "comptes"; fini = False
            elif l.startswith("# triplets"):
                t = [tuple(int(v) for v in m.split(",")) for m in l.split(":")[1].split()]; assert tri in (None, t); tri = t
            elif l.startswith("# quadruplets"):
                t = [tuple(int(v) for v in m.split(",")) for m in l.split(":")[1].split()]; assert qua in (None, t); qua = t
            elif l.startswith("#"):
                continue
            elif l.startswith("fini"):
                fini = True
            elif sorte == "premiers":
                t = l.split(); premiers[int(t[0])] = (int(t[1]), float(t[2]), float(t[3]), float(t[4]))
            else:
                t = l.split(); comptes[int(t[0])] = np.array(t[1:], dtype=np.int64)
        assert fini, nom
    xs = sorted(comptes)
    assert xs == sorted(premiers), "les jalons des comptes et ceux des premiers ne sont pas les mêmes"
    cum = np.cumsum(np.array([comptes[x] for x in xs]), axis=0); assert cum.shape[1] == len(tri) + len(qua)
    npr = 1 + np.cumsum(np.array([premiers[x][0] for x in xs], dtype=np.int64))
    sk = [1 / math.log(2) ** k + np.cumsum(np.array([premiers[x][k] for x in xs], dtype=np.float64)) for k in (1, 2, 3)]
    return np.array(xs, dtype=np.int64), tri, qua, cum, npr, sk


def comptes_prevus(xs, motifs):
    """P_T(x) pour chaque jalon et chaque motif ; renvoie aussi les séries singulières et les intégrales exactes I3(x), I4(x) (de 2 à x)"""
    I = np.array([[float(v) for v in PM.integrales(int(x))] for x in xs])               # colonnes : I3, I4
    S = np.array([serie(T) for T in motifs])
    P = np.empty((len(xs), len(motifs)))
    for j, T in enumerate(motifs):
        k = len(T) + 1
        P[:, j] = S[j] * (I[:, k - 3] - float(PM.integrales(max(T) + 3)[k - 3]) + correction(T, xs))
    return P, S, I


def dit(*a):
    print(*a)


rms = U.rms
droite = U.droite

if __name__ == "__main__":
    args = list(sys.argv[1:]); nom_json = None
    if "--json" in args:
        i = args.index("--json"); nom_json = args[i + 1]; del args[i:i + 2]
    noms = args or [os.path.join(ICI, "unite_motifs_comptes.txt"), os.path.join(ICI, "unite_motifs_premiers.txt")]
    xs, tri, qua, cum, npr, sk = lire(noms)
    motifs = tri + qua; nT, nQ = len(tri), len(qua)
    X = int(xs[-1]); nX = round(math.log10(X)); assert X == 10 ** nX
    assert set(g for g in GRILLE if g <= X) <= set(int(x) for x in xs), "il manque des jalons de la grille"
    assert abs(serie((4, 6)) / float(PM.C3) - 1) < 1e-8 and abs(serie((2, 6)) / float(PM.C3) - 1) < 1e-8 and abs(serie((2, 6, 8)) / float(PM.C4) - 1) < 1e-8
    P, S, I = comptes_prevus(xs, motifs)
    D = cum - P; rP = np.sqrt(P); z = D / rP
    xf = xs.astype(np.float64); lnx = np.log(xf); lx = np.log10(xf)
    kk = np.array([len(T) + 1 for T in motifs])
    i0 = 0; x0 = float(xs[0]); assert int(xs[0]) == GRILLE[0]                         # le premier jalon : 10^6 (à 64 près)
    Mk = {k: -math.sqrt(x0) / math.log(x0) ** k + (sk[k - 2] - sk[k - 2][i0]) - (I[:, k - 3] - I[i0, k - 3]) for k in (3, 4)}       # M_3 et M_4, comptés depuis x0
    centre = np.empty(D.shape)
    for j in range(len(motifs)):
        centre[:, j] = kk[j] * S[j] * Mk[int(kk[j])]
    zc = (D - centre) / rP
    B = {"X": X, "triplets": nT, "quadruplets": nQ, "diametre_triplets": max(max(T) for T in tri), "diametre_quadruplets": max(max(T) for T in qua)}
    col = {T: j for j, T in enumerate(motifs)}
    dit(f"L'UNITÉ DE HASARD DES TRIPLETS ET DES QUADRUPLETS : {nT} TRIPLETS (dans {B['diametre_triplets']} nombres au plus), {nQ} QUADRUPLETS (dans {B['diametre_quadruplets']}), JUSQU'À {X:.0e}")
    dit("")
    dit("1. CONTRÔLES")
    for n in range(7, nX + 1):
        i = int(np.searchsorted(xs, 10 ** n)); assert xs[i] == 10 ** n
        assert int(cum[i, col[(4, 6)]] + cum[i, col[(2, 6)]]) == PM.OEIS_TRIPLETS[n - 1], n       # la table commence à 10^1
        assert int(cum[i, col[(2, 6, 8)]]) == PM.OEIS_QUADRUPLETS[n - 1] - 1, n
        assert int(npr[i]) == U.PI[n], n
    dit(f"   aux puissances de dix, de 10^7 à 10^{nX} : le total des deux triplets du dossier et le compte de ses quadruplets sont ceux des tables publiées")
    dit(f"   (A055737 ; A055738 moins un), et le nombre de nombres premiers est celui de la table A006880")
    iX = len(xs) - 1
    if nX == 13:
        for T, v in COMPTES_10_13.items():
            assert int(cum[iX, col[T]]) == v, T
        dit("   en 10^13, les trois comptes sont ceux de phrase_motifs.txt : " + ", ".join(f"{COMPTES_10_13[T]} {DOSSIER[T]}" for T in DOSSIER))
    for T, c in (((4, 6), "A"), ((2, 6), "B"), ((2, 6, 8), "Q")):
        dit(f"   {DOSSIER[T]:32s} : S = {S[col[T]]:.9f} ; en {X:.0e} : compte {int(cum[iX, col[T]])}, prévu {P[iX, col[T]]:.1f} (avec l'intégrale depuis 2, comme phrase_motifs.py : {float(PM.prevision(c, X)):.1f})")
    nom_pairs = os.path.join(ICI, "unite_ecarts_premiers.txt")
    if os.path.exists(nom_pairs):                                                      # la somme des 1 / ln p, déjà faite par unite_ecarts.c : même résultat ?
        ref = {}; tot = 1 / math.log(2)
        for l in open(nom_pairs):
            if l[0] not in "#f":
                t = l.split(); tot += float(t[2]); ref[int(t[0])] = tot
        com = [i for i, x in enumerate(xs) if int(x) in ref]
        ec = max(abs(sk[0][i] - ref[int(xs[i])]) for i in com)
        dit(f"   la somme des 1 / ln p est la même que celle de unite_ecarts.c aux {len(com)} jalons communs, à {ec:.1e} près")
        assert ec < 1e-3
    tt = int(cum[iX, :nT].sum()); tq = int(cum[iX, nT:].sum())
    dit(f"   en tout : {tt} triplets et {tq} quadruplets comptés ; S(T) va de {S[:nT].min():.3f} à {S[:nT].max():.3f} pour les triplets, de {S[nT:].min():.3f} à {S[nT:].max():.3f} pour les quadruplets")
    dit(f"   M_3 = {Mk[3][iX]:+.3f} et M_4 = {Mk[4][iX]:+.3f} en {X:.0e}")
    B["triplets_en_tout"] = tt; B["quadruplets_en_tout"] = tq
    B["S"] = {"triplets": [float(S[:nT].min()), float(S[:nT].max())], "quadruplets": [float(S[nT:].min()), float(S[nT:].max())]}

    grille = set(GRILLE)
    resultats = {}
    for nom, k, m, debut in (("triplets", 3, slice(0, nT), 6), ("quadruplets", 4, slice(nT, nT + nQ), 7)):
        R = {}; resultats[nom] = R
        sel = np.array([int(x) in grille and x >= 10 ** debut for x in xs])
        xg, lg, lng = xs[sel], lx[sel], lnx[sel]; xgf = xg.astype(np.float64)
        zg, zcg, Dg, Pg, cg = z[sel][:, m], zc[sel][:, m], D[sel][:, m], P[sel][:, m], centre[sel][:, m]
        Sm = S[m]; Mg = Mk[k][sel]; mot = motifs[m]; G = len(mot); rPg = np.sqrt(Pg)
        dec = np.minimum(np.floor(lg + 1e-9).astype(int), nX - 1); decades = list(range(debut, nX))
        nom_dec = lambda d: f"10^{d:<2d} à 10^{d + 1:<2d}"
        R["debut"] = debut; R["jalons"] = int(sel.sum()); R["nombre"] = G
        dit("")
        dit(f"=========== LES {nom.upper()} : {G} motifs, {int(sel.sum())} jalons de 10^{debut} à {X:.0e} (100 par décade)")
        dit("")
        dit("2. EN UNITÉS DE POISSON, SANS RIEN CORRIGER (un tirage au hasard : taille 1, centrée sur 0)")
        dit("   décade            taille (racine de la moyenne des z²)    moyenne des z    centre attendu    part des z négatifs")
        R["brut"] = []
        for d in decades:
            q = dec == d; a = zg[q]; ca = (cg[q] / rPg[q]).mean()
            dit(f"   {nom_dec(d)}            {rms(a):.3f}                             {a.mean():+.3f}           {ca:+.3f}            {100 * np.mean(a < 0):.1f} %")
            R["brut"].append({"n": d, "taille": rms(a), "moyenne": float(a.mean()), "centre_attendu": float(ca), "part_negative": float(np.mean(a < 0))})
        dit("")
        dit(f"3. LE CENTRE DU NUAGE : mesuré (moyenne des D_T / S(T)) contre attendu ({k} M_{k}), tous deux multipliés par ln^{k} x / racine(x)")
        ech = lng ** k / np.sqrt(xgf)
        mes = (Dg / Sm[None, :]).mean(axis=1) * ech; att = k * Mg * ech
        p1, c1 = droite(mes, att)
        dit(f"   le centre mesuré suit le centre attendu avec une pente de {p1:.3f} (1 si l'heuristique est juste) et une corrélation de {c1:+.3f}")
        zm = zg.mean(axis=1); zcm = zcg.mean(axis=1); ca = (cg / rPg).mean(axis=1)
        rho = float(np.corrcoef(zcg.T)[~np.eye(G, dtype=bool)].mean()); bruit = rms(zcg) * math.sqrt(1 / G + max(rho, 0))
        dit(f"   en unités de Poisson : le centre attendu a pour taille {rms(ca):.3f} le long de la route ; le centre mesuré {rms(zm):.3f} ; une fois le centre attendu retiré, {rms(zcm):.3f}")
        dit(f"   le bruit d'une moyenne sur {G} motifs qui se ressemblent un peu (corrélation moyenne {rho:+.3f}) : {bruit:.3f}. Le centre attendu est donc trop petit pour être contrôlé ici.")
        R["centre"] = {"pente": p1, "correlation": c1, "taille_z": rms(zm), "taille_z_recentre": rms(zcm), "taille_attendue": rms(ca), "bruit": bruit, "correlation_entre_routes": rho}
        dit("")
        dit("4. L'UNITÉ MESURÉE : la largeur du nuage autour du centre attendu (un tirage au hasard : 1)")
        dit("   décade            unité     variance     moyenne des zc    part des zc négatifs")
        R["par_decade"] = []
        for d in decades:
            q = dec == d; a = zcg[q]
            dit(f"   {nom_dec(d)}    {rms(a):.3f}     {rms(a) ** 2:.3f}        {a.mean():+.3f}             {100 * np.mean(a < 0):.1f} %")
            R["par_decade"].append({"n": d, "unite": rms(a), "moyenne": float(a.mean())})
        Uu = rms(zcg); R["unite"] = Uu
        dit(f"   ensemble          {Uu:.3f}     {Uu * Uu:.3f}        {zcg.mean():+.3f}             {100 * np.mean(zcg < 0):.1f} %")
        unite_dec = np.array([R["par_decade"][int(d) - debut]["unite"] for d in dec])
        w = np.abs(zcg) / unite_dec[:, None]
        parts = [float(np.mean(w > v)) for v in (1, 2, 3)]
        dit(f"   la forme du nuage : {100 * parts[0]:.1f} % des points à plus d'une unité du centre, {100 * parts[1]:.2f} % à plus de deux, {100 * parts[2]:.3f} % à plus de trois (courbe en cloche : 31,7 %, 4,55 %, 0,270 %)")
        R["forme"] = parts
        par_motif = np.sqrt(np.mean(zcg ** 2, axis=0))
        dit(f"   d'un motif à l'autre, la taille typique sur toute la route va de {par_motif.min():.2f} {mot[int(np.argmin(par_motif))]} à {par_motif.max():.2f} {mot[int(np.argmax(par_motif))]} ;"
            f" médiane {np.median(par_motif):.3f} ; la moitié des motifs entre {np.quantile(par_motif, 0.25):.2f} et {np.quantile(par_motif, 0.75):.2f}")
        R["par_motif"] = {"min": float(par_motif.min()), "max": float(par_motif.max()), "mediane": float(np.median(par_motif)), "q25": float(np.quantile(par_motif, 0.25)),
                          "q75": float(np.quantile(par_motif, 0.75)), "valeurs": [round(float(v), 4) for v in par_motif]}
        # de quoi dépend-elle ? du diamètre du motif, de sa série singulière
        diam = np.array([max(T) for T in mot])
        dit("   dépend-elle du motif ?")
        R["familles"] = []
        tiers = np.quantile(diam, [1 / 3, 2 / 3]); ts = np.quantile(Sm, [1 / 3, 2 / 3])
        for nomf, mf in ((f"les plus serrés (dans {int(tiers[0])} nombres au plus)", diam <= tiers[0]), ("les moyens", (diam > tiers[0]) & (diam <= tiers[1])),
                         (f"les plus larges (plus de {int(tiers[1])})", diam > tiers[1]), (f"S(T) petite (au plus {ts[0]:.2f})", Sm <= ts[0]), (f"S(T) grande (plus de {ts[1]:.2f})", Sm > ts[1])):
            a = zcg[:, mf]
            dit(f"      {nomf:42s} {int(mf.sum()):4d} motifs : unité {rms(a):.3f}")
            R["familles"].append({"nom": nomf, "nombre": int(mf.sum()), "unite": rms(a)})
        c = float(np.corrcoef(Sm, par_motif)[0, 1]); c2 = float(np.corrcoef(diam, par_motif)[0, 1])
        dit(f"      corrélation de la taille typique avec S(T) : {c:+.3f} ; avec le diamètre du motif : {c2:+.3f} (erreur type {1 / math.sqrt(G):.3f})")
        Rc = np.corrcoef(zcg.T); hors = Rc[~np.eye(G, dtype=bool)]
        dit(f"      deux motifs se suivent-ils ? corrélation moyenne entre deux routes recentrées : {hors.mean():+.3f}")
        R["correlations"] = {"S": c, "diametre": c2, "entre_routes": float(hors.mean())}
        mem = {}
        for nomm, pas in (("un dixième de décade", 10), ("une demi-décade", 50), ("une décade", 100)):
            a = (zcg[:-pas] / unite_dec[:-pas, None]).ravel(); b = (zcg[pas:] / unite_dec[pas:, None]).ravel(); mem[nomm] = float(np.corrcoef(a, b)[0, 1])
        dit("      la mémoire d'une route : " + " ; ".join(f"{n} plus loin, {v:+.2f}" for n, v in mem.items()))
        R["memoire"] = mem
        dit("")
        dit("5. LES MOTIFS DU DOSSIER PARMI LES AUTRES")
        Mu = np.max(w, axis=0)
        dit(f"   le plus grand écart de chaque route, en unités mesurées : le plus petit {Mu.min():.2f}, la médiane {np.median(Mu):.2f}, neuf sur dix en dessous de {np.quantile(Mu, 0.9):.2f}, le plus grand {Mu.max():.2f} {mot[int(np.argmax(Mu))]}")
        R["maxima"] = {"min": float(Mu.min()), "mediane": float(np.median(Mu)), "q90": float(np.quantile(Mu, 0.9)), "max": float(Mu.max())}
        R["dossier"] = {}
        fact = rPg / np.sqrt(Sm)[None, :] * (lng ** (k / 2) / np.sqrt(xgf))[:, None]       # un tirage au hasard, à l'échelle n = D ln^(k/2) x / racine(x), divisé par racine(S)
        for T in DOSSIER:
            if T in mot:
                j = mot.index(T); nT_ = Dg[:, j] * lng ** (k / 2) / np.sqrt(xgf)
                un = [R["par_decade"][d - debut]["unite"] * math.sqrt(Sm[j]) * float(fact[dec == d, j].mean()) for d in decades]
                tn = [rms(nT_[dec == d]) for d in decades]
                dit(f"   {DOSSIER[T]} : taille typique sur la route {par_motif[j]:.2f} ({int(np.sum(par_motif < par_motif[j]))} motifs sur {G} font moins) ;"
                    f" plus grand écart {Mu[j]:.2f} unités mesurées ({int(np.sum(Mu < Mu[j]))} font moins)")
                dit(f"        à l'échelle de la section (D ln^{k / 2:g} x / racine(x)) : racine(S) = {math.sqrt(Sm[j]):.3f} ; un tirage au hasard : de {math.sqrt(Sm[j]) * fact[:, j].min():.2f} à {math.sqrt(Sm[j]) * fact[:, j].max():.2f} ;"
                    f" unité mesurée, décade par décade : " + ", ".join(f"{v:.2f}" for v in un) + " ; taille de l'écart : " + ", ".join(f"{v:.2f}" for v in tn))
                R["dossier"][",".join(map(str, T))] = {"taille": float(par_motif[j]), "rang_de_la_taille": int(np.sum(par_motif < par_motif[j])), "max": float(Mu[j]), "rang_du_max": int(np.sum(Mu < Mu[j])),
                                                       "racine_S": math.sqrt(Sm[j]), "poisson_min": math.sqrt(Sm[j]) * float(fact[:, j].min()), "poisson_max": math.sqrt(Sm[j]) * float(fact[:, j].max()),
                                                       "unite_par_decade": un, "taille_par_decade": tn,
                                                       "poisson_par_decade": [math.sqrt(Sm[j]) * float(fact[dec == d, j].mean()) for d in decades]}
        pas2 = slice(None, None, 1)
        R["courbes"] = {"log10_x": [round(float(v), 4) for v in lg[pas2]],
                        "quantiles": {str(q): [round(float(v), 4) for v in np.quantile(zg[pas2], q / 100, axis=1)] for q in (5, 25, 50, 75, 95)},
                        "dossier": {",".join(map(str, T)): [round(float(v), 4) for v in zg[pas2, mot.index(T)]] for T in DOSSIER if T in mot},
                        "centre_z": [round(float(v), 4) for v in (cg / rPg).mean(axis=1)[pas2]]}
    B.update(resultats)
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
