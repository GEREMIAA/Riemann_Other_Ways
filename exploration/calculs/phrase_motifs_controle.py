#!/usr/bin/env python3
"""Contrôle de phrase_motifs.c par un calcul indépendant : de 10 000 à LIM, tout est refait en Python avec les intégrales exactes
(pas de quadrature), puis comparé ligne à ligne à la sortie du crible : comptes, extrêmes de chaque case et leur endroit,
changements de signe, changements de meneur, égalités, temps passé au-dessus de zéro. Le crible est aussi relancé en deux morceaux.

  cc -O2 -o phrase_motifs phrase_motifs.c -lm
  python phrase_motifs_controle.py 3000000          (le binaire ./phrase_motifs doit être dans le dossier courant)
"""
import sys, math, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import phrase_motifs as E
except ImportError:
    import motifs as E
LIM = int(float(sys.argv[1])) if len(sys.argv) > 1 else 3000000; A = 10 ** 4; MIL = int(sys.argv[2]) if len(sys.argv) > 2 else A + (LIM - A) // 3 // 2 * 2
os.makedirs("essais", exist_ok=True)
s = E.Suivi(); cases = {c: {} for c in ("A", "B", "Q", "U")}; jal = {}
jalons = sorted(set([d * m for d in (10 ** e for e in range(1, 14)) for m in (1, 2, 5)] + [2 ** e for e in range(4, 63)] + [A + (LIM - A) // 2]))
jalons = [j for j in jalons if A < j <= LIM and j % 2 == 0]
ij = 0; base = None; I0 = E.integrales(A)
def photo(x):
    s.arret(x); i = E.integrales(x)
    return {"haut": dict(s.haut), "k": dict(s.k), "nA": dict(s.nA), "nC": dict(s.nC), "meneU": s.meneU, "egalU": s.egalU, "posU": s.posU, "negU": s.negU, "I3": float(i[0] - I0[0]), "I4": float(i[1] - I0[1])}
def diff(a, b):
    return {c: ({h: a[c][h] - b[c][h] for h in a[c]} if isinstance(a[c], dict) else a[c] - b[c]) for c in a}
def maj(c, b, vmax, xmax, vmin, xmin, w):
    u = cases[c].setdefault(b, {"n": 0, "max": -1e300, "min": 1e300, "nmax": -1e300, "nmin": 1e300})
    if vmax > u["max"]: u["max"], u["xmax"] = vmax, xmax
    if vmin < u["min"]: u["min"], u["xmin"] = vmin, xmin
    if vmax * w > u["nmax"]: u["nmax"], u["xnmax"] = vmax * w, xmax
    if vmin * w < u["nmin"]: u["nmin"], u["xnmin"] = vmin * w, xmin
    u["fin"], u["xfin"] = vmax, xmax; u["n"] += 1
etat = None
for q, ms in E.evenements(LIM):
    if q > A and base is None:
        etat = s.etat(A); base = photo(A); s.premier = {c: 0 for c in E.MOTIFS}; s.pres = {c: 1e300 for c in E.MOTIFS}
    while base is not None and ij < len(jalons) and q > jalons[ij]:
        jal[jalons[ij]] = diff(photo(jalons[ij]), base); jal[jalons[ij]]["qd"] = dict(s.qd); ij += 1
    out = s.motif(q, ms)
    if q > A:
        b = max(0, int((math.log(q) - math.log(1e4)) * E.PAR_DECADE / math.log(10))); lq = math.log(q)
        for c, (Dm, Dp) in out.items(): maj(c, b, Dp, q, Dm, q - 1, lq ** E.PUISSANCE[c] / math.sqrt(q))
        maj("U", b, s.U, q, s.U, q, lq ** 1.5 / math.sqrt(q))
while ij < len(jalons):
    jal[jalons[ij]] = diff(photo(jalons[ij]), base); jal[jalons[ij]]["qd"] = dict(s.qd); ij += 1
fin = diff(photo(LIM), base)
open("essais/etat.txt", "w").write(etat + "\n")
subprocess.run(["./phrase_motifs", str(A), str(LIM), "essais/c.txt", "essais/etat.txt"], check=True)
subprocess.run(["./phrase_motifs", str(A), str(MIL), "essais/c1.txt", "essais/etat.txt"], check=True)
open("essais/etat2.txt", "w").write(E.etat_fin(E.lire("essais/c1.txt")[-1]) + "\n")
subprocess.run(["./phrase_motifs", str(MIL), str(LIM), "essais/c2.txt", "essais/etat2.txt"], check=True)
m = E.lire("essais/c.txt")[0]
nerr = 0
def proche(a, b, tol, quoi):
    global nerr
    if abs(a - b) > tol: nerr += 1; print("ÉCART", quoi, a, b)
assert sorted(m["jalons"]) == jalons, (sorted(m["jalons"]), jalons)
for x in jalons:
    a, b = m["jalons"][x], jal[x]
    for c in ("k", "nA", "nC", "qd"):
        for h in E.MOTIFS: proche(a[c][h], b[c][h], 0, (x, c, h))
    for h in E.MOTIFS: proche(a["haut"][h], b["haut"][h], 1e-9, (x, "haut", h))
    for c in ("meneU", "egalU"): proche(a[c], b[c], 0, (x, c))
    for c in ("posU", "negU"): proche(a[c], b[c], 1e-9, (x, c))
    proche(float(a["I3"]), b["I3"], 1e-6, (x, "I3")); proche(float(a["I4"]), b["I4"], 1e-6, (x, "I4"))
for h in E.MOTIFS:
    f = m["fin"][h]
    proche(f["k"], fin["k"][h], 0, ("fin k", h)); proche(f["qd"], s.qd[h], 0, ("fin qd", h)); proche(f["Dp"], s.Dp[h], 1e-5, ("fin Dp", h))
    proche(f["premier"], s.premier[h], 0, ("premier", h)); proche(f["haut"], fin["haut"][h], 1e-9, ("haut fin", h)); proche(f["pres"] / s.pres[h], 1, 1e-2, ("pres", h))
    proche(f["nA"], fin["nA"][h], 0, ("nA", h)); proche(f["nC"], fin["nC"][h], 0, ("nC", h))
f = m["course"]
proche(f["valeur"], s.U, 0, "U"); proche(f["meneur"], s.sU, 0, "sU"); proche(f["mene"], fin["meneU"], 0, "meneU"); proche(f["egal"], fin["egalU"], 0, "egalU")
proche(f["pos"], fin["posU"], 1e-9, "posU"); proche(f["neg"], fin["negU"], 1e-9, "negU")
proche(float(m["I3"]), fin["I3"], 1e-6, "I3 fin"); proche(float(m["I4"]), fin["I4"], 1e-6, "I4 fin")
ncase = 0
for c in cases:
    assert sorted(cases[c]) == sorted(m["cases"][c]), c
    for b, u in cases[c].items():
        v = m["cases"][c][b]; ncase += 1
        for k_ in ("n", "xmax", "xmin", "xfin", "xnmax", "xnmin"): proche(v[k_], u[k_], 0, (c, b, k_))
        for k_ in ("max", "min", "fin"): proche(v[k_], u[k_], 2e-4, (c, b, k_))
        for k_ in ("nmax", "nmin"): proche(v[k_], u[k_], 2e-5, (c, b, k_))
print(f"[10^4, {LIM}] : {len(jalons)} jalons, {ncase} cases, états de fin : {nerr} écart(s) entre le C et le calcul exact")
print("   comptes :", {h: s.k[h] for h in E.MOTIFS}, "; changements de signe :", {h: s.nA[h] for h in E.MOTIFS}, "; meneur de la course changé", s.meneU, "fois ; au plus près de zéro :", {h: f"{s.pres[h]:.1e}" for h in E.MOTIFS})
a, b = E.lire("essais/c1.txt")[0], E.lire("essais/c2.txt")[0]
for h in E.MOTIFS:
    for c in ("k", "nA", "nC"): proche(a["fin"][h][c] + b["fin"][h][c], m["fin"][h][c], 0, ("deux morceaux", c, h))
    proche(b["fin"][h]["Dp"], m["fin"][h]["Dp"], 1e-5, ("deux morceaux Dp", h)); proche(a["fin"][h]["haut"] + b["fin"][h]["haut"], m["fin"][h]["haut"], 1e-4, ("deux morceaux haut", h))     # le passage par zéro est interpolé : couper le déplace d'un rien
for k_ in ("mene", "egal"): proche(a["course"][k_] + b["course"][k_], m["course"][k_], 0, ("deux morceaux", k_))
for k_ in ("pos", "neg"): proche(a["course"][k_] + b["course"][k_], m["course"][k_], 1e-9, ("deux morceaux", k_))
for c in cases:
    for bb, v in m["cases"][c].items():
        us = [x["cases"][c][bb] for x in (a, b) if bb in x["cases"][c]]
        proche(max(u["max"] for u in us), v["max"], 2e-4, (c, bb, "max 2 morceaux")); proche(min(u["min"] for u in us), v["min"], 2e-4, (c, bb, "min")); proche(sum(u["n"] for u in us), v["n"], 0, (c, bb, "n"))
print(f"   en deux morceaux enchaînés ({A} -> {MIL} -> {LIM}) : mêmes résultats ; {nerr} écart(s) au total")
sys.exit(1 if nerr else 0)
