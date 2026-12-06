# Les constantes de Hardy et Littlewood, avec 30 chiffres : produits d'Euler accélérés par les valeurs de zêta.
#   C2 = produit sur p >= 3 de p (p - 2) / (p - 1)^2                      (jumeaux : 2 C2 ; contrôle)
#   C3 = (9/2) produit sur p >= 5 de p^2 (p - 3) / (p - 1)^3              (triplets)
#   C4 = (27/2) produit sur p >= 5 de p^3 (p - 4) / (p - 1)^4             (quadruplets)
from decimal import Decimal as Dc, getcontext
from fractions import Fraction
getcontext().prec = 50
def bernoulli(n):
    B = [Fraction(0)] * (n + 1); B[0] = Fraction(1)
    for m in range(1, n + 1):
        B[m] = -sum(Fraction(__import__("math").comb(m + 1, k)) * B[k] for k in range(m)) / (m + 1)
    return B
BER = bernoulli(30)
def zeta(m, N=40):
    """zêta(m) pour m entier >= 2, par Euler-Maclaurin"""
    s = sum(Dc(n) ** -m for n in range(1, N)); Nd = Dc(N)
    s += Nd ** (1 - m) / (m - 1) + Nd ** -m / 2
    t = Dc(m) * Nd ** (-m - 1)                       # m (m+1) ... (m+2j-2) N^(-m-2j+1)
    for j in range(1, 15):
        b = BER[2 * j]; s += Dc(b.numerator) / Dc(b.denominator) * t / Dc(__import__("math").factorial(2 * j))
        t *= Dc(m + 2 * j - 1) * Dc(m + 2 * j) / Nd ** 2
    return s
PETITS = [p for p in range(2, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
MU = {1: 1, 2: -1, 3: -1, 5: -1, 6: 1, 7: -1, 10: 1, 11: -1, 13: -1, 14: 1, 15: 1, 17: -1, 19: -1, 21: 1, 22: 1, 23: -1, 26: 1, 29: -1, 30: -1, 31: -1, 33: 1, 34: 1, 35: 1, 37: -1, 38: 1, 39: 1, 41: -1, 42: -1, 43: -1, 46: 1, 47: -1}
def P_grands(k):
    """somme des p^(-k) sur les nombres premiers p > 199"""
    P = sum(Dc(mu) / n * zeta(k * n).ln() for n, mu in MU.items() if k * n <= 400) 
    return P - sum(Dc(p) ** -k for p in PETITS)
def produit(r, depart):
    """produit sur p >= depart de (1 - r/p) / (1 - 1/p)^r"""
    v = Dc(1)
    for p in PETITS:
        if p >= depart: v *= (1 - Dc(r) / p) / (1 - Dc(1) / p) ** r
    ln = sum(Dc(r - r ** k) / k * P_grands(k) for k in range(2, 22))
    return v * ln.exp()
C2 = produit(2, 3); C3 = Dc(9) / 2 * produit(3, 5); C4 = Dc(27) / 2 * produit(4, 5)
print("C2 =", C2); print("C3 =", C3); print("C4 =", C4)
assert abs(C2 - Dc("0.660161815846869573927812110014555778432623")) < Dc(10) ** -30
