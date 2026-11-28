# musique_plus_loin.py : la musique des paires et des triplets, plus loin (figure plus_loin.png, article_jumeaux.pdf).
#
# Données : le fichier de crible_motifs.c (ψ par classes modulo q, paires h = 2 … 60, 51 motifs, sur la grille u = ln x).
# Trois analyses, toutes sans paramètre ajusté :
#   1. « article »  : le filtre adapté de l'article, tel quel (ζ et huit caractères ajustés ensemble, 50 glissements),
#                     sur [10³, 10¹⁰] : on doit retrouver les nombres publiés ;
#   2. « nouveau »  : la même analyse sur les seules données nouvelles (x > 10¹⁰), et sur toute la plage ;
#   3. « loi »      : pour chaque module q du fichier, TOUS les caractères primitifs de conducteur q, ajustés avec ζ.
#                     Prédiction pour les paires (p, p + h) : c_χ(h) = 2·μ(q)·χ̄(h)/Π_{p | q}(p − 2) si q est impair, sans
#                     facteur carré, premier à h, et χ pair ; zéro sinon (caractères impairs, conducteurs pairs ou à
#                     facteur carré). Pour les triplets, c_χ(H) est calculé par sa définition (caracteres.py).
# Le bruit se mesure par glissements des gabarits le long de u ; les synthèses sont refaites pour chaque glissement, ce
# qui tient compte des corrélations entre motifs (ils partagent leurs nombres premiers).
# Usage : python3 musique_plus_loin.py article sortie_1e+12.bin            (quelques secondes ; écrit article_refait_….json)
#         python3 musique_plus_loin.py nouveau sortie_1e+12.bin            (quelques secondes ; écrit nouveau_….json)
#         python3 musique_plus_loin.py loi sortie_1e+11.bin                (cinq minutes ; écrit loi_….json, puis synthese_loi.py)
#         python3 musique_plus_loin.py variance sortie_1e+11.bin           (dix secondes : la part expliquée, et la comparaison au hasard)
#         python3 musique_plus_loin.py simulation sortie_1e+11.bin         (trois minutes : les témoins, avec des paires simulées)
#         python3 musique_plus_loin.py comptes sortie_1e+12.bin            (les comptes contre Hardy–Littlewood)
#         python3 musique_plus_loin.py loi_nouveau sortie_1e+12.bin 1e11 5 7 11 13 15 17 19 21 35 105 3 4 8 12 20 24 28
#                                                                           (la loi sur les seules données au-delà de 10¹¹)
# La grille (grille_1e+11.bin, grille_1e+12.bin) doit être dans le même dossier que le fichier du crible.
import sys, json, math, time
import numpy as np
from caracteres import caracteres, c_chi, c_chi_paire_formule, facteurs, mobius
from musique_des_jumeaux import S, CAR, GLISSEMENTS, BANDE
from musique_des_triplets import serie_singuliere

def lire(nom):
    meta = {}
    for l in open(nom + ".txt"):
        k, *v = l.split(); meta[k] = v
    G = int(meta["points"][0]); nacc = int(meta["nombres_par_point"][0]); Q = [int(v) for v in meta["modules"]]
    HS = [int(v) for v in meta["ecarts"]]; mot = [tuple(int(a) for a in v.split(",")) for v in meta["motifs"]]
    A = np.memmap(nom, dtype=np.float64, mode="r", shape=(G, nacc))
    off = {}; o = 1
    for q in Q: off[q] = o; o += q
    iCh = o; iWh = iCh + len(HS); iCm = iWh + len(HS); iWm = iCm + len(mot); iPi = iWm + len(mot)
    U = math.log(1e3) + 0.0005 * np.arange(G)
    return dict(A=A, G=G, Q=Q, HS=HS, motifs=mot, off=off, iCh=iCh, iWh=iWh, iCm=iCm, iWm=iWm, iPi=iPi, N=int(meta["N"][0]), U=U,
                pi_N=int(meta["pi_N"][0]), jumeaux_N=int(meta["jumeaux_N"][0]), secondes=int(meta["secondes"][0]))

def classes(D, q, k=None):
    """ψ(x ; q, a) pour a = 0 … q − 1 (colonnes) ; si q n'est pas dans le fichier, on regroupe les classes d'un multiple"""
    k = D["G"] if k is None else k
    if q in D["off"]: return np.array(D["A"][:k, D["off"][q]:D["off"][q] + q])
    Q = next(m for m in D["Q"] if m % q == 0); M = np.array(D["A"][:k, D["off"][Q]:D["off"][Q] + Q])
    return np.stack([M[:, r::q].sum(axis=1) for r in range(q)], axis=1)

