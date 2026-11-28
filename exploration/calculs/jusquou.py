# jusquou.py : jusqu'où la règle des conducteurs vaut-elle ? (section « Jusqu'où ? » du README ; figure jusquou.png)
#
# La règle : pour les paires (p, p + h), chaque caractère primitif pair χ de conducteur q impair, sans facteur carré, premier
# à h, entre dans la musique avec le coefficient S(h) · 2 μ(q) χ̄(h) / Π_{p | q} (p − 2). Sommée sur TOUS les caractères d'un
# conducteur, elle se réduit à un poids de crible (mode « formule ») :
#     Σ_χ c_χ(h) χ(n) = T_q(n − h) + T_q(n + h),    T_q(m) = Π_{p | q} τ_p(m),    τ_p(m) = −1 si p divise m, 1/(p − 2) sinon.
# crible_conducteurs.c en tire, pour chaque seuil Q, la musique prédite par tous les conducteurs q ≤ Q :
#     P_Q(x) = S(h) · [X_Q(x) − 2x] / √x,     X_Q(x) = Σ_{n ≤ x} [Λ(n) L_Q(n+h) + L_Q(n) Λ(n+h)],     L_Q = Σ_{q ≤ Q} T_q,
# et le terme que la règle néglige, a_Q(x) = [S(h)² Σ_{n ≤ x} L_Q(n) L_Q(n+h) − (sa partie lisse)] / √x. Avec w = S·L_Q :
#     Λ(n) Λ(n+h) = Λ(n) w(n+h) + w(n) Λ(n+h) − w(n) w(n+h) + (Λ − w)(n) (Λ − w)(n+h)        (identité exacte),
# c'est-à-dire, pour les fluctuations :   E = P_Q − a_Q + c_Q,   où E est la musique des paires et c_Q le dernier terme.
#
# Ce que l'on mesure, dans la bande de fréquences de l'article (50 à 6000), sur des fenêtres de u = ln x, en moyenne sur
# les 30 écarts, SANS AUCUN COEFFICIENT AJUSTÉ :
#     part expliquée par la règle seule     1 − |E − P|² / |E|² ;
#     puissance promise par la règle        |P|² / |E|²   (égale à la part expliquée tant que la règle est exacte) ;
#     part expliquée avec le terme négligé  1 − |E − P + a|² / |E|² = 1 − |c|² / |E|² ;
#     ressemblance (corrélation au carré) de P et de E, et le meilleur coefficient global ⟨P, E⟩ / |P|².
# On ajuste aussi, pour un modèle arrêté à chaque seuil, un coefficient libre par tranche de conducteurs (ζ, puis ]Q_{k−1}, Q_k]),
# le même pour les 30 écarts ; et on refait la mesure dans quatre sous-bandes de fréquences.
# Incertitudes : jackknife sur 20 blocs de fréquences (paquets de 8 fréquences voisines distribués à tour de rôle).
#
# Marche à suivre (les durées sont celles de deux cœurs) :
#   gcc -O3 -march=native -fopenmp crible_conducteurs.c -o crible_conducteurs -lm
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(1e10), 0.0005)).astype(np.int64).tofile('grille_1e+10.bin')"
#   ./crible_conducteurs 1e10 grille_1e+10.bin seuils_conducteurs.txt cond_1e+10.bin      (63 minutes ; fichier de 500 Mo)
#   python3 jusquou.py mesure cond_1e+10.bin                                               (30 secondes ; écrit jusquou_1e+10.json)
# Contrôles :
#   python3 jusquou.py formule                                  (la formule, classe par classe, sur 30 conducteurs)
#   ./crible_conducteurs 1e6 grille_1e+06.bin seuils_essai.txt essai_1e+06.bin, puis
#   python3 jusquou.py brut 1e6 essai_1e+06.bin seuils_essai.txt grille_1e+06.bin
#                                                               (le programme C contre la force brute, 30 écarts : 30 secondes ;
#                                                                de même jusqu'à 3e4 avec les 26 premiers seuils de
#                                                                seuils_conducteurs.txt, soit des conducteurs jusqu'à 131 072 : 7 minutes)
#   python3 jusquou.py croise cond_1e+10.bin sortie_1e+11.bin   (contre les caractères de musique_plus_loin.py, conducteurs ≤ 64 ;
#                                                                sortie_1e+11.bin vient de crible_motifs.c)
# Les grilles (grille_1e+10.bin, …) doivent être dans le même dossier que les fichiers des cribles. Sorties : jusquou.txt.
import sys, os, json, math, time
import numpy as np
from caracteres import caracteres, c_chi_paire_formule, facteurs, mobius
from musique_des_jumeaux import S, BANDE
from musique_plus_loin import Bande

