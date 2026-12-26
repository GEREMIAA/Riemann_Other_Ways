#!/usr/bin/env python3
"""essai_minoration.py : les énoncés de « fermer la comparaison », essayés sur des nombres avant d'être donnés à Lean

Ce programme a été écrit le 26 décembre 2026, avant la séance : la marche à suivre
verification/fermer_la_comparaison_pour_claude_code.md cite ses résultats dans son tableau « Les essais par le calcul ».
Il essaie, sur des nombres tirés au hasard (graine fixée), les six énoncés d'arithmétique S1 à S6 et trois des huit
énoncés sur la valuation λ (B1, B2, B3). Les quatre autres (T1 à T4) sont essayés par besoin_total.c, sur une somme entière.

usage : python essai_minoration.py        (près de trois minutes)
La sortie publiée est essai_minoration.txt.

HONNÊTETÉ. Ce sont des essais sur des nombres : ils peuvent trouver un énoncé faux, ils n'en démontrent aucun.
Lean a démontré ces énoncés depuis (verification/fermer_la_comparaison.md). Rien ici ne démontre l'hypothèse de Riemann."""
import math, random
from fractions import Fraction as Fr
random.seed(52)
def nlog(l, H):
    c = 0
    while H >= l: H //= l; c += 1
    return c
def val(n, p):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
def premier(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    r = int(n ** 0.5)
    for d in range(3, r + 1, 2):
        if n % d == 0: return False
    return True
def miller(n):                                   # test de primalité déterministe pour n < 3,3·10²⁴
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
# S1, S2
p1 = max((n * math.log(n) - n) - math.lgamma(n + 1) for n in range(1, 200001)); p2 = max(math.lgamma(n + 1) - n * math.log(n) for n in range(1, 200001))
assert p1 <= 0 and p2 <= 1e-9; fr = lambda v, n: f"{v:.{n}f}".replace(".", ",").replace("-", "−")
print("Les énoncés de « fermer la comparaison », essayés sur des nombres (graine 52)")
print(f"S1, S2 : tous les n de 1 à 200 000. Le plus grand écart n·log n − n − log n! vaut {fr(p1, 3)} : S1 tient, avec une marge d'au moins 1.")
print(f"         Le plus grand écart log n! − n·log n vaut {fr(p2, 3)} : S2 tient, avec égalité pour n = 1.")
# S3, S4
for _ in range(3000):
    N = random.randint(1, 10 ** 12); f = {}; m = N; d = 2
    while d * d <= m:
        while m % d == 0: f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    assert abs(sum(v * math.log(p) for p, v in f.items()) - math.log(N)) < 1e-9 * max(1, math.log(N))
    T = [p for p in f if random.random() < 0.7] + [q for q in (2, 3, 5, 7, 101) if random.random() < 0.3]
    assert sum(val(N, p) for p in set(T)) <= math.log(N) / math.log(2) + 1e-12
print("S3, S4 : 3 000 entiers tirés jusqu'à 10¹², factorisés par divisions : les deux tiennent pour tous.")
# S5
pire = 0
for _ in range(200000):
    l = random.choice((2, 3, random.randint(2, 10 ** 6))); H = random.choice((1, 2, random.randint(1, 10 ** 18)))
    g = (nlog(l, H) + 1) * math.log(l); d = math.log(H) + math.log(l); assert g <= d * (1 + 1e-12) + 1e-12; pire = max(pire, g / d)
print(f"S5 : 200 000 couples (l, H). Le rapport des deux membres vaut au plus {fr(pire, 6)} : l'égalité est atteinte quand H est une puissance de l.")
# S6
pire = 0
for h in list(range(20, 5000)) + [random.randint(5000, 10 ** 9) for _ in range(5000)]:
    for b in (0, 1, 9801 * h ** 6, random.randint(0, 10 ** 40)):
        assert Fr(2 * b // (h // 5)) <= Fr(25, 2) * b / h
        if b: pire = max(pire, float(Fr(2 * b // (h // 5)) / (Fr(25, 2) * b / h)))
print(f"S6 : h de 20 à 4 999, puis 5 000 tirages jusqu'à 10⁹, quatre b pour chacun, en fractions exactes. Rapport au plus {fr(pire, 2)}.")
# B1, B2, B3 : nombres premiers tirés au hasard, aux tailles permises
def lam(h, b, l):
    v = 0; q = 2 * b
    while q >= l: q //= l; v += q
    w0, w1 = b - 30 * h ** 3, b + 30 * h ** 3
    k = (w0 // l + 1) * l
    while k <= w1: v += h ** 3 * val(k, l); k += l
    return v
def besoin(Q, h, mu, rang, W, b, l):
    v = lam(h, b, l)
    if l <= Q: return 2 * 10 ** 4 * (rang * (2 * v // Q * (nlog(l, h ** 3) + 1)))
    if h ** 3 <= v: return 4 * 10 ** 4 * (rang * (2 * v // Q * (nlog(l, 2 * b) + 1)))
    if h // 5 <= v: return 11 * (mu * (2 * v + 3) + rang * (W + 1))
    return 0
cas = [0, 0, 0, 0]; pire2 = 0; n = 0
while n < 6000:
    h = random.choice((20, 21, 37, random.randint(20, 60))); b = 9801 * h ** 6 + random.choice((0, 1, random.randint(0, h ** 6)))
    Q = random.choice((1, 2, 30, random.randint(1, 500))); mu = random.randint(0, 10 ** 6); rang = random.randint(1, 10 ** 6); W = random.randint(0, 10 ** 4)
    genre = random.randint(0, 4)
    if genre == 0: l = random.choice([p for p in range(2, 600) if premier(p)])
    elif genre == 1: l = random.randint(2, 10 ** 6)
    elif genre == 2: l = random.randint(2 * b // h ** 3, 12 * b // h)
    elif genre == 3: l = random.randint(b - 30 * h ** 3, b + 30 * h ** 3)             # un diviseur possible de la fenêtre
    else: l = random.randint(2, 3 * b)
    if not miller(l): continue
    v = lam(h, b, l); assert (v == 0) or l <= 2 * b                                     # B1
    g = besoin(Q, h, mu, rang, W, b, l) * math.log(l)
    d12 = 160000 * (rang / Q) * math.log(2 * b) * v
    c3 = (h // 5 <= v < h ** 3)
    d3 = 11 * (mu * (2 * v + 3) + rang * (W + 1)) * math.log(l) if c3 else 0
    if l <= Q or h ** 3 <= v:
        assert g <= d12 * (1 + 1e-12); cas[0 if l <= Q else 1] += 1; pire2 = max(pire2, g / d12 if d12 else 0)   # B2
    else: cas[2 if c3 else 3] += 1
    assert g <= (d12 + d3) * (1 + 1e-12)                                                 # B3
    n += 1
print(f"B1, B2, B3 : 6 000 nombres premiers tirés aux tailles que les énoncés permettent (h de 20 à 60, b à partir de 9801·h⁶),")
print("         valuations calculées sans simplification. Par cas : " + ", ".join(str(c) for c in cas) + ". Les trois énoncés tiennent pour tous.")
print(f"         Pour B2, le rapport des deux membres vaut au plus {fr(pire2, 2)} : sa constante n'a presque pas de marge.")
print("Ce sont des essais : ils ne démontrent aucun de ces énoncés.")
