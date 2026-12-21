#!/usr/bin/env python3
"""stepanov_corps_plan.py : le plan pour étendre à tous les corps finis la borne de Stepanov démontrée dans Lean

Lean a accepté la borne de Stepanov pour la courbe y² = f(x) modulo p (verification/stepanov_en_lean_2.md,
lean/Stepanov2.lean). L'hypothèse de Riemann d'une courbe se lit sur tous les corps à q = pⁿ éléments : il faut la même
borne sur chacun. La démonstration y est la même, à un changement près : quand la multiplicité ℓ dépasse p, la dérivée
ordinaire ne détecte plus les racines multiples, et on la remplace par la dérivée de Hasse, D_k(x^n) = C(n, k)·x^(n−k).
Ce programme ne démontre rien : il essaie, sur de petits corps, les énoncés tels qu'ils seront proposés à Lean, pour
qu'aucun ne le soit s'il est faux.

Les objets, comme dans le fichier Lean (L est un corps ; q un entier, le plus souvent le nombre d'éléments de L) :
  opT(f, n, k, r)            le quotient de D_k(f^n·r) par f^(n−k) (la division de Lean, exacte d'après H1)
  polyFq(q, f, ℓ, J, r, s)   somme sur j < J de f^ℓ·(r_j + s_j·f^⌊q/2⌋)·x^(q·j)
  polyQq(q, f, ℓ, e, J, r, s, k)   somme sur j < J de (opT(f, ℓ, k, r_j) + e·opT(f, ℓ + ⌊q/2⌋, k, s_j))·x^j

Les énoncés (d = degré de f ; « degré » est le natDegree de Lean, qui vaut 0 pour le polynôme nul) :
  H1  RegleDeHasse       pour f ≠ 0 et k ≤ n : D_k(f^n·r) = f^(n−k)·opT(f, n, k, r)                      [tout corps]
  H2  DegreDeT           pour f ≠ 0 et k ≤ n : degré(opT(f, n, k, r)) ≤ degré(r) + k·(d − 1)             [tout corps]
  H3  LineariteDeT       pour f ≠ 0 et k ≤ n : opT(f, n, k, ·) est additive, et commute aux constantes   [tout corps]
  H4  PuissancesDeX      sur un corps à q éléments, pour k < q : D_k(H·x^(q·j)) = D_k(H)·x^(q·j)
  H5  AuxPointsHasse     sur un corps à q éléments, en a, avec e = f(a)^⌊q/2⌋, pour k ≤ ℓ et k < q :
                         D_k(F)(a) = f(a)^(ℓ−k)·Q_k(a)
  H6  MultipliciteHasse  si F ≠ 0 et D_k(F)(a) = 0 pour tout k < ℓ : a est racine de F d'ordre ℓ au moins [tout corps]
  H7  RacinesHasse       si ℓ ≤ q et Q_k = 0 pour tout k < ℓ : D_k(F) s'annule, pour k < ℓ, là où f^⌊q/2⌋ = e et là où f = 0
  H8  DegreDeQq          si d, J, K ≥ 1, k ≤ ℓ et degré(r_j), degré(s_j) < K : degré(Q_k) < K + J − 1 + k·(d − 1)
  H9  ExistenceHasse     si Σ_{k<ℓ} (K + J − 1 + k·(d − 1)) < 2·J·K : il existe r, s de degrés < K, non tous nuls,
                         avec Q_k = 0 pour k < ℓ                                                        [tout corps, tout q]
  H10 BlocDominantq      si degré(r_j) < q et l'un des r_j (j < J) n'est pas nul : Σ r_j·x^(q·j) ≠ 0, de degré
                         q·j₀ + degré(r_j₀) pour un j₀ < J                                               [tout corps, tout q]
  H11 NonNulq            si q et d sont impairs, 2K + d ≤ q, degrés < K, et r, s non tous nuls : F ≠ 0  [tout corps]
  H12 DegreDeFq          si J, K ≥ 1 et degrés < K : degré(F) ≤ ℓ·d + (K − 1) + ⌊q/2⌋·d + q·(J − 1)     [tout corps]
  H13 UnSigneq           sur un corps à q éléments, q impair, sous les conditions de H9 et H11, avec 1 ≤ ℓ ≤ q :
                         ℓ·#{a : f(a)^⌊q/2⌋ = e ou f(a) = 0} ≤ ℓ·d + (K − 1) + ⌊q/2⌋·d + q·(J − 1)
  H14 Comptageq          sur un corps à q éléments, q impair : N + #{f = 0} = 2·#{f^⌊q/2⌋ = 1 ou f = 0},
                         et N + 2·#{f^⌊q/2⌋ = −1 ou f = 0} = 2q + #{f = 0}
  le théorème            sur un corps à q éléments, q impair, d impair, 1 ≤ ℓ < q − d :
                         |N − q| ≤ 2d + (d + 1)·q/ℓ + d·ℓ·q/(q − d − ℓ)
  le corollaire          sur un corps à q éléments, q impair, d impair : |N − q| ≤ 5·d·√q
L'arithmétique (E12 du plan précédent, déjà démontrée dans Lean) vaut pour tout entier impair : elle est reprise telle quelle.

Les corps essayés ont 3, 5, 7, 9, 11, 13, 25, 27, 49, 81, 121 et 125 éléments. Sur ceux à 9, 25, 27, 81 et 125 éléments,
des multiplicités ℓ plus grandes que p sont essayées : c'est là que les dérivées de Hasse servent.

usage : python stepanov_corps_plan.py [--json sortie.json]            (une dizaine de secondes)
La sortie publiée est stepanov_corps_plan.txt.

HONNÊTETÉ : des essais, pas une démonstration. Le théorème pour tous les corps finis est celui de Stepanov (1969),
étendu par Schmidt et Bombieri ; il porte sur des courbes, pas sur la fonction zêta de Riemann."""
import sys, os, math, random
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stepanov_corps as sc                                            # l'arithmétique des corps à pⁿ éléments, le noyau