NB = 20                                                                   # blocs de fréquences du jackknife

def T(q, m):
    return math.prod((-1.0 if m % p == 0 else 1.0 / (p - 2)) for p in facteurs(q))

def tau_table(q):
    t = np.ones(q)
    for p in facteurs(q):
        v = np.full(p, 1.0 / (p - 2)); v[0] = -1.0; t *= v[np.arange(q) % p]
    return t

def rad_impair(h):
    return math.prod(p for p in facteurs(h) if p > 2)

def formule(liste=(5, 7, 11, 13, 15, 17, 19, 21, 23, 29, 31, 33, 35, 37, 39, 41, 43, 51, 55, 57, 65, 77, 91, 95, 105, 143, 165, 187, 195, 231)):
    """Σ_χ c_χ(h) χ(n) (caractères primitifs pairs de conducteur q) contre T_q(n − h) + T_q(n + h), pour tout n premier à q"""
    pire = 0.0; cas = 0
    for q in liste:
        ch = [c for c in caracteres(q) if c["primitif"] and c["pair"]]
        for h in range(2, 61, 2):
            s = np.zeros(q, complex)
            for c in ch:
                cc = c_chi_paire_formule(c, h)
                if cc == 0: continue
                s += cc * c["valeurs"] if c["reel"] else cc * c["valeurs"] + np.conj(cc * c["valeurs"])     # χ et son conjugué
            for n in range(q):
                if math.gcd(n, q) > 1: continue
                v = (T(q, n - h) + T(q, n + h)) if math.gcd(h, q) == 1 else 0.0
                pire = max(pire, abs(s[n] - v)); cas += 1
    print(f"formule vérifiée sur {len(liste)} conducteurs, 30 écarts, toutes les classes ({cas} cas) : écart maximal {pire:.1e}")
    return dict(conducteurs=len(liste), cas=cas, ecart=pire)

