#!/usr/bin/env python3
"""unite_motifs_modele.py : ce que prévoient Hardy et Littlewood pour l'unité des triplets et des quadruplets.

C'est unite_modele.py, récrit pour un motif quelconque de k nombres premiers (k = 2, 3 ou 4). Un motif est noté par ses écarts au plus
grand nombre q : (d_1, ..., d_{k-1}), pour les nombres q - d_{k-1}, ..., q - d_1, q.

Le modèle. Dans la route de 0 à x, soit N le nombre de fois où le motif se présente (q <= x), et M la somme des 1 / ln^(k-1) p sur
les nombres premiers p <= x. Si l'on croit Hardy et Littlewood (la probabilité que les nombres n + u, pour u dans un ensemble U,
soient tous premiers est S(U) fois le produit des 1 / ln(n + u)), on sait écrire :
    moyenne de N = S * somme des w(t),                       w(t) = produit des 1 / ln(t - d_i)
    Var(N)    = moyenne + 2 * somme sur j >= 1 de [ S(deux motifs décalés de j) - S² ] * (somme des w(t) w(t + j))
                (quand les deux motifs ont des nombres en commun, il y a moins de 2k nombres : ces j sont traités à part)
    Var(M)    = somme des (1 / ln^(2k-1) t)(1 - 1 / ln t) + 2 * somme sur j >= 1 de [ S({0, j}) - 1 ] * (somme des u(t) u(t + j)),   u(t) = 1 / ln^k t
    Cov(N, M) = somme sur j de [ S(le motif et un nombre de plus, en j) - S ] * (somme des w(q) u(q + j)) + les cas où ce nombre est dans le motif
Ce qu'on en tire :
    Cov(N, M) / Var(M)                    de combien le compte du motif suit les nombres premiers : la formule du centre dit k S ;
    Var(N - k S M) / moyenne              la variance du compte une fois le centre retiré : le carré de l'unité (un tirage au hasard : 1).

Ce que le programme sort :
  1. un contrôle : pour les paires (k = 2), il retrouve les nombres de unite_modele.txt ;
  2. pour un échantillon de triplets et de quadruplets, la variance prévue de la route recentrée jusqu'à x = 10^6, 10^6,5 et 10^7,
     à côté de la variance mesurée par unite_motifs.py ;
  3. un essai de prolongement par une droite en 1 / ln x, comparé à l'unité mesurée décade par décade.

usage : python unite_motifs_modele.py [fichiers de unite_motifs.c] [--json f.json] [--garde f.npz]
        à côté de unite_motifs.py ; une heure sur un cœur, 3 Go. Avec --garde, les valeurs du modèle sont gardées dans f.npz et relues.

HONNÊTETÉ : le modèle est une conjecture, employée ici bien au-delà des fenêtres étroites où on la croit sûre, et ce n'est pas un vrai
tirage : ses « variances » peuvent être négatives. Un accord avec la mesure n'est pas une démonstration. Rien ici ne touche à
l'hypothèse de Riemann.
"""
import sys, os, math, json, random, time
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import numpy as np
import unite_motifs as UM
import unite_modele as UP

PT = 500                                   # jusqu'à 500 : on compte les restes un par un ; au-delà, deux nombres d'un même motif ne se confondent jamais modulo p


