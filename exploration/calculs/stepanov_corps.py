#!/usr/bin/env python3
"""stepanov_corps.py : la méthode de Stepanov sur les corps à q = pⁿ éléments, avec les dérivées de Hasse

stepanov.c travaille sur le corps à p éléments, où les dérivées ordinaires suffisent tant que la multiplicité l ne dépasse
pas p. Sur le corps à q = pⁿ éléments il faut l voisin de racine(q), souvent plus grand que p : on remplace alors la
dérivée k-ième par la dérivée divisée de Hasse, E_k(x^n) = C(n, k) x^(n-k). Tout le reste est identique :

    F = f^l · somme sur j < J de ( r_j + s_j g ) x^(q j),     g = f^((q-1)/2),   deg r_j, deg s_j < K = (q - d)/2 ;
    E_k(x^(q j)) = 0 pour 0 < k < q, donc E_k(F) = f^(l-k) · somme de ( R_jk + S_jk g ) x^(q j) ;
    aux points du corps où g = e, x^q = x : il suffit que Q_k = somme de ( R_jk + e S_jk ) x^j soit nul pour k < l.

Le programme construit F, puis VÉRIFIE DIRECTEMENT, par divisions successives dans le corps, que chaque point voulu est
racine au moins l fois, que F n'est pas nul, et que la borne tirée de son degré est vraie. Il compare au second membre du
théorème, écrit avec q à la place de p :   | N - q |  <=  2d + (d + 1) q / l + d l q / (q - d - l).

usage : python stepanov_corps.py

HONNÊTETÉ : des exemples, pas une démonstration. Le théorème pour tous les corps finis est celui de Stepanov (1969) et de
Schmidt (1976) ; il n'est pas de nous, et il porte sur les courbes, pas sur la fonction zêta de Riemann.
"""
import sys, math
from math import comb
import numpy as np