Z = lambda: np.zeros(0, dtype=np.int32)
A = lambda v: np.array(v, dtype=np.int32)


def deg(a):
    """le natDegree de Lean : 0 pour le polynôme nul"""
    return max(len(a) - 1, 0)


def egal(F, a, b):
    a, b = F.strip(a), F.strip(b)
    return len(a) == len(b) and bool((a == b).all())


def somme(F, a, b): return F.strip(F.padd(a, b))
def scal(F, c, a): return F.strip(F.mul[c][a]) if len(a) else Z()
def prod(F, a, b): return F.strip(F.pmul(a, b))


def decale(a, n):
    """a·x^n"""
    return np.concatenate([np.zeros(n, dtype=np.int32), a]) if len(a) else Z()


def alea(F, d):
    """un polynôme de degré exactement d (d = −1 : le polynôme nul)"""
    if d < 0:
        return Z()
    return A([random.randrange(F.q) for _ in range(d)] + [random.randrange(1, F.q)])


def sous(F, K):
    """un polynôme de degré plus petit que K, parfois nul"""
    return alea(F, random.randint(0, K - 1)) if random.random() < 0.8 else Z()


class Outils:
    def __init__(self, F):
        self.F = F; self.pw = {}

    def puiss(self, f, n):
        cle = (f.tobytes(), n)
        if cle not in self.pw:
            self.pw[cle] = self.F.strip(self.F.ppow(f, n))
        return self.pw[cle]

    def hasse(self, a, k): return self.F.strip(self.F.hasse(a, k))

    def opT(self, f, n, k, r):
        """la division doit tomber juste : c'est H1 (pdiv s'arrête sinon)"""
        F = self.F
        num = self.hasse(prod(F, self.puiss(f, n), r), k)
        return F.strip(F.pdiv(num, self.puiss(f, n - k))) if len(num) else Z()

    def polyF(self, q, f, l, J, r, s):
        F = self.F; g = self.puiss(f, q // 2); fl = self.puiss(f, l); tot = Z()
        for j in range(J):
            tot = somme(F, tot, decale(prod(F, fl, somme(F, r[j], prod(F, s[j], g))), q * j))
        return tot

    def polyQ(self, q, f, l, e, J, r, s, k):
        F = self.F; tot = Z()
        for j in range(J):
            tot = somme(F, tot, decale(somme(F, self.opT(f, l, k, r[j]), scal(F, e, self.opT(f, l + q // 2, k, s[j]))), j))
        return tot


def choix(q, d, l):
    """le J et le K de l'arithmétique (E12), avec q à la place de p"""
    K = (q - d) // 2
    return (2 * l * (K - 1) + (d - 1) * l * (l - 1)) // (2 * (q - d - l)) + 1, K


def solution(O, q, f, l, e, J, K):
    """des r_j, s_j de degrés < K, non tous nuls, avec Q_k = 0 pour k < l : le système est écrit sur les monômes (H3),
    et c'est la vérification faite ensuite avec polyQ, sur la solution entière, qui compte"""
    F = O.F; d = len(f) - 1; m = q // 2
    cols = [(t, j, i) for t in (0, 1) for j in range(J) for i in range(K)]
    lignes = []
    for k in range(l):
        nr = K + J - 1 + k * (d - 1)
        E = np.zeros((nr, len(cols)), dtype=np.int32)
        for i in range(K):
            xi = np.zeros(i + 1, dtype=np.int32); xi[i] = 1
            R = O.opT(f, l, k, xi); S = scal(F, e, O.opT(f, l + m, k, xi))
            assert len(R) <= nr - (J - 1) and len(S) <= nr - (J - 1), ("H8 sur un monôme", q, k, i)
            for j in range(J):
                if len(R): E[j:j + len(R), cols.index((0, j, i))] = R
                if len(S): E[j:j + len(S), cols.index((1, j, i))] = S
        lignes.append(E)
    M = np.vstack(lignes)
    assert M.shape[0] < M.shape[1], "moins d'inconnues que d'équations"
    v, rang = sc.noyau(F, M)
    assert v is not None
    r = [F.strip(A([v[cols.index((0, j, i))] for i in range(K)])) for j in range(J)]
    s = [F.strip(A([v[cols.index((1, j, i))] for i in range(K)])) for j in range(J)]
    return r, s


def multiplicite(F, P, a):
    cur = P.copy(); mlt = 0
    while len(cur):
        r = 0; quo = np.zeros(max(len(cur) - 1, 0), dtype=np.int32)
        for i in range(len(cur) - 1, -1, -1):
            r = int(F.add[F.mul[r, a], cur[i]])
            if i > 0: quo[i - 1] = r
        if r: break
        mlt += 1; cur = quo
    return mlt


def pw(F, a, n):
    r = 1
    for _ in range(n): r = int(F.mul[r, a])
    return r


if __name__ == "__main__":
    random.seed(20261221)
    print("Le plan pour tous les corps finis : quatorze énoncés, le théorème et son corollaire, essayés sur de petits corps")
    print("(Ce n'est pas une démonstration : chaque énoncé est essayé, pas prouvé. Aucun n'a encore été soumis à Lean.)")
    print()
    CORPS = [(3, 1), (5, 1), (7, 1), (3, 2), (11, 1), (13, 1), (5, 2), (3, 3), (7, 2), (3, 4), (11, 2), (5, 3)]
    N = {}; corps = {}
    for p, n in CORPS:
        corps[p ** n] = sc.Corps(p, n)
    cpt = lambda nom, k=1: N.__setitem__(nom, N.get(nom, 0) + k)

    # ---------------------------------------------------------------- H1, H2, H3 : la règle, le degré, la linéarité
    au_dela = 0
    for q, F in corps.items():
        O = Outils(F); p = F.p
        for _ in range(400 if q <= 13 else (150 if q <= 49 else 40)):
            f = alea(F, random.choice([0, 1, 2, 3, 3, 5])); d = len(f) - 1
            n = random.choice([0, 1, 2, 3, 4, 5, 6, q // 2 + 1, q // 2 + 3]) if q <= 27 else random.choice([0, 1, 2, 3, 5, 7, 8])
            for k in range(0, n + 1):
                if k > 8 and k not in (p, p + 1, 2 * p):
                    continue
                r, r2 = alea(F, random.randint(-1, 5)), alea(F, random.randint(-1, 5)); c = random.randrange(q)
                T = O.opT(f, n, k, r)                                                      # H1 : division exacte
                assert egal(F, O.hasse(prod(F, O.puiss(f, n), r), k), prod(F, O.puiss(f, n - k), T)), ("H1", q, f, n, k, r)
                cpt("H1  RegleDeHasse"); au_dela += k >= p
                assert deg(T) <= deg(r) + k * max(d - 1, 0), ("H2", q, f, n, k, r); cpt("H2  DegreDeT")
                assert egal(F, O.opT(f, n, k, somme(F, r, r2)), somme(F, T, O.opT(f, n, k, r2))), ("H3 +", q, f, n, k)
                assert egal(F, O.opT(f, n, k, scal(F, c, r)), scal(F, c, T)), ("H3 ·", q, f, n, k); cpt("H3  LineariteDeT")

    # ---------------------------------------------------------------- H4 : dériver ne touche pas aux puissances x^(q·j)
    limite = 0
    for q, F in corps.items():
        O = Outils(F)
        for _ in range(40 if q <= 49 else 8):
            H = alea(F, random.randint(-1, 2 * q + 3)); j = random.randint(0, 3)
            for k in range(q):
                assert egal(F, O.hasse(decale(H, q * j), k), decale(O.hasse(H, k), q * j)), ("H4", q, j, k); cpt("H4  PuissancesDeX")
        # la condition k < q est nécessaire : D_q(x^q) = 1, alors que D_q(1)·x^q = 0
        assert egal(F, O.hasse(decale(A([1]), q), q), A([1])); limite += 1

    # ---------------------------------------------------------------- H6 : la multiplicité, lue sur les dérivées de Hasse
    for q, F in corps.items():
        O = Outils(F); p = F.p
        for _ in range(300 if q <= 13 else 80):
            a = random.randrange(q); m = random.choice([0, 1, 2, p - 1, p, p + 1, 2 * p, 2 * p + 1])
            G = alea(F, random.randint(0, 6))
            P = prod(F, O.puiss(A([int(F.neg[a]), 1]), m), G)
            vraie = multiplicite(F, P, a)
            nulles = 0
            while nulles <= len(P) and F.peval(O.hasse(P, nulles), a) == 0:
                nulles += 1
            assert nulles == vraie >= m, ("H6", q, a, m); cpt("H6  MultipliciteHasse")   # donc : D_k(a) = 0 pour k < ℓ  ⇒  ordre ≥ ℓ

    # ---------------------------------------------------------------- H5, H8, H12 : aux points ; les degrés
    for q, F in corps.items():
        O = Outils(F); m = q // 2
        for _ in range(60 if q <= 13 else (20 if q <= 49 else 4)):
            f = alea(F, random.choice([0, 1, 2, 3, 3, 5])); d = len(f) - 1
            l = random.randint(0, 5); J = random.randint(1, 3); K = random.randint(1, 4)
            r = [sous(F, K) for _ in range(J)]; s = [sous(F, K) for _ in range(J)]
            P = O.polyF(q, f, l, J, r, s)
            assert deg(P) <= l * d + (K - 1) + m * d + q * (J - 1), ("H12", q, f, l, J, K); cpt("H12 DegreDeFq")
            for k in range(0, min(l, q - 1) + 1):
                DkP = O.hasse(P, k); Q = {}
                for a in range(q):
                    fa = F.peval(f, a); e = pw(F, fa, m)
                    if e not in Q:
                        Q[e] = O.polyQ(q, f, l, e, J, r, s, k)
                    assert F.peval(DkP, a) == int(F.mul[pw(F, fa, l - k), F.peval(Q[e], a)]), ("H5", q, f, l, k, a); cpt("H5  AuxPointsHasse")
                if d >= 1:
                    for e in set(Q) | {random.randrange(q) for _ in range(4)}:
                        Qk = Q[e] if e in Q else O.polyQ(q, f, l, e, J, r, s, k)
                        assert deg(Qk) < K + J - 1 + k * (d - 1), ("H8", q, f, l, k); cpt("H8  DegreDeQq")

    # ---------------------------------------------------------------- H10 : le bloc dominant, pour un entier q quelconque
    for qc, F in corps.items():
        for _ in range(300):
            q = random.choice([1, 2, 3, 4, 5, 6, 7, qc]); J = random.randint(1, 4)
            r = [alea(F, random.randint(0, q - 1)) if random.random() < 0.6 else Z() for _ in range(J)]
            if not any(len(x) for x in r):
                continue
            tot = Z()
            for j in range(J):
                tot = somme(F, tot, decale(r[j], q * j))
            j0 = max(j for j in range(J) if len(r[j]))
            assert len(tot) and deg(tot) == q * j0 + deg(r[j0]), ("H10", qc, q); cpt("H10 BlocDominantq")

    # ---------------------------------------------------------------- H11 : F n'est pas nul, pour des r, s quelconques et un q impair quelconque
    for qc, F in corps.items():
        O = Outils(F)
        for _ in range(300 if qc <= 13 else 100):
            q = random.choice([qc | 1, 5, 7, 9, 11, 13]); d = random.choice([x for x in (1, 3, 5) if x < q]); K = (q - d) // 2
            if K < 1:
                continue
            K = random.randint(1, K); f = alea(F, d); J = random.randint(1, 3); l = random.randint(0, 3)
            r = [sous(F, K) for _ in range(J)]; s = [sous(F, K) for _ in range(J)]
            if not any(len(x) for x in r + s):
                continue
            assert len(O.polyF(q, f, l, J, r, s)), ("H11", qc, q, f); cpt("H11 NonNulq")

    # ---------------------------------------------------------------- H14, le théorème et le corollaire : des courbes, comptées point par point
    serre = 0.0; serre5 = 0.0; nT = nC = 0; courbes = []
    for q, F in corps.items():
        m = q // 2; moins1 = int(F.neg[1]); carre = [int(F.mul[y, y]) for y in range(q)]
        nb = np.bincount(np.array(carre), minlength=q)                                    # nombre de y de carré donné
        for d in (1, 3, 5, 7):
            for _ in range(60 if q <= 13 else (25 if q <= 49 else 8)):
                if d + 1 >= q and d > 1:
                    continue
                f = alea(F, d)
                val = [F.peval(f, x) for x in range(q)]
                Np = int(sum(nb[v] for v in val)); Z0 = sum(1 for v in val if v == 0)
                gv = [pw(F, v, m) for v in val]
                assert all(g in (0, 1, moins1) for g in gv)
                Tp = sum(1 for v, g in zip(val, gv) if g == 1 or v == 0); Tm = sum(1 for v, g in zip(val, gv) if g == moins1 or v == 0)
                assert Np + Z0 == 2 * Tp and Np + 2 * Tm == 2 * q + Z0, ("H14", q, f); cpt("H14 Comptageq")
                assert abs(Np - q) <= 5 * d * math.sqrt(q), ("corollaire", q, f); nC += 1
                serre5 = max(serre5, abs(Np - q) / (5 * d * math.sqrt(q)))
                for l in range(1, q - d):
                    borne = 2 * d + (d + 1) * q / l + d * l * q / (q - d - l)
                    assert abs(Np - q) <= borne + 1e-9, ("théorème", q, f, l); nT += 1
                    serre = max(serre, abs(Np - q) / borne)
                    J, K = choix(q, d, l)                                                 # H13, par le seul décompte
                    assert J >= 1 and K >= 1 and 2 * K + d <= q and sum(K + J - 1 + k * (d - 1) for k in range(l)) < 2 * J * K
                    D = l * d + (K - 1) + m * d + q * (J - 1)
                    assert l * Tp <= D and l * Tm <= D, ("H13", q, f, l); cpt("H13 UnSigneq", 2)
                courbes.append((q, d, Np))

    # ---------------------------------------------------------------- H7, H9, H11, H12 : la construction entière, vérifiée par division
    nb_constr = 0; grands = []
    PLAN = [(3, [1]), (5, [1, 3]), (7, [1, 3, 5]), (9, [1, 3, 5]), (11, [1, 3, 5]), (13, [3, 5]), (25, [3, 5]), (27, [3]), (49, [3]), (81, [3]), (121, [3]), (125, [3])]
    for q, degres in PLAN:
        F = corps[q]; O = Outils(F); p = F.p; m = q // 2; moins1 = int(F.neg[1])
        for d in degres:
            if d + 1 >= q:
                continue
            f = alea(F, d)
            val = [F.peval(f, x) for x in range(q)]; gv = [pw(F, v, m) for v in val]
            ells = {9: [1, 2, 3, 4, 5], 11: [1, 2, 3, 4], 13: [1, 2, 4], 25: [1, 3, 5, 6, 7], 27: [1, 3, 4, 5, 6], 49: [1, 4, 7], 81: [1, 4, 9], 121: [1, 6],
                    125: [2, 6, 11]}.get(q, [1, 2, 3, 4, 5])
            ells = [l for l in ells if l < q - d]
            for l in ells:
                J, K = choix(q, d, l)
                for e in (1, moins1):
                    r, s = solution(O, q, f, l, e, J, K)                                   # H9
                    assert all(len(x) <= K for x in r + s) and any(len(x) for x in r + s); cpt("H9  ExistenceHasse")
                    assert all(len(O.polyQ(q, f, l, e, J, r, s, k)) == 0 for k in range(l)), ("H9 : Q_k", q, f, l)
                    P = O.polyF(q, f, l, J, r, s)
                    assert len(P), ("H11", q, f, l); cpt("H11 NonNulq")
                    D = l * d + (K - 1) + m * d + q * (J - 1)
                    assert deg(P) <= D; cpt("H12 DegreDeFq")
                    pts = [a for a in range(q) if gv[a] == e or val[a] == 0]; DP = [O.hasse(P, k) for k in range(l)]
                    for a in pts:                                                           # H7, puis H6 par division
                        assert all(F.peval(DP[k], a) == 0 for k in range(l)), ("H7", q, f, l, a); cpt("H7  RacinesHasse")
                        assert multiplicite(F, P, a) >= l, ("H6 sur F", q, f, l, a)
                    assert l * len(pts) <= deg(P) <= D, ("H13", q, f, l); cpt("H13 UnSigneq")
                    nb_constr += 1
                    if l > p: grands.append((q, p, l))

    vir = lambda v: f"{v:.3f}".replace(".", ",")
    mil = lambda v: f"{v:,}".replace(",", " ")
    for nom in sorted(N, key=lambda x: int(x[1:3])):
        print(f"  {nom:<24}{N[nom]:>8} essais, aucun contre-exemple")
    print(f"  {'le théorème':<24}{nT:>8} essais, aucun contre-exemple")
    print(f"  {'le corollaire':<24}{nC:>8} essais, aucun contre-exemple")
    print()
    print(f"Corps essayés : {', '.join(str(q) for q in corps)} éléments.")
    print(f"Courbes comptées point par point : {len(courbes)}, de degré 1, 3, 5 et 7.")
    print(f"H1 a été essayé {au_dela} fois avec un ordre de dérivation k au moins égal à p, où la dérivée ordinaire serait nulle.")
    print(f"H4 : sur chacun des {limite} corps, D_q(x^q) = 1 ; la condition k < q est donc nécessaire.")
    gg = sorted(set(grands))
    print(f"La construction entière (H9, puis H11, H12, H7, H13) a été faite {nb_constr} fois ; chaque point voulu est racine de F")
    print(f"à l'ordre ℓ au moins, vérifié par divisions successives. Dont {len(grands)} fois avec ℓ plus grand que p :")
    print("  " + " ; ".join(f"q = {q} : ℓ = " + ", ".join(str(l) for qq, p, l in gg if qq == q) for q in sorted({g[0] for g in gg})) + ".")
    print(f"Pour le théorème, l'écart |N − q| atteint au plus {vir(serre)} fois la borne ; pour le corollaire, {vir(serre5)} fois 5·d·√q.")

    # ---------------------------------------------------------------- le corollaire : l'arithmétique seule, en entiers exacts
    pire = 0.0; nA = 0
    for d in range(1, 200, 2):
        q0 = 25 * d * d + 1
        for q in list(range(q0, q0 + 1500)) + [q0 * 10 ** k + 7 for k in range(1, 10)]:
            l = math.isqrt(q); Dn = q - d - l
            assert l >= 1 and Dn > 0
            num = 2 * d * l * Dn + (d + 1) * q * Dn + d * l * l * q; den = l * Dn      # la borne du théorème vaut num/den
            assert num * num <= 25 * d * d * q * den * den, ("corollaire, arithmétique", d, q); nA += 1
            pire = max(pire, num / den / (5 * d * math.sqrt(q)))
    print()
    print("Le corollaire, par l'arithmétique seule. Si q ≤ 25·d², l'écart |N − q| ≤ q ≤ 5·d·√q. Sinon, avec ℓ = la partie entière")
    print(f"de √q, la borne du théorème ne dépasse pas 5·d·√q : essayé en entiers exacts pour {mil(nA)} couples (d, q), d impair")
    print(f"de 1 à 199 ; elle atteint au plus {vir(pire)} fois 5·d·√q.")
    if "--json" in sys.argv:
        import json
        json.dump({"essais": {k.split()[0]: v for k, v in N.items()}, "theoreme": nT, "corollaire": nC, "serre": serre, "serre5": serre5,
                   "corps": list(corps), "courbes": len(courbes), "au_dela": au_dela, "constructions": nb_constr, "grands": gg,
                   "arith": nA, "pire_arith": pire},
                  open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1)