def comptes_conducteurs(Q):
    """nombre de conducteurs impairs sans facteur carré q ≤ Q (q ≥ 3), et nombre de leurs caractères primitifs pairs, Σ (g(q) + μ(q)) / 2"""
    ppf = np.zeros(Q + 1, np.int64)
    for i in range(2, Q + 1):
        if ppf[i] == 0: v = ppf[i::i]; v[v == 0] = i
    n = np.arange(Q + 1); t = n.copy(); t[0] = 1; g = np.ones(Q + 1, np.int64); mu = np.ones(Q + 1, np.int64); libre = (n % 2 == 1) & (n >= 3)
    while (t > 1).any():
        a = t > 1; p = np.where(a, ppf[t], 1); t = np.where(a, t // p, t); libre &= ~(a & (t % np.where(a, p, 2) == 0)); g = np.where(a, g * (p - 2), g); mu = np.where(a, -mu, mu)
    return int(libre.sum()), int(((g[libre] + mu[libre]) // 2).sum())

def lire(nom, grille=None):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; HS = [int(v) for v in meta["ecarts"]]
    K = len(seuils); assert nv == 2 * len(HS) * K + 1 + len(HS) and len(HS) == 30
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, nv)); U = math.log(1e3) + 0.0005 * np.arange(G)
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[:G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, seuils=seuils, HS=HS, U=U, X=X, N=int(meta["N"][0]), Sh=np.array([S(h) for h in HS]), secondes=int(meta["secondes"][0]))

def signaux(D, m):
    """E (30, n), P et a (30, K, n) sur les points du masque m, divisés par √x ; a garde sa partie lisse, retirée ensuite"""
    A = np.array(D["A"][m]); K = D["K"]; x = D["X"][m]; r = np.sqrt(x); Sh = D["Sh"]
    Xc = A[:, :30 * K].reshape(-1, 30, K); Ac = A[:, 30 * K:60 * K].reshape(-1, 30, K); V = A[:, 60 * K + 1:]
    E = ((V - Sh[None, :] * x[:, None]) / r[:, None]).T
    P = np.transpose(Sh[None, :, None] * (Xc - 2 * x[:, None, None]) / r[:, None, None], (1, 2, 0))
    a = np.transpose(Sh[None, :, None] ** 2 * Ac / r[:, None, None], (1, 2, 0))
    return E, P, a

def lisse(u, Z):
    """retire de chaque ligne, par moindres carrés, a·√x + b + c/√x : des termes lisses, sans musique dans la bande"""
    M = np.vstack([np.exp((u - u.mean()) / 2), np.ones_like(u), np.exp(-(u - u.mean()) / 2)])
    co, *_ = np.linalg.lstsq(M.T, Z.T, rcond=None)
    return Z - co.T @ M

def blocs(B):
    """indice de bloc de chaque nombre rendu par Bande (parties réelles puis imaginaires)"""
    nf = int(B.garde.sum()); b = (np.arange(nf) // 8) % NB                 # paquets de 8 fréquences voisines, distribués à tour de rôle :
    return np.concatenate([b, b])                                          # chaque bloc couvre toute la bande

def produits(Y, Pf, af, bl):
    """produits scalaires par bloc de fréquences : tableaux (motifs, K, NB) ; et la matrice de Gram des tranches (motifs, K, K, NB)"""
    nm, K = Pf.shape[:2]; out = {k: np.zeros((nm, K, NB)) for k in ("YY", "PY", "PP", "aY", "aa", "Pa")}
    tr = np.concatenate([Pf[:, :1], np.diff(Pf, axis=1)], axis=1)            # tranches de conducteurs : ζ, puis ]Q_{k−1}, Q_k]
    out["TT"] = np.zeros((nm, K, K, NB)); out["TY"] = np.zeros((nm, K, NB))
    for b in range(NB):
        s = bl == b; y = Y[:, None, s]; p = Pf[:, :, s]; q = af[:, :, s]; t = tr[:, :, s]
        out["YY"][:, :, b] = np.sum(y * y, axis=2); out["PY"][:, :, b] = np.sum(p * y, axis=2); out["PP"][:, :, b] = np.sum(p * p, axis=2)
        out["aY"][:, :, b] = np.sum(q * y, axis=2); out["aa"][:, :, b] = np.sum(q * q, axis=2); out["Pa"][:, :, b] = np.sum(p * q, axis=2)
        out["TT"][:, :, :, b] = np.einsum("hkf,hlf->hkl", t, t); out["TY"][:, :, b] = np.sum(t * y, axis=2)
    return out

def derive(s):
    """les grandeurs mesurées, à partir des produits scalaires (tableaux (motifs, K)) ; moyenne sur les motifs → (K,)"""
    YY, PY, PP, aY, aa, Pa = (s[k] for k in ("YY", "PY", "PP", "aY", "aa", "Pa"))
    cc = YY + PP + aa - 2 * PY + 2 * aY - 2 * Pa                              # |E − P + a|² = |c|²
    par_ecart = dict(regle=(2 * PY - PP) / YY, promis=PP / YY, avec_a=1 - cc / YY, a=aa / YY, c=cc / YY, corr2=PY ** 2 / np.maximum(PP * YY, 1e-300),
                     coef=PY / np.maximum(PP, 1e-300), a_dans_E=aY / YY)
    moy = {k: v.mean(axis=0) for k, v in par_ecart.items()}
    # coefficients libres : une valeur par tranche de conducteurs, la même pour les 30 écarts, modèle tronqué à chaque seuil
    K = YY.shape[1]; Gm = np.mean(s["TT"] / YY[:, :1, None], axis=0); bv = np.mean(s["TY"] / YY[:, :1], axis=0); lib = np.zeros(K); co = np.full((K, K), np.nan)
    for kk in range(1, K + 1):
        t = np.linalg.solve(Gm[:kk, :kk], bv[:kk]); lib[kk - 1] = 2 * t @ bv[:kk] - t @ Gm[:kk, :kk] @ t; co[kk - 1, :kk] = t
    moy["libre"] = lib; moy["coef_libres"] = co
    return moy, par_ecart

def mesure_fenetre(D, u0, u1, bavard=True, sous_bandes=((50, 200), (200, 800), (800, 2500), (2500, 6000))):
    m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; E, P, a = D.get("signaux", signaux)(D, m); B = Bande(u, u0, u1); K = D["K"]; nm = E.shape[0]
    Y = B(lisse(u, E)); Pf = B(lisse(u, P.reshape(nm * K, -1))).reshape(nm, K, -1)
    af = B(lisse(u, a.reshape(nm * K, -1))).reshape(nm, K, -1) if a is not None else np.zeros_like(Pf)      # pas de terme négligé pour les triplets
    pr = produits(Y, Pf, af, blocs(B)); moy, par_ecart = derive({k: v.sum(axis=-1) for k, v in pr.items()})
    jk = [derive({k: v.sum(axis=-1) - v[..., b] for k, v in pr.items()})[0] for b in range(NB)]
    err = {k: np.sqrt((NB - 1) / NB * np.sum([(j[k] - np.mean([jj[k] for jj in jk], axis=0)) ** 2 for j in jk], axis=0)) for k in moy}
    fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); sb = []
    for g0, g1 in sous_bandes:                                               # la même mesure dans quatre sous-bandes de fréquences
        f = (fr2 >= g0) & (fr2 < g1); y = Y[:, None, f]; p = Pf[:, :, f]
        sb.append(dict(bande=[g0, g1], part_de_E=float(np.mean(np.sum(Y[:, f] ** 2, axis=1) / np.sum(Y ** 2, axis=1))),
                       regle=np.mean(1 - np.sum((y - p) ** 2, axis=2) / np.sum(y * y, axis=2), axis=0).tolist(), coef=np.mean(np.sum(p * y, axis=2) / np.sum(p * p, axis=2), axis=0).tolist()))
    um = 0.5 * (u0 + u1); liste = lambda v: [[None if np.isnan(x) else float(x) for x in l] for l in v] if np.ndim(v) == 2 else np.asarray(v).tolist()
    res = dict(u0=u0, u1=u1, points=int(m.sum()), x0=float(D["X"][m][0]), x1=float(D["X"][m][-1]), seuils=D["seuils"], rho=[math.log(q) / um for q in D["seuils"]],
               **{k: liste(v) for k, v in moy.items()}, **{"err_" + k: liste(v) for k, v in err.items()},
               regle_par_ecart=par_ecart["regle"].T.tolist(), avec_a_par_ecart=par_ecart["avec_a"].T.tolist(), sous_bandes=sb)
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g}, {res['points']} points ; √x au milieu de la fenêtre : {math.exp(um / 2):.0f}")
        print("    q ≤     ln q / ln x    règle seule      promis   coef. global    ressemblance   coef. libres" + ("    avec le terme négligé   |a|²/|E|²   |c|²/|E|²" if a is not None else ""))
        for k, q in enumerate(D["seuils"]):
            print(f"  {q:>8}     {res['rho'][k]:5.3f}     {100 * moy['regle'][k]:6.1f} ± {100 * err['regle'][k]:3.1f} %   {100 * moy['promis'][k]:6.1f} %   {moy['coef'][k]:.3f} ± {err['coef'][k]:.3f}      {100 * moy['corr2'][k]:5.1f} %      {100 * moy['libre'][k]:5.1f} ± {100 * err['libre'][k]:3.1f} %"
                  + (f"       {100 * moy['avec_a'][k]:6.1f} ± {100 * err['avec_a'][k]:3.1f} %       {100 * moy['a'][k]:6.1f} %    {100 * moy['c'][k]:6.1f} %" if a is not None else ""))
        kmax = int(np.argmax(moy["regle"])); print(f"  maximum de la règle seule : {100 * moy['regle'][kmax]:.1f} ± {100 * err['regle'][kmax]:.1f} % pour q ≤ {D['seuils'][kmax]} (ln q / ln x = {res['rho'][kmax]:.3f} ; q / √x = {D['seuils'][kmax] / math.exp(um / 2):.2f})")
        print("  coefficients libres des tranches (ζ, puis chaque tranche de conducteurs), pour trois troncatures :")
        for kk in sorted({min(range(K), key=lambda i: abs(res["rho"][i] - r)) for r in (0.36, 0.5, 2.0)}):
            print(f"     q ≤ {D['seuils'][kk]:>8} (part {100 * moy['libre'][kk]:5.1f} %) : " + " ".join(f"{v:.2f}" for v in moy["coef_libres"][kk][:kk + 1]))
            print(f"           incertitudes          : " + " ".join(f"{v:.2f}" for v in err["coef_libres"][kk][:kk + 1]))
        print("  par sous-bande de fréquences, la part expliquée par la règle seule (et la part de la musique dans chaque sous-bande) :")
        for b in sb: print(f"     γ de {b['bande'][0]:>4} à {b['bande'][1]:>4} ({100 * b['part_de_E']:4.1f} % de la musique) : maximum {100 * max(b['regle']):.1f} % pour q ≤ {D['seuils'][int(np.argmax(b['regle']))]}")
    return res

