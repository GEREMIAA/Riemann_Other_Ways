"""liens_entre_ecarts.py : les comptes de paires de nombres premiers bougent-ils ensemble d'un écart à l'autre ?

Le modèle. Hardy et Littlewood donnent, pour tout ensemble T de k entiers, la densité des n tels que n + t soit premier pour chaque t de T :
S(T) / ln^k x, où S(T), la « série singulière », est un produit sur les nombres premiers p de (1 - nu_p / p) / (1 - 1/p)^k, nu_p étant le
nombre de restes distincts de T modulo p. Si on y croit pour k = 2, 3 et 4, on sait écrire la covariance de deux comptes dans une fenêtre
de largeur L : pour N_h = nombre de paires (q - h, q) dont le grand nombre q est dans la fenêtre,

    Cov(N_h, N_k) = somme sur j de (L - |j|) [ S(T_j) / ln^|T_j| x - S(h) S(k) / ln^4 x ],     T_j = {-h, 0, j - k, j},

où j est le décalage entre les deux paires. Quatre décalages au plus font partager un nombre premier aux deux paires (T_j n'a plus que
3 éléments, ou 2 si c'est la même paire) : ce sont les termes « partagés », en 1/ln^3 x. Tous les autres j donnent des termes en 1/ln^4 x,
petits un par un mais très nombreux. Le même calcul vaut pour le compte des nombres premiers eux-mêmes (motif {0}).

Ce programme : 1. calcule ces sommes exactement (aux erreurs d'arrondi près) pour les écarts 2, 4, ..., 12 et pour les nombres premiers ;
                2. lit les comptes par fenêtre écrits par liens_fenetres.c, les regroupe, et mesure les mêmes covariances ;
                3. compare.

usage : python liens_entre_ecarts.py fenetres.bin X R w [autre.bin X R w ...] [--json f.json]      (les fichiers écrits par liens_fenetres.c)
        python liens_entre_ecarts.py controle fenetres.bin X w        (les 2 000 premières fenêtres, recomptées par un crible tout simple)
        python liens_entre_ecarts.py modele                           (les séries singulières)
"""
import sys, math, json
import numpy as np

PETIT = 50                                   # jusque-là, on compte les restes un par un ; au-delà, les seules coïncidences viennent du décalage j
ECARTS = (2, 4, 6, 8, 10, 12)
MOTIFS = {0: (0,)}
MOTIFS.update({h: (-h, 0) for h in ECARTS})  # la paire (q - h, q), repérée par q


