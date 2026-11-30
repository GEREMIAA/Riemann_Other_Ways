#!/usr/bin/env python3
"""La « phrase des jumeaux » : une phrase que les nombres premiers jumeaux pourraient perdre.

L'hypothèse de Riemann a la forme « pour tout n, un contrôle fini réussit » : fausse, un calcul fini la réfuterait. La conjecture
des nombres premiers jumeaux n'a pas cette forme : « il y en a une infinité » ne se réfute ni ne se vérifie par aucun calcul fini.
Mais une version chiffrée l'a :

      pour tout entier x >= 7 :   | pi2(x) - HL(x) |  <=  racine(x)

où pi2(x) compte les paires de nombres premiers (q - 2, q) avec q <= x, et HL(x) = 2 C2 * intégrale de 2 à x de dt / ln²t est le
compte prévu par Hardy et Littlewood. Cette phrase entraîne qu'il y a une infinité de jumeaux, et un seul x suffirait à la réfuter.

Ce programme la met à l'épreuve sur TOUS les x jusqu'où le crible est allé (dix mille milliards), à partir des sorties de phrase_jumeaux.c (les extrêmes de
D(x) = pi2(x) - HL(x) dans chaque case de 0,001 en log10 x), puis sur les comptes publiés jusqu'à 10^19 (suite A007508 de l'OEIS).

  python phrase_jumeaux.py phrase_jumeaux_morceau1.txt phrase_jumeaux_morceau2.txt phrase_jumeaux_morceau3.txt
  (--json f.json pour garder les nombres ; un fichier peut contenir plusieurs morceaux du crible, mis bout à bout)

HONNÊTETÉ : rien ici ne démontre quoi que ce soit sur les jumeaux. C'est une phrase précise, qu'un calcul pourrait réfuter, et qui
ne l'est pas jusqu'où on a regardé. Au-delà du crible, on ne la teste qu'en quelques points.
"""
import json
import math
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
GAMMA = Decimal("0.577215664901532860606512090082402431042159335939923598805767")
C2 = Decimal("0.660161815846869573927812110014555778432623360284733413319448")
OEIS = {1: 2, 2: 8, 3: 35, 4: 205, 5: 1224, 6: 8169, 7: 58980, 8: 440312, 9: 3424506, 10: 27412679, 11: 224376048, 12: 1870585220,
        13: 15834664872, 14: 135780321665, 15: 1177209242304, 16: 10304195697298, 17: 90948839353159, 18: 808675888577436,
        19: 7237518093734545}                      # A007508 : paires dont les deux membres sont sous 10^n (lue le 29 novembre 2026)


def F(x):
    """li(x) - x / ln x, par la série li(x) = gamma + ln ln x + somme des (ln x)^n / (n n!) ; sa dérivée est 1 / ln²x"""
    x = Decimal(x)
    l = x.ln()
    s, terme, n = GAMMA + l.ln(), Decimal(1), 0
    while True:
        n += 1
        terme = terme * l / n
        s += terme / n
        if n > 20 and terme / n < Decimal(10) ** -50:
            return s - x / l


F2 = F(2)


def HL(x):
    """le compte de Hardy et Littlewood : 2 C2 fois l'intégrale de 2 à x de dt / ln²t"""
    return 2 * C2 * (F(x) - F2)


def dit(*a):
    print(*a, flush=True)


def petits(limite):
    """tous les entiers x de 2 à limite, un par un : D(x), exactement"""
    crible = bytearray([1]) * (limite + 1)
    crible[0:2] = b"\x00\x00"
    for i in range(2, int(limite ** 0.5) + 1):
        if crible[i]:
            crible[i * i::i] = bytearray(len(crible[i * i::i]))
    k, out = 0, []
    for x in range(2, limite + 1):
        if x >= 5 and crible[x] and crible[x - 2]:
            k += 1
        out.append((x, k, float(k - HL(x))))
    return out


