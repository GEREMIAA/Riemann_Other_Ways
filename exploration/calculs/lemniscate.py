# lemniscate.py : la « pièce d'essai » de la démonstration de novembre 2026, recalculée (figure godel.png, C).
#
# D'après le brouillon d'exposition préparé pour M. Rubinstein (22 novembre 2026), la démonstration d'Alpöge et Claude
# reprend l'idée de Tchebychev : un entier divisible par beaucoup de nombres premiers est au moins aussi grand que leur
# produit. Tchebychev prenait le coefficient binomial C(2n, n), divisible par tous les nombres premiers entre n et 2n.
# La démonstration le remplace par un objet bien plus divisible, construit avec des fonctions thêta à multiplication
# complexe. Le brouillon traite en entier un cas d'école, le sinus lemniscatique sl, l'inverse de l'intégrale de
# dx/√(1 − x⁴) (la courbe y² = 1 − x⁴ a une symétrie de plus que les autres, x ↦ ix) :
#   - ses dérivées en zéro, sl^(a)(0) pour a = 1, 5, 9, 13, …, sont des entiers : 1, −12, 3 024, −4 390 848, … ;
#   - elles sont divisibles par une grande puissance de chaque nombre premier p de la forme 4k + 3 (les nombres premiers
#     « inertes », qui restent premiers parmi les entiers de Gauss), d'exposant voisin de a·p/(p² − 1) ;
#   - les nombres premiers de la forme 4k + 1 n'apportent rien de systématique.
#
# Ce programme calcule ces entiers exactement (sl″ = −2·sl³, sl(0) = 0, sl′(0) = 1), mesure les exposants, et fait le
# bilan « divisibilité contre taille » : quelle part du logarithme de |sl^(a)(0)| vient des nombres premiers 4k + 3.
#
# Puis il refait le déterminant de la feuille 14 du cahier d'exercices de P. Nelson (« One CM determinant : Mertens
# modulo 4 », novembre 2026). Sur la courbe y² = x³ − x, w(z) est l'abscisse du point (0, 0) + z : w″ = 6w² − 2,
# w(0) = w′(0) = 0, et d_k = w^(k)(0). Parmi les lignes k = r, r + 1, …, 4r, on garde les r premières qui sont
# indépendantes, et N_r = dét[ C(k_i, j)·d_(k_i − j) ], 0 ≤ j < r. Le cahier donne N_1 = −2, N_2 = 12, N_3 = 2⁷·3⁴,
# N_4 = 2¹²·3⁵·5·7 : on les retrouve, et l'on va jusqu'à r = 128. Avec un déterminant au lieu d'un seul entier, la
# divisibilité rattrape presque toute la taille : c'est ce qui donne Σ ln p/p ≤ ½ ln X + O(1) sur les 4k + 3
# (puis l'égalité, avec la même borne pour les 4k + 1 et le théorème de Mertens).
#
# Ce n'est pas la démonstration : c'est son premier rouage, sur l'exemple le plus simple.
#
# Usage : python3 lemniscate.py [nombre de termes, 1000 par défaut] [taille du plus grand déterminant, 128 par défaut]
#         (cinq minutes avec les valeurs par défaut)
import sys, json, math
from math import comb
sys.set_int_max_str_digits(1000000)                              # ces entiers ont des milliers de chiffres

