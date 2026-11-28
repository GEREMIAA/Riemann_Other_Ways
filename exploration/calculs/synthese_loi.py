# synthese_loi.py : la synthèse de l'analyse « loi » de musique_plus_loin.py (tous les caractères primitifs, module par module).
# Pour les paires : le rapport mesuré/prédit pour chaque conducteur, puis par famille (premiers, produits de deux premiers,
# 105), puis tous ensemble ; pour les triplets, de même ; et les témoins (prédiction nulle) : conducteurs pairs ou à
# facteur carré, caractères impairs pour les paires. Les erreurs des combinaisons sont refaites glissement par glissement.
# Usage : python3 synthese_loi.py loi_1e+11.json        (écrit synthese_loi_1e+11.json)
import sys, json, math
import numpy as np
from caracteres import facteurs, mobius

d = json.load(open(sys.argv[1])); M = d["modules"]; res = dict(N=d["N"], conducteurs=[], familles={}, temoins={})
def combine(qs, fam):
    num = sum(M[q][fam]["num"] for q in qs); den = sum(M[q][fam]["den"] for q in qs)
    ng = np.sum([M[q][fam]["num_glissements"] for q in qs], axis=0)
    en = 1 / math.sqrt(den); eg = float(ng.std() / den)
    return dict(kappa=num / den, err=max(en, eg), err_naif=en, err_glissements=eg, conducteurs=len(qs), plus_grand_glissement=float(np.abs(ng).max() / den))
libres = [q for q in M if "kappa" in M[q]["paires"]]
for q in sorted(libres, key=int):
    m = M[q]; f = facteurs(int(q))
    res["conducteurs"].append(dict(q=int(q), mu=m["mu"], g=m["g"], premiers=len(f), amplitude=2 / m["g"], caracteres_pairs=m["pairs"],
                                   paires=[m["paires"]["kappa"], m["paires"]["err"]], triplets=[m["triplets"]["kappa"], m["triplets"]["err"]]))
fam = dict(premiers=[q for q in libres if len(facteurs(int(q))) == 1], deux_premiers=[q for q in libres if len(facteurs(int(q))) == 2],
           trois_premiers=[q for q in libres if len(facteurs(int(q))) == 3], tous=libres)
for nom, qs in fam.items():
    res["familles"][nom] = dict(paires=combine(qs, "paires"), triplets=combine(qs, "triplets"), liste=[int(q) for q in qs])
    p, t = res["familles"][nom]["paires"], res["familles"][nom]["triplets"]
    print(f"{nom:>14} ({len(qs):>2} conducteurs) : paires {p['kappa']:.3f} ± {p['err']:.3f} ({p['kappa'] / p['err']:.1f} σ ; naïve {p['err_naif']:.3f}) ; triplets {t['kappa']:.3f} ± {t['err']:.3f} ({t['kappa'] / t['err']:.1f} σ)")
# le conducteur 3 n'a que le caractère impair χ₃ : nul pour les paires, non nul pour les triplets
res["chi3_triplets"] = [M["3"]["triplets"]["kappa"], M["3"]["triplets"]["err"]]
# répartition des écarts à 1, en unités d'erreur
z = np.array([(c["paires"][0] - 1) / c["paires"][1] for c in res["conducteurs"]]); zt = np.array([(c["triplets"][0] - 1) / c["triplets"][1] for c in res["conducteurs"]])
res["ecarts_a_un"] = dict(paires=dict(moyenne=float(z.mean()), ecart_type=float(z.std()), chi2=float(np.sum(z ** 2)), n=len(z), max=float(np.abs(z).max())),
                          triplets=dict(moyenne=float(zt.mean()), ecart_type=float(zt.std()), chi2=float(np.sum(zt ** 2)), n=len(zt), max=float(np.abs(zt).max())))
print(f"écarts à 1 des {len(z)} conducteurs, en unités d'erreur : paires χ² = {np.sum(z ** 2):.1f}, le plus grand {np.abs(z).max():.2f} ; triplets χ² = {np.sum(zt ** 2):.1f}, le plus grand {np.abs(zt).max():.2f}")
# les témoins
def temoins(qs, fam):
    c2 = sum(M[q][fam].get("chi2_nuls", 0.0) for q in qs); n = sum(M[q][fam].get("n_nuls", 0) for q in qs)
    att = sum(M[q][fam]["chi2_nuls_glissements"][0] for q in qs if "chi2_nuls" in M[q][fam])
    zs = np.concatenate([M[q][fam]["z_nuls"] for q in qs]) if qs else np.zeros(0)
    return dict(chi2=c2, n=n, attendu_glissements=att, rapport=c2 / att if att else None, au_dela_de_3=int(np.sum(np.abs(zs) > 3)), au_dela_de_4=int(np.sum(np.abs(zs) > 4)), max=float(np.abs(zs).max()) if len(zs) else 0.0,
                histogramme=np.histogram(zs, bins=np.linspace(-5, 5, 41))[0].tolist())
sans = [q for q in M if "kappa" not in M[q]["paires"] and q != "3"]
res["temoins"]["conducteurs_non_libres"] = dict(paires=temoins(sans, "paires"), triplets=temoins(sans, "triplets"), liste=sorted(int(q) for q in sans))
res["temoins"]["caracteres_impairs_et_h_non_premier"] = dict(paires=temoins(libres + ["3"], "paires"))
res["temoins"]["triplets_prediction_nulle"] = dict(triplets=temoins(libres + ["3"], "triplets"))
res["temoins"]["tout"] = dict(paires=temoins(list(M), "paires"), triplets=temoins(list(M), "triplets"))
for nom, t in res["temoins"].items():
    for famille, v in t.items():
        if isinstance(v, dict): print(f"témoins, {nom}, {famille} : χ² = {v['chi2']:.0f} pour {v['n']} (glissements : {v['attendu_glissements']:.0f}, rapport {v['rapport']:.3f}) ; |z| > 3 : {v['au_dela_de_3']}, > 4 : {v['au_dela_de_4']}, max {v['max']:.2f}")
# résidus des coefficients prédits, après soustraction de la prédiction
zr = np.concatenate([M[q]["paires"]["z_predits"] for q in libres]); res["residus_predits"] = dict(n=len(zr), chi2=float(np.sum(zr ** 2)), histogramme=np.histogram(zr, bins=np.linspace(-5, 5, 41))[0].tolist())
print(f"résidus (mesuré − prédit)/bruit pour les {len(zr)} coefficients à prédiction non nulle (paires) : χ² = {np.sum(zr ** 2):.0f}")
json.dump(res, open("synthese_" + sys.argv[1].split("/")[-1], "w"), indent=1)