class Bande:
    """transformée de Fourier dans la bande de fréquences, après une fenêtre de Hann sur u ∈ [u0, u1] ; lignes = signaux"""
    def __init__(self, U, u0, u1):
        self.m = (U >= u0) & (U <= u1); self.n = int(self.m.sum()); du = U[1] - U[0]
        self.w = np.hanning(self.n); fr = 2 * np.pi * np.fft.rfftfreq(self.n, du); self.garde = (fr >= BANDE[0]) & (fr <= BANDE[1])
    def __call__(self, Y, dec=0, raccord=False):
        Z = np.asarray(Y)[:, self.m]
        if raccord:                      # variante : on retire la droite qui joint les deux bouts, pour que le signal glissé n'ait pas
                                         # de marche au raccord ; essayée, elle ne change aucun résultat de façon visible
            Z = Z - (Z[:, :1] + (Z[:, -1:] - Z[:, :1]) * np.linspace(0, 1, self.n)[None, :])
        if dec: Z = np.roll(Z, dec, axis=1)
        F = np.fft.rfft((Z - Z.mean(axis=1, keepdims=True)) * self.w, axis=1)[:, self.garde]
        return np.concatenate([F.real, F.imag], axis=1)              # produit scalaire réel = Re ⟨a, b⟩

def ajuste(T, Y):
    """coefficients des moindres carrés : colonnes = motifs, lignes = gabarits"""
    return np.linalg.solve(T @ T.T, T @ Y.T)

def mesure(B, gab, E, glissements):
    """coefficients (gabarits × motifs), et les mêmes avec les gabarits glissés (glissements × gabarits × motifs)"""
    Y = B(E); c0 = ajuste(B(gab), Y)
    return c0, np.array([ajuste(B(gab, s), Y) for s in glissements])

def synthese(b, g, pr):
    """b, pr : (motifs,) ; g : (glissements, motifs). Rapport mesuré/prédit, ou χ² si la prédiction est nulle partout."""
    s = g.std(axis=0); c2 = float(np.sum((b / s) ** 2)); c2g = np.sum((g / s) ** 2, axis=1)
    d = dict(n=int(len(b)), chi2=c2, chi2_glissements=[float(c2g.mean()), float(c2g.std())], p_chi2=float(np.mean(c2g >= c2)))
    if np.any(np.abs(pr) > 1e-12):
        w = (pr / s ** 2) / np.sum(pr ** 2 / s ** 2); kap = float(np.sum(b * w)); en = float(1 / np.sqrt(np.sum(pr ** 2 / s ** 2)))
        ks = g @ w; eg = float(ks.std())
        d.update(kappa=kap, err=max(en, eg), err_naif=en, err_glissements=eg, plus_grand_glissement=float(np.abs(ks).max()), nuls=int(np.sum(np.abs(pr) < 1e-12)))
    return d

def series(D, kmax=None):
    """E_h et E_H : écarts à Hardy–Littlewood divisés par √x ; f = (ψ − x)/√x"""
    A = D["A"]; k = D["G"] if kmax is None else kmax
    X = np.exp(D["U"][:k]); Xg = np.fromfile(D["grille"], dtype=np.int64)[:k].astype(float) if "grille" in D else None
    X = Xg if Xg is not None else X; r = np.sqrt(X)
    f = (np.array(A[:k, 0]) - X) / r
    Sh = np.array([S(h) for h in D["HS"]]); SH = np.array([serie_singuliere(H) for H in D["motifs"]])
    Eh = (np.array(A[:k, D["iWh"]:D["iWh"] + len(Sh)]).T - Sh[:, None] * X) / r
    EH = (np.array(A[:k, D["iWm"]:D["iWm"] + len(SH)]).T - SH[:, None] * X) / r
    return X, f, Sh, SH, Eh, EH

