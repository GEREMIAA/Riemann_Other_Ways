# pont.py : le pont entre les lemmes et la carte (section « Le pont » du README ; figure pont_bruit_blanc.png)
#
# Le reste R_Q(n) = Λ(n) − S(h) · L_Q(n) est ce que les conducteurs q ≤ Q ne disent pas de n ; le coin de la carte des paires est
# la somme de R_Q(n) R_Q(n + h). Cinq modes pour les paires, trois pour les triplets :
#   identite  le lemme 4, vérifié nombre par nombre : R_Q(n) = Λ(n) − Λ*(n') + Σ_{d | n'} μ(d) κ_d(Q / d), où n' est le produit des
#             facteurs premiers impairs de n qui ne divisent pas h, κ_d(y) = ln y + γ'' + c_d − S Π_{p | d} (1 + β_p) G_d(y),
#             G_d(y) = Σ_{e ≤ y, (e, d) = 1} β(e), c_d = Σ_{p | d} ln p / (p − 1). Pour d > Q (y < 1), G_d = 0 : le terme vaut
#             −μ(d) (ln(d / Q) − γ'' − c_d). Pour y → ∞, κ_d(y) → 0 (c'est le lemme 2, étendu aux diviseurs). Le reste est donc une
#             somme de Möbius sur les grands diviseurs : sur un nombre sans petit facteur, −μ(n) (ln(n / Q) − γ'' − c_n).
#   temoin    contrôle de la méthode : de vrais tirages au sort (des « paires » tirées avec la probabilité 1/ln² x), passés par la
#             même chaîne, doivent avoir la puissance prédite par la somme de leurs carrés.
#   brut      contrôle de pont_paires.c par un calcul direct (la somme sur les conducteurs, écrite autrement), sur un petit exemple.
#   croise    le coin relevé par pont_paires.c contre le coin relu sur la carte de carte_paires.c (deux programmes, un nombre).
#   mesure    l'hypothèse du bruit blanc : si les termes d'une somme se comportent comme des tirages indépendants, la puissance
#             de sa musique dans la bande est fixée par la somme de leurs carrés, et le produit scalaire de deux musiques par
#             la somme des produits terme à terme. On passe donc par la chaîne de mesure (termes lisses retirés, fenêtre de Hann,
#             bande de fréquences) une marche unité placée en chaque point de la grille : sa puissance est le poids de ce point.
#             On compare alors, fenêtre par fenêtre et seuil par seuil : la puissance mesurée du coin à celle que prédit la somme
#             de ses carrés (C2) ; sa contribution à la musique à celle que prédit sa valeur sur les paires de nombres premiers
#             elles-mêmes (CJ) ; et la puissance de la musique E à celle d'un tirage au sort de même densité (V2).
#   brut3, croise3, triplets   les mêmes contrôles et la même mesure pour le coin du cube des triplets (pont_triplets.c) : le produit
#             des trois restes, pris sur tous les n impairs (comme dans le cube) ou seulement sur les n admissibles, ceux où
#             aucun petit nombre premier écarté des poids d'un membre ne divise ce membre. Les lois sont en racine cubique.
#
# Marche à suivre (durées sur deux cœurs) :
#   gcc -O3 -march=native -fopenmp pont_paires.c -o pont_paires -lm
#   ./pont_paires 4999872511 grille_1e+10.bin seuils_carte.txt pont_1e+10.bin   (première moitié : 56 minutes ; la grille est celle de carte.py)
#   ./pont_paires 1e10 grille_1e+10.bin seuils_carte.txt pont_1e+10.bin suite      (seconde moitié : 53 minutes ; jusqu'à 5·10⁸ seulement, 5 minutes en tout)
#   python3 pont.py identite 200000
#   python3 pont.py temoin
#   ./pont_paires 1e5 grille_1e+05.bin seuils_essai_carte.txt essai_pont_1e+05.bin ; python3 pont.py brut essai_pont_1e+05.bin      (contrôle du crible)
#   python3 pont.py croise pont_1e+10.bin carte_1e+10.bin
#   python3 pont.py mesure pont_1e+10.bin carte_1e+10.json                        (écrit pont_1e+10.json)
# Pour les triplets (les fichiers du cube sont ceux de la section « Le cube des triplets ») :
#   gcc -O3 -march=native -fopenmp pont_triplets.c -o pont_triplets -lm
#   ./pont_triplets 5e8 grille_5e+08.bin seuils_cube.txt motifs_cube.txt pont3_5e+08.bin depuis=1048576      (4 minutes et demie)
#   ./pont_triplets 3e4 grille_3e+04.bin seuils_essai_cube.txt motifs_cube.txt essai_pont3_3e+04.bin ; python3 pont.py brut3 essai_pont3_3e+04.bin motifs_cube.txt
#   python3 pont.py croise3 pont3_5e+08.bin cube_5e+08.bin motifs_cube.txt
#   python3 pont.py triplets pont3_5e+08.bin cube_5e+08.json                      (écrit pont3_5e+08.json)
# Sorties : pont.txt.
import sys, os, json, math, time
import numpy as np
from musique_des_jumeaux import S, BANDE
from musique_plus_loin import Bande
from jusquou import lisse, blocs, fenetres, NB
from lemmes import gamma_paire, premiers, impairs
from carte import droite, SOUS_BANDES

def lire(nom, grille=None):
    meta = {l.split()[0]: l.split()[1:] for l in open(nom + ".txt")}
    G = int(meta["points"][0]); seuils = [int(v) for v in meta["seuils"]]; HS = [int(v) for v in meta["ecarts"]]; K = len(seuils)
    assert int(meta["nombres_par_point"][0]) == len(HS) * (4 * K + 2); p0 = int(meta["premier_point"][0])
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, len(HS), 4 * K + 2)); U = math.log(1e3) + 0.0005 * (p0 + np.arange(G))
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[p0:p0 + G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, seuils=seuils, HS=HS, U=U, X=X, N=int(meta["N"][0]), secondes=float(meta["secondes"][0]))

def densite(h):
    """part des entiers qui sont impairs et premiers à h : les n sur lesquels portent les sommes"""
    return 0.5 * math.prod(1 - 1 / p for p in impairs(h))

