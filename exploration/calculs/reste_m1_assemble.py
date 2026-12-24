#!/usr/bin/env python3
"""reste_m1_assemble.py partie_a.txt partie_b.txt … > reste_m1_d9239.txt

Additionne, intervalle par intervalle, les sorties de reste_m1.c quand le calcul a été coupé en plusieurs morceaux.
Chaque ligne d'entrée : j, T(j), somme des w ln p / p, somme des w ln p, nombre de p avec w non nul, nombre de p,
pour les nombres premiers p du morceau qui tombent dans ]T(j-1), T(j)]. Les sommes sont additionnées en décimal exact."""
import sys
from decimal import Decimal, getcontext

getcontext().prec = 40
B = {}
for nom in sys.argv[1:]:
    for ligne in open(nom):
        j, T, a, b, n1, n2 = ligne.split(); j = int(j)
        x = B.setdefault(j, [int(T), Decimal(0), Decimal(0), 0, 0]); assert x[0] == int(T)
        x[1] += Decimal(a); x[2] += Decimal(b); x[3] += int(n1); x[4] += int(n2)
print("# reste_m1.c, d = 9239, module 1 : pour chaque intervalle ]T(j-1), T(j)], T(j) = partie entière de 10^(j/200) :")
print("# j   T(j)   somme des w ln p / p   somme des w ln p   nombre de p avec w non nul   nombre de p     (w = 1 - (p/d))")
for j in sorted(B):
    T, a, b, n1, n2 = B[j]
    print(j, T, f"{a:.22E}", f"{b:.22E}", n1, n2)
