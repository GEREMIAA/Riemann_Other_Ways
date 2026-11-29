#!/usr/bin/env python3
"""Deux idées chiffrées à partir des mesures de Grover déjà faites, avant de lancer quoi que ce soit de plus sur la puce.
La première a tourné depuis : c'est la section 4 du README. La seconde est l'idée 2 de sa section « Idées pour la suite ».

Aucun calcul quantique ici, et pas besoin de Qiskit : seulement numpy et les résultats bruts du dossier resultats/.

  1. La transformée de Fourier quantique des jumeaux. Après un tour de Grover, le registre contient surtout les cinq jumeaux
     3, 5, 11, 17, 29. Si on lui applique la transformée de Fourier sur les nombres de 0 à 31 avant de mesurer, on doit trouver
     surtout les fréquences 0, 16 (« tous impairs ») et 5, 11, 21, 27 (les plus proches de 1/6, 1/3, 2/3, 5/6 : « tous 5 modulo 6 »).
     Le programme calcule cette prédiction pour une puce parfaite, l'estime pour la vraie puce (en supposant qu'elle garde la
     même part du signal qu'au premier tour de Grover), et la compare à un contrôle : cinq impairs tirés au hasard.
  2. Compter les jumeaux par le rythme de la balançoire. On ajuste p_k = f_k sin²((2k + 1)θ) + (1 − f_k) sin²θ aux mesures
     des tours 1 à 3, avec f_k = λ^(nombre de portes à deux qubits) ; le nombre de jumeaux serait 32 sin²θ. L'ajustement
     échoue (il donne 4 au lieu de 5, et colle mal) : le bruit ne fait pas que ramener vers le hasard.

  python idees.py            (écrit le tableau à l'écran ; --json fichier.json pour garder les nombres)
"""
import glob
import json
import math
import os
import sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
N = 32
JUMEAUX = [3, 5, 11, 17, 29]


def lire():
    """parts des jumeaux mesurées sur la vraie puce, tour par tour, avec leur incertitude ; portes à deux qubits"""
    f = sorted(glob.glob(os.path.join(ICI, "resultats", "grover_vraie_*.json")))
    assert len(f) == 1, f
    res = json.load(open(f[0], encoding="utf-8"))["res"]
    p, e = [], []
    for r in res:
        c = np.array([r["comptes"].get(str(k), 0) for k in range(N)], float)
        p.append(c[JUMEAUX].sum() / c.sum())
        e.append(math.sqrt(p[-1] * (1 - p[-1]) / c.sum()))
    portes = json.load(open(os.path.join(ICI, "resume.json"), encoding="utf-8"))["grover_jumeaux"]["portes_2q_par_circuit"]
    return np.array(p), np.array(e), np.array(portes, float), int(c.sum())


def un_tour(marques):
    """l'état après un tour de Grover (oracle, puis diffusion), pour une puce parfaite"""
    psi = np.ones(N) / math.sqrt(N)
    psi[marques] *= -1
    return 2 * psi.mean() - psi


def fourier(psi):
    """probabilité de mesurer chaque fréquence k après la transformée de Fourier sur Z/32"""
    return np.abs(np.fft.fft(psi) / math.sqrt(N)) ** 2