# ------------------------------------------------------------------------------------------------ le lemme 4, nombre par nombre
def identite(N, ecarts=(2, 6, 30), rapports=(1, 2, 4, 16, 64), bavard=True):
    P = [int(p) for p in premiers(N + 70)]; ppf = np.zeros(N + 71, np.int64)
    for p in P[::-1]: ppf[p::p] = p                                               # plus petit facteur premier
    def fact(n):
        f = []
        while n > 1:
            p = int(ppf[n]); f.append(p)
            while n % p == 0: n //= p
        return f
    res = []
    for h in ecarts:
        Sh = S(h); g2 = gamma_paire(h); beta = lambda p: 0.0 if h % p == 0 else 1.0 / (p - 2)
        # β(e) pour e impair sans facteur carré premier à h, et ses facteurs
        be = np.zeros(N + 1); fe = {}
        for e in range(1, N + 1, 2):
            f = fact(e)
            if math.prod(f) == e and all(h % p for p in f): be[e] = math.prod(1.0 / (p - 2) for p in f); fe[e] = f
        def Gd(d_f, y):
            """G_d(y) = Σ_{e ≤ y, (e, d) = 1} β(e) : somme directe"""
            if y < 1: return 0.0
            s = 0.0
            for e in range(1, int(y) + 1, 2):
                if be[e] and all(p not in d_f for p in fe[e]): s += be[e]
            return s
        for r in rapports:
            Q = N // r; pire = 0.0; n_test = 0; pire_rugueux = 0.0; n_rug = 0; n_comp = 0; pmin = 30 * r + 30
            # L_Q(n) par la somme directe sur les conducteurs (indépendante de la formule) ; on teste les n du dernier dixième
            ns = np.arange(N - N // 10 + 1 - (N - N // 10) % 2, N + 1, 2); ns = ns[np.gcd(ns, h) == 1]; L = np.zeros(len(ns))
            for q in range(1, Q + 1, 2):
                if be[q]:
                    v = np.ones(len(ns))
                    for p in fe[q]: v *= np.where(ns % p == 0, -1.0, 1.0 / (p - 2))
                    L += v
            cache = {}
            for i, n in enumerate(ns.tolist()):
                f = fact(n); lam = math.log(f[0]) if len(f) == 1 and f[0] ** round(math.log(n) / math.log(f[0])) == n else 0.0
                fp = [p for p in f if h % p]; npr = math.prod(fp)
                etoile = (math.log(Q) + g2) if npr == 1 else (math.log(fp[0]) * (fp[0] - 2) / (fp[0] - 1) if len(fp) == 1 else 0.0)
                tot = lam - etoile; mobius = 0.0
                for msk in range(1 << len(fp)):
                    df = tuple(p for j, p in enumerate(fp) if msk >> j & 1); d = math.prod(df); mu = -1.0 if len(df) % 2 else 1.0; y = Q / d
                    cd = sum(math.log(p) / (p - 1) for p in df)
                    if y < 1: k = math.log(y) + g2 + cd; mobius += mu * k
                    else:
                        cle = (tuple(p for p in df if p <= y), int(y))
                        if cle not in cache: cache[cle] = Gd(cle[0], y)
                        k = math.log(y) + g2 + cd - Sh * math.prod(1 + beta(p) for p in df) * cache[cle]
                    tot += mu * k
                vrai = lam - Sh * L[i]; pire = max(pire, abs(vrai - tot)); n_test += 1
                if len(fp) == len(f) and math.prod(f) == n and min(f) > pmin and n > Q:      # sans petit facteur : le terme de Möbius seul
                    pire_rugueux = max(pire_rugueux, abs(vrai - (lam - etoile) - mobius)); n_rug += 1; n_comp += len(f) > 1
            res.append(dict(h=h, Q=Q, rapport=r, nombres=n_test, pire=pire, rugueux=n_rug, composes=n_comp, pire_rugueux=pire_rugueux, pmin=pmin))
            if bavard: print(f"  h = {h:>2}, Q = N/{r:<3} = {Q:>7} : {n_test} nombres de {int(ns[0])} à {int(ns[-1])}, plus grand écart entre les deux membres {pire:.1e}"
                             + (f" ; sur les {n_rug} sans facteur premier ≤ {pmin} (dont {n_comp} composés), le terme de Möbius seul : écart ≤ {pire_rugueux:.3f}" if n_rug else ""))
    assert max(r["pire"] for r in res) < 1e-8
    return res

def noyau_kappa(h, d_f=(), ymax=3e5, bavard=True):
    """κ_d(y) = ln y + γ'' + c_d − S Π (1 + β_p) G_d(y) : son plus grand module au-delà de y, pour quelques y"""
    Sh = S(h); g2 = gamma_paire(h); M = int(ymax); be = np.ones(M + 1); be[::2] = 0.0
    for p in premiers(M)[1:]:
        p = int(p); be[p::p] *= 0.0 if (h % p == 0 or p in d_f) else 1.0 / (p - 2); be[p * p::p * p] = 0.0
    G = np.cumsum(be); y = np.arange(1, M + 1); cd = sum(math.log(p) / (p - 1) for p in d_f); f = Sh * math.prod(1 + 1 / (p - 2) for p in d_f)
    haut = np.log(y + 1.0) + g2 + cd - f * G[1:]; bas = np.log(y) + g2 + cd - f * G[1:]         # juste avant le saut suivant, juste après
    k = np.maximum(np.abs(haut), np.abs(bas)); out = {}
    for y0 in (1, 3, 10, 30, 100, 1000, 10000, 100000):
        if y0 < M: out[y0] = float(k[y0 - 1:].max())
    if bavard: print(f"  h = {h:>2}, d = {math.prod(d_f) if d_f else 1:>4} : plus grand |κ_d(y)| pour y ≥ " + ", ".join(f"{a} : {b:.4f}" for a, b in out.items()))
    return out

# ------------------------------------------------------------------------------------------------ contrôle du crible par force brute
def brut(D, ecarts=(0, 2, 4, 14, 29)):
    N = D["N"]; K = D["K"]; seuils = D["seuils"]; G = D["G"]; X = D["X"]; M = N + 70; n = np.arange(1, M + 1, 2); pr = [int(p) for p in premiers(M)]; lam = np.zeros(M + 1); pire = 0.0
    for p in pr:
        q = p
        while q <= M: lam[q] = math.log(p); q *= p
    lam = lam[n]
    for ih in ecarts:
        h = D["HS"][ih]; Sh = S(h); Lc = np.zeros((K, len(n))); k = 0
        for q in range(1, seuils[-1] + 1, 2):
            f = []; t = q; libre = True
            for p in pr[1:]:
                if p * p > t: break
                if t % p == 0:
                    t //= p; f.append(p)
                    if t % p == 0: libre = False; break
            if not libre: continue
            if t > 1: f.append(t)
            if any(h % p == 0 for p in f): continue
            v = np.ones(len(n))
            for p in f: v *= np.where(n % p == 0, -1.0, 1.0 / (p - 2))
            while seuils[k] < q: k += 1
            Lc[k] += v
        Lc = np.cumsum(Lc, axis=0); bon = np.gcd(n, h) == 1; d = h // 2
        for ig in (G // 3, G - 1):
            idx = np.flatnonzero((n <= X[ig]) & bon); ll = lam[idx] * lam[idx + d]; A = np.array(D["A"][ig, ih, :])
            for k in range(K):
                ra = lam[idx] - Sh * Lc[k, idx]; rb = lam[idx + d] - Sh * Lc[k, idx + d]; v = ra * rb; ref = [v.sum(), (v * v).sum(), (ra * ra).sum(), (v * ll).sum()]
                for j in range(4): pire = max(pire, abs(A[j * K + k] - ref[j]) / max(1.0, abs(ref[j])))
            pire = max(pire, abs(A[4 * K] - ll.sum()) / ll.sum(), abs(A[4 * K + 1] - (ll * ll).sum()) / (ll * ll).sum())
    print(f"pont_paires.c contre le calcul direct, jusqu'à {N} ({len(ecarts)} écarts, {K} seuils jusqu'à {seuils[-1]}, deux points de la grille, les six familles de sommes) : plus grand écart relatif {pire:.1e}")
    assert pire < 1e-9
    return pire

# ------------------------------------------------------------------------------------------------ deux programmes, un nombre
def croise(Dp, nom_carte):
    import carte
    Dc = carte.lire(nom_carte); K = Dp["K"]; assert Dc["seuils"] == Dp["seuils"] and Dc["HS"] == Dp["HS"]
    idx = np.searchsorted(Dc["X"], Dp["X"]); assert np.array_equal(Dc["X"][idx], Dp["X"])
    pire = 0.0; pts = np.unique(np.concatenate([np.arange(0, Dp["G"], 997), [Dp["G"] - 1]]))
    for ih in range(0, 30, 3):
        A = np.array(Dc["A"][idx[pts], ih, :]); Sh = Dc["Sh"][ih]; nt = K * (K + 1) // 2; iu = np.triu_indices(K)
        V = A[:, nt + K]; Uc = np.cumsum(A[:, nt:nt + K], axis=1); Pc = np.stack([A[:, :nt][:, iu[1] <= j].sum(axis=1) for j in range(K)], axis=1)
        coin = V[:, None] - Sh * Uc + Sh ** 2 * Pc                              # Σ (Λ − S L)(Λ' − S L') = V − S Σ_{l ≤ j} U_l + S² Σ_{k, l ≤ j} P_kl
        mien = np.array(Dp["A"][pts, ih, :K]); ech = np.sqrt(Dp["X"][pts])[:, None]
        pire = max(pire, float(np.max(np.abs(coin - mien) / ech)), float(np.max(np.abs(V - np.array(Dp["A"][pts, ih, 4 * K])) / ech[:, 0])))
    print(f"le coin de pont_paires.c contre celui de la carte ({len(pts)} points, 10 écarts, {K} seuils) : plus grand écart, rapporté à √x, {pire:.1e}")
    assert pire < 1e-6
    return pire

# ------------------------------------------------------------------------------------------------ le bruit blanc
def poids_marches(u, x, B, bl, masques, paquet=1000):
    """puissance, par bloc de fréquences puis par sous-bande, d'une marche unité placée en chaque point de la fenêtre et passée par la chaîne de mesure"""
    n = len(u); P = np.zeros((n, NB)); Ps = np.zeros((n, len(masques))); r = np.sqrt(x)
    for a in range(0, n, paquet):
        b = min(n, a + paquet); Z = (np.arange(n)[None, :] >= np.arange(a, b)[:, None]) / r[None, :]; F = B(lisse(u, Z)) ** 2
        for k in range(NB): P[a:b, k] = F[:, bl == k].sum(axis=1)
        for k, mq in enumerate(masques): Ps[a:b, k] = F[:, mq].sum(axis=1)
    return P, Ps

def temoin(u0=17.0, u1=20.0, tirages=400, graine=1):
    """des tirages au sort, passés par la chaîne de mesure : leur puissance contre la prédiction par la somme des carrés"""
    u = math.log(1e3) + 0.0005 * np.arange(int(round((u0 - math.log(1e3)) / 0.0005)) + 1, int((u1 - math.log(1e3)) / 0.0005) + 1); x = np.floor(np.exp(u)); B = Bande(u, u0, u1); bl = blocs(B)
    fq = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0])[B.garde]; fq = np.concatenate([fq, fq]); masques = [(fq >= g0) & (fq < g1) for g0, g1 in SOUS_BANDES]
    Pm, Ps = poids_marches(u, x, B, bl, masques); dx = np.diff(x, prepend=x[0] - 1.0); p = 1 / u ** 2; w = u ** 2
    v = dx * p * (1 - p) * w ** 2; pred = float(v @ Pm.sum(axis=1)); preds = v @ Ps; rng = np.random.default_rng(graine); tot = []; sb = []
    for _ in range(tirages // 100):
        xi = rng.binomial(dx.astype(np.int64), p, size=(100, len(u))) * w - dx; F = B(lisse(u, np.cumsum(xi, axis=1) / np.sqrt(x))) ** 2
        tot.extend((F.sum(axis=1) / pred).tolist()); sb.extend(np.array([F[:, mq].sum(axis=1) / preds[k] for k, mq in enumerate(masques)]).T.tolist())
    tot = np.array(tot); sb = np.array(sb); n = len(tot)
    print(f"témoin : {n} tirages au sort sur la fenêtre u ∈ [{u0:.0f}, {u1:.0f}] ({len(u)} points) ; chaque entier porte une « paire » avec la probabilité 1/ln² x, de poids ln² x")
    print(f"   puissance mesurée / puissance prédite par la somme des carrés : {tot.mean():.4f} ± {tot.std() / math.sqrt(n):.4f} (un tirage seul s'en écarte de {100 * tot.std():.1f} % en écart-type)")
    print("   par sous-bande : " + " ; ".join(f"γ de {g0} à {g1} : {sb[:, k].mean():.4f} ± {sb[:, k].std() / math.sqrt(n):.4f}" for k, (g0, g1) in enumerate(SOUS_BANDES)))
    assert abs(tot.mean() - 1) < 5 * tot.std() / math.sqrt(n) + 2e-3
    return dict(tirages=n, moyenne=float(tot.mean()), erreur=float(tot.std() / math.sqrt(n)), dispersion=float(tot.std()), sous_bandes=sb.mean(axis=0).tolist())

def blanc_fenetre(D, u0, u1, bavard=True):
    m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; x = D["X"][m]; B = Bande(u, u0, u1); bl = blocs(B); K = D["K"]; nh = len(D["HS"]); um = 0.5 * (u0 + u1)
    fq = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0])[B.garde]; fq = np.concatenate([fq, fq]); masques = [(fq >= g0) & (fq < g1) for g0, g1 in SOUS_BANDES]; ns = len(masques)
    Pm, Ps = poids_marches(u, x, B, bl, masques); Am = np.array(D["A"][m]); r = np.sqrt(x); dx = np.diff(x, prepend=x[0]); ccs = np.zeros((nh, K, ns)); Wcs = np.zeros((nh, K, ns))
    cc = np.zeros((nh, K, NB)); cY = np.zeros((nh, K, NB)); YY = np.zeros((nh, NB)); Wc = np.zeros((nh, K, NB)); WcY = np.zeros((nh, K, NB)); WE = np.zeros((nh, NB)); r2 = np.zeros((nh, K))
    for ih, h in enumerate(D["HS"]):
        A = Am[:, ih, :]; Sh = S(h); d = np.diff(A, axis=0, prepend=A[:1])                      # ce que chaque intervalle de la grille ajoute
        Y = B(lisse(u, ((A[:, 4 * K] - Sh * x) / r)[None, :]))[0]; Cf = B(lisse(u, (A[:, :K] / r[:, None]).T))
        for b in range(NB):
            s = bl == b; YY[ih, b] = Y[s] @ Y[s]; cc[ih, :, b] = np.sum(Cf[:, s] ** 2, axis=1); cY[ih, :, b] = Cf[:, s] @ Y[s]
        Wc[ih] = d[:, K:2 * K].T @ Pm; WcY[ih] = d[:, 3 * K:4 * K].T @ Pm; Wcs[ih] = d[:, K:2 * K].T @ Ps
        for k, mq in enumerate(masques): ccs[ih, :, k] = np.sum(Cf[:, mq] ** 2, axis=1)
        WE[ih] = (d[:, 4 * K + 1] - Sh ** 2 * dx / densite(h)) @ Pm                               # variance d'un tirage : E[e²] − E[e]² par entier possible
        r2[ih] = (A[-1, 2 * K:3 * K] - A[0, 2 * K:3 * K]) / ((x[-1] - x[0]) * densite(h))        # moyenne de R_Q(n)² sur la fenêtre
    th = np.array([math.log(q) / um for q in D["seuils"]])
    def derive(sans=None):
        g = (lambda v: v.sum(axis=-1)) if sans is None else (lambda v: v.sum(axis=-1) - v[..., sans])
        yy = g(YY); we = g(WE); o = dict(E=float(np.mean(yy / we)), c2=np.mean(g(cc) / yy[:, None], axis=0), c2_blanc=np.mean(g(Wc) / yy[:, None], axis=0),
                                         coin=np.mean(g(cY) / yy[:, None], axis=0), coin_blanc=np.mean(g(WcY) / yy[:, None], axis=0), coin_jumeaux=np.mean(g(WcY) / we[:, None], axis=0))
        o["rapport_c2"] = np.mean(g(cc) / g(Wc), axis=0); o["rapport_coin"] = o["coin"] / o["coin_blanc"]
        for nom in ("c2", "c2_blanc", "coin", "coin_blanc", "coin_jumeaux"): p, z, npt = droite(th, o[nom]); o["A_" + nom] = z; o["pente2_" + nom] = p * p
        return o
    moy = derive(); jk = [derive(b) for b in range(NB)]
    err = lambda k: np.sqrt((NB - 1) / NB * np.sum((np.array([j[k] for j in jk]) - np.mean([j[k] for j in jk], axis=0)) ** 2, axis=0))
    g2 = np.array([gamma_paire(h) for h in D["HS"]]); res = dict(u0=u0, u1=u1, x0=float(x[0]), x1=float(x[-1]), seuils=D["seuils"], theta=th.tolist(), gamma_moyen=float(g2.mean()), A_lemme=1 - float(g2.mean()) / um)
    for k in moy: res[k] = moy[k].tolist() if isinstance(moy[k], np.ndarray) else float(moy[k]); res["err_" + k] = err(k).tolist() if isinstance(moy[k], np.ndarray) else float(err(k))
    # un seul membre : la moyenne de R_Q(n)² contre ln(n / Q) − γ'' (droite ajustée sur les seuils où ce nombre dépasse 1)
    Lq = um - np.log(np.array(D["seuils"], float))[None, :] - g2[:, None]; ok = Lq.mean(axis=0) > 1.0
    r2 = r2 * np.array([densite(h) for h in D["HS"]])[:, None]                                  # par entier : Σ R² / x
    pts = [(float(Lq[:, k].mean()), float(r2[:, k].mean())) for k in range(K)]; p1, p0 = np.polyfit(Lq[:, ok].ravel(), r2[:, ok].ravel(), 1)
    res.update(un_membre=pts, un_membre_pente=float(p1), un_membre_ordonnee=float(p0), sous_bandes=[list(sb) for sb in SOUS_BANDES], rapport_sous_bandes=np.mean(ccs / Wcs, axis=0).T.tolist())
    # la lecture du coin sur les paires de nombres premiers : (ln(p / Q) − γ'')² / ln² p, sans rien mesurer (lemme 2)
    res["coin_lemme"] = [float(np.mean([max(0.0, 1 - (math.log(q) + g) / um) ** 2 for g in g2])) for q in D["seuils"]]
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g}")
        print(f"  la musique E a {100 * res['E']:.1f} ± {100 * res['err_E']:.1f} % de la puissance d'un tirage au sort de même densité (les paires tirées indépendamment)")
        print("     q ≤       θ      |c|² mesurée   bruit blanc   rapport          contribution mesurée   lue sur les paires   rapport      (ln(p/Q) − γ'')²/ln² p")
        for j, q in enumerate(D["seuils"]):
            print(f"  {q:>9}  {th[j]:5.3f}    {100 * res['c2'][j]:7.1f} %     {100 * res['c2_blanc'][j]:7.1f} %    {res['rapport_c2'][j]:5.3f} ± {res['err_rapport_c2'][j]:5.3f}       {100 * res['coin'][j]:7.1f} ± {100 * res['err_coin'][j]:4.1f} %        {100 * res['coin_blanc'][j]:7.1f} %       {res['rapport_coin'][j]:5.2f} ± {res['err_rapport_coin'][j]:4.2f}        {100 * res['coin_lemme'][j] / res['E']:7.1f} %")
        print(f"  le bord du haut (zéro de la droite √valeur contre θ, sur les seuils où la valeur est entre 5 et 50 %) :")
        print(f"     puissance du coin : mesurée A = {res['A_c2']:.4f} ± {res['err_A_c2']:.4f} ; bruit blanc A = {res['A_c2_blanc']:.4f} ± {res['err_A_c2_blanc']:.4f} ; pentes au carré {res['pente2_c2']:.2f} et {res['pente2_c2_blanc']:.2f}")
        print(f"     contribution du coin : mesurée A = {res['A_coin']:.4f} ± {res['err_A_coin']:.4f} ; lue sur les paires A = {res['A_coin_blanc']:.4f} ± {res['err_A_coin_blanc']:.4f} ; pentes au carré {res['pente2_coin']:.2f} et {res['pente2_coin_blanc']:.2f}")
        print(f"     lemme 2 : A = 1 − γ''/ln x = {res['A_lemme']:.4f} (γ'' moyen des 30 écarts : {res['gamma_moyen']:.4f}) ; 1 / (part du tirage au sort) = {1 / res['E']:.2f}")
        print(f"  un seul membre : Σ R_Q(n)² / x = {res['un_membre_pente']:.3f} × (ln(x/Q) − γ'') + {res['un_membre_ordonnee']:.3f} (droite ajustée sur les 30 écarts, là où ln(x/Q) − γ'' > 1)")
    return res

