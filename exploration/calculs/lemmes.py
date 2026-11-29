# lemmes.py : ce qu'on peut démontrer sur la carte des conducteurs (section « Trois lemmes sur la carte » du README ; figure lemmes_carte.png)
#
# Les sections « La carte des conducteurs » et « Le cube des triplets » mesurent une géométrie : un bord du haut, un bord du bas,
# une règle dont la lecture déborde. Ce programme vérifie trois énoncés qui se démontrent, et ce qu'ils prédisent sur ces cartes.
#
# 1. LE BORD DU HAUT (mode « euler »). Le « presque Λ » d'une paire (p, p + h) est S(h) · L_Q, L_Q(m) = Σ_{q ≤ Q} Π_{p | q} τ_p(m),
#    τ_p = −1 si p divise m, 1/(p − 2) sinon (q impair, sans facteur carré, premier à h). Sur un nombre premier m > Q, il vaut
#        S(h) · L_Q(m) = ln Q + γ + ln 2 + Σ_{p | h, p impair} ln p / (p − 1) + o(1)          (γ : la constante d'Euler),
#    car la série de Dirichlet des poids vaut ζ(s + 1) · G(s), avec S(h) · G(0) = 1 et G'/G(0) = Σ_{p | 2h} ln p / (p − 1).
#    Chaque octave de conducteurs ajoute donc ln 2, et le poids atteint ln m pour Q = m / e^γ'', γ'' = γ + ln 2 + Σ ln p/(p − 1) ;
#    il le dépasse jusqu'à Q = m, où le conducteur q = m retire d'un coup S(h) · (1 + 1/(m − 2)). Le bord du haut des cartes
#    doit donc être en θ = A = 1 − γ''/ln x. Pour les triplets, mêmes formules avec les poids de l'étage 2 :
#        γ''  =  γ + Σ_p [ln p/(p − 1) − β_p ln p/(1 + β_p)],     β_p = 1/(p − ν_p), ou 0 si p est écarté.
# 2. LES BORDS, ÉCART PAR ÉCART, ET LE SILENCE (mode « bords », sur le fichier de carte_paires.c). Pour chacun des 30 écarts, le bord
#    du haut mesuré (là où √|c|² s'annule, c étant le coin « reste × reste ») contre la prédiction 1 − γ''(h)/ln x. Et le lemme du
#    silence : une case est une somme, sur les n impairs jusqu'à x, de fonctions de période P ≤ q₁ q₂ ; une telle somme est une
#    fonction périodique de x, de période 2P, et, comme fonction de u = ln x, elle n'a de fréquences qu'au-dessus de π x / P.
#    Dans une bande de fréquences qui s'arrête à γ_max, une case est donc muette tant que q₁ q₂ < π x / γ_max.
# 3. LE DÉBORD DE LA RÈGLE (mode « ppcm »). Identité locale, pour un nombre premier p qui sépare les trois membres d'un triplet
#    (c gardé, a et b remplacés), sur les classes où p ne divise pas le membre gardé :
#        κ_p · τ_p  =  f_a + f_b + f_a f_b − (κ_p − 1),        κ_p = (p − 2)² / ((p − 1)(p − 3)),
#    où τ_p est le poids de la règle (−1 si p divise a ou b, 2/(p − 3) sinon) et f_a, f_b ceux du cube (−1 si p divise ce membre,
#    1/(p − 3) sinon). Le conducteur q de la règle rassemble donc les couples (q_a, q_b) du cube de plus petit commun multiple q
#    (et, avec de petits coefficients négatifs, ceux dont le ppcm divise q). Vérifiée ici en fractions exactes, avec les cas où p ne
#    sépare pas les trois membres. On en tire la part de chaque famille de cellules que la règle doit lire, avec son coefficient.
#
# Usage :
#   python3 lemmes.py euler [carte_1e+10.json cube_5e+08.json]          (une minute ; les deux fichiers : pour comparer aux bords mesurés)
#   python3 lemmes.py bords carte_1e+10.bin                             (le fichier de carte_paires.c ; deux minutes)
#   python3 lemmes.py ppcm [cube_5e+08.json]
# Sorties : lemmes.txt.
import sys, os, json, math, itertools
from fractions import Fraction
import numpy as np
from musique_des_jumeaux import S, BANDE, C2
from musique_des_triplets import serie_singuliere
from musique_plus_loin import Bande
from jusquou import lisse, blocs, fenetres, NB
import jusquou_triplets as jt