def gabarits_article(D, X):
    """ζ exclu : les huit caractères de l'article (parties réelle et imaginaire), dans l'ordre de musique_des_jumeaux.py"""
    noms, gab, car = [], [], []
    for nom, (q, v) in CAR.items():
        M = classes(D, q, len(X))
        g = sum(complex(val) * M[:, a] for a, val in v.items()) / np.sqrt(X)
        cplx = any(abs(complex(val).imag) > 0 for val in v.values())
        tab = np.zeros(q, complex)
        for a, val in v.items(): tab[a] = val
        chi = dict(q=q, valeurs=tab)
        noms.append(nom); gab.append(g.real); car.append((chi, "re" if cplx else "reel"))
        if cplx: noms.append(nom + "_im"); gab.append(g.imag); car.append((chi, "im"))
    return noms, np.array(gab), car

def prediction(chi, part, H, SH):
    c = c_chi(chi, H)
    return SH * c.real if part == "reel" else (2 * SH * c.real if part == "re" else -2 * SH * c.imag)

def analyse_article(D, u0, u1, glissements, kmax=None, bavard=True):
    """le filtre adapté de l'article : ζ et les huit caractères ensemble ; paires puis triplets"""
    X, f, Sh, SH, Eh, EH = series(D, kmax); U = D["U"][:len(X)]
    noms, gab, car = gabarits_article(D, X); noms = ["zeta"] + noms; gab = np.vstack([f[None, :], gab])
    B = Bande(U, u0, u1); res = dict(u0=float(u0), u1=float(u1), points=B.n, glissements=len(glissements))
    for famille, E, Sx, pats in (("paires", Eh, Sh, [(0, h) for h in D["HS"]]), ("triplets", EH, SH, D["motifs"])):
        sel = [i for i, H in enumerate(pats) if len(H) <= 3]
        c0, cg = mesure(B, gab, E[sel], glissements); out = {}
        for i, nom in enumerate(noms):
            pr = np.array([len(pats[j]) * Sx[j] if i == 0 else prediction(car[i - 1][0], car[i - 1][1], pats[j], Sx[j]) for j in sel])
            out[nom] = synthese(c0[i], cg[:, i, :], pr)
            out[nom]["coef"] = c0[i].tolist(); out[nom]["bruit"] = cg[:, i, :].std(axis=0).tolist(); out[nom]["predit"] = pr.tolist()
        for nom in CAR:                                             # parties réelle et imaginaire ensemble
            a, b = out.get(nom, {}), out.get(nom + "_im", {})
            if "kappa" not in a or "kappa" not in b: continue
            i, j = noms.index(nom), noms.index(nom + "_im")
            pr = np.concatenate([a["predit"], b["predit"]]); out[nom + "_tout"] = synthese(np.concatenate([c0[i], c0[j]]), np.concatenate([cg[:, i, :], cg[:, j, :]], axis=1), pr)
        res[famille] = out
        if bavard:
            for nom, d in out.items():
                if "kappa" in d: print(f"   {famille:8s} {nom:>10} : {d['kappa']:.3f} ± {d['err']:.3f} × prédit ({d['kappa'] / d['err']:.1f} σ ; naïve {d['err_naif']:.3f}, glissements {d['err_glissements']:.3f})")
                else: print(f"   {famille:8s} {nom:>10} : prédit 0 ; χ² = {d['chi2']:.1f} pour {d['n']} (glissements {d['chi2_glissements'][0]:.1f} ± {d['chi2_glissements'][1]:.1f})")
    return res

