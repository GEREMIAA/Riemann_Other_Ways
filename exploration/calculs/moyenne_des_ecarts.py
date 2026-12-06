#!/usr/bin/env python3
"""La moyenne des écarts de Hardy–Littlewood, prise sur tous les écarts, c'est l'écart des nombres premiers eux-mêmes.

Notations. Lambda(n) vaut ln p si n est une puissance du nombre premier p, et 0 sinon ; psi(x) est la somme des Lambda(n) pour
n <= x. Pour un écart h, on compte les paires avec ce poids :
      W_h(x) = somme, pour n de 1 à x - h, de Lambda(n) Lambda(n + h).
Hardy et Littlewood prévoient W_h(x) ≈ S(h) (x - h), avec S(h) = 2 C2 × produit, sur les p impairs qui divisent h, de
(p - 1)/(p - 2) pour h pair, et S(h) = 0 pour h impair. L'écart à la prévision est E_h(x) = W_h(x) - S(h) (x - h).

L'IDENTITÉ (démontrée dans le README, section « L'analogique et l'à-peu-près ») : en développant le carré de psi(x),
      somme des E_h(x) sur les h pairs < x   =   x d + d²/2 + B(x),          où d = psi(x) - x - (part du nombre 2),
et où B(x) ne contient que la diagonale (les Lambda(n)²) et la série singulière S(h). Le théorème de Montgomery et
Soundararajan sur la somme des S(h) donne B(x)/x -> (gamma + ln 2 pi)/2. Donc la MOYENNE des E_h sur les écarts pairs vaut
      2 d + d²/x + c(x),          c(x) = 2 B(x)/x  ->  gamma + ln 2 pi = 2,4151...

Ce programme le VÉRIFIE par un calcul direct : tous les W_h(x) d'un coup, par une transformée de Fourier rapide (autocorrélation),
puis la somme de leurs écarts, comparée au membre de droite. Il mesure aussi la dispersion des E_h autour de leur moyenne.

  python moyenne_des_ecarts.py [--json f.json]        (une à deux minutes ; il faut environ 2 Go de mémoire)

HONNÊTETÉ : l'identité est exacte et élémentaire, et elle est connue en substance (voir Chou, Haag, Huryn et Ledoan,
arXiv:2308.14888). Elle ne dit rien d'un écart donné, donc rien des jumeaux seuls : c'est une moyenne, avec les signes.
"""
import json
import math
import sys
import numpy as np

C2 = 0.66016181584686957393
GAMMA = 0.57721566490153286061
LIMITE = GAMMA + math.log(2 * math.pi)            # gamma + ln 2 pi


def dit(*a):
    print(*a, flush=True)


