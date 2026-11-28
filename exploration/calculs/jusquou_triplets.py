# jusquou_triplets.py : jusqu'où la règle des conducteurs vaut-elle pour les triplets ? (section « Jusqu'où, pour les triplets ? »
# du README ; figure jusquou_triplets.png). C'est la suite de jusquou.py, qui fait la même mesure pour les paires.
#
# 1. LA RÈGLE. Pour un motif H = (h_1, h_2, h_3), chaque caractère primitif χ entre dans la musique des triplets avec le
# coefficient S(H) · c_χ(H), où c_χ(H) est la moyenne, sur les classes admissibles a, de Σ_i χ̄(a + h_i). Sommée sur TOUS les
# caractères primitifs d'un conducteur q, elle se réduit à un poids de crible (mode « formule ») : pour le membre i,
#     T_q^(i) = Π_{p | q} τ_p,     τ_p = −1 si p divise un AUTRE membre du motif, α_p = (ν_p − 1)/(p − ν_p) sinon,
# où ν_p est le nombre de classes modulo p occupées par H (les p avec ν_p = 1 n'entrent dans aucun conducteur).
# crible_conducteurs_triplets.c en tire, pour chaque seuil Q, la musique prédite par tous les conducteurs q ≤ Q :
#     P_Q(x) = S(H) · [X_Q(x) − 3x] / √x,     X_Q(x) = Σ_{n ≤ x} Σ_i Λ(n + h_i) · L_Q^(i),     L_Q^(i) = Σ_{q ≤ Q} T_q^(i).
# Quand Q grandit sans fin, S(H) · L_Q^(i) tend vers Λ·Λ des deux autres membres (à un facteur Π (p − ν_p)/(p − 1) près) :
# la règle compte alors chaque triplet trois fois (mode « limite »).
# Mesures (mêmes définitions que dans jusquou.py, en moyenne sur les motifs, sans aucun coefficient ajusté) : part expliquée
# 1 − |E − P|² / |E|², puissance promise |P|² / |E|², meilleur coefficient global, coefficients libres par tranche de
# conducteurs. Incertitudes : jackknife sur 20 blocs de fréquences.
#
# 2. L'ÉTAGE DES PAIRES (mode « etage2 »). Un triplet contient trois paires, d'écarts h_j − h_i. Prédiction, sans coefficient
# ajusté, à partir de la musique E_h des paires et de celle de ζ, f = (ψ − x)/√x :
#     E_H ≈ Σ_{i<j} S(H)/S(h_j − h_i) · E_{h_j − h_i}  −  3 S(H) · f.
# On mesure le meilleur coefficient (1 prédit), la part expliquée, le coefficient qu'on trouverait sans le facteur S(H)/S(h),
# deux coefficients libres (paires et ζ), et trois coefficients libres pour trois groupes de paires rangées selon ce facteur.
#
# 3. LES ÉTAGES AU NIVEAU Q (mode « etages »). À chaque étage, on garde certains membres tels quels (Λ) et l'on remplace les
# autres par leur densité vue jusqu'au niveau Q, sachant que les premiers sont premiers (crible_etages_triplets.c) :
#     T1 = S(H) · X_Q     un membre premier, les deux autres remplacés ensemble (la règle, crible_conducteurs_triplets.c) ;
#     T2 = X2_Q           deux membres premiers, le troisième remplacé : poids S(H)/S(h) · Σ_{q ≤ Q} Π_{p | q} τ_p,
#                         τ_p = −1 si p divise le troisième membre, 1/(p − ν_p) sinon (p exclu s'il ne peut pas le diviser) ;
#     T0 = 2 S(H) · X0_Q  aucun membre premier : τ_p = −1 si p divise l'un des trois membres, ν_p/(p − ν_p) sinon (le 2 : X0
#                         ne porte que sur les n impairs).
# Prédictions, sans coefficient ajusté : la règle, T1 ; les deux étages, T2 − T1 (pour Q = 1, c'est l'étage des paires du
# point 2, compté exactement) ; avec l'étage zéro, T2 − T1 + T0, qui tend vers la musique elle-même quand Q grandit
# (T1 et T2 tendent chacun vers trois fois le compte des triplets, T0 vers une fois).
#
# Marche à suivre (les durées sont celles de deux cœurs) :
#   gcc -O3 -march=native -fopenmp crible_conducteurs_triplets.c -o crible_conducteurs_triplets -lm
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(1e9), 0.0005)).astype(np.int64).tofile('grille_1e+09.bin')"
#   ./crible_conducteurs_triplets 1e9 grille_1e+09.bin seuils_conducteurs.txt motifs_triplets.txt trip_1e+09.bin   (42 minutes ; 365 Mo)
#   python3 jusquou_triplets.py mesure trip_1e+09.bin                                        (écrit jusquou_triplets_1e+09.json)
#   python3 jusquou_triplets.py etage2 sortie_1e+11.bin              (sortie_1e+11.bin : crible_motifs.c, section « Plus loin »)
#   gcc -O3 -march=native -fopenmp crible_etages_triplets.c -o crible_etages_triplets -lm
#   python3 jusquou_triplets.py poids > motifs_poids.txt                                     (les facteurs S(H)/S(h) ; fichier fourni)
#   ./crible_etages_triplets 1e9 grille_1e+09.bin seuils_conducteurs.txt motifs_poids.txt e2_1e+09.bin       (2 minutes ; 400 Mo)
#   ./crible_etages_triplets 3e7 grille_3e+07.bin seuils_conducteurs.txt motifs_poids.txt e0_3e+07.bin 0     (11 minutes ; l'étage zéro)
#   python3 jusquou_triplets.py etages trip_1e+09.bin e2_1e+09.bin e0_3e+07.bin              (écrit jusquou_triplets_etages_1e+09.json)
# Contrôles :
#   python3 jusquou_triplets.py formule                 (la formule, classe par classe, pour les 50 motifs et 14 conducteurs)
#   python3 jusquou_triplets.py limite                  (la limite Q → ∞, sur quelques triplets)
#   ./crible_conducteurs_triplets 1e5 grille_1e+05.bin seuils_essai.txt motifs_triplets.txt essai3_1e+05.bin, puis
#   python3 jusquou_triplets.py brut 1e5 essai3_1e+05.bin seuils_essai.txt grille_1e+05.bin motifs_triplets.txt
#                                                       (le programme C contre la force brute, 50 motifs : 2 minutes)
#   printf "0 2 6\n0 6 12\n0 4 10\n" > trois_motifs.txt ; head -26 seuils_conducteurs.txt > seuils_2p17.txt
#   ./crible_conducteurs_triplets 3e4 grille_3e+04.bin seuils_2p17.txt trois_motifs.txt essai3_3e+04.bin, puis
#   python3 jusquou_triplets.py brut 3e4 essai3_3e+04.bin seuils_2p17.txt grille_3e+04.bin trois_motifs.txt
#                                                       (trois motifs, des conducteurs jusqu'à 131 072, bien plus grands que x : 10 minutes)
#   python3 jusquou_triplets.py croise trip_1e+09.bin sortie_1e+11.bin
#                                                       (contre les caractères de musique_plus_loin.py, conducteurs ≤ 64)
#   python3 jusquou_triplets.py etage2_brut 2.5e7 grille_2.5e+07.bin
#                                                       (l'étage des paires en force brute, avec les deux façons de compter les paires)
#   ./crible_etages_triplets 1e5 grille_1e+05.bin seuils_essai.txt motifs_poids.txt e2_1e+05.bin, puis
#   python3 jusquou_triplets.py brut2 1e5 e2_1e+05.bin seuils_essai.txt grille_1e+05.bin motifs_poids.txt
#                                                       (l'étage 2 contre la force brute, 50 motifs ; de même jusqu'à 3e4 avec
#                                                        seuils_2p17.txt, des conducteurs jusqu'à 131 072 : 4 minutes)
#   ./crible_etages_triplets 1e5 grille_1e+05.bin seuils_essai.txt motifs_poids.txt e0_1e+05.bin 0, puis
#   python3 jusquou_triplets.py brut0 1e5 e0_1e+05.bin seuils_essai.txt grille_1e+05.bin motifs_poids.txt
#                                                       (l'étage 0 contre la force brute, 50 motifs)
# Les grilles doivent être dans le même dossier que les fichiers des cribles. Sorties : jusquou_triplets.txt.
import sys, os, json, math, time
import numpy as np
from caracteres import caracteres, c_chi, facteurs, mobius
from musique_des_jumeaux import BANDE
from musique_des_triplets import serie_singuliere
from musique_plus_loin import Bande
from jusquou import lisse, mesure_fenetre, fenetres, comptes_conducteurs, blocs, produits, derive, NB
import jusquou as paires