def analyse_loi(D, u0, u1, glissements, modules=None, bavard=True, raccord=False):
    """tous les caractères primitifs de chaque module, ajustés avec ζ"""
    X, f, Sh, SH, Eh, EH = series(D); U = D["U"]; B = Bande(U, u0, u1)
    pats = [(0, h) for h in D["HS"]] + [H for H in D["motifs"] if len(H) == 3]; np_ = len(D["HS"])
    E = np.vstack([Eh, EH[[i for i, H in enumerate(D["motifs"]) if len(H) == 3]]]); Sx = np.concatenate([Sh, [SH[i] for i, H in enumerate(D["motifs"]) if len(H) == 3]])
    Y = B(E); Tz = [B(f[None, :], s, raccord) for s in [0] + list(glissements)]
    res = {}
    for q in (modules or D["Q"]):
        t0 = time.time(); ch = [c for c in caracteres(q) if c["primitif"]]
        if not ch: continue
        unit = [a for a in range(q) if math.gcd(a, q) == 1]; M = classes(D, q)[:, unit]
        gab, info = [], []
        for ic, c in enumerate(ch):
            g = (M @ c["valeurs"][unit]) / np.sqrt(X)
            if c["reel"]: gab.append(g.real); info.append((ic, "reel"))
            else: gab.append(g.real); info.append((ic, "re")); gab.append(g.imag); info.append((ic, "im"))
        gab = np.array(gab); nt = len(gab)
        c0 = ajuste(np.vstack([Tz[0], B(gab, 0, raccord)]), Y)[1:]
        cg = np.array([ajuste(np.vstack([Tz[1 + k], B(gab, s, raccord)]), Y)[1:] for k, s in enumerate(glissements)])      # (glissements, gabarits, motifs)
        pr = np.array([[prediction(ch[ic], part, H, Sx[j]) for j, H in enumerate(pats)] for ic, part in info])
        sg = cg.std(axis=0)
        fam = dict(paires=slice(0, np_), triplets=slice(np_, len(pats)))
        d = dict(q=q, mu=mobius(q), g=math.prod(p - 2 for p in facteurs(q)), caracteres=len(ch), pairs=int(sum(c["pair"] for c in ch)), gabarits=nt,
                 pair=[bool(ch[ic]["pair"]) for ic, _ in info], reel=[part == "reel" for _, part in info], indice=[ic for ic, _ in info])
        for nomf, sl in fam.items():
            b, s, p, g = c0[:, sl], sg[:, sl], pr[:, sl], cg[:, :, sl]
            nz = np.abs(p) > 1e-12; dd = dict(z_nuls=(b[~nz] / s[~nz]).tolist(), n_predits=int(nz.sum()))
            if nz.any():
                w = np.where(nz, p / s ** 2, 0.0); den = float(np.sum(np.where(nz, p ** 2 / s ** 2, 0.0)))
                num = float(np.sum(b * w)); numg = np.einsum("gtm,tm->g", g, w)
                dd.update(kappa=num / den, err_naif=1 / math.sqrt(den), err_glissements=float(numg.std() / den), num=num, den=den, num_glissements=numg.tolist())
                dd["err"] = max(dd["err_naif"], dd["err_glissements"])
                dd["z_predits"] = ((b[nz] - p[nz]) / s[nz]).tolist()             # résidus après soustraction de la prédiction
            # χ² des témoins, et la même statistique pour chaque glissement
            if (~nz).any():
                dd["chi2_nuls"] = float(np.sum((b[~nz] / s[~nz]) ** 2)); c2g = np.sum((g[:, ~nz] / s[~nz]) ** 2, axis=1)
                dd["chi2_nuls_glissements"] = [float(c2g.mean()), float(c2g.std())]; dd["n_nuls"] = int((~nz).sum())
            d[nomf] = dd
        d["coef"] = c0.tolist(); d["bruit"] = sg.tolist(); d["predit"] = pr.tolist()
        res[str(q)] = d
        if bavard:
            pp = d["paires"]; tt = d["triplets"]
            txt = f"q = {q:>3} : {len(ch):>2} caractères ({d['pairs']} pairs)"
            if "kappa" in pp: txt += f" ; paires {pp['kappa']:+.3f} ± {pp['err']:.3f} × prédit ({pp['kappa'] / pp['err']:.1f} σ)"
            if "chi2_nuls" in pp: txt += f" ; nuls χ² {pp['chi2_nuls']:.0f}/{pp['n_nuls']} ({pp['chi2_nuls_glissements'][0]:.0f} ± {pp['chi2_nuls_glissements'][1]:.0f})"
            if "kappa" in tt: txt += f" ; triplets {tt['kappa']:+.3f} ± {tt['err']:.3f}"
            print(txt + f"   [{time.time() - t0:.0f} s]", flush=True)
    return res, pats