def fenetres(D, longueur=3.0, debut=8.0):
    out = []; u = debut
    while u + longueur <= D["U"][-1] + 1e-9: out.append((u, u + longueur)); u += longueur
    if D["U"][-1] - u > 0.6 * longueur: out.append((D["U"][-1] - longueur, D["U"][-1]))            # la dernière, calée sur le bout
    return out

def croise(D, nom_car, u0, u1, qmax=64):
    """La prédiction « sans caractères » contre celle des caractères (classes de ψ modulo q, crible_motifs.c), conducteurs ≤ qmax"""
    import musique_plus_loin as mpl
    C = mpl.lire(nom_car); g = os.path.join(os.path.dirname(os.path.abspath(nom_car)), f"grille_{float(C['N']):.0e}.bin"); C["grille"] = g
    G = D["G"]; assert C["G"] >= G and np.array_equal(np.fromfile(g, dtype=np.int64)[:G].astype(float), D["X"]), "grilles différentes"
    assert qmax in D["seuils"]; k = D["seuils"].index(qmax)
    Xg, f, Sh, SH, Eh, EH = mpl.series(C, kmax=G); m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; B = Bande(u, u0, u1)
    Pc = (2 * Sh)[:, None] * B(f[None, m])
    for q in sorted(C["Q"]):
        if q > qmax or q % 2 == 0 or mobius(q) == 0: continue
        ch = [c for c in caracteres(q) if c["primitif"] and c["pair"]]
        if not ch: continue
        unit = [a for a in range(q) if math.gcd(a, q) == 1]; M = mpl.classes(C, q, G)[:, unit]
        for c in ch:
            gq = (M @ c["valeurs"][unit]) / np.sqrt(Xg); Tq = B(np.array([gq.real[m], gq.imag[m]]))
            for i, h in enumerate(C["HS"]):
                cc = c_chi_paire_formule(c, h)
                if cc == 0: continue
                Pc[i] += Sh[i] * cc.real * Tq[0] if c["reel"] else 2 * Sh[i] * (cc.real * Tq[0] - cc.imag * Tq[1])
    E, P, a = signaux(D, m); Yn = B(lisse(u, E)); Pn = B(lisse(u, P[:, k, :])); Yc = B(Eh[:, m])
    dP = float(np.sum((Pn - Pc) ** 2) / np.sum(Pc ** 2)); dE = float(np.sum((Yn - Yc) ** 2) / np.sum(Yc ** 2))
    en = float(np.mean(1 - np.sum((Yn - Pn) ** 2, axis=1) / np.sum(Yn ** 2, axis=1))); ec = float(np.mean(1 - np.sum((Yc - Pc) ** 2, axis=1) / np.sum(Yc ** 2, axis=1)))
    print(f"fenêtre u ∈ [{u0:.2f}, {u1:.2f}], conducteurs ≤ {qmax} : |P(sans caractères) − P(caractères)|² / |P|² = {dP:.2e} ; |E(Λ·Λ) − E(ln p · ln(p+h))|² / |E|² = {dE:.2e}")
    print(f"     part expliquée : {100 * en:.3f} % (sans caractères) contre {100 * ec:.3f} % (caractères)")
    return dict(u0=u0, u1=u1, qmax=qmax, ecart_P=dP, ecart_E=dE, part_sans_caracteres=en, part_caracteres=ec)