def lire_motifs(nom):
    out = []
    for l in open(nom):
        h = tuple(int(v) for v in l.split())
        if len(h) == 3: out.append(h)
    return out

def nu(p, H): return len({h % p for h in H})

def alpha(p, H):
    v = nu(p, H); return 0.0 if v == 1 else (v - 1) / (p - v)

def tau_tables(q, H, caracteres_seuls=False):
    """pour chaque membre i, la table de T_q^(i) selon la classe r du membre modulo q ; None si q a un facteur exclu (ν_p = 1).
    τ_p = −1 si p divise un autre membre, c'est-à-dire si r ≡ h_i − h_j (mod p) ; avec caracteres_seuls, on met 0 quand le membre
    lui-même n'est pas premier à q (là où les caractères s'annulent)."""
    out = []
    for i, hi in enumerate(H):
        t = np.ones(q)
        for p in facteurs(q):
            if nu(p, H) == 1: return None
            tp = np.full(p, alpha(p, H)); tp[[(hi - hj) % p for j, hj in enumerate(H) if j != i]] = -1.0
            if caracteres_seuls: tp[0] = 0.0
            t *= tp[np.arange(q) % p]
        out.append(t)
    return out

def formule(motifs, liste=(3, 5, 7, 11, 13, 15, 21, 33, 35, 39, 55, 77, 91, 105)):
    """Σ_χ c_χ(H) χ(r) (caractères primitifs de conducteur q, coefficient calculé par sa définition) contre Σ_i T_q^(i)(r)"""
    pire = 0.0; cas = 0
    for H in motifs:
        for q in liste:
            T = tau_tables(q, H, True); s = np.zeros(q, complex)
            for c in caracteres(q):
                if not c["primitif"]: continue
                cc = c_chi(c, H)
                if abs(cc) < 1e-14: continue
                s += cc * c["valeurs"] if c["reel"] else cc * c["valeurs"] + np.conj(cc * c["valeurs"])
            v = sum(T) if T is not None else np.zeros(q)
            for r in range(q):
                if math.gcd(r, q) == 1: pire = max(pire, abs(s[r] - v[r])); cas += 1
    print(f"formule des triplets vérifiée sur {len(motifs)} motifs, {len(liste)} conducteurs, toutes les classes ({cas} cas) : écart maximal {pire:.1e}")
    return dict(motifs=len(motifs), conducteurs=len(liste), cas=cas, ecart=pire)

