#!/usr/bin/env python3
"""stepanov_plan.py : le plan de la démonstration de Stepanov en Lean, énoncé par énoncé, contrôlé par le calcul

Le dossier a démontré en sept pas la borne de Stepanov pour la courbe y² = f(x) modulo p (README, section « Démontre-la,
ou réfute-la »), et Lean en a accepté sept premières briques (verification/les_cinq_pieces.md, lean/Stepanov.lean).
Pour aller au bout, la démonstration est découpée ici en treize énoncés, écrits exactement comme ils seront proposés à
Lean, plus le théorème. Ce programme ne démontre rien : il essaie chaque énoncé sur de petits nombres premiers, pour
qu'aucun ne soit proposé à Lean s'il est faux (un indice décalé, un degré mal compté).

Les objets, comme dans le fichier Lean (tout est modulo p, p premier impair, g = f^⌊p/2⌋) :
  suite(f, c, r, k)      la règle du pas 3 : suite 0 = r ; suite (k+1) = (c − k)·f′·suite k + f·(suite k)′
  polyF(f, ℓ, J, r, s)   le polynôme auxiliaire du pas 2 : somme sur j < J de f^ℓ·(r_j + s_j·g)·x^(p·j)
  polyQ(f, ℓ, e, J, r, s, k)   les polynômes du pas 4 : somme sur j < J de (suite(f, ℓ, r_j, k) + e·suite(f, ℓ − 1/2, s_j, k))·x^j

Les treize énoncés (d = degré de f ; « degré » est le natDegree de Lean, qui vaut 0 pour le polynôme nul) :
  E1  RegleIteree      pour k ≤ ℓ : la dérivée k-ième de f^ℓ·(r + s·g) vaut f^(ℓ−k)·(suite(f, ℓ, r, k) + suite(f, ℓ − 1/2, s, k)·g)
  E2  DeriveeDeF       pour k ≤ ℓ : la dérivée k-ième de F vaut f^(ℓ−k)·Σ (suite(…r_j…) + suite(…s_j…)·g)·x^(p·j)
  E3  AuxPoints        en a, avec e = g(a), pour k ≤ ℓ : la dérivée k-ième de F vaut f(a)^(ℓ−k)·Q_k(a)
  E4  RacinesDeF       si Q_k = 0 pour tout k < ℓ : F et ses dérivées d'ordre < ℓ s'annulent là où g = e, et là où f = 0
  E5  DegreDeLaSuite   si d ≥ 1 : degré(suite(f, c, r, k)) ≤ degré(r) + k·(d − 1)
  E6  DegreDeQ         si d, J, K ≥ 1 et degré(r_j), degré(s_j) < K : degré(Q_k) < K + J − 1 + k·(d − 1)
  E7  Existence        si Σ_{k<ℓ} (K + J − 1 + k·(d − 1)) < 2·J·K : il existe r, s de degrés < K, non tous nuls, avec Q_k = 0 pour k < ℓ
  E8  BlocDominant     si degré(r_j) < p et l'un des r_j (j < J) n'est pas nul : Σ r_j·x^(p·j) ≠ 0, de degré p·j₀ + degré(r_j₀) pour un j₀ < J
  E9  NonNul           si d est impair, 2K + d ≤ p, degrés < K, et r, s non tous nuls : F ≠ 0
  E10 DegreDeF         si J, K ≥ 1 et degrés < K : degré(F) ≤ ℓ·d + (K − 1) + ⌊p/2⌋·d + p·(J − 1)
  E11 UnSigne          sous les conditions de E7 et E9, avec 1 ≤ ℓ ≤ p : ℓ·#{a : g(a) = e ou f(a) = 0} ≤ ℓ·d + (K − 1) + ⌊p/2⌋·d + p·(J − 1)
  E12 Arithmetique     pour p, d impairs, 1 ≤ ℓ, ℓ + d < p : il existe J, K ≥ 1 avec 2K + d ≤ p, la condition de E7, et
                       (ℓ·d + (K − 1) + ⌊p/2⌋·d + p·(J − 1))/ℓ ≤ p/2 + d + (d + 1)·p/(2ℓ) + d·ℓ·p/(2·(p − d − ℓ))
  E13 Comptage         N + #{f = 0} = 2·#{g = 1 ou f = 0}, et N + 2·#{g = −1 ou f = 0} = 2p + #{f = 0}
  et le théorème       pour p premier impair, d impair, 1 ≤ ℓ < p − d : |N − p| ≤ 2d + (d + 1)·p/ℓ + d·ℓ·p/(p − d − ℓ)

usage : python stepanov_plan.py [--json sortie.json]            (une dizaine de secondes)
La sortie publiée est stepanov_plan.txt."""
import random, sys
from fractions import Fraction as Fr


