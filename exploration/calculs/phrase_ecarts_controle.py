#!/usr/bin/env python3
"""Contrôle de phrase_ecarts.c par un calcul indépendant : de 10 000 à LIM, tout est refait en Python avec l'intégrale exacte
(pas de quadrature), puis comparé ligne à ligne à la sortie du crible : comptes, extrêmes de chaque case et leur endroit,
changements de signe, changements de meneur, égalités, temps passé devant. Le crible est aussi relancé en deux morceaux enchaînés.

  cc -O2 -o phrase_ecarts phrase_ecarts.c -lm
  python phrase_ecarts_controle.py 2000000          (le binaire ./phrase_ecarts doit être dans le dossier courant ; une minute environ)
"""
import sys, math, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phrase_ecarts as E
LIM = int(float(sys.argv[1])) if len(sys.argv) > 1 else 2000000; A = 10 ** 4; MIL = int(sys.argv[2]) if len(sys.argv) > 2 else A + (LIM - A) // 3 // 2 * 2
os.makedirs("essais", exist_ok=True)
# --- le brut : tout depuis x = 2
s = E.Suivi(); cases = {c: {} for c in ("2", "4", "6", "R", "T")}; jal = {}
jalons = sorted(set([d * m for d in (10 ** e for e in range(1, 14)) for m in (1, 2, 5)] + [2 ** e for e in range(4, 63)] + [A + (LIM - A) // 2]))
jalons = [j for j in jalons if A < j <= LIM and j % 2 == 0]
ij = 0; base = None; I0 = E.Li2(A)
def photo(x):
    s.arret(x)
    return {"haut": dict(s.haut), "k": dict(s.k), "nA": dict(s.nA), "nB": dict(s.nB), "nC": dict(s.nC), "meneR": s.meneR, "egalR": s.egalR, "meneT": s.meneT, "egalT": s.egalT,
            "posR": s.posR, "negR": s.negR, "posT": s.posT, "negT": s.negT, "qd": dict(s.qd), "I": float(E.Li2(x) - I0)}
def diff(a, b):
    return {c: ({h: a[c][h] - b[c][h] for h in a[c]} if isinstance(a[c], dict) else a[c] - b[c]) for c in a}
def maj(c, b, vmax, xmax, vmin, xmin, w):
    u = cases[c].setdefault(b, {"n": 0, "max": -1e300, "min": 1e300, "nmax": -1e300, "nmin": 1e300})
    if vmax > u["max"]: u["max"], u["xmax"] = vmax, xmax
    if vmin < u["min"]: u["min"], u["xmin"] = vmin, xmin
    if vmax * w > u["nmax"]: u["nmax"], u["xnmax"] = vmax * w, xmax
    if vmin * w < u["nmin"]: u["nmin"], u["xnmin"] = vmin * w, xmin
    u["fin"], u["xfin"] = vmax if c in "246" else None, xmax; u["n"] += 1
etat = None; prem0 = None
for q, hs in E.evenements(LIM):
    if q > A and base is None:
        etat = s.etat(A); base = photo(A); prem0 = dict(s.premier); s.premier = {h: 0 for h in E.ECARTS}; s.pres = {h: 1e300 for h in E.ECARTS}
    while base is not None and ij < len(jalons) and q > jalons[ij]:
        jal[jalons[ij]] = diff(photo(jalons[ij]), base); jal[jalons[ij]]["qd"] = dict(s.qd); ij += 1
    out = s.paire(q, hs)
    if q > A:
        b = max(0, int((math.log(q) - math.log(1e4)) * E.PAR_DECADE / math.log(10))); w = math.log(q) / math.sqrt(q)
        for h, (Dm, Dp) in out.items():
            maj(str(h), b, Dp, q, Dm, q - 1, w); cases[str(h)][b]["fin"] = Dp
        for c, v in (("R", s.R), ("T", s.T)):
            maj(c, b, v, q, v, q, w); cases[c][b]["fin"] = v
while ij < len(jalons):
    jal[jalons[ij]] = diff(photo(jalons[ij]), base); jal[jalons[ij]]["qd"] = dict(s.qd); ij += 1
fin = diff(photo(LIM), base)
# --- le C
open("essais/etat.txt", "w").write(etat + "\n")
subprocess.run(["./phrase_ecarts", str(A), str(LIM), "essais/c.txt", "essais/etat.txt"], check=True)
if MIL:                                  # en deux morceaux, enchaînés par etat_fin
    subprocess.run(["./phrase_ecarts", str(A), str(MIL), "essais/c1.txt", "essais/etat.txt"], check=True)
    open("essais/etat2.txt", "w").write(E.etat_fin(E.lire("essais/c1.txt")[-1]) + "\n")
    subprocess.run(["./phrase_ecarts", str(MIL), str(LIM), "essais/c2.txt", "essais/etat2.txt"], check=True)
m = E.lire("essais/c.txt")[0]
nerr = 0
def proche(a, b, tol, quoi):
    global nerr
    if abs(a - b) > tol: nerr += 1; print("ÉCART", quoi, a, b)
assert sorted(m["jalons"]) == jalons, (sorted(m["jalons"]), jalons)
for x in jalons:
    a, b = m["jalons"][x], jal[x]
    for c in ("k", "nA", "nB", "nC", "qd"):
        for h in E.ECARTS: proche(a[c][h], b[c][h], 0, (x, c, h))
    for h in E.ECARTS: proche(a["haut"][h], b["haut"][h], 1e-9, (x, "haut", h))
    for c in ("meneR", "egalR", "meneT", "egalT"): proche(a[c], b[c], 0, (x, c))
    for c in ("posR", "negR", "posT", "negT"): proche(a[c], b[c], 1e-9, (x, c))
    proche(float(a["I"]), b["I"], 1e-7, (x, "I"))
for h in E.ECARTS:
    f = m["fin"][h]
    proche(f["k"], fin["k"][h], 0, ("fin k", h)); proche(f["qd"], s.qd[h], 0, ("fin qd", h)); proche(f["Dp"], s.Dp[h], 1e-6, ("fin Dp", h))
    proche(f["premier"], s.premier[h], 0, ("premier", h)); proche(f["haut"], fin["haut"][h], 1e-9, ("haut fin", h)); proche(f["pres"] / s.pres[h], 1, 1e-3, ("pres", h)); proche(f["nA"], fin["nA"][h], 0, ("nA", h)); proche(f["nB"], fin["nB"][h], 0, ("nB", h)); proche(f["nC"], fin["nC"][h], 0, ("nC", h))
for c in "RT":
    f = m["course"][c]
    proche(f["valeur"], getattr(s, c), 0, c); proche(f["meneur"], getattr(s, "s" + c), 0, "s" + c); proche(f["mene"], fin["mene" + c], 0, "mene" + c); proche(f["egal"], fin["egal" + c], 0, "egal" + c)
    proche(f["pos"], fin["pos" + c], 1e-9, "pos" + c); proche(f["neg"], fin["neg" + c], 1e-9, "neg" + c)
proche(float(m["I"]), fin["I"], 1e-7, "I fin")
ncase = 0
for c in cases:
    assert sorted(cases[c]) == sorted(m["cases"][c]), c
    for b, u in cases[c].items():
        v = m["cases"][c][b]; ncase += 1
        for k_ in ("n", "xmax", "xmin", "xfin", "xnmax", "xnmin"): proche(v[k_], u[k_], 0, (c, b, k_))
        for k_ in ("max", "min", "fin"): proche(v[k_], u[k_], 2e-4, (c, b, k_))
        for k_ in ("nmax", "nmin"): proche(v[k_], u[k_], 2e-6, (c, b, k_))
print(f"[10^4, {LIM}] : {len(jalons)} jalons, {ncase} cases, états de fin : {nerr} écart(s) entre le C et le calcul exact")
print("   temps au-dessus de zéro :", {h: round(s.haut[h], 6) for h in E.ECARTS}, "; au plus près de zéro :", {h: f"{s.pres[h]:.2e}" for h in E.ECARTS})
print("   premiers D positifs :", {h: s.premier[h] for h in E.ECARTS}, "; avant 10^4 :", prem0, "; changements de signe (A) :", {h: s.nA[h] for h in E.ECARTS}, "; meneur R/T changé", s.meneR, s.meneT, "fois")
if MIL:
    a, b = E.lire("essais/c1.txt")[0], E.lire("essais/c2.txt")[0]
    for h in E.ECARTS:
        for c in ("k", "nA", "nB", "nC"): proche(a["fin"][h][c] + b["fin"][h][c], m["fin"][h][c], 0, ("deux morceaux", c, h))
        proche(a["fin"][h]["haut"] + b["fin"][h]["haut"], m["fin"][h]["haut"], 1e-9, ("deux morceaux haut", h)); proche(min(a["fin"][h]["pres"], b["fin"][h]["pres"]), m["fin"][h]["pres"], 1e-12, ("pres", h))
        proche(b["fin"][h]["Dp"], m["fin"][h]["Dp"], 1e-6, ("deux morceaux Dp", h))
    for c in "RT":
        for k_ in ("mene", "egal"): proche(a["course"][c][k_] + b["course"][c][k_], m["course"][c][k_], 0, ("deux morceaux", c, k_))
        for k_ in ("pos", "neg"): proche(a["course"][c][k_] + b["course"][c][k_], m["course"][c][k_], 1e-9, ("deux morceaux", c, k_))
        proche(b["course"][c]["valeur"], m["course"][c]["valeur"], 0, c)
    for c in cases:
        for bb, v in m["cases"][c].items():
            us = [x["cases"][c][bb] for x in (a, b) if bb in x["cases"][c]]
            proche(max(u["max"] for u in us), v["max"], 2e-4, (c, bb, "max 2 morceaux")); proche(min(u["min"] for u in us), v["min"], 2e-4, (c, bb, "min"))
            proche(max(u["nmax"] for u in us), v["nmax"], 2e-6, (c, bb, "nmax")); proche(sum(u["n"] for u in us), v["n"], 0, (c, bb, "n"))
    print(f"   en deux morceaux enchaînés ({A} -> {MIL} -> {LIM}) : mêmes résultats ; {nerr} écart(s) au total")
sys.exit(1 if nerr else 0)