def part_expliquee(D, u0, u1, modules=None):
    """Quelle part de la fluctuation des paires (puissance dans la bande) la prédiction explique-t-elle, sans rien ajuster ?
    On ajoute les conducteurs un par un, par ordre croissant : ζ d'abord, puis chaque module q du fichier."""
    X, f, Sh, SH, Eh, EH = series(D); B = Bande(D["U"], u0, u1); Y = B(Eh); P = (2 * Sh)[:, None] * B(f[None, :])
    tot = np.sum(Y ** 2, axis=1); out = [dict(q=1, expliquee=(1 - np.sum((Y - P) ** 2, axis=1) / tot).tolist(), attendue=(np.sum(P ** 2, axis=1) / tot).tolist())]
    for q in sorted(modules or D["Q"]):
        ch = [c for c in caracteres(q) if c["primitif"] and c["pair"]]
        if not ch or q % 2 == 0 or mobius(q) == 0: continue
        unit = [a for a in range(q) if math.gcd(a, q) == 1]; M = classes(D, q)[:, unit]
        for c in ch:
            g = (M @ c["valeurs"][unit]) / np.sqrt(X); T = B(np.array([g.real, g.imag]))
            for k, h in enumerate(D["HS"]):
                cc = c_chi_paire_formule(c, h)
                if cc == 0: continue
                P[k] += Sh[k] * cc.real * T[0] if c["reel"] else 2 * Sh[k] * (cc.real * T[0] - cc.imag * T[1])
        out.append(dict(q=q, expliquee=(1 - np.sum((Y - P) ** 2, axis=1) / tot).tolist(), attendue=(np.sum(P ** 2, axis=1) / tot).tolist()))
        print(f"   jusqu'à q = {q:>3} : part expliquée, moyenne sur les 30 écarts {100 * np.mean(out[-1]['expliquee']):5.2f} % (attendue si la prédiction est exacte : {100 * np.mean(out[-1]['attendue']):5.2f} %) ; jumeaux {100 * out[-1]['expliquee'][0]:5.2f} %", flush=True)
    return out

def contre_poisson(D, u0, u1, tirages=200, graine=1):
    """La fluctuation des paires, dans la bande, comparée à celle de paires tirées au hasard (Poisson) avec la même densité.
    Paires au hasard : sur un pas de la grille, W_h avance de S(h)·Δx en moyenne, avec la variance S(h)·Δx·(ln x)².
    Pour comparaison, les nombres premiers eux-mêmes : ψ avance de Δx, avec la variance Δx·ln x pour des premiers au hasard."""
    X, f, Sh, SH, Eh, EH = series(D); U = D["U"]; B = Bande(U, u0, u1); rng = np.random.default_rng(graine)
    dx = np.diff(X, prepend=X[0]); r = np.sqrt(X)
    def puissance_simulee(variance_par_pas):
        Z = np.cumsum(np.sqrt(variance_par_pas)[None, :] * rng.standard_normal((tirages, len(X))), axis=1) / r
        P = np.sum(B(Z) ** 2, axis=1); return float(P.mean()), float(P.std() / math.sqrt(tirages))
    p1, e1 = puissance_simulee(dx * U ** 2)                       # pour S = 1 ; la puissance est proportionnelle à S(h)
    vraie = np.sum(B(Eh) ** 2, axis=1); rap = vraie / (Sh * p1)
    pp, ep = puissance_simulee(dx * U); rp = float(np.sum(B(f[None, :]) ** 2) / pp)
    print(f"   paires : puissance observée / puissance de Poisson, moyenne sur les 30 écarts {rap.mean():.3f} (de {rap.min():.3f} à {rap.max():.3f}) ; jumeaux {rap[0]:.3f} ; précision de la simulation {100 * e1 / p1:.1f} %")
    print(f"   nombres premiers : {rp:.3f}")
    return dict(ecarts=D["HS"], rapport=rap.tolist(), moyenne=float(rap.mean()), premiers=rp, precision=e1 / p1)

def comptes(D):
    """les comptes de paires et de motifs au dernier point de la grille, contre Hardy–Littlewood : S(H)·∫ dt / Π ln(t + h_i)"""
    from scipy import integrate
    A = D["A"]; xmax = int(np.fromfile(D["grille"], dtype=np.int64)[D["G"] - 1])
    def hl(H, SH):
        return SH * integrate.quad(lambda v: math.exp(v) / np.prod([math.log(math.exp(v) + a) if a else v for a in H]), math.log(2), math.log(xmax), limit=800)[0]
    res = dict(N=D["N"], xmax=xmax, pi=int(A[-1, D["iPi"]]), pi_N=D["pi_N"], jumeaux_N=D["jumeaux_N"], secondes=D["secondes"], paires=[], motifs=[])
    print(f"   π(N) = {D['pi_N']} ; paires de jumeaux jusqu'à N : {D['jumeaux_N']} ; durée du crible : {D['secondes']} s")
    for k, h in enumerate(D["HS"]): res["paires"].append(dict(h=h, compte=int(A[-1, D["iCh"] + k]), predit=hl((0, h), S(h)), S=S(h)))
    for k, H in enumerate(D["motifs"]): SH = serie_singuliere(H); res["motifs"].append(dict(H=list(H), compte=int(A[-1, D["iCm"] + k]), predit=hl(H, SH), S=SH))
    res["ecart_max_paires"] = max(abs(r["compte"] / r["predit"] - 1) for r in res["paires"])
    res["ecart_max_triplets"] = max(abs(r["compte"] / r["predit"] - 1) for r in res["motifs"] if len(r["H"]) == 3)
    res["triplets_total"] = sum(r["compte"] for r in res["motifs"] if len(r["H"]) == 3)
    print(f"   dernier point de la grille : x = {xmax} ; π(x) = {res['pi']}")
    print(f"   paires : écart maximal à Hardy–Littlewood {100 * res['ecart_max_paires']:.4f} % ; triplets : {100 * res['ecart_max_triplets']:.4f} % ; {res['triplets_total']} triplets en tout")
    for r in res["motifs"][:2] + res["motifs"][-1:]: print(f"   {tuple(r['H'])} : {r['compte']} comptés, {r['predit']:.0f} prédits ({100 * (r['compte'] / r['predit'] - 1):+.3f} %)")
    return res