def idee_fourier(pv, tirs):
    psi = un_tour(JUMEAUX)
    parfait = fourier(psi)
    seuls = fourier(np.isin(np.arange(N), JUMEAUX) / math.sqrt(len(JUMEAUX)))
    rng = np.random.default_rng(7)
    controle = np.zeros(N)
    essais = 2000
    for _ in range(essais):
        controle += fourier(un_tour(rng.choice(np.arange(1, N, 2), len(JUMEAUX), replace=False)))
    controle /= essais
    hasard = len(JUMEAUX) / N
    theorie = math.sin(3 * math.asin(math.sqrt(hasard))) ** 2
    f = (pv[1] - hasard) / (theorie - hasard)        # part du signal gardée par la vraie puce au tour 1
    estime = f * parfait + (1 - f) / N
    sigma = math.sqrt((1 / N) * (1 - 1 / N) / tirs)
    print(f"1. La transformée de Fourier des jumeaux (après un tour : {100 * float(np.sum(psi[JUMEAUX] ** 2)):.1f} % sur les jumeaux ; "
          f"part du signal gardée par la vraie puce au tour 1 : {100 * f:.0f} %)")
    print("   k   fréquence k/32   les cinq jumeaux seuls   puce parfaite, après un tour   vraie puce (estimation)   contrôle (5 impairs au hasard)")
    for k in np.argsort(-parfait)[:8]:
        print(f"  {k:>2}       {k / N:.3f}             {100 * seuls[k]:5.1f} %                   {100 * parfait[k]:5.1f} %"
              f"                     {100 * estime[k]:5.1f} %                    {100 * controle[k]:5.1f} %")
    pics = [5, 11, 21, 27]
    print(f"   au hasard : {100 / N:.1f} % par fréquence, ± {100 * sigma:.2f} % sur {tirs} tirs ; les pics 5, 11, 21 et 27 sortiraient chacun de "
          f"{(estime[pics[0]] - 1 / N) / sigma:.1f} écarts-types")
    return dict(parfait=parfait.tolist(), ideal=seuls.tolist(), estime=estime.tolist(), controle=controle.tolist(), f=float(f), sigma=sigma)


TH = np.linspace(0.05, 1.5, 1451)[:, None, None]
LA = np.linspace(0.985, 1.0, 301)[None, :, None]


def ajuste(ks, p, e, portes):
    """moindres carrés sur une grille de (θ, λ)"""
    f = LA ** portes[ks][None, None, :]
    m = f * np.sin((2 * ks[None, None, :] + 1) * TH) ** 2 + (1 - f) * np.sin(TH) ** 2
    c = np.sum(((m - p) / e) ** 2, axis=2)
    i, j = np.unravel_index(np.argmin(c), c.shape)
    return float(c[i, j]), float(TH[i, 0, 0]), float(LA[0, j, 0])


def idee_balancoire(pv, ev, portes):
    out = {}
    print("2. Compter les jumeaux par le rythme de la balançoire (il y en a 5)")
    for nom, ks in (("tours 1 à 3 (sans regarder le tour 0)", np.array([1, 2, 3])), ("tours 0 à 3", np.array([0, 1, 2, 3]))):
        c, th, lam = ajuste(ks, pv[ks], ev[ks], portes)
        rng = np.random.default_rng(1)
        ms = [N * math.sin(ajuste(ks, pv[ks] + ev[ks] * rng.standard_normal(len(ks)), ev[ks], portes)[1]) ** 2 for _ in range(300)]
        out[nom] = dict(M=N * math.sin(th) ** 2, err=float(np.std(ms)), lam=lam, chi2=c)
        print(f"   {nom} : {N * math.sin(th) ** 2:.2f} ± {np.std(ms):.2f} jumeaux ; λ = {lam:.5f} par porte ; χ² = {c:.0f} pour {len(ks) - 2} degré(s) de liberté : l'ajustement échoue")
    print(f"   par simple tirage (tour 0, la puce tire au hasard) : {N * pv[0]:.2f} ± {N * ev[0]:.2f}")
    print(f"   au tour 3 : puce parfaite {100 * math.sin(7 * math.asin(math.sqrt(len(JUMEAUX) / N))) ** 2:.1f} %, hasard {100 * len(JUMEAUX) / N:.1f} %, "
          f"vraie puce {100 * pv[3]:.1f} ± {100 * ev[3]:.1f} % : au-dessus du hasard, donc hors de tout mélange des deux")
    return out


if __name__ == "__main__":
    pv, ev, portes, tirs = lire()
    out = dict(fourier=idee_fourier(pv, tirs))
    out.update(idee_balancoire(pv, ev, portes))
    if "--json" in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
