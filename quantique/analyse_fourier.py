#!/usr/bin/env python3
"""Ce que disent, mis bout à bout, les passages de fourier_jumeaux.py sur la vraie puce.

Le programme lit tous les fichiers resultats/fourier_vraie_*.json (un par passage sur la puce), les additionne, et
répond à six questions :
  1. les passages se ressemblent-ils, ou la puce a-t-elle bougé de l'un à l'autre ?
  2. que valent les pics, tous tirs réunis, contre le hasard et contre les deux contrôles ?
  3. la dissymétrie entre des fréquences qui devraient avoir la même hauteur est-elle réelle ?
  4. quelle part du signal la puce a-t-elle gardée ?
  5. que dit la même mesure quand on la lit par écarts ?
  6. un modèle simple du bruit reproduit-il ce qu'on voit ?   (il faut scipy ; environ une minute)

  python analyse_fourier.py                  -> le rapport complet
  python analyse_fourier.py --sans-modeles   -> sans la question 6 (numpy seul, immédiat)
  python analyse_fourier.py --json f.json    -> écrit aussi les nombres dans un fichier

Les incertitudes. Pour une part mesurée sur n tirs, l'incertitude « des tirages » est la formule habituelle
racine(p (1 - p) / n). Quand les passages se dispersent plus que ce hasard-là (la puce a bougé), on l'élargit par le
facteur racine(chi2 / (passages - 1)), la recette habituelle : c'est l'incertitude « élargie », celle qu'on retient.

HONNÊTETÉ : rien ici ne touche à l'hypothèse de Riemann, ni aux nombres premiers jumeaux au-delà de 31. L'oracle connaît
les listes ; ce programme regarde seulement comment une puce bruitée exécute un calcul dont on connaît la réponse.
"""
import glob
import json
import math
import os
import sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import fourier_jumeaux as FJ                      # la même prédiction que le programme qui a tourné sur la puce

N, NQ = FJ.N, FJ.NQ
NOMS = [c[0] for c in FJ.CIRCUITS]
MARQUES = [list(c[1]) for c in FJ.CIRCUITS]
IDEAL = [FJ.prediction(m, f) for _, m, f in FJ.CIRCUITS]
PJ, PA = FJ.PICS_JUMEAUX, FJ.PICS_AUTRE
COURT = ["jumeaux", "autre habitude", "sans habitude", "Grover seul"]
HASARD = 1 / N
X = np.arange(N)
BITS = np.array([[(v >> j) & 1 for j in range(NQ)] for v in X], float)          # BITS[x, j] : le bit j de x
RET = np.array([FJ.retourne(i) for i in range(N)])                              # résultat lu y -> fréquence k


def dit(*a):
    print(*a, flush=True)