# ------------------------------------------------------------------------------------------------ les triplets : le coin du cube
def lire3(nom, grille=None):
    meta = {l.split()[0]: l.split()[1:] for l in open(nom + ".txt")}
    G = int(meta["points"][0]); seuils = [int(v) for v in meta["seuils"]]; K = len(seuils); motifs = [tuple(int(v) for v in m.split(",")) for m in meta["motifs"]]
    assert int(meta["nombres_par_point"][0]) == len(motifs) * (5 * K + 2); p0 = int(meta["premier_point"][0])
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, len(motifs), 5 * K + 2)); U = math.log(1e3) + 0.0005 * (p0 + np.arange(G))
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[p0:p0 + G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, seuils=seuils, motifs=motifs, U=U, X=X, N=int(meta["N"][0]), p0=p0, secondes=float(meta["secondes"][0]))

def facteurs_motifs(nom):
    """les trois facteurs S(H)/S(h) de chaque motif, rangés par membre : (0, a, b) -> [S(H)/S(b − a), S(H)/S(b), S(H)/S(a)]"""
    out = {}
    for l in open(nom):
        v = l.split()
        if len(v) >= 6: out[(int(v[0]), int(v[1]), int(v[2]))] = [float(v[5]), float(v[4]), float(v[3])]
    return out