def limite(H=(0, 2, 6), QM=3 * 10 ** 7):
    """S(H) · L_Q^(i) quand Q grandit : la limite est Λ·Λ des deux autres membres, fois Π (p − ν_p)/(p − 1) sur leurs facteurs premiers"""
    S = serie_singuliere(H); ppf = np.zeros(QM + 1, np.int32)
    for i in range(3, int(QM ** 0.5) + 1, 2):
        if ppf[i] == 0: v = ppf[i * i::2 * i]; v[v == 0] = i
    n = np.arange(QM + 1); premier = (ppf == 0) & (n % 2 == 1) & (n >= 3)
    g = np.zeros(QM + 1); g[1::2] = 1.0; reste = n.copy(); reste[::2] = 1                   # g(e) = Π α_p, par un crible multiplicatif
    for p in np.nonzero(premier)[0]:
        if p * p > QM: break
        g[p::2 * p] *= alpha(int(p), H); g[p * p::2 * p * p] = 0.0; reste[p::2 * p] //= p
    gros = (reste > 1) & (g != 0); g[gros] *= 2.0 / (reste[gros] - 3.0)
    def L(Q, D):
        tot = 0.0
        for m in range(1 << len(D)):
            ps = [D[i] for i in range(len(D)) if m >> i & 1]; d = math.prod(ps)
            if d > Q: continue
            y = Q // d; e = np.arange(1, y + 1); bon = np.ones(y, bool)
            for p in ps: bon &= (e % p != 0)
            tot += (-1) ** len(ps) * math.prod(1 + alpha(p, H) for p in ps) * float(np.sum(g[1:y + 1][bon]))
        return tot
    out = []; print(f"motif {H}, S = {S:.4f} ; S · L_Q pour le premier membre m, quand Q grandit :")
    for m in (11, 23, 41, 101, 1481, 31):
        autres = [m + h for h in H[1:]]; D = sorted({p for a in autres for p in facteurs(a)}); lam = []
        for a in autres: f = sorted(set(facteurs(a))); lam.append(math.log(f[0]) if len(f) == 1 else 0.0)
        cible = lam[0] * lam[1] * math.prod((p - nu(p, H)) / (p - 1) for p in D) if all(lam) else 0.0
        v = [S * L(Q, D) for Q in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, QM)]; out.append(dict(m=m, autres=autres, cible=cible, valeurs=v))
        print(f"   m = {m:>5}, autres membres {autres} : limite attendue {cible:7.3f} ; Q = 10⁴, 10⁵, 10⁶, 10⁷, 3·10⁷ : " + "  ".join(f"{x:7.3f}" for x in v))
    return out

def lire(nom, grille=None):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; motifs = [tuple(int(a) for a in v.split(",")) for v in meta["motifs"]]
    K = len(seuils); NP = len(motifs); assert nv == NP * K + 1 + NP
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, nv)); U = math.log(1e3) + 0.0005 * np.arange(G)
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[:G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, NP=NP, seuils=seuils, motifs=motifs, U=U, X=X, N=int(meta["N"][0]), SH=np.array([serie_singuliere(H) for H in motifs]), secondes=int(meta["secondes"][0]), signaux=signaux)

def signaux(D, m):
    """E (motifs, n) et P (motifs, K, n) sur les points du masque m, divisés par √x ; pas de terme négligé (None)"""
    A = np.array(D["A"][m]); K = D["K"]; NP = D["NP"]; x = D["X"][m]; r = np.sqrt(x); SH = D["SH"]
    Xc = A[:, :NP * K].reshape(-1, NP, K); V = A[:, NP * K + 1:]
    E = ((V - SH[None, :] * x[:, None]) / r[:, None]).T
    P = np.transpose(SH[None, :, None] * (Xc - 3 * x[:, None, None]) / r[:, None, None], (1, 2, 0))
    return E, P, None

