#!/usr/bin/env python3
"""essai_perte_entiere.py : les énoncés de « la perte entière », essayés sur des nombres avant d'être donnés à Lean

Ce programme a été écrit le 27 décembre 2026, avant la séance : la marche à suivre
verification/la_perte_entiere_pour_claude_code.md cite ses résultats dans son tableau « Les essais par le calcul ».
Il essaie l'identité de la somme (E1, G1) sur un petit cas, puis l'inégalité de tailles de G4 au pire de l'échelle
que la preuve permet. log b y dépasse les nombres flottants : on raisonne sur son logarithme.

usage : python essai_perte_entiere.py        (quelques secondes)
La sortie publiée est essai_perte_entiere.txt.

HONNÊTETÉ. Ce sont des essais sur des nombres et sur des tailles : ils ne démontrent aucun énoncé. Lean a démontré
ces énoncés depuis (verification/la_perte_entiere.md). Rien ici ne démontre l'hypothèse de Riemann."""
import math
def premiers(n):
    c = bytearray([1]) * (n + 1); c[0] = c[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if c[i]: c[i * i::i] = bytearray(len(c[i * i::i]))
    return [i for i in range(n + 1) if c[i]]
def val(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
# E1, G1 : l'identité de la somme, sur un petit cas
h, b, m, k = 3, 2000, 14, 9; g = 10007 * 10009
GP = math.factorial(2 * b)
for q in range(b - 30 * h ** 3 + 1, b + 30 * h ** 3 + 1): GP *= q ** (h ** 3)
T = premiers(10100); lam = {l: val(GP, l) for l in T}
s = sum(1e6 * (m / k) * (b * val(g, l) + lam[l]) * math.log(l) for l in T)
lnGP = math.lgamma(2 * b + 1) + h ** 3 * sum(math.log(q) for q in range(b - 30 * h ** 3 + 1, b + 30 * h ** 3 + 1))
f = 1e6 * (m / k) * (b * math.log(g) + lnGP)
assert abs(s / f - 1) < 1e-12; print(f"G1 : petit cas (h = {h}, b = {b}, g = 10007·10009, {len(T)} nombres premiers) : somme/formule − 1 = {s / f - 1:.1e}")
# G4 : l'inégalité de tailles, au pire des grandeurs que la preuve permet. On divise tout par rang·(m/k)·b₁·B, B = log b.
# Conditions d'échelle : c ≥ 64, 10¹²·c ≤ ln B, 100·ln B ≤ X ≤ B/10¹². B lui-même dépasse les flottants : on raisonne sur ln B.
for lnB in (6.4e13, 1e15, 1e18):
    for X, nom in ((100 * lnB, "X au plus petit"), (None, "X au plus grand, B/10¹²")):
        if X is not None:
            principal = 1100 * (40 * X + 25) * 400 / X
            # ln des trois autres termes, rapportés au principal (majorations larges)
            l_rang = math.log(200 / 99) - 5.5 * X - math.log(1100 * 40 * X)                    # 200·(W+1)·k/(h₂·m) ≤ 200/(99·t·m)
            l_deux = math.log(7e5) + 2 * (lnB + 1) - 5.5 * X - math.log(1100 * 40 * X)       # 700000·ln(2b₁)²/(t·m)
            l_mod = "−B·(1 − 10⁻¹⁰)"                                                           # besoinModere·k·ln g/(m·b₁) : e^(85,5·X + 60)·22·B/e^(B−2)
            print(f"G4 : ln B = {lnB:.1e}, {nom} : terme principal {principal:.6e} ≤ 2,2·10⁷ − 4,7·10⁶/B ; ln(part en rang) ≤ {l_rang:.2e} ; ln(deux premiers cas) ≤ {l_deux:.2e} ; ln(cas modéré) ≈ {l_mod}")
            assert principal < 2.19e7 and l_rang < -1e15 and l_deux < -1e15
        else:
            print(f"G4 : ln B = {lnB:.1e}, {nom} : terme principal 1,76·10⁷·(1 + 25·10¹²/(40·B)) ; les trois autres en e^(−5,5·X)·B² et e^(86·X − B) : négligeables puisque X = B/10¹²")
# la constante : jusqu'où peut-on la pousser ?
print("constante la plus grande possible à la limite : ", 22e6 / (1100 * 40), "; nous donnons 400")