def brut3(D, nom_motifs, quels=(0, 3, 8, 16)):
    """contrôle de pont_triplets.c : les poids de l'étage 2 par la somme directe sur les conducteurs"""
    N = D["N"]; K = D["K"]; seuils = D["seuils"]; G = D["G"]; X = D["X"]; M = N + 70; n = np.arange(1, M + 1, 2); pr = [int(p) for p in premiers(M)]; lam = np.zeros(M + 1); pire = 0.0; cf = facteurs_motifs(nom_motifs)
    for p in pr:
        q = p
        while q <= M: lam[q] = math.log(p); q *= p
    lam = lam[n]
    for im in quels:
        H = D["motifs"][im]; Lc = []; bon = np.ones(len(n) + 40, bool); d1, d2 = H[1] // 2, H[2] // 2; hors = 0
        for kk in range(3):
            for p in (3, 5, 7, 11, 13, 17, 19, 23, 29):                       # un petit premier écarté qui divise pourtant ce membre : n n'est pas admissible
                r = [h % p for h in H]
                if any(r[kk] == r[j] for j in range(3) if j != kk): bon[:len(n)] &= ((n + H[kk]) % p != 0)
            def beta(p):                                                      # 0 si p est écarté pour ce membre, 1/(p − ν_p) sinon
                r = [h % p for h in H]
                return 0.0 if any(r[kk] == r[j] for j in range(3) if j != kk) else 1.0 / (p - len(set(r)))
            L = np.zeros((K, len(n))); k = 0
            for q in range(1, seuils[-1] + 1, 2):
                f = []; t = q; libre = True
                for p in pr[1:]:
                    if p * p > t: break
                    if t % p == 0:
                        t //= p; f.append(p)
                        if t % p == 0: libre = False; break
                if not libre: continue
                if t > 1: f.append(t)
                b = [beta(p) for p in f]
                if any(x == 0.0 for x in b): continue
                v = np.ones(len(n))
                for p, x in zip(f, b): v *= np.where(n % p == 0, -1.0, x)
                while seuils[k] < q: k += 1
                L[k] += v
            Lc.append(cf[H][kk] * np.cumsum(L, axis=0))
        for ig in (G // 3, G - 1):
            idx = np.flatnonzero(n <= X[ig]); lll = lam[idx] * lam[idx + d1] * lam[idx + d2]; A = np.array(D["A"][ig, im, :])
            for k in range(K):
                v = (lam[idx] - Lc[0][k, idx]) * (lam[idx + d1] - Lc[1][k, idx + d1]) * (lam[idx + d2] - Lc[2][k, idx + d2]); g = bon[idx]; ref = [v.sum(), (v * v).sum(), (v * lll).sum(), v[g].sum(), (v[g] ** 2).sum()]
                for j in range(5): pire = max(pire, abs(A[j * K + k] - ref[j]) / max(1.0, abs(ref[j])))
            pire = max(pire, abs(A[5 * K] - lll.sum()) / lll.sum(), abs(A[5 * K + 1] - (lll * lll).sum()) / (lll * lll).sum())
            hors = max(hors, int(np.count_nonzero(lll[~bon[idx]])))
    print(f"   (hors des n admissibles, le produit Λ Λ Λ n'est non nul que si un membre est une puissance d'un petit nombre premier : au plus {hors} cas par motif jusqu'à {N})")
    print(f"pont_triplets.c contre le calcul direct, jusqu'à {N} ({len(quels)} motifs, {K} seuils jusqu'à {seuils[-1]}, deux points de la grille, les sept familles de sommes) : plus grand écart relatif {pire:.1e}")
    assert pire < 1e-9
    return pire

def croise3(D, nom_cube, nom_motifs):
    """le coin de pont_triplets.c contre le coin relu sur le cube de cube_triplets.c : V − Σ w_i H_i + Σ w_j w_j' G_i − w_0 w_1 w_2 F, cumulés jusqu'au seuil"""
    meta = {l.split()[0]: l.split()[1:] for l in open(nom_cube + ".txt")}; K = D["K"]; Kc = K // 2 + 1; nvp = Kc ** 3 + 3 * K * K + 3 * K + 1; NP = len(D["motifs"])
    assert [int(v) for v in meta["seuils"]] == D["seuils"] and int(meta["premier_point"][0]) == D["p0"] and int(meta["points"][0]) == D["G"] and int(meta["nombres_par_point"][0]) == NP * nvp
    Cb = np.memmap(nom_cube, dtype=np.float64, mode="r", shape=(D["G"], NP, nvp)); cf = facteurs_motifs(nom_motifs); pire = 0.0; pts = np.unique(np.concatenate([np.arange(0, D["G"], 1499), [D["G"] - 1]]))
    for im, H in enumerate(D["motifs"]):
        w = cf[H]; a = np.array(Cb[pts, im, :]); F = a[:, :Kc ** 3].reshape(-1, Kc, Kc, Kc); Gm = a[:, Kc ** 3:Kc ** 3 + 3 * K * K].reshape(-1, 3, K, K); Hm = a[:, Kc ** 3 + 3 * K * K:Kc ** 3 + 3 * K * K + 3 * K].reshape(-1, 3, K); V = a[:, -1]
        mien = np.array(D["A"][pts, im, :]); ech = D["X"][pts] ** 0.5
        for j in range(Kc):
            kf = 0 if j == 0 else 2 * j - 1                                                     # la tranche groupée j s'arrête au seuil fin 2j − 1
            coin = V - sum(w[i] * Hm[:, i, :kf + 1].sum(axis=1) for i in range(3)) + sum(w[(i + 1) % 3] * w[(i + 2) % 3] * Gm[:, i, :kf + 1, :kf + 1].sum(axis=(1, 2)) for i in range(3)) - w[0] * w[1] * w[2] * F[:, :j + 1, :j + 1, :j + 1].sum(axis=(1, 2, 3))
            pire = max(pire, float(np.max(np.abs(coin - mien[:, kf]) / ech)))
        pire = max(pire, float(np.max(np.abs(V - mien[:, 5 * K]) / ech)))
    print(f"le coin de pont_triplets.c contre celui du cube ({len(pts)} points, {NP} motifs, {Kc} seuils) : plus grand écart, rapporté à √x, {pire:.1e}")
    assert pire < 1e-5
    return pire

def droite3(th, y, lo=0.02, hi=0.5):
    """droite des moindres carrés de la racine cubique de y contre θ, sur les niveaux où lo ≤ y ≤ hi : rend (pente, zéro, nombre de points)"""
    s = (y >= lo) & (y <= hi)
    if s.sum() < 3: return float("nan"), float("nan"), int(s.sum())
    p, q = np.polyfit(th[s], np.cbrt(y[s]), 1)
    return float(p), float(-q / p), int(s.sum())

def blanc3_fenetre(D, u0, u1, bavard=True, admissibles=True):
    from lemmes import gamma_triplet
    m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; x = D["X"][m]; B = Bande(u, u0, u1); bl = blocs(B); K = D["K"]; nm = len(D["motifs"]); um = 0.5 * (u0 + u1)
    fq = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0])[B.garde]; fq = np.concatenate([fq, fq]); masques = [(fq >= g0) & (fq < g1) for g0, g1 in SOUS_BANDES]; ns = len(masques)
    Pm, Ps = poids_marches(u, x, B, bl, masques); Am = np.array(D["A"][m]); r = np.sqrt(x); oc, o2 = (3 * K, 4 * K) if admissibles else (0, K)      # colonnes du coin et de ses carrés
    cc = np.zeros((nm, K, NB)); cY = np.zeros((nm, K, NB)); YY = np.zeros((nm, NB)); Wc = np.zeros((nm, K, NB)); WcY = np.zeros((nm, K, NB)); WE = np.zeros((nm, NB)); ccs = np.zeros((nm, K, ns)); Wcs = np.zeros((nm, K, ns))
    for im in range(nm):
        A = Am[:, im, :]; d = np.diff(A, axis=0, prepend=A[:1]); Y = B(lisse(u, (A[:, 5 * K] / r)[None, :]))[0]; Cf = B(lisse(u, (A[:, oc:oc + K] / r[:, None]).T))
        for b in range(NB):
            s = bl == b; YY[im, b] = Y[s] @ Y[s]; cc[im, :, b] = np.sum(Cf[:, s] ** 2, axis=1); cY[im, :, b] = Cf[:, s] @ Y[s]
        Wc[im] = d[:, o2:o2 + K].T @ Pm; WcY[im] = d[:, 2 * K:3 * K].T @ Pm; WE[im] = d[:, 5 * K + 1] @ Pm; Wcs[im] = d[:, o2:o2 + K].T @ Ps
        for k, mq in enumerate(masques): ccs[im, :, k] = np.sum(Cf[:, mq] ** 2, axis=1)
    th = np.array([math.log(q) / um for q in D["seuils"]])
    def derive(sans=None):
        g = (lambda v: v.sum(axis=-1)) if sans is None else (lambda v: v.sum(axis=-1) - v[..., sans])
        yy = g(YY); we = g(WE); o = dict(E=float(np.mean(yy / we)), c2=np.mean(g(cc) / yy[:, None], axis=0), c2_blanc=np.mean(g(Wc) / yy[:, None], axis=0), coin=np.mean(g(cY) / yy[:, None], axis=0), coin_blanc=np.mean(g(WcY) / yy[:, None], axis=0))
        o["rapport_c2"] = np.mean(g(cc) / g(Wc), axis=0); o["rapport_coin"] = o["coin"] / o["coin_blanc"]
        for nom in ("c2", "c2_blanc", "coin", "coin_blanc"): p, z, npt = droite3(th, o[nom]); o["A_" + nom] = z; o["pente3_" + nom] = p ** 3
        return o
    moy = derive(); jk = [derive(b) for b in range(NB)]
    err = lambda k: np.sqrt((NB - 1) / NB * np.sum((np.array([j[k] for j in jk]) - np.mean([j[k] for j in jk], axis=0)) ** 2, axis=0))
    g3 = np.array([[gamma_triplet(H, k) for k in range(3)] for H in D["motifs"]])
    res = dict(u0=u0, u1=u1, x0=float(x[0]), x1=float(x[-1]), seuils=D["seuils"], theta=th.tolist(), gamma_moyen=float(g3.mean()), A_lemme=1 - float(g3.mean()) / um, sous_bandes=[list(sb) for sb in SOUS_BANDES], rapport_sous_bandes=np.mean(ccs / Wcs, axis=0).T.tolist())
    for k in moy: res[k] = moy[k].tolist() if isinstance(moy[k], np.ndarray) else float(moy[k]); res["err_" + k] = err(k).tolist() if isinstance(moy[k], np.ndarray) else float(err(k))
    res["coin_lemme"] = [float(np.mean([np.prod([max(0.0, 1 - (math.log(q) + g) / um) for g in gs]) for gs in g3])) for q in D["seuils"]]      # Π (ln(p/Q) − γ''_i) / ln³ p, sur un triplet de premiers
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g} ; le coin est pris sur " + ("les n admissibles" if admissibles else "tous les n impairs"))
        print(f"  la musique E des triplets a {100 * res['E']:.1f} ± {100 * res['err_E']:.1f} % de la puissance d'un tirage au sort de même densité")
        print("     q ≤       θ      |c|² mesurée   bruit blanc   rapport          contribution mesurée   lue sur les triplets   rapport      lemme 2 : Π(ln(p/Q) − γ'')/ln³ p")
        for j, q in enumerate(D["seuils"]):
            print(f"  {q:>9}  {th[j]:5.3f}    {100 * res['c2'][j]:7.2f} %     {100 * res['c2_blanc'][j]:7.2f} %    {res['rapport_c2'][j]:5.3f} ± {res['err_rapport_c2'][j]:5.3f}       {100 * res['coin'][j]:7.2f} ± {100 * res['err_coin'][j]:4.2f} %        {100 * res['coin_blanc'][j]:7.2f} %        {res['rapport_coin'][j]:5.2f} ± {res['err_rapport_coin'][j]:4.2f}        {100 * res['coin_lemme'][j] / res['E']:7.2f} %")
        print(f"  le bord du haut (zéro de la droite : racine cubique de la valeur contre θ, sur les seuils où la valeur est entre 2 et 50 %) :")
        print(f"     puissance du coin : mesurée A = {res['A_c2']:.4f} ± {res['err_A_c2']:.4f} ; bruit blanc A = {res['A_c2_blanc']:.4f} ± {res['err_A_c2_blanc']:.4f} ; pentes au cube {res['pente3_c2']:.2f} et {res['pente3_c2_blanc']:.2f}")
        print(f"     contribution du coin : mesurée A = {res['A_coin']:.4f} ± {res['err_A_coin']:.4f} ; lue sur les triplets A = {res['A_coin_blanc']:.4f} ± {res['err_A_coin_blanc']:.4f} ; pentes au cube {res['pente3_coin']:.2f} et {res['pente3_coin_blanc']:.2f}")
        print(f"     lemme 2 : A = 1 − γ''/ln x = {res['A_lemme']:.4f} (γ'' moyen des trois membres et des {nm} motifs : {res['gamma_moyen']:.4f}) ; 1 / (part du tirage au sort) = {1 / res['E']:.2f}")
    return res

