# carte.py : la carte de la musique des paires, et la géométrie de l'échelle (section « La carte des conducteurs » du README ; figure carte_conducteurs.png)
#
# Pour les paires (p, p + h), le « presque Λ » de niveau Q est w_Q = S(h) · L_Q (crible_conducteurs.c). On découpe L en tranches de
# conducteurs : D_0 = L_1, D_k = L_{Q_k} − L_{Q_{k−1}} pour les seuils 1, 4, 8, …, 2²⁴ (la tranche ]1, 4] ne contient que q = 3, les
# suivantes sont des octaves), et on appelle « reste » ce qui manque : Λ − w_{2²⁴}. Le produit Λ(n) Λ(n + h) se range alors dans
# un tableau de 25 × 25 cases : une par couple (tranche du membre de gauche, tranche du membre de droite). carte_paires.c relève
# la somme de chaque case sur une grille de x ; ce programme en tire la musique de chaque case (dans la bande de fréquences de
# l'article, sur des fenêtres de u = ln x, en moyenne sur les 30 écarts), puis :
#   la carte    la contribution de chaque case à la musique, ⟨case, E⟩ / |E|² (la somme des cases vaut exactement 100 %), et sa
#               puissance |case|² / |E|² ;
#   la lecture  la règle des conducteurs q ≤ Q_j lit une fois les cases dont une seule tranche est ≤ j (le « L »), deux fois le
#               carré des deux tranches ≤ j (c'est le terme a = w w'), jamais le coin des deux tranches > j (c'est c = R R').
#               On compare la part expliquée par la règle, 1 − |c − a|² / |E|², à la contribution des cases lues une fois ;
#   les bords   |c|² décroît comme (A − θ)² et |a|² croît comme (θ − c/2)², avec θ = ln Q / ln x : les aires d'un carré et d'un
#               triangle dans une région remplie uniformément, {θ₁, θ₂ ≤ A, θ₁ + θ₂ ≥ c}. On ajuste A et c (deux droites).
# Mode « echelle » : la même géométrie en dimension 2, 3 et 4, sans rien ajuster d'autre. Une cellule = un niveau θ_i par membre ;
# la musique est répartie uniformément sur {θ_i ≤ A, Σ θ_i ≥ c}, et sur les strates où certains membres sont au niveau 1 (θ = 0),
# dont on prend le poids dans les mesures faites au niveau Q = 1 ; l'étage T_j (j membres gardés, les autres remplacés ensemble
# par leur densité de niveau Q) lit les cellules où la somme des niveaux des membres remplacés est ≤ θ. La part expliquée par un
# assemblage d'étages est 1 − moyenne de (lectures − 1)². On compare aux courbes mesurées dans les sections précédentes.
# Mode « limite » : la géométrie idéale (A = c = 1, sans strates) : 2/3 pour les paires, exactement.
#
# Marche à suivre (durées sur deux cœurs) :
#   gcc -O3 -march=native -fopenmp carte_paires.c -o carte_paires -lm
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(1e10), 0.0005)).astype(np.int64).tofile('grille_1e+10.bin')"
#   ./carte_paires 4999872511 grille_1e+10.bin seuils_carte.txt carte_1e+10.bin        (première moitié : 55 minutes, 2,3 Go de mémoire)
#   ./carte_paires 1e10 grille_1e+10.bin seuils_carte.txt carte_1e+10.bin suite        (seconde moitié : autant ; fichier de 2,5 Go)
#   python3 carte.py mesure carte_1e+10.bin                         (une demi-minute ; écrit carte_1e+10.json)
#   python3 carte.py croise carte_1e+10.bin jusquou_1e+10.json      (la règle relue sur la carte contre celle de jusquou.py)
#   python3 carte.py limite
#   python3 carte.py echelle carte_1e+10.json jusquou_1e+10.json jusquou_triplets_etages_1e+09.json etages_k4_5e+08.json etages_k4_1e+10.json
#                                                                   (les quatre derniers fichiers sont écrits par jusquou.py,
#                                                                    jusquou_triplets.py et etages.py : sections précédentes)
# Contrôles du programme C (les grilles se fabriquent comme ci-dessus, en remplaçant 1e10 par 1e5, 3e4 ou 2000) :
#   ./carte_paires 1e5 grille_1e+05.bin seuils_essai_carte.txt essai_1e+05.bin
#   python3 carte.py brut 1e5 essai_1e+05.bin seuils_essai_carte.txt grille_1e+05.bin        (force brute, tables T_q classe par classe)
#   ./carte_paires 2000 grille_2e+03.bin seuils_carte.txt essai_2e+03.bin
#   python3 carte.py brut_grand 2000 essai_2e+03.bin seuils_carte.txt grille_2e+03.bin       (les 6,8 millions de conducteurs jusqu'à
#                                                                                             2²⁴, énumérés un à un : 4 minutes)
# Les grilles doivent être dans le dossier des fichiers du crible. Sorties de tous ces programmes : carte.txt.
import sys, os, json, math, time, itertools
import numpy as np
from caracteres import facteurs, mobius
from musique_des_jumeaux import S, BANDE
from musique_plus_loin import Bande
from jusquou import lisse, blocs, fenetres, mesure_fenetre, tau_table, rad_impair, NB