def lire(nom):
    """les morceaux d'un fichier (un fichier peut en contenir plusieurs, mis bout à bout : chacun commence par sa ligne « # A ... B ... »)"""
    morceaux = []
    for ligne in open(nom, encoding="utf-8"):
        t = ligne.split()
        if t[0] == "#":
            m = {"A": int(t[2]), "B": int(t[4]), "jalons": {}, "cases": []}
            morceaux.append(m)
        elif t[0] == "jalon":
            m["jalons"][int(t[1])] = int(t[2])
        elif t[0] == "fin":
            m["k"], m["I"], m["dernier"] = int(t[1]), Decimal(t[2]), int(t[3])
        elif t[0] == "case":
            m["cases"].append({"b": int(t[1]), "n": int(t[2]), "max": float(t[3]), "xmax": int(t[4]), "min": float(t[5]), "xmin": int(t[6]),
                               "fin": float(t[7]), "xfin": int(t[8])})
    return morceaux


def main():
    noms = [a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".json")]
    B = {}
    # ------ 1. les petits x, un par un
    P = petits(10 ** 4)
    assert P[-1][1] == OEIS[4] and P[98][1] == OEIS[2] and P[998][1] == OEIS[3]
    echecs = [x for x, k, d in P if abs(d) > math.sqrt(x)]
    assert echecs == [4, 6]                     # l'intégrale part de 2, où 1 / ln²t est grand : la phrase ne vaut qu'à partir de 7
    pire = max((t for t in P if t[0] >= 7), key=lambda t: abs(t[2]) / math.sqrt(t[0]))
    B["petits"] = {"limite": 10 ** 4, "echecs": echecs, "D_echecs": [P[x - 2][2] for x in echecs], "pire_x": pire[0], "pire_rapport": abs(pire[2]) / math.sqrt(pire[0]), "pire_D": pire[2],
                   "D": [round(d, 4) for x, k, d in P]}                # D(x) pour x = 2, 3, ..., 10 000
    dit("1. LES PETITS x, UN PAR UN (de 2 à 10 000)")
    dit(f"   |D(x)| <= racine(x) échoue en x = 4 (D = {P[2][2]:+.2f}) et en x = 6 (D = {P[4][2]:+.2f}), parce que l'intégrale part de 2 ; à partir de 7, la phrase")
    dit(f"   tient pour chaque x. Le plus serré : x = {pire[0]}, D = {pire[2]:+.3f}, soit {100 * abs(pire[2]) / math.sqrt(pire[0]):.1f} % de racine(x)")
    # ------ 2. les morceaux du crible, recollés
    morceaux = sorted((m for n in noms for m in lire(n)), key=lambda m: m["A"])
    assert morceaux[0]["A"] == 10 ** 4 and all(a["B"] == b["A"] for a, b in zip(morceaux, morceaux[1:]))
    X = morceaux[-1]["B"]
    k0, cases, jalons, pire_ecart = OEIS[4], [], {}, 0.0
    dit(f"\n2. LE CRIBLE, DE 10 000 À {X:.0e}")
    for m in morceaux:
        d0 = float(k0 - HL(m["A"]))                                       # D au début du morceau
        ecart = float(m["I"] - (F(m["dernier"]) - F(m["A"])))             # l'intégrale du crible contre la formule exacte
        assert abs(ecart) < 1e-3, ecart
        for x, k in m["jalons"].items():
            jalons[x] = k0 + k
        for c in m["cases"]:
            cases.append(dict(c, max=c["max"] + d0, min=c["min"] + d0, fin=c["fin"] + d0))
        pire_ecart = max(pire_ecart, abs(ecart))
        k0 += m["k"]
    fusion = {}                                    # une case à cheval sur deux morceaux n'en fait qu'une
    for c in cases:
        f = fusion.setdefault(c["b"], dict(c))
        if f is not c:
            if c["max"] > f["max"]:
                f["max"], f["xmax"] = c["max"], c["xmax"]
            if c["min"] < f["min"]:
                f["min"], f["xmin"] = c["min"], c["xmin"]
            if c["xfin"] > f["xfin"]:
                f["fin"], f["xfin"] = c["fin"], c["xfin"]
            f["n"] += c["n"]
    cases = [fusion[b] for b in sorted(fusion)]
    dit(f"   {len(morceaux)} morceaux mis bout à bout ; pour chacun, l'intégrale suivie par le crible redonne la formule exacte à {pire_ecart:.0e} près au pire")
    B["X"], B["paires"] = X, k0
    for n in range(5, 20):                                                 # les comptes du crible redonnent ceux de l'OEIS
        if 10 ** n in jalons:
            assert jalons[10 ** n] == OEIS[n], (n, jalons[10 ** n])
    dit(f"   {k0} paires en tout ; aux puissances de dix, les comptes sont ceux de la suite A007508 de l'OEIS : vérifié de 10^5 à 10^{len(str(X)) - 1}")
    # ------ 3. la phrase prudente : |D(x)| <= racine(x)
    # dans une case, D reste entre min et max, et racine(x) vaut au moins la racine du bas de la case (avec 0,3 % de marge, car
    # le minimum est pris un entier avant une paire, qui peut tomber dans la case d'avant)
    bas = lambda c: 10 ** (4 + c["b"] / 1000) * 0.997
    for c in cases:
        assert max(abs(c["max"]), abs(c["min"])) <= math.sqrt(bas(c)), c
    n1 = [(abs(c["max"]) / math.sqrt(c["xmax"]), c["xmax"], c["max"]) for c in cases] + [(abs(c["min"]) / math.sqrt(c["xmin"]), c["xmin"], c["min"]) for c in cases]
    s1 = max(n1)
    B["prudente"] = {"tient_jusqu_a": X, "plus_serre_apres_1e4": {"x": s1[1], "D": s1[2], "rapport": s1[0]}}
    dit("\n3. LA PHRASE PRUDENTE :  |pi2(x) - HL(x)| <= racine(x)  pour tout x >= 7")
    dit(f"   elle tient pour tous les x jusqu'à {X:.0e}. Au-delà de 10 000, elle n'est jamais plus tendue qu'en x = {s1[1]} : D = {s1[2]:+.1f}, soit {100 * s1[0]:.1f} % de racine(x)")
    # ------ 4. la phrase audacieuse : |D(x)| ln x / racine(x) <= K
    n2 = lambda d, x: d * math.log(x) / math.sqrt(x)
    dit("\n4. L'ÉCART À SA VRAIE ÉCHELLE :  n(x) = D(x) ln x / racine(x)")
    dit("   décade            le plus haut         en x =              le plus bas          en x =         taille typique (fins de case)")
    B["decades"] = []
    for j in range(4, len(str(X)) - 1):
        cs = [c for c in cases if j * 1000 - 4000 <= c["b"] < (j + 1) * 1000 - 4000]
        h = max(cs, key=lambda c: n2(c["max"], c["xmax"]))
        l = min(cs, key=lambda c: n2(c["min"], c["xmin"]))
        fins = [n2(c["fin"], c["xfin"]) for c in cs]
        et = math.sqrt(sum(v * v for v in fins) / len(fins))
        B["decades"].append({"de": 10 ** j, "haut": n2(h["max"], h["xmax"]), "x_haut": h["xmax"], "bas": n2(l["min"], l["xmin"]), "x_bas": l["xmin"], "ecart_type": et})
        dit(f"   10^{j:<2d} à 10^{j + 1:<2d}     {n2(h['max'], h['xmax']):+8.4f}      {h['xmax']:>15d}       {n2(l['min'], l['xmin']):+8.4f}      {l['xmin']:>15d}        {et:.3f}")
    K = max(max(d["haut"], -d["bas"]) for d in B["decades"])
    pk = max(B["decades"], key=lambda d: max(d["haut"], -d["bas"]))
    B["K_observe"] = K
    B["K_x"] = pk["x_haut"] if pk["haut"] > -pk["bas"] else pk["x_bas"]
    dit(f"   de 10 000 à {X:.0e}, |n(x)| ne dépasse jamais {K:.4f} (en x = {B['K_x']}). Pour un tirage au hasard de même densité (Poisson),")
    dit(f"   la taille typique de n(x) serait racine(2 C2) = {math.sqrt(2 * float(C2)):.3f} ; ici elle vaut {B['decades'][-1]['ecart_type']:.3f} dans la dernière décade")
    dit("   (taille typique : la racine de la moyenne des carrés de n(x), relevés en fin de case).")
    # ------ la phrase audacieuse : |D(x)| <= 2 racine(x) / ln x, à partir de quel x ?
    AUDACE = 2.0
    dernier_echec = max(x for x, k, d in P if abs(n2(d, x)) > AUDACE)
    for c in cases:                               # au-delà de 10 000 : dans chaque case, |D| ln x / racine(x) est majoré par le pire des deux bouts
        assert max(abs(c["max"]), abs(c["min"])) * math.log(10 ** (4 + (c["b"] + 1) / 1000)) / math.sqrt(bas(c)) <= AUDACE, c
    pn = max(((abs(n2(d, x)), x, d) for x, k, d in P if x > dernier_echec), key=lambda t: t[0])
    B["audacieuse"] = {"K": AUDACE, "a_partir_de": dernier_echec + 1, "dernier_echec": dernier_echec, "n_dernier_echec": n2(P[dernier_echec - 2][2], dernier_echec),
                       "plus_serre_petits": {"x": pn[1], "n": pn[0]}, "plus_serre": max(K, pn[0])}
    dit(f"\n   LA PHRASE AUDACIEUSE :  |pi2(x) - HL(x)| <= {AUDACE:.0f} racine(x) / ln x  pour tout x >= {dernier_echec + 1}")
    dit(f"   le dernier x où elle échoue est {dernier_echec} (n = {B['audacieuse']['n_dernier_echec']:+.3f}) ; ensuite elle tient pour tous les x jusqu'à {X:.0e},")
    dit(f"   et n'est jamais plus tendue que |n| = {B['audacieuse']['plus_serre']:.4f}.")
    dit("   Pour les nombres premiers, la phrase analogue est fausse quelle que soit la constante (Littlewood, 1914), mais son premier")
    dit("   contre-exemple est hors de portée de tout crible. Pour les jumeaux, n(x) s'agite davantage (tailles typiques ci-dessus) : la barre")
    dit(f"   de {AUDACE:.0f} n'est qu'à quelques fois cette taille, et cette phrase-là pourrait bien tomber un jour.")
    # les fins de case, pour la figure
    B["courbe"] = [[c["b"], n2(c["max"], c["xmax"]), n2(c["min"], c["xmin"]), n2(c["fin"], c["xfin"])] for c in cases]
    # ------ 5. plus loin : les comptes publiés
    dit("\n5. PLUS LOIN, EN QUELQUES POINTS : les comptes publiés (OEIS A007508)")
    dit("   x          pi2(x)                 HL(x)                      D(x)             D / racine(x)     n(x) = D ln x / racine(x)")
    B["oeis"] = []
    for n in range(4, 20):
        x = 10 ** n
        h = HL(x)
        d = float(OEIS[n] - h)
        B["oeis"].append({"n": n, "pi2": OEIS[n], "HL": float(h), "D": d, "n1": d / math.sqrt(x), "n2": n2(d, x)})
        dit(f"   10^{n:<2d}   {OEIS[n]:>18d}   {float(h):>22.1f}   {d:>+16.1f}      {d / math.sqrt(x):+9.5f}         {n2(d, x):+8.4f}")
        assert abs(d) <= math.sqrt(x)
    dit(f"   la phrase prudente tient en chacun de ces points ; entre eux, au-delà de {X:.0e}, personne ici n'a regardé.")
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
