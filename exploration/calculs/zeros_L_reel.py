# zeros_L_reel.py : les zéros de la fonction L du symbole de Legendre modulo d, et ceux de zêta, sur la droite critique.
#
# Pour quoi faire : le reste R_1(x) de la preuve de novembre 2026 (module 1, voir reste_m1.c) ne met en jeu que deux
# fonctions, zêta et L(s, chi) avec chi = (./d). Sa « formule explicite » l'écrit comme une somme d'ondes, une par zéro.
# Ce programme calcule les zéros qu'il faut, et les trois constantes de la formule.
#
# Méthode : L(s, chi) = d^(-s) · somme sur a de chi(a) · zêta(s, a/d), et chaque zêta de Hurwitz par la formule
# d'Euler–Maclaurin (une somme directe de N termes, puis dix termes correctifs ; N dépasse |t| + 30). Sur la droite,
# Z(t) = exp(i·thêta(t)) · L(1/2 + it) est réelle, avec thêta(t) = (t/2) ln(d/pi) + Im lnGamma(3/4 + it/2) : chi est
# impair (d vaut 3 modulo 4) et son nombre de racine vaut 1. On cherche les changements de signe de Z, puis on affine.
#
# Contrôles : la partie imaginaire de Z est nulle ; L(1)·racine(d)/pi et L(0) redonnent le nombre de classes ; le nombre
# de zéros trouvés est comparé à thêta(T)/pi ; les zéros de zêta sont comparés à la table zeros150.json du dépôt.
#
# usage : python3 zeros_L_reel.py 9239 200 > zeros_L_d9239.txt      (une dizaine de minutes)
#         python3 zeros_L_reel.py 7 60                               (essai rapide)
#
# HONNÊTETÉ : calcul en virgule flottante, sans encadrement démontré. Un zéro double ou deux zéros très proches
# échapperaient à la recherche ; le compte par thêta(T)/pi le signalerait. Rien ici ne démontre quoi que ce soit.
import sys, math, json, os
import numpy as np
from scipy.special import loggamma, digamma
from scipy.optimize import brentq

d = int(sys.argv[1]) if len(sys.argv) > 1 else 9239
T = float(sys.argv[2]) if len(sys.argv) > 2 else 200.0
assert d % 4 == 3 and all(d % p for p in range(2, int(d ** 0.5) + 1)), "d doit être premier et valoir 3 modulo 4"

B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330]   # B_2 … B_20
carres = {(a * a) % d for a in range(1, d)}
A = np.arange(1, d, dtype=float)
CHI = np.array([1.0 if a in carres else -1.0 for a in range(1, d)])
ALPHA = A / d
NMAX = int(T) + 40
LOGX = np.log(np.arange(NMAX)[:, None] + ALPHA[None, :])             # ln(n + a/d)


def hurwitz_somme(s, chi, alpha, logx):
    """somme sur a de chi(a) · zêta(s, alpha_a), par Euler–Maclaurin ; s complexe, différent de 1"""
    N = min(len(logx), int(abs(s.imag)) + 30)
    S = (chi[None, :] * np.exp(-s * logx[:N])).sum()
    y = N + alpha; ys = np.exp(-s * np.log(y))
    queue = y * ys / (s - 1) + ys / 2
    poch, fact, puis = s, 2.0, ys / y                                 # s(s+1)…(s+2k−2), (2k)!, y^(−s−2k+1)
    for k in range(1, 11):
        queue = queue + B2K[k - 1] / fact * poch * puis
        poch = poch * (s + 2 * k - 1) * (s + 2 * k); fact *= (2 * k + 1) * (2 * k + 2); puis = puis / (y * y)
    return S + (chi * queue).sum()


def L(s):
    return d ** (-s) * hurwitz_somme(complex(s), CHI, ALPHA, LOGX)


UN = np.ones(1); LOGN = np.log(np.arange(4 * NMAX)[:, None] + 1.0)


def zeta(s):
    return hurwitz_somme(complex(s), UN, UN, LOGN)


def theta_L(t):
    return t / 2 * math.log(d / math.pi) + loggamma(0.75 + 0.5j * t).imag


def theta_zeta(t):
    return -t / 2 * math.log(math.pi) + loggamma(0.25 + 0.5j * t).imag


def Z_L(t):
    return (np.exp(1j * theta_L(t)) * L(0.5 + 1j * t)).real


def Z_zeta(t):
    return (np.exp(1j * theta_zeta(t)) * zeta(0.5 + 1j * t)).real