SOUS_BANDES = ((50, 200), (200, 800), (800, 2500), (2500, 6000))

# ------------------------------------------------------------------------------------------------ lecture du crible
def lire(nom, grille=None):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; HS = [int(v) for v in meta["ecarts"]]
    K = len(seuils); nvg = K * (K + 1) // 2 + K + 1; assert nv == len(HS) * nvg and len(HS) == 30; p0 = int(meta["premier_point"][0])
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, len(HS), nvg)); U = math.log(1e3) + 0.0005 * (p0 + np.arange(G))
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[p0:p0 + G].astype(float); assert len(X) == G
    return dict(A=A, G=G, K=K, seuils=seuils, HS=HS, U=U, X=X, N=int(meta["N"][0]), Sh=np.array([S(h) for h in HS]), secondes=int(meta["secondes"][0]))

def cases_ecart(D, A, x, ih):
    """les cases d'un écart, symétrisées, divisées par √x : tableau (K + 1, K + 1, points) rempli pour k ≤ l (l'indice K est le reste) ;
    puis E, la musique (une fois retirée la loi de Hardy–Littlewood) ; et Σ Λ(n) Λ(n + h) / √x, dont les cases sont le découpage exact"""
    K = D["K"]; Sh = D["Sh"][ih]; C = np.zeros((K + 1, K + 1, len(x))); j = 0
    for k in range(K):
        for l in range(k, K): C[k, l] = Sh ** 2 * A[:, j]; j += 1
    Us = Sh * A[:, j:j + K].T; V = A[:, j + K]
    col = C[:K, :K].sum(axis=0) + C[:K, :K].sum(axis=1)                    # Σ_k (P_kl + P_lk) : le triangle rangé, colonne l plus ligne l
    C[:K, K] = Us - col; C[K, K] = V - Us.sum(axis=0) + C[:K, :K].sum(axis=(0, 1))
    r = np.sqrt(x)
    return C / r, (V - Sh * x) / r, V / r

def signaux_regle(D, m):
    """E, la règle P_j et le terme négligé a_j relus sur la carte, au format de jusquou.py : X_j = Σ_{l ≤ j} U_l, A_j = Σ_{k, l ≤ j} P_kl"""
    A = np.array(D["A"][m]); K = D["K"]; x = D["X"][m]; r = np.sqrt(x); Sh = D["Sh"]; nt = K * (K + 1) // 2
    Xc = np.cumsum(A[:, :, nt:nt + K], axis=2); V = A[:, :, nt + K]; iu = np.triu_indices(K); Ac = np.zeros((len(x), 30, K))
    for j in range(K): Ac[:, :, j] = A[:, :, :nt][:, :, iu[1] <= j].sum(axis=2)
    E = ((V - Sh[None, :] * x[:, None]) / r[:, None]).T
    P = np.transpose(Sh[None, :, None] * (Xc - 2 * x[:, None, None]) / r[:, None, None], (1, 2, 0))
    a = np.transpose(Sh[None, :, None] ** 2 * Ac / r[:, None, None], (1, 2, 0))
    return E, P, a

# ------------------------------------------------------------------------------------------------ la carte d'une fenêtre
def droite(th, y, lo=0.05, hi=0.5):
    """droite des moindres carrés de √y contre θ, sur les niveaux où lo ≤ y ≤ hi : rend (pente, zéro, nombre de points)"""
    s = (y >= lo) & (y <= hi)
    if s.sum() < 3: return float("nan"), float("nan"), int(s.sum())
    p, q = np.polyfit(th[s], np.sqrt(y[s]), 1)
    return float(p), float(-q / p), int(s.sum())

def bords(th, a2, c2):
    """A : le niveau où √|c|² s'annule ; c : deux fois celui où √|a|² s'annule ; les deux pentes au carré ; le minimum de la somme des deux paraboles"""
    pc, A, nc = droite(th, c2); pa, t0, na = droite(th, a2)
    ts = (pc ** 2 * A + pa ** 2 * t0) / (pc ** 2 + pa ** 2); mini = pc ** 2 * pa ** 2 * (A - t0) ** 2 / (pc ** 2 + pa ** 2)
    return dict(A=A, c=2 * t0, pente_c2=pc ** 2, pente_a2=pa ** 2, points_c=nc, points_a=na, theta_min=float(ts), minimum=float(mini))