def premiers(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


P_TOUS = premiers(10 ** 7)
P_PETITS = [int(p) for p in P_TOUS if p <= PETIT]
P_GRANDS = P_TOUS[P_TOUS > PETIT].astype(np.float64)


def facteur(p, nu, k):
    return (1 - nu / p) / (1 - 1 / p) ** k


def queue(k):
    """produit, sur les p > PETIT, du facteur d'un ensemble de k entiers tous distincts modulo p (au-delà de 10^7, le reste vaut 1 à 1e-7 près)"""
    return float(np.exp(np.sum(np.log1p(-k / P_GRANDS) - k * np.log1p(-1 / P_GRANDS))))


QUEUE = {k: queue(k) for k in range(1, 5)}


def serie(T):
    """la série singulière d'un ensemble d'entiers dont les différences sont plus petites que PETIT"""
    T = sorted(set(T)); k = len(T); assert T[-1] - T[0] < PETIT
    v = QUEUE[k]
    for p in P_PETITS:
        v *= facteur(p, len({t % p for t in T}), k)
    return v


def permis(T):
    """les restes r modulo 10 tels qu'aucun r + t (t dans T) ne soit multiple de 2 ou de 5"""
    return [r for r in range(10) if all((r + t) % 2 and (r + t) % 5 for t in T)]


def places(L, j, T):
    """nombre de positions u de 1 à L, avec u + j aussi entre 1 et L, dont le reste modulo 10 est permis pour T (j : entier ou tableau de même reste modulo 10)"""
    lo, hi = 1 + np.maximum(0, -j), L - np.maximum(0, j)
    return sum((hi - r) // 10 - (lo - 1 - r) // 10 for r in permis(T))


def modele(P1, P2, Ls, l, aligne=True):
    """covariance prévue du compte du motif P1 et du compte du motif P2 dans une fenêtre de largeur L, pour chaque L de Ls ; l = ln x.
    Les fenêtres commencent à un multiple de 10 et L est un multiple de 10. Pour chaque nombre premier p autre que 2 et 5, les fenêtres
    successives tombent sur tous les restes modulo p : la moyenne (1 - nu_p / p) est la bonne. Pour 2 et 5 l'alignement est toujours le même :
    on compte donc exactement les positions permises (à L = 1000, la différence est de l'ordre du millième, et elle se voit).
    Avec aligne=False, on fait comme si les fenêtres tombaient n'importe où : la moyenne pour tous les nombres premiers.
    Renvoie {L: (covariance, part des termes partagés)}."""
    Lmax = max(Ls); k1, k2 = len(P1), len(P2); k = k1 + k2
    assert all(L % 10 == 0 for L in Ls)
    js = np.arange(-Lmax + 1, Lmax)
    hors = lambda n: ((1 - 1 / 2) * (1 - 1 / 5)) ** -n if aligne else 1.0          # les facteurs de 2 et de 5 une fois la position permise
    val = np.full(js.size, QUEUE[k] * hors(k))                  # série singulière de T_j (alignée : sans la part « combien de positions » de 2 et de 5)
    for p in P_PETITS:
        if aligne and p in (2, 5):
            continue
        table = np.array([facteur(p, len({a % p for a in P1} | {(b + r) % p for b in P2}), k) for r in range(p)])
        val *= table[js % p]
    coinc = {}                                # décalage j -> nombre de coïncidences entre P1 et P2 + j
    for a in P1:
        for b in P2:
            coinc[a - b] = coinc.get(a - b, 0) + 1
    dmax = max(abs(d) for d in coinc)
    for p in P_TOUS[(P_TOUS > PETIT) & (P_TOUS < Lmax + dmax)]:
        p = int(p)
        for d, c in coinc.items():            # les j congrus à d modulo p : c restes de moins
            val[(d + Lmax - 1) % p::p] *= (1 - (k - c) / p) / (1 - k / p)
    S1, S2 = serie(P1), serie(P2); base = S1 * S2 / l ** k

    def reste(T):                             # la série singulière de T sans 2 ni 5, fois leurs facteurs une fois la position permise
        T = sorted(set(T)); v = QUEUE[len(T)] * hors(len(T))
        for p in P_PETITS:
            if not (aligne and p in (2, 5)):
                v *= facteur(p, len({t % p for t in T}), len(T))
        return v
    res = {}
    for L in Ls:
        c = slice(Lmax - L, Lmax + L - 1)       # les j de -(L - 1) à L - 1
        jc = js[c]; nb = (L - np.abs(jc)).astype(np.float64)
        for jm in range(10 if aligne else 0):   # le nombre exact de positions permises, selon le reste de j modulo 10
            m = (jc % 10) == jm
            nb[m] = places(L, jc[m], set(P1) | {b + jm for b in P2})
        terme = nb * val[c] - (L - np.abs(jc)) * (S1 * S2)
        for d in coinc:                         # les décalages où les deux motifs partagent vraiment un nombre : traités à part
            if abs(d) < L:
                terme[d + L - 1] = 0.0
        disjoint = float(np.sum(terme)) / l ** k
        partage = 0.0
        for d in coinc:
            if abs(d) < L:
                T = set(P1) | {b + d for b in P2}
                partage += (places(L, d, T) if aligne else L - abs(d)) * reste(T) / l ** len(T) - (L - abs(d)) * base
        res[L] = (disjoint + partage, partage)
    return res


G1, G2 = 0.21132486540518711775, 0.78867513459481288225


def attendu(a, b, k, n=4):
    """intégrale de dt / ln^k t de a à b (tableaux), par les deux points de Gauss sur n tronçons"""
    h = (b - a) / n; s = np.zeros_like(a, dtype=np.float64)
    for j in range(n):
        x0 = a + j * h
        s += np.log(x0 + G1 * h) ** -k + np.log(x0 + G2 * h) ** -k
    return 0.5 * h * s


def mesure(nom, X, R, w, Ls):
    """lit les comptes par fenêtre de largeur w, les regroupe en fenêtres de largeur L, retire le compte attendu, et rend moyennes et covariances"""
    brut = np.fromfile(nom, dtype=np.uint16).reshape(-1, 7); assert brut.shape[0] * w == R
    cles = list(MOTIFS); S = {a: serie(MOTIFS[a]) for a in cles}; res = {}
    for L in Ls:
        m = L // w; assert m * w == L
        n = brut.shape[0] // m
        N = brut[:n * m].reshape(n, m, 7).sum(axis=1, dtype=np.int64).astype(np.float64)
        a = X + L * np.arange(n, dtype=np.float64); b = a + L
        r = np.empty_like(N)
        for i, c in enumerate(cles):
            r[:, i] = N[:, i] - S[c] * attendu(a, b, len(MOTIFS[c]))
        res[L] = {"n": n, "moyenne": {c: float(N[:, i].mean()) for i, c in enumerate(cles)}, "residu_moyen": {c: float(r[:, i].mean()) for i, c in enumerate(cles)},
                  "cov": np.cov(r, rowvar=False), "total": {c: int(N[:, i].sum()) for i, c in enumerate(cles)}}
    return res


def dit(*a):
    print(*a)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "modele":
        dit("séries singulières :", {h: round(serie(MOTIFS[h]), 6) for h in ECARTS})
        dit("triplets (0,2,6) :", serie((0, 2, 6)), " quadruplets (0,2,6,8) :", serie((0, 2, 6, 8)))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "controle":
        nom, X, w = sys.argv[2], int(float(sys.argv[3])), int(float(sys.argv[4])); nf = 2000; R = nf * w
        c = np.fromfile(nom, dtype=np.uint16, count=7 * nf).reshape(-1, 7).astype(np.int64)
        lo = X - 12; crible = np.ones(R + 13, dtype=bool)        # crible[i] : lo + i est-il premier ?
        for p in premiers(int((X + R) ** 0.5) + 2):
            crible[(-lo) % int(p)::int(p)] = False
        i = np.arange(13, R + 13); bon = True                    # q = X + 1 ... X + R
        for g in range(7):
            ref = (crible[i] & crible[i - 2 * g] if g else crible[i]).reshape(-1, w).sum(axis=1)
            bon = bon and bool((ref == c[:, g]).all())
        dit(f"contrôle de {nom} : les {nf} premières fenêtres après {X:.0e}, recomptées par un crible simple : " + ("les sept comptes sont identiques partout" if bon else "DIFFÉRENCES"))
        sys.exit(0 if bon else 1)
    args = [a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".json")]
    jeux = [(args[i], int(float(args[i + 1])), int(float(args[i + 2])), int(float(args[i + 3]))) for i in range(0, len(args), 4)]
    X = jeux[0][1]; cles = list(MOTIFS)
    plan = {}                                  # largeur L -> (fichier, X, R, w) : chaque L est mesurée sur le jeu qui a le plus de fenêtres
    for nom, X_, R_, w in jeux:
        assert X_ == X
        for e in range(3, 8):
            L = 10 ** e
            if L >= w and L % w == 0 and R_ // L >= 5000 and (L not in plan or R_ > plan[L][2]):
                plan[L] = (nom, X_, R_, w)
    Ls = sorted(plan)
    ln_x = {L: math.log(plan[L][1] + plan[L][2] / 2) for L in Ls}          # ln x au milieu de l'intervalle criblé pour cette largeur
    dit(f"LES COMPTES DE PAIRES BOUGENT-ILS ENSEMBLE ?   fenêtres près de x = {X:.0e} (ln x = {ln_x[Ls[-1]]:.3f})")
    dit("")
    dit("1. LE MODÈLE (Hardy et Littlewood pour 2, 3 et 4 nombres premiers)")
    Sg = {a: serie(MOTIFS[a]) for a in cles}
    dit("   séries singulières : " + ", ".join(f"S({h}) = {Sg[h]:.6f}" for h in ECARTS))
    dit(f"   pour mémoire : triplets {{0, 2, 6}} : {serie((0, 2, 6)):.6f} ; quadruplets {{0, 2, 6, 8}} : {serie((0, 2, 6, 8)):.6f} ; {{0, 4, 10}} : {serie((0, 4, 10)):.6f} ; {{0, 6, 12}} : {serie((0, 6, 12)):.6f}")
    M = {}
    for l in sorted(set(ln_x.values())):
        Ll = [L for L in Ls if ln_x[L] == l]
        for i, a in enumerate(cles):
            for b in cles[i:]:
                M.setdefault((a, b), {}).update(modele(MOTIFS[a], MOTIFS[b], Ll, l))
    moy = {a: {L: L * Sg[a] / ln_x[L] ** len(MOTIFS[a]) for L in Ls} for a in cles}
    B = {"X": X, "ln_x": {str(L): ln_x[L] for L in Ls}, "largeurs": Ls, "series": {str(h): Sg[h] for h in ECARTS}, "par_largeur": {}, "jeux": []}
    dit("")
    dit("2. LA MESURE (liens_fenetres.c) ET LA COMPARAISON")
    mes = {}
    for nom, X_, R_, w in jeux:
        Lj = [L for L in Ls if plan[L][0] == nom]
        if Lj:
            mes.update(mesure(nom, X_, R_, w, Lj))
            t = mes[Lj[0]]["total"]
            dit(f"   {nom} : ]{X_:.0e}, {X_:.0e} + {R_:.0e}], fenêtres de {w} ; {t[0]} nombres premiers ; paires : " + ", ".join(f"écart {h} : {t[h]}" for h in ECARTS))
            B["jeux"].append({"fichier": nom, "X": X_, "R": R_, "w": w, "totaux": {str(c): t[c] for c in cles}})
    nom_m = {0: "premiers"}; nom_m.update({h: f"écart {h}" for h in ECARTS})
    for L in Ls:
        r = mes[L]; n = r["n"]; C = r["cov"]
        dit("")
        dit(f"   fenêtres de largeur L = {L} ({n} fenêtres)")
        dit("      compte             moyenne    prévue     variance/moyenne : mesurée   prévue   (écart en erreurs types)")
        bl = {"n": n, "variance": {}, "correlation": {}}
        for i, a in enumerate(cles):
            vm, vp = C[i, i] / moy[a][L], M[(a, a)][L][0] / moy[a][L]; et = vm * math.sqrt(2 / (n - 1))
            dit(f"      {nom_m[a]:<10} {r['moyenne'][a]:14.3f} {moy[a][L]:10.3f}       {vm:20.4f} {vp:8.4f}   ({(vm - vp) / et:+.1f})")
            bl["variance"][str(a)] = {"moyenne": r["moyenne"][a], "moyenne_prevue": moy[a][L], "mesuree": vm, "prevue": vp, "erreur_type": et}
        dit("      corrélation entre les comptes de deux écarts :   mesurée   prévue   dont paires qui partagent un nombre premier   (écart en erreurs types)")
        chi = 0.0
        for i, a in enumerate(cles):
            for j in range(i + 1, len(cles)):
                b = cles[j]
                rm = C[i, j] / math.sqrt(C[i, i] * C[j, j]); den = math.sqrt(M[(a, a)][L][0] * M[(b, b)][L][0])
                rp, rpart = M[(a, b)][L][0] / den, M[(a, b)][L][1] / den; et = (1 - rm * rm) / math.sqrt(n - 1)
                if a:
                    chi += ((rm - rp) / et) ** 2
                dit(f"      {nom_m[a]:>9} et {nom_m[b]:<9} {rm:+26.4f} {rp:+8.4f} {rpart:+10.4f}   ({(rm - rp) / et:+.1f})")
                bl["correlation"][f"{a}-{b}"] = {"mesuree": rm, "prevue": rp, "partage": rpart, "erreur_type": et}
        dit(f"      sur les 15 couples d'écarts : somme des carrés des écarts, en erreurs types : {chi:.1f} (on attend 15 environ si le modèle est juste)")
        bl["chi2_15"] = chi
        B["par_largeur"][str(L)] = bl
    tous = []
    for L in Ls:
        bl = B["par_largeur"][str(L)]
        tous += [((c["mesuree"] - c["prevue"]) / c["erreur_type"], L, "corrélation " + cle) for cle, c in bl["correlation"].items()]
        tous += [((v["mesuree"] - v["prevue"]) / v["erreur_type"], L, "variance " + cle) for cle, v in bl["variance"].items()]
    pire = max(tous, key=lambda t: abs(t[0]))
    dit("")
    dit("3. BILAN")
    dit(f"   {len(tous)} comparaisons (7 variances et 21 corrélations par largeur) ; le plus grand écart : {pire[0]:+.1f} erreurs types ({pire[2]}, L = {pire[1]}) ;")
    dit(f"   somme des carrés des écarts : {sum(t[0] ** 2 for t in tous):.1f} (les comparaisons ne sont pas indépendantes : on attend un nombre de l'ordre de {len(tous)})")
    B["bilan"] = {"comparaisons": len(tous), "pire": pire[0], "pire_ou": [pire[1], pire[2]], "somme_carres": sum(t[0] ** 2 for t in tous)}
    L0 = Ls[0]; r = mes[L0]; C = r["cov"]; sans = []
    N0 = {}
    for i, a in enumerate(cles):
        for b in cles[i:]:
            N0[(a, b)] = modele(MOTIFS[a], MOTIFS[b], [L0], ln_x[L0], aligne=False)[L0][0]
    for i, a in enumerate(cles):
        for j in range(i + 1, len(cles)):
            b = cles[j]; c = B["par_largeur"][str(L0)]["correlation"][f"{a}-{b}"]
            sans.append(((c["mesuree"] - N0[(a, b)] / math.sqrt(N0[(a, a)] * N0[(b, b)])) / c["erreur_type"], f"{a}-{b}"))
    ps = max(sans, key=lambda t: abs(t[0]))
    dit(f"   un détail qui compte : les fenêtres commencent toujours à un multiple de 10. Si le modèle l'ignore (moyenne sur toutes les positions, pour 2 et 5 comme pour")
    dit(f"   les autres nombres premiers), le plus grand écart des corrélations à L = {L0} monte à {ps[0]:+.1f} erreurs types (couple {ps[1]}, où 0 désigne les nombres premiers)")
    B["sans_alignement"] = {"L": L0, "pire": ps[0], "couple": ps[1]}
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