# ------------------------------------------------------------------ polynômes modulo p : listes de coefficients, sans zéros en tête
def norm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, p):
    n = max(len(a), len(b))
    return norm([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def mul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return norm(r)


def cst(c, a, p): return norm([(c * x) % p for x in a])
def der(a, p): return norm([(i * c) % p for i, c in enumerate(a)][1:])
def deg(a): return max(len(a) - 1, 0)                                 # le natDegree de Lean : 0 pour le polynôme nul
def decale(a, n): return ([0] * n + list(a)) if a else []


def puiss(a, n, p):
    r = [1]
    for _ in range(n):
        r = mul(r, a, p)
    return r


def ev(a, x, p):
    v = 0
    for c in reversed(a):
        v = (v * x + c) % p
    return v


def derk(a, k, p):
    for _ in range(k):
        a = der(a, p)
    return a


# ------------------------------------------------------------------ les objets du fichier Lean
def suite(f, c, r, k, p):
    """suite 0 = r ; suite (k+1) = (c − k)·f′·suite k + f·(suite k)′"""
    R = norm(r)
    for i in range(k):
        R = add(cst((c - i) % p, mul(der(f, p), R, p), p), mul(f, der(R, p), p), p)
    return R


def polyF(f, l, J, r, s, p):
    g = puiss(f, p // 2, p); fl = puiss(f, l, p); F = []
    for j in range(J):
        F = add(F, decale(mul(fl, add(r[j], mul(s[j], g, p), p), p), p * j), p)
    return F


def polyQ(f, l, e, J, r, s, k, p):
    demi = pow(2, -1, p); Q = []
    for j in range(J):
        Q = add(Q, decale(add(suite(f, l % p, r[j], k, p), cst(e, suite(f, (l - demi) % p, s[j], k, p), p), p), j), p)
    return Q


def noyau(M, n, p):
    """une solution non nulle de M·v = 0 modulo p (M : liste de lignes de longueur n), ou None"""
    M = [row[:] for row in M]; pivots = []; r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p); M[r] = [(x * inv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                t = M[i][c]; M[i] = [(x - t * y) % p for x, y in zip(M[i], M[r])]
        pivots.append(c); r += 1
    libres = [c for c in range(n) if c not in pivots]
    if not libres:
        return None
    v = [0] * n; v[libres[0]] = 1
    for i, c in enumerate(pivots):
        v[c] = (-M[i][libres[0]]) % p
    return v


def choix(p, d, l):
    """le K et le J de l'énoncé E12"""
    K = (p - d) // 2
    J = (2 * l * (K - 1) + (d - 1) * l * (l - 1)) // (2 * (p - d - l)) + 1
    return J, K


def solution(f, l, e, J, K, p):
    """E7 : résout Q_k = 0 pour k < ℓ ; renvoie (r, s), de degrés < K, non tous nuls.
    La règle est linéaire et agit sur chaque r_j à part : on ne calcule les suites que pour les monômes x^i, i < K."""
    d = deg(f); n = 2 * J * K; demi = pow(2, -1, p)
    m = [K + J - 1 + k * (d - 1) for k in range(l)]; debut = [sum(m[:k]) for k in range(l)]; lignes = [[0] * n for _ in range(sum(m))]
    for t, c in ((0, l % p), (1, (l - demi) % p)):
        for i in range(K):
            R = [0] * i + [1]
            for k in range(l):
                P = R if t == 0 else cst(e, R, p)
                assert len(P) <= m[k] - (J - 1)                           # E5, sur les monômes
                for j in range(J):
                    col = (t * J + j) * K + i
                    for u, x in enumerate(P):
                        lignes[debut[k] + u + j][col] = x
                R = add(cst((c - k) % p, mul(der(f, p), R, p), p), mul(f, der(R, p), p), p)
    v = noyau(lignes, n, p) if lignes else [1] + [0] * (n - 1)
    assert v is not None
    r = [norm(v[j * K:(j + 1) * K]) for j in range(J)]; s = [norm(v[(J + j) * K:(J + j + 1) * K]) for j in range(J)]
    return r, s


if __name__ == "__main__":
    random.seed(20261220)
    alea = lambda n, p: norm([random.randrange(p) for _ in range(n)])
    N = {}                                                            # nombre d'essais par énoncé
    PREMIERS = (3, 5, 7, 11, 13)
    print("Le plan de la démonstration de Stepanov en Lean : treize énoncés et le théorème, essayés sur de petits nombres premiers")
    print("(Ce n'est pas une démonstration : chaque énoncé est essayé, pas prouvé. Lean dira le reste.)")
    print()

    # ---------------------------------------------------------------- E1, E5 : la règle itérée, et les degrés
    n1 = n5 = 0
    for p in PREMIERS:
        demi = pow(2, -1, p)
        for _ in range(150):
            f = alea(random.randint(1, 5), p); r = alea(random.randint(0, 5), p); s = alea(random.randint(0, 5), p)
            l = random.randint(0, 6); g = puiss(f, p // 2, p)
            H = mul(puiss(f, l, p), add(r, mul(s, g, p), p), p)
            for k in range(l + 1):
                droite = mul(puiss(f, l - k, p), add(suite(f, l % p, r, k, p), mul(suite(f, (l - demi) % p, s, k, p), g, p), p), p)
                assert derk(H, k, p) == droite, ("E1", p, f, r, s, l, k); n1 += 1
            if deg(f) >= 1:
                c = random.randrange(p)
                for k in range(8):
                    assert deg(suite(f, c, r, k, p)) <= deg(r) + k * (deg(f) - 1), ("E5", p, f, c, r, k); n5 += 1
    N["E1  RegleIteree"] = n1; N["E5  DegreDeLaSuite"] = n5

    # ---------------------------------------------------------------- E2, E3, E6, E10 : F, ses dérivées, les Q_k, les degrés
    n2 = n3 = n6 = n10 = 0
    for p in PREMIERS:
        demi = pow(2, -1, p)
        for _ in range(60):
            f = alea(random.randint(2, 4), p)
            if deg(f) < 1:
                continue
            d = deg(f); l = random.randint(0, 4); J = random.randint(1, 3); K = random.randint(1, 3)
            r = [alea(random.randint(0, K), p) for _ in range(J)]; s = [alea(random.randint(0, K), p) for _ in range(J)]
            g = puiss(f, p // 2, p); F = polyF(f, l, J, r, s, p)
            assert deg(F) <= l * d + (K - 1) + (p // 2) * d + p * (J - 1), ("E10", p, f, l, J, K); n10 += 1
            for k in range(l + 1):
                S = []
                for j in range(J):
                    S = add(S, decale(add(suite(f, l % p, r[j], k, p), mul(suite(f, (l - demi) % p, s[j], k, p), g, p), p), p * j), p)
                assert derk(F, k, p) == mul(puiss(f, l - k, p), S, p), ("E2", p, f, l, J, k); n2 += 1
                for a in range(p):
                    e = pow(ev(f, a, p), p // 2, p)
                    Q = polyQ(f, l, e, J, r, s, k, p)
                    assert ev(derk(F, k, p), a, p) == (pow(ev(f, a, p), l - k, p) * ev(Q, a, p)) % p, ("E3", p, f, a, k); n3 += 1
            for e in (1, p - 1, 0, 2 % p):
                for k in range(6):
                    Q = polyQ(f, l, e, J, r, s, k, p)
                    assert deg(Q) < K + J - 1 + k * (d - 1), ("E6", p, f, e, J, K, k); n6 += 1
    N["E2  DeriveeDeF"] = n2; N["E3  AuxPoints"] = n3; N["E6  DegreDeQ"] = n6; N["E10 DegreDeF"] = n10

    # ---------------------------------------------------------------- E8 : le bloc dominant
    n8 = 0
    for p in PREMIERS:
        for _ in range(300):
            J = random.randint(1, 4); r = [alea(random.randint(0, p), p) if random.random() < 0.7 else [] for _ in range(J)]
            if not any(r):
                continue
            A = []
            for j in range(J):
                A = add(A, decale(r[j], p * j), p)
            j0 = max(j for j in range(J) if r[j])
            assert A and deg(A) == p * j0 + deg(r[j0]), ("E8", p, r); n8 += 1
    N["E8  BlocDominant"] = n8

    # ---------------------------------------------------------------- E12 : l'arithmétique, pour tous les petits (p, d, ℓ) impairs
    n12 = 0; pire12 = Fr(0)
    for p in range(3, 80, 2):
        for d in range(1, p, 2):
            for l in range(1, p - d):
                J, K = choix(p, d, l)
                assert J >= 1 and K >= 1 and 2 * K + d <= p
                assert sum(K + J - 1 + k * (d - 1) for k in range(l)) < 2 * J * K, ("E12 compte", p, d, l)
                gauche = Fr(l * d + (K - 1) + (p // 2) * d + p * (J - 1), l)
                droite = Fr(p, 2) + d + Fr((d + 1) * p, 2 * l) + Fr(d * l * p, 2 * (p - d - l))
                assert gauche <= droite, ("E12 borne", p, d, l); n12 += 1
                pire12 = max(pire12, gauche / droite)
    N["E12 Arithmetique"] = n12

    # ---------------------------------------------------------------- E4, E7, E9, E11, E13 et le théorème, sur des courbes entières
    n4 = n7 = n9 = n11 = n13 = nT = 0; serre = Fr(0); cas = []
    for p in (5, 7, 11, 13, 17, 19, 23):
        for d in (1, 3, 5, 7):
            if d + 1 >= p:
                continue
            for essai in range(2 if p <= 13 else 1):
                f = [random.randrange(p) for _ in range(d)] + [random.randrange(1, p)]
                assert deg(f) == d
                g = puiss(f, p // 2, p)
                Np = sum(1 for x in range(p) for y in range(p) if (y * y - ev(f, x, p)) % p == 0)
                Z = sum(1 for a in range(p) if ev(f, a, p) == 0)
                T = {e: sum(1 for a in range(p) if ev(g, a, p) == e % p or ev(f, a, p) == 0) for e in (1, -1)}
                assert Np + Z == 2 * T[1] and Np + 2 * T[-1] == 2 * p + Z, ("E13", p, f); n13 += 1
                for l in range(1, p - d):
                    if l > 6 or (p >= 17 and l not in (1, 2, 4)):
                        continue
                    J, K = choix(p, d, l)
                    D = l * d + (K - 1) + (p // 2) * d + p * (J - 1)
                    for e in (1, -1):
                        r, s = solution(f, l, e % p, J, K, p)                                    # E7
                        assert all(len(x) <= K for x in r + s) and any(r + s); n7 += 1
                        assert all(polyQ(f, l, e % p, J, r, s, k, p) == [] for k in range(l))
                        F = polyF(f, l, J, r, s, p)
                        assert F, ("E9", p, f, l, e); n9 += 1                                    # E9
                        for a in range(p):                                                      # E4
                            if ev(g, a, p) == e % p or ev(f, a, p) == 0:
                                assert all(ev(derk(F, k, p), a, p) == 0 for k in range(l)), ("E4", p, f, l, e, a); n4 += 1
                        assert l * T[e] <= D and deg(F) <= D, ("E11", p, f, l, e); n11 += 1     # E11
                    borne = 2 * d + Fr((d + 1) * p, l) + Fr(d * l * p, p - d - l)
                    assert abs(Np - p) <= borne, ("théorème", p, f, l); nT += 1
                    serre = max(serre, Fr(abs(Np - p)) / borne)
                cas.append((p, d, Np))
    N["E4  RacinesDeF"] = n4; N["E7  Existence"] = n7; N["E9  NonNul"] = n9; N["E11 UnSigne"] = n11; N["E13 Comptage"] = n13

    # ---------------------------------------------------------------- E9 sans passer par E7 : des r, s quelconques, non tous nuls
    n9b = 0
    for p in PREMIERS:
        for _ in range(200):
            d = random.choice([x for x in (1, 3, 5) if x < p]); K = (p - d) // 2
            if K < 1:
                continue
            f = [random.randrange(p) for _ in range(d)] + [random.randrange(1, p)]; J = random.randint(1, 3); l = random.randint(0, 3)
            r = [alea(random.randint(0, K), p) if random.random() < 0.6 else [] for _ in range(J)]
            s = [alea(random.randint(0, K), p) if random.random() < 0.6 else [] for _ in range(J)]
            if not any(r + s):
                continue
            assert polyF(f, l, J, r, s, p), ("E9", p, f, r, s); n9b += 1
    N["E9  NonNul"] += n9b

    for nom in sorted(N, key=lambda x: int(x[1:3])):
        print(f"  {nom:<22}{N[nom]:>8} essais, aucun contre-exemple")
    print(f"  {'le théorème':<22}{nT:>8} essais (courbes de degré 1, 3, 5, 7 modulo 5 à 23), aucun contre-exemple")
    print()
    print(f"Premiers essayés : {', '.join(map(str, PREMIERS))} pour les énoncés sur les polynômes ; 5 à 23 pour les courbes ; tous les p impairs")
    print(f"de 3 à 79 pour l'arithmétique (E12), où le premier membre atteint au plus {str(round(float(pire12), 3)).replace('.', ',')} fois le second.")
    print(f"Pour le théorème, l'écart |N − p| atteint au plus {str(round(float(serre), 3)).replace('.', ',')} fois la borne.")
    if "--json" in sys.argv:
        import json
        json.dump({"essais": {k.split()[0]: v for k, v in N.items()}, "theoreme": nT, "pire_E12": float(pire12), "serre": float(serre)},
                  open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1)
