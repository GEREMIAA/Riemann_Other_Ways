# etages.py : les étages de la musique des k-uplets de nombres premiers, pour k = 2, 3 ou 4 (section « Et les quadruplets ? »
# du README ; figure etages_quadruplets.png). Suite de jusquou.py (paires) et de jusquou_triplets.py (triplets).
#
# Pour un motif H de k membres et un ensemble A de membres gardés, crible_etages.c garde ces membres tels quels (Λ) et remplace
# les autres, ensemble, par leur densité vue jusqu'au niveau Q, sachant que les membres gardés sont premiers : pour chaque
# nombre premier p, si H occupe ν classes modulo p et A en occupe ν_A, le poids vaut −1 si p divise l'un des membres remplacés,
# (ν − ν_A)/(p − ν) sinon (p est exclu si ν = ν_A) ; on additionne les produits de ces poids sur les conducteurs q ≤ Q sans
# facteur carré, et l'on multiplie par S(H)/S(H_A). L'étage j, T_j, rassemble les ensembles A de j membres ; T_1 est la règle
# des conducteurs. Quand Q grandit, T_j tend vers C(k, j) fois le compte des k-uplets.
#
# Si l'on écrit chaque membre « presque premier + reste », e_i désignant la somme des termes qui ont exactement i restes,
# alors T_j = Σ_i C(k − i, j − i) e_i (c'est exact pour des poids qui seraient des produits ; une image pour les nôtres).
# Les prédictions « à m étages », e_1 + … + e_m, sans aucun coefficient ajusté et avec un seul niveau Q, sont donc :
#     k = 2 :  T1                                    (la règle des paires)
#     k = 3 :  T1 ;  T2 − T1                         (la règle ; les deux étages de jusquou_triplets.py)
#     k = 4 :  T1 ;  T2 − 2 T1 ;  T3 − T2 + T1
# (à l'étage zéro près, 2 S(H) · X_0, qui ne contient aucun nombre premier ; mode « mesure » avec un second fichier).
# Mesures : comme dans jusquou.py (part expliquée 1 − |E − P|² / |E|², part promise, meilleur coefficient), dans la bande
# 50–6000, sur des fenêtres de longueur 3 en u = ln x, en moyenne sur les motifs ; incertitudes par jackknife sur 20 blocs de
# fréquences.
#
# Marche à suivre (deux cœurs) :
#   gcc -O3 -march=native -fopenmp crible_etages.c -o crible_etages -lm
#   python3 etages.py poids motifs_quadruplets.txt > poids_quadruplets.txt          (les facteurs S(H)/S(H_A) ; fichier fourni)
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(5e8), 0.0005)).astype(np.int64).tofile('grille_5e+08.bin')"
#   ./crible_etages 5e8 grille_5e+08.bin seuils_quadruplets.txt poids_quadruplets.txt quad_5e+08.bin        (21 minutes ; 430 Mo)
#   ./crible_etages 3e7 grille_3e+07.bin seuils_quadruplets.txt poids_quadruplets.txt quad0_3e+07.bin 0     (4 minutes ; l'étage zéro)
#   python3 etages.py mesure quad_5e+08.bin quad0_3e+07.bin                          (écrit etages_k4_5e+08.json)
# La tranche suivante (x de 4,85·10⁸ à 9,74·10⁹), pour dix motifs sur vingt et les 30 premiers seuils, en trois passes de 40 minutes
# (grille_1e+10.bin est la grille de jusquou.py ; une passe reprise donne le même fichier qu'un calcul fait d'une traite) :
#   awk 'NR % 2 == 1' poids_quadruplets.txt > poids_quadruplets_dix.txt ; head -30 seuils_quadruplets.txt > seuils_quad30.txt
#   ./crible_etages 3570139135 grille_1e+10.bin seuils_quad30.txt poids_quadruplets_dix.txt quadh_1e+10.bin depuis=484966400
#   ./crible_etages 6660030463 grille_1e+10.bin seuils_quad30.txt poids_quadruplets_dix.txt quadh_1e+10.bin suite
#   ./crible_etages 9.75e9 grille_1e+10.bin seuils_quad30.txt poids_quadruplets_dix.txt quadh_1e+10.bin suite
#   python3 etages.py mesure quadh_1e+10.bin                                              (écrit etages_k4_1e+10.json)
#   python3 etages.py mesure quad_5e+08.bin - motifs=poids_quadruplets_dix.txt nom=dix    (les mêmes dix motifs, tranches précédentes)
# Contrôles :
#   ./crible_etages 1e5 grille_1e+05.bin seuils_essai.txt poids_quadruplets.txt q_1e+05.bin, puis
#   python3 etages.py brut 1e5 q_1e+05.bin seuils_essai.txt grille_1e+05.bin poids_quadruplets.txt      (force brute, tous les étages)
#   ./crible_etages 1e5 grille_1e+05.bin seuils_essai.txt poids_quadruplets.txt q0_1e+05.bin 0, puis
#   python3 etages.py brut0 1e5 q0_1e+05.bin seuils_essai.txt grille_1e+05.bin poids_quadruplets.txt    (force brute, étage zéro)
#   python3 etages.py poids motifs_triplets.txt 3 > poids_triplets.txt ; ./crible_etages 3e7 grille_3e+07.bin seuils_conducteurs.txt
#       poids_triplets.txt t_3e+07.bin ; python3 etages.py croise3 t_3e+07.bin trip_1e+09.bin e2_1e+09.bin
#                                                                    (les triplets, contre les deux programmes de jusquou_triplets.py)
# Les grilles doivent être dans le même dossier que les fichiers des cribles. Sorties : etages.txt.
import sys, os, json, math, time
import numpy as np
from caracteres import facteurs, mobius
from musique_des_jumeaux import BANDE
from musique_des_triplets import serie_singuliere
from musique_plus_loin import Bande
from jusquou import lisse, fenetres, blocs, NB
from jusquou_triplets import stats, crible_lambda