def carte_fenetre(D, u0, u1, bavard=True):
    m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; x = D["X"][m]; B = Bande(u, u0, u1); K = D["K"]; K1 = K + 1; nh = len(D["HS"]); bl = blocs(B)
    Am = np.array(D["A"][m]); iu = np.triu_indices(K1); nc = len(iu[0]); um = 0.5 * (u0 + u1)
    fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); masques = [np.ones(len(fr2), bool)] + [(fr2 >= g0) & (fr2 < g1) for g0, g1 in SOUS_BANDES]
    # produits scalaires par écart et par bloc de fréquences : cases ; puis, pour chaque niveau j et chaque (sous-)bande, a_j (carré), c_j (coin) et E
    cY = np.zeros((nh, nc, NB)); cc = np.zeros((nh, nc, NB)); YY = np.zeros((nh, NB)); nb = len(masques)
    R = {k: np.zeros((nb, nh, K, NB)) for k in ("aa", "cc", "ac", "aY", "cY")}; YYb = np.zeros((nb, nh, NB)); defaut = 0.0; defaut_E = 0.0
    for ih in range(nh):
        C, E, Vr = cases_ecart(D, Am[:, ih, :], x, ih); Y = B(lisse(u, E[None, :]))[0]; Cf = B(lisse(u, C[iu[0], iu[1]])); tot = B(lisse(u, Vr[None, :]))[0]
        defaut = max(defaut, float(np.max(np.abs(Cf.sum(axis=0) - tot)) / np.max(np.abs(tot)))); defaut_E = max(defaut_E, float(np.max(np.abs(Cf.sum(axis=0) - Y)) / np.max(np.abs(Y))))
        F = np.zeros((K1, K1, Cf.shape[1])); F[iu[0], iu[1]] = Cf
        a = np.cumsum(np.array([F[:j + 1, j].sum(axis=0) for j in range(K)]), axis=0)                    # carré des deux tranches ≤ j
        c = Y[None, :] - np.cumsum(np.array([F[j, j:].sum(axis=0) for j in range(K)]), axis=0)          # coin des deux tranches > j
        for b in range(NB):
            s = bl == b; cY[ih, :, b] = Cf[:, s] @ Y[s]; cc[ih, :, b] = np.sum(Cf[:, s] ** 2, axis=1); YY[ih, b] = Y[s] @ Y[s]
            for i, mq in enumerate(masques):
                t = s & mq; R["aa"][i, ih, :, b] = np.sum(a[:, t] ** 2, axis=1); R["cc"][i, ih, :, b] = np.sum(c[:, t] ** 2, axis=1); R["ac"][i, ih, :, b] = np.sum(a[:, t] * c[:, t], axis=1)
                R["aY"][i, ih, :, b] = a[:, t] @ Y[t]; R["cY"][i, ih, :, b] = c[:, t] @ Y[t]; YYb[i, ih, b] = Y[t] @ Y[t]
    th = np.array([math.log(q) / um for q in D["seuils"]])
    def derive(sans=None):
        g = (lambda v: v.sum(axis=-1)) if sans is None else (lambda v: v.sum(axis=-1) - v[..., sans])
        yy = g(YY); o = dict(contrib=np.mean(g(cY) / yy[:, None], axis=0), puissance=np.mean(g(cc) / yy[:, None], axis=0)); yb = g(YYb)
        for k in R: o[k] = np.mean(g(R[k]) / yb[:, :, None], axis=1)                                 # (bandes, K)
        o["regle"] = 1 - o["aa"] - o["cc"] + 2 * o["ac"]; o["L"] = 1 - o["aY"] - o["cY"]
        o["bords"] = [bords(th, o["aa"][i], o["cc"][i]) for i in range(nb)]
        for i in range(nb): o["bords"][i]["axes"] = float(o["regle"][i, 0])
        return o
    moy = derive(); jk = [derive(b) for b in range(NB)]
    def err(f):
        v = np.array([f(j) for j in jk]); return np.sqrt((NB - 1) / NB * np.sum((v - v.mean(axis=0)) ** 2, axis=0))
    plein = lambda v: (lambda Mx: np.where(np.eye(K1, dtype=bool), Mx, Mx / 2))(np.array([[v[np.flatnonzero((iu[0] == min(k, l)) & (iu[1] == max(k, l)))[0]] for l in range(K1)] for k in range(K1)]))
    bd = moy["bords"][0]; ebd = {k: float(err(lambda j: j["bords"][0][k])) for k in ("A", "c", "pente_c2", "pente_a2", "theta_min", "minimum")}
    # densité : contribution par unité d'aire (en unités de θ), loin des bords ; à comparer à celle d'un remplissage uniforme de {θ ≤ A, θ₁ + θ₂ ≥ c}
    lq = np.log(np.array(D["seuils"], float)); centre = np.concatenate([[0.0], (lq[:-1] + lq[1:]) / 2]) / um; large = np.concatenate([[1.0], np.diff(lq)]) / um
    Mc = plein(moy["contrib"]); Me = plein(err(lambda j: j["contrib"])); dens = []
    for k in range(2, K):
        for l in range(k + 1, K):
            if centre[k] + centre[l] >= bd["c"] + 0.1 and centre[l] <= bd["A"] - 0.1: dens.append((Mc[k, l] / (large[k] * large[l]), Me[k, l] / (large[k] * large[l])))
    dens = np.array(dens) if dens else np.zeros((0, 2)); aire = bd["A"] ** 2 - bd["c"] ** 2 / 2; f = bd["axes"]
    res = dict(u0=u0, u1=u1, points=int(m.sum()), x0=float(x[0]), x1=float(x[-1]), seuils=D["seuils"], theta=th.tolist(), defaut_somme=defaut, defaut_musique=defaut_E,
               contrib=Mc.tolist(), err_contrib=Me.tolist(), puissance=plein(moy["puissance"]).tolist(), somme_puissances=float(moy["puissance"].sum()),
               regle=moy["regle"][0].tolist(), err_regle=err(lambda j: j["regle"][0]).tolist(), a2=moy["aa"][0].tolist(), c2=moy["cc"][0].tolist(), ac=moy["ac"][0].tolist(),
               contrib_carre=moy["aY"][0].tolist(), contrib_coin=moy["cY"][0].tolist(), contrib_L=moy["L"][0].tolist(), err_contrib_L=err(lambda j: j["L"][0]).tolist(),
               bords=bd, err_bords=ebd, aire=aire, densite_uniforme=(1 - f) / aire, densite_moyenne=float(dens[:, 0].mean()) if len(dens) else None,
               densite_ecart_type=float(dens[:, 0].std()) if len(dens) else None, densite_erreur_typique=float(np.median(dens[:, 1])) if len(dens) else None, densite_cases=len(dens),
               sous_bandes=[dict(bande=list(SOUS_BANDES[i - 1]), regle=moy["regle"][i].tolist(), **moy["bords"][i]) for i in range(1, nb)])
    if bavard:
        kmax = int(np.argmax(res["regle"]))
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g}, {res['points']} points ; la somme des cases redonne Σ Λ(n) Λ(n + h) à {defaut:.0e} près (et la musique, où x est arrondi à l'entier, à {defaut_E:.0e} près)")
        print(f"  somme des contributions : {100 * Mc.sum():.2f} % ; somme des puissances des cases : {100 * res['somme_puissances']:.1f} %")
        print("  la carte : contribution de chaque case à la musique, en % (case = tranche du premier membre × tranche du second ; tableau symétrique, moitié supérieure)")
        noms = ["1", "3"] + [f"≤2^{int(round(math.log2(q)))}" for q in D["seuils"][2:]] + ["reste"]
        print("            " + " ".join(f"{n:>6}" for n in noms))
        for k in range(K1): print(f"    {noms[k]:>6}  " + " ".join((f"{100 * Mc[k, l] * (1 if k == l else 2):6.2f}" if l >= k else "      ") for l in range(K1)))
        print("  (hors diagonale : la case et sa symétrique ensemble ; incertitude médiane d'une case : " + f"{100 * float(np.median(Me[iu]) * 2):.2f} %)")
        print("  la lecture de la règle, niveau par niveau :")
        print("     q ≤      θ = ln q / ln x    règle seule     cases lues une fois    |a|² (carré)   sa contribution    |c|² (coin)   sa contribution    2⟨a, c⟩")
        for j, q in enumerate(D["seuils"]):
            print(f"  {q:>9}      {th[j]:5.3f}        {100 * res['regle'][j]:6.1f} ± {100 * res['err_regle'][j]:3.1f} %      {100 * res['contrib_L'][j]:6.1f} ± {100 * res['err_contrib_L'][j]:3.1f} %       {100 * res['a2'][j]:6.1f} %        {100 * res['contrib_carre'][j]:6.1f} %         {100 * res['c2'][j]:6.1f} %        {100 * res['contrib_coin'][j]:6.1f} %        {200 * res['ac'][j]:5.1f} %")
        print(f"  maximum de la règle : {100 * res['regle'][kmax]:.1f} ± {100 * res['err_regle'][kmax]:.1f} % pour q ≤ {D['seuils'][kmax]} (θ = {th[kmax]:.3f}) ; cases lues une fois : {100 * res['contrib_L'][kmax]:.1f} %")
        print(f"  les bords : √|c|² s'annule en A = {bd['A']:.3f} ± {ebd['A']:.3f} ({bd['points_c']} niveaux) ; √|a|² s'annule en c/2, c = {bd['c']:.3f} ± {ebd['c']:.3f} ({bd['points_a']} niveaux)")
        print(f"     soit q ≤ x / {math.exp((1 - bd['A']) * um):.1f} et q₁ q₂ ≥ x / {math.exp((1 - bd['c']) * um):.0f} (x au milieu de la fenêtre) ; pentes au carré : {bd['pente_c2']:.2f} et {bd['pente_a2']:.2f} (rapport {bd['pente_a2'] / bd['pente_c2']:.2f} ; aires : 2)")
        print(f"     somme des deux paraboles : minimum {100 * bd['minimum']:.1f} ± {100 * ebd['minimum']:.1f} % en θ = {bd['theta_min']:.3f}, soit une part expliquée de {100 * (1 - bd['minimum']):.1f} % ; (A + c) / 3 = {(bd['A'] + bd['c']) / 3:.3f}")
        if len(dens): print(f"     densité loin des bords ({len(dens)} cases) : {res['densite_moyenne']:.2f} en moyenne, écart-type {res['densite_ecart_type']:.2f} (incertitude médiane d'une case : {res['densite_erreur_typique']:.2f}) ; remplissage uniforme : (1 − axes) / (A² − c²/2) = {res['densite_uniforme']:.2f}")
        print("  par sous-bande de fréquences : le bord du bas suit la fréquence")
        for sb in res["sous_bandes"]:
            k2 = int(np.argmax(sb["regle"])); print(f"     γ de {sb['bande'][0]:>4} à {sb['bande'][1]:>4} : A = {sb['A']:.3f}, c = {sb['c']:.3f} (q₁ q₂ ≥ x / {math.exp((1 - sb['c']) * um):.0f}) ; maximum de la règle {100 * sb['regle'][k2]:.1f} % en θ = {th[k2]:.3f} ; (A + c) / 3 = {(sb['A'] + sb['c']) / 3:.3f}")
    return res

# ------------------------------------------------------------------------------------------------ la géométrie
def lectures(a, th):
    """N_j : nombre de façons de choisir k − j membres remplacés dont les niveaux ont une somme ≤ θ (l'étage T_j lit la cellule N_j fois)"""
    k = a.shape[1]
    return {j: sum((a[:, list(Bq)].sum(axis=1) <= th + 1e-12).astype(float) for Bq in itertools.combinations(range(k), k - j)) for j in range(1, k)}

def assemblages(N, k):
    """les prédictions des sections précédentes : la règle seule ; tous les étages sauf un ; tous les étages"""
    if k == 2: return dict(regle=N[1])
    if k == 3: return dict(regle=N[1], deux=N[2] - N[1])
    return dict(regle=N[1], deux=N[2] - 2 * N[1], trois=N[3] - N[2] + N[1])

def geometrie(k, A, c, masses, thetas, n=400000, graine=1):
    """pour chaque assemblage d'étages et chaque θ : la part expliquée 1 − ⟨(w − 1)²⟩, la puissance promise ⟨w²⟩ et le meilleur coefficient
    ⟨w⟩ / ⟨w²⟩, où w est le nombre de lectures d'une cellule. masses[z] : part de la musique portée par les cellules dont z membres sont
    au niveau 1 (θ = 0) ; les autres niveaux sont tirés uniformément dans [0, A], somme ≥ c"""
    rng = np.random.default_rng(graine); m1 = {}; m2 = {}
    for z, ms in sorted(masses.items()):
        a = rng.random((n, k)) * A; a[:, :z] = 0.0; a = a[a.sum(axis=1) >= c]
        for i, t in enumerate(thetas):
            for cle, w in assemblages(lectures(a, t), k).items():
                m1.setdefault(cle, np.zeros(len(thetas)))[i] += ms * np.mean(w); m2.setdefault(cle, np.zeros(len(thetas)))[i] += ms * np.mean(w * w)
    return {cle: dict(part=2 * m1[cle] - m2[cle], promis=m2[cle], coef=m1[cle] / np.maximum(m2[cle], 1e-300)) for cle in m1}

def strates(k, w):
    """poids des strates, lus dans les mesures au niveau Q = 1 : arêtes (un seul membre au-delà du niveau 1), faces, …, volume"""
    if k == 2: z = w["regle"][0]; return {0: 1 - z, 1: z}
    if k == 3: e = w["regle_part"][0]; f = w["deux_part"][0]; return {0: 1 - f, 1: f - e, 2: e}
    e = w["1_part"][0]; f2 = w["2_part"][0]; f3 = w["3_part"][0]; return {0: 1 - f3, 1: f3 - f2, 2: f2 - e, 3: e}

CLES = {2: (("regle", "regle", "la règle"),), 3: (("regle", "regle_part", "la règle seule"), ("deux", "deux_part", "deux étages")),
        4: (("regle", "1_part", "la règle seule"), ("deux", "2_part", "deux étages"), ("trois", "3_part", "trois étages"))}
NOMS = {2: "paires", 3: "triplets", 4: "quadruplets"}

def sommet(th, y):
    """maximum d'une courbe, affiné par une parabole sur trois points"""
    i = int(np.argmax(y))
    if 0 < i < len(y) - 1:
        p = np.polyfit(th[i - 1:i + 2], y[i - 1:i + 2], 2)
        if p[0] < 0: t = -p[1] / (2 * p[0]); return float(np.polyval(p, t)), float(t)
    return float(y[i]), float(th[i])

def echelle(carte, fichiers):
    Cj = json.load(open(carte)); fen = {(w["u0"], w["u1"]): w for w in Cj["fenetres"]}; res = []
    donnees = [(2, json.load(open(fichiers[0])), ""), (3, json.load(open(fichiers[1])), ""), (4, json.load(open(fichiers[2])), "")] + ([(4, json.load(open(fichiers[3])), " (dix motifs)")] if len(fichiers) > 3 else [])
    for (u0, u1), wc in sorted(fen.items()):
        A = wc["bords"]["A"]; c = wc["bords"]["c"]
        print(f"\nfenêtre u ∈ [{u0:.0f}, {u1:.0f}] : bords lus sur la carte des paires, A = {A:.3f}, c = {c:.3f}")
        print("                                    strates (volume, puis faces, arêtes)      mesuré : maximum   en θ =       géométrie : maximum   en θ =     écart moyen (θ ≤ 0,8 A)     au sommet mesuré : coefficient, promis (mesurés | calculés)")
        for k, J, note in donnees:
            w = next((v for v in J["fenetres"] if abs(v["u0"] - u0) < 1e-9 and abs(v["u1"] - u1) < 1e-9), None)
            if w is None: continue
            th = np.array(w["rho"]); ms = strates(k, w); g = geometrie(k, A, c, ms, th)
            for cle, nom, titre in CLES[k]:
                y = np.array(w[nom]); gp = g[cle]["part"]; im = int(np.argmax(y)); ig = int(np.argmax(gp)); ym, tm, gm, tg = float(y[im]), float(th[im]), float(gp[ig]), float(th[ig])      # maxima aux seuils mesurés
                s = th <= 0.8 * A; ec = float(np.mean(np.abs(y[s] - gp[s])))
                co = w["coef" if k == 2 else nom.replace("part", "coef")][im]; pr = w["promis" if k == 2 else nom.replace("part", "promis")][im]
                e = w.get("err_regle" if k == 2 else nom.replace("part", "err_part"))
                print(f"  {NOMS[k] + note:<24}{titre:<16}{' '.join(f'{100 * ms[z]:4.1f}' for z in sorted(ms)):<24}    {100 * ym:5.1f} %     {tm:.3f}              {100 * gm:5.1f} %     {tg:.3f}           {100 * ec:4.1f} %                     {co:.2f}, {100 * pr:5.1f} %  |  {g[cle]['coef'][im]:.2f}, {100 * g[cle]['promis'][im]:5.1f} %")
                res.append(dict(u0=u0, u1=u1, k=k, note=note.strip(), assemblage=cle, titre=titre, A=A, c=c, strates=[ms[z] for z in sorted(ms)], theta=th.tolist(), mesure=y.tolist(),
                                err_mesure=e, geometrie=gp.tolist(), max_mesure=ym, theta_mesure=tm, max_geometrie=gm, theta_geometrie=tg, ecart_moyen=ec,
                                coef_mesure=co, promis_mesure=pr, coef_geometrie=float(g[cle]["coef"][im]), promis_geometrie=float(g[cle]["promis"][im])))
    return res

def limite(n=4000000):
    """la géométrie idéale : remplissage uniforme de {θ_i ≤ 1, Σ θ_i ≥ 1}, sans strates"""
    out = {}; th = np.arange(0.0, 1.0001, 0.005)
    print("Géométrie idéale : la musique répartie uniformément sur les cellules {θ_i ≤ 1, θ_1 + … + θ_k ≥ 1}, rien sur les bords.")
    print("  paires, calcul exact : la règle au niveau θ ≥ 1/2 laisse (1 − θ)² (le coin) + (2θ − 1)²/2 (le carré compté deux fois), sur une aire 1/2 ;")
    print("     minimum en θ = 2/3 : 1/9 + 1/18 = 1/6, soit un tiers de l'aire. Part expliquée maximale : 2/3, exactement.")
    print("     À ce sommet, le L porte 2/3 de la musique, le carré 1/9, le coin 2/9 : la règle promet 2/3 + 4/9 = 10/9 de la musique (111 %),")
    print("     et son meilleur coefficient vaut (2/3 + 2/9) / (10/9) = 0,8.")
    t = (-16 + math.sqrt(432)) / 22; e3 = (10 / 27 - 2 * t / 9 + 4 * t * t / 9 + 11 * t ** 3 / 54) * 6 / 5
    print(f"  triplets, deux étages, calcul exact : avec t = 3θ − 1, le volume mal lu vaut 10/27 − 2t/9 + 4t²/9 + 11t³/54 (sur 5/6) ;")
    print(f"     minimum en t = (√432 − 16)/22, θ = {(1 + t) / 3:.4f} : part expliquée maximale {100 * (1 - e3):.2f} %")
    out["paires_exact"] = 2 / 3; out["triplets_exact"] = dict(part=1 - e3, theta=(1 + t) / 3)
    for k in (2, 3, 4):
        g = geometrie(k, 1.0, 1.0, {0: 1.0}, th, n=n); out[k] = {}
        for cle, _, titre in CLES[k]:
            ym, tm = sommet(th, g[cle]["part"]); im = int(np.argmax(g[cle]["part"])); out[k][cle] = dict(part=ym, theta=tm, coef=float(g[cle]["coef"][im]), promis=float(g[cle]["promis"][im]))
            print(f"  {NOMS[k]:<12} {titre:<16} (tirage de {n} cellules) : maximum {100 * ym:5.1f} % en θ = {tm:.3f} ; coefficient {g[cle]['coef'][im]:.2f}, puissance promise {100 * g[cle]['promis'][im]:.0f} %")
    print("  région {θ_i ≤ A, Σ θ_i ≥ c} avec c < A (un pentagone, pour les paires) : maximum 1 − (2 − r)² / (6 − 3r²), r = c / A, en θ = (A + c) / 3 :")
    for r in (0.6, 0.7, 0.8, 0.9, 1.0): print(f"     r = {r:.1f} : {100 * (1 - (2 - r) ** 2 / (6 - 3 * r * r)):.1f} %")
    return out

# ------------------------------------------------------------------------------------------------ contrôles
def crible_lambda(M):
    sv = np.ones(M + 1, bool); sv[:2] = False
    for i in range(2, int(M ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    Lam = np.zeros(M + 1)
    for p in np.nonzero(sv)[0]:
        pk = int(p)
        while pk <= M: Lam[pk] = math.log(p); pk *= int(p)
    return Lam

def compare(Dn, Dk, Lam, X, N, r, pire):
    """les tranches D_k (K, M + 1) des écarts de radical impair r contre le fichier du programme C"""
    K = Dk.shape[0]; n = np.arange(N + 1); cumul = lambda v: np.concatenate([[0.0], np.cumsum(v)])[X + 1]; bon = Dk[0] != 0
    for h in range(2, 61, 2):
        if rad_impair(h) != r: continue
        ih = h // 2 - 1; j = 0
        for k in range(K):
            for l in range(k, K):
                v = cumul(Dk[k][n] * Dk[l][n + h]) if k == l else cumul(Dk[k][n] * Dk[l][n + h] + Dk[l][n] * Dk[k][n + h])
                pire["P"] = max(pire["P"], float(np.max(np.abs(Dn[:, ih, j] - v) / (1 + np.abs(v))))); j += 1
        for l in range(K):
            v = cumul(Lam[n] * Dk[l][n + h] + Dk[l][n] * Lam[n + h]); pire["U"] = max(pire["U"], float(np.max(np.abs(Dn[:, ih, j] - v) / (1 + np.abs(v))))); j += 1
        v = cumul(Lam[n] * Lam[n + h] * bon[n]); pire["V"] = max(pire["V"], float(np.max(np.abs(Dn[:, ih, j] - v) / (1 + np.abs(v)))))

def brut(N, nom, seuils, grille):
    """le programme C contre la force brute : tables T_q classe par classe, les 30 écarts, toutes les cases"""
    K = len(seuils); QMAX = seuils[-1]; M = N + 64; Lam = crible_lambda(M); qs = [q for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X); Dn = np.fromfile(nom, dtype=np.float64).reshape(G, 30, K * (K + 1) // 2 + K + 1); pire = dict(P=0.0, U=0.0, V=0.0)
    for r in sorted({rad_impair(h) for h in range(2, 61, 2)}):
        Dk = np.zeros((K, M + 1)); Dk[0] = 1.0
        for q in qs:
            if math.gcd(q, r) > 1: continue
            k = next(i for i, s in enumerate(seuils) if q <= s); Dk[k] += np.tile(tau_table(q), M // q + 2)[:M + 1]
        nn = np.arange(M + 1); bon = (nn % 2 == 1)
        for p in facteurs(r): bon &= (nn % p != 0)
        Dk[:, ~bon] = 0.0; compare(Dn, Dk, Lam, X, N, r, pire)
    print(f"programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, 30 écarts, {G} points : écarts relatifs maximaux P {pire['P']:.1e}, U {pire['U']:.1e}, V {pire['V']:.1e}")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, points=G, **pire)

def brut_grand(N, nom, seuils, grille, radicaux=(1, 3, 15, 29)):
    """tous les conducteurs q ≤ QMAX énumérés un à un : T_q(m) = g(q) · Π_{p | (q, m)} −(p − 2), avec g(q) = Π_{p | q} 1/(p − 2)"""
    K = len(seuils); QMAX = seuils[-1]; M = N + 64; Lam = crible_lambda(M)
    cr = np.ones(QMAX + 1, bool); cr[:2] = False
    for i in range(2, int(QMAX ** 0.5) + 1):
        if cr[i]: cr[i * i::i] = False
    g = np.ones(QMAX + 1); g[0] = 0.0; g[2::2] = 0.0
    for p in np.nonzero(cr)[0][1:]:
        p = int(p); g[p::p] /= (p - 2)
        if p * p <= QMAX: g[p * p::p * p] = 0.0
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X); Dn = np.fromfile(nom, dtype=np.float64).reshape(G, 30, K * (K + 1) // 2 + K + 1)
    debuts = np.array([1] + [s + 1 for s in seuils[:-1]]); pire = dict(P=0.0, U=0.0, V=0.0); nq = int((g != 0).sum()); ecarts = [h for h in range(2, 61, 2) if rad_impair(h) in radicaux]
    for r in radicaux:
        gq = g.copy()
        for p in facteurs(r): gq[p::p] = 0.0
        Dk = np.zeros((K, M + 1))
        for mm in range(1, M + 1, 2):
            if math.gcd(mm, r) > 1: continue
            f = gq.copy()
            for p in facteurs(mm): f[p::p] *= -(p - 2)
            Dk[:, mm] = np.add.reduceat(f, debuts)
        compare(Dn, Dk, Lam, X, N, r, pire)
    print(f"programme C contre force brute, N = {N}, les {nq} conducteurs jusqu'à {QMAX} énumérés un à un, {len(ecarts)} écarts ({', '.join(map(str, ecarts))}), {G} points : écarts relatifs maximaux P {pire['P']:.1e}, U {pire['U']:.1e}, V {pire['V']:.1e}")
    return dict(N=N, conducteurs=nq, qmax=QMAX, points=G, ecarts=ecarts, **pire)

def croise(D, nom_json):
    """la règle et le terme négligé relus sur la carte (mêmes fonctions que jusquou.py) contre les valeurs publiées, aux seuils communs"""
    J = json.load(open(nom_json)); D = dict(D); D["signaux"] = signaux_regle; pire = dict(regle=0.0, a=0.0, c=0.0, coef=0.0); out = []
    for w in J["fenetres"]:
        if w["u1"] > D["U"][-1] + 1e-9: continue
        r = mesure_fenetre(D, w["u0"], w["u1"], bavard=False); com = [q for q in D["seuils"] if q in w["seuils"]]
        ia = [D["seuils"].index(q) for q in com]; ib = [w["seuils"].index(q) for q in com]; d = {}
        for cle in pire: d[cle] = float(np.max(np.abs(np.array(r[cle])[ia] - np.array(w[cle])[ib]))); pire[cle] = max(pire[cle], d[cle])
        k = int(np.argmax(np.array(w["regle"])[ib])); out.append(dict(u0=w["u0"], u1=w["u1"], seuils_communs=len(com), **d))
        print(f"fenêtre u ∈ [{w['u0']:.0f}, {w['u1']:.0f}] : {len(com)} seuils communs ; écarts maximaux : règle {d['regle']:.1e}, |a|² {d['a']:.1e}, |c|² {d['c']:.1e}, coefficient {d['coef']:.1e} ; règle pour q ≤ {com[k]} : {100 * np.array(r['regle'])[ia][k]:.2f} % ici, {100 * np.array(w['regle'])[ib][k]:.2f} % dans jusquou.py")
    print(f"sur toutes les fenêtres : règle {pire['regle']:.1e}, |a|² {pire['a']:.1e}, |c|² {pire['c']:.1e}, coefficient {pire['coef']:.1e}")
    return dict(fenetres=out, **pire)

if __name__ == "__main__":
    mode = sys.argv[1]; entiers = lambda f: [int(float(s)) for s in open(f).read().split()]
    if mode == "brut":
        r = brut(int(float(sys.argv[2])), sys.argv[3], entiers(sys.argv[4]), sys.argv[5]); json.dump(r, open(f"carte_brut_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "brut_grand":
        r = brut_grand(int(float(sys.argv[2])), sys.argv[3], entiers(sys.argv[4]), sys.argv[5]); json.dump(r, open(f"carte_brut_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "mesure":
        D = lire(sys.argv[2]); etiq = f"{float(D['N']):.0e}"; t0 = time.time()
        print(f"Carte des paires : crible jusqu'à {etiq} ({D['secondes']} s), {D['G']} points, 30 écarts, {D['K']} seuils de 1 à {D['seuils'][-1]} : {(D['K'] + 1) ** 2} cases, bande {BANDE[0]:.0f}–{BANDE[1]:.0f}")
        res = dict(N=D["N"], seuils=D["seuils"], secondes_crible=D["secondes"], bande=list(BANDE), blocs=NB, fenetres=[carte_fenetre(D, a, b) for a, b in fenetres(D)])
        json.dump(res, open(f"carte_{etiq}.json", "w")); print(f"\n({time.time() - t0:.0f} s)")
    elif mode == "croise":
        D = lire(sys.argv[2]); json.dump(croise(D, sys.argv[3]), open(f"carte_croise_{float(D['N']):.0e}.json", "w"))
    elif mode == "echelle":
        json.dump(echelle(sys.argv[2], sys.argv[3:]), open("carte_echelle.json", "w"))
    elif mode == "limite":
        json.dump(limite(), open("carte_limite.json", "w"))
