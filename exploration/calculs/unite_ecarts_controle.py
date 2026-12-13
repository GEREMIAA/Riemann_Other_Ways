#!/usr/bin/env python3
"""unite_ecarts_controle.py : le crible unite_ecarts.c comparé à un calcul exact indépendant.

Un crible d'Ératosthène écrit autrement (un tableau de vrai / faux, avec numpy) refait, sur deux plages, tout ce que le programme en C écrit :
  - le nombre de paires (q - h, q) pour chacun des 500 écarts, entre deux jalons ;
  - le nombre de nombres premiers impairs et la somme des 1 / ln p, entre deux jalons.
Première plage : de 0 à 1 999 872, avec des jalons placés au hasard. Seconde plage : 20 millions de nombres au-dessus de 5 milliards,
là où le programme en C ne fait plus la somme des 1 / ln p nombre par nombre, mais mot par mot.

usage : cc -O3 -march=native -o unite_ecarts unite_ecarts.c -lm ; python unite_ecarts_controle.py
"""
import os, sys, math, random, subprocess, tempfile
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
G = 500


def premiers(a, b):
    """tableau de vrai / faux : la case i dit si a + 1 + i est premier (pour a + 1 <= n <= b)"""
    r = math.isqrt(b) + 1
    petit = np.ones(r + 1, bool); petit[:2] = False
    for i in range(2, math.isqrt(r) + 1):
        if petit[i]:
            petit[i * i::i] = False
    seg = np.ones(b - a, bool)
    for p in np.nonzero(petit)[0]:
        p = int(p); d = max(p * p, (a + p) // p * p)
        seg[d - a - 1::p] = False
    if a == 0:
        seg[0] = False
    return seg


def essai(binaire, A, B, jalons, dossier):
    nj = os.path.join(dossier, "jalons.txt"); f1 = os.path.join(dossier, "paires.txt"); f2 = os.path.join(dossier, "premiers.txt")
    open(nj, "w").write("\n".join(map(str, jalons)) + "\n")
    subprocess.run([binaire, str(A), str(B), str(G), nj, f1, f2], check=True)
    bas = max(0, A - 2 * G - 2)                                    # il faut les nombres premiers un peu avant A, pour les paires à cheval
    seg = premiers(bas, B); n0 = bas + 1                           # seg[i] <-> n0 + i
    lp = [l.split() for l in open(f1) if l[0] not in "#f"]; lq = [l.split() for l in open(f2) if l[0] not in "#f"]
    assert [int(l[0]) for l in lp] == jalons == [int(l[0]) for l in lq]
    prec, pire = A, 0.0
    for a, b in zip(lp, lq):
        x = int(a[0])
        q = np.nonzero(seg[prec + 1 - n0:x + 1 - n0])[0] + prec + 1                    # les premiers q avec prec < q <= x
        q = q[q > 2]
        for g in range(1, G + 1):
            bon = q[q - 2 * g >= n0]
            c = int(np.count_nonzero(seg[bon - 2 * g - n0]))                             # ceux dont le compagnon q - 2g est premier
            assert c == int(a[g]), (x, 2 * g, c, int(a[g]))
        assert len(q) == int(b[1]), (x, len(q), b[1])
        pire = max(pire, abs(math.fsum(1 / np.log(q.astype(np.float64))) - float(b[2])))
        prec = x
    return len(jalons), pire


if __name__ == "__main__":
    binaire = os.path.join(ICI, "unite_ecarts")
    if not os.path.exists(binaire):
        sys.exit("compiler d'abord : cc -O3 -march=native -o unite_ecarts unite_ecarts.c -lm")
    random.seed(5)
    with tempfile.TemporaryDirectory() as d:
        j1 = sorted(set(128 * random.randrange(1, 15623) for _ in range(9)) | {1999872})
        n, e = essai(binaire, 0, 1999872, j1, d)
        print(f"de 0 à 1 999 872, {n} jalons au hasard : les {G} comptes de paires et le compte des nombres premiers sont identiques à chaque jalon ;")
        print(f"   somme des 1 / ln p : plus grand désaccord {e:.1e}")
        A = 4999999488; j2 = [5_000_000_000 + 128 * k for k in (40000, 90001, 156250)]
        n, e = essai(binaire, A, j2[-1], j2, d)
        print(f"de {A} à {j2[-1]}, {n} jalons : les {G} comptes de paires et le compte des nombres premiers sont identiques à chaque jalon ;")
        print(f"   somme des 1 / ln p (faite mot par mot) : plus grand désaccord {e:.1e}")
