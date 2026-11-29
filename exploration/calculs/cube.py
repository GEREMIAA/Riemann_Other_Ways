# cube.py : le cube de la musique des triplets (section « Le cube des triplets » du README ; figure cube_triplets.png)
#
# La section « La carte des conducteurs » prêtait aux triplets la géométrie mesurée sur les paires : une musique répartie
# uniformément sur les cellules (θ₁, θ₂, θ₃) telles que θ_i ≤ A et θ₁ + θ₂ + θ₃ ≥ c, où θ = ln q / ln x. Ici on la mesure.
# Chaque membre m du triplet (p, p + a, p + b) est découpé comme à l'étage 2 de jusquou_triplets.py, les deux autres étant
# premiers : Λ(m) = S(H)/S(h) · (D_0 + D_1 + …)(m) + reste, les D_k étant les tranches de conducteurs (q = 1 ; q = 3 ; puis des
# octaves jusqu'à 2²²). cube_triplets.c relève les sommes des produits de trois tranches (groupées deux par deux : q = 1, q = 3,
# ]4, 16], ]16, 64], …, ]2²⁰, 2²²]) et celles qui contiennent un ou deux Λ ; ce programme en tire les 13³ cellules du cube
# (12 paquets et un reste par membre), dont la somme est exactement Σ Λ Λ Λ, puis, dans la bande de fréquences de l'article,
# sur des fenêtres de u = ln x, en moyenne sur les motifs :
#   les strates     la part de la musique portée par le volume (aucun membre au niveau 1), les faces (un membre au niveau 1 :
#                   ce sont les musiques des trois paires), les arêtes (deux membres au niveau 1 : celle de ζ) ;
#   les coquilles   la contribution des cellules selon la somme de leurs trois niveaux : silence sous un plan, plateau au-dessus ;
#   les bords       la contribution du cube {tous les niveaux ≤ θ} suit ρ fois le volume de {θ_i ≤ θ, Σ θ_i ≥ c} : on ajuste c et
#                   la densité ρ ; le bord du haut A est le niveau où ce volume épuise la musique. On raisonne sur les
#                   contributions ⟨cellule, E⟩ / |E|², dont la somme vaut 100 %, et non sur les puissances : les cellules ne
#                   sont pas orthogonales (leurs parties sans musique se compensent) ;
#   un membre       un seul membre découpé, les deux autres gardés : la part de chaque octave de conducteurs ;
#   la lecture      l'étage 2 jusqu'à Q lit exactement les cellules où le niveau d'un membre est ≤ Q (une fois par membre) ;
#                   le modèle dit que la règle (l'étage 1) lit celles où le produit des conducteurs des deux membres remplacés
#                   est ≤ Q. On mesure ce que la vraie règle (crible_conducteurs_triplets.c) lit : ⟨T1, cellule⟩ / ⟨E, cellule⟩,
#                   selon l'écart entre ce produit et Q ; même mesure pour l'étage 2, en témoin. loi_ppcm : ce que la définition
#                   de la règle fait attendre (son conducteur est le plus petit commun multiple des deux) ;
#   les courbes     la part expliquée par la règle seule et par les deux étages (T2 − T1), mesurée ; puis recalculée à partir
#                   de la carte (somme des contributions pondérées par 1 − (lectures − 1)²) ; puis par le modèle géométrique
#                   (geometrie3), avec la géométrie prêtée par la section précédente et avec celle que le cube mesure.
#
# Marche à suivre (durées sur deux cœurs) :
#   gcc -O3 -march=native -fopenmp cube_triplets.c -o cube_triplets -lm
#   python3 -c "import numpy as np, math; np.exp(np.arange(math.log(1e3), math.log(5e8), 0.0005)).astype(np.int64).tofile('grille_5e+08.bin')"
#   ./cube_triplets 5e8 grille_5e+08.bin seuils_cube.txt motifs_cube.txt cube_5e+08.bin depuis=1048576      (9 minutes ; fichier de 5,4 Go)
#   python3 cube.py mesure cube_5e+08.bin trip_1e+09.bin carte_1e+10.json jusquou_triplets_etages_1e+09.json      (3 minutes ; écrit cube_5e+08.json)
#       trip_1e+09.bin : la règle des triplets (crible_conducteurs_triplets.c, section « Jusqu'où, pour les triplets ? ») ;
#       carte_1e+10.json : les bords des paires (carte.py) ; jusquou_triplets_etages_1e+09.json : les étages (jusquou_triplets.py).
#       Les deux derniers fichiers sont facultatifs : ils servent à rappeler la géométrie prêtée.
# Contrôles (les grilles se fabriquent comme ci-dessus) :
#   ./cube_triplets 3e4 grille_3e+04.bin seuils_essai_cube.txt motifs_cube.txt essai_3e+04.bin
#   python3 cube.py brut 3e4 essai_3e+04.bin seuils_essai_cube.txt grille_3e+04.bin motifs_cube.txt      (force brute, conducteur par conducteur)
#   cut -d' ' -f1-18 seuils_cube.txt > seuils_2p18.txt ; ./cube_triplets 3e4 grille_3e+04.bin seuils_2p18.txt motifs_cube.txt essai_g_3e+04.bin
#   python3 cube.py brut 3e4 essai_g_3e+04.bin seuils_2p18.txt grille_3e+04.bin motifs_cube.txt      (conducteurs jusqu'à 262 144 : 9 minutes)
#   python3 cube.py croise cube_5e+08.bin e2_1e+09.bin      (les sommes de l'étage 2 relues sur le cube contre crible_etages_triplets.c)
#   python3 cube.py etages cube_5e+08.json trip_1e+09.bin e2_1e+09.bin      (les parts mesurées, recalculées sans le cube)
# motifs_cube.txt : un motif sur trois de motifs_poids.txt (17 triplets), avec leurs trois facteurs S(H)/S(h).
# Les grilles doivent être dans le dossier des fichiers des cribles. Sorties : cube.txt.
import sys, os, json, math, time, itertools
import numpy as np
from caracteres import facteurs, mobius
from musique_des_jumeaux import BANDE
from musique_des_triplets import serie_singuliere
from musique_plus_loin import Bande
from jusquou import lisse, blocs, fenetres, NB
import jusquou_triplets as jt
import carte

SOUS_BANDES = ((50, 200), (200, 800), (800, 2500), (2500, 6000))

ICI = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------------------------------------ lecture du crible
def lire(nom, fichier_motifs=None, grille=None):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nv = int(meta["nombres_par_point"][0]); seuils = [int(v) for v in meta["seuils"]]; groupes = [int(v) for v in meta["groupes"]]
    motifs = [tuple(int(a) for a in v.split(",")) for v in meta["motifs"]]; K = len(seuils); KC = len(groupes); NP = len(motifs); nvp = KC ** 3 + 3 * K * K + 3 * K + 1
    assert nv == NP * nvp and KC == K // 2 + 1; p0 = int(meta["premier_point"][0])
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, NP, nvp)); U = math.log(1e3) + 0.0005 * (p0 + np.arange(G))
    grille = grille or os.path.join(os.path.dirname(os.path.abspath(nom)), f"grille_{float(meta['N'][0]):.0e}.bin")
    X = np.fromfile(grille, dtype=np.int64)[p0:p0 + G].astype(float); assert len(X) == G
    pds = {H: (wC, wB, wA) for H, wA, wB, wC in jt.lire_poids(fichier_motifs or os.path.join(ICI, "motifs_cube.txt"))}      # facteur du membre 0, 1, 2
    return dict(A=A, G=G, K=K, KC=KC, NP=NP, seuils=seuils, groupes=groupes, motifs=motifs, U=U, X=X, p0=p0, N=int(meta["N"][0]), secondes=int(meta["secondes"][0]),
                W=[pds[H] for H in motifs], SH=np.array([serie_singuliere(H) for H in motifs]))

def grouper(Z, axe):
    """des tranches fines aux tranches groupées, le long d'un axe : les deux premières seules, les suivantes deux par deux"""
    Z = np.moveaxis(Z, axe, 0); return np.moveaxis(np.concatenate([Z[:2], Z[2::2] + Z[3::2]]), 0, axe)

def morceaux(D, ip, m):
    A = np.array(D["A"][m, ip, :]); K = D["K"]; KC = D["KC"]; o = KC ** 3
    F = A[:, :o].T.reshape(KC, KC, KC, -1); Gf = [A[:, o + i * K * K:o + (i + 1) * K * K].T.reshape(K, K, -1) for i in range(3)]; o += 3 * K * K
    return F, Gf, [A[:, o + i * K:o + (i + 1) * K].T for i in range(3)], A[:, o + 3 * K]

def cellules(D, ip, m):
    """les (KC + 1)³ cellules du cube d'un motif (l'indice KC est le reste), et ses trois ombres en tranches fines ((K + 1)² cases chacune :
    le membre i gardé tel quel, les deux autres découpés) ; puis E, la musique, et Σ Λ Λ Λ ; le tout divisé par √x"""
    F, Gf, Hf, V = morceaux(D, ip, m); K = D["K"]; KC = D["KC"]; w = D["W"][ip]; x = D["X"][m]; r = np.sqrt(x); n = len(x)
    C = np.zeros((KC + 1, KC + 1, KC + 1, n)); f = slice(0, KC); C[f, f, f] = w[0] * w[1] * w[2] * F
    Gc = [grouper(grouper(g, 0), 1) for g in Gf]; Hc = [grouper(h, 0) for h in Hf]
    C[KC, f, f] = w[1] * w[2] * Gc[0] - C[f, f, f].sum(axis=0); C[f, KC, f] = w[0] * w[2] * Gc[1] - C[f, f, f].sum(axis=1); C[f, f, KC] = w[0] * w[1] * Gc[2] - C[f, f, f].sum(axis=2)
    C[KC, KC, f] = w[2] * Hc[2] - C[f, KC, f].sum(axis=0) - C[KC, f, f].sum(axis=0) - C[f, f, f].sum(axis=(0, 1))
    C[KC, f, KC] = w[1] * Hc[1] - C[f, f, KC].sum(axis=0) - C[KC, f, f].sum(axis=1) - C[f, f, f].sum(axis=(0, 2))
    C[f, KC, KC] = w[0] * Hc[0] - C[f, f, KC].sum(axis=1) - C[f, KC, f].sum(axis=1) - C[f, f, f].sum(axis=(1, 2))
    C[KC, KC, KC] = V - C.sum(axis=(0, 1, 2))
    O = np.zeros((3, K + 1, K + 1, n)); g = slice(0, K)
    for i in range(3):
        j, l = [a for a in range(3) if a != i]
        O[i, g, g] = w[j] * w[l] * Gf[i]; O[i, K, g] = w[l] * Hf[l] - O[i, g, g].sum(axis=0); O[i, g, K] = w[j] * Hf[j] - O[i, g, g].sum(axis=1); O[i, K, K] = V - O[i].sum(axis=(0, 1))
    return C / r, O / r, (V - D["SH"][ip] * x) / r, V / r