def premiers(n):
    c = np.ones(n + 1, bool)
    c[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if c[i]:
            c[i * i::i] = False
    return np.nonzero(c)[0]


def mangoldt(n, P):
    L = np.zeros(n + 1)
    for p in P.tolist():
        lp, q = math.log(p), p
        if p * p > n:
            break
        while q <= n:
            L[q] = lp
            q *= p
    grands = P[P.astype(np.int64) ** 2 > n]
    L[grands] = np.log(grands)
    return L


def serie_singuliere(n, P):
    """S(h) pour h = 0..n : 0 si h est impair, 2 C2 × produit des (p - 1)/(p - 2) sur les p impairs qui divisent h sinon"""
    S = np.full(n + 1, 2 * C2)
    for p in P[1:].tolist():
        S[p::p] *= (p - 1) / (p - 2)
    S[1::2] = 0.0
    S[0] = 0.0
    return S


def autocorrelation(a):
    """c[h] = somme des a[n] a[n + h], pour h = 0..len(a) - 1"""
    m = 1 << int(math.ceil(math.log2(2 * len(a))))
    f = np.fft.rfft(a, m)
    f = (f.real ** 2 + f.imag ** 2)
    return np.fft.irfft(f, m)[:len(a)]


def mesure(x, L, S, detail=False):
    a = L[1:x + 1]                                        # a[n - 1] = Lambda(n)
    psi = float(a.sum())
    k2 = int(math.floor(math.log2(x) + 1e-12))            # nombre de puissances de 2 jusqu'à x
    psi2 = k2 * math.log(2)
    impairs = a[0::2]                                     # n = 1, 3, 5, ...
    d = (psi - psi2) - x
    diag = float((impairs ** 2).sum())
    h = np.arange(2, x, 2)
    prevu = float((S[h] * (x - h)).sum())
    B = 0.5 * x * x - 0.5 * diag + 0.5 * (psi2 ** 2 - k2 * math.log(2) ** 2) - prevu
    exact = x * d + 0.5 * d * d + B                       # le membre de droite de l'identité
    c = autocorrelation(a)
    E = c[h] - S[h] * (x - h)
    direct = float(E.sum())                               # le membre de gauche, calculé écart par écart
    r = {"x": x, "psi": psi, "delta": d, "somme_directe": direct, "somme_identite": exact, "difference": direct - exact, "ecarts": len(h),
         "moyenne": direct / len(h), "prevision": 2 * d + d * d / x + LIMITE, "c": 2 * B / x, "E2": float(E[0]), "E4": float(E[1]), "E6": float(E[2]),
         "impairs": float(c[1::2].sum()), "impairs_attendu": psi2 * (psi - psi2)}
    # la dispersion des E_h : à l'échelle racine(S(h) (x - h)) ln x, celle d'un tirage au hasard de même densité
    moitie = h < x // 2
    z = E[moitie] / (np.sqrt(S[h][moitie] * (x - h[moitie])) * math.log(x))
    r["dispersion"] = {"moyenne": float(z.mean()), "ecart_type": float(z.std()), "positifs": float((z > 0).mean())}
    r["quadratique"] = float((E ** 2).sum() * 2 / (x * x * math.log(x) ** 2))      # 2 × somme des E_h² (h de signe quelconque) / (x² ln²x)
    # le mode commun : E_h ressemble-t-il à S(h) [D(x) - D(h) + D(x - h)], où D(t) = psi(t) - t ?
    Dt = np.cumsum(a) - np.arange(1, x + 1)
    commun = S[h] * (Dt[x - 1] - Dt[h - 1] + Dt[x - h - 1])
    r["mode_commun"] = {"pente": float((E * commun).sum() / (commun * commun).sum()), "correlation": float(np.corrcoef(E, commun)[0, 1])}
    if detail:
        r["histogramme"] = np.histogram(z, bins=120, range=(-3, 3))[0].tolist()
        r["hors_histogramme"] = int((np.abs(z) > 3).sum())
        r["petits_h"] = [[int(hh), float(E[i] / math.sqrt(x))] for i, hh in enumerate(h[:150])]
    return r


def main():
    N = 10 ** 7
    P = premiers(N)
    L = mangoldt(N, P)
    S = serie_singuliere(N, P)
    dit("1. LA SÉRIE SINGULIÈRE (théorème de Montgomery et Soundararajan) :  somme des (H - h) S(h) pour h < H")
    dit("        H            somme                    H²/2 - (H/2) ln H + A H        différence / racine(H)      (A = (1 - gamma - ln 2 pi)/2)")
    A = (1 - GAMMA - math.log(2 * math.pi)) / 2
    B = {"singuliere": [], "mesures": [], "courbe": []}
    for e in range(3, 8):
        H = 10 ** e
        h = np.arange(1, H)
        s = float(((H - h) * S[h]).sum())
        t = 0.5 * H * H - 0.5 * H * math.log(H) + A * H
        B["singuliere"].append({"H": H, "somme": s, "formule": t, "ecart_sur_racine": (s - t) / math.sqrt(H)})
        dit(f"   {H:10d}   {s:22.3f}   {t:22.3f}       {(s - t) / math.sqrt(H):+.4f}")
    dit("\n2. L'IDENTITÉ, vérifiée écart par écart (transformée de Fourier rapide)")
    dit("        x      psi(x) - x       d        somme directe des E_h       x d + d²/2 + B(x)        différence     c(x) = 2B/x")
    for e in range(4, 8):
        x = 10 ** e
        r = mesure(x, L, S, detail=(e == 7))
        B["mesures"].append(r)
        assert abs(r["difference"]) < 1e-6 * x * math.sqrt(x) and abs(r["impairs"] - r["impairs_attendu"]) < 1e-6 * x
        dit(f"   {x:9d}   {r['psi'] - x:+10.3f}  {r['delta']:+10.3f}   {r['somme_directe']:+22.2f}   {r['somme_identite']:+22.2f}   {r['difference']:+10.2e}    {r['c']:.4f}")
    dit(f"   c(x) tend vers gamma + ln 2 pi = {LIMITE:.4f}")
    dit("\n3. LA MOYENNE DES ÉCARTS, ET L'ÉCART DES NOMBRES PREMIERS")
    dit("        x      écarts pairs      moyenne des E_h      2 d + d²/x + gamma + ln 2 pi      E_2 (jumeaux)     E_4 (cousins)     E_6")
    for r in B["mesures"]:
        dit(f"   {r['x']:9d}   {r['ecarts']:9d}       {r['moyenne']:+12.4f}        {r['prevision']:+12.4f}              {r['E2']:+12.1f}    {r['E4']:+12.1f}    {r['E6']:+12.1f}")
    r = B["mesures"][-1]
    dit(f"\n4. LA DISPERSION, en x = {r['x']} : chaque E_h divisé par racine(S(h) (x - h)) ln x, pour h < x/2")
    dit(f"   moyenne {r['dispersion']['moyenne']:+.4f}, écart-type {r['dispersion']['ecart_type']:.4f}, part des écarts positifs {100 * r['dispersion']['positifs']:.1f} %")
    dit(f"   2 × somme des E_h² / (x² ln²x) = {r['quadratique']:.4f}   (la conjecture de l'erreur des paires, arXiv:2308.14888, dit que ce nombre a une limite)")
    dit(f"   mode commun : E_h comparé à S(h) [D(x) - D(h) + D(x - h)], où D(t) = psi(t) - t : pente {r['mode_commun']['pente']:.3f}, corrélation {r['mode_commun']['correlation']:+.3f}")
    # la courbe : moyenne des E_h et sa prévision, pour une quarantaine de x
    xs = sorted(set(int(round(10 ** (3 + 4 * i / 60))) for i in range(61)))
    for x in xs:
        r = mesure(x, L, S)
        B["courbe"].append([x, r["moyenne"], r["prevision"], r["delta"], r["c"], r["E2"], r["quadratique"], r["mode_commun"]["pente"]])
    pire = max(abs(m - p) for _, m, p, *_ in B["courbe"])
    dit(f"\n5. SUR {len(xs)} VALEURS DE x, de 1 000 à 10 000 000 : la moyenne des E_h et 2 d + d²/x + gamma + ln 2 pi ne diffèrent jamais de plus de {pire:.3f}")
    dit("   (alors que la moyenne elle-même va de " + f"{min(m for _, m, *_ in B['courbe']):+.1f} à {max(m for _, m, *_ in B['courbe']):+.1f})")
    B["pire_ecart_courbe"] = pire
    # la même prévision, tracée finement (elle ne demande que psi(x))
    psi = np.cumsum(L[1:])
    fins = np.unique(np.round(10 ** (3 + 4 * np.arange(2401) / 2400)).astype(np.int64))
    d = psi[fins - 1] - np.floor(np.log2(fins) + 1e-12) * math.log(2) - fins
    B["prevision_fine"] = [[int(x), float(v)] for x, v in zip(fins, 2 * d + d * d / fins + LIMITE)]
    B["limite"] = LIMITE
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)


if __name__ == "__main__":
    main()