def triplets(nom, nom_cube_json=None):
    D = lire3(nom); t0 = time.time(); print(f"{nom} : de {D['X'][0]:.3g} à {D['N']:.3g}, {D['G']} points, {D['K']} seuils, {len(D['motifs'])} motifs ; crible : {D['secondes']:.0f} s")
    F = [blanc3_fenetre(D, u0, u1) for u0, u1 in fenetres(D, debut=14.0)]; out = dict(N=D["N"], seuils=D["seuils"], secondes_crible=D["secondes"], motifs=[list(H) for H in D["motifs"]], fenetres=F)
    print("\nle même coin pris sur tous les n impairs (comme le cube de la section précédente) : sa puissance garde un plancher, sans contribution")
    print("   fenêtre      q ≤ :   " + "   ".join(f"{q:>8}" for q in D["seuils"][1::4]))
    for w, (u0, u1) in zip(F, fenetres(D, debut=14.0)):
        t = blanc3_fenetre(D, u0, u1, bavard=False, admissibles=False); w["tous"] = dict(c2=t["c2"], coin=t["coin"], rapport_c2=t["rapport_c2"], err_rapport_c2=t["err_rapport_c2"])
        for quoi, cle, f in (("puissance, tous les n", "c2", 100), ("puissance, n admissibles", None, 100), ("contribution, tous les n", "coin", 100), ("mesuré / bruit blanc, tous les n", "rapport_c2", 1)):
            v = (t[cle] if cle else w["c2"])[1::4]; print(f"   [{u0:.0f}, {u1:.0f}]  {quoi:<34}" + "   ".join(f"{f * x:8.2f}" for x in v))
    if nom_cube_json:
        C = json.load(open(nom_cube_json)); print("\ncomparaison avec la géométrie mesurée sur le cube (section « Le cube des triplets ») :")
        print("   fenêtre       A du cube          A mesuré ici (coin)    A du bruit blanc    part du tirage au sort    déduite du cube : volume / part du volume     1 / densité des cellules")
        for w in F:
            c = next((f for f in C["fenetres"] if abs(f["u0"] - w["u0"]) < 1e-6 and abs(f["u1"] - w["u1"]) < 1e-6), None)
            if c is None: continue
            bd, eb = c["bords"], c["err_bords"]; part = c["volume_region"] / c["strates"][0]; epart = part * c["err_strates"][0] / c["strates"][0]
            w["cube"] = dict(A=bd["A"], err_A=eb["A"], c=bd["c"], err_c=eb["c"], densite=bd["densite"], err_densite=eb["densite"], volume=c["volume_region"], part_volume=c["strates"][0], part_predite=part, err_part_predite=epart)
            print(f"   [{w['u0']:.0f}, {w['u1']:.0f}]      {bd['A']:.3f} ± {eb['A']:.3f}      {w['A_c2']:.4f} ± {w['err_A_c2']:.4f}      {w['A_c2_blanc']:.4f}             {100 * w['E']:5.1f} ± {100 * w['err_E']:.1f} %             {100 * part:5.1f} ± {100 * epart:.1f} %                           {100 / bd['densite']:5.1f} ± {100 * eb['densite'] / bd['densite'] ** 2:.1f} %")
        print("\nau-delà de la zone de silence (seuils Q ≥ x^(c/3), c étant le bord du bas mesuré sur le cube), tant que le coin pèse au moins 0,5 % :")
        print("   fenêtre      seuils        puissance du coin, mesurée / bruit blanc           contribution du coin, mesurée / lue sur les triplets (coin ≥ 2 %)        par sous-bande")
        for w in F:
            if "cube" not in w: continue
            th = np.array(w["theta"]); r = np.array(w["rapport_c2"]); c2 = np.array(w["c2"]); rc = np.array(w["rapport_coin"]); q = np.array(w["seuils"])
            s1 = (th >= w["cube"]["c"] / 3) & (c2 >= 0.005); s2 = (th >= w["cube"]["c"] / 3) & (c2 >= 0.02); ec = np.array(w["err_rapport_coin"]); pds = 1 / ec[s2] ** 2
            w["blanc"] = dict(contrib_ponderee=float(np.sum(pds * rc[s2]) / pds.sum()), plancher_tous=float(np.mean(np.array(w["tous"]["c2"])[s1][-4:])), rapport_tous=float(np.mean(np.array(w["tous"]["rapport_c2"])[s1])), seuil_min=int(q[s1][0]), seuil_max=int(q[s1][-1]), seuils=int(s1.sum()), moyenne=float(r[s1].mean()), mini=float(r[s1].min()), maxi=float(r[s1].max()), contrib_seuils=int(s2.sum()), contrib_moyenne=float(rc[s2].mean()), contrib_mini=float(rc[s2].min()), contrib_maxi=float(rc[s2].max()),
                              rapport_niveau_1=float(r[0]), err_rapport_niveau_1=float(w["err_rapport_c2"][0]), sous_bandes=[float(np.mean(np.array(v)[s1])) for v in w["rapport_sous_bandes"]])
            b = w["blanc"]; print(f"   [{w['u0']:.0f}, {w['u1']:.0f}]   {b['seuil_min']:>6} à {b['seuil_max']:<9} ({b['seuils']:>2})    moyenne {b['moyenne']:.3f}, de {b['mini']:.2f} à {b['maxi']:.2f}                          moyenne {b['contrib_moyenne']:.3f} (pondérée par les incertitudes : {b['contrib_ponderee']:.3f}), de {b['contrib_mini']:.2f} à {b['contrib_maxi']:.2f} ({b['contrib_seuils']} seuils) ; au niveau 1 : {b['rapport_niveau_1']:.2f} ± {b['err_rapport_niveau_1']:.2f}        " + " ".join(f"{v:.3f}" for v in b["sous_bandes"]))
            print(f"                 sur tous les n impairs, aux mêmes seuils : mesuré / bruit blanc {b['rapport_tous']:.3f} ; plancher de la puissance du coin (quatre derniers seuils) : {100 * b['plancher_tous']:.1f} % de la musique")
    sortie = nom.replace(".bin", ".json"); json.dump(out, open(sortie, "w")); print(f"\nécrit {sortie} ({time.time() - t0:.0f} s)")