def lire_motifs(nom):
    return [tuple(int(v) for v in l.split()) for l in open(nom) if len(l.split()) >= 2 and all(c.lstrip("-").isdigit() for c in l.split())]

def poids(H):
    """les facteurs S(H)/S(H_A) pour A = 1 … 2^k − 2 (le bit i de A : le membre i est gardé) ; S d'un seul membre vaut 1"""
    k = len(H); SH = serie_singuliere(H)
    return [SH / (serie_singuliere(tuple(H[i] for i in range(k) if A >> i & 1)) if bin(A).count("1") > 1 else 1.0) for A in range(1, 2 ** k - 1)]

def lire_poids(nom):
    out = []
    for l in open(nom):
        v = l.split()
        if v: k = int(v[0]); out.append((tuple(int(a) for a in v[1:1 + k]), [float(a) for a in v[1 + k:]]))
    return out

def lire(nom, grille=None, garde=None):
    meta = {}
    for l in open(nom + ".txt"):
        c, *v = l.split(); meta[c] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; motifs = [tuple(int(a) for a in v.split(",")) for v in meta["motifs"]]
    K = len(seuils); NP = len(motifs); k = int(meta["k"][0]); zero = meta["etage"][0] == "0"; assert nv == (NP * K if zero else NP * (k - 1) * K + NP + 1)
    i0 = int(meta.get("premier_point", ["0"])[0])                                # le fichier peut ne commencer qu'au point i0 de la grille (option depuis=)
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, nv)); U = math.log(1e3) + 0.0005 * (i0 + np.arange(G))
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[i0:i0 + G].astype(float); assert len(X) == G
    if garde is not None:                                                        # ne garder que certains motifs (une liste de k-uplets)
        idx = [motifs.index(H) for H in garde]; nb = K if zero else (k - 1) * K
        cols = np.concatenate([np.arange(i * nb, (i + 1) * nb) for i in idx] + ([] if zero else [NP * nb + np.array(idx), [NP * nb + NP]]))
        A = np.array(A)[:, cols]; motifs = [motifs[i] for i in idx]; NP = len(idx)
    return dict(A=A, G=G, K=K, NP=NP, k=k, zero=zero, seuils=seuils, motifs=motifs, U=U, X=X, N=int(meta["N"][0]), SH=np.array([serie_singuliere(H) for H in motifs]), secondes=int(meta["secondes"][0]))

