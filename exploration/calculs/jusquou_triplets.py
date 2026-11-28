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
# 3. LES DEUX ÉTAGES (mode « ensemble ») : la règle des triplets pour les conducteurs ≤ Q, plus ce que la règle des paires
# n'explique pas dans la musique de chaque paire, au volume S(H)/S(h) :
#     P_Q(triplet) + Σ_{i<j} S(H)/S(h_ij) · [E_{h_ij} − P_Q(paire h_ij)].
#
# Marche à suivre (les durées sont celles de deux cœurs) :
#   gcc -O3 -march=native -fopenmp crible_conducteurs_triplets.c -o crible_conducteurs_triplets -lm
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(1e9), 0.0005)).astype(np.int64).tofile('grille_1e+09.bin')"
#   ./crible_conducteurs_triplets 1e9 grille_1e+09.bin seuils_conducteurs.txt motifs_triplets.txt trip_1e+09.bin   (42 minutes ; 365 Mo)
#   python3 jusquou_triplets.py mesure trip_1e+09.bin                                        (écrit jusquou_triplets_1e+09.json)
#   python3 jusquou_triplets.py etage2 sortie_1e+11.bin              (sortie_1e+11.bin : crible_motifs.c, section « Plus loin »)
#   python3 jusquou_triplets.py ensemble trip_1e+09.bin cond_1e+10.bin           (cond_1e+10.bin : crible_conducteurs.c, jusquou.py)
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

def ensemble(DT, DP, u0, u1, bavard=True):
    """les deux étages : la règle des triplets (conducteurs ≤ Q) et la partie de la musique des paires que la règle des paires
    n'explique pas, au volume S(H)/S(h) :   P_Q(triplet) + Σ_{i<j} S(H)/S(h_ij) · [E_{h_ij} − P_Q(paire h_ij)].
    Pour Q = 1, c'est l'étage des paires seul. DT : sorties de crible_conducteurs_triplets.c ; DP : de crible_conducteurs.c."""
    G = DT["G"]; assert DP["G"] >= G and np.array_equal(DP["X"][:G], DT["X"]) and DP["seuils"] == DT["seuils"]
    K = DT["K"]; motifs = DT["motifs"]; SH = DT["SH"]; HS = DP["HS"]; nm = len(motifs)
    m = (DT["U"] >= u0) & (DT["U"] <= u1); u = DT["U"][m]; B = Bande(u, u0, u1); mp = np.zeros(DP["G"], bool); mp[:G] = m; bl = blocs(B)
    E, P, _ = signaux(DT, m); Ep, Pp, _ = paires.signaux(DP, mp)
    Y = B(lisse(u, E)); Pf = B(lisse(u, P.reshape(nm * K, -1))).reshape(nm, K, -1)
    NL = B(lisse(u, Ep))[:, None, :] - B(lisse(u, Pp.reshape(30 * K, -1))).reshape(30, K, -1)      # ce que la règle des paires n'explique pas
    C = np.zeros_like(Pf)
    for i, H in enumerate(motifs):
        for h in (H[1] - H[0], H[2] - H[0], H[2] - H[1]): C[i] += SH[i] / paires.S(h) * NL[HS.index(h)]
    r1 = [stats(Y, Pf[:, k], bl) for k in range(K)]; r2 = [stats(Y, Pf[:, k] + C[:, k], bl) for k in range(K)]; um = 0.5 * (u0 + u1)
    res = dict(u0=u0, u1=u1, x0=float(DT["X"][m][0]), x1=float(DT["X"][m][-1]), seuils=DT["seuils"], rho=[math.log(q) / um for q in DT["seuils"]],
               **{"regle_" + k: [r[k] for r in r1] for k in r1[0]}, **{"ensemble_" + k: [r[k] for r in r2] for k in r2[0]})
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g}")
        print("    q ≤     ln q / ln x    règle seule      règle et paires     promis   coefficient")
        for k, q in enumerate(DT["seuils"]):
            print(f"  {q:>8}     {res['rho'][k]:5.3f}     {100 * r1[k]['part']:6.1f} ± {100 * r1[k]['err_part']:3.1f} %   {100 * r2[k]['part']:6.1f} ± {100 * r2[k]['err_part']:3.1f} %   {100 * r2[k]['promis']:6.1f} %   {r2[k]['coef']:.3f} ± {r2[k]['err_coef']:.3f}")
        k1 = int(np.argmax(res["regle_part"])); k2 = int(np.argmax(res["ensemble_part"]))
        print(f"  maximum : règle seule {100 * r1[k1]['part']:.1f} ± {100 * r1[k1]['err_part']:.1f} % (q ≤ {DT['seuils'][k1]}) ; étage des paires seul {100 * r2[0]['part']:.1f} ± {100 * r2[0]['err_part']:.1f} % ; les deux {100 * r2[k2]['part']:.1f} ± {100 * r2[k2]['err_part']:.1f} % (q ≤ {DT['seuils'][k2]})")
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
    elif mode == "ensemble":
        D = lire(sys.argv[2]); DP = paires.lire(sys.argv[3]); etiq = f"{float(D['N']):.0e}"
        print(f"Les deux étages : la règle des triplets ({sys.argv[2]}) et la musique des paires ({sys.argv[3]})")
        json.dump([ensemble(D, DP, a, b) for a, b in fenetres(D)], open(f"jusquou_triplets_ensemble_{etiq}.json", "w"))
    elif mode == "croise":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"
        json.dump([croise(D, sys.argv[3], a, b) for a, b in fenetres(D) + [(9.0, float(D["U"][-1]))]], open(f"jusquou_triplets_croise_{etiq}.json", "w"))