# ------------------------------------------------------------------------------------------------ la lecture du modèle
def lecture(KC, profil=(0.5, 0.0)):
    """pour chaque niveau j (les conducteurs jusqu'au j-ième seuil groupé) et chaque cellule (k0, k1, k2) : N1, le nombre de membres de
    niveau ≤ j (ce que lit l'étage 2, exactement) ; et la loi du nombre de paires de membres dont le produit des conducteurs est ≤ Q_j
    (ce que lirait la règle, l'étage 1, selon le modèle). Les seuils groupés sont 1, 4, 4², … : une tranche k ≥ 2 couvre ]4^(k−1), 4^k],
    et l'on y prend les conducteurs répartis uniformément en logarithme (une cellule à cheval sur le bord est lue en partie : profil
    donne la part lue quand la somme des deux rangs dépasse le niveau de 1, puis de 2 ; (1/2, 0) pour un bord net)."""
    def frac(k, kk, j):                                    # part des couples (q, q') des tranches k et kk dont le produit est ≤ 4^j
        if k == KC or kk == KC: return 0.0                 # un reste n'est jamais lu
        if k > kk: k, kk = kk, k
        if k == 0: return 1.0 if kk <= j else 0.0
        if k == 1:                                         # q = 3
            if kk == 1: return 1.0 if j >= 2 else 0.0
            return 1.0 if kk < j else (math.log(4 / 3) / math.log(4) if kk == j else 0.0)
        return 1.0 if k + kk <= j else (profil[0] if k + kk == j + 1 else (profil[1] if k + kk == j + 2 else 0.0))
    N1 = np.zeros((KC,) + (KC + 1,) * 3); P2 = np.zeros((KC,) + (KC + 1,) * 3 + (4,))
    for j in range(KC):
        for c in itertools.product(range(KC + 1), repeat=3):
            N1[(j,) + c] = sum(1 for k in c if k <= j and k < KC); fr = [frac(c[a], c[b], j) for a, b in ((0, 1), (0, 2), (1, 2))]
            for etat in itertools.product((0, 1), repeat=3): P2[(j,) + c + (sum(etat),)] += math.prod(f if e else 1 - f for f, e in zip(fr, etat))
    return N1, P2

def volume_cube(th, c):
    """volume de {0 ≤ θ_i ≤ θ, θ_1 + θ_2 + θ_3 ≥ c}"""
    p = lambda v: np.clip(v, 0, None) ** 3
    return th ** 3 - (c ** 3 - 3 * p(c - th) + 3 * p(c - 2 * th) - p(c - 3 * th)) / 6

def volumes(lo, hi, A, c, n=8):
    """volume de l'intersection de chaque cellule [lo_k0, hi_k0] × [lo_k1, hi_k1] × [lo_k2, hi_k2] avec la région {θ_i ≤ A, Σ θ_i ≥ c}"""
    wd = np.clip(np.minimum(hi, A) - lo, 0, None); P = lo[:, None] + wd[:, None] * ((np.arange(n) + 0.5) / n)[None, :]
    S = P[:, None, None, :, None, None] + P[None, :, None, None, :, None] + P[None, None, :, None, None, :]
    return wd[:, None, None] * wd[None, :, None] * wd[None, None, :] * np.mean(S >= c, axis=(3, 4, 5))

def bords3(th, a3, volume, w):
    """c et la densité ρ : ceux qui ajustent la contribution du cube {q_i > 4, tous les niveaux ≤ θ} à ρ · volume de {w ≤ θ_i ≤ θ, Σ θ_i ≥ c}
    (w : le niveau du conducteur 4), par moindres carrés sur les racines cubiques, aux niveaux w < θ ≤ 0,8 (sous le bord du haut) ;
    A : le niveau tel que ρ · volume de {w ≤ θ_i ≤ A, Σ θ_i ≥ c} soit toute la musique de ces cellules"""
    t = (th > w * 1.5) & (th <= 0.8); y = np.cbrt(np.clip(a3[t], 0, None)); meilleur = None
    for c in np.arange(0.40, 1.1001, 0.002):
        v = np.cbrt(volume_cube(th[t] - w, c - 3 * w)); r = float(v @ y / max(v @ v, 1e-300)); e = float(np.sum((y - r * v) ** 2))
        if meilleur is None or e < meilleur[0]: meilleur = (e, c, r ** 3)
    _, c, rho = meilleur; As = np.arange(0.5, 1.3, 0.0005); A = float(np.interp(volume / rho, volume_cube(As - w, c - 3 * w), As))
    return dict(A=A, c=float(c), densite=float(rho), points=int(t.sum()))

def profil_debord(debord, n=4000):
    """ce que devient, sur des tranches d'une double octave, une loi de lecture : la règle lit la paire de conducteurs (q, q') à coup sûr si
    q q' ≤ Q, et avec la probabilité debord(z) si q q' = 4^z · Q, z > 0. Rend la part lue pour un écart de rangs d = 0, 1, 2, 3, 4
    (la somme des deux positions dans leurs tranches suit une loi triangulaire sur [0, 2])"""
    t = (np.arange(n) + 0.5) * 2 / n; tri = np.where(t < 1, t, 2 - t) * 2 / n
    return np.array([float(np.sum(tri * np.where(d - 2 + t <= 0, 1.0, debord(np.maximum(d - 2 + t, 1e-12))))) for d in range(5)])

def marche(p):
    """la loi de lecture la plus simple qui déborde : la règle lit aussi une part p des paires dont le produit est entre Q et 4 Q"""
    return lambda z: np.where(z <= 1, p, 0.0)

def loi_ppcm(motifs, n=40000, graine=1, pmax=400):
    """Ce que la définition de la règle fait attendre. Son conducteur est commun aux deux membres remplacés ; dans le cube, c'est le plus petit
    commun multiple de leurs deux conducteurs, plus petit que leur produit s'ils ont un facteur commun g : la paire (q, q') est lue dès que
    q q' / g ≤ Q. Pour un nombre premier p qui sépare les trois membres (trois classes modulo p), les fonctions locales sont, sur les classes
    permises au membre gardé : τ (règle) = −1 si p divise l'un des deux membres remplacés, 2/(p − 3) sinon ; f (cube) = −1 si p divise ce
    membre, 1/(p − 3) sinon. Les recouvrements moyens avec τ donnent le poids de chaque cas dans la musique : p dans un seul conducteur,
    (p − 2)/((p − 3)(p − 1)) (deux façons) ; dans les deux, 2 (p − 2)/((p − 3)² (p − 1)) ; dans aucun, 1. Si p ne sépare pas les trois
    membres, il n'est jamais commun. On tire g au hasard avec ces poids (indépendance entre nombres premiers, densité uniforme en
    logarithme), pour chaque motif et chacune de ses trois paires. Rend la fonction z ↦ P(g ≥ 4^z), et P(g > 1)."""
    rng = np.random.default_rng(graine); prem = [p for p in range(5, pmax) if all(p % d for d in range(2, int(p ** 0.5) + 1))]; lg = []
    for H in motifs:
        for a, b in ((0, 1), (0, 2), (1, 2)):
            v = np.zeros(n)
            for p in prem:
                if len({h % p for h in H}) < 3: continue
                un = (p - 2) / ((p - 3) * (p - 1)); deux = 2 * (p - 2) / ((p - 3) ** 2 * (p - 1)); v += math.log(p) * (rng.random(n) < deux / (1 + 2 * un + deux))
            lg.append(v)
    lg = np.sort(np.concatenate(lg)) / math.log(4)
    return (lambda z: 1 - np.searchsorted(lg, np.asarray(z, float) - 1e-12, side="left") / len(lg)), float(np.mean(lg > 0))