def brut(N, nom, seuils, grille):
    """le programme C contre la force brute : tables T_q classe par classe, les 30 écarts, tous les seuils"""
    K = len(seuils); QMAX = seuils[-1]; HS = list(range(2, 61, 2)); M = N + 64
    sv = np.ones(M + 1, bool); sv[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    Lam = np.zeros(M + 1)
    for p in np.nonzero(sv)[0]:
        pk = int(p)
        while pk <= M: Lam[pk] = math.log(p); pk *= int(p)
    qs = [q for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == 2 * 30 * K + 31
    cumul = lambda v: np.concatenate([[0.0], np.cumsum(v)])[X + 1]
    n = np.arange(N + 1); pire = dict(X=0.0, A=0.0, V=0.0, I=0.0)
    for r in sorted({rad_impair(h) for h in HS}):
        L = np.zeros((K, M + 1)); L[0] = 1.0
        for q in qs:
            if math.gcd(q, r) > 1: continue
            k = next(i for i, s in enumerate(seuils) if q <= s); L[k] += np.tile(tau_table(q), M // q + 2)[:M + 1]
        L = np.cumsum(L, axis=0); nn = np.arange(M + 1); bon = (nn % 2 == 1)
        for p in facteurs(r): bon &= (nn % p != 0)
        L[:, ~bon] = 0.0
        for h in HS:
            if rad_impair(h) != r: continue
            ih = h // 2 - 1
            for k in range(K):
                x12 = cumul(Lam[n] * L[k][n + h] + L[k][n] * Lam[n + h]); aa = cumul(L[k][n] * L[k][n + h])
                pire["X"] = max(pire["X"], float(np.max(np.abs(Dn[:, ih * K + k] - x12) / (1 + np.abs(x12))))); pire["A"] = max(pire["A"], float(np.max(np.abs(Dn[:, 30 * K + ih * K + k] - aa) / (1 + np.abs(aa)))))
            v = cumul(Lam[n] * Lam[n + h] * bon[n]); pire["V"] = max(pire["V"], float(np.max(np.abs(Dn[:, 60 * K + 1 + ih] - v) / (1 + np.abs(v)))))
            Sh = S(h); k = K - 1                                              # l'identité, au plus grand seuil : V = S·X − S²·A + Σ (Λ − w)(Λ' − w')
            c = cumul((Lam[n] - Sh * L[k][n]) * (Lam[n + h] - Sh * L[k][n + h]) * bon[n])
            pire["I"] = max(pire["I"], float(np.max(np.abs(Dn[:, 60 * K + 1 + ih] - (Sh * Dn[:, ih * K + k] - Sh ** 2 * Dn[:, 30 * K + ih * K + k] + c)) / (1 + np.abs(v)))))
    psi = float(np.max(np.abs(Dn[:, 60 * K] - cumul(Lam[n]))))
    print(f"programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, 30 écarts, {G} points : écarts relatifs maximaux X {pire['X']:.1e}, A {pire['A']:.1e}, V {pire['V']:.1e} ; ψ {psi:.1e} (absolu) ; identité V = S·X − S²·A + reste : {pire['I']:.1e}")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, points=G, psi=psi, **pire)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "formule": json.dump(formule(), open("jusquou_formule.json", "w"))
    elif mode == "brut":
        r = brut(int(float(sys.argv[2])), sys.argv[3], [int(float(s)) for s in open(sys.argv[4]).read().split()], sys.argv[5])
        json.dump(r, open(f"jusquou_brut_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "mesure":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"; t0 = time.time()
        print(f"Crible jusqu'à {etiq} ({D['secondes']} s), {D['G']} points, {D['K']} seuils de conducteurs jusqu'à {D['seuils'][-1]}, bande {BANDE[0]:.0f}–{BANDE[1]:.0f}")
        nq, nc = comptes_conducteurs(D["seuils"][-1]); print(f"{nq} conducteurs impairs sans facteur carré de 3 à {D['seuils'][-1]}, qui portent {nc} caractères primitifs pairs")
        res = dict(N=D["N"], seuils=D["seuils"], secondes_crible=D["secondes"], bande=list(BANDE), blocs=NB, conducteurs=nq, caracteres_pairs=nc, fenetres=[mesure_fenetre(D, a, b) for a, b in fenetres(D)])
        print("\nLa fenêtre de la section « Plus loin » (u de 9 au bout) :"); res["large"] = mesure_fenetre(D, 9.0, float(D["U"][-1]))
        json.dump(res, open(f"jusquou_{etiq}.json", "w")); print(f"\n({time.time() - t0:.0f} s)")
    elif mode == "croise":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"
        json.dump([croise(D, sys.argv[3], a, b) for a, b in fenetres(D) + [(9.0, float(D["U"][-1]))]], open(f"jusquou_croise_{etiq}.json", "w"))