def brut(N, nom, seuils, grille, motifs):
    """le programme C contre la force brute : tables T_q^(i) classe par classe, tous les motifs, tous les seuils"""
    K = len(seuils); QMAX = seuils[-1]; M = N + 64
    sv = np.ones(M + 1, bool); sv[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    Lam = np.zeros(M + 1)
    for p in np.nonzero(sv)[0]:
        pk = int(p)
        while pk <= M: Lam[pk] = math.log(p); pk *= int(p)
    qs = [q for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X); NP = len(motifs)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == NP * K + 1 + NP
    cumul = lambda v: np.concatenate([[0.0], np.cumsum(v)])[X + 1]
    n = np.arange(N + 1); impair = (n % 2 == 1); pire = dict(X=0.0, V=0.0)
    for ip, H in enumerate(motifs):
        inc = np.zeros((K, N + 1)); inc[0] = sum(Lam[n + h] for h in H) * impair
        for q in qs:
            T = tau_tables(q, H)
            if T is None: continue
            k = next(i for i, s in enumerate(seuils) if q <= s)
            for i, h in enumerate(H): inc[k] += Lam[n + h] * np.tile(T[i], (M + 1) // q + 2)[n + h] * impair
        Xc = np.cumsum(np.array([cumul(inc[k]) for k in range(K)]), axis=0); V = cumul(np.prod([Lam[n + h] for h in H], axis=0) * impair)
        pire["X"] = max(pire["X"], float(np.max(np.abs(Dn[:, ip * K:(ip + 1) * K].T - Xc) / (1 + np.abs(Xc))))); pire["V"] = max(pire["V"], float(np.max(np.abs(Dn[:, NP * K + 1 + ip] - V) / (1 + np.abs(V)))))
    psi = float(np.max(np.abs(Dn[:, NP * K] - cumul(Lam[n]))))
    print(f"programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écarts relatifs maximaux X {pire['X']:.1e}, V {pire['V']:.1e} ; ψ {psi:.1e} (absolu)")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, psi=psi, **pire)

def croise(D, nom_car, u0, u1, qmax=64):
    """La prédiction « sans caractères » contre celle des caractères (classes de ψ modulo q, crible_motifs.c), conducteurs ≤ qmax"""
    import musique_plus_loin as mpl
    C = mpl.lire(nom_car); g = os.path.join(os.path.dirname(os.path.abspath(nom_car)), f"grille_{float(C['N']):.0e}.bin"); C["grille"] = g
    G = D["G"]; assert C["G"] >= G and np.array_equal(np.fromfile(g, dtype=np.int64)[:G].astype(float), D["X"]), "grilles différentes"
    assert qmax in D["seuils"]; k = D["seuils"].index(qmax); ic = [C["motifs"].index(H) for H in D["motifs"]]
    Xg, f, Sh, SH, Eh, EH = mpl.series(C, kmax=G); SH = SH[ic]; EH = EH[ic]; m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; B = Bande(u, u0, u1)
    assert np.allclose(SH, D["SH"]); Pc = (3 * SH)[:, None] * B(f[None, m])
    for q in sorted(C["Q"]):
        if q > qmax or q % 2 == 0 or mobius(q) == 0: continue
        unit = [a for a in range(q) if math.gcd(a, q) == 1]; M = mpl.classes(C, q, G)[:, unit]
        for c in caracteres(q):
            if not c["primitif"]: continue
            cc = np.array([c_chi(c, H) for H in D["motifs"]])
            if np.all(np.abs(cc) < 1e-14): continue
            gq = (M @ c["valeurs"][unit]) / np.sqrt(Xg); Tq = B(np.array([gq.real[m], gq.imag[m]]))
            Pc += (SH * cc.real)[:, None] * Tq[0][None, :] if c["reel"] else 2 * SH[:, None] * (cc.real[:, None] * Tq[0][None, :] - cc.imag[:, None] * Tq[1][None, :])
    E, P, _ = signaux(D, m); Yn = B(lisse(u, E)); Pn = B(lisse(u, P[:, k, :])); Yc = B(EH[:, m])
    dP = float(np.sum((Pn - Pc) ** 2) / np.sum(Pc ** 2)); dE = float(np.sum((Yn - Yc) ** 2) / np.sum(Yc ** 2))
    en = float(np.mean(1 - np.sum((Yn - Pn) ** 2, axis=1) / np.sum(Yn ** 2, axis=1))); ec = float(np.mean(1 - np.sum((Yc - Pc) ** 2, axis=1) / np.sum(Yc ** 2, axis=1)))
    print(f"fenêtre u ∈ [{u0:.2f}, {u1:.2f}], conducteurs ≤ {qmax} : |P(sans caractères) − P(caractères)|² / |P|² = {dP:.2e} ; |E(Λ·Λ·Λ) − E(ln · ln · ln)|² / |E|² = {dE:.2e}")
    print(f"     part expliquée : {100 * en:.3f} % (sans caractères) contre {100 * ec:.3f} % (caractères)")
    return dict(u0=u0, u1=u1, qmax=qmax, ecart_P=dP, ecart_E=dE, part_sans_caracteres=en, part_caracteres=ec)

# ---------------------------------------------------------------- l'étage des paires
def jack(f, sommes):
    """valeur de f sur les sommes complètes, et son incertitude par jackknife sur les NB blocs de fréquences (dernier axe)"""
    v = np.asarray(f({k: a.sum(axis=-1) for k, a in sommes.items()}), float)
    jk = np.array([f({k: a.sum(axis=-1) - a[..., b] for k, a in sommes.items()}) for b in range(NB)], float)
    return v, np.sqrt((NB - 1) / NB * np.sum((jk - jk.mean(axis=0)) ** 2, axis=0))

def stats(Y, P, bl):
    """part expliquée, part promise, meilleur coefficient et ressemblance d'une prédiction P (motifs, n), moyennes sur les motifs"""
    s = dict(YY=np.array([np.sum(Y[:, bl == b] ** 2, axis=1) for b in range(NB)]).T, PY=np.array([np.sum((P * Y)[:, bl == b], axis=1) for b in range(NB)]).T,
             PP=np.array([np.sum(P[:, bl == b] ** 2, axis=1) for b in range(NB)]).T)
    out = {}
    for nom, f in (("part", lambda t: np.mean((2 * t["PY"] - t["PP"]) / t["YY"])), ("promis", lambda t: np.mean(t["PP"] / t["YY"])),
                   ("coef", lambda t: np.mean(t["PY"] / t["PP"])), ("corr2", lambda t: np.mean(t["PY"] ** 2 / (t["PP"] * t["YY"])))):
        v, e = jack(f, s); out[nom] = float(v); out["err_" + nom] = float(e)
    return out

def etage2_fenetre(Y, Ep, F, motifs, SH, HS, bl, bavard, titre):
    """La musique des triplets contre celle de leurs paires. Y (motifs, n) : musique des triplets ; Ep (écarts, n) : celle des
    paires ; F (n) : celle de ζ, (ψ − x)/√x. Prédiction, sans coefficient ajusté :
        P2 = Σ_{i<j} S(H)/S(h_j − h_i) · E_{h_j − h_i}  −  3 S(H) · F."""
    A = np.zeros_like(Y); An = np.zeros_like(Y); Z = np.array([3 * s * F for s in SH])
    for i, H in enumerate(motifs):
        for h in (H[1] - H[0], H[2] - H[0], H[2] - H[1]): A[i] += SH[i] / paires.S(h) * Ep[HS.index(h)]; An[i] += Ep[HS.index(h)]
    res = dict(zeta=stats(Y, Z, bl), etage2=stats(Y, A - Z, bl), naif=stats(Y, An - 3 * F[None, :], bl))
    P2 = A - Z; res["coef_par_motif"] = (np.sum(P2 * Y, axis=1) / np.sum(P2 * P2, axis=1)).tolist(); res["part_par_motif"] = (1 - np.sum((Y - P2) ** 2, axis=1) / np.sum(Y * Y, axis=1)).tolist()
    # deux coefficients libres, les mêmes pour tous les motifs : E = c_paires · A − c_ζ · Z
    s = {k: np.array([np.sum((a * b)[:, bl == bb], axis=1) for bb in range(NB)]).T for k, (a, b) in dict(YY=(Y, Y), AA=(A, A), AZ=(A, Z), ZZ=(Z, Z), AY=(A, Y), ZY=(Z, Y)).items()}
    def libres(t):
        g = lambda k: np.mean(t[k] / t["YY"]); M = np.array([[g("AA"), -g("AZ")], [-g("AZ"), g("ZZ")]]); v = np.array([g("AY"), -g("ZY")]); c = np.linalg.solve(M, v)
        return [c[0], c[1], 2 * c @ v - c @ M @ c]
    v, e = jack(libres, s); res["libres"] = dict(c_paires=float(v[0]), err_c_paires=float(e[0]), c_zeta=float(v[1]), err_c_zeta=float(e[1]), part=float(v[2]), err_part=float(e[2]))
    # le facteur S(H)/S(h) est-il le bon d'un bout à l'autre ? Les 150 paires en trois groupes (petits, moyens, grands facteurs),
    # un coefficient libre par groupe, et un pour ζ
    poids = sorted(SH[i] / paires.S(h) for i, H in enumerate(motifs) for h in (H[1] - H[0], H[2] - H[0], H[2] - H[1])); b1, b2 = poids[len(poids) // 3], poids[2 * len(poids) // 3]
    Ag = np.zeros((3,) + Y.shape)
    for i, H in enumerate(motifs):
        for h in (H[1] - H[0], H[2] - H[0], H[2] - H[1]): w = SH[i] / paires.S(h); Ag[int(w >= b1) + int(w >= b2), i] += w * Ep[HS.index(h)]
    comp = [Ag[0], Ag[1], Ag[2], -Z]; nb = lambda v: np.array([np.sum(v[:, bl == bb], axis=1) for bb in range(NB)]).T
    sg = dict(YY=nb(Y * Y), **{f"G{a}{b}": nb(comp[a] * comp[b]) for a in range(4) for b in range(a, 4)}, **{f"V{a}": nb(comp[a] * Y) for a in range(4)})
    def groupes(t):
        g = lambda k: np.mean(t[k] / t["YY"]); M = np.array([[g(f"G{min(a, b)}{max(a, b)}") for b in range(4)] for a in range(4)]); return np.linalg.solve(M, np.array([g(f"V{a}") for a in range(4)]))
    v, e = jack(groupes, sg); res["groupes"] = dict(bornes=[float(poids[0]), float(b1), float(b2), float(poids[-1])], coef=v.tolist(), err=e.tolist())
    if bavard:
        z, p, n, l = res["zeta"], res["etage2"], res["naif"], res["libres"]
        print(f"{titre} : ζ seul {100 * z['part']:5.1f} ± {100 * z['err_part']:.1f} % ; avec les paires {100 * p['part']:5.1f} ± {100 * p['err_part']:.1f} % (promis {100 * p['promis']:5.1f} %, coefficient {p['coef']:.3f} ± {p['err_coef']:.3f}, ressemblance {100 * p['corr2']:.1f} %)")
        print(f"       sans le facteur S(H)/S(h) : coefficient {n['coef']:.3f} ± {n['err_coef']:.3f} ; deux coefficients libres : paires {l['c_paires']:.3f} ± {l['err_c_paires']:.3f}, ζ {l['c_zeta']:.3f} ± {l['err_c_zeta']:.3f} (part {100 * l['part']:.1f} %)")
        print(f"       motif par motif : coefficient de {min(res['coef_par_motif']):.2f} à {max(res['coef_par_motif']):.2f}, part de {100 * min(res['part_par_motif']):.0f} à {100 * max(res['part_par_motif']):.0f} %")
        g = res["groupes"]; print("       trois groupes de paires, selon leur facteur S(H)/S(h) : " + " ; ".join(f"de {g['bornes'][a]:.2f} à {g['bornes'][a + 1]:.2f} : {g['coef'][a]:.3f} ± {g['err'][a]:.3f}" for a in range(3)) + f" ; ζ : {g['coef'][3]:.3f} ± {g['err'][3]:.3f}")
    return res

def etage2(nom_car, bavard=True):
    """sur les sorties de crible_motifs.c (paires et triplets comptés avec ln p, premier membre ≤ x), jusqu'à 10¹¹"""
    import musique_plus_loin as mpl
    C = mpl.lire(nom_car); C["grille"] = os.path.join(os.path.dirname(os.path.abspath(nom_car)), f"grille_{float(C['N']):.0e}.bin")
    X, f, Sh, SH, Eh, EH = mpl.series(C); U = np.log(1e3) + 0.0005 * np.arange(len(X)); HS = list(C["HS"]); tri = [i for i, H in enumerate(C["motifs"]) if len(H) == 3]
    motifs = [tuple(C["motifs"][i]) for i in tri]; SH = SH[tri]; out = []
    print(f"L'étage des paires : {len(motifs)} triplets, {len(HS)} écarts, {len(X)} points jusqu'à {X[-1]:.4g} (sorties de crible_motifs.c)")
    for u0, u1 in fenetres(dict(U=U), debut=11.0) + [(11.0, float(U[-1]))]:
        m = (U >= u0) & (U <= u1); u = U[m]; B = Bande(u, u0, u1)
        r = etage2_fenetre(B(lisse(u, EH[tri][:, m])), B(lisse(u, Eh[:, m])), B(lisse(u, f[None, m]))[0], motifs, SH, HS, blocs(B), bavard, f"u ∈ [{u0:.2f}, {u1:.2f}] (x de {X[m][0]:.3g} à {X[m][-1]:.3g})")
        out.append(dict(u0=u0, u1=u1, x0=float(X[m][0]), x1=float(X[m][-1]), **r))
    poids = [SH[i] / paires.S(h) for i, H in enumerate(motifs) for h in (H[1] - H[0], H[2] - H[0], H[2] - H[1])]
    print(f"facteurs S(H)/S(h) des {len(poids)} paires : de {min(poids):.2f} à {max(poids):.2f}, moyenne {np.mean(poids):.2f}")
    return dict(N=float(C["N"]), motifs=len(motifs), poids_min=float(min(poids)), poids_max=float(max(poids)), poids_moyen=float(np.mean(poids)), fenetres=out[:-1], large=out[-1])

def etage2_brut(N, grille):
    """contrôle de l'indexation : les trois paires d'un triplet (n, n + a, n + b) comptées exactement pour n ≤ x (force brute),
    contre le compte « premier membre ≤ x » des fichiers ; on compare les parts expliquées"""
    M = N + 64; sv = np.ones(M + 1, bool); sv[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    Lam = np.zeros(M + 1)
    for p in np.nonzero(sv)[0]:
        pk = int(p)
        while pk <= M: Lam[pk] = math.log(p); pk *= int(p)
    del sv; X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; x = X.astype(float); r = np.sqrt(x); U = np.log(1e3) + 0.0005 * np.arange(len(X))
    motifs = lire_motifs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "motifs_triplets.txt")); SH = np.array([serie_singuliere(H) for H in motifs])
    n = np.arange(1, N + 1, 2); cumul = lambda v: np.concatenate([[0.0], np.cumsum(v)])[(X + 1) // 2]     # somme sur les n impairs ≤ x
    HS = list(range(2, 25, 2)); L0 = Lam[n]; W = {h: cumul(L0 * Lam[n + h]) for h in HS}; psi = {h: cumul(Lam[n + h]) for h in [0] + HS}
    EH = np.zeros((len(motifs), len(X))); A = {k: np.zeros_like(EH) for k in ("exact", "fichier")}; Z = {k: np.zeros_like(EH) for k in ("exact", "fichier")}
    for i, (_, a, b) in enumerate(motifs):
        La = Lam[n + a]; Lb = Lam[n + b]; EH[i] = (cumul(L0 * La * Lb) - SH[i] * x) / r; exact = cumul(La * Lb)
        for h, v, w in ((a, W[a], W[a]), (b, W[b], W[b]), (b - a, exact, W[b - a])):
            A["exact"][i] += SH[i] / paires.S(h) * (v - paires.S(h) * x) / r; A["fichier"][i] += SH[i] / paires.S(h) * (w - paires.S(h) * x) / r
        Z["exact"][i] = SH[i] * (psi[0] + psi[a] + psi[b] - 3 * x) / r; Z["fichier"][i] = 3 * SH[i] * (psi[0] - x) / r
    out = []; print(f"indexation des paires, force brute jusqu'à {N} : part expliquée par l'étage des paires, compte exact (n ≤ x) contre compte des fichiers (premier membre ≤ x)")
    for u0, u1 in fenetres(dict(U=U)):
        m = (U >= u0) & (U <= u1); u = U[m]; B = Bande(u, u0, u1); Y = B(lisse(u, EH[:, m])); bl = blocs(B)
        s = {k: stats(Y, B(lisse(u, A[k][:, m])) - B(lisse(u, Z[k][:, m])), bl) for k in ("exact", "fichier")}
        print(f"   u ∈ [{u0:.0f}, {u1:.0f}] : exact {100 * s['exact']['part']:.2f} % (coefficient {s['exact']['coef']:.3f}) ; fichiers {100 * s['fichier']['part']:.2f} % (coefficient {s['fichier']['coef']:.3f})")
        out.append(dict(u0=u0, u1=u1, exact=s["exact"], fichier=s["fichier"]))
    return dict(N=N, fenetres=out)

# ---------------------------------------------------------------- les étages au niveau Q (crible_etages_triplets.c)
def poids_motifs(motifs):
    """les trois facteurs S(H)/S(h) de chaque motif (0, a, b) : pour les paires (0, a), (0, b) et (a, b)"""
    return [(H, serie_singuliere(H) / paires.S(H[1]), serie_singuliere(H) / paires.S(H[2]), serie_singuliere(H) / paires.S(H[2] - H[1])) for H in motifs]

def lire_poids(nom):
    out = []
    for l in open(nom):
        v = l.split()
        if len(v) == 6: out.append((tuple(int(a) for a in v[:3]), float(v[3]), float(v[4]), float(v[5])))
    return out

def lire_etage(nom, grille=None):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; motifs = [tuple(int(a) for a in v.split(",")) for v in meta["motifs"]]
    K = len(seuils); NP = len(motifs); etage = int(meta["etage"][0]); assert nv == (NP * K + 4 * NP + 1 if etage == 2 else NP * K)
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, nv)); U = math.log(1e3) + 0.0005 * np.arange(G)
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[:G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, NP=NP, seuils=seuils, motifs=motifs, U=U, X=X, N=int(meta["N"][0]), etage=etage, SH=np.array([serie_singuliere(H) for H in motifs]), secondes=int(meta["secondes"][0]))