def mesure(nom, nom_carte=None):
    D = lire(nom); t0 = time.time(); print(f"{nom} : jusqu'à {D['N']:.3g}, {D['G']} points, {D['K']} seuils, 30 écarts ; crible : {D['secondes']:.0f} s")
    F = [blanc_fenetre(D, u0, u1) for u0, u1 in fenetres(D)]
    out = dict(N=D["N"], seuils=D["seuils"], secondes_crible=D["secondes"], fenetres=F)
    if nom_carte:
        C = json.load(open(nom_carte)); print("\ncomparaison avec la géométrie mesurée sur la carte (section « La carte des conducteurs ») :")
        print("   fenêtre       A de la carte      A du bruit blanc     part du tirage au sort    aire de la carte A² − c²/2    prédiction : aire / (1 − part des axes)")
        for w in F:
            c = next((f for f in C["fenetres"] if abs(f["u0"] - w["u0"]) < 1e-6 and abs(f["u1"] - w["u1"]) < 1e-6), None)
            if c is None: continue
            eA, ec = c["err_bords"]["A"], c["err_bords"]["c"]; A, cc = c["bords"]["A"], c["bords"]["c"]; ea = math.hypot(2 * A * eA, cc * ec); f = c["bords"]["axes"]
            w["carte"] = dict(A=A, err_A=eA, c=cc, err_c=ec, aire=c["aire"], err_aire=ea, axes=f, part_predite=c["aire"] / (1 - f), err_part_predite=ea / (1 - f), densite_moyenne=c["densite_moyenne"], densite_uniforme=c["densite_uniforme"])
            print(f"   [{w['u0']:.0f}, {w['u1']:.0f}]      {A:.4f} ± {eA:.4f}     {w['A_c2_blanc']:.4f} ± {w['err_A_c2_blanc']:.4f}        {100 * w['E']:5.1f} ± {100 * w['err_E']:.1f} %              {100 * c['aire']:5.1f} ± {100 * ea:.1f} %              {100 * c['aire'] / (1 - f):5.1f} ± {100 * ea / (1 - f):.1f} %")
        print("\nau-delà de la zone de silence (seuils Q ≥ x^(c/2), c étant le bord du bas mesuré sur la carte), tant que le coin pèse au moins 0,5 % :")
        print("   fenêtre      seuils        puissance du coin, mesurée / bruit blanc           contribution du coin, mesurée / lue sur les paires (coin ≥ 2 %)")
        for w in F:
            if "carte" not in w: continue
            um = 0.5 * (w["u0"] + w["u1"]); th = np.array(w["theta"]); r = np.array(w["rapport_c2"]); c2 = np.array(w["c2"]); rc = np.array(w["rapport_coin"])
            s1 = (th >= w["carte"]["c"] / 2) & (c2 >= 0.005); s2 = (th >= w["carte"]["c"] / 2) & (c2 >= 0.02); q = np.array(w["seuils"])
            w["blanc"] = dict(seuil_min=int(q[s1][0]), seuil_max=int(q[s1][-1]), seuils=int(s1.sum()), moyenne=float(r[s1].mean()), mini=float(r[s1].min()), maxi=float(r[s1].max()), ecart_type=float(np.sqrt(np.mean((r[s1] - 1) ** 2))),
                              contrib_seuils=int(s2.sum()), contrib_moyenne=float(rc[s2].mean()), contrib_mini=float(rc[s2].min()), contrib_maxi=float(rc[s2].max()), rapport_niveau_1=float(r[0]), err_rapport_niveau_1=float(w["err_rapport_c2"][0]))
            w["blanc"]["sous_bandes"] = [float(np.mean(np.array(v)[s1])) for v in w["rapport_sous_bandes"]]; w["blanc"]["sous_bandes_extremes"] = [[float(np.min(np.array(v)[s1])), float(np.max(np.array(v)[s1]))] for v in w["rapport_sous_bandes"]]
            b = w["blanc"]; print(f"   [{w['u0']:.0f}, {w['u1']:.0f}]   {b['seuil_min']:>6} à {b['seuil_max']:<9} ({b['seuils']:>2})    moyenne {b['moyenne']:.3f}, de {b['mini']:.2f} à {b['maxi']:.2f}, écart quadratique à 1 : {100 * b['ecart_type']:.1f} %          moyenne {b['contrib_moyenne']:.3f}, de {b['contrib_mini']:.2f} à {b['contrib_maxi']:.2f} ({b['contrib_seuils']} seuils) ; au niveau 1 : {b['rapport_niveau_1']:.2f} ± {b['err_rapport_niveau_1']:.2f}")
        print("\nle même rapport (puissance du coin, mesurée / bruit blanc), par sous-bande de fréquences, en moyenne sur les mêmes seuils : un bruit blanc doit donner 1 partout")
        print("   fenêtre      " + "".join(f"γ de {g0:>4} à {g1:>4}          " for g0, g1 in SOUS_BANDES))
        for w in F:
            if "blanc" in w: print(f"   [{w['u0']:.0f}, {w['u1']:.0f}]     " + "".join(f"{m:.3f} ({a:.2f} à {b:.2f})       " for m, (a, b) in zip(w["blanc"]["sous_bandes"], w["blanc"]["sous_bandes_extremes"])))
    sortie = nom.replace(".bin", ".json"); json.dump(out, open(sortie, "w")); print(f"\nécrit {sortie} ({time.time() - t0:.0f} s)")