def brut(N, nom, seuils, grille, fichier):
    """tous les étages du programme C contre la force brute : pour chaque ensemble A de membres gardés et chaque occurrence
    (tous les membres de A premiers), le poids des membres remplacés est recalculé conducteur par conducteur, Π_{p | q} τ_p"""
    K = len(seuils); QMAX = seuils[-1]; Lam = crible_lambda(N + 64); P = lire_poids(fichier); NP = len(P); k = len(P[0][0]); FULL = 2 ** k - 1
    qs = [(q, facteurs(q), next(i for i, s in enumerate(seuils) if q <= s)) for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == NP * (k - 1) * K + NP + 1
    n = np.arange(1, N + 1, 2); pire = [0.0] * (k - 1); pv = 0.0
    for ip, (H, w) in enumerate(P):
        tot = np.zeros((k - 1, G, K))
        for A in range(1, FULL):
            gardes = [i for i in range(k) if A >> i & 1]; rempl = [i for i in range(k) if not A >> i & 1]
            ll = np.prod([Lam[n + H[i]] for i in gardes], axis=0); occ = np.nonzero(ll)[0]; no = n[occ]; inc = np.zeros((K, len(occ))); inc[0] = 1.0; tau = {}
            def tau_p(p):
                if p not in tau:
                    nu = len({h % p for h in H}); nuA = len({H[i] % p for i in gardes})
                    tau[p] = None if nu == nuA else np.where(np.any([(no + H[r]) % p == 0 for r in rempl], axis=0), -1.0, (nu - nuA) / (p - nu))
                return tau[p]
            for q, fq, kq in qs:
                t = [tau_p(p) for p in fq]
                if any(v is None for v in t): continue
                inc[kq] += np.prod(t, axis=0)
            c = np.concatenate([np.zeros((K, 1)), np.cumsum(np.cumsum(inc, axis=0) * ll[occ][None, :], axis=1)], axis=1)      # cumul sur les seuils, puis sur n
            tot[len(gardes) - 1] += w[A - 1] * c[:, np.searchsorted(no, X, side="right")].T
        for j in range(k - 1):
            b = (ip * (k - 1) + j) * K; pire[j] = max(pire[j], float(np.max(np.abs(Dn[:, b:b + K] - tot[j]) / (1 + np.abs(tot[j])))))
        v = np.concatenate([[0.0], np.cumsum(np.prod([Lam[n + h] for h in H], axis=0))])[(X + 1) // 2]; pv = max(pv, float(np.max(np.abs(Dn[:, NP * (k - 1) * K + ip] - v) / (1 + np.abs(v)))))
    print(f"k = {k}, programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écarts relatifs maximaux " + ", ".join(f"étage {j + 1} : {pire[j]:.1e}" for j in range(k - 1)) + f", V : {pv:.1e}")
    return dict(N=N, k=k, conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, etages=pire, V=pv)

def brut0(N, nom, seuils, grille, fichier):
    """l'étage 0 contre la force brute : Π_{p | q} τ_p pour tous les entiers impairs, τ_p = −1 si p divise l'un des membres, ν/(p − ν) sinon"""
    K = len(seuils); QMAX = seuils[-1]; P = lire_poids(fichier); NP = len(P)
    qs = [(q, facteurs(q), next(i for i, s in enumerate(seuils) if q <= s)) for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X)
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, -1); assert Dn.shape[1] == NP * K
    n = np.arange(1, N + 1, 2); pire = 0.0
    for ip, (H, _) in enumerate(P):
        inc = np.zeros((K, len(n))); inc[0] = 1.0; tau = {}
        for q, fq, kq in qs:
            for p in fq:
                if p not in tau: nu = len({h % p for h in H}); tau[p] = np.where(np.any([(n + h) % p == 0 for h in H], axis=0), -1.0, nu / (p - nu))
            inc[kq] += np.prod([tau[p] for p in fq], axis=0)
        c = np.cumsum(np.concatenate([np.zeros((K, 1)), np.cumsum(inc, axis=1)], axis=1)[:, (X + 1) // 2], axis=0).T
        pire = max(pire, float(np.max(np.abs(Dn[:, ip * K:(ip + 1) * K] - c) / (1 + np.abs(c)))))
    print(f"k = {len(P[0][0])}, étage 0, programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écart relatif maximal {pire:.1e}")
    return dict(N=N, k=len(P[0][0]), conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, X0=pire)

def croise3(nom, nom1, nom2):
    """les triplets : crible_etages.c contre crible_conducteurs_triplets.c (étage 1) et crible_etages_triplets.c (étage 2)"""
    import jusquou_triplets as jt
    D = lire(nom); D1 = jt.lire(nom1); D2 = jt.lire_etage(nom2); G = D["G"]; K = D["K"]; NP = D["NP"]
    assert D["k"] == 3 and D1["motifs"] == D["motifs"] and D2["motifs"] == D["motifs"] and D1["seuils"] == D["seuils"] and D2["seuils"] == D["seuils"] and np.array_equal(D1["X"][:G], D["X"])
    A = np.array(D["A"]).reshape(G, -1); X = A[:, :NP * 2 * K].reshape(G, NP, 2, K); A1 = np.array(D1["A"][:G]); A2 = np.array(D2["A"][:G])
    t1 = D["SH"][None, :, None] * A1[:, :NP * K].reshape(G, NP, K); t2 = A2[:, :NP * K].reshape(G, NP, K)
    e1 = float(np.max(np.abs(X[:, :, 0] - t1) / (1 + np.abs(t1)))); e2 = float(np.max(np.abs(X[:, :, 1] - t2) / (1 + np.abs(t2)))); ev = float(np.max(np.abs(A[:, NP * 2 * K:NP * 2 * K + NP] - A1[:, NP * K + 1:]) / (1 + np.abs(A1[:, NP * K + 1:]))))
    print(f"triplets jusqu'à {D['N']:.3g}, {NP} motifs, {K} seuils jusqu'à {D['seuils'][-1]}, {G} points : écarts relatifs maximaux avec les programmes des triplets : étage 1 {e1:.1e}, étage 2 {e2:.1e} (les facteurs S(H)/S(h) y sont calculés autrement, à 10⁻⁸ près), V {ev:.1e}")
    return dict(N=D["N"], motifs=NP, etage1=e1, etage2=e2, V=ev)

def combinaisons(k):
    """coefficients c[m][j] des prédictions à m étages, e_1 + … + e_m = Σ_j c[m][j] T_j (j = 1 … m)"""
    return {m: {j: sum((-1) ** (i - j) * math.comb(k - j, i - j) for i in range(j, m + 1)) for j in range(1, m + 1)} for m in range(1, k)}

def mesure_fenetre(D, D0, u0, u1, bavard=True):
    k = D["k"]; K = D["K"]; NP = D["NP"]; SH = D["SH"]; m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; B = Bande(u, u0, u1); bl = blocs(B); x = D["X"][m]; rx = np.sqrt(x)
    A = np.array(D["A"][m]); Xj = A[:, :NP * (k - 1) * K].reshape(-1, NP, k - 1, K); V = A[:, NP * (k - 1) * K:NP * (k - 1) * K + NP]
    Y = B(lisse(u, ((V - SH[None, :] * x[:, None]) / rx[:, None]).T)); f = lambda Z: B(lisse(u, Z.reshape(NP * K, -1))).reshape(NP, K, -1)
    T = {j: f(np.transpose((Xj[:, :, j - 1, :] - math.comb(k, j) * SH[None, :, None] * x[:, None, None]) / rx[:, None, None], (1, 2, 0))) for j in range(1, k)}      # T_j, de moyenne C(k, j) S(H) x
    co = combinaisons(k); pred = {m_: sum(c * T[j] for j, c in co[m_].items()) for m_ in co}; um = 0.5 * (u0 + u1)
    res = dict(u0=u0, u1=u1, x0=float(x[0]), x1=float(x[-1]), seuils=D["seuils"], rho=[math.log(q) / um for q in D["seuils"]], racine=math.exp(um / k))
    avec0 = D0 is not None and D0["G"] >= int(np.nonzero(m)[0][-1]) + 1
    if avec0:
        assert D0["seuils"] == D["seuils"] and D0["motifs"] == D["motifs"]
        T0 = f(np.transpose(SH[None, :, None] * (2 * np.array(D0["A"][m[:D0["G"]]]).reshape(-1, NP, K) - x[:, None, None]) / rx[:, None, None], (1, 2, 0)))      # 2 S(H) · X_0, de moyenne S(H) x
        pred["zero"] = T0; pred["tout"] = sum((-1) ** (k - 1 - j) * T[j] for j in range(1, k)) + (-1) ** (k - 1) * T0                                       # Σ_j (−1)^(k−1−j) T_j : tend vers la musique
    for nom, Pm in pred.items():
        st = [stats(Y, Pm[:, q], bl) for q in range(K)]
        for c in st[0]: res[f"{nom}_{c}"] = [s[c] for s in st]
    fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); res["sous_bandes"] = []; Dm = pred[k - 1]
    for g0, g1 in ((50, 200), (200, 800), (800, 2500), (2500, 6000)):
        s_ = (fr2 >= g0) & (fr2 < g1); y = Y[:, None, s_]; res["sous_bandes"].append(dict(bande=[g0, g1], part=np.mean(1 - np.sum((y - Dm[:, :, s_]) ** 2, axis=2) / np.sum(y * y, axis=2), axis=0).tolist()))
    res["plus_haut_coef"] = stats(Y, T[k - 1][:, -1], bl)["coef"]; res["plus_haut_corr2"] = stats(Y, T[k - 1][:, -1], bl)["corr2"]
    if bavard:
        noms = {1: "règle (T1)", 2: "deux étages", 3: "trois étages"}
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g} ; x^(1/{k}) au milieu de la fenêtre : {res['racine']:.0f}")
        print("    q ≤     ln q / ln x  " + "".join(f"{noms[m_]:>18}" for m_ in co) + "    coefficient    promis" + ("    avec l'étage zéro   |T0|²/|E|²" if avec0 else ""))
        for q in range(K):
            print(f"  {D['seuils'][q]:>8}     {res['rho'][q]:5.3f}   " + "".join(f"   {100 * res[f'{m_}_part'][q]:6.1f} ± {100 * res[f'{m_}_err_part'][q]:4.1f} %" for m_ in co)
                  + f"    {res[f'{k - 1}_coef'][q]:.3f} ± {res[f'{k - 1}_err_coef'][q]:.3f}  {100 * res[f'{k - 1}_promis'][q]:6.1f} %" + (f"      {100 * res['tout_part'][q]:6.1f} ± {100 * res['tout_err_part'][q]:4.1f} %    {100 * res['zero_promis'][q]:7.3f} %" if avec0 else ""))
        for m_ in co:
            q = int(np.argmax(res[f"{m_}_part"]))
            print(f"  maximum, {noms[m_]} : {100 * res[f'{m_}_part'][q]:.1f} ± {100 * res[f'{m_}_err_part'][q]:.1f} % pour q ≤ {D['seuils'][q]} (ln q / ln x = {res['rho'][q]:.3f}, coefficient {res[f'{m_}_coef'][q]:.3f}, promis {100 * res[f'{m_}_promis'][q]:.0f} %) ; pour q = 1 : {100 * res[f'{m_}_part'][0]:.1f} % (coefficient {res[f'{m_}_coef'][0]:.3f} ± {res[f'{m_}_err_coef'][0]:.3f})")
        print(f"  {noms[k - 1]}, par sous-bande de fréquences : " + " ; ".join(f"γ de {b['bande'][0]} à {b['bande'][1]} : {100 * max(b['part']):.1f} % (q ≤ {D['seuils'][int(np.argmax(b['part']))]})" for b in res["sous_bandes"]))
        print(f"  au plus grand seuil, l'étage {k - 1} seul : meilleur coefficient {res['plus_haut_coef']:.3f}, ressemblance {100 * res['plus_haut_corr2']:.2f} % (1/{k} et 100 % si chaque {k}-uplet y est compté {k} fois)")
    return {str(c): v for c, v in res.items()}

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "poids":
        for H in lire_motifs(sys.argv[2]):                                    # un second argument : ne garder que les motifs de k membres
            if len(sys.argv) < 4 or len(H) == int(sys.argv[3]): print(len(H), *H, *[repr(w) for w in poids(H)])
    elif mode in ("brut", "brut0"):
        r = (brut if mode == "brut" else brut0)(int(float(sys.argv[2])), sys.argv[3], [int(float(s)) for s in open(sys.argv[4]).read().split()], sys.argv[5], sys.argv[6])
        json.dump(r, open(f"etages_{mode}_k{r['k']}_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "croise3": json.dump(croise3(*sys.argv[2:5]), open("etages_croise3.json", "w"))
    elif mode == "mesure":                                                       # mesure fichier.bin [fichier0.bin | -] [motifs=fichier] [nom=suffixe]
        opt = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a); autres = [a for a in sys.argv[3:] if "=" not in a and a != "-"]
        garde = [H for H, _ in lire_poids(opt["motifs"])] if "motifs" in opt else None
        D = lire(sys.argv[2], garde=garde); D0 = lire(autres[0], garde=garde) if autres else None; etiq = f"{float(D['N']):.0e}" + ("_" + opt["nom"] if "nom" in opt else "")
        print(f"Les étages des {D['k']}-uplets : crible de {D['X'][0]:.3g} à {D['X'][-1]:.3g} ({D['secondes']} s), {D['G']} points, {D['NP']} motifs, {D['K']} seuils de conducteurs jusqu'à {D['seuils'][-1]}, bande {BANDE[0]:.0f}–{BANDE[1]:.0f}" + (f" ; étage zéro jusqu'à {D0['N']:.3g} ({D0['secondes']} s)" if D0 else ""))
        json.dump(dict(N=D["N"], k=D["k"], N0=D0["N"] if D0 else None, seuils=D["seuils"], motifs=[list(H) for H in D["motifs"]], secondes=D["secondes"], secondes0=D0["secondes"] if D0 else None, fenetres=[mesure_fenetre(D, D0, a, b) for a, b in fenetres(D) if a >= D["U"][0] - 1e-3]), open(f"etages_k{D['k']}_{etiq}.json", "w"))