def geometrie3(A, c, masses, thetas, largeur=0.0, debord=None, faces=None, trois=None, bornes=None, n=300000, graine=1):
    """le modèle géométrique de carte.geometrie pour les triplets (une cellule = un niveau θ par membre ; la musique répartie uniformément ;
    l'étage 2 lit les membres de niveau ≤ θ, la règle les paires dont la somme des niveaux est ≤ θ ; part expliquée = 1 − ⟨(w − 1)²⟩),
    avec des raffinements facultatifs. masses[z] : la part des cellules dont z membres sont au niveau 1 (θ = 0). Par défaut, les autres
    niveaux sont tirés uniformément dans [0, A], somme ≥ c : c'est le modèle de la section précédente. Raffinements :
      faces = (A', c')   des bords propres aux faces et aux arêtes (ceux de la carte des paires) ;
      trois = (m, θ₃)    une strate de plus, de masse m : un membre au conducteur 3 (niveau θ₃), et alors le volume commence au niveau « largeur »
                         (celui du conducteur 4) au lieu de 0 ;
      debord             une fonction z ↦ probabilité que la règle lise une paire dont la somme des niveaux dépasse θ de z doubles octaves
                         (de largeur « largeur » en θ) ; sans elle, le bord de lecture est net ;
      bornes             des niveaux croissants : rend aussi la part de la musique où le niveau d'un membre tombe dans chaque intervalle
                         (moyenne des trois membres ; puis la part au niveau 1, au conducteur 3, et au-delà de la dernière borne)."""
    rng = np.random.default_rng(graine); m1 = {"regle": np.zeros(len(thetas)), "deux": np.zeros(len(thetas))}; m2 = {"regle": np.zeros(len(thetas)), "deux": np.zeros(len(thetas))}
    bas = largeur if trois else 0.0; strates = [(masses[0], 0, None, (A, c))] + ([(trois[0], 0, trois[1], (A, c))] if trois else []) + [(masses[z], z, None, faces or (A, c)) for z in (1, 2)]
    hist = np.zeros(len(bornes) + 2) if bornes is not None else None
    for ms, z, fixe, (Az, cz) in strates:
        a = bas + rng.random((n, 3)) * (Az - bas) if z == 0 else rng.random((n, 3)) * Az; a[:, :z] = 0.0
        if fixe is not None: a[:, 0] = fixe
        a = a[a.sum(axis=1) >= cz]; net = (a == 0) | (a == fixe if fixe is not None else False)                  # membres au niveau 1 ou au conducteur 3 : bord de lecture net
        if hist is not None:
            libre = ~net; hist[:len(bornes) - 1] += ms * np.histogram(a[libre], bins=bornes)[0] / (3 * len(a)); hist[-1] += ms * np.sum(a[libre] > bornes[-1]) / (3 * len(a))
            hist[-3] += ms * np.sum(a == 0) / (3 * len(a)); hist[-2] += ms * (np.sum(a == fixe) / (3 * len(a)) if fixe is not None else 0.0)
        for i, t in enumerate(thetas):
            n2 = np.sum(a <= t + 1e-12, axis=1).astype(float)                                                 # l'étage 2 : les membres de niveau ≤ θ
            pr = []
            for i0, i1 in ((0, 1), (0, 2), (1, 2)):
                sm = a[:, i0] + a[:, i1]; dur = (sm <= t + 1e-12).astype(float)
                pr.append(dur if debord is None else np.where(net[:, i0] | net[:, i1], dur, np.where(sm <= t + 1e-12, 1.0, debord(np.maximum((sm - t) / largeur, 1e-12)))))
            pr = np.array(pr); e1 = pr.sum(axis=0); v1 = np.sum(pr * (1 - pr), axis=0)                         # nombre de paires lues : moyenne et variance (lectures indépendantes)
            for cle, w in (("regle", e1), ("deux", n2 - e1)): m1[cle][i] += ms * np.mean(w); m2[cle][i] += ms * np.mean(w * w + v1)
    out = {cle: dict(part=2 * m1[cle] - m2[cle], promis=m2[cle]) for cle in m1}
    if hist is not None: out["membre"] = hist
    return out