def derivees(n):
    """f[a] = sl^(a)(0) pour a = 1, 5, …, 4n + 1. Produit de séries exponentielles : (uv)_k = Σ C(k, j) u_j v_(k−j)."""
    f, g, h = {1: 1}, {}, {}                                    # f = sl, g = sl², h = sl³
    for k in range(2, 4 * n):
        if k % 4 == 2:
            s = 0
            for j in range(1, (k + 1) // 2, 4): s += comb(k, j) * f[j] * f[k - j]
            s *= 2
            if (k // 2) % 4 == 1: s += comb(k, k // 2) * f[k // 2] ** 2
            g[k] = s
        elif k % 4 == 3:
            h[k] = sum(comb(k, j) * g[j] * f[k - j] for j in range(2, k, 4))
            f[k + 2] = -2 * h[k]
    return f

def valuation(x, p):
    """exposant de p dans l'entier x ≠ 0"""
    v = 0
    while x % p == 0:
        e, q = 1, p
        while x % (q * q) == 0: q *= q; e *= 2
        x //= q; v += e
    return v, x

def premiers(n):
    c = bytearray([1]) * (n + 1); c[0:2] = b"\0\0"
    for i in range(2, int(n ** 0.5) + 1):
        if c[i]: c[i * i::i] = bytearray(len(c[i * i::i]))
    return [i for i in range(n + 1) if c[i]]

def derivees_w(K):
    """d[k] = w^(k)(0) pour w″ = 6w² − 2, w(0) = w′(0) = 0"""
    d = [0] * (K + 3)
    for k in range(0, K + 1):
        w2 = sum(comb(k, j) * d[j] * d[k - j] for j in range(2, k - 1, 4)) if k % 4 == 0 and k >= 4 else 0
        d[k + 2] = 6 * w2 - (2 if k == 0 else 0)
    return d[:K + 1]

def choix_des_lignes(d, r, P0=(1 << 61) - 1):
    """les r premières lignes k ≥ r dont les vecteurs (C(k, j)·d_(k−j)), j < r, sont indépendants (rang calculé modulo P0)"""
    base, lignes = [], []
    for k in range(r, 4 * r + 1):
        v = [comb(k, j) * d[k - j] % P0 for j in range(r)]
        for piv, b in base:
            if v[piv]: c = v[piv]; v = [(x - c * y) % P0 for x, y in zip(v, b)]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = pow(v[piv], P0 - 2, P0); base.append((piv, [x * inv % P0 for x in v])); lignes.append(k)
        if len(lignes) == r: break
    return lignes

def determinant(M):
    """déterminant exact d'une matrice d'entiers (élimination de Bareiss, sans fractions)"""
    n = len(M); M = [l[:] for l in M]; signe, prec = 1, 1
    for i in range(n - 1):
        if M[i][i] == 0:
            j = next((j for j in range(i + 1, n) if M[j][i]), None)
            if j is None: return 0
            M[i], M[j] = M[j], M[i]; signe = -signe
        for j in range(i + 1, n):
            for k in range(i + 1, n): M[j][k] = (M[j][k] * M[i][i] - M[j][i] * M[i][k]) // prec
        prec = M[i][i]
    return signe * M[-1][-1]

def facteurs(x):
    """factorisation complète d'un entier de taille modérée : petits diviseurs, puis la méthode rho de Pollard"""
    def mr(n):
        if n < 2: return False
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if n % p == 0: return n == p
        d, s = n - 1, 0
        while d % 2 == 0: d //= 2; s += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            y = pow(a, d, n)
            if y in (1, n - 1): continue
            for _ in range(s - 1):
                y = y * y % n
                if y == n - 1: break
            else: return False
        return True
    def rho(n):
        c = 1
        while True:
            x = y = 2; d = 1
            while d == 1:
                x = (x * x + c) % n; y = (y * y + c) % n; y = (y * y + c) % n; d = math.gcd(abs(x - y), n)
            if d != n: return d
            c += 1
    out = {}; x = abs(x)
    for p in premiers(10000):
        v, x = valuation(x, p)
        if v: out[p] = v
    pile = [x] if x > 1 else []
    while pile:
        m = pile.pop()
        if mr(m): out[m] = out.get(m, 0) + 1
        else: d = rho(m); pile += [d, m // d]
    return out

def ecrit(x):
    """factorisation d'un petit entier, pour l'affichage"""
    out, x0 = [], abs(x)
    for p in premiers(200):
        v, x0 = valuation(x0, p)
        if v: out.append(f"{p}^{v}" if v > 1 else f"{p}")
    return " · ".join(out) + (f" · {x0}" if x0 > 1 else "")

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    f = derivees(n); A = sorted(f); res = {"n": n}
    assert [f[a] for a in A[:4]] == [1, -12, 3024, -4390848]
    print("Les premières dérivées du sinus lemniscatique en zéro :")
    for a in A[:7]: print(f"   a = {a:2d} : {f[a]:,}".replace(",", " ") + f" = {'−' if f[a] < 0 else ''}{ecrit(f[a])}")
    print(f"   … jusqu'à a = {A[-1]} : un entier de {len(str(abs(f[A[-1]])))} chiffres")
    # ------------------------------------------------------------ 1. les exposants, premier par premier
    P = premiers(100); inertes = [p for p in P if p % 4 == 3]; decomposes = [p for p in P if p % 4 == 1]
    V = {p: [valuation(abs(f[a]), p)[0] for a in A] for p in P}
    print("\nNombres premiers 4k + 3 (inertes) : exposant de p dans sl^(a)(0), comparé à a·p/(p² − 1)")
    res["inertes"] = {}
    for p in inertes:
        ec = [v - a * p / (p * p - 1) for a, v in zip(A, V[p])]; k = A.index(max(x for x in A if x <= 4 * n + 1))
        res["inertes"][p] = dict(min=min(ec), max=max(ec), dernier=V[p][-1])
        print(f"   p = {p:2d} : en a = {A[-1]}, exposant {V[p][-1]} pour a·p/(p² − 1) = {A[-1] * p / (p * p - 1):.1f} ; écart exposant − a·p/(p² − 1) sur tous les a : entre {min(ec):+.2f} et {max(ec):+.2f}")
    print("\nNombres premiers 4k + 1 (décomposés) : rien de systématique")
    res["decomposes"] = {}
    for p in decomposes:
        z = sum(1 for v in V[p] if v == 0) / len(A); m = sum(V[p]) / len(A)
        res["decomposes"][p] = dict(nuls=z, moyenne=m, max=max(V[p]), hasard=1 / (p - 1))
        print(f"   p = {p:2d} : exposant nul pour {100 * z:.1f} % des a, exposant moyen {m:.3f} (un entier pris au hasard : {1 / (p - 1):.3f}), maximum {max(V[p])}")
    # tous les nombres premiers jusqu'à 1000 : la borne tient-elle pour les 4k + 3 ? quels 4k + 1 apparaissent ?
    Pm = premiers(1000); pire = (0, 0, 0); accidents = []
    for p in Pm[1:]:
        if p % 4 == 3:
            for a in A:
                e = valuation(abs(f[a]), p)[0] - a * p / (p * p - 1)
                if e < pire[0]: pire = (e, p, a)
        else:
            prem = next((a for a in A if f[a] % p == 0), None)
            if prem: accidents.append((p, prem, sum(1 for a in A if f[a] % p == 0)))
    res["borne_1000"] = pire; res["accidents"] = accidents
    print(f"\nTous les nombres premiers 4k + 3 jusqu'à 1000, tous les a jusqu'à {A[-1]} : l'exposant n'est jamais à plus de {-pire[0]:.3f} sous a·p/(p² − 1) (p = {pire[1]}, a = {pire[2]})")
    print(f"Nombres premiers 4k + 1 jusqu'à 1000 qui divisent au moins une de ces dérivées : {len(accidents)} sur {sum(1 for p in Pm if p % 4 == 1)} ; les premiers : " + ", ".join(f"{p} (dès a = {a}, {k} fois)" for p, a, k in accidents[:6]))
    # les petites dérivées, factorisées en entier : de quelle forme sont leurs facteurs premiers ?
    n3 = n1 = 0; l3 = l1 = 0.0; amax = max(a for a in A if a <= 61); intrus = []
    for a in [x for x in A if 5 <= x <= amax]:
        for p, v in facteurs(f[a]).items():
            if p == 2: continue
            if p % 4 == 3: n3 += v; l3 += v * math.log(p)
            else: n1 += v; l1 += v * math.log(p); intrus.append((a, p))
    res["petites"] = dict(amax=amax, n3=n3, n1=n1, l3=l3, l1=l1, intrus=intrus)
    print(f"Dérivées de a = 5 à a = {amax}, factorisées en entier : {n3} facteurs premiers impairs de la forme 4k + 3, {n1} de la forme 4k + 1" + (f" ({', '.join(f'{p} en a = {a}' for a, p in intrus[:8])})" if intrus else ""))
    v2 = V[2]; res["deux"] = dict(dernier=v2[-1], pente=v2[-1] / A[-1])
    print(f"\nLe nombre 2 (ramifié) : exposant {v2[-1]} en a = {A[-1]}, soit {v2[-1] / A[-1]:.4f}·a")
    res["courbes"] = dict(a=A, **{str(p): V[p] for p in (3, 7, 11, 19, 5, 13, 17, 29)})
    # ------------------------------------------------------------ 2. le bilan de Tchebychev : divisibilité contre taille
    B = 200000; Pg = premiers(B)
    print(f"\nBilan « divisibilité contre taille » (tous les nombres premiers jusqu'à {B}) :")
    print("      a    ln|sl^(a)(0)|    part des 4k+3    part de 2    part des 4k+1    reste (facteurs premiers plus grands)")
    res["bilan"] = []
    for a in [x for x in A if x in (41, 101, 201, 401, 801, 1201, 1601, 2001, 2801, 3201, 4001, 6001, 8001)]:
        x = abs(f[a]); taille = math.log(x); s3 = s1 = 0.0; x, s2 = (lambda t: (t[1], t[0] * math.log(2)))(valuation(x, 2)); pmax3 = 0
        for p in Pg[1:]:
            if x == 1: break
            if x % p: continue
            v, x = valuation(x, p)
            if p % 4 == 3: s3 += v * math.log(p); pmax3 = p
            else: s1 += v * math.log(p)
        reste = math.log(x) if x > 1 else 0.0
        # la somme de Mertens des 4k + 3, que la divisibilité borne par la taille
        mert = sum(p * math.log(p) / (p * p - 1) for p in Pg if p % 4 == 3 and p <= a)
        res["bilan"].append(dict(a=a, taille=taille, s3=s3, s2=s2, s1=s1, reste=reste, mertens=mert, pmax3=pmax3))
        print(f"   {a:5d}   {taille:12.1f}   {100 * s3 / taille:10.1f} %   {100 * s2 / taille:8.1f} %   {100 * s1 / taille:10.2f} %   {100 * reste / taille:8.1f} %      (Σ p·ln p/(p² − 1) sur les 4k+3 ≤ a : {mert:.3f} ; taille/a : {taille / a:.3f})")
    # ------------------------------------------------------------ 3. le déterminant du cahier (feuille 14)
    R = int(sys.argv[2]) if len(sys.argv) > 2 else 128
    d = derivees_w(4 * R + 4)
    print("\nLe déterminant N_r de la courbe y² = x³ − x (cahier de P. Nelson, feuille 14 : N_1 = −2, N_2 = 12, N_3 = 2^7·3^4, N_4 = 2^12·3^5·5·7) :")
    Nr = {}
    for r in range(1, 9):
        k = choix_des_lignes(d, r); Nr[r] = determinant([[comb(ki, j) * d[ki - j] for j in range(r)] for ki in k])
        print(f"   N_{r} = {'−' if Nr[r] < 0 else ''}{ecrit(Nr[r])}        (lignes {', '.join(map(str, k))})")
    assert (Nr[1], Nr[2], Nr[3], Nr[4]) == (-2, 12, 2 ** 7 * 3 ** 4, 2 ** 12 * 3 ** 5 * 5 * 7)
    print("\nBilan « divisibilité contre taille » pour le déterminant :")
    print("     r        L    ln|N_r|    part des 4k+3    part de 2    part des 4k+1    reste    marge sur la borne L/p − r")
    res["determinant"] = []
    for r in [x for x in (4, 8, 16, 32, 64, 96, 128, 192, 256) if x <= R]:
        k = choix_des_lignes(d, r); assert len(k) == r
        N = determinant([[comb(ki, j) * d[ki - j] for j in range(r)] for ki in k]); L = sum(k) - comb(r, 2); x = abs(N); taille = math.log(x)
        v2, x = valuation(x, 2); s3 = s1 = 0.0; marge = 1e9
        for p in Pg[1:]:
            if p % 4 == 3 and p <= 4 * r: v, x = valuation(x, p); s3 += v * math.log(p); marge = min(marge, v - (L / p - r))
            elif x % p == 0:
                v, x = valuation(x, p)
                if p % 4 == 3: s3 += v * math.log(p)
                else: s1 += v * math.log(p)
        reste = math.log(x) if x > 1 else 0.0; assert marge >= 0
        res["determinant"].append(dict(r=r, L=L, taille=taille, s3=s3, s2=v2 * math.log(2), s1=s1, reste=reste, marge=marge))
        print(f"   {r:3d}   {L:6d}   {taille:9.1f}   {100 * s3 / taille:10.1f} %   {100 * v2 * math.log(2) / taille:8.1f} %   {100 * s1 / taille:10.2f} %   {100 * reste / taille:5.1f} %   {marge:8.1f}", flush=True)
    json.dump(res, open("lemniscate.json", "w"))