class Corps:
    """le corps à q = p^n éléments ; un élément est un entier de 0 à q − 1, ses chiffres en base p sont ses coordonnées"""

    def __init__(self, p, n):
        self.p, self.n, self.q = p, n, p ** n
        q = self.q
        dig = lambda a: [(a // p ** i) % p for i in range(n)]
        und = lambda v: sum(int(c) * p ** i for i, c in enumerate(v))
        # un polynôme unitaire irréductible de degré n sur F_p : le premier trouvé
        self.mod = None
        if n == 1:
            self.mod = [0, 1]
        else:
            for c in range(p ** n):
                m = dig(c) + [1]
                if self._irreductible(m):
                    self.mod = m; break
        D = [dig(a) for a in range(q)]
        self.add = np.array([[und([(x + y) % p for x, y in zip(D[a], D[b])]) for b in range(q)] for a in range(q)], dtype=np.int32)
        self.neg = np.array([und([(-x) % p for x in D[a]]) for a in range(q)], dtype=np.int32)

        def mul(a, b):
            r = [0] * (2 * n - 1)
            for i, x in enumerate(D[a]):
                for j, y in enumerate(D[b]):
                    r[i + j] = (r[i + j] + x * y) % p
            for i in range(2 * n - 2, n - 1, -1):          # réduction modulo le polynôme
                c = r[i]
                if c:
                    for j in range(n + 1):
                        r[i - n + j] = (r[i - n + j] - c * self.mod[j]) % p
            return und(r[:n])
        self.mul = np.array([[mul(a, b) for b in range(q)] for a in range(q)], dtype=np.int32)
        self.inv = np.zeros(q, dtype=np.int32)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])

    def _irreductible(self, m):
        p, n = self.p, self.n
        # essai direct : aucun diviseur unitaire de degré 1 … n/2
        def reste(a, b):
            a = a[:]
            while len(a) >= len(b):
                c = a[-1]
                if c:
                    for i in range(len(b)):
                        a[len(a) - len(b) + i] = (a[len(a) - len(b) + i] - c * b[i]) % p
                a.pop()
            return a
        for deg in range(1, n // 2 + 1):
            for c in range(p ** deg):
                b = [(c // p ** i) % p for i in range(deg)] + [1]
                if not any(reste(m, b)):
                    return False
        return True

    # ---- polynômes à coefficients dans le corps : tableaux numpy d'entiers
    def padd(self, a, b):
        n = max(len(a), len(b)); r = np.zeros(n, dtype=np.int32); r[:len(a)] = a
        r[:len(b)] = self.add[r[:len(b)], b]
        return r

    def pmul(self, a, b):
        if len(a) == 0 or len(b) == 0: return np.zeros(0, dtype=np.int32)
        r = np.zeros(len(a) + len(b) - 1, dtype=np.int32)
        for i, x in enumerate(a):
            if x:
                r[i:i + len(b)] = self.add[r[i:i + len(b)], self.mul[x][b]]
        return r

    def ppow(self, a, e):
        r = np.array([1], dtype=np.int32)
        for _ in range(e): r = self.pmul(r, a)
        return r

    def hasse(self, a, k):
        """dérivée de Hasse d'ordre k : somme des C(n, k) a_n x^(n−k)"""
        if len(a) <= k: return np.zeros(0, dtype=np.int32)
        c = np.array([comb(n, k) % self.p for n in range(k, len(a))], dtype=np.int32)
        return self.mul[c, a[k:]]

    def pdiv(self, a, b):
        """quotient exact de a par b (le reste doit être nul)"""
        a = a.copy(); db = len(b) - 1; ib = self.inv[b[-1]]
        if len(a) < len(b):
            assert not a.any(); return np.zeros(0, dtype=np.int32)
        qt = np.zeros(len(a) - db, dtype=np.int32)
        for i in range(len(a) - 1, db - 1, -1):
            c = self.mul[a[i], ib]; qt[i - db] = c
            if c:
                a[i - db:i + 1] = self.add[a[i - db:i + 1], self.neg[self.mul[c][b]]]
        assert not a.any(), "division non exacte"
        return qt

    def peval(self, a, x):
        r = 0
        for c in a[::-1]: r = int(self.add[self.mul[r, x], c])
        return r

    def strip(self, a):
        n = len(a)
        while n and a[n - 1] == 0: n -= 1
        return a[:n]


def noyau(F, M):
    """un vecteur non nul du noyau de la matrice M (lignes = équations) sur le corps F : la solution dont la dernière inconnue non nulle est la plus basse"""
    M = M.copy(); nl, nc = M.shape
    piv = {}; r = 0
    for c in range(nc):
        if r == nl: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        s = r + int(nz[0])
        if s != r: M[[r, s]] = M[[s, r]]
        M[r] = F.mul[F.inv[M[r, c]]][M[r]]
        for i in np.nonzero(M[:, c])[0]:
            if i != r:
                M[i] = F.add[M[i], F.neg[F.mul[M[i, c]][M[r]]]]
        piv[c] = r; r += 1
    libres = [c for c in range(nc) if c not in piv]
    if not libres: return None, r
    c0 = libres[0]; v = np.zeros(nc, dtype=np.int32); v[c0] = 1
    for c, i in piv.items():
        v[c] = F.neg[M[i, c0]]
    return v, r


def stepanov(F, f, e, l):
    """rend (degré de F, |S_e| + |S_0|, N) pour la multiplicité l, après vérification directe"""
    q, p = F.q, F.p; d = len(f) - 1
    K = (q - d) // 2
    assert d % 2 == 1 and 1 <= l < q - d and 2 * K + d <= q + 1
    Jg = 1 + (l * (2 * (K - 1) + (d - 1) * (l - 1))) // (2 * (2 * K - l))
    f = np.array(f, dtype=np.int32); m = (q - 1) // 2
    ee = 1 if e == 1 else int(F.neg[1])
    # colonnes rangées par degré apporté : (t, j, i)
    cols = sorted(((q * j + i + (m * d if t else 0), t, j, i) for t in (0, 1) for j in range(Jg) for i in range(K)))
    idx = {(t, j, i): c for c, (_, t, j, i) in enumerate(cols)}
    fpow = {}
    def fp(n):
        if n not in fpow: fpow[n] = F.ppow(f, n)
        return fpow[n]
    lignes = []
    for k in range(l):
        nr = K + Jg - 1 + k * (d - 1)
        E = np.zeros((nr, len(cols)), dtype=np.int32)
        for i in range(K):
            xi = np.zeros(i + 1, dtype=np.int32); xi[i] = 1
            R = F.strip(F.pdiv(F.hasse(F.pmul(fp(l), xi), k), fp(l - k)))
            S = F.strip(F.pdiv(F.hasse(F.pmul(fp(l + m), xi), k), fp(l + m - k)))
            assert len(R) <= i + 1 + k * (d - 1) and len(S) <= i + 1 + k * (d - 1)
            for j in range(Jg):
                if len(R): E[j:j + len(R), idx[(0, j, i)]] = R
                if len(S): E[j:j + len(S), idx[(1, j, i)]] = F.mul[ee][S]
        lignes.append(E)
    M = np.vstack(lignes)
    v, rang = noyau(F, M)
    assert v is not None
    g = fp(m)
    G = np.zeros(q * (Jg - 1) + K + m * d + 1, dtype=np.int32)
    for j in range(Jg):
        r = np.array([v[idx[(0, j, i)]] for i in range(K)], dtype=np.int32)
        s = F.strip(np.array([v[idx[(1, j, i)]] for i in range(K)], dtype=np.int32))
        t = F.padd(r, F.pmul(s, g)) if len(s) else r
        G[q * j:q * j + len(t)] = F.add[G[q * j:q * j + len(t)], t]
    P = F.strip(F.pmul(fp(l), F.strip(G)))
    assert len(P) > 0, "F est nul"
    # les points, et la multiplicité de chacun
    S = {1: [], -1: [], 0: []}
    moins1 = int(F.neg[1])
    for x in range(q):
        gx = F.peval(g, x)
        S[1 if gx == 1 else (-1 if gx == moins1 else 0)].append(x)
        assert gx in (0, 1, moins1)
    def mult(P, a, lim):
        cur = P.copy(); mlt = 0
        while mlt < lim and len(cur):
            r = 0; quo = np.zeros(max(len(cur) - 1, 0), dtype=np.int32)
            for i in range(len(cur) - 1, -1, -1):
                r = int(F.add[F.mul[r, a], cur[i]])
                if i > 0: quo[i - 1] = r
            if r: break
            mlt += 1; cur = quo
        return mlt
    pts = S[e] + S[0]
    mmin = min(mult(P, a, l) for a in pts) if pts else l
    assert mmin >= l, "multiplicité insuffisante"
    degF = len(P) - 1
    assert len(pts) * l <= degF
    N = 2 * len(S[1]) + len(S[0])
    return degF, len(pts), N, rang, M.shape, Jg


if __name__ == "__main__":
    print("LA MÉTHODE DE STEPANOV SUR LES CORPS À q = pⁿ ÉLÉMENTS, avec les dérivées de Hasse")
    print("=" * 100)
    print(__doc__.split("usage")[0].split("\n", 2)[2].rstrip())
    print()
    essais = [(5, 2, [1, 1, 0, 1], "x³ + x + 1"), (3, 3, [1, 2, 0, 1], "x³ + 2x + 1"), (7, 2, [1, 1, 0, 1], "x³ + x + 1"), (7, 2, [2, 1, 0, 3, 0, 1], "x⁵ + 3x³ + x + 2"),
              (3, 4, [1, 2, 0, 1], "x³ + 2x + 1"), (5, 3, [1, 1, 0, 1], "x³ + x + 1")]
    if "--court" in sys.argv: essais = essais[:3]
    print(f"   {'q':>5} {'f':>18} {'l':>3} {'p':>2} | {'inconnues':>9} {'rang':>6} | {'degré de F':>10} | {'N − q':>6} {'certifiée':>10} {'théorème':>9} {'Weil':>6}")
    total = 0
    for p, n, f, nom in essais:
        F = Corps(p, n); q = F.q; d = len(f) - 1
        for l in sorted(set([max(1, round(math.sqrt(q)) - 2), round(math.sqrt(q)), round(math.sqrt(q)) + 2])):
            if not (1 <= l < q - d and l < 2 * ((q - d) // 2)): continue
            res = {}
            for e in (1, -1):
                res[e] = stepanov(F, f, e, l); total += 1
            N = res[1][2]
            cert = max(2 * (res[1][0] // l) - q, 2 * (res[-1][0] // l) - q)
            assert 2 * q - 2 * (res[-1][0] // l) <= N <= 2 * (res[1][0] // l)
            th = 2 * d + (d + 1) * q / l + d * l * q / (q - d - l)
            assert abs(N - q) <= cert <= th + 1e-9 and abs(N - q) <= (d - 1) * math.sqrt(q) + 1e-9
            print(f"   {q:>5} {nom:>18} {l:>3} {p:>2} | {res[1][4][1]:>9} {res[1][3]:>6} | {res[1][0]:>10} | {N - q:>+6} {cert:>10} {th:>9.1f} {(d - 1) * math.sqrt(q):>6.1f}".replace(".", ","))
            sys.stdout.flush()
    print()
    print(f"   {total} polynômes construits et vérifiés. Dans chaque cas : F n'est pas nul, chaque point est racine au moins l fois")
    print("   (y compris quand l dépasse p, où les dérivées ordinaires ne suffiraient plus), et | N − q | ≤ borne certifiée ≤ second membre du théorème.")
    print()
    print("Ce sont des exemples. Ils ne disent rien de la fonction zêta de Riemann.")