# ------------------------------------------------------------------------------------------------ le cube d'une fenêtre
def cube_fenetre(D, D1, u0, u1, paires=None, etages=None, profil=None, ppcm=None, bavard=True):
    """profil : (f1, f2), la part d'une paire de tranches lue par la règle quand la somme de leurs rangs dépasse le niveau de 1 ou de 2
    (None : on prend celle que cette fenêtre mesure)"""
    m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; x = D["X"][m]; rx = np.sqrt(x); B = Bande(u, u0, u1); bl = blocs(B); K = D["K"]; KC = D["KC"]; NP = D["NP"]; um = 0.5 * (u0 + u1)
    K1 = KC + 1; nc = K1 ** 3; N1, P2 = lecture(KC); N1 = N1.reshape(KC, nc); N2 = P2.reshape(KC, nc, 4) @ np.arange(4.0); nn = np.arange(4.0)[None, None, :]
    bien = lambda P: (1 - np.sum(P * (N1[:, :, None] - nn - 1) ** 2, axis=2), 1 - np.sum(P * (nn - 1) ** 2, axis=2))                     # deux étages, règle seule
    bien_deux, bien_regle = bien(P2.reshape(KC, nc, 4))
    idx = np.indices((K1, K1, K1)).reshape(3, nc)
    coin = np.array([np.all(idx > j, axis=0) for j in range(KC)], float)                                       # tous les niveaux > j (restes compris)
    cub = np.array([np.all((idx >= 1) & (idx <= j), axis=0) for j in range(KC)], float)                       # tous les niveaux de 1 à j : le volume seul
    cug = np.array([np.all((idx >= 2) & (idx <= j), axis=0) for j in range(KC)], float)                       # le même sans le conducteur 3 : des doubles octaves seulement
    autres = lambda i: np.delete(idx, i, axis=0)
    face = [np.array([(idx[i] == 0) & np.all((autres(i) >= 1) & (autres(i) <= j), axis=0) for j in range(KC)], float) for i in range(3)]
    fcoin = [np.array([(idx[i] == 0) & np.all(autres(i) > j, axis=0) for j in range(KC)], float) for i in range(3)]
    # la vraie règle T1 : aux seuils qu'elle partage avec le cube (fins, puis groupés)
    fin = [k for k, q in enumerate(D["seuils"]) if q in D1["seuils"]]; i1 = [D1["seuils"].index(D["seuils"][k]) for k in fin]; nfi = len(fin)
    com = [j for j, q in enumerate(D["groupes"]) if q in D1["seuils"]]; cf = [fin.index(D["seuils"].index(D["groupes"][j])) for j in com]; ncom = len(com)
    gf = [D["seuils"].index(q) for q in D["groupes"]]                                                        # rang fin de chaque seuil groupé
    ip1 = [D1["motifs"].index(H) for H in D["motifs"]]; g1 = D["p0"] + np.nonzero(m)[0]; assert np.array_equal(D1["X"][g1], x); A1 = np.array(D1["A"][g1]); K1r = D1["K"]
    S = {k: np.zeros((NP, KC, NB)) for k in ("aa", "cc", "aY", "cY", "gY", "tY", "tt", "pY", "pp", "lY", "ll")}; Rf = {k: np.zeros((NP, nfi, NB)) for k in ("dY", "dd", "uY", "uu")}
    Rc = {k: np.zeros((NP, ncom, NB)) for k in ("vv", "uv")}; Fa = {k: np.zeros((NP, 3, KC, NB)) for k in ("aY", "cY")}
    cY = np.zeros((NP, nc, NB)); cc = np.zeros((NP, nc, NB)); oY = np.zeros((NP, 3, (K + 1) ** 2, NB)); hY = np.zeros((NP, 3, K + 1, NB)); YY = np.zeros((NP, NB)); tC = np.zeros((NP, ncom, nc, NB)); t2C = np.zeros((NP, ncom, nc, NB))
    defaut = 0.0; defaut_o = 0.0; defaut_2 = 0.0
    fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); masques = [(fr2 >= g0) & (fr2 < g1) for g0, g1 in SOUS_BANDES]; nsb = len(masques)
    mgros = (np.all(idx >= 2, axis=0)).astype(float)[None, :]; SBy = np.zeros((NP, nsb, NB)); SBg = np.zeros((NP, nsb, KC, NB)); SBt = np.zeros((NP, nsb, NB))
    for ip in range(NP):
        C, O, E, Vr = cellules(D, ip, m); Y = B(lisse(u, E[None, :]))[0]; tot = B(lisse(u, Vr[None, :]))[0]
        Cf = B(lisse(u, C.reshape(nc, -1))); Of = B(lisse(u, O.reshape(3 * (K + 1) ** 2, -1))).reshape(3, (K + 1) ** 2, -1); del C, O
        defaut = max(defaut, float(np.max(np.abs(Cf.sum(axis=0) - tot)) / np.max(np.abs(tot)))); defaut_o = max(defaut_o, float(np.max(np.abs(Of.sum(axis=1) - tot[None, :])) / np.max(np.abs(tot))))
        Hf = morceaux(D, ip, m)[2]; w = D["W"][ip]; Sl = B(lisse(u, np.concatenate([w[i] * Hf[i] for i in range(3)]) / rx[None, :])).reshape(3, K, -1)      # les tranches fines d'un membre, les deux autres gardés
        T2f = np.cumsum(Sl.sum(axis=0), axis=0)                                                              # l'étage 2, aux seuils fins
        a3 = cub @ Cf; c3 = coin @ Cf; T2 = N1 @ Cf; T1c = N2 @ Cf; Pc = T2 - T1c                           # (KC, fréquences)
        defaut_2 = max(defaut_2, float(np.max(np.abs(T2 - T2f[gf])) / np.max(np.abs(T2f))))                  # l'étage 2 relu sur les cellules = celui des sommes H
        T1 = B(lisse(u, (D["SH"][ip] * (A1[:, ip1[ip] * K1r:(ip1[ip] + 1) * K1r][:, i1] - 3 * x[:, None]) / rx[:, None]).T)); Dv = T2f[fin] - T1      # la vraie règle, les deux vrais étages
        fa = [face[i] @ Cf for i in range(3)]; fc = [fcoin[i] @ Cf for i in range(3)]
        for b in range(NB):
            s = bl == b; y = Y[s]; YY[ip, b] = y @ y; Cs = Cf[:, s]; cY[ip, :, b] = Cs @ y; cc[ip, :, b] = np.sum(Cs ** 2, axis=1); oY[ip, :, :, b] = Of[:, :, s] @ y
            hY[ip, :, :K, b] = Sl[:, :, s] @ y; hY[ip, :, K, b] = YY[ip, b] - hY[ip, :, :K, b].sum(axis=1)
            S["aa"][ip, :, b] = np.sum(a3[:, s] ** 2, axis=1); S["cc"][ip, :, b] = np.sum(c3[:, s] ** 2, axis=1); S["aY"][ip, :, b] = a3[:, s] @ y; S["cY"][ip, :, b] = c3[:, s] @ y; S["gY"][ip, :, b] = (cug @ Cs) @ y
            S["tY"][ip, :, b] = T2[:, s] @ y; S["tt"][ip, :, b] = np.sum(T2[:, s] ** 2, axis=1); S["pY"][ip, :, b] = Pc[:, s] @ y; S["pp"][ip, :, b] = np.sum(Pc[:, s] ** 2, axis=1)
            S["lY"][ip, :, b] = T1c[:, s] @ y; S["ll"][ip, :, b] = np.sum(T1c[:, s] ** 2, axis=1)
            Rf["dY"][ip, :, b] = Dv[:, s] @ y; Rf["dd"][ip, :, b] = np.sum(Dv[:, s] ** 2, axis=1); Rf["uY"][ip, :, b] = T1[:, s] @ y; Rf["uu"][ip, :, b] = np.sum(T1[:, s] ** 2, axis=1)
            Rc["vv"][ip, :, b] = np.sum(T1c[com][:, s] ** 2, axis=1); Rc["uv"][ip, :, b] = np.sum(T1[cf][:, s] * T1c[com][:, s], axis=1)
            tC[ip, :, :, b] = T1[cf][:, s] @ Cs.T; t2C[ip, :, :, b] = T2[com][:, s] @ Cs.T
            for i in range(3): Fa["aY"][ip, i, :, b] = fa[i][:, s] @ y; Fa["cY"][ip, i, :, b] = fc[i][:, s] @ y
            for i, mq in enumerate(masques):
                t = s & mq; yt = Y[t]; Ct = Cf[:, t]; SBy[ip, i, b] = yt @ yt; SBg[ip, i, :, b] = (cug @ Ct) @ yt; SBt[ip, i, b] = float(((mgros @ Ct) @ yt)[0])
        del Cf, Of
    th = np.array([math.log(q) / um for q in D["groupes"]]); wd = math.log(4) / um; thf = np.array([math.log(D["seuils"][k]) / um for k in fin]); tho = np.array([math.log(q) / um for q in D["seuils"]])
    lo = np.array([0.0, 0.0] + [(k - 1) * wd for k in range(2, KC)] + [th[-1]]); hi = np.array([0.0, wd] + [k * wd for k in range(2, KC)] + [9.0])     # les bornes de chaque tranche, en θ
    zeros = np.sum(idx == 0, axis=0); gros = np.all((idx >= 2) & (idx < KC), axis=0); som = idx.sum(axis=0); vol = wd ** 3; scoq = np.arange(6, 3 * KC - 2)
    # pour le profil de lecture de la règle : les trois sommes de rangs des paires (un reste : jamais lu), triées
    tri = np.sort(idx, axis=0); rg = np.where(idx == KC, 99, idx); ps = np.sort(np.array([rg[0] + rg[1], rg[0] + rg[2], rg[1] + rg[2]]), axis=0); large = np.all((idx >= 2), axis=0)
    DMIN, DMAX = -4, 6
    def derive(sans=None):
        g = (lambda v: v.sum(axis=-1)) if sans is None else (lambda v: v.sum(axis=-1) - v[..., sans])
        yy = g(YY); con = np.mean(g(cY) / yy[:, None], axis=0); o = dict(contrib=con, ombre=np.mean(g(oY) / yy[:, None, None], axis=(0, 1)), membre=np.mean(g(hY) / yy[:, None, None], axis=(0, 1)))
        o["puissances"] = float(np.mean(g(cc).sum(axis=1) / yy))
        o["strates"] = [float(con[zeros == z].sum()) for z in range(4)]                                        # volume, faces, arêtes, sommet
        o["trois"] = float(con[(zeros == 0) & np.any(idx == 1, axis=0)].sum()); o["restes"] = float(con[(zeros == 0) & np.any(idx == KC, axis=0)].sum())
        o["coquilles"] = np.array([con[gros & (som == s)].sum() for s in scoq])
        for k in S: o[k] = np.mean(g(S[k]) / yy[:, None], axis=0)
        for k in Rf: o[k] = np.mean(g(Rf[k]) / yy[:, None], axis=0)
        for k in Fa: o["face_" + k] = np.mean(g(Fa[k]) / yy[:, None, None], axis=(0, 1))
        o["deux"] = 2 * o["dY"] - o["dd"]; o["regle"] = 2 * o["uY"] - o["uu"]; o["deux_cube"] = 2 * o["pY"] - o["pp"]; o["regle_cube"] = 2 * o["lY"] - o["ll"]; o["t2"] = 2 * o["tY"] - o["tt"]
        o["t1_ressemblance"] = np.mean(g(Rc["uv"]) ** 2 / np.maximum(g(Rf["uu"])[:, cf] * g(Rc["vv"]), 1e-300), axis=0)
        o["gros"] = float(con[(zeros == 0) & np.all(idx >= 2, axis=0)].sum()); o["bords"] = bords3(th, o["gY"], o["gros"], wd)
        ysb = g(SBy); o["sous_bandes"] = [bords3(th, np.mean(g(SBg)[:, i] / ysb[:, i, None], axis=0), float(np.mean(g(SBt)[:, i] / ysb[:, i])), wd) for i in range(nsb)]
        mf = o["strates"][1] / 3; o["bords_faces"] = carte.bords(th, np.clip(o["face_aY"], 0, None) / mf, np.clip(o["face_cY"], 0, None) / mf)
        # le profil de lecture : pour les cellules où seule la plus petite paire peut être lue, ⟨T1, cellule⟩ / ⟨E, cellule⟩ selon l'écart entre la somme des rangs de cette paire et le niveau
        tc = np.mean(g(tC) / yy[:, None, None], axis=0); num = np.zeros(DMAX - DMIN + 1); den = np.zeros_like(num); deux_lues = np.zeros(2); trois_lues = np.zeros(2); pn = np.full((ncom, 5, 2), np.nan)
        for a, j in enumerate(com):
            if j < 3: continue
            seule = large & (ps[1] >= j + 3)
            for d in range(DMIN, DMAX + 1):
                sel = seule & (ps[0] - j == d); num[d - DMIN] += tc[a, sel].sum(); den[d - DMIN] += con[sel].sum()
                if -1 <= d <= 3: pn[a, d + 1] = [tc[a, sel].sum(), con[sel].sum()]
            sel = large & (ps[1] <= j) & (ps[2] >= j + 3); deux_lues += [tc[a, sel].sum(), con[sel].sum()]
            sel = large & (ps[2] <= j); trois_lues += [tc[a, sel].sum(), con[sel].sum()]
        # témoin : la même mesure pour l'étage 2, dont la lecture est connue exactement (le membre de plus petit rang, s'il est ≤ niveau) ; écart = ce rang − niveau
        t2 = np.mean(g(t2C) / yy[:, None, None], axis=0); n2_ = np.zeros(DMAX - DMIN + 1); d2_ = np.zeros_like(n2_)
        for a, j in enumerate(com):
            if j < 3: continue
            seul = large & (tri[1] >= j + 1)
            for d in range(DMIN, DMAX + 1):
                sel = seul & (tri[0] - j == d); n2_[d - DMIN] += t2[a, sel].sum(); d2_[d - DMIN] += con[sel].sum()
        o["temoin"] = n2_ / np.where(d2_ > 0, d2_, np.nan); o["temoin_masse"] = d2_
        o["profil"] = num / np.where(den > 0, den, np.nan); o["profil_masse"] = den; o["profil_niveaux"] = pn[:, :, 0] / np.where(pn[:, :, 1] > 0, pn[:, :, 1], np.nan); o["profil_niveaux_masse"] = pn[:, :, 1]; o["deux_lues"] = deux_lues[0] / deux_lues[1]; o["trois_lues"] = trois_lues[0] / trois_lues[1]; o["masses_lues"] = [deux_lues[1], trois_lues[1]]
        # la part du cube bien lue : avec le bord net du modèle, puis avec le profil mesuré
        o["lu_deux"] = bien_deux @ con; o["lu_regle"] = bien_regle @ con
        f1, f2 = profil if profil is not None else (float(np.clip(o["profil"][1 - DMIN], 0, 1)), float(np.clip(o["profil"][2 - DMIN], 0, 1)))
        Pm = lecture(KC, (f1, f2))[1].reshape(KC, nc, 4); bd_, br_ = bien(Pm); o["lu_deux_profil"] = bd_ @ con; o["lu_regle_profil"] = br_ @ con
        return o
    moy = derive(); jk = [derive(b) for b in range(NB)]
    def err(f):
        v = np.array([f(j) for j in jk], float); return np.sqrt((NB - 1) / NB * np.sum((v - v.mean(axis=0)) ** 2, axis=0))
    bd = moy["bords"]; ebd = {k: float(err(lambda j: j["bords"][k])) for k in ("A", "c", "densite")}; st = moy["strates"]; est = err(lambda j: j["strates"])
    sbd = [dict(bande=list(SOUS_BANDES[i]), **moy["sous_bandes"][i], err_c=float(err(lambda j: j["sous_bandes"][i]["c"])), err_A=float(err(lambda j: j["sous_bandes"][i]["A"]))) for i in range(nsb)]
    def err_fini(f):                                                                                           # le même, en ignorant les ajustements qui n'ont pas abouti
        v = np.array([f(j) for j in jk], float); v = v[np.isfinite(v)]; return float(np.sqrt((len(v) - 1) / len(v) * np.sum((v - v.mean()) ** 2))) if len(v) > 1 else float("inf")
    bdf = moy["bords_faces"]; ebdf = {k: err_fini(lambda j: j["bords_faces"][k]) for k in ("A", "c")}
    A = bd["A"]; c = bd["c"]; rho = bd["densite"]; con = moy["contrib"]; econ = err(lambda j: j["contrib"])
    # le remplissage uniforme de {θ_i ≤ A, Σ θ_i ≥ c} : ce que chaque cellule du volume devrait porter
    lo_ = lo.copy(); lo_[1] = hi[1]                                                                             # la tranche du conducteur 3 est hors du volume uniforme
    Vc = volumes(lo_, hi, A, c).reshape(nc); vtot = float(Vc.sum()); pred = rho * Vc; reste_prevu = float(pred[np.any(idx == KC, axis=0)].sum())
    coq = moy["coquilles"]; ecoq = err(lambda j: j["coquilles"]); ncoq = np.array([int((gros & (som == s)).sum()) for s in scoq]); pcoq = np.array([pred[gros & (som == s)].sum() for s in scoq])
    theta_coq = (scoq - 1.5) * wd                                                                              # somme des milieux des trois tranches
    dedans = gros & (hi[idx[0]] <= A) & (hi[idx[1]] <= A) & (hi[idx[2]] <= A) & (lo[idx[0]] + lo[idx[1]] + lo[idx[2]] >= c)      # cellules entièrement dans la région
    dehors = gros & (hi[idx[0]] + hi[idx[1]] + hi[idx[2]] <= c)                                                 # cellules entièrement sous le plan
    # les mêmes, après avoir réuni les cellules qui ne diffèrent que par l'ordre des membres
    cle = (tri[0] * K1 + tri[1]) * K1 + tri[2]; uniq, inv = np.unique(cle, return_inverse=True); mult = np.bincount(inv)
    sym = lambda v: (np.bincount(inv, weights=v) / mult)[inv]; con_s = sym(con); econ_s = err(lambda j: sym(j["contrib"])); rep = np.zeros(nc, bool); rep[np.unique(inv, return_index=True)[1]] = True
    stat = lambda sel, v, e: dict(cellules=int(sel.sum()), moyenne=float(np.mean(v[sel] / vol)) if sel.sum() else None, ecart_type=float(np.std(v[sel] / vol)) if sel.sum() else None, erreur_mediane=float(np.median(e[sel] / vol)) if sel.sum() else None, total=float(v[sel].sum()))
    unif = dict(dedans=stat(dedans, con, econ), dedans_reunies=stat(dedans & rep, con_s, econ_s), dehors=stat(dehors, con, econ), dehors_total_erreur=float(err(lambda j: j["contrib"][dehors].sum())),
                dedans_total_erreur=float(err(lambda j: j["contrib"][dedans].sum())), dedans_volume=float(dedans.sum() * vol))
    # la densité des cellules entièrement dans la région, selon leur plus petit rang et selon leur plus grand
    par = lambda rangs: [dict(rang=int(r), cellules=int((dedans & (rangs == r)).sum()), densite=float(con[dedans & (rangs == r)].sum() / max((dedans & (rangs == r)).sum(), 1) / vol),
                              err=float(err(lambda j: j["contrib"][dedans & (rangs == r)].sum()) / max((dedans & (rangs == r)).sum(), 1) / vol)) for r in range(2, KC) if (dedans & (rangs == r)).sum() >= 5]
    unif["par_petit"] = par(tri[0]); unif["par_grand"] = par(tri[2])
    bulk = (zeros == 0); chi = float(np.mean(((con - pred)[gros] / np.maximum(econ[gros], 1e-12)) ** 2)); corr = float(np.corrcoef(con[bulk], pred[bulk])[0, 1])
    ombre = moy["ombre"].reshape(K + 1, K + 1); ombre = (ombre + ombre.T) / 2; e_ombre = err(lambda j: j["ombre"]).reshape(K + 1, K + 1)
    # les faces (un membre au niveau 1) : la carte moyenne des trois faces, tranche × tranche ; les arêtes : par tranche
    C3 = con.reshape(K1, K1, K1); Fm = (C3[0] + C3[:, 0, :] + C3[:, :, 0]) / 3; Fm = (Fm + Fm.T) / 2; Fm[0, :] = 0; Fm[:, 0] = 0
    ar = (C3[0, 0, :] + C3[0, :, 0] + C3[:, 0, 0]); ar[0] = C3[0, 0, 0]
    # le profil mesuré, et la marche qui lui correspond : la règle lit aussi une part p des paires dont le produit est entre Q et 4 Q
    pf = moy["profil"]; epf = err(lambda j: j["profil"]); f12 = profil if profil is not None else (float(np.clip(pf[1 - DMIN], 0, 1)), float(np.clip(pf[2 - DMIN], 0, 1)))
    pm = float(np.clip(f12[0] - 0.5 + f12[1], 0, 1)); pfn = moy["profil_niveaux"]; epfn = err(lambda j: j["profil_niveaux"])
    # le modèle géométrique : la géométrie prêtée par la section précédente, puis celle du cube, puis celle du cube avec le bord de lecture mesuré
    tg = np.arange(0.0, 0.9001, 0.0125); modeles = {}; th3 = math.log(3) / um; bornes = np.concatenate([[wd], tho[2:]]); fp = (paires["A"], paires["c"]) if paires else None
    if paires and etages: modeles["pretee"] = dict(A=paires["A"], c=paires["c"], strates=[etages[z] for z in (0, 1, 2)], rampe=None, faces=None, trois=None)
    modeles["cube"] = dict(A=A, c=c, strates=[moy["gros"], st[1], st[2]], rampe=None, faces=fp, trois=(moy["trois"], th3))
    modeles["cube_marche"] = dict(A=A, c=c, strates=[moy["gros"], st[1], st[2]], rampe=pm, faces=fp, trois=(moy["trois"], th3))
    if ppcm is not None: modeles["cube_ppcm"] = dict(A=A, c=c, strates=[moy["gros"], st[1], st[2]], rampe="ppcm", faces=fp, trois=(moy["trois"], th3))
    for nom, mo in modeles.items():
        gm = geometrie3(mo["A"], mo["c"], {z: mo["strates"][z] for z in range(3)}, tg, largeur=wd, debord=None if mo["rampe"] is None else (ppcm if mo["rampe"] == "ppcm" else marche(mo["rampe"])), faces=mo["faces"], trois=mo["trois"], bornes=bornes)
        mo["membre"] = gm["membre"].tolist()
        for cle_ in ("regle", "deux"):
            mo[cle_] = gm[cle_]["part"].tolist(); mo["ecart_" + cle_] = float(np.mean(np.abs(np.interp(thf, tg, gm[cle_]["part"]) - moy[cle_])[thf <= 0.8 * mo["A"]]))
            k_ = int(np.argmax(gm[cle_]["part"])); mo["max_" + cle_] = float(gm[cle_]["part"][k_]); mo["theta_" + cle_] = float(tg[k_])
    e_ = lambda cle_: err(lambda j: j[cle_]).tolist()
    res = dict(u0=u0, u1=u1, points=int(m.sum()), x0=float(x[0]), x1=float(x[-1]), motifs=NP, seuils=D["seuils"], groupes=D["groupes"], theta=th.tolist(), largeur=wd, defaut_somme=defaut, defaut_ombres=defaut_o, defaut_etage2=defaut_2,
               strates=st, err_strates=est.tolist(), trois=moy["trois"], gros=moy["gros"], reste_prevu=reste_prevu, a3g_contrib=moy["gY"].tolist(), err_a3g_contrib=e_("gY"), restes=moy["restes"], err_restes=float(err(lambda j: j["restes"])), puissances=moy["puissances"], contrib=C3.tolist(), err_contrib=econ.reshape(K1, K1, K1).tolist(),
               contrib_reunie=con_s.reshape(K1, K1, K1).tolist(), err_contrib_reunie=econ_s.reshape(K1, K1, K1).tolist(), prediction=pred.reshape(K1, K1, K1).tolist(), volume_region=vtot, chi2=chi, correlation=corr,
               coquilles=dict(somme=scoq.tolist(), theta=theta_coq.tolist(), cellules=ncoq.tolist(), contrib=coq.tolist(), err=ecoq.tolist(), uniforme=pcoq.tolist()), volume_cellule=vol, uniformite=unif,
               a3=moy["aa"].tolist(), c3=moy["cc"].tolist(), a3_contrib=moy["aY"].tolist(), c3_contrib=moy["cY"].tolist(), sous_bandes=sbd, err_a3_contrib=e_("aY"), err_c3_contrib=e_("cY"), bords=bd, err_bords=ebd,
               a3_modele=(rho * volume_cube(np.minimum(th, A) - wd, c - 3 * wd)).tolist(), c3_modele=[float(pred[np.all(idx > j, axis=0)].sum()) for j in range(KC)],
               faces=dict(carte=Fm.tolist(), a2=moy["face_aY"].tolist(), c2=moy["face_cY"].tolist(), bords=bdf, err_bords=ebdf), aretes=ar.tolist(),
               membre=moy["membre"].tolist(), err_membre=e_("membre"), theta_ombre=tho.tolist(),
               theta_fin=thf.tolist(), seuils_fins=[D["seuils"][k] for k in fin], deux=moy["deux"].tolist(), err_deux=e_("deux"), regle=moy["regle"].tolist(), err_regle=e_("regle"),
               t2=moy["t2"].tolist(), deux_cube=moy["deux_cube"].tolist(), regle_cube=moy["regle_cube"].tolist(), lu_deux=moy["lu_deux"].tolist(), err_lu_deux=e_("lu_deux"), lu_regle=moy["lu_regle"].tolist(), err_lu_regle=e_("lu_regle"),
               lu_deux_profil=moy["lu_deux_profil"].tolist(), err_lu_deux_profil=e_("lu_deux_profil"), lu_regle_profil=moy["lu_regle_profil"].tolist(), err_lu_regle_profil=e_("lu_regle_profil"),
               niveaux_regle=com, niveaux_fins=cf, t1_ressemblance=moy["t1_ressemblance"].tolist(),
               profil=dict(ecart=list(range(DMIN, DMAX + 1)), regle=pf.tolist(), err=epf.tolist(), masse=moy["profil_masse"].tolist(), temoin=moy["temoin"].tolist(), err_temoin=e_("temoin"), temoin_masse=moy["temoin_masse"].tolist(), utilise=list(f12), marche=pm, marche_profil=profil_debord(marche(pm)).tolist(), ppcm_profil=profil_debord(ppcm).tolist() if ppcm is not None else None,
                           niveaux=[D["groupes"][j] for j in com], par_niveau=[[float(v) if np.isfinite(v) else None for v in l] for l in pfn], err_par_niveau=[[float(v) if np.isfinite(v) else None for v in l] for l in epfn], masse_par_niveau=moy["profil_niveaux_masse"].tolist(),
                           deux_lues=[float(moy["deux_lues"]), float(err(lambda j: j["deux_lues"])), float(moy["masses_lues"][0])], trois_lues=[float(moy["trois_lues"]), float(err(lambda j: j["trois_lues"])), float(moy["masses_lues"][1])]),
               ombre=ombre.tolist(), err_ombre=e_ombre.tolist(), modeles=modeles, theta_modele=tg.tolist(), paires=paires, strates_pretees=[etages[z] for z in (0, 1, 2)] if etages else None)
    bas = [a_ for a_, j in enumerate(com) if th[j] <= 0.8 * A]
    res["ecart_cellules"] = {cle_: [float(np.mean([abs(res[cle_][cf[a_]] - res["lu_" + cle_ + suf][com[a_]]) for a_ in bas])) for suf in ("", "_profil")] for cle_ in ("regle", "deux")}
    if bavard:
        print(f"\nfenêtre u ∈ [{u0:.2f}, {u1:.2f}] : x de {res['x0']:.3g} à {res['x1']:.3g}, {res['points']} points, {NP} motifs ; largeur d'une tranche groupée : {wd:.4f} en θ")
        print(f"  la somme des {nc} cellules redonne Σ Λ Λ Λ à {defaut:.0e} près, celle des cases de chaque ombre aussi ({defaut_o:.0e}) ; l'étage 2 relu sur les cellules est celui des sommes H à {defaut_2:.0e} près")
        print(f"  somme des contributions : {100 * con.sum():.2f} % ; somme des puissances des cellules : {100 * moy['puissances']:.0f} % (les cellules ne sont pas orthogonales : on raisonne sur les contributions)")
        print(f"  les strates : volume (aucun membre au niveau 1) {100 * st[0]:.1f} ± {100 * est[0]:.1f} % ; faces (un membre au niveau 1) {100 * st[1]:.1f} ± {100 * est[1]:.1f} % ; arêtes (deux) {100 * st[2]:.1f} ± {100 * est[2]:.1f} % ; sommet {100 * st[3]:.2f} %"
              + (f"\n     (prêtées par la section précédente, d'après les étages au niveau Q = 1 des 50 motifs : {100 * etages[0]:.1f}, {100 * etages[1]:.1f}, {100 * etages[2]:.1f} %)" if etages else ""))
        print(f"     dans le volume : cellules où un conducteur vaut 3 : {100 * moy['trois']:.1f} % ; cellules où un niveau dépasse {D['seuils'][-1]} (un reste) : {100 * moy['restes']:.1f} ± {100 * res['err_restes']:.1f} % (remplissage uniforme, ci-dessous : {100 * reste_prevu:.1f} %)")
        print("  le volume, par coquilles (cellules dont les trois tranches sont des doubles octaves ; somme des trois rangs ; Σ θ au milieu des tranches) :")
        print("     somme   Σ θ      cellules   contribution        remplissage uniforme      densité mesurée (par unité de θ³)")
        for i, s in enumerate(scoq):
            if ncoq[i]: print(f"      {s:>3}   {theta_coq[i]:5.2f}     {ncoq[i]:>4}      {100 * coq[i]:6.2f} ± {100 * ecoq[i]:4.2f} %         {100 * pcoq[i]:6.2f} %               {coq[i] / ncoq[i] / vol:6.2f} ± {ecoq[i] / ncoq[i] / vol:4.2f}")
        print(f"  les bords : la contribution du cube {{4 < q_i, tous les niveaux ≤ θ}} suit ρ fois le volume de {{w ≤ θ_i ≤ θ, Σ θ_i ≥ c}} (w = {wd:.3f} : le conducteur 4) pour c = {c:.3f} ± {ebd['c']:.3f} et ρ = {rho:.2f} ± {ebd['densite']:.2f} ({bd['points']} niveaux) : q₁ q₂ q₃ ≥ x / {math.exp((1 - c) * um):.0f}")
        print(f"     toute la musique de ces cellules ({100 * moy['gros']:.1f} %) vaut alors ρ fois le volume de {{w ≤ θ_i ≤ A, Σ θ_i ≥ c}} pour A = {A:.3f} ± {ebd['A']:.3f}, soit q ≤ x / {math.exp((1 - A) * um):.1f}")
        print("     par sous-bande de fréquences : " + " ; ".join(f"γ de {b_['bande'][0]} à {b_['bande'][1]} : c = {b_['c']:.3f} ± {b_['err_c']:.3f} (x / {math.exp((1 - b_['c']) * um):.0f}), A = {b_['A']:.3f} ± {b_['err_A']:.3f}" for b_ in sbd))
        if paires: print(f"     sur la carte des paires, dans la même fenêtre : A = {paires['A']:.3f}, c = {paires['c']:.3f} ; sur les faces du cube (les paires du triplet, 12 niveaux) : A = {bdf['A']:.3f} ± {ebdf['A']:.3f}, c = {bdf['c']:.3f} ± {ebdf['c']:.3f}")
        print("     niveau θ :                    " + " ".join(f"{t:6.3f}" for t in th))
        print("     cube, contribution (%) :      " + " ".join(f"{100 * v:6.1f}" for v in res["a3g_contrib"])); print("       ± :                         " + " ".join(f"{100 * v:6.1f}" for v in res["err_a3g_contrib"]))
        print("       ρ · volume (%) :            " + " ".join(f"{100 * v:6.1f}" for v in res["a3_modele"]))
        print("     coin, contribution (%) :      " + " ".join(f"{100 * v:6.1f}" for v in res["c3_contrib"])); print("       ± :                         " + " ".join(f"{100 * v:6.1f}" for v in res["err_c3_contrib"]))
        print("       ρ · volume (%) :            " + " ".join(f"{100 * v:6.1f}" for v in res["c3_modele"])); print("       sa puissance (%) :          " + " ".join(f"{100 * v:6.1f}" for v in res["c3"]))
        ud, us, uh = unif["dedans"], unif["dedans_reunies"], unif["dehors"]
        print(f"  uniformité : {ud['cellules']} cellules entièrement dans la région (volume {unif['dedans_volume']:.3f}) portent {100 * ud['total']:.1f} ± {100 * unif['dedans_total_erreur']:.1f} % de la musique : densité moyenne {ud['moyenne']:.2f}, écart-type {ud['ecart_type']:.2f}, incertitude médiane d'une cellule {ud['erreur_mediane']:.2f}")
        print(f"     en réunissant les cellules qui ne diffèrent que par l'ordre des membres ({us['cellules']} cellules) : densité moyenne {us['moyenne']:.2f}, écart-type {us['ecart_type']:.2f}, incertitude médiane {us['erreur_mediane']:.2f}")
        print("     selon le plus petit des trois rangs : " + " ; ".join(f"{p['rang']} : {p['densite']:.2f} ± {p['err']:.2f} ({p['cellules']})" for p in unif["par_petit"]))
        print("     selon le plus grand :                 " + " ; ".join(f"{p['rang']} : {p['densite']:.2f} ± {p['err']:.2f} ({p['cellules']})" for p in unif["par_grand"]))
        print(f"     {uh['cellules']} cellules entièrement sous le plan Σ θ = c portent {100 * uh['total']:.2f} ± {100 * unif['dehors_total_erreur']:.2f} % ; cellules du volume : corrélation avec le remplissage uniforme {100 * corr:.0f} %, écart quadratique moyen {math.sqrt(chi):.1f} incertitude")
        print("  un seul membre découpé, les deux autres gardés (moyenne des trois membres) : contribution de chaque tranche fine, en %")
        print("     q ≤ :       " + " ".join(f"{('2^' + str(int(round(math.log2(q))))) if q > 4 else q:>5}" for q in D["seuils"]) + "  reste"); print("     mesuré :    " + " ".join(f"{100 * v:5.1f}" for v in res["membre"])); print("     ± :         " + " ".join(f"{100 * v:5.1f}" for v in res["err_membre"]))
        for nom, mo in modeles.items():
            hm = mo["membre"]; print(f"     {dict(pretee='prêtée :   ', cube='cube :     ')[nom]} " + " ".join(f"{100 * v:5.1f}" for v in [hm[-3], hm[-2]] + list(hm[:-3]) + [hm[-1]]) + "    (modèle géométrique ; la tranche « ≤ 2^3 » y va du niveau du conducteur 4 à celui du conducteur 8)") if nom in ("pretee", "cube") else None
        print("  la carte moyenne des faces (un membre au niveau 1 ; contribution de chaque case, en %, moitié supérieure, la case et sa symétrique ensemble, les trois faces ensemble) :")
        noms = ["1", "3"] + [f"≤4^{k}" for k in range(2, KC)] + ["reste"]
        print("            " + " ".join(f"{n:>6}" for n in noms[1:]))
        for k in range(1, K1): print(f"    {noms[k]:>6}  " + " ".join((f"{100 * 3 * Fm[k, l] * (1 if k == l else 2):6.2f}" if l >= k else "      ") for l in range(1, K1)))
        print("  les arêtes (deux membres au niveau 1), par tranche du troisième : " + " ".join(f"{100 * v:.2f}" for v in ar[1:]) + " %")
        print("  le profil de lecture de la règle : ⟨T1, cellule⟩ / ⟨E, cellule⟩ sur les cellules où seule la paire de plus petits rangs peut être lue ; écart = somme de ses deux rangs − niveau ; le modèle dit 1 jusqu'à 0, 1/2 en 1, 0 ensuite")
        print("     écart :       " + " ".join(f"{d:>6}" for d in res["profil"]["ecart"])); print("     vraie règle : " + " ".join(f"{v:6.2f}" for v in pf)); print("     ± :           " + " ".join(f"{v:6.2f}" for v in epf))
        print("     masse (%) :   " + " ".join(f"{100 * v:6.1f}" for v in res["profil"]["masse"]))
        print("     témoin, l'étage 2 (lecture connue : 1 jusqu'à l'écart 0, 0 ensuite ; écart = plus petit rang − niveau, les deux autres membres hors de portée) :")
        tm = lambda v, f_: " ".join((f_.format(a_) if -3 <= d_ <= 3 else "      ") for d_, a_ in zip(res["profil"]["ecart"], v))
        print("     étage 2 :     " + tm(res["profil"]["temoin"], "{:6.2f}")); print("     ± :           " + tm(res["profil"]["err_temoin"], "{:6.2f}")); print("     masse (%) :   " + tm([100 * v for v in res["profil"]["temoin_masse"]], "{:6.1f}"))
        dl, tl = res["profil"]["deux_lues"], res["profil"]["trois_lues"]
        print(f"     cellules où deux paires sont lues : {dl[0]:.2f} ± {dl[1]:.2f} (masse {100 * dl[2]:.1f} %) ; où les trois le sont : {tl[0]:.2f} ± {tl[1]:.2f} (masse {100 * tl[2]:.1f} %)")
        print("     niveau par niveau (écarts −1, 0, 1, 2, 3) : " + " ; ".join(f"q ≤ {D['groupes'][j]} : " + " ".join((f"{v:.2f}" if np.isfinite(v) else "–") for v in pfn[a_]) for a_, j in enumerate(com) if j >= 3))
        print(f"     profil retenu pour les écarts 1 et 2 : {f12[0]:.2f} et {f12[1]:.2f} ; la loi la plus simple qui le donne : la règle lit toutes les paires dont le produit est ≤ Q, et une part {pm:.2f} de celles dont il est entre Q et 4 Q (profil de cette loi, écarts 0 à 4 : " + ", ".join(f"{v:.2f}" for v in res["profil"]["marche_profil"]) + ")")
        if ppcm is not None: print("     ce que le plus petit commun multiple fait attendre (loi_ppcm : la paire est lue si q q' / pgcd ≤ Q), écarts 0 à 4 : " + ", ".join(f"{v:.2f}" for v in res["profil"]["ppcm_profil"]))
        print("  la lecture, niveau par niveau. « cellules » : somme des contributions des cellules, pondérées par 1 − (lectures − 1)² ; bord net : la règle lit les paires dont le produit des conducteurs est ≤ q ; profil : avec le profil mesuré")
        print("     q ≤       θ        règle : vraie         cellules, bord net   cellules, profil      T2 − T1 : vrai       cellules, bord net   cellules, profil     signal relu (bord net) : règle, T2 − T1   ressemblance T1")
        for j, q in enumerate(D["groupes"]):
            a = com.index(j) if j in com else None; f = cf[a] if a is not None else None
            print(f"  {q:>8}   {th[j]:5.3f}     " + (f"{100 * res['regle'][f]:6.1f} ± {100 * res['err_regle'][f]:3.1f} %" if a is not None else "       –       ") + f"       {100 * res['lu_regle'][j]:6.1f} ± {100 * res['err_lu_regle'][j]:3.1f} %     {100 * res['lu_regle_profil'][j]:6.1f} ± {100 * res['err_lu_regle_profil'][j]:3.1f} %      "
                  + (f"{100 * res['deux'][f]:6.1f} ± {100 * res['err_deux'][f]:3.1f} %" if a is not None else "       –       ") + f"       {100 * res['lu_deux'][j]:6.1f} ± {100 * res['err_lu_deux'][j]:3.1f} %     {100 * res['lu_deux_profil'][j]:6.1f} ± {100 * res['err_lu_deux_profil'][j]:3.1f} %          {100 * res['regle_cube'][j]:7.1f}, {100 * res['deux_cube'][j]:7.1f} %          "
                  + (f"{100 * res['t1_ressemblance'][a]:5.1f} %" if a is not None else "   –"))
        print(f"     écart moyen entre la mesure et la lecture cellule par cellule, aux niveaux θ ≤ 0,8 A : règle {100 * res['ecart_cellules']['regle'][0]:.1f} point (bord net), {100 * res['ecart_cellules']['regle'][1]:.1f} (profil) ; deux étages {100 * res['ecart_cellules']['deux'][0]:.1f} et {100 * res['ecart_cellules']['deux'][1]:.1f}")
        print(f"  les étages mesurés, aux seuils fins ({NP} motifs) :")
        print("     q ≤ :            " + " ".join(f"{('2^' + str(int(round(math.log2(q))))) if q > 4 else q:>5}" for q in res["seuils_fins"])); print("     θ :              " + " ".join(f"{t:5.3f}" for t in thf))
        print("     règle (%) :      " + " ".join(f"{100 * v:5.1f}" for v in res["regle"])); print("     deux étages (%) :" + " ".join(f"{100 * v:5.1f}" for v in res["deux"])); print("     ± :              " + " ".join(f"{100 * v:5.1f}" for v in res["err_deux"]))
        kd = int(np.argmax(res["deux"])); kr = int(np.argmax(res["regle"]))
        print(f"     maximum des deux étages : {100 * res['deux'][kd]:.1f} ± {100 * res['err_deux'][kd]:.1f} % pour q ≤ {res['seuils_fins'][kd]} (θ = {thf[kd]:.3f}) ; de la règle : {100 * res['regle'][kr]:.1f} ± {100 * res['err_regle'][kr]:.1f} % pour q ≤ {res['seuils_fins'][kr]} (θ = {thf[kr]:.3f})")
        titres = dict(pretee="géométrie prêtée (bords des paires, strates du niveau 1), bord de lecture net", cube="géométrie mesurée sur le cube, bord de lecture net", cube_marche="géométrie mesurée sur le cube, lecture qui déborde (profil mesuré)", cube_ppcm="géométrie mesurée sur le cube, lecture par le plus petit commun multiple")
        print("  le modèle géométrique (musique uniforme sur la région ; part expliquée = 1 − moyenne de (lectures − 1)²) :")
        for nom, mo in modeles.items():
            print(f"     {titres[nom]:<82} A = {mo['A']:.3f}, c = {mo['c']:.3f}, strates {' '.join(f'{100 * v:.1f}' for v in mo['strates'])} : deux étages au plus {100 * mo['max_deux']:.1f} % en θ = {mo['theta_deux']:.3f}, règle au plus {100 * mo['max_regle']:.1f} % en θ = {mo['theta_regle']:.3f} ; écart moyen à la mesure (θ ≤ 0,8 A) : {100 * mo['ecart_deux']:.1f} et {100 * mo['ecart_regle']:.1f} points")
        print("  l'ombre du cube (un membre gardé tel quel, les deux autres découpés en octaves ; moyenne des trois ombres et des motifs) : contribution par case, en %, selon la somme des rangs")
        rang = np.add.outer(np.arange(K + 1), np.arange(K + 1)); interieur = np.zeros((K + 1, K + 1), bool); interieur[2:K, 2:K] = True
        for s in range(4, 2 * K - 1, 2):
            sel = interieur & ((rang == s) | (rang == s + 1))
            if sel.sum(): print(f"     rangs {s:>2}–{s + 1:<2} (θ + θ' ≈ {(s - 0.5) * math.log(2) / um:4.2f}) : {int(sel.sum()):>3} cases, {100 * ombre[sel].mean():6.3f} % par case")
    return res

