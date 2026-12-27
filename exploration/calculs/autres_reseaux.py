#!/usr/bin/env python3
"""autres_reseaux.py : le quotient de la perte par le besoin, pour tous les réseaux du lemme

Suite de perte_entiere.py. Il lit le rapport verification/les_autres_reseaux.md (27 décembre 2026, au soir), sa
marche à suivre, les rapports précédents et lean/Minoration.lean. Il fait cinq choses :
  1. il contrôle le rapport : verdicts, axiomes, lectures ;
  2. il vérifie que les trois énoncés sont ceux de la marche à suivre, au caractère près ;
  3. il reconstitue en entier le fichier de la séance, 1 321 lignes, et retrouve son empreinte ;
  4. il relève ce que chaque preuve cite, et les deux comparaisons de tailles ;
  5. il refait le compte des constantes, et dit ce que l'énoncé final donne.

usage : python autres_reseaux.py [--json sortie.json]        (quelques secondes)
La sortie publiée est autres_reseaux.txt.

HONNÊTETÉ. Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport, tel quel. Le fichier de la séance
importe la preuve de novembre : nous retrouvons son empreinte, nous ne pouvons pas le faire relire. Le point 5 est de
l'arithmétique sur des tailles. Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, re, json, math

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import comparaison_fermee as cf
import perte_entiere as pe

fr, sci = cf.fr, cf.sci
E_P6 = "474dbfaff9b7d053a9a1e1eaf855b514377d0bd0f64ba9238189a41020980fe1"       # Perte6.lean
H = [("G3b", "BesoinDesAutresReseaux", "besoin_des_autres_reseaux"), ("G5", "LesAutresReseauxCompares", "les_autres_reseaux_compares"),
     ("G6", "LaPerteComparee", "la_perte_comparee")]
APPOINT = ["comparaison_premiers_cas_reseaux", "comparaison_modere_reseaux", "terme_principal_reseaux", "part_en_rang_reseaux",
           "premiers_cas_reseaux", "terme_modere_reseaux"]
PHRASES = [
    "**G3b, G5 et G6 sont démontrés, sans adaptation d'énoncé et sans hypothèse ajoutée.** Les trois sont acceptés dès la première lecture de `Perte6.lean`.",
    "**Limite de calcul.** Je ne l'ai pas relevée, et aucune preuve ne l'a dépassée.",
    "`<volume>/appoint/perte/Perte6.lean`, 1321 lignes, 65351 octets.",
    "**Lignes 1 à 1097** : les lignes 1 à 1097 de `Perte5.lean`, sans changement.",
    "**Cette séance ne recopie aucune ligne de ce dépôt.**",
    "| `import Mathlib` seul | 18:59:47 | 244,50 s | 0 |",
    "**Aucune surprise de forme.**",
]


def perte5(V):
    """le fichier de la séance précédente, recollé comme dans perte_entiere.py"""
    lire = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
    P4 = pe.perte4(lire(V, "fermer_la_comparaison.md"), lire(V, "la_somme_du_troisieme_cas.md"), lire(V, "la_perte_locale.md"),
                   lire(ICI, "..", "lean", "Minoration.lean"), lire(ICI, "..", "lean", "SommePremiers.lean"))
    n5 = [b for b in cf.blocs_lean(lire(V, "la_perte_entiere.md")) if b.startswith("-- Partie neuve : la perte entière.")][0].split("\n")
    P5 = P4[:799] + n5 + [""] + P4[799:810] + ["#print axioms " + g[2] for g in pe.G] + P4[810:]
    assert cf.empreinte(P5) == pe.E_P5
    return P5


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification")
    lire = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
    R = lire(V, "les_autres_reseaux.md"); Mq = lire(V, "les_autres_reseaux_pour_claude_code.md")
    J = {}
    print("Le quotient de la perte par le besoin, pour tous les réseaux du lemme")
    print("Sources : verification/les_autres_reseaux.md, sa marche à suivre, les rapports précédents, lean/Minoration.lean.")
    print("(Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport.)")

    # ---------------------------------------------------------------- 1. le rapport
    manque = [p for p in PHRASES if p not in R]
    assert not manque, manque
    for th in pe.ANCIENS + [g[2] for g in pe.G] + [h[2] for h in H]:
        assert f"'Perte.{th}' " + cf.TROIS in R, th
    lect = dict(re.findall(r"^\| (\w+) \| `\w+` \| démontré, énoncé inchangé \| (\d)", R, flags=re.M))
    assert lect == {"G3b": "1", "G5": "1", "G6": "1"}, lect
    print("\n1. Le rapport.")
    print("   Trois énoncés, G3b, G5 et G6 : démontrés à la première lecture, sans qu'aucun soit retouché, sans hypothèse")
    print("   ajoutée. Aucune preuve n'a dépassé la limite de calcul de Lean, qui n'a pas été relevée.")
    print("   Lean répond pour les dix-neuf théorèmes du fichier : [propext, Classical.choice, Quot.sound].")
    print("   La machine était occupée : 244 secondes pour un fichier qui ne contient que « import Mathlib ». C'était entre les")
    print("   deux seuils de la marche à suivre : Claude Code l'a dit et a continué. Chaque lecture a pris cinq minutes environ.")

    # ---------------------------------------------------------------- 2. les énoncés
    neuve = [b for b in cf.blocs_lean(R) if b.startswith("-- Partie neuve : les autres réseaux.")][0]
    d = cf.definitions([b for b in cf.blocs_lean(Mq) if b.startswith("-- Partie neuve : les autres réseaux.")][0] + "\n"); p = cf.definitions(neuve + "\n")
    assert list(d) == [h[1] for h in H] == list(p) and all(d[n] == p[n] for n in d)
    print("\n2. Les trois énoncés sont ceux de la marche à suivre, au caractère près.")
    print("      G3b  le besoin des autres réseaux, additionné : la borne du 26 décembre, avec un nombre de sauts divisé par t")
    print("      G5   (besoin cristallin + besoin modéré)·400·log b/log x ≤ perte permise/t, pour les autres réseaux")
    print("      G6   la même inégalité avec x à la place de t, pour x = 1 (la ligne) ou x = t : tout le lemme des auteurs")

    # ---------------------------------------------------------------- 3. le fichier
    P5 = perte5(V); n = neuve.split("\n")
    P6 = P5[:1097] + n + [""] + P5[1097:1113] + ["#print axioms " + h[2] for h in H] + P5[1113:]
    assert len(n) == 202 and len(P6) == 1321 and len(("\n".join(P6) + "\n").encode("utf-8")) == 65351 and cf.empreinte(P6) == E_P6
    nu = cf.sans_les_commentaires("\n".join(P6))
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b|maxHeartbeats", nu, flags=re.M)
    print("\n3. Le fichier de la séance, 1 321 lignes : les 1 097 premières lignes du fichier précédent, la partie neuve, puis les")
    print("   réponses demandées à Lean. Nous le recollons : son empreinte est celle du rapport. Hors commentaires, il ne")
    print("   contient ni « sorry », ni « axiom », ni « native_decide », et ne relève aucune limite de calcul.")
    print("   C'est le sixième fichier d'une même suite, commencée le 24 décembre : chacun contient le précédent.")

    # ---------------------------------------------------------------- 4. ce que chaque preuve cite
    c = pe.corps(neuve, [h[2] for h in H] + APPOINT)
    tous = [h[2] for h in H] + APPOINT + [g[2] for g in pe.G] + pe.APPOINT + pe.ANCIENS + ["D.le_of_hasLogBound", "D.nat_le_of_hasLogBound"]
    cite = {th: [t for t in tous if t != th and re.search(r"(?<![\w.])" + re.escape(t) + r"\b", c[th])] for th in c}
    assert cite["la_perte_comparee"] == ["les_autres_reseaux_compares", "la_ligne_comparee"]
    assert cite["les_autres_reseaux_compares"] == ["besoin_des_autres_reseaux", "terme_principal_reseaux", "part_en_rang_reseaux", "premiers_cas_reseaux",
                                                   "terme_modere_reseaux", "perte_entiere_minoree", "entiers_de_la_ligne", "echelle_de_la_ligne", "tailles_de_la_ligne"]
    assert cite["comparaison_premiers_cas_reseaux"] == ["D.le_of_hasLogBound"] == cite["comparaison_modere_reseaux"]
    assert "(280000000 : ℝ) * (D.logB + 3) ^ 2 ≤ 100000 * D.m :=" in c["comparaison_premiers_cas_reseaux"]
    assert "* D.logB * D.k * D.t ≤ 100000 * D.m * D.b₁" in c["comparaison_modere_reseaux"]
    print("\n4. Ce que chaque preuve cite.")
    for sigle, nom, th in H:
        print(f"      {sigle:<4} {th:<28} {len(c[th].splitlines()):>2} lignes   " + ", ".join(cite[th]))
    print("   G5 reprend la minoration de la perte du matin (G2) et trois lemmes de la ligne qui ne dépendent pas de t.")
    print("   Ses deux comparaisons de tailles sont démontrées par le mécanisme des auteurs, sans rien d'autre :")
    print("      280 000 000·(log b + 3)² ≤ 100 000·m          sans le facteur t qu'avait celle de la ligne")
    print("      8 800·besoin modéré·log b·k·t ≤ 100 000·m·b₁   avec un facteur t de plus")
    print("   La première est la plus serrée de toute la suite. Elle passe parce que log x dépasse cent fois log log b :")
    print("   m, qui vaut au moins √x, dépasse (log b)⁵⁰.")
    J["citations"] = cite

    # ---------------------------------------------------------------- 5. le compte, et ce que cela donne
    k = {"terme_principal_reseaux": 17700000, "part_en_rang_reseaux": 100000, "premiers_cas_reseaux": 100000, "terme_modere_reseaux": 100000}
    for th, v in k.items():
        assert f"≤ {v} * ((rang : ℝ) * ((D.m : ℝ) / (D.k * D.t)) * D.b₁ * D.logX)" in c[th], th
    assert sum(k.values()) == 18000000 and "X * 400 ≤ 18000000 *" in c["les_autres_reseaux_compares"]
    pire = max(math.log(2.8e8) + 2 * (L + 1) - math.log(1e5) - 50 * L for L in (6.4e13, 1e15, 1e18))
    assert pire < 0
    print("\n5. Le compte, et ce que cela donne.")
    print("   Les constantes sont celles de la ligne : 1,77·10⁷ et trois fois 10⁵, soit 1,8·10⁷, contre 2·10⁷ pour la perte.")
    print("   La comparaison la plus serrée, refaite en exposants au pire de l'échelle : 2·log log b à gauche, à une constante")
    print("   près, contre 50·log log b à droite. Elle reste large.")
    print("   G6 : pour chaque réseau du lemme des auteurs, la ligne comme les autres, la perte locale que la preuve permet,")
    print("   additionnée sur les nombres premiers avec le poids log ℓ, vaut au moins 400·log b/log x fois le besoin additionné,")
    print(f"   cas cristallin et cas modéré ensemble. Dans la preuve, log b vaut au moins 10¹²·log x : le quotient dépasse {sci(400 * 1e12, 0).replace(',0', '')}.")
    J["constantes"] = {"total": sum(k.values())}

    print("\nCe que ça ne montre pas.")
    print("   Lean compare deux sommes, pour x = 1 et x = t. Il ne récrit aucun énoncé de la preuve de novembre avec une perte")
    print("   plus petite, et personne n'a vérifié qu'une telle récriture passerait. La chaîne ne pouvait pas être plus longue")
    print("   pour autant : deux autres comparaisons la tiennent à ½ + 0,9·ε. Le fichier n'est pas relu ici.")
    print("   Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