def crible(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def queue(m, P, borne=PT):
    """produit, sur les nombres premiers p > borne, de (1 - m/p) / (1 - 1/p)^m, avec une estimation de ce qui reste au-delà de la liste P
    (voir unite_modele.py)"""
    g = P[P > borne].astype(np.float64); n = float(P[-1]); z = math.log(n)
    reste = (1 - 1 / z + 2 / z ** 2 - 6 / z ** 3 + 24 / z ** 4) / (n * z)
    return math.exp(float(np.sum(np.log1p(-m / g) - m * np.log1p(-1 / g))) - m * (m - 1) / 2 * reste)


def serie_ensemble(U, P):
    """série singulière d'un ensemble d'entiers : produit sur p de (1 - nu_p / p) / (1 - 1/p)^m, m = nombre d'éléments"""
    U = sorted(set(U)); m = len(U); s = 1.0; larg = U[-1] - U[0]
    for p in P[P <= max(PT, larg + 1)]:
        p = int(p); nu = len({u % p for u in U})
        if nu == p:
            return 0.0
        s *= (1 - nu / p) / (1 - 1 / p) ** m
    return s * queue(m, P, max(PT, larg + 1))


def series_deux(ds, J, P):
    """val[j] = série singulière de deux exemplaires du motif décalés de j (les nombres -d et j - d), pour j = 0..J, comptée pour 2k
    nombres. Les cases où les deux exemplaires ont un nombre en commun (j = une différence de deux écarts) ne servent pas."""
    k = len(ds); val = np.ones(J + 1)
    for p in P[P <= PT]:
        p = int(p); base = {(-d) % p for d in ds}
        tab = np.array([(1 - len(base | {(r - d) % p for d in ds}) / p) / (1 - 1 / p) ** (2 * k) for r in range(p)])
        val *= np.resize(tab, J + 1)
    val *= queue(2 * k, P)
    mult = {}
    for a in ds:
        for b in ds:
            mult[b - a] = mult.get(b - a, 0) + 1                                       # j = b - a (modulo p) : le nombre -a du premier et le nombre j - b du second se confondent
    for p in P[(P > PT) & (P <= J + max(ds))]:
        p = int(p)
        for delta, c in mult.items():
            val[delta % p::p] *= (1 - (2 * k - c) / p) / (1 - 2 * k / p)
    return val, sorted(d for d in mult if d > 0)


def series_plus(ds, L, P):
    """val[j + L] = série singulière du motif et d'un nombre de plus, en j (les nombres -d et j), pour j = -L..L, comptée pour k + 1 nombres"""
    k = len(ds); n = 2 * L + 1; val = np.ones(n)
    for p in P[P <= PT]:
        p = int(p); base = {(-d) % p for d in ds}
        tab = np.array([(1 - len(base | {r}) / p) / (1 - 1 / p) ** (k + 1) for r in range(p)])
        val *= np.resize(np.roll(tab, L % p), n)
    val *= queue(k + 1, P)
    for p in P[(P > PT) & (P <= L + max(ds))]:
        p = int(p); f = (1 - k / p) / (1 - (k + 1) / p)
        for d in ds:
            val[(L - d) % p::p] *= f                                                   # p divise j + d
    return val


def series_paire(L, P):
    """S({0, j}) pour j = 0..L (nulle si j est impair)"""
    val = np.ones(L + 1)
    for p in P[P <= PT]:
        p = int(p)
        val *= np.resize(np.array([(1 - len({0, r}) / p) / (1 - 1 / p) ** 2 for r in range(p)]), L + 1)
    val *= queue(2, P)
    for p in P[(P > PT) & (P <= L)]:
        p = int(p); val[p::p] *= (1 - 1 / p) / (1 - 2 / p)
    return val


def route(ds, x, sv, sp, s2, P):
    """pour la route de 0 à x : renvoie Var(N - k S M) / moyenne, Var(N) / moyenne, Cov(N, M) / Var(M) / (k S), Var(M)"""
    k = len(ds); dmax = max(ds); a = dmax + 2; L = x - a
    val, speciaux = sv
    S = serie_ensemble([-d for d in ds], P)
    t = np.arange(a + 1, x + 1, dtype=np.float64); lt = np.log(t)
    w = np.ones(L)
    for d in ds:
        w /= np.log(t - d) if d else lt
    u = 1 / lt ** k
    n = 1 << int(math.ceil(math.log2(2 * L)))
    mu = S * float(w.sum())
    Fw = np.fft.rfft(w, n); Fu = np.fft.rfft(u, n)
    # Cov(N, M) : X[j modulo n] = somme des w(q) u(q + j). On ne garde chaque grand tableau que le temps de s'en servir.
    X = np.fft.irfft(np.conj(Fw) * Fu, n)
    c = len(sp) // 2
    cov = float(np.dot(sp[c:c + L], X[:L])) + float(np.dot(sp[c - (L - 1):c], X[n - (L - 1):])) - S * (float(X[:L].sum()) + float(X[n - (L - 1):].sum()))
    for d in ds:                                                                       # j = -d : le nombre de plus est l'un des nombres du motif ; ce terme-là ne compte pas ici
        cov -= (float(sp[c - d]) - S) * float(X[(-d) % n])
    del X
    for d in ds:                                                                       # ... il compte ainsi : S w(q) a(q - d) (1 - 1 / ln(q - d)), si q - d est dans la route
        dans = t - d > a; ld = np.log(t[dans] - d)
        cov += S * float(np.sum(w[dans] / ld ** (k - 1) * (1 - 1 / ld)))
        del dans, ld
    # Var(M), avec le poids 1 / ln^(k-1) t
    Cuu = np.fft.irfft(Fu * np.conj(Fu), n)                                            # Cuu[j] = somme des u(t) u(t + j)
    del Fu
    varM = float(np.sum(u / lt ** (k - 1) * (1 - 1 / lt))) + 2 * (float(np.dot(s2[1:L], Cuu[1:L])) - float(Cuu[1:L].sum()))
    del Cuu
    # Var(N)
    Cww = np.fft.irfft(Fw * np.conj(Fw), n)                                            # Cww[j] = somme des w(t) w(t + j)
    del Fw
    somme = float(np.dot(val[1:L], Cww[1:L])) - S * S * float(Cww[1:L].sum())          # les j >= 1, tous comptés comme si les deux exemplaires n'avaient rien en commun
    commun = 0.0
    for delta in speciaux:                                                             # deux exemplaires décalés de delta : ils partagent au moins un nombre
        somme -= (float(val[delta]) - S * S) * float(Cww[delta])
        Uq = sorted({-d for d in ds} | {delta - d for d in ds})
        pr = np.ones(L - delta)
        for e in Uq:                                                                   # q va de a + 1 à x - delta ; le nombre q + e
            pr /= np.log(t[:L - delta] + e)
        commun += 2 * (serie_ensemble(Uq, P) * float(pr.sum()) - S * S * float(Cww[delta]))
        del pr
    varN = mu + 2 * somme + commun - S * S * float(Cww[0])
    del Cww
    beta = k * S
    return (varN - 2 * beta * cov + beta * beta * varM) / mu, varN / mu, cov / varM / beta, varM


def dit(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    args = list(sys.argv[1:]); nom_json = nom_garde = None
    if "--json" in args:
        i = args.index("--json"); nom_json = args[i + 1]; del args[i:i + 2]
    if "--garde" in args:
        i = args.index("--garde"); nom_garde = args[i + 1]; del args[i:i + 2]
    noms = args or [os.path.join(ICI, "unite_motifs_comptes.txt"), os.path.join(ICI, "unite_motifs_premiers.txt")]
    t0 = time.time()
    xs, tri, qua, cum, npr, sk = UM.lire(noms)
    motifs = tri + qua; nT = len(tri)
    X = int(xs[-1]); nX = round(math.log10(X))
    Pp, S, I = UM.comptes_prevus(xs, motifs)
    x0 = float(xs[0])
    Mk = {k: -math.sqrt(x0) / math.log(x0) ** k + (sk[k - 2] - sk[k - 2][0]) - (I[:, k - 3] - I[0, k - 3]) for k in (3, 4)}
    zc2 = np.empty(Pp.shape)
    for j, T in enumerate(motifs):
        k = len(T) + 1
        zc2[:, j] = (cum[:, j] - Pp[:, j] - k * S[j] * Mk[k]) ** 2 / Pp[:, j]            # le carré de l'écart recentré, en unités de Poisson
    grille = {g: i for i, g in enumerate(UM.GRILLE)}
    sel = np.array([int(x) in grille for x in xs]); zg = zc2[sel]; lg = np.log10(xs[sel].astype(np.float64))
    dec = np.minimum(np.floor(lg + 1e-9).astype(int), nX - 1)
    familles = {"triplets": slice(0, nT), "quadruplets": slice(nT, len(motifs))}
    tir = random.Random(2026)
    ech = {"triplets": sorted({(4, 6), (2, 6)} | set(tir.sample(tri, 10))), "quadruplets": sorted({(2, 6, 8)} | set(tir.sample(qua, 8)))}
    routes = [(-50, "10^5,5"), (0, "10^6"), (50, "10^6,5"), (100, "10^7")]             # la route jusqu'à 10^(6 + k/100)
    xr = {k: round(10 ** (6 + k / 100) / 128) * 128 for k, _ in routes}
    P = crible(2 * 10 ** 7)
    B = {"echantillon": {n: [list(T) for T in v] for n, v in ech.items()}, "route": [], "prolongement": {}}
    dit("CE QUE PRÉVOIENT HARDY ET LITTLEWOOD POUR L'UNITÉ DES TRIPLETS ET DES QUADRUPLETS (un tirage au hasard : 1)")
    dit("")
    dit("1. CONTRÔLE : pour les paires, la route jusqu'à 10^7, refaite ici et par les fonctions de unite_modele.py")
    Lmax = max(xr.values())
    s2 = series_paire(Lmax, P)
    for h in (2, 6):
        ds = (0, h)
        r = route(ds, xr[100], series_deux(ds, Lmax, P), series_plus(ds, Lmax, P), s2, P)
        vN, pente, vM, rec = UP.fenetre(h, h + 2, xr[100], UP.series(h, Lmax, P), UP.series3(h, Lmax, P), s2)
        assert abs(r[0] - rec) < 1e-6 and abs(r[1] - vN) < 1e-6 and abs(r[2] - pente / (2 * UP.series(h, 10, P)[1])) < 1e-6 and abs(r[3] / vM - 1) < 1e-6, (r, vN, pente, vM, rec)
        dit(f"   écart {h} : variance recentrée {r[0]:.5f} (là-bas {rec:.5f}) ; sans recentrer {r[1]:+.5f} ({vN:+.5f}) ; pente / 2 S = {r[2]:.5f} ; variance de M {r[3]:+.1f} ({vM:+.1f})")
    cle = lambda nom, T, k: nom + "_" + "_".join(map(str, T)) + "_" + str(k)
    prev = {}
    if nom_garde and os.path.exists(nom_garde):
        z = np.load(nom_garde); assert json.loads(str(z["echantillon"])) == B["echantillon"]
        prev = {c: tuple(z[c]) for c in z.files if c != "echantillon"}
    else:
        for nom in ech:
            for T in ech[nom]:
                ds = (0,) + T
                sv = series_deux(ds, Lmax, P); sp = series_plus(ds, Lmax, P)
                for k, _ in routes:
                    prev[cle(nom, T, k)] = route(ds, xr[k], sv, sp, s2 if len(ds) else None, P)
                del sv, sp
                print(f"      ({nom} {T} : fait, {time.time() - t0:.0f} s)", file=sys.stderr, flush=True)
        if nom_garde:
            np.savez(nom_garde, echantillon=json.dumps(B["echantillon"]), **{c: np.array(v) for c, v in prev.items()})

    dit("")
    dit("2. LA ROUTE ENTIÈRE, de 0 à x : variance du compte recentré, divisée par le compte prévu")
    dit("   mesurée : moyenne sur tous les motifs de la famille et sur les jalons de x à x * 10^0,1 (pour 10^6) ou de x / 10^0,1 à x * 10^0,1 ; l'erreur type vient de la dispersion entre motifs")
    dit("   prévue  : moyenne sur un échantillon de motifs (ceux du dossier, et d'autres tirés au sort)")
    for nom in ech:
        dit(f"             {nom} : " + ", ".join(str(T) for T in ech[nom]))
    for nom, m in familles.items():
        dit("")
        dit(f"   {nom}")
        for k, nomx in routes:
            pr = np.array([prev[cle(nom, T, k)] for T in ech[nom]])
            rec = next((r for r in B["route"] if r["x"] == nomx), None)
            if rec is None:
                rec = {"x": nomx, "log10_x": 6 + k / 100}; B["route"].append(rec)
            ligne = f"      x = {nomx:7s} : prévue {pr[:, 0].mean():.3f} (de {pr[:, 0].min():.3f} à {pr[:, 0].max():.3f}) ; sans recentrer {pr[:, 1].mean():+.3f} ; pente / k S : de {pr[:, 2].min():.4f} à {pr[:, 2].max():.4f}"
            rec[nom] = {"prevue": float(pr[:, 0].mean()), "prevue_min": float(pr[:, 0].min()), "prevue_max": float(pr[:, 0].max()), "brute_prevue": float(pr[:, 1].mean()),
                        "pente_min": float(pr[:, 2].min()), "pente_max": float(pr[:, 2].max())}
            if k >= 0:
                q = (lg >= 6 + k / 100 - (0.1 if k else 0) - 1e-9) & (lg <= 6 + k / 100 + 0.1 + 1e-9)
                pe = zg[q][:, m].mean(axis=0); mes, et = float(pe.mean()), float(pe.std() / math.sqrt(len(pe)))
                ligne += f" ; mesurée {mes:.3f} ± {et:.3f}"
                rec[nom].update({"mesuree": mes, "erreur_type": et})
            dit(ligne)
        for T in ech[nom]:
            if T in UM.DOSSIER:
                dit(f"      {UM.DOSSIER[T]} : prévue " + ", ".join(f"{prev[cle(nom, T, k)][0]:.3f}" for k, _ in routes))
                B.setdefault("dossier", {})[",".join(map(str, T))] = [float(prev[cle(nom, T, k)][0]) for k, _ in routes]

    dit("")
    dit(f"3. UN ESSAI DE PROLONGEMENT : la valeur prévue, ajustée par une droite a - b / ln x sur ses {len(routes)} points, puis prolongée")
    dit("   (le modèle n'est calculé que jusqu'à 10^7 ; au-delà, c'est la droite qui parle : un pari, pas un calcul)")
    lxr = np.array([math.log(xr[k]) for k, _ in routes])
    for nom, m in familles.items():
        v = np.array([np.mean([prev[cle(nom, T, k)][0] for T in ech[nom]]) for k, _ in routes])
        b1, a1 = np.polyfit(1 / lxr, v, 1); ec = float(np.abs(v - (a1 + b1 / lxr)).max())
        debut = 6 if nom == "triplets" else 7
        mes = [float(zg[dec == d][:, m].mean()) for d in range(debut, nX)]
        pro = [float(a1 + b1 / ((d + 0.5) * math.log(10))) for d in range(debut, nX)]
        dit(f"   {nom} : prévue " + ", ".join(f"{x:.4f}" for x in v) + f" ; droite : {a1:.3f} - {-b1:.2f} / ln x ; plus grand écart à la droite : {ec:.4f}")
        dit("      décade            variance mesurée    prolongée      (en racine : unité mesurée, prolongée)")
        for i, d in enumerate(range(debut, nX)):
            dit(f"      10^{d:<2d} à 10^{d + 1:<2d}        {mes[i]:.3f}            {pro[i]:.3f}                {math.sqrt(mes[i]):.3f}   {math.sqrt(pro[i]):.3f}")
        dit(f"      si la droite continuait sans fin, la variance tendrait vers {a1:.2f} et l'unité vers {math.sqrt(max(a1, 0)):.2f} : rien ne le garantit")
        B["prolongement"][nom] = {"decades": list(range(debut, nX)), "mesuree": mes, "prolongee": pro, "droite": [float(a1), float(-b1)], "ecart_a_la_droite": ec, "valeurs": [float(x) for x in v],
                                  "limite": math.sqrt(max(float(a1), 0))}
    if nom_json:
        json.dump(B, open(nom_json, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