# ------------------------------------------------------------------------------------------------ contrôles
def tranches_brutes(H, k, qs, K, M):
    """les tranches D_0, …, D_{K−1} du membre k, pour tous les impairs m ≤ M, conducteur par conducteur : Π_{p | q} τ_p(m)"""
    mm = np.arange(1, M + 1, 2); Dk = np.zeros((K, len(mm))); Dk[0] = 1.0
    for q, fq, kq in qs:
        b = [jt.beta2(p, H, k) for p in fq]
        if None in b: continue
        t = np.ones(len(mm))
        for p, bp in zip(fq, b): t *= np.where(mm % p == 0, -1.0, bp)
        Dk[kq] += t
    return Dk

def brut(N, nom, seuils, grille, fichier_motifs):
    """le programme C contre la force brute : les poids recalculés conducteur par conducteur, tous les motifs, toutes les sommes"""
    K = len(seuils); KC = K // 2 + 1; QMAX = seuils[-1]; M = N + 64; Lam = jt.crible_lambda(M)[1::2]; P = jt.lire_poids(fichier_motifs); NP = len(P)
    qs = [(q, facteurs(q), next(i for i, s in enumerate(seuils) if q <= s)) for q in range(3, QMAX + 1, 2) if mobius(q) != 0]
    X = np.fromfile(grille, dtype=np.int64); X = X[X <= N]; G = len(X); nvp = KC ** 3 + 3 * K * K + 3 * K + 1
    Dn = np.fromfile(nom, dtype=np.float64).reshape(G, NP, nvp); nn = (N + 1) // 2; pos = (X + 1) // 2          # nombre d'impairs ≤ X
    cumul = lambda v: np.concatenate([np.zeros(v.shape[:-1] + (1,)), np.cumsum(v, axis=-1)], axis=-1)[..., pos]
    pire = dict(F=0.0, G=0.0, H=0.0, V=0.0); ecart = lambda a, b: float(np.max(np.abs(a - b) / (1 + np.abs(b))))
    for ip, (H, *_) in enumerate(P):
        t = [0, H[1] // 2, H[2] // 2]; Dk = [tranches_brutes(H, k, qs, K, M)[:, t[k]:t[k] + nn] for k in range(3)]; L = [Lam[t[k]:t[k] + nn] for k in range(3)]
        C = [np.concatenate([d[:2], d[2::2] + d[3::2]]) for d in Dk]; A = Dn[:, ip, :]
        for k0 in range(KC):
            v = cumul(np.einsum("an,bn->abn", C[1] * C[0][k0][None, :], C[2]).reshape(KC * KC, nn)); pire["F"] = max(pire["F"], ecart(A[:, k0 * KC * KC:(k0 + 1) * KC * KC], v.T))
        o = KC ** 3
        for i in range(3):
            j, l = [a for a in range(3) if a != i]
            v = cumul(np.einsum("an,bn->abn", Dk[j] * L[i][None, :], Dk[l]).reshape(K * K, nn)); pire["G"] = max(pire["G"], ecart(A[:, o + i * K * K:o + (i + 1) * K * K], v.T))
        o += 3 * K * K
        for i in range(3):
            j, l = [a for a in range(3) if a != i]
            v = cumul(Dk[i] * (L[j] * L[l])[None, :]); pire["H"] = max(pire["H"], ecart(A[:, o + i * K:o + (i + 1) * K], v.T))
        v = cumul(L[0] * L[1] * L[2]); pire["V"] = max(pire["V"], ecart(A[:, o + 3 * K], v))
    print(f"programme C contre force brute, N = {N}, {len(qs) + 1} conducteurs jusqu'à {QMAX}, {NP} motifs, {G} points : écarts relatifs maximaux F {pire['F']:.1e}, G {pire['G']:.1e}, H {pire['H']:.1e}, V {pire['V']:.1e}")
    return dict(N=N, conducteurs=len(qs) + 1, qmax=QMAX, motifs=NP, points=G, **pire)

def controle_etages(Cj, D1, D2):
    """les vrais étages sans passer par le cube : la règle (crible_conducteurs_triplets.c) et l'étage 2 (crible_etages_triplets.c), qui partent
    tous deux de n = 1 ; on doit retrouver les parts « règle » et « deux étages » de la mesure, où l'étage 2 vient des sommes du cube"""
    pire = 0.0; K = D1["K"]; NP = D1["NP"]; motifs = [tuple(H) for H in Cj["motifs"]]; ip1 = [D1["motifs"].index(H) for H in motifs]; assert D2["motifs"] == D1["motifs"] and D2["seuils"] == D1["seuils"]
    for w in Cj["fenetres"]:
        m = (D1["U"] >= w["u0"]) & (D1["U"] <= w["u1"]); u = D1["U"][m]; x = D1["X"][m]; rx = np.sqrt(x); B = Bande(u, w["u0"], w["u1"]); ks = [D1["seuils"].index(q) for q in w["seuils_fins"]]
        A1 = np.array(D1["A"][m]); A2 = np.array(D2["A"][m]); deux = np.zeros(len(ks)); regle = np.zeros(len(ks))
        for ip in ip1:
            SH = D1["SH"][ip]; Y = B(lisse(u, ((A1[:, NP * K + 1 + ip] - SH * x) / rx)[None, :]))[0]; yy = Y @ Y
            T1 = B(lisse(u, (SH * (A1[:, ip * K:(ip + 1) * K][:, ks] - 3 * x[:, None]) / rx[:, None]).T)); T2 = B(lisse(u, ((A2[:, ip * K:(ip + 1) * K][:, ks] - 3 * SH * x[:, None]) / rx[:, None]).T))
            deux += (1 - np.sum((Y[None, :] - (T2 - T1)) ** 2, axis=1) / yy) / len(ip1); regle += (1 - np.sum((Y[None, :] - T1) ** 2, axis=1) / yy) / len(ip1)
        pire = max(pire, float(np.max(np.abs(deux - np.array(w["deux"])))), float(np.max(np.abs(regle - np.array(w["regle"])))))
    print(f"les étages recalculés sans le cube (crible_conducteurs_triplets.c et crible_etages_triplets.c, depuis n = 1), {len(motifs)} motifs, {len(Cj['fenetres'])} fenêtres, {len(ks)} seuils : les parts « règle » et « deux étages » diffèrent de celles de la mesure d'au plus {pire:.1e}")
    return dict(motifs=len(motifs), fenetres=len(Cj["fenetres"]), seuils=len(ks), ecart=pire)

def croise(D, nom_etage2):
    """l'étage 2 relu sur le cube (Σ_i facteur_i · Σ_{k ≤ seuil} H_i[k]) contre celui de crible_etages_triplets.c, aux seuils communs ;
    les deux cribles ne partent pas du même entier : on compare les accroissements depuis le premier point commun"""
    D2 = jt.lire_etage(nom_etage2); K = D["K"]; KC = D["KC"]; G = D["G"]; p0 = D["p0"]; assert D2["etage"] == 2 and D2["G"] >= p0 + G and np.array_equal(D2["X"][p0:p0 + G], D["X"])
    com = [q for q in D["seuils"] if q in D2["seuils"]]; ia = [D["seuils"].index(q) for q in com]; ib = [D2["seuils"].index(q) for q in com]; o = KC ** 3 + 3 * K * K
    K2 = D2["K"]; NP2 = D2["NP"]; pire = dict(X2=0.0, U=0.0, V=0.0)
    for ip, H in enumerate(D["motifs"]):
        jp = D2["motifs"].index(H); w = D["W"][ip]
        for a in range(0, G, 2000):
            A = np.array(D["A"][a:a + 2000, ip, :]); B2 = np.array(D2["A"][p0 + a:p0 + a + len(A)])
            Hc = [np.cumsum(A[:, o + i * K:o + (i + 1) * K], axis=1) for i in range(3)]; x2 = sum(w[i] * Hc[i] for i in range(3))[:, ia]; ref2 = B2[:, jp * K2:(jp + 1) * K2][:, ib]
            if a == 0: base = (x2[0].copy(), ref2[0].copy(), [A[0, o + i * K] for i in range(3)], [B2[0, NP2 * K2 + 3 * jp + (2 - i)] for i in range(3)], A[0, o + 3 * K], B2[0, NP2 * K2 + 3 * NP2 + jp])
            d = (x2 - base[0]) - (ref2 - base[1]); pire["X2"] = max(pire["X2"], float(np.max(np.abs(d) / (1 + np.abs(ref2 - base[1])))))
            for i in range(3):                                            # H_i[0] = Σ Λ Λ de la paire gardée quand le membre i est remplacé
                du = (A[:, o + i * K] - base[2][i]) - (B2[:, NP2 * K2 + 3 * jp + (2 - i)] - base[3][i]); pire["U"] = max(pire["U"], float(np.max(np.abs(du) / (1 + np.abs(B2[:, NP2 * K2 + 3 * jp + (2 - i)] - base[3][i])))))
            dv = (A[:, o + 3 * K] - base[4]) - (B2[:, NP2 * K2 + 3 * NP2 + jp] - base[5]); pire["V"] = max(pire["V"], float(np.max(np.abs(dv) / (1 + np.abs(B2[:, NP2 * K2 + 3 * NP2 + jp] - base[5])))))
    print(f"l'étage 2 relu sur le cube contre crible_etages_triplets.c : {D['NP']} motifs, {len(com)} seuils communs (de {com[0]} à {com[-1]}), {G} points de x = {D['X'][0]:.4g} à {D['X'][-1]:.4g} : "
          f"écarts relatifs maximaux des accroissements : X2 {pire['X2']:.1e}, paires Σ Λ Λ {pire['U']:.1e}, triplets Σ Λ Λ Λ {pire['V']:.1e}")
    return dict(motifs=D["NP"], seuils_communs=len(com), points=G, **pire)

if __name__ == "__main__":
    mode = sys.argv[1]; entiers = lambda f: [int(float(s)) for s in open(f).read().split()]
    if mode == "brut":
        r = brut(int(float(sys.argv[2])), sys.argv[3], entiers(sys.argv[4]), sys.argv[5], sys.argv[6]); json.dump(r, open(f"cube_brut_{float(r['N']):.0e}_{r['qmax']}.json", "w"))
    elif mode == "croise":
        D = lire(sys.argv[2]); json.dump(croise(D, sys.argv[3]), open(f"cube_croise_{float(D['N']):.0e}.json", "w"))
    elif mode == "etages":
        Cj = json.load(open(sys.argv[2])); r = controle_etages(Cj, jt.lire(sys.argv[3]), jt.lire_etage(sys.argv[4])); json.dump(r, open(f"cube_etages_{float(Cj['N']):.0e}.json", "w"))
    elif mode == "mesure":
        D = lire(sys.argv[2]); D1 = jt.lire(sys.argv[3]); etiq = f"{float(D['N']):.0e}"; t0 = time.time()
        Cj = {(w["u0"], w["u1"]): w["bords"] for w in json.load(open(sys.argv[4]))["fenetres"]} if len(sys.argv) > 4 else {}
        Ej = {(w["u0"], w["u1"]): carte.strates(3, w) for w in json.load(open(sys.argv[5]))["fenetres"]} if len(sys.argv) > 5 else {}
        print(f"Cube des triplets : crible jusqu'à {etiq} ({D['secondes']} s), {D['G']} points à partir de x = {D['X'][0]:.4g}, {D['NP']} motifs, {D['K']} seuils de 1 à {D['seuils'][-1]}, {D['KC']} tranches groupées : {(D['KC'] + 1) ** 3} cellules, bande {BANDE[0]:.0f}–{BANDE[1]:.0f}")
        ppcm, pg = loi_ppcm(D["motifs"]); print(f"loi du plus petit commun multiple : les deux conducteurs ont un facteur commun pour {100 * pg:.1f} % de la musique ; P(pgcd ≥ 5, 7, 11, 13, 25, 35) = " + ", ".join(f"{float(ppcm(math.log(v) / math.log(4))):.3f}" for v in (5, 7, 11, 13, 25, 35)))
        res = dict(N=D["N"], seuils=D["seuils"], groupes=D["groupes"], motifs=[list(H) for H in D["motifs"]], secondes_crible=D["secondes"], bande=list(BANDE), blocs=NB, ppcm_commun=pg,
                   fenetres=[cube_fenetre(D, D1, a, b, paires=Cj.get((a, b)), etages=Ej.get((a, b)), ppcm=ppcm) for a, b in fenetres(D, debut=14.0)])
        json.dump(res, open(f"cube_{etiq}.json", "w")); print(f"\n({time.time() - t0:.0f} s)")