if __name__ == "__main__":
    if sys.argv[1] == "identite":
        N = int(float(sys.argv[2])); print(f"lemme 4 : le reste, nombre par nombre, jusqu'à N = {N} (la somme directe sur les conducteurs contre la somme sur les diviseurs)")
        res = identite(N); print("le noyau κ_d(y) s'éteint quand y grandit (le lemme 2, étendu aux diviseurs ; κ_d pour l'écart h est le κ_1 de l'écart h·d) :")
        kap = [dict(h=h, d=math.prod(df) if df else 1, maxima=noyau_kappa(h, df)) for h, df in ((2, ()), (2, (3,)), (2, (3, 5)), (2, (7, 11)), (6, ()), (6, (5,)), (30, ()), (30, (7,)))]
        json.dump(dict(N=N, tests=res, kappa=kap), open(f"pont_identite_{N:.0e}.json", "w")); print(f"écrit pont_identite_{N:.0e}.json")
    elif sys.argv[1] == "temoin": json.dump(temoin(), open("pont_temoin.json", "w"))
    elif sys.argv[1] == "brut": brut(lire(sys.argv[2]))
    elif sys.argv[1] == "croise": croise(lire(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "mesure": mesure(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif sys.argv[1] == "brut3": brut3(lire3(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == "croise3": croise3(lire3(sys.argv[2]), sys.argv[3], sys.argv[4])
    elif sys.argv[1] == "triplets": triplets(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else: print("modes : identite, temoin, brut, croise, mesure, brut3, croise3, triplets (voir l'en-tête du programme)")
