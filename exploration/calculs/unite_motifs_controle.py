#!/usr/bin/env python3
"""unite_motifs_controle.py : le crible unite_motifs.c comparé à un calcul exact indépendant.

Un crible d'Ératosthène écrit autrement (un tableau de vrai / faux, avec numpy) refait, sur deux plages, tout ce que le programme en C
écrit : le compte de chacun des 335 triplets et des 420 quadruplets entre deux jalons, le nombre de nombres premiers impairs, et les
sommes des 1 / ln p, 1 / ln² p, 1 / ln³ p. Première plage : de 0 à 1 999 872, avec des jalons placés au hasard. Seconde plage :
20 millions de nombres au-dessus de 5 milliards, là où le programme en C fait les sommes mot par mot, et où les motifs à cheval sur
le début de la plage doivent être comptés.

usage : cc -O3 -march=native -o unite_motifs unite_motifs.c -lm ; python unite_motifs_controle.py
"""
import os, sys, math, random, subprocess, tempfile
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
DT, DQ = 60, 36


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
    nj = os.path.join(dossier, "jalons.txt"); f1 = os.path.join(dossier, "comptes.txt"); f2 = os.path.join(dossier, "premiers.txt")
    open(nj, "w").write("\n".join(map(str, jalons)) + "\n")
    subprocess.run([binaire, str(A), str(B), str(DT), str(DQ), nj, f1, f2], check=True)
    L = open(f1).read().split("\n")
    tri = [tuple(map(int, m.split(","))) for m in L[1].split(":")[1].split()]
    qua = [tuple(map(int, m.split(","))) for m in L[2].split(":")[1].split()]
    lignes = [l.split() for l in L[4:] if l and l[0] not in "#f"]
    lp = [l.split() for l in open(f2) if l[0] not in "#f"]
    assert [int(l[0]) for l in lignes] == jalons == [int(l[0]) for l in lp]
    bas = max(0, A - 200); seg = premiers(bas, B); n0 = bas + 1          # il faut les nombres premiers un peu avant A, pour les motifs à cheval
    prec, pire = A, [0.0, 0.0, 0.0]
    for l, lq in zip(lignes, lp):
        x = int(l[0]); assert len(l) == 1 + len(tri) + len(qua)
        q = np.nonzero(seg[prec + 1 - n0:x + 1 - n0])[0] + prec + 1; q = q[q > 2]
        for i, m in enumerate(tri + qua):
            bon = q[q - max(m) >= n0]
            for d in m:
                bon = bon[seg[bon - d - n0]]                              # ceux dont le compagnon q - d est premier
            assert len(bon) == int(l[1 + i]), (x, m, len(bon), l[1 + i])
        assert len(q) == int(lq[1])
        lg = np.log(q.astype(np.float64))
        for k in (1, 2, 3):
            pire[k - 1] = max(pire[k - 1], abs(math.fsum(1 / lg ** k) - float(lq[1 + k])))
        prec = x
    return len(tri), len(qua), len(lignes), pire


if __name__ == "__main__":
    binaire = os.path.join(ICI, "unite_motifs")
    if not os.path.exists(binaire):
        sys.exit("compiler d'abord : cc -O3 -march=native -o unite_motifs unite_motifs.c -lm")
    random.seed(7)
    with tempfile.TemporaryDirectory() as d:
        j1 = sorted(set(128 * random.randrange(1, 15623) for _ in range(7)) | {1999872})
        nt, nq, n, e = essai(binaire, 0, 1999872, j1, d)
        print(f"de 0 à 1 999 872, {n} jalons au hasard : les comptes des {nt} triplets et des {nq} quadruplets, et celui des nombres premiers, sont identiques à chaque jalon ;")
        print(f"   sommes des 1 / ln p, 1 / ln² p, 1 / ln³ p : plus grands désaccords {e[0]:.1e}, {e[1]:.1e}, {e[2]:.1e}")
        A = 4999999488; j2 = [5_000_000_000 + 128 * k for k in (40000, 90001, 156250)]
        nt, nq, n, e = essai(binaire, A, j2[-1], j2, d)
        print(f"de {A} à {j2[-1]}, {n} jalons : les comptes des {nt} triplets et des {nq} quadruplets, et celui des nombres premiers, sont identiques à chaque jalon ;")
        print(f"   sommes des 1 / ln p, 1 / ln² p, 1 / ln³ p (faites mot par mot) : plus grands désaccords {e[0]:.1e}, {e[1]:.1e}, {e[2]:.1e}")