# ------ lecture des passages
def lire(dossier):
    passages, cumuls = [], []
    for f in sorted(glob.glob(os.path.join(dossier, "fourier_vraie_*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if "cumul" in d:
            cumuls.append((os.path.basename(f), d))
            continue
        if "res" not in d:
            continue
        assert [r["circuit"] for r in d["res"]] == NOMS, f
        C = np.array([[r["comptes"].get(str(k), 0) for k in range(N)] for r in d["res"]], float)
        for i, r in enumerate(d["res"]):
            assert C[i].sum() == r["tirs"], f
            if "prediction_parfaite" in r:                                      # la prédiction écrite ce jour-là est celle d'ici
                assert np.allclose(r["prediction_parfaite"], IDEAL[i], atol=1e-12), f
        passages.append({"fichier": os.path.basename(f), "job": d.get("job", ""), "machine": d.get("machine"),
                         "graine": d.get("graine", 1), "portes": d.get("portes_2q"), "usage": d.get("usage_s"),
                         "qubits": d.get("qubits_lus"), "apres_coup": bool(d.get("recupere_apres_coup")), "C": C})
    passages.sort(key=lambda p: p["job"])       # les identifiants des travaux IBM suivent l'ordre des envois (vu dans les journaux)
    for nom, d in cumuls:                       # un fichier de cumul doit être la somme exacte des passages qu'il cite
        somme = sum(p["C"] for p in passages if p["job"] in d["jobs"])
        cumul = np.array([[r["comptes"].get(str(k), 0) for k in range(N)] for r in d["cumul"]], float)
        assert len([p for p in passages if p["job"] in d["jobs"]]) == len(d["jobs"]) and np.array_equal(somme, cumul), nom
    return passages, [c[0] for c in cumuls]


# ------ statistiques
def chi2_homogene(M):
    """M : passages x cases. Le chi2 qui demande si toutes les lignes sortent de la même urne, et ses degrés de liberté."""
    att = M.sum(1, keepdims=True) * M.sum(0, keepdims=True) / M.sum()
    return float(((M - att) ** 2 / att).sum()), (M.shape[0] - 1) * (M.shape[1] - 1)


def proba(chi2, ddl):
    """probabilité qu'un hasard pur donne un chi2 au moins aussi grand"""
    try:
        from scipy import stats
        return float(stats.chi2.sf(chi2, ddl))
    except ImportError:                          # approximation de Wilson et Hilferty
        z = ((chi2 / ddl) ** (1 / 3) - (1 - 2 / (9 * ddl))) / math.sqrt(2 / (9 * ddl))
        return 0.5 * math.erfc(z / math.sqrt(2))


def mesure(passages, i, g):
    """La moyenne de g(k) sur tous les tirs du circuit i (g = 1 sur une fréquence : sa part ; g = +1 et -1 : une différence).
    Rend la valeur, l'incertitude des tirages, l'incertitude élargie, et le chi2 de dispersion entre passages."""
    g = np.asarray(g, float)
    C = np.array([p["C"][i] for p in passages])
    n, tot = C.sum(1), C.sum(0)
    m = float(tot @ g / tot.sum())
    var1 = float(tot @ (g - m) ** 2 / tot.sum())                 # la variance d'un seul tir
    if var1 == 0:
        return m, 0.0, 0.0, 0.0
    e = math.sqrt(var1 / tot.sum())
    chi2 = float((((C @ g) / n - m) ** 2 * n / var1).sum()) if len(n) > 1 else 0.0
    return m, e, e * math.sqrt(max(1.0, chi2 / max(1, len(n) - 1))), chi2


def ind(ks):
    g = np.zeros(N)
    g[list(ks)] = 1
    return g


def part(passages, i, ks):
    m, e, el, chi2 = mesure(passages, i, ind(ks))
    return {"part": m, "err_tirages": e, "err": el, "chi2": chi2, "ideal": float(IDEAL[i][list(ks)].sum()),
            "z_hasard": (m - len(ks) * HASARD) / el if el else None}


def compare(a, b):
    """deux parts mesurées dans deux circuits différents (indépendants) : différence, écarts-types, rapport"""
    d, e = a["part"] - b["part"], math.hypot(a["err"], b["err"])
    r = a["part"] / b["part"]
    return {"diff": d, "err": e, "z": d / e, "rapport": r, "err_rapport": r * math.hypot(a["err"] / a["part"], b["err"] / b["part"])}


# ------ les six questions
def question_1(passages, B):
    dit("\n1. LES PASSAGES SE RESSEMBLENT-ILS ?")
    dit("   passage  travail IBM            tirs   graine  portes à 2 qubits        k=0 (jumeaux)  Grover seul sur les jumeaux")
    for j, p in enumerate(passages):
        f0, f3 = p["C"][0] / p["C"][0].sum(), p["C"][3] / p["C"][3].sum()
        dit(f"   {j + 1:^7d}  {p['job']:<21s} {int(p['C'][0].sum()):6d}   {p['graine']:^6}  {str(p['portes'] or '(non noté)'):<22s}   {100 * f0[0]:6.2f} %        {100 * f3[MARQUES[3]].sum():6.2f} %"
            + ("   (retrouvé après coup)" if p["apres_coup"] else ""))
    B["passages"] = [{"fichier": p["fichier"], "job": p["job"], "tirs": int(p["C"][0].sum()), "graine": p["graine"], "portes": p["portes"],
                      "usage_s": p["usage"], "qubits_lus": p["qubits"], "apres_coup": p["apres_coup"],
                      "k0": [float(p["C"][i][0] / p["C"][i].sum()) for i in range(3)],
                      "grover": float(p["C"][3][MARQUES[3]].sum() / p["C"][3].sum()),
                      "pics_jumeaux": [float(p["C"][0][k] / p["C"][0].sum()) for k in PJ],
                      "err_pics_jumeaux": [math.sqrt(p["C"][0][k] * (1 - p["C"][0][k] / p["C"][0].sum())) / p["C"][0].sum() for k in PJ],
                      "pics_autre": [float(p["C"][1][k] / p["C"][1].sum()) for k in PA]} for p in passages]
    if len(passages) < 3:
        dit("   (moins de trois passages : pas de test)")
        return
    B["stabilite"] = []
    dit("   Le test : un chi2 qui demande si tous les passages sortent de la même urne (32 cases par circuit).")
    for i in range(4):
        M = np.array([p["C"][i] for p in passages])
        c, ddl = chi2_homogene(M)
        sans = [chi2_homogene(np.delete(M, j, axis=0)) for j in range(len(passages))]
        j = int(np.argmin([s[0] for s in sans]))                               # le passage qui pèse le plus dans le chi2
        seul, ddl1 = chi2_homogene(np.array([np.delete(M, j, axis=0).sum(0), M[j]]))
        B["stabilite"].append({"circuit": COURT[i], "chi2": c, "ddl": ddl, "p": proba(c, ddl), "ecarte": j + 1, "chi2_sans": sans[j][0],
                               "ddl_sans": sans[j][1], "p_sans": proba(*sans[j]), "chi2_seul": seul, "ddl_seul": ddl1, "p_seul": proba(seul, ddl1)})
        dit(f"   {COURT[i]:<15s}: chi2 = {c:6.1f} pour {ddl} degrés de liberté (p = {proba(c, ddl):.1e}) ; sans le passage {j + 1} : {sans[j][0]:6.1f} pour {sans[j][1]}"
            f" (p = {proba(*sans[j]):.2f}) ; le passage {j + 1} contre les autres : {seul:6.1f} pour {ddl1} (p = {proba(seul, ddl1):.1e})")
    e = sorted(set(s["ecarte"] for s in B["stabilite"]))
    if len(e) == 1:
        p = passages[e[0] - 1]
        autres = [q for q in passages if q is not p]
        ga = sum(q["C"][3][MARQUES[3]].sum() for q in autres) / sum(q["C"][3].sum() for q in autres)
        gp = p["C"][3][MARQUES[3]].sum() / p["C"][3].sum()
        B["passage_a_part"] = {"numero": e[0], "job": p["job"], "grover": float(gp), "grover_autres": float(ga),
                               "k0": float(p["C"][0][0] / p["C"][0].sum()), "k0_autres": float(sum(q["C"][0][0] for q in autres) / sum(q["C"][0].sum() for q in autres))}
        dit(f"   -> un seul passage sort du lot, le n° {e[0]} : sans lui, les autres se ressemblent comme des tirages de la même urne."
            f" Ce passage-là trouve {100 * gp:.1f} % de jumeaux avec Grover seul, les autres {100 * ga:.1f} % : la puce s'était dégradée.")
        dit("      On le garde quand même : aucun passage n'est écarté des cumuls, et les incertitudes sont élargies pour en tenir compte.")


def question_2(passages, B):
    dit("\n2. LES PICS, TOUS TIRS RÉUNIS")
    n = [int(sum(p["C"][i].sum() for p in passages)) for i in range(4)]
    B["tirs"] = n
    B["parts"] = [[float(v) for v in sum(p["C"][i] for p in passages) / n[i]] for i in range(4)]
    dit(f"   tirs par circuit : {n} ({len(passages)} passages)")
    R = B["frequences"] = []
    dit("   part mesurée ± incertitude élargie (incertitude des tirages) ; puce parfaite ; écarts-types au-dessus du hasard (3.125 % par fréquence)")
    for i in range(3):
        r = {"circuit": COURT[i], "k0": part(passages, i, [0]), "k16": part(passages, i, [16]), "pics_jumeaux": part(passages, i, PJ),
             "pics_autre": part(passages, i, PA), "un_par_un": {str(k): part(passages, i, [k]) for k in PJ + PA}}
        R.append(r)
        dit(f"   {COURT[i]} :")
        for nom, v in ([("k = 0", r["k0"]), ("k = 16", r["k16"]), ("k = 5, 11, 21, 27 ensemble", r["pics_jumeaux"]), ("k = 8, 24 ensemble", r["pics_autre"])]
                       + [(f"k = {k}", r["un_par_un"][str(k)]) for k in PJ + PA]):
            dit(f"      {nom:<27s} {100 * v['part']:6.2f} ± {100 * v['err']:.2f} % ({100 * v['err_tirages']:.2f})   parfaite {100 * v['ideal']:5.2f} %   {v['z_hasard']:+6.1f}")
    # les fréquences où rien n'est attendu, dans le circuit des jumeaux
    autres = [k for k in range(N) if k not in [0, 16] + PJ]
    f0 = np.array(B["parts"][0])
    kmax = autres[int(np.argmax(f0[autres]))]
    B["voisines"] = {"moyenne": float(f0[autres].mean()), "ideal": float(IDEAL[0][autres].mean()), "plus_haute": kmax, "part_plus_haute": part(passages, 0, [kmax]),
                     "au_dessus_de_k5": [int(k) for k in autres if f0[k] > f0[5]]}
    dit(f"   jumeaux, les 26 fréquences où rien n'est attendu : {100 * f0[autres].mean():.2f} % en moyenne (puce parfaite {100 * IDEAL[0][autres].mean():.2f} %) ;"
        f" la plus haute est k = {kmax} : {100 * f0[kmax]:.2f} % (puce parfaite {100 * IDEAL[0][kmax]:.2f} %)")
    # contre les contrôles, fréquence par fréquence
    C = B["contre_controles"] = {"jumeaux": {}, "autre": {}}
    dit("   Chaque pic contre la même fréquence dans les contrôles (différence en points, écarts-types, rapport) :")
    for k in PJ:
        a, b, c = (R[i]["un_par_un"][str(k)] for i in range(3))
        C["jumeaux"][str(k)] = {"sans": compare(a, c), "autre": compare(a, b)}
        s, o = C["jumeaux"][str(k)]["sans"], C["jumeaux"][str(k)]["autre"]
        dit(f"      k = {k:2d}, jumeaux {100 * a['part']:.2f} % : sans habitude {100 * c['part']:.2f} % ({100 * s['diff']:+.2f}, {s['z']:+.0f}, x {s['rapport']:.2f}) ;"
            f" autre habitude {100 * b['part']:.2f} % ({100 * o['diff']:+.2f}, {o['z']:+.0f}, x {o['rapport']:.2f})")
    for k in PA:
        a, b, c = (R[i]["un_par_un"][str(k)] for i in range(3))
        C["autre"][str(k)] = {"sans": compare(b, c), "jumeaux": compare(b, a)}
        s, o = C["autre"][str(k)]["sans"], C["autre"][str(k)]["jumeaux"]
        dit(f"      k = {k:2d}, autre habitude {100 * b['part']:.2f} % : sans habitude {100 * c['part']:.2f} % ({100 * s['diff']:+.2f}, {s['z']:+.0f}, x {s['rapport']:.2f}) ;"
            f" jumeaux {100 * a['part']:.2f} % ({100 * o['diff']:+.2f}, {o['z']:+.0f}, x {o['rapport']:.2f})")
    C["somme_jumeaux"] = {"sans": compare(R[0]["pics_jumeaux"], R[2]["pics_jumeaux"]), "autre": compare(R[0]["pics_jumeaux"], R[1]["pics_jumeaux"])}
    C["somme_autre"] = {"sans": compare(R[1]["pics_autre"], R[2]["pics_autre"]), "jumeaux": compare(R[1]["pics_autre"], R[0]["pics_autre"])}
    dit(f"      les quatre ensemble : {C['somme_jumeaux']['sans']['z']:+.0f} écarts-types contre le contrôle sans habitude, {C['somme_jumeaux']['autre']['z']:+.0f} contre l'autre habitude ;"
        f" k = 8 et 24 ensemble : {C['somme_autre']['jumeaux']['z']:+.0f} contre les jumeaux")
    # le tour de Grover seul
    g = part(passages, 3, MARQUES[3])
    f3 = np.array(B["parts"][3])
    ordre = [int(k) for k in np.argsort(-f3)]
    B["grover"] = dict(g, hasard=len(MARQUES[3]) / N, un_par_un={str(k): float(f3[k]) for k in MARQUES[3]}, premiers=ordre[:6], part_sixieme=float(f3[ordre[5]]))
    dit(f"   Grover seul : {100 * g['part']:.2f} ± {100 * g['err']:.2f} % sur les jumeaux (puce parfaite {100 * g['ideal']:.1f} %, hasard {100 * 5 / N:.1f} %) ;"
        f" les cinq premiers résultats sont {sorted(ordre[:5])}, le sixième est {ordre[5]} ({100 * f3[ordre[5]]:.2f} %)")


def sur_le_qubit(op, q):
    """l'opérateur op (2 x 2) appliqué au qubit q du registre de cinq qubits (le qubit 0 est le bit de poids faible)"""
    m = np.array([[1]], complex)
    for j in reversed(range(NQ)):
        m = np.kron(m, op if j == q else np.eye(2))
    return m


def verifie_miroir(essais=20, graine=7):
    """Le calcul derrière la phrase « un bruit qui ne fait qu'effacer garde la symétrie entre k et 32 - k ». Pour chaque
    circuit, des bruits tirés au hasard (sur chaque qubit : erreurs de bit, de phase, ou les deux, puis relaxation de 1 vers 0),
    appliqués avant une transformée parfaite. Rend le plus grand écart trouvé entre P(k) et P(32 - k), puis le même écart
    quand on ajoute une rotation de 20 degrés d'un seul qubit (une phase systématique, et non plus un effacement)."""
    rng = np.random.default_rng(graine)
    w = np.exp(2j * np.pi * np.outer(X, X) / N) / math.sqrt(N)
    x, y, z = (np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]))
    tourne = sur_le_qubit(np.diag([1, np.exp(1j * math.radians(20))]), 1)
    pire, pire_tourne = 0.0, 0.0
    for marques in MARQUES[:3]:
        for _ in range(essais):
            psi = un_tour(marques)
            rho = np.outer(psi, psi.conj())
            for q in range(NQ):
                px, py, pz = rng.uniform(0, 0.15, 3)
                g = rng.uniform(0, 0.3)
                rho = (1 - px - py - pz) * rho + sum(p * sur_le_qubit(m, q) @ rho @ sur_le_qubit(m, q).conj().T for p, m in ((px, x), (py, y), (pz, z)))
                k0, k1 = sur_le_qubit(np.diag([1, math.sqrt(1 - g)]), q), sur_le_qubit(np.array([[0, math.sqrt(g)], [0, 0]]), q)
                rho = k0 @ rho @ k0.conj().T + k1 @ rho @ k1.conj().T
            for r, quoi in ((rho, "efface"), (tourne @ rho @ tourne.conj().T, "tourne")):
                pk = np.real(np.einsum("kx,xy,ky->k", w, r, w.conj()))
                assert abs(pk.sum() - 1) < 1e-12
                e = max(abs(pk[k] - pk[N - k]) for k in range(1, N // 2))
                if quoi == "efface":
                    pire = max(pire, e)
                else:
                    pire_tourne = max(pire_tourne, e)
    return 3 * essais, pire, pire_tourne


def question_3(passages, B, dossier):
    dit("\n3. LA DISSYMÉTRIE")
    dit("   En théorie, deux symétries donnent la même hauteur à des fréquences différentes :")
    dit("     - k et k + 16, dès que tous les nombres marqués sont impairs (sauf k = 0 et 16) ;")
    dit("     - k et 32 - k (« miroir »), dès que l'état juste avant la transformée a des amplitudes réelles, ce qui est le cas")
    dit("       après un tour de Grover parfait. Un bruit qui ne fait qu'effacer (déphasage, mélange) garde cette symétrie-là.")
    D = B["dissymetrie"] = {"k+16": {}, "miroir": {}}
    nb, pire, pire_tourne = verifie_miroir()
    assert pire < 1e-12 < pire_tourne
    D["calcul"] = {"bruits": nb, "ecart_max": pire, "ecart_avec_rotation": pire_tourne}
    dit(f"   Vérifié par le calcul : {nb} bruits tirés au hasard (erreurs de bit et de phase, relaxation), appliqués avant une transformée")
    dit(f"   parfaite, laissent P(k) et P(32 - k) égaux à mieux que 1e-12 ; une rotation de 20 degrés d'un seul qubit les sépare de {100 * pire_tourne:.1f} points.")
    for nom, paires in (("k+16", [(0, 5, 21), (0, 11, 27), (1, 8, 24)]), ("miroir", [(0, 5, 27), (0, 11, 21), (1, 8, 24)])):
        dit(f"   paires « {nom} » :")
        for i, a, b in paires:
            g = np.zeros(N)
            g[b], g[a] = 1, -1
            d, e, el, chi2 = mesure(passages, i, g)
            pa, pb = part(passages, i, [a]), part(passages, i, [b])
            par_passage = [float(p["C"][i][b] / p["C"][i][a]) for p in passages]
            D[nom][f"{a}-{b}"] = {"circuit": COURT[i], "bas": pa["part"], "haut": pb["part"], "diff": d, "err": el, "z": d / el, "rapport": pb["part"] / pa["part"],
                                  "rapport_par_passage": par_passage}
            dit(f"      {COURT[i]:<15s} k = {b:2d} : {100 * pb['part']:.2f} %   k = {a:2d} : {100 * pa['part']:.2f} %   différence {100 * d:+.2f} ± {100 * el:.2f} points"
                f" ({d / el:+.0f} écarts-types) ; rapport {pb['part'] / pa['part']:.2f} (de {min(par_passage):.2f} à {max(par_passage):.2f} selon le passage)")
    # toutes les fréquences : la moitié haute contre la moitié basse
    D["moities"] = []
    for i in range(3):
        g = np.zeros(N)
        g[17:], g[1:16] = 1, -1
        d, e, el, chi2 = mesure(passages, i, g)
        f = np.array(B["parts"][i])
        D["moities"].append({"circuit": COURT[i], "haut": float(f[17:].sum()), "bas": float(f[1:16].sum()), "z": d / el,
                             "paires_vers_le_haut": int(sum(f[k + 16] > f[k] for k in range(1, 16)))})
        dit(f"   {COURT[i]:<15s}: k = 17 à 31 : {100 * f[17:].sum():.2f} %   k = 1 à 15 : {100 * f[1:16].sum():.2f} %  ({d / el:+.0f} écarts-types) ;"
            f" k + 16 dépasse k dans {D['moities'][-1]['paires_vers_le_haut']} paires sur 15")
    # le bruit imité du simulateur : garde-t-il la symétrie ?
    simu = [f for f in sorted(glob.glob(os.path.join(dossier, "fourier_simu_*.json"))) if json.load(open(f, encoding="utf-8")).get("graine", 1) == B["graine"]]
    if simu:
        s = json.load(open(simu[-1], encoding="utf-8"))["bruit"]
        c = [{k: r["comptes"].get(str(k), 0) for k in PJ + PA} for r in s]
        D["bruit_imite"] = {"tirs": s[0]["tirs"], "jumeaux": {str(k): c[0][k] for k in PJ}, "autre": {str(k): c[1][k] for k in PA}}
        dit(f"   bruit imité (simulateur, {s[0]['tirs']} tirs) : jumeaux k = 5, 11, 21, 27 : {[c[0][k] for k in PJ]} tirs ; autre habitude k = 8, 24 : {[c[1][k] for k in PA]} tirs"
            " -> pas de dissymétrie visible")


def question_4(passages, B):
    dit("\n4. LA PART DU SIGNAL GARDÉE   (mesuré - hasard) / (parfait - hasard)")
    R, S = B["frequences"], {}
    garde = lambda v, m: (v["part"] - m * HASARD) / (v["ideal"] - m * HASARD)
    S["pics_jumeaux"] = garde(R[0]["pics_jumeaux"], 4)
    S["pics_autre"] = garde(R[1]["pics_autre"], 2)
    S["k0"] = [garde(r["k0"], 1) for r in R]
    S["k16"] = [garde(r["k16"], 1) for r in R]
    S["un_par_un"] = {str(k): garde(R[0]["un_par_un"][str(k)], 1) for k in PJ} | {str(k): garde(R[1]["un_par_un"][str(k)], 1) for k in PA}
    S["grover"] = (B["grover"]["part"] - 5 / N) / (B["grover"]["ideal"] - 5 / N)
    B["signal"] = S
    dit(f"   les quatre pics des jumeaux : {100 * S['pics_jumeaux']:.0f} %   les deux pics du contrôle : {100 * S['pics_autre']:.0f} %   Grover seul : {100 * S['grover']:.0f} %")
    dit("   k = 0 : " + ", ".join(f"{100 * v:.0f} %" for v in S["k0"]) + "   k = 16 : " + ", ".join(f"{100 * v:.0f} %" for v in S["k16"]) + "   (jumeaux, autre habitude, sans habitude)")
    dit("   pic par pic : " + ", ".join(f"k = {k} : {100 * v:.0f} %" for k, v in S["un_par_un"].items()))


def paires_a_l_ecart(marques, d):
    return sum(1 for x in marques if (x + d) % N in marques)


def question_5(passages, B):
    dit("\n5. LA MÊME MESURE, LUE PAR ÉCARTS")
    dit("   Pour chaque écart d, on calcule c(d) : la moyenne, sur tous les tirs, de cos(2 pi d k / 32).")
    dit("   Pour une puce parfaite, c(d) = 0.375 + 0.125 x (nombre de paires de nombres marqués séparés de d, modulo 32) :")
    dit("   la transformée de Fourier des fréquences compte les paires. La moyenne des sinus, s(d), vaut zéro en théorie.")
    E = B["ecarts"] = []
    for i in range(3):
        lignes = []
        for d in range(1, N // 2 + 1):
            c, e, el, _ = mesure(passages, i, np.cos(2 * np.pi * d * X / N))
            s, es, esl, _ = mesure(passages, i, np.sin(2 * np.pi * d * X / N))
            ideal = float(IDEAL[i] @ np.cos(2 * np.pi * d * X / N))
            np_ = paires_a_l_ecart(MARQUES[i], d)
            assert abs(ideal - (0.375 + 0.125 * np_)) < 1e-9 and abs(float(IDEAL[i] @ np.sin(2 * np.pi * d * X / N))) < 1e-9
            lignes.append({"d": d, "paires": np_, "ideal": ideal, "c": c, "err": el, "s": s, "err_s": esl})
        E.append({"circuit": COURT[i], "marques": MARQUES[i], "ecarts": lignes})
        dit(f"   {COURT[i]} {MARQUES[i]} :")
        dit("      écart d      " + "".join(f"{l['d']:7d}" for l in lignes))
        dit("      paires       " + "".join(f"{l['paires']:7d}" for l in lignes))
        dit("      c parfait    " + "".join(f"{l['ideal']:7.3f}" for l in lignes))
        dit("      c mesuré     " + "".join(f"{l['c']:7.3f}" for l in lignes) + f"    (± {max(l['err'] for l in lignes):.3f} au plus)")
        dit("      s mesuré     " + "".join(f"{l['s']:7.3f}" for l in lignes) + f"    (± {max(l['err_s'] for l in lignes):.3f} au plus)")
    j = E[0]["ecarts"]
    pairs = sorted([l for l in j if l["d"] % 2 == 0], key=lambda l: -l["c"])
    B["ecarts_classement"] = [(l["d"], l["paires"], l["c"]) for l in pairs]
    dit("   jumeaux, écarts pairs du plus fort au plus faible : " + ", ".join(f"{l['d']} ({l['paires']} paire{'s' if l['paires'] > 1 else ''} : {l['c']:.3f})" for l in pairs))


# ------ 6. des modèles simples du bruit
def un_tour(marques, chi=None):
    """l'état après un tour de Grover ; chi(x) : une erreur de phase commise au moment de l'oracle"""
    psi = np.ones(N, complex) / math.sqrt(N)
    psi[marques] *= -1
    if chi is not None:
        psi = psi * np.exp(1j * chi)
    return 2 * psi.mean() - psi


PAIRES_PORTES = [(j, m) for j in range(NQ) for m in range(j)]                    # les dix portes à phase contrôlée de la transformée
PAIRES_BITS = [(m, q) for m in range(NQ) for q in range(m + 1, NQ)]
QUAD = np.array([BITS[:, m] * BITS[:, q] for m, q in PAIRES_BITS]).T             # QUAD[x, paire] : produit de deux bits de x
DIFF = BITS[:, None, :] != BITS[None, :, :]                                      # DIFF[x, x', j] : x et x' diffèrent-ils au bit j ?


THETA = np.zeros((NQ, NQ))                                                       # THETA[j, m] : la phase que le bit m de x donne au qubit j
for _j in range(NQ):
    THETA[_j, _j] = math.pi
    for _m in range(_j):
        THETA[_j, _m] = math.pi / 2 ** (_j - _m)
HADAMARD = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
BIT0 = BITS[:, 0].astype(int)


def rotation(v):
    """la rotation d'un qubit, d'angle |v| (en radians) autour de l'axe v"""
    t = float(np.linalg.norm(v))
    if t < 1e-12:
        return np.eye(2, dtype=complex)
    return math.cos(t / 2) * np.eye(2) - 1j * math.sin(t / 2) * sum(c * p for c, p in zip(np.asarray(v) / t, PAULI))


def spectre(psi, f, phi, eps, incline=None):
    """Probabilité de lire chaque fréquence k, pour un état psi juste avant la transformée de Fourier, avec quatre défauts :
    f[j] : part de cohérence gardée par le qubit j (déphasage) ; phi[j] : phase en trop sur le bit j de x ;
    eps : phase en trop de chacune des dix portes à phase contrôlée (dans l'ordre de PAIRES_PORTES) ;
    incline : une rotation en trop du qubit 0 juste avant sa dernière porte (c'est le dernier que la transformée traite)."""
    th = THETA.copy()
    for (j, m), e in zip(PAIRES_PORTES, eps):
        th[j, m] += e
    phase = BITS[:, 1:] @ th[1:, :] @ BITS.T + (BITS @ phi)[None, :]             # phase[y, x] : lire y sur les qubits 1 à 4, en partant de x
    g = HADAMARD if incline is None else HADAMARD @ rotation(incline)            # la dernière porte, sur le qubit 0
    a = g[np.ix_(BIT0, BIT0)] * np.exp(1j * phase) / 4 * psi[None, :]
    d = np.prod(np.where(DIFF, np.asarray(f)[None, None, :], 1.0), axis=2)
    py = np.real(np.einsum("yx,xz,yz->y", a, d, a.conj()))
    pk = np.zeros(N)
    pk[RET] = py
    return pk


def lecture(pk, e01, e10):
    """erreurs de lecture indépendantes sur chaque qubit : e01 = lire 1 à la place de 0, e10 = lire 0 à la place de 1"""
    py = pk[RET].reshape([2] * NQ)                                               # le premier axe est le qubit 4
    for q in range(NQ):
        a = np.array([[1 - e01[q], e10[q]], [e01[q], 1 - e10[q]]])
        py = np.moveaxis(np.tensordot(a, py, axes=([1], [NQ - 1 - q])), 0, NQ - 1 - q)
    out = np.zeros(N)
    out[RET] = py.reshape(N)
    return out


FAMILLES = [                                     # nom, ce que le modèle suppose, blocs de paramètres
    ("fondu", "la puce parfaite, fondue dans du hasard pur", []),
    ("déphasage", "en plus, chaque qubit perd une part de sa phase avant la transformée", ["dephasage"]),
    ("phases", "en plus, une phase en trop sur chaque qubit avant la transformée", ["dephasage", "phases"]),
    ("portes", "en plus, une phase en trop dans chacune des dix portes à deux qubits de la transformée", ["dephasage", "phases", "portes"]),
    ("oracle", "déphasage, et des phases en trop à un et deux qubits au moment de l'oracle", ["dephasage", "oracle"]),
    ("inclinaison", "déphasage, et le dernier qubit tourné de quelques degrés juste avant sa mesure", ["dephasage", "inclinaison"]),
    ("lecture", "le fondu, puis des erreurs de lecture sur chaque qubit (deux taux par qubit)", ["lecture"]),
]
TAILLE = {"dephasage": 5, "phases": 5, "portes": 10, "oracle": 15, "inclinaison": 3, "lecture": 10}
sig = lambda v: 1 / (1 + np.exp(-v))


def decoupe(v, blocs, ncirc):
    par, o = {}, 0
    for b in blocs:
        par[b] = v[o:o + TAILLE[b]]
        o += TAILLE[b]
    par["lam"] = sig(v[o:o + ncirc])
    return par


def modele(i, par, lam):
    chi = BITS @ par["oracle"][:5] + QUAD @ par["oracle"][5:] if "oracle" in par else None
    f = sig(par["dephasage"]) if "dephasage" in par else np.ones(NQ)
    pk = spectre(un_tour(MARQUES[i], chi), f, par.get("phases", np.zeros(NQ)), par.get("portes", np.zeros(10)), par.get("inclinaison"))
    pk = lam * pk + (1 - lam) / N
    if "lecture" in par:
        pk = lecture(pk, 0.5 * sig(par["lecture"][:5]), 0.5 * sig(par["lecture"][5:]))
    return pk


def deviance(f, p, n):
    """l'écart d'un modèle aux mesures (rapport de vraisemblance) : de l'ordre du nombre de degrés de liberté si le modèle est juste"""
    return 2 * n * float(np.sum(f * np.log(f / np.maximum(p, 1e-12))))


def ajuste(F, n, blocs, circuits, essais, graine):
    from scipy import optimize
    rng = np.random.default_rng(graine)
    npar = sum(TAILLE[b] for b in blocs) + len(circuits)

    def cout(v):
        par = decoupe(v, blocs, len(circuits))
        return sum(deviance(F[c], modele(c, par, par["lam"][j]), n[c]) for j, c in enumerate(circuits))
    meilleur = None
    for _ in range(essais):
        v0 = np.concatenate([rng.normal(1.5, 0.5, 5) if b == "dephasage" else rng.normal(-2.0, 1.0, 10) if b == "lecture" else rng.normal(0, 0.2, TAILLE[b])
                             for b in blocs] + [np.full(len(circuits), 0.8)])
        r = optimize.minimize(cout, v0, method="L-BFGS-B", options={"maxiter": 500})
        if meilleur is None or r.fun < meilleur.fun:
            meilleur = r
    return meilleur.fun, npar, decoupe(meilleur.x, blocs, len(circuits))


def question_6(passages, B, essais=8):
    dit("\n6. UN MODÈLE SIMPLE DU BRUIT REPRODUIT-IL CE QU'ON VOIT ?")
    try:
        import scipy  # noqa: F401
    except ImportError:
        dit("   (scipy n'est pas installé : question sautée)")
        return
    n = B["tirs"]
    F = [np.array(B["parts"][i]) for i in range(3)]
    for i in range(3):                           # sans défaut, le modèle redonne la prédiction du programme
        assert np.allclose(modele(i, {}, 1.0), IDEAL[i], atol=1e-12)
    dit("   Chaque modèle est ajusté aux trois circuits à la fois (93 nombres mesurés). L'écart aux mesures est la déviance,")
    dit("   divisée par ses degrés de liberté : autour de 1 si le modèle est juste. On donne aussi ce que le modèle prédit pour les pics.")
    dit(f"   mesuré :{'':<52s} k = 8 : {100 * F[1][8]:.2f}   k = 24 : {100 * F[1][24]:.2f}   |   k = 5, 11, 21, 27 : " + ", ".join(f"{100 * F[0][k]:.2f}" for k in PJ))
    M = B["modeles"] = []
    for g, (nom, quoi, blocs) in enumerate(FAMILLES):
        d, npar, par = ajuste(F, n, blocs, [0, 1, 2], 1 if not blocs else essais, 100 + g)
        m = [modele(i, par, par["lam"][i]) for i in range(3)]
        r = {"nom": nom, "suppose": quoi, "parametres": npar, "deviance": d, "ddl": 93 - npar, "par_ddl": d / (93 - npar), "lam": [float(v) for v in par["lam"]],
             "k8": float(m[1][8]), "k24": float(m[1][24]), "pics_jumeaux": [float(m[0][k]) for k in PJ]}
        if "dephasage" in par:
            r["coherence_gardee"] = [float(v) for v in sig(par["dephasage"])]
        if "lecture" in par:
            r["lire_1_pour_0"], r["lire_0_pour_1"] = [float(v) for v in 0.5 * sig(par["lecture"][:5])], [float(v) for v in 0.5 * sig(par["lecture"][5:])]
        if "inclinaison" in par:
            r["angle_deg"], r["axe"] = float(np.degrees(np.linalg.norm(par["inclinaison"]))), [float(v) for v in par["inclinaison"] / np.linalg.norm(par["inclinaison"])]
            r["composantes_deg"] = [float(v) for v in np.degrees(par["inclinaison"])]
        M.append(r)
        dit(f"   {nom:<11s} ({npar:2d} paramètres) déviance {d:7.0f} pour {93 - npar} : {d / (93 - npar):5.0f} fois trop   k = 8 : {100 * r['k8']:.2f}   k = 24 : {100 * r['k24']:.2f}   |   "
            + ", ".join(f"{100 * v:.2f}" for v in r["pics_jumeaux"]))
        if "inclinaison" in par:
            dit(f"               la rotation qu'il lui faut, en degrés autour des axes x, y, z : " + ", ".join(f"{v:+.1f}" for v in r["composantes_deg"])
                + "   (seule la composante y compte au premier ordre ; les deux autres sont mal déterminées)")
        if "lecture" in par:
            dit("               taux de lecture qu'il lui faut, qubits 0 à 4 : lire 1 à la place de 0 : " + ", ".join(f"{100 * v:.1f} %" for v in r["lire_1_pour_0"])
                + " ; lire 0 à la place de 1 : " + ", ".join(f"{100 * v:.1f} %" for v in r["lire_0_pour_1"]))
    # l'épreuve : un modèle ajusté sur les deux contrôles seulement doit prédire les jumeaux, qu'il n'a pas vus
    B["epreuve"] = []
    dit("   L'épreuve : ajusté sur les deux contrôles seulement, le modèle prédit-il les jumeaux, qu'il n'a pas vus ?")
    for g in (4, 5):
        nom, quoi, blocs = FAMILLES[g]
        d, npar, par = ajuste(F, n, blocs, [1, 2], essais, 200 + g)
        m = modele(0, par, float(par["lam"].mean()))
        B["epreuve"].append({"nom": nom, "deviance_controles": d, "ddl_controles": 62 - npar, "pics_jumeaux": [float(m[k]) for k in PJ], "deviance_jumeaux": deviance(F[0], m, n[0])})
        dit(f"      « {nom} » (déviance {d:.0f} pour {62 - npar} sur les contrôles) prédit k = 5, 11, 21, 27 : " + ", ".join(f"{100 * m[k]:.2f}" for k in PJ)
            + f" %   (déviance {B['epreuve'][-1]['deviance_jumeaux']:.0f} pour 31 sur les jumeaux) : non.")
    dit("   -> aucun de ces modèles ne reproduit les mesures. Une rotation en trop d'une dizaine de degrés, ou des phases de quelques dizaines")
    dit("      de degrés, fabriquent bien une dissymétrie dans ce sens et de cet ordre de grandeur ; mais celle qu'on mesure reste inexpliquée.")


def main():
    dossier = sys.argv[sys.argv.index("--dossier") + 1] if "--dossier" in sys.argv else os.path.join(ICI, "resultats")
    passages, cumuls = lire(dossier)
    if not passages:
        raise SystemExit("aucun fichier resultats/fourier_vraie_*.json")
    groupes = {}
    for p in passages:
        groupes.setdefault((p["machine"], p["graine"]), []).append(p)
    dit(f"{len(passages)} passages lus dans {os.path.relpath(dossier, ICI)}/ ; fichiers de cumul vérifiés : {', '.join(cumuls) if cumuls else 'aucun'}")
    B = {"compilations": []}
    if len(groupes) > 1:
        dit("\nPLUSIEURS COMPILATIONS   (une graine = une façon de poser le circuit sur la puce ; le rapport vaut 1 en théorie)")
        dit("   machine      graine  passages    tirs   jumeaux : k=5   k=11   k=21   k=27 (%)   rapport 27/5    autre habitude : k=8   k=24 (%)   rapport 24/8    qubits lus, bits 0 à 4 (jumeaux)")
    for (machine, graine), g in sorted(groupes.items(), key=lambda kv: -sum(p["C"][0].sum() for p in kv[1])):
        f0, f1 = sum(p["C"][0] for p in g), sum(p["C"][1] for p in g)
        r27, r24 = f0[27] / f0[5], f1[24] / f1[8]
        e27, e24 = r27 * math.sqrt(1 / f0[27] + 1 / f0[5]), r24 * math.sqrt(1 / f1[24] + 1 / f1[8])
        lus = g[0]["qubits"][0] if g[0]["qubits"] else None
        B["compilations"].append({"machine": machine, "graine": graine, "passages": len(g), "tirs": int(f0.sum()), "qubits_lus": g[0]["qubits"],
                                  "pics_jumeaux": [float(f0[k] / f0.sum()) for k in PJ], "pics_autre": [float(f1[k] / f1.sum()) for k in PA],
                                  "rapport_27_5": [float(r27), float(e27)], "rapport_24_8": [float(r24), float(e24)]})
        if len(groupes) > 1:
            dit(f"   {str(machine):<12s} {graine:^6}  {len(g):^8d} {int(f0.sum()):7d}           " + "  ".join(f"{100 * f0[k] / f0.sum():5.2f}" for k in PJ)
                + f"       {r27:4.2f} ± {e27:.2f}                     " + "  ".join(f"{100 * f1[k] / f1.sum():5.2f}" for k in PA) + f"        {r24:4.2f} ± {e24:.2f}     {lus if lus else '(non notés)'}")
    if len(groupes) > 1:
        B["entre_compilations"] = []
        dit("   Deux compilations donnent-elles les mêmes fréquences ? Un chi2 par circuit (31 degrés de liberté : autour de 31 si oui) :")
        cles = sorted(groupes, key=lambda c: str(c))
        for i, a in enumerate(cles):
            for b in cles[i + 1:]:
                c2 = [chi2_homogene(np.array([sum(p["C"][j] for p in groupes[a]), sum(p["C"][j] for p in groupes[b])]))[0] for j in range(4)]
                B["entre_compilations"].append({"a": a[1], "b": b[1], "chi2": c2, "p": [proba(c, 31) for c in c2]})
                dit(f"      graine {a[1]} contre graine {b[1]} : " + ", ".join(f"{COURT[j]} {c2[j]:.0f}" for j in range(4)))
    principal = max(groupes.values(), key=lambda g: sum(p["C"][0].sum() for p in g))
    if len(groupes) > 1:
        dit(f"\nLa suite porte sur la compilation qui a le plus de tirs : {principal[0]['machine']}, graine {principal[0]['graine']}.")
    B["machine"], B["graine"] = principal[0]["machine"], principal[0]["graine"]
    question_1(principal, B)
    question_2(principal, B)
    question_3(principal, B, dossier)
    question_4(principal, B)
    question_5(principal, B)
    if "--sans-modeles" not in sys.argv:
        question_6(principal, B)
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