GAMMA = 0.57721566490153286
ICI = os.path.dirname(os.path.abspath(__file__))
SOUS_BANDES = ((50, 200), (200, 800), (800, 2500), (2500, 6000))

def premiers(n):
    c = np.ones(n + 1, bool); c[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if c[i]: c[i * i::i] = False
    return np.nonzero(c)[0]

def impairs(h): return [int(p) for p in premiers(max(h, 3)) if p > 2 and h % p == 0]

# ------------------------------------------------------------------------------------------------ 1. le bord du haut
def gamma_paire(h):
    """γ''(h) = γ + ln 2 + Σ_{p | h, p impair} ln p / (p − 1) : sur un nombre premier m > Q, S(h) · L_Q(m) = ln Q + γ''(h) + o(1)"""
    return GAMMA + math.log(2) + sum(math.log(p) / (p - 1) for p in impairs(h))

def gamma_triplet(H, k, pmax=2000000):
    """le même nombre pour le membre k d'un triplet, avec les poids de l'étage 2 : γ + Σ_p [ln p/(p − 1) − β ln p/(1 + β)]"""
    s = GAMMA + math.log(2)                                                       # p = 2 : toujours écarté
    P = premiers(pmax)[1:]; lp = np.log(P); gen = P > max(H) + 1                # au-delà du diamètre, ν_p = 3 : β = 1/(p − 3)
    s += float(np.sum(-lp[gen] / ((P[gen] - 1.0) * (P[gen] - 2.0)))) - 1.0 / pmax        # et la queue, ≈ −∫ dt/t²
    for p in P[~gen]:
        b = jt.beta2(int(p), H, k); s += math.log(p) / (p - 1) - (0.0 if b is None else b * math.log(p) / (1 + b))
    return s

def table_poids(Q, h):
    """β(q) pour q ≤ Q : produit des 1/(p − 2), q impair sans facteur carré premier à h ; 0 sinon"""
    b = np.ones(Q + 1); b[0] = 0.0; b[::2] = 0.0
    for p in premiers(Q)[1:]:
        p = int(p)
        if h % p == 0: b[p::p] = 0.0
        else: b[p::p] *= 1.0 / (p - 2); b[p * p::p * p] = 0.0
    return b

def euler(fichiers):
    print("1. Le poids sur un nombre premier : S(h) · Σ_{q ≤ Q} β(q) − ln Q, contre γ''(h) = γ + ln 2 + Σ_{p | h} ln p/(p − 1)")
    QM = 2 * 10 ** 7; res = dict(convergence=[])
    for h in (2, 6, 10, 30, 42):
        B = np.cumsum(table_poids(QM, h)); g = gamma_paire(h); l = []
        for Q in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 2 * 10 ** 7): l.append(S(h) * B[Q] - math.log(Q))
        print(f"   h = {h:>2} : γ'' = {g:.6f} (e^γ'' = {math.exp(g):.3f}) ; pour Q = 10³, 10⁴, 10⁵, 10⁶, 10⁷, 2·10⁷ : " + ", ".join(f"{v:.6f}" for v in l) + f" ; écart final {l[-1] - g:+.1e}")
        res["convergence"].append(dict(h=h, gamma=g, valeurs=l))
        if h == 2: B2 = B
    assert all(abs(c["valeurs"][-1] - c["gamma"]) < 2e-4 for c in res["convergence"])
    # sur de vrais nombres premiers : L_Q(m) = Σ_{q ≤ Q, m ∤ q} β(q) − Σ_{e ≤ Q/m, m ∤ e} β(e), exactement
    P = premiers(110000); ms = [int(p) for p in P[(P > 99000) & (P < 101000)]]; rapports = [1 / 256, 1 / 64, 1 / 16, 1 / 4, 0.5, 0.999999, 1.0, 2.0, 4.0, 16.0, 64.0, 150.0]
    def L(m, Q):
        Q = int(Q); y = Q // m; hors = lambda z: B2[z] - (B2[z // m] / (m - 2) if z >= m else 0.0)            # Σ_{q ≤ z, m ∤ q} β(q), pour z < m²
        return hors(Q) - (hors(y) if y >= 1 else 0.0)
    T = np.array([[S(2) * L(m, r * m) - math.log(m) for r in rapports] for m in ms])
    print(f"   sur les {len(ms)} nombres premiers m de 99 000 à 101 000 (h = 2) : S(2) · L_Q(m) − ln m, moyenne et écart-type, selon Q/m :")
    print("      Q/m :       " + " ".join(f"{r:>8.4g}" for r in rapports)); print("      moyenne :   " + " ".join(f"{v:8.4f}" for v in T.mean(axis=0))); print("      écart-type :" + " ".join(f"{v:8.4f}" for v in T.std(axis=0)))
    print("      prédit :    " + " ".join(f"{(math.log(r) + gamma_paire(2)) if r < 1 else 0.0:8.4f}" for r in rapports) + f"      (ln(Q/m) + γ + ln 2 avant m ; puis les conducteurs m, 3m, 5m, … reprennent l'excès, {S(2):.4f} pour le premier : le poids oscille autour de ln m)")
    res["premiers"] = dict(rapports=rapports, moyenne=T.mean(axis=0).tolist(), ecart_type=T.std(axis=0).tolist(), m=[ms[0], ms[-1]], n=len(ms))
    assert np.max(np.abs(T.mean(axis=0)[:6] - np.array([math.log(r) + gamma_paire(2) for r in rapports[:6]]))) < 1e-2 and np.max(np.abs(T.mean(axis=0)[-3:])) < 0.05 and abs(T.mean(axis=0)[6] - (gamma_paire(2) - S(2))) < 1e-3
    # une courbe pour la figure : un seul nombre premier, tous les Q
    m = ms[len(ms) // 2]; qs = np.unique(np.round(np.exp(np.linspace(math.log(3), math.log(150 * m), 600))).astype(int)); res["courbe"] = dict(m=m, Q=qs.tolist(), poids=[S(2) * L(m, int(q)) for q in qs])
    # les 30 écarts : la constante, et le bord du haut prédit
    HS = list(range(2, 62, 2)); gs = np.array([gamma_paire(h) for h in HS]); res["ecarts"] = dict(h=HS, gamma=gs.tolist(), moyenne=float(gs.mean()))
    print(f"\n2. Les 30 écarts de 2 à 60 : γ'' va de {gs.min():.3f} (h = 2 : x/{math.exp(gs.min()):.2f}) à {gs.max():.3f} (h = 30 et 60 : x/{math.exp(gs.max()):.2f}) ; moyenne {gs.mean():.4f}, soit x/{math.exp(gs.mean()):.2f}")
    if fichiers:
        CJ = json.load(open(fichiers[0])); print("   bord du haut de la carte des paires (section « La carte des conducteurs ») contre A = 1 − moyenne de γ'' / ln x, x au milieu de la tranche :")
        res["paires"] = []
        for w in CJ["fenetres"]:
            um = 0.5 * (w["u0"] + w["u1"]); Ap = 1 - gs.mean() / um; Am = w["bords"]["A"]; e = w["err_bords"]["A"]
            print(f"      u de {w['u0']:.0f} à {w['u1']:.0f} : prédit A = {Ap:.4f} (x/{math.exp(gs.mean()):.2f}) ; mesuré {Am:.4f} ± {e:.4f} (x/{math.exp((1 - Am) * um):.2f}) ; écart {Am - Ap:+.4f}")
            res["paires"].append(dict(u0=w["u0"], u1=w["u1"], predit=Ap, mesure=Am, err=e))
    # les triplets : la constante de chaque membre, le bord du haut, le reste, la part d'une octave
    if len(fichiers) > 1:
        KJ = json.load(open(fichiers[1])); motifs = [tuple(H) for H in KJ["motifs"]]; gt = np.array([[gamma_triplet(H, k) for k in range(3)] for H in motifs]); lnQ = math.log(KJ["seuils"][-1])
        print(f"\n3. Les triplets ({len(motifs)} motifs, trois membres chacun) : γ'' va de {gt.min():.3f} à {gt.max():.3f} ; moyenne {gt.mean():.4f}, soit x/{math.exp(gt.mean()):.2f}")
        res["triplets"] = dict(gamma=gt.tolist(), moyenne=float(gt.mean()), fenetres=[])
        for w in KJ["fenetres"]:
            u0, u1 = w["u0"], w["u1"]; um = 0.5 * (u0 + u1); Ap = 1 - gt.mean() / um; K = len(w["theta_ombre"]); mb = np.array(w["membre"]); eb = np.array(w["err_membre"])
            u = np.linspace(u0, u1, 6001); pds = np.sin(np.pi * (u - u0) / (u1 - u0)) ** 4                        # la fenêtre de Hann, au carré : le poids de chaque x dans une puissance
            reste = float(np.mean([np.sum(pds * np.where(u > lnQ, 1 - (lnQ + g) / u, 0.0)) / np.sum(pds) for g in gt.ravel()]))
            pleines = [k for k in range(2, K) if w["theta_ombre"][k] <= Ap - 0.03]; octave = math.log(2) / um
            print(f"      u de {u0:.0f} à {u1:.0f} : bord du haut prédit A = {Ap:.3f} ; mesuré sur le cube {w['bords']['A']:.3f} ± {w['err_bords']['A']:.3f}")
            print(f"         au-delà de 2²² (un seul membre découpé) : prédit {100 * reste:+.1f} % de la musique ; mesuré {100 * mb[K]:+.1f} ± {100 * eb[K]:.1f} %")
            print(f"         part d'une octave de conducteurs : prédit ln 2 / ln x = {100 * octave:.2f} % ; mesuré, en moyenne sur les {len(pleines)} octaves sous le bord : {100 * mb[pleines].mean():.2f} %")
            res["triplets"]["fenetres"].append(dict(u0=u0, u1=u1, A_predit=Ap, A_mesure=w["bords"]["A"], A_err=w["err_bords"]["A"], reste_predit=reste, reste_mesure=float(mb[K]), reste_err=float(eb[K]), octave_predite=octave, octave_mesuree=float(mb[pleines].mean()), octaves=len(pleines)))
    return res

# ------------------------------------------------------------------------------------------------ 2. les bords, écart par écart ; le silence
def FAMILLES(HS):
    i = lambda f: [k for k, h in enumerate(HS) if f(h)]
    return [("les 30 écarts", i(lambda h: True)), ("h puissance de 2 (2, 4, 8, 16, 32)", i(lambda h: h & (h - 1) == 0)), ("3 ne divise pas h, autres", i(lambda h: h % 3 != 0 and h & (h - 1) != 0)),
            ("3 divise h", i(lambda h: h % 3 == 0)), ("3 ne divise pas h", i(lambda h: h % 3 != 0))]

def bords(nom):
    import carte
    D = carte.lire(nom); K = D["K"]; K1 = K + 1; nh = len(D["HS"]); iu = np.triu_indices(K1); gs = np.array([gamma_paire(h) for h in D["HS"]]); res = dict(ecarts=D["HS"], gamma=gs.tolist(), fenetres=[])
    print(f"Les bords de la carte des paires, écart par écart ({nh} écarts, {K} seuils jusqu'à {D['seuils'][-1]}) : là où √|c|² s'annule (c : le coin « reste × reste ») contre 1 − γ''(h)/ln x")
    for u0, u1 in fenetres(D)[2:]:
        m = (D["U"] >= u0) & (D["U"] <= u1); u = D["U"][m]; x = D["X"][m]; B = Bande(u, u0, u1); bl = blocs(B); um = 0.5 * (u0 + u1); Am = np.array(D["A"][m]); th = np.array([math.log(q) / um for q in D["seuils"]])
        fr = 2 * np.pi * np.fft.rfftfreq(len(u), u[1] - u[0]); fr = fr[B.garde]; fr2 = np.concatenate([fr, fr]); masques = [(fr2 >= g0) & (fr2 < g1) for g0, g1 in SOUS_BANDES]
        cc = np.zeros((nh, K, NB)); YY = np.zeros((nh, NB)); pb = np.zeros((nh, len(masques), K1, K1)); yb = np.zeros((nh, len(masques)))
        for ih in range(nh):
            C, E, _ = carte.cases_ecart(D, Am[:, ih, :], x, ih); Y = B(lisse(u, E[None, :]))[0]; Cf = B(lisse(u, C[iu[0], iu[1]])); F = np.zeros((K1, K1, Cf.shape[1])); F[iu[0], iu[1]] = Cf
            c = Y[None, :] - np.cumsum(np.array([F[j, j:].sum(axis=0) for j in range(K)]), axis=0)             # le coin des deux tranches > j
            for b in range(NB): s = bl == b; cc[ih, :, b] = np.sum(c[:, s] ** 2, axis=1); YY[ih, b] = Y[s] @ Y[s]
            for i, mq in enumerate(masques): pb[ih, i] = np.sum(F[:, :, mq] ** 2, axis=2); yb[ih, i] = Y[mq] @ Y[mq]
        def zero(sans=None):
            a = cc.sum(axis=2) - (0 if sans is None else cc[:, :, sans]); y = YY.sum(axis=1) - (0 if sans is None else YY[:, sans]); return np.array([carte.droite(th, a[ih] / y[ih])[1] for ih in range(nh)])
        A = zero(); jk = np.array([zero(b) for b in range(NB)]); eA = np.sqrt((NB - 1) / NB * np.sum((jk - jk.mean(axis=0)) ** 2, axis=0)); Ap = 1 - gs / um
        mes = np.exp((1 - A) * um); pred = np.exp(gs); corr = float(np.corrcoef(np.log(mes), gs)[0, 1]); pente = float(np.polyfit(gs, np.log(mes), 1)[0]); chi = float(np.mean(((A - Ap) / eA) ** 2))
        print(f"\nfenêtre u de {u0:.0f} à {u1:.0f} (x de {x[0]:.3g} à {x[-1]:.3g}) : le bord du haut est en q = x/k ; k prédit = e^γ''(h), k mesuré :")
        for ih, h in enumerate(D["HS"]): print(f"   h = {h:>2} : prédit x/{pred[ih]:5.2f} (A = {Ap[ih]:.4f}) ; mesuré x/{mes[ih]:5.2f} (A = {A[ih]:.4f} ± {eA[ih]:.4f})")
        print(f"   moyenne des 30 écarts : prédit A = {Ap.mean():.4f}, mesuré {A.mean():.4f} ; écart moyen en valeur absolue {np.mean(np.abs(A - Ap)):.4f} (incertitude médiane {np.median(eA):.4f}) ; écart quadratique moyen : {math.sqrt(chi):.1f} incertitude")
        print(f"   ln k mesuré contre γ''(h) : corrélation {100 * corr:.0f} %, pente {pente:.2f} (1 prédit)")
        # par familles d'écarts : la courbe du coin moyennée sur la famille, puis la droite (comme pour les 30 écarts ensemble)
        def zero_g(sel, sans=None):
            a = cc.sum(axis=2) - (0 if sans is None else cc[:, :, sans]); y = YY.sum(axis=1) - (0 if sans is None else YY[:, sans]); return carte.droite(th, np.mean(a[sel] / y[sel][:, None], axis=0))[1]
        fam = []
        for nom_, sel in FAMILLES(D["HS"]):
            Ag = zero_g(sel); jg = np.array([zero_g(sel, b) for b in range(NB)]); eg = float(np.sqrt((NB - 1) / NB * np.sum((jg - jg.mean()) ** 2))); gp = float(gs[sel].mean())
            print(f"   {nom_:<46} ({len(sel):>2} écarts) : γ'' moyen {gp:.3f}, prédit A = {1 - gp / um:.4f} (x/{math.exp(gp):.2f}) ; mesuré {Ag:.4f} ± {eg:.4f} (x/{math.exp((1 - Ag) * um):.2f})")
            fam.append(dict(nom=nom_, ecarts=len(sel), gamma=gp, predit=1 - gp / um, mesure=float(Ag), err=eg))
        # le silence : dans chaque sous-bande, la puissance des cases dont le produit des conducteurs est sûrement sous π x_min / γ_max
        haut = np.array([1.0] + [float(q) for q in D["seuils"][1:]] + [np.inf]); prod = haut[:, None] * haut[None, :]; sil = []
        print("   le silence : puissance des cases (hors « reste ») dont le produit q₁ q₂ est sous π x_min / γ_max, en part de la musique de la sous-bande ; puis le plus petit produit où les cases cumulent 1 % de la musique")
        for i, (g0, g1) in enumerate(SOUS_BANDES):
            lim = math.pi * x[0] / g1; muet = (prod < lim) & (np.triu(np.ones((K1, K1), bool))); muet[0, :] = False; part = float(np.mean(pb[:, i][:, muet].sum(axis=1) / yb[:, i]))
            ordre = np.sort(np.unique(prod[np.isfinite(prod)])); cum = np.array([np.mean(pb[:, i][:, (prod <= v) & np.triu(np.ones((K1, K1), bool)) & (np.arange(K1)[:, None] > 0)].sum(axis=1) / yb[:, i]) for v in ordre]); seuil = float(ordre[np.argmax(cum >= 0.01)])
            print(f"      γ de {g0:>4} à {g1:>4} : π x_min / γ_max = {lim:10.0f} ; {int(muet.sum()):>3} cases sous cette limite, puissance {part:.1e} ; 1 % atteint pour q₁ q₂ ≤ {seuil:10.0f}, soit {seuil / lim:.1f} fois la limite")
            sil.append(dict(bande=[g0, g1], limite=lim, cases=int(muet.sum()), puissance=part, seuil=seuil))
        res["fenetres"].append(dict(u0=u0, u1=u1, x0=float(x[0]), x1=float(x[-1]), A=A.tolist(), err=eA.tolist(), predit=Ap.tolist(), k_mesure=mes.tolist(), k_predit=pred.tolist(), correlation=corr, pente=pente, chi=math.sqrt(chi), silence=sil, familles=fam))
    return res

# ------------------------------------------------------------------------------------------------ 3. le débord de la règle
def cas(p, H, a, b, c):
    r = [h % p for h in H]; nu = len(set(r))
    return "exclu" if nu == 1 else ("separe" if nu == 3 else ("a" if r[c] == r[b] else ("b" if r[c] == r[a] else "ensemble")))       # « a » : seul a peut porter p ; « ensemble » : a ≡ b

def identite_locale(motifs, pmax=200):
    """en fractions exactes : pour chaque motif, chaque membre gardé c et chaque nombre premier p ≤ pmax, sur toutes les classes de n où p ne
    divise pas le membre c : le poids τ_p de la règle (jusquou_triplets.py) contre sa décomposition en poids du cube (étage 2)"""
    n_tests = 0; comptes = dict(separe=0, a=0, b=0, ensemble=0, exclu=0)
    for H in motifs:
        for c in range(3):
            a, b = [k for k in range(3) if k != c]
            for p in [int(q) for q in premiers(pmax)[1:]]:
                r = [h % p for h in H]; nu = len(set(r)); k = cas(p, H, a, b, c); comptes[k] += 1
                if k == "exclu": continue
                alpha = Fraction(nu - 1, p - nu); kap = Fraction((p - 2) ** 2, (p - 1) * (p - 3)) if k == "separe" else Fraction(1)
                for n in range(p):
                    if (n + H[c]) % p == 0: continue
                    da = (n + H[a]) % p == 0; db = (n + H[b]) % p == 0; tau = Fraction(-1) if (da or db) else alpha
                    f = lambda div, autre: None if r[autre] in (r[c], r[a if autre == b else b]) else (Fraction(-1) if div else Fraction(1, p - nu))
                    fa = f(da, a); fb = f(db, b)
                    if k == "separe": assert kap * tau == fa + fb + fa * fb - (kap - 1)
                    elif k == "a": assert fb is None and tau == fa
                    elif k == "b": assert fa is None and tau == fb
                    else: assert fa is None and fb is None                                                     # a ≡ b : p n'entre dans aucun conducteur du cube
                    n_tests += 1
    return n_tests, comptes

def lecture_ppcm(motifs, n=30000, graine=1, pmax=400, petits=(5, 7, 11, 13, 17, 19, 23, 29, 31)):
    """La part d'un couple de conducteurs (q_a, q_b) que la règle lit au niveau Q, selon λ = q_a q_b / Q. Le couple est lu si son ppcm ℓ est ≤ Q,
    avec le coefficient Π_{p ∤ ℓ} κ_p · Σ_{r ≤ Q/ℓ, r premier à ℓ} Π_{p | r} (1 − κ_p)/κ_p (r : produit de nombres premiers qui séparent les trois
    membres). On tire les couples avec le poids de chaque cas dans la musique : p dans un seul conducteur, (p − 2)/((p − 3)(p − 1)) ; dans les
    deux, 2(p − 2)/((p − 3)²(p − 1)) ; dans aucun, 1 (indépendance entre nombres premiers : c'est une heuristique). Rend z ↦ part lue, z = log₄ λ,
    avec et sans le coefficient."""
    rng = np.random.default_rng(graine); zs = np.linspace(-3, 4, 281); lu = np.zeros(len(zs)); lu1 = np.zeros(len(zs)); nb = 0; commun = 0.0
    for H in motifs:
        for c in range(3):
            a, b = [k for k in range(3) if k != c]; sep = [int(p) for p in premiers(pmax)[2:] if cas(int(p), H, a, b, c) == "separe"]; kap = {p: (p - 2) ** 2 / ((p - 1) * (p - 3)) for p in sep}
            lg = np.zeros(n); dans = {p: np.zeros(n, bool) for p in petits}
            for p in sep:
                un = (p - 2) / ((p - 3) * (p - 1)); deux = 2 * (p - 2) / ((p - 3) ** 2 * (p - 1)); t = rng.random(n) * (1 + 2 * un + deux); lg += math.log(p) * (t < deux)
                if p in dans: dans[p] = t < deux + 2 * un                                                      # p divise le ppcm
            ps = [p for p in petits if p in kap]; rs = [(1, ())]
            for p in ps: rs += [(r * p, f + (p,)) for r, f in rs if r * p <= 300]
            tout = float(np.prod(list(kap.values()))); g = np.exp(lg); base = tout * np.prod([np.where(dans[p], 1 / kap[p], 1.0) for p in ps], axis=0)
            for i, z in enumerate(zs):
                y = g / 4.0 ** z; ok = y >= 1 - 1e-12; som = np.zeros(n)
                for r, f in rs:
                    libre = np.ones(n, bool)
                    for p in f: libre &= ~dans[p]
                    som += np.where(libre & (y >= r), np.prod([(1 - kap[p]) / kap[p] for p in f]) if f else 1.0, 0.0)
                lu[i] += np.mean(np.where(ok, base * som, 0.0)); lu1[i] += np.mean(ok)
            nb += 1; commun += float(np.mean(lg > 0))
    return zs, lu / nb, lu1 / nb, commun / nb

def profil(zs, lu):
    """la part lue d'une famille de cellules, pour un écart de rangs d = 0, …, 4 (deux tranches d'une double octave : loi triangulaire)"""
    t = (np.arange(4000) + 0.5) * 2 / 4000; tri = np.where(t < 1, t, 2 - t) * 2 / 4000
    return [float(np.sum(tri * np.interp(d - 2 + t, zs, lu))) for d in range(5)]

def ppcm(fichier):
    motifs = [H for H, *_ in jt.lire_poids(os.path.join(ICI, "motifs_cube.txt"))]; nt, comptes = identite_locale(motifs)
    print(f"L'identité locale, en fractions exactes : {len(motifs)} motifs, trois membres gardés tour à tour, les nombres premiers impairs jusqu'à 200, toutes les classes permises : {nt} égalités vérifiées")
    print(f"   cas rencontrés : p sépare les trois membres {comptes['separe']} fois ; p ne peut diviser qu'un des deux membres remplacés {comptes['a'] + comptes['b']} fois ; les deux membres remplacés sont dans la même classe {comptes['ensemble']} fois ; p écarté {comptes['exclu']} fois")
    # la constante : S(H) / (c_a c_b) = Π κ_p (p sépare) · Π (p − 2)/(p − 1) (a ≡ b)
    pire = 0.0
    for H, wA, wB, wC in jt.lire_poids(os.path.join(ICI, "motifs_cube.txt")):
        w = (wC, wB, wA); SH = serie_singuliere(H)
        for c in range(3):
            a, b = [k for k in range(3) if k != c]; v = 1.0
            for p in premiers(200000)[1:]:
                k = cas(int(p), H, a, b, c); v *= (p - 2.0) ** 2 / ((p - 1.0) * (p - 3.0)) if k == "separe" else ((p - 2.0) / (p - 1.0) if k == "ensemble" else 1.0)
            pire = max(pire, abs(v / (SH / (w[a] * w[b])) - 1))
    print(f"   la constante S(H) / (c_a c_b) contre Π κ_p · Π (p − 2)/(p − 1) (produits jusqu'à 200 000) : écart relatif maximal {pire:.1e}")
    assert pire < 1e-4
    zs, lu, lu1, commun = lecture_ppcm(motifs); pr = profil(zs, lu); pr1 = profil(zs, lu1); net = profil(zs, (zs <= 0).astype(float))
    print(f"La lecture attendue : {100 * commun:.1f} % de la musique vient de couples de conducteurs qui ont un facteur commun")
    print("   part lue d'une famille de cellules, selon l'écart entre la somme des rangs de la paire et le niveau (0 : produit jusqu'à Q ; 1 : entre Q/4 et 4Q ; 2 : entre Q et 16Q ; 3 : entre 4Q et 64Q) :")
    print("      écart :                              " + " ".join(f"{d:>6}" for d in range(4))); print("      bord net (produit ≤ Q) :             " + " ".join(f"{v:6.2f}" for v in net[:4]))
    print("      plus petit commun multiple ≤ Q :     " + " ".join(f"{v:6.2f}" for v in pr1[:4])); print("      avec le coefficient de l'identité :  " + " ".join(f"{v:6.2f}" for v in pr[:4]))
    res = dict(egalites=nt, cas=comptes, constante=pire, commun=commun, z=zs.tolist(), lu=lu.tolist(), lu_sans=lu1.tolist(), profil=pr, profil_sans=pr1, net=net, mesure=[])
    if fichier:
        KJ = json.load(open(fichier))
        for w in KJ["fenetres"]:
            p = w["profil"]; d0 = -p["ecart"][0]; print(f"      mesuré, u de {w['u0']:.0f} à {w['u1']:.0f} :               " + " ".join(f"{p['regle'][d0 + d]:6.2f}" for d in range(4)) + "      ± " + " ".join(f"{p['err'][d0 + d]:.2f}" for d in range(4)))
            res["mesure"].append(dict(u0=w["u0"], u1=w["u1"], regle=[p["regle"][d0 + d] for d in range(4)], err=[p["err"][d0 + d] for d in range(4)]))
    return res

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "euler": json.dump(euler(sys.argv[2:]), open("lemmes_euler.json", "w"))
    elif mode == "bords": json.dump(bords(sys.argv[2]), open("lemmes_bords.json", "w"))
    elif mode == "ppcm": json.dump(ppcm(sys.argv[2] if len(sys.argv) > 2 else None), open("lemmes_ppcm.json", "w"))