def cherche(Z, theta, T, pas, nom):
    """les zéros de Z entre 0 et T : changements de signe sur une grille, grille resserrée là où le compte ne suit pas"""
    ts = np.arange(0.0, T + pas / 2, pas); vs = np.array([Z(t) for t in ts])
    zeros = []
    for i in range(len(ts) - 1):
        if vs[i] == 0.0:
            zeros.append(ts[i])
        elif vs[i] * vs[i + 1] < 0:
            zeros.append(brentq(Z, ts[i], ts[i + 1], xtol=1e-12, rtol=1e-15))
    # un second passage, quatre fois plus fin, là où Z s'approche de zéro sans changer de signe
    echelle = np.median(np.abs(vs)); ajout = 0
    for i in range(1, len(ts) - 1):
        if abs(vs[i]) < abs(vs[i - 1]) and abs(vs[i]) < abs(vs[i + 1]) and vs[i - 1] * vs[i + 1] > 0 and abs(vs[i]) < 0.05 * echelle:
            fins = np.linspace(ts[i - 1], ts[i + 1], 17); vf = [vs[i - 1]] + [Z(t) for t in fins[1:-1]] + [vs[i + 1]]
            for k in range(16):
                if vf[k] * vf[k + 1] < 0:
                    zeros.append(brentq(Z, fins[k], fins[k + 1], xtol=1e-12, rtol=1e-15)); ajout += 1
    zeros = sorted(zeros)
    return zeros, ajout


if __name__ == "__main__":
    print(f"# zeros_L_reel.py {d} {T:g} : zéros de L(s, (./{d})) et de zêta sur la droite critique, jusqu'à la hauteur {T:g}")
    # ---- contrôles en 1 et en 0
    L1 = -(CHI * digamma(ALPHA)).sum() / d
    h1 = L1 * math.sqrt(d) / math.pi
    L0 = -(CHI * A).sum() / d
    print(f"# L(1)·racine(d)/pi = {h1:.12f}   L(0) = {L0:.12f}   (le nombre de classes, deux fois)")
    assert abs(h1 - round(h1)) < 1e-9 and abs(L0 - round(L0)) < 1e-9 and round(h1) == round(L0)
    assert abs(L(1.0 + 1e-9j).real - L1) < 1e-8
    # ---- L'/L(1) par la formule de Cauchy, deux cercles
    def derivee_log(r, n):
        vals = [L(1 + r * np.exp(2j * math.pi * k / n)) for k in range(n)]
        f0 = sum(vals) / n; f1 = sum(v * np.exp(-2j * math.pi * k / n) for k, v in enumerate(vals)) / (n * r)
        return f0, f1
    f0a, f1a = derivee_log(0.3, 32); f0b, f1b = derivee_log(0.5, 64)
    dl1a, dl1b = (f1a / f0a).real, (f1b / f0b).real
    assert abs(f0a.real - L1) < 1e-11 and abs(dl1a - dl1b) < 1e-11, (f0a, L1, dl1a, dl1b)
    gamma = 0.57721566490153286
    c = dl1b - gamma - 1
    print(f"# L'/L(1) = {dl1b:.14f}   (deux cercles : écart {abs(dl1a - dl1b):.1e})")
    print(f"# constante c = L'/L(1) - gamma - 1 = {c:.14f}")
    # ---- L'/L(0), par les zêta de Hurwitz en 0 : zêta'(0, alpha) = lnGamma(alpha) - ln(2 pi)/2
    dL0 = -math.log(d) * L0 + (CHI * loggamma(ALPHA).real).sum()
    D0 = -math.log(2 * math.pi) + dL0 / L0
    assert abs(L(1e-9j).real - L0) < 1e-6
    print(f"# D(0) = -zêta'/zêta(0) + L'/L(0) = {D0:.12f}")
    # ---- Z est réelle
    im = max(abs((np.exp(1j * theta_L(t)) * L(0.5 + 1j * t)).imag) for t in (0.3, 7.7, 31.4, T - 0.123))
    assert im < 1e-9, im
    print(f"# partie imaginaire de Z en quatre points : au plus {im:.1e}")
    print(f"# Z(0) = L(1/2)·(d/pi)^(3/4)·Gamma(3/4)… : L(1/2) = {L(0.5 + 0j).real:.10f}")
    # ---- les zéros de L
    zL, ajout = cherche(Z_L, theta_L, T, 0.02, "L")
    attendu = theta_L(T) / math.pi
    print(f"# zéros de L trouvés : {len(zL)} (dont {ajout} au second passage) ; thêta(T)/pi = {attendu:.3f}")
    ecarts = np.diff(zL)
    print(f"# plus petit écart entre deux zéros de L : {ecarts.min():.5f} ; premier zéro : {zL[0]:.10f}")
    # ---- les zéros de zêta, jusqu'à 2 T
    zz, ajz = cherche(Z_zeta, theta_zeta, 2 * T, 0.05, "zêta")
    print(f"# zéros de zêta trouvés jusqu'à {2 * T:g} : {len(zz)} ; thêta(2T)/pi + 1 = {theta_zeta(2 * T) / math.pi + 1:.3f}")
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "zeros150.json")
    if os.path.exists(chemin):
        table = json.load(open(chemin)); table = [float(x) for x in (table["zeros"] if isinstance(table, dict) else table)]
        commun = [g for g in table if g < 2 * T]
        ec = max(abs(a - b) for a, b in zip(commun, zz))
        print(f"# comparés aux {len(commun)} premiers zéros de zeros150.json : écart au plus {ec:.1e}")
    for g in zL:
        print(f"L {g:.11f}")
    for g in zz:
        print(f"Z {g:.11f}")