def beta2(p, H, k):
    """étage 2 : β_p = 1/(p − ν_p) quand le membre k est remplacé ; None si p ne peut pas le diviser (p exclu)"""
    r = [h % p for h in H]
    return None if r[k] in (r[(k + 1) % 3], r[(k + 2) % 3]) else 1.0 / (p - len(set(r)))

def crible_lambda(M):
    sv = np.ones(M + 1, bool); sv[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    Lam = np.zeros(M + 1)
    for p in np.nonzero(sv)[0]:
        pk = int(p)
        while pk <= M: Lam[pk] = math.log(p); pk *= int(p)
    return Lam

def brut2(N, nom, seuils, grille, fichier_poids):
    """l'étage 2 du programme C contre la force brute : pour chaque paire de membres premiers, le poids du troisième membre est
    recalculé conducteur par conducteur, Π_{p | q} τ_p"""
    K = len(seuils); QMAX = seuils[-1]; Lam = crible_lambda(N + 64); P = lire_poids(fichier_poids); NP = len(P)
    qs = [(q, facteurs(q), next(i for i, s in enumerate(seuils) if q <= s)) for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == NP * K + 4 * NP + 1
    n = np.arange(1, N + 1, 2); pire = dict(X2=0.0, U=0.0, V=0.0)
    for ip, (H, wA, wB, wC) in enumerate(P):
        tot = np.zeros((G, K))
        for k, w in ((2, wA), (1, wB), (0, wC)):                              # k : le membre remplacé
            i, j = (k + 1) % 3, (k + 2) % 3; ll = Lam[n + H[i]] * Lam[n + H[j]]; occ = np.nonzero(ll)[0]; m = n[occ] + H[k]; inc = np.zeros((K, len(occ))); inc[0] = 1.0
            for q, fq, kq in qs:
                b = [beta2(p, H, k) for p in fq]
                if None in b: continue
                t = np.ones(len(occ))
                for p, bp in zip(fq, b): t *= np.where(m % p == 0, -1.0, bp)
                inc[kq] += t
            c = np.concatenate([np.zeros((K, 1)), np.cumsum(np.cumsum(inc, axis=0) * ll[occ][None, :], axis=1)], axis=1)      # cumul sur les seuils, puis sur n
            pos = np.searchsorted(n[occ], X, side="right"); tot += w * c[:, pos].T
            u = np.concatenate([[0.0], np.cumsum(ll[occ])])[pos]; pire["U"] = max(pire["U"], float(np.max(np.abs(Dn[:, NP * K + 3 * ip + (2 - k)] - u) / (1 + np.abs(u)))))
        pire["X2"] = max(pire["X2"], float(np.max(np.abs(Dn[:, ip * K:(ip + 1) * K] - tot) / (1 + np.abs(tot)))))
        v = np.concatenate([[0.0], np.cumsum(Lam[n] * Lam[n + H[1]] * Lam[n + H[2]])])[(X + 1) // 2]; pire["V"] = max(pire["V"], float(np.max(np.abs(Dn[:, NP * K + 3 * NP + ip] - v) / (1 + np.abs(v)))))
    print(f"étage 2, programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écarts relatifs maximaux X2 {pire['X2']:.1e}, U {pire['U']:.1e}, V {pire['V']:.1e}")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, **pire)

def brut0(N, nom, seuils, grille, fichier_poids):
    """l'étage 0 du programme C contre la force brute : Π_{p | q} τ_p pour tous les entiers impairs, τ_p = −1 si p divise l'un des
    trois membres, ν_p/(p − ν_p) sinon"""
    K = len(seuils); QMAX = seuils[-1]; P = lire_poids(fichier_poids); NP = len(P)
    qs = [q for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == NP * K
    n = np.arange(1, N + 1, 2); pire = 0.0
    for ip, (H, *_) in enumerate(P):
        inc = np.zeros((K, len(n))); inc[0] = 1.0
        for q in qs:
            t = np.ones(q)
            for p in facteurs(q):
                v = nu(p, H); tp = np.full(p, v / (p - v)); tp[[(-h) % p for h in H]] = -1.0; t *= tp[np.arange(q) % p]
            inc[next(i for i, s in enumerate(seuils) if q <= s)] += np.tile(t, (N + 1) // q + 2)[n]
        c = np.cumsum(np.concatenate([np.zeros((K, 1)), np.cumsum(inc, axis=1)], axis=1)[:, (X + 1) // 2], axis=0).T
        pire = max(pire, float(np.max(np.abs(Dn[:, ip * K:(ip + 1) * K] - c) / (1 + np.abs(c)))))
    print(f"étage 0, programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écart relatif maximal X0 {pire:.1e}")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, X0=pire)

def etages_fenetre(D1, D2, D0, u0, u1, bavard=True):
    """Les étages au même niveau Q. T1 = S(H) · X_Q (la règle : un membre premier), T2 = X2_Q (deux membres premiers),
    T0 = 2 S(H) · X0_Q (aucun). Prédictions, sans coefficient ajusté :
        la règle              T1                 (elle tend vers 3 fois la musique quand Q grandit)
        deux étages           T2 − T1            (pour Q = 1 : l'étage des paires simple ; tend vers 0)
        avec l'étage zéro     T2 − T1 + T0       (tend vers la musique elle-même : c'est alors une tautologie)"""
    G = D1["G"]; assert D2["G"] == G and D2["seuils"] == D1["seuils"] and D2["motifs"] == D1["motifs"] and np.array_equal(D2["X"], D1["X"])
    K = D1["K"]; NP = D1["NP"]; SH = D1["SH"]; m = (D1["U"] >= u0) & (D1["U"] <= u1); u = D1["U"][m]; B = Bande(u, u0, u1); bl = blocs(B); x = D1["X"][m]; rx = np.sqrt(x)
    E, P, _ = signaux(D1, m); Y = B(lisse(u, E)); f = lambda Z: B(lisse(u, Z.reshape(NP * K, -1))).reshape(NP, K, -1)
    T1 = f(P); A2 = np.array(D2["A"][m]); X2 = A2[:, :NP * K].reshape(-1, NP, K); T2 = f(np.transpose((X2 - 3 * SH[None, :, None] * x[:, None, None]) / rx[:, None, None], (1, 2, 0)))
    V2 = A2[:, NP * K + 3 * NP:NP * K + 4 * NP]; assert np.allclose(V2, np.array(D1["A"][m])[:, NP * K + 1:], rtol=1e-11, atol=1e-6)      # les deux cribles comptent les mêmes triplets
    avec0 = D0 is not None and D0["G"] >= int(np.nonzero(m)[0][-1]) + 1
    if avec0:
        assert D0["seuils"] == D1["seuils"] and D0["motifs"] == D1["motifs"]; m0 = m[:D0["G"]]
        # X0 porte sur les n impairs, où le poids complet vaut 2 S(H) · L (le facteur du nombre premier 2) : T0 = S(H) · (2 X0 − x)
        T0 = f(np.transpose(SH[None, :, None] * (2 * np.array(D0["A"][m0]).reshape(-1, NP, K) - x[:, None, None]) / rx[:, None, None], (1, 2, 0)))
    um = 0.5 * (u0 + u1); res = dict(u0=u0, u1=u1, x0=float(x[0]), x1=float(x[-1]), seuils=D1["seuils"], rho=[math.log(q) / um for q in D1["seuils"]])
    for nom, Pm in (("regle", T1), ("deux", T2 - T1), ("t2", T2)) + ((("trois", T2 - T1 + T0), ("zero", T0)) if avec0 else ()):
        st = [stats(Y, Pm[:, k], bl) for k in range(K)]
        for c in st[0]: res[nom + "_" + c] = [s[c] for s in st]
    fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); res["sous_bandes"] = []; D = T2 - T1
    for g0, g1 in ((50, 200), (200, 800), (800, 2500), (2500, 6000)):          # la même mesure dans quatre sous-bandes de fréquences
        s_ = (fr2 >= g0) & (fr2 < g1); y = Y[:, None, s_]; res["sous_bandes"].append(dict(bande=[g0, g1], deux=np.mean(1 - np.sum((y - D[:, :, s_]) ** 2, axis=2) / np.sum(y * y, axis=2), axis=0).tolist()))
    # et si les deux étages n'avaient pas le même niveau ? T2(Q2) − T1(Q1), pour tous les couples de seuils
    YY = np.sum(Y * Y, axis=1); y2 = np.einsum("hf,hkf->hk", Y, T2); y1 = np.einsum("hf,hkf->hk", Y, T1); g21 = np.einsum("hkf,hlf->hkl", T2, T1)
    carte = np.mean(1 - (YY[:, None, None] + np.sum(T2 * T2, axis=2)[:, :, None] + np.sum(T1 * T1, axis=2)[:, None, :] - 2 * y2[:, :, None] + 2 * y1[:, None, :] - 2 * g21) / YY[:, None, None], axis=0)
    ka, kb = np.unravel_index(np.argmax(carte), carte.shape); res["couple"] = dict(part=float(carte[ka, kb]), q2=D1["seuils"][ka], q1=D1["seuils"][kb])
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g} ; x^(1/3) au milieu de la fenêtre : {math.exp(um / 3):.0f}")
        print("    q ≤     ln q / ln x    règle (T1)       deux étages (T2 − T1)   coefficient" + ("      avec l'étage zéro     |T0|²/|E|²" if avec0 else ""))
        for k, q in enumerate(D1["seuils"]):
            print(f"  {q:>8}     {res['rho'][k]:5.3f}     {100 * res['regle_part'][k]:6.1f} ± {100 * res['regle_err_part'][k]:3.1f} %     {100 * res['deux_part'][k]:6.1f} ± {100 * res['deux_err_part'][k]:3.1f} %      {res['deux_coef'][k]:.3f} ± {res['deux_err_coef'][k]:.3f}"
                  + (f"       {100 * res['trois_part'][k]:6.1f} ± {100 * res['trois_err_part'][k]:3.1f} %     {100 * res['zero_promis'][k]:6.2f} %" if avec0 else ""))
        k1 = int(np.argmax(res["regle_part"])); k2 = int(np.argmax(res["deux_part"]))
        print(f"  maximum : règle {100 * res['regle_part'][k1]:.1f} ± {100 * res['regle_err_part'][k1]:.1f} % (q ≤ {D1['seuils'][k1]}) ; deux étages {100 * res['deux_part'][k2]:.1f} ± {100 * res['deux_err_part'][k2]:.1f} % (q ≤ {D1['seuils'][k2]}, ln q / ln x = {res['rho'][k2]:.3f}, coefficient {res['deux_coef'][k2]:.3f}, promis {100 * res['deux_promis'][k2]:.0f} %) ; pour q = 1 : {100 * res['deux_part'][0]:.1f} %")
        print("  deux étages, par sous-bande de fréquences : " + " ; ".join(f"γ de {b['bande'][0]} à {b['bande'][1]} : {100 * max(b['deux']):.1f} % (q ≤ {D1['seuils'][int(np.argmax(b['deux']))]})" for b in res["sous_bandes"]))
        print(f"  niveaux libres pour les deux étages : au mieux {100 * res['couple']['part']:.1f} %, pour T2 jusqu'à {res['couple']['q2']} et T1 jusqu'à {res['couple']['q1']}")
        print(f"  au plus grand seuil, T2 seul : meilleur coefficient {res['t2_coef'][-1]:.3f}, ressemblance {100 * res['t2_corr2'][-1]:.2f} % (⅓ et 100 % si chaque triplet y est compté trois fois)")
    return res

if __name__ == "__main__":
    mode = sys.argv[1]; ici = os.path.dirname(os.path.abspath(__file__))
    if mode == "formule": json.dump(formule(lire_motifs(os.path.join(ici, "motifs_triplets.txt"))), open("jusquou_triplets_formule.json", "w"))
    elif mode == "limite": json.dump(limite(), open("jusquou_triplets_limite.json", "w"))
    elif mode == "brut":
        r = brut(int(float(sys.argv[2])), sys.argv[3], [int(float(s)) for s in open(sys.argv[4]).read().split()], sys.argv[5], lire_motifs(sys.argv[6]))
        json.dump(r, open(f"jusquou_triplets_brut_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "mesure":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"; t0 = time.time()
        print(f"Crible jusqu'à {etiq} ({D['secondes']} s), {D['G']} points, {D['NP']} triplets, {D['K']} seuils de conducteurs jusqu'à {D['seuils'][-1]}, bande {BANDE[0]:.0f}–{BANDE[1]:.0f}")
        res = dict(N=D["N"], seuils=D["seuils"], motifs=[list(H) for H in D["motifs"]], secondes_crible=D["secondes"], bande=list(BANDE), blocs=NB, fenetres=[mesure_fenetre(D, a, b) for a, b in fenetres(D)])
        print("\nToute la plage (u de 9 au bout) :"); res["large"] = mesure_fenetre(D, 9.0, float(D["U"][-1]))
        json.dump(res, open(f"jusquou_triplets_{etiq}.json", "w")); print(f"\n({time.time() - t0:.0f} s)")
    elif mode == "etage2": r = etage2(sys.argv[2]); json.dump(r, open(f"jusquou_triplets_etage2_{r['N']:.0e}.json", "w"))
    elif mode == "etage2_brut": r = etage2_brut(int(float(sys.argv[2])), sys.argv[3]); json.dump(r, open(f"jusquou_triplets_etage2_brut_{float(r['N']):.2g}.json", "w"))
    elif mode == "poids":
        for H, wA, wB, wC in poids_motifs(lire_motifs(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ici, "motifs_triplets.txt"))): print(f"{H[0]} {H[1]} {H[2]} {wA!r} {wB!r} {wC!r}")
    elif mode in ("brut2", "brut0"):
        r = (brut2 if mode == "brut2" else brut0)(int(float(sys.argv[2])), sys.argv[3], [int(float(s)) for s in open(sys.argv[4]).read().split()], sys.argv[5], sys.argv[6])
        json.dump(r, open(f"jusquou_triplets_{mode}_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "etages":
        D1 = lire(sys.argv[2]); D2 = lire_etage(sys.argv[3]); D0 = lire_etage(sys.argv[4]) if len(sys.argv) > 4 else None; etiq = f"{float(D1['N']):.0e}"
        print(f"Les étages au niveau Q : la règle ({sys.argv[2]}), l'étage 2 ({sys.argv[3]}, {D2['secondes']} s)" + (f", l'étage 0 ({sys.argv[4]}, jusqu'à {D0['N']:.3g}, {D0['secondes']} s)" if D0 else ""))
        json.dump(dict(N=D1["N"], N0=D0["N"] if D0 else None, seuils=D1["seuils"], secondes_etage2=D2["secondes"], secondes_etage0=D0["secondes"] if D0 else None, fenetres=[etages_fenetre(D1, D2, D0, a, b) for a, b in fenetres(D1)]), open(f"jusquou_triplets_etages_{etiq}.json", "w"))
    elif mode == "croise":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"
        json.dump([croise(D, sys.argv[3], a, b) for a, b in fenetres(D) + [(9.0, float(D["U"][-1]))]], open(f"jusquou_triplets_croise_{etiq}.json", "w"))