def temoins_simules(D, u0, u1, modules=(31, 59, 73), graines=(1, 2, 3)):
    """Les témoins nuls donnent un χ² un peu plus petit que celui des glissements : effet du calcul, ou des données ?
    On remplace les 30 séries de paires par 30 bruits de Poisson simulés, sans lien avec les gabarits, et on refait le test
    sur les caractères impairs de quelques modules."""
    X, f, Sh, SH, Eh, EH = series(D); U = D["U"]; B = Bande(U, u0, u1); gl = glissements_pour(B.n, 120, 1500)
    dx = np.diff(X, prepend=X[0]); out = []
    for q in modules:
        ch = [c for c in caracteres(q) if c["primitif"]]; unit = [a for a in range(q) if math.gcd(a, q) == 1]; M = classes(D, q)[:, unit]; gab = []; impair = []
        for c in ch:
            g = (M @ c["valeurs"][unit]) / np.sqrt(X); gab.append(g.real); impair.append(not c["pair"])
            if not c["reel"]: gab.append(g.imag); impair.append(not c["pair"])
        gab = np.array(gab); impair = np.array(impair); T0 = np.vstack([B(f[None, :]), B(gab)]); Ts = [np.vstack([B(f[None, :], s), B(gab, s)]) for s in gl]
        def rapport(Y):
            c0 = ajuste(T0, Y)[1:]; cg = np.array([ajuste(T, Y)[1:] for T in Ts]); sg = cg.std(axis=0)
            return float(np.sum((c0 / sg)[impair] ** 2) / np.mean(np.sum(((cg / sg)[:, impair]) ** 2, axis=(1, 2))))
        vrai = rapport(B(Eh)); sim = []
        for gr in graines:
            rng = np.random.default_rng(gr); Z = np.cumsum(np.sqrt(Sh[:, None] * dx[None, :]) * U[None, :] * rng.standard_normal((len(Sh), len(X))), axis=1) / np.sqrt(X)
            sim.append(rapport(B(Z)))
        out.append(dict(q=q, vraies_paires=vrai, simulations=sim))
        print(f"   q = {q} : χ² des caractères impairs / χ² moyen des glissements = {vrai:.3f} pour les vraies paires ; pour des paires simulées : " + ", ".join(f"{v:.3f}" for v in sim), flush=True)
    tous = [v for o in out for v in o["simulations"]]
    print(f"   moyenne des simulations : {np.mean(tous):.3f} ± {np.std(tous) / math.sqrt(len(tous)):.3f} ; moyenne des vraies paires : {np.mean([o['vraies_paires'] for o in out]):.3f}")
    return out

def glissements_pour(n, combien, marge):
    return [int(s) for s in np.linspace(marge, n - marge, combien)]

