#!/usr/bin/env python3
"""La machine de van der Pol (1947), refaite par le calcul.

Balthasar van der Pol a découpé aux ciseaux, sur le bord d'un disque de papier, la fonction
      y(u) = e^(-u/2) * partie entière de e^u  -  e^(u/2)
(une scie dont les dents tombent en u = ln 2, ln 3, ln 4...). Le disque tournait devant une cellule photoélectrique, et le courant
était analysé en fréquences. Or la transformée de Fourier de y(u) est exactement zêta(1/2 + it) / (1/2 + it) : là où une fréquence t
manque dans le courant, il y a un zéro de zêta. Il a ainsi repéré les 29 premiers zéros à mieux que 1 % près
(Bulletin of the American Mathematical Society 53, 1947, p. 976-981).

Un disque n'a qu'un nombre fini de dents. S'il s'arrête à la dent X, ce qu'il « voit » est
      [ somme des m^(-s) pour m <= X  -  X^(1-s) / (1 - s) ] / s,       s = 1/2 + it
(calcul exact de l'intégrale de y(u) e^(-iut) jusqu'à u = ln X). Ce programme trace ce que voit un tel disque, cherche les creux,
et les compare aux vrais zéros, calculés ici à part par la formule d'Euler-Maclaurin et la fonction Z de Hardy.

  python van_der_pol.py [--json f.json]

Nous ne connaissons pas les dimensions du disque de 1947 : le nombre de dents est ici un choix à nous.
"""
import json
import math
import sys
import numpy as np

T = np.linspace(0.0, 100.0, 200001)[1:]          # les fréquences t, pas de 0,0005


def disque(t, X):
    """ce que voit un disque arrêté à la dent X : (somme des m^(-s), m <= X, moins X^(1-s)/(1-s)) / s"""
    s = 0.5 + 1j * t
    z = np.zeros_like(s)
    for m in range(1, X + 1):
        z += np.exp(-s * math.log(m))
    return (z - np.exp((1 - s) * math.log(X)) / (1 - s)) / s


def zeta(t, X=4000):
    """zêta(1/2 + it) par Euler-Maclaurin (erreur bien plus petite que 1e-9 pour t <= 100)"""
    s = 0.5 + 1j * t
    z = np.zeros_like(s)
    for m in range(1, X):
        z += np.exp(-s * math.log(m))
    lx = math.log(X)
    xs = np.exp(-s * lx)
    return z + X * xs / (s - 1) + 0.5 * xs + s / 12 * xs / X - s * (s + 1) * (s + 2) / 720 * xs / X ** 3


def theta(t):
    """l'angle de Riemann-Siegel (développement asymptotique, bon à 1e-8 près pour t >= 10)"""
    return t / 2 * np.log(t / (2 * math.pi)) - t / 2 - math.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def vrais_zeros():
    """les zéros de zêta(1/2 + it) pour 10 < t < 100 : changements de signe de Z(t) = e^(i theta) zêta, affinés par dichotomie"""
    Z = lambda t: (np.exp(1j * theta(t)) * zeta(t)).real
    t = T[T > 10]
    z = Z(t)
    out = []
    for i in np.nonzero(z[:-1] * z[1:] < 0)[0]:
        a, b = t[i], t[i + 1]
        fa = z[i]
        for _ in range(40):
            m = 0.5 * (a + b)
            fm = Z(np.array([m]))[0]
            if fa * fm <= 0:
                b = m
            else:
                a, fa = m, fm
        out.append(0.5 * (a + b))
    return out


def creux(y):
    """les creux d'une courbe : indices des minima locaux"""
    return np.nonzero((y[1:-1] < y[:-2]) & (y[1:-1] <= y[2:]))[0] + 1


def main():
    zeros = vrais_zeros()
    connus = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
    assert len(zeros) == 29 and all(abs(a - b) < 2e-6 for a, b in zip(zeros, connus))
    print(f"Les vrais zéros entre 0 et 100 : {len(zeros)}, de {zeros[0]:.6f} à {zeros[-1]:.6f} (les dix premiers sont ceux des tables)")
    exact = np.abs(zeta(T) / (0.5 + 1j * T))
    B = {"zeros": zeros, "disques": [], "t": T[::100].tolist(), "exact": exact[::100].tolist()}
    print("\nCe que voit un disque arrêté à la dent X : chaque vrai zéro, et le creux le plus proche")
    print("   dents X    zéros retrouvés à 1 % près    pire écart relatif    pire écart en t     hauteur moyenne des creux")
    for X in (10, 20, 30, 60, 100, 300, 1000):
        y = np.abs(disque(T, X))
        c = T[creux(y)]
        ec = [min(abs(c - z)) for z in zeros]
        rel = [e / z for e, z in zip(ec, zeros)]
        haut = float(np.mean([y[np.argmin(abs(T - c[np.argmin(abs(c - z))]))] for z in zeros]))
        B["disques"].append({"X": X, "retrouves": int(sum(r < 0.01 for r in rel)), "pire_relatif": max(rel), "pire_t": max(ec), "ecarts": ec, "hauteur_creux": haut,
                             "courbe": y[::100].tolist() if X in (30, 100) else None, "creux": [float(v) for v in c] if X in (30, 100) else None})
        print(f"   {X:6d}          {B['disques'][-1]['retrouves']:2d} sur 29                {100 * max(rel):7.3f} %          {max(ec):.4f}              {haut:.4f}")
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)


if __name__ == "__main__":
    main()