if __name__ == "__main__":
    mode, fichier = sys.argv[1], sys.argv[2]; D = lire(fichier); U = D["U"]
    import os
    g = os.path.join(os.path.dirname(os.path.abspath(fichier)), f"grille_{float(D['N']):.0e}.bin")
    if os.path.exists(g): D["grille"] = g
    k10 = int(np.sum(np.fromfile(D["grille"], dtype=np.int64) <= 10 ** 10)) if "grille" in D else int(np.sum(np.exp(U) <= 1e10))
    etiq = f"{float(D['N']):.0e}"
    if mode == "article":
        print("L'article, refait sur [10³, 10¹⁰] avec le nouveau crible :")
        r = analyse_article(D, 9.0, U[k10 - 1], GLISSEMENTS, kmax=k10)
        json.dump(r, open(f"article_refait_{etiq}.json", "w"))
    elif mode == "nouveau":
        res = {}
        print(f"Toute la plage, de 10³ à {etiq} (50 glissements de l'article) :")
        res["tout"] = analyse_article(D, 9.0, U[-1], GLISSEMENTS)
        B = Bande(U, math.log(1e10), U[-1]); gl = glissements_pour(B.n, 60, max(400, B.n // 12))
        print(f"Les seules données nouvelles, de 10¹⁰ à {etiq} ({B.n} points, {len(gl)} glissements) :")
        res["nouveau"] = analyse_article(D, math.log(1e10), U[-1], gl)
        json.dump(res, open(f"nouveau_{etiq}.json", "w"))
    elif mode == "comptes":
        print(f"Les comptes au bout de la grille, contre Hardy–Littlewood (crible jusqu'à {etiq}) :")
        json.dump(comptes(D), open(f"hl_{etiq}.json", "w"), indent=1)
    elif mode == "simulation":
        print("Les témoins, avec de vraies paires puis avec des paires simulées :")
        json.dump(temoins_simules(D, 9.0, U[-1]), open(f"simulation_{etiq}.json", "w"), indent=1)
    elif mode == "variance":
        print("La fluctuation des paires contre celle de paires au hasard :")
        po = contre_poisson(D, 9.0, U[-1])
        print("Part de la fluctuation des paires expliquée par la prédiction, conducteur après conducteur :")
        json.dump(dict(N=D["N"], ecarts=D["HS"], poisson=po, etapes=part_expliquee(D, 9.0, U[-1])), open(f"variance_{etiq}.json", "w"))
    elif mode == "loi_nouveau":
        # tous les caractères de quelques conducteurs, sur les seules données au-delà de x0 (par défaut 10¹¹)
        x0 = float(sys.argv[3]); mods = [int(a) for a in sys.argv[4:]]
        B = Bande(U, math.log(x0), U[-1]); gl = glissements_pour(B.n, 60, max(400, B.n // 12))
        res, pats = analyse_loi(D, math.log(x0), U[-1], gl, mods)
        out = dict(N=D["N"], x0=x0, points=B.n, glissements=len(gl), modules={q: {k: v for k, v in m.items() if k not in ("coef", "bruit", "predit")} for q, m in res.items()})
        for fam in ("paires", "triplets"):
            qs = [q for q in res if "kappa" in res[q][fam] and (fam == "triplets" or mobius(int(q)) != 0)]
            num = sum(res[q][fam]["num"] for q in qs); den = sum(res[q][fam]["den"] for q in qs); ng = np.sum([res[q][fam]["num_glissements"] for q in qs], axis=0)
            out[fam] = dict(kappa=num / den, err=max(1 / math.sqrt(den), float(ng.std() / den)), err_naif=1 / math.sqrt(den), err_glissements=float(ng.std() / den), liste=[int(q) for q in qs])
            c2 = sum(res[q][fam].get("chi2_nuls", 0) for q in res); n = sum(res[q][fam].get("n_nuls", 0) for q in res); att = sum(res[q][fam]["chi2_nuls_glissements"][0] for q in res if "chi2_nuls" in res[q][fam])
            out[fam].update(chi2_nuls=c2, n_nuls=n, chi2_nuls_glissements=att)
            print(f"{fam} : {out[fam]['kappa']:.3f} ± {out[fam]['err']:.3f} × prédit ({out[fam]['kappa'] / out[fam]['err']:.1f} σ) pour les conducteurs {out[fam]['liste']} ; témoins χ² = {c2:.0f} pour {n} (glissements {att:.0f})")
        json.dump(out, open(f"loi_nouveau_{etiq}.json", "w"))
    elif mode == "loi":
        B = Bande(U, 9.0, U[-1]); gl = glissements_pour(B.n, 120, 1500)
        mods = [int(a) for a in sys.argv[3:]] or None
        res, pats = analyse_loi(D, 9.0, U[-1], gl, mods)
        json.dump(dict(N=D["N"], motifs=[list(p) for p in pats], glissements=gl, modules=res), open(f"loi_{etiq}.json" if not mods else f"loi_{etiq}_essai.json", "w"))
