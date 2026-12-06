#!/usr/bin/env python3
"""La même phrase pour les cousins et pour l'écart 6, et la course des jumeaux contre les cousins.

pi_h(x) compte les paires de nombres premiers (q - h, q) avec q <= x. Hardy et Littlewood prévoient HL_h(x) = S_h * Li2(x), où
Li2(x) est l'intégrale de 2 à x de dt / ln²t, S_2 = S_4 = 2 C2 (jumeaux et cousins : le même compte) et S_6 = 4 C2 (le double).
Trois phrases de la même espèce que celle des jumeaux (un seul x suffirait à les réfuter) :

      pour tout entier x assez grand :   | pi_h(x) - HL_h(x) |  <=  racine(x)            (h = 2, 4, 6)

et une quatrième, qui n'a besoin d'aucune intégrale, seulement de deux comptes d'entiers :

      pour tout entier x :   | pi_2(x) - pi_4(x) |  <=  racine(x)                         (la course des jumeaux contre les cousins)

Ce programme les met à l'épreuve sur TOUS les x jusqu'où le crible phrase_ecarts.c est allé, puis sur les comptes publiés jusqu'à
10^19 (suites A007508, A080840 et A080841 de l'OEIS). Il compte aussi les changements de signe de pi_2(x) - HL_2(x), pour les
comparer à la table de Marek Wolf (arXiv:1107.2809), qui a suivi cet écart jusqu'à 2^48.

  python phrase_ecarts.py etat debut > etat_a.txt                    l'état en x = 10 000, dont le crible a besoin pour démarrer
  ./phrase_ecarts 10000 500000000000 phrase_ecarts_morceau_a.txt etat_a.txt
  python phrase_ecarts.py etat phrase_ecarts_morceau_a.txt > etat_b.txt     l'état à la fin du morceau a, pour lancer le suivant
  ...
  python phrase_ecarts.py phrase_ecarts_morceau_a.txt phrase_ecarts_morceau_b.txt phrase_ecarts_morceau_c.txt     le rapport
  (--json f.json pour garder les nombres ; --temoin f1.txt f2.txt : les sorties de phrase_jumeaux.c, pour la contre-épreuve ;
   --pres f.txt : les paires où D_h frôle zéro, notées par phrase_ecarts_pres.c, pour refaire leur signe avec trente chiffres)

HONNÊTETÉ : rien ici ne démontre quoi que ce soit, ni sur les jumeaux, ni sur les cousins, ni sur l'hypothèse de Riemann. Ce sont
des phrases précises, qu'un calcul pourrait réfuter, et qui ne le sont pas jusqu'où on a regardé.
"""
import copy
import json
import math
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
GAMMA = Decimal("0.577215664901532860606512090082402431042159335939923598805767")
C2 = Decimal("0.660161815846869573927812110014555778432623360284733413319448")
ECARTS = (2, 4, 6)
S = {2: 2 * C2, 4: 2 * C2, 6: 4 * C2}
NOM = {2: "jumeaux", 4: "cousins", 6: "écart 6"}
# les comptes publiés : paires (q - h, q) avec q < 10^n (lus le 30 novembre 2026)
OEIS = {2: [2, 8, 35, 205, 1224, 8169, 58980, 440312, 3424506, 27412679, 224376048, 1870585220, 15834664872, 135780321665, 1177209242304,
            10304195697298, 90948839353159, 808675888577436, 7237518093734545],                                   # A007508
        4: [1, 8, 41, 203, 1216, 8144, 58622, 440258, 3424680, 27409999, 224373161, 1870585459, 15834656003, 135779962760, 1177207270204,
            10304191320777, 90948823579815, 808675898548206, 7237518150883895],                                   # A080840
        6: [0, 15, 74, 411, 2447, 16386, 117207, 879908, 6849047, 54818296, 448725003, 3741217498, 31669317884, 271560235892, 2354417929007,
            20608382726528, 181897677174736, 1617351806911338, 14475036013703374]}                                # A080841
# M. Wolf, arXiv:1107.2809, table I : nombre de changements de signe de pi_2(x) - 2 C2 Li2(x) jusqu'à 2^n (colonne principale)
WOLF = {21: 29, 22: 29, 23: 29, 24: 29, 25: 29, 26: 238, 27: 854, 28: 1226, 29: 1226, 30: 1226, 31: 1226, 32: 2854, 33: 7383, 34: 9115,
        35: 12682, 36: 23634, 37: 31641, 38: 31641, 39: 31641, 40: 38899, 41: 55106, 42: 90355, 43: 161031}
WOLF_SERIE = {32: 2852, 33: 7381, 34: 9113}      # sa seconde colonne (l'intégrale calculée par une série), là où elle diffère
PAR_DECADE = 200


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


def Li2(x):
    """l'intégrale de 2 à x de dt / ln²t"""
    return F(x) - F2


def dit(*a):
    print(*a, flush=True)


def signe(v):
    return (v > 0) - (v < 0)


def evenements(limite):
    """les nombres premiers q <= limite tels que q - 2, q - 4 ou q - 6 soit premier, avec la liste de ces écarts"""
    crible = bytearray([1]) * (limite + 1)
    crible[0:2] = b"\x00\x00"
    for i in range(2, int(limite ** 0.5) + 1):
        if crible[i]:
            crible[i * i::i] = bytearray(len(crible[i * i::i]))
    for q in range(5, limite + 1):
        if crible[q]:
            hs = [h for h in ECARTS if q - h >= 2 and crible[q - h]]
            if hs:
                yield q, hs


class Suivi:
    """Les mêmes compteurs que phrase_ecarts.c, mais avec l'intégrale exacte : sert pour les petits x et pour contrôler le crible."""

    def __init__(self):
        self.k = {h: 0 for h in ECARTS}
        self.qd = {h: 0 for h in ECARTS}          # la dernière paire
        self.Dp = {h: 0.0 for h in ECARTS}        # D juste après la dernière paire
        self.pA = {h: 0 for h in ECARTS}
        self.pB = {h: 0 for h in ECARTS}
        self.nA = {h: 0 for h in ECARTS}          # changements de signe de D lu juste après chaque paire (la convention de Wolf)
        self.nB = {h: 0 for h in ECARTS}          # ... lu en arrivant sur la paire, avant de la compter
        self.nC = {h: 0 for h in ECARTS}          # ... nombre de paires qui font passer D de négatif à positif
        self.premier = {h: 0 for h in ECARTS}     # la première paire après laquelle D est positif
        self.R = self.T = 0
        self.sR = self.sT = 0                     # le dernier meneur
        self.meneR = self.meneT = self.egalR = self.egalT = 0
        self.posR = self.negR = self.posT = self.negT = 0.0
        self.lnprec = math.log(2)
        self.haut = {h: 0.0 for h in ECARTS}      # le temps (en ln x) passé par D_h au-dessus de zéro
        self.tq = {h: 2 for h in ECARTS}          # début du tronçon en cours pour ce décompte, et la valeur de D_h à cet endroit
        self.tD = {h: 0.0 for h in ECARTS}
        self.pres = {h: 1e300 for h in ECARTS}    # le plus près de zéro que D_h soit passé à une paire

    def temps(self, x):
        """le temps (en ln x) passé depuis le dernier arrêt va au meneur du moment"""
        dl = math.log(x) - self.lnprec
        if self.R > 0:
            self.posR += dl
        elif self.R < 0:
            self.negR += dl
        if self.T > 0:
            self.posT += dl
        elif self.T < 0:
            self.negT += dl
        self.lnprec = math.log(x)

    def au_dessus(self, h, x, d):
        """D_h descend de tD (en tq) à d (en x) : la part du tronçon passée au-dessus de zéro (coupée au prorata s'il traverse)"""
        if self.tD[h] > 0:
            fin = x if d >= 0 else self.tq[h] + (x - self.tq[h]) * self.tD[h] / (self.tD[h] - d)
            self.haut[h] += math.log(fin) - math.log(self.tq[h])

    def arret(self, x):
        """un arrêt sans paire (jalon, fin de morceau) : les décomptes de temps sont mis à jour jusqu'à x"""
        self.temps(x)
        L = Li2(x)
        for h in ECARTS:
            d = float(self.k[h] - S[h] * L)
            self.au_dessus(h, x, d)
            self.tq[h], self.tD[h] = x, d

    def paire(self, q, hs):
        """renvoie, pour chaque écart h de hs, (D en x = q - 1, D en x = q)"""
        self.temps(q)
        L, L1, out = Li2(q), Li2(q - 1), {}
        for h in hs:
            Dg, Dm = float(self.k[h] - S[h] * L), float(self.k[h] - S[h] * L1)
            self.k[h] += 1
            Dp = Dg + 1
            self.au_dessus(h, q, Dg)
            self.tq[h], self.tD[h] = q, Dp
            self.pres[h] = min(self.pres[h], abs(Dp), abs(Dg))
            s = signe(Dp)
            if s:
                if self.pA[h] and s != self.pA[h]:
                    self.nA[h] += 1
                self.pA[h] = s
                if s > 0 and not self.premier[h]:
                    self.premier[h] = q
            s = signe(Dg)
            if s:
                if self.pB[h] and s != self.pB[h]:
                    self.nB[h] += 1
                self.pB[h] = s
            if Dg < 0 <= Dp:
                self.nC[h] += 1
            self.qd[h], self.Dp[h] = q, Dp
            out[h] = (Dm, Dp)
        Rn = self.R + (2 in hs) - (4 in hs)
        Tn = self.T + (6 in hs) - (2 in hs) - (4 in hs)
        if Rn != self.R:
            if Rn == 0:
                self.egalR += 1
            else:
                if self.sR and signe(Rn) != self.sR:
                    self.meneR += 1
                self.sR = signe(Rn)
            self.R = Rn
        if Tn != self.T:
            if Tn == 0:
                self.egalT += 1
            else:
                if self.sT and signe(Tn) != self.sT:
                    self.meneT += 1
                self.sT = signe(Tn)
            self.T = Tn
        return out

    def etat(self, A):
        """la ligne que lit phrase_ecarts.c : A, les trois comptes, D_h(A), D_h après la dernière paire, les deux derniers meneurs"""
        return etat_ligne(A, self.k, self.qd, self.sR, self.sT)


def etat_ligne(A, k, qd, sR, sT):
    LA = Li2(A)
    D = [k[h] - S[h] * LA for h in ECARTS]
    Dp = [k[h] - S[h] * Li2(qd[h]) for h in ECARTS]
    return " ".join([str(A)] + [str(k[h]) for h in ECARTS] + [f"{d:.12f}" for d in D] + [f"{d:.12f}" for d in Dp] + [str(sR), str(sT)])


def petits(limite):
    """tous les entiers x de 2 à limite, un par un : D_h(x), R(x) et T(x), exactement"""
    s, ev = Suivi(), dict(evenements(limite))
    D, R, T = {h: [] for h in ECARTS}, [], []
    for x in range(2, limite + 1):
        if x in ev:
            s.paire(x, ev[x])
        L = Li2(x)
        for h in ECARTS:
            D[h].append(float(s.k[h] - S[h] * L))
        R.append(s.R)
        T.append(s.T)
    s.arret(limite)
    return s, D, R, T


def lire(nom):
    """les morceaux d'un fichier de sortie de phrase_ecarts.c"""
    morceaux = []
    for ligne in open(nom, encoding="utf-8"):
        t = ligne.split()
        if t[0] == "#":
            m = {"A": int(t[2]), "B": int(t[4]), "mode": t[5], "etat": t[7:], "jalons": {}, "cases": {c: {} for c in ("2", "4", "6", "R", "T")}, "fin": {}, "course": {}}
            morceaux.append(m)
        elif t[0] == "jalon":
            v = t[2:]
            m["jalons"][int(t[1])] = {"k": {h: int(v[i]) for i, h in enumerate(ECARTS)}, "nA": {h: int(v[3 + 3 * i]) for i, h in enumerate(ECARTS)},
                                      "nB": {h: int(v[4 + 3 * i]) for i, h in enumerate(ECARTS)}, "nC": {h: int(v[5 + 3 * i]) for i, h in enumerate(ECARTS)},
                                      "meneR": int(v[12]), "egalR": int(v[13]), "meneT": int(v[14]), "egalT": int(v[15]),
                                      "posR": float(v[16]), "negR": float(v[17]), "posT": float(v[18]), "negT": float(v[19]), "I": Decimal(v[20]),
                                      "qd": {h: int(v[21 + i]) for i, h in enumerate(ECARTS)}, "haut": {h: float(v[24 + i]) for i, h in enumerate(ECARTS)}}
        elif t[0] == "fin":
            m["fin"][int(t[1])] = {"k": int(t[2]), "qd": int(t[3]), "Dp": float(t[4]), "premier": int(t[5]), "nA": int(t[6]), "nB": int(t[7]), "nC": int(t[8]), "haut": float(t[9]), "pres": float(t[10])}
        elif t[0] == "course":
            m["course"][t[1]] = {"valeur": int(t[2]), "meneur": int(t[3]), "mene": int(t[4]), "egal": int(t[5]), "pos": float(t[6]), "neg": float(t[7])}
        elif t[0] == "integrale":
            m["I"] = Decimal(t[1])
        elif t[0] == "case":
            conv = int if t[2] in "RT" else float      # nmax, nmin : les extrêmes de la quantité multipliée par ln x / racine(x)
            m["cases"][t[2]][int(t[1])] = {"n": int(t[3]), "max": conv(t[4]), "xmax": int(t[5]), "min": conv(t[6]), "xmin": int(t[7]), "fin": conv(t[8]), "xfin": int(t[9]),
                                           "nmax": float(t[10]), "xnmax": int(t[11]), "nmin": float(t[12]), "xnmin": int(t[13])}
    return morceaux


def etat_fin(m):
    """l'état à la fin d'un morceau global : de quoi lancer le suivant"""
    assert m["mode"] == "global"
    k0 = [int(v) for v in m["etat"][:3]]
    k = {h: k0[i] + m["fin"][h]["k"] for i, h in enumerate(ECARTS)}
    qd = {h: m["fin"][h]["qd"] for h in ECARTS}
    assert all(qd.values())
    return etat_ligne(m["B"], k, qd, m["course"]["R"]["meneur"], m["course"]["T"]["meneur"])


def memes_etats(a, b):
    a, b = a.split(), b.split()
    return a[:4] == b[:4] and a[10:] == b[10:] and all(abs(float(u) - float(v)) < 2e-6 for u, v in zip(a[4:10], b[4:10]))


def lire_temoin(noms):
    """les sorties de phrase_jumeaux.c (un autre programme, des cases cinq fois plus fines) : extrêmes de D_2 par décade"""
    morceaux = []
    for nom in noms:
        for ligne in open(nom, encoding="utf-8"):
            t = ligne.split()
            if t[0] == "#":
                m = {"A": int(t[2]), "B": int(t[4]), "cases": []}
                morceaux.append(m)
            elif t[0] == "fin":
                m["k"] = int(t[1])
            elif t[0] == "case":
                m["cases"].append((int(t[1]), float(t[3]), int(t[4]), float(t[5]), int(t[6])))
    morceaux.sort(key=lambda m: m["A"])
    k0, dec = OEIS[2][3], {}
    for m in morceaux:
        d0 = float(k0 - S[2] * Li2(m["A"]))
        for b, mx, xmx, mn, xmn in m["cases"]:
            d = dec.setdefault(4 + b // 1000, {"max": (-1e300, 0), "min": (1e300, 0)})
            d["max"] = max(d["max"], (mx + d0, xmx))
            d["min"] = min(d["min"], (mn + d0, xmn))
        k0 += m["k"]
    return dec


def rapport():
    args, nom_pres = list(sys.argv[1:]), None
    if "--pres" in args:
        i = args.index("--pres"); nom_pres = args[i + 1]; del args[i:i + 2]
    noms = [a for a in args if not a.startswith("--") and not a.endswith(".json")]
    temoin = []
    if "--temoin" in args:
        i = args.index("--temoin")
        temoin = [a for a in args[i + 1:] if not a.startswith("--") and not a.endswith(".json")]
        noms = [a for a in noms if a not in temoin]
    B = {}
    # ------ 1. les petits x, un par un
    LIM = 10 ** 4
    s0, D0, R0, T0 = petits(LIM)
    for h in ECARTS:
        assert [s0.k[h]] == OEIS[h][3:4]
    dit("1. LES PETITS x, UN PAR UN (de 2 à 10 000)")
    B["petits"] = {}
    for h in ECARTS:
        ech = [x for x, d in enumerate(D0[h], 2) if abs(d) > math.sqrt(x)]
        x0 = ech[-1] + 1
        pire = max(((abs(d) / math.sqrt(x), x, d) for x, d in enumerate(D0[h], 2) if x >= x0))
        # la phrase audacieuse, sous 10 000 : le dernier x où |D| ln x / racine(x) dépasse 2
        ech2 = [x for x, d in enumerate(D0[h], 2) if abs(d) * math.log(x) > 2 * math.sqrt(x)]
        B["petits"][h] = {"dernier_echec": ech[-1], "nb_echecs": len(ech), "a_partir_de": x0, "pire_x": pire[1], "pire_rapport": pire[0], "pire_D": pire[2],
                          "audacieuse_dernier_echec": ech2[-1], "premier_positif": s0.premier[h], "D": [round(d, 4) for d in D0[h]]}
        dit(f"   {NOM[h]:8s} : |D_{h}(x)| <= racine(x) échoue pour {len(ech)} valeurs de x, la dernière x = {ech[-1]} ; à partir de {x0} elle tient pour chaque x.")
        dit(f"              Le plus serré ensuite : x = {pire[1]}, D = {pire[2]:+.3f}, soit {100 * pire[0]:.1f} % de racine(x)")
    for c, V, nom in (("R", R0, "R(x) = pi_2(x) - pi_4(x), la course"), ("T", T0, "T(x) = pi_6(x) - pi_2(x) - pi_4(x)")):
        ech = [x for x, v in enumerate(V, 2) if abs(v) > math.sqrt(x)]
        x0 = ech[-1] + 1 if ech else 2
        pire = max((abs(v) / math.sqrt(x), x, v) for x, v in enumerate(V, 2) if x >= x0)
        B["petits"][c] = {"echecs": ech, "a_partir_de": x0, "pire_x": pire[1], "pire_rapport": pire[0], "pire": pire[2], "valeurs": V}
        dit(f"   {nom} : |{c}(x)| <= racine(x) " + (f"échoue pour {len(ech)} valeurs de x, la dernière x = {ech[-1]} ; à partir de {x0} elle tient pour chaque x." if ech else "tient pour chaque x.")
            + f" Le plus serré{' ensuite' if ech else ''} : x = {pire[1]}, {c} = {pire[2]:+d}, soit {100 * pire[0]:.1f} % de racine(x)")

    # ------ 2. les morceaux du crible
    morceaux = sorted((m for n in noms for m in lire(n)), key=lambda m: m["A"])
    assert morceaux[0]["A"] == LIM and all(a["B"] == b["A"] for a, b in zip(morceaux, morceaux[1:])) and all(m["mode"] == "global" for m in morceaux)
    X = morceaux[-1]["B"]
    # chaque morceau est bien parti de l'état où le précédent s'est arrêté
    attendu = s0.etat(LIM)
    for m in morceaux:
        assert memes_etats(" ".join([str(m["A"])] + m["etat"]), attendu), (m["A"], m["etat"], attendu)
        attendu = etat_fin(m)
    # l'intégrale suivie par le crible, à chaque jalon, contre la formule exacte ; les compteurs cumulés à chaque jalon
    pire_ecart, cumul, J = 0.0, None, {}
    tot = {"k": dict(s0.k), "nA": dict(s0.nA), "nB": dict(s0.nB), "nC": dict(s0.nC), "haut": dict(s0.haut), "meneR": s0.meneR, "egalR": s0.egalR, "meneT": s0.meneT, "egalT": s0.egalT,
           "posR": s0.posR, "negR": s0.negR, "posT": s0.posT, "negT": s0.negT}
    premier, pres = dict(s0.premier), {h: 1e300 for h in ECARTS}
    tendus = []                                                   # (morceau, h) : D_h y frôle zéro de plus près que 3 fois la précision de l'intégrale
    for m in morceaux:
        LA = Li2(m["A"])
        m["ecart_I"] = max([abs(float(j["I"] - (Li2(x) - LA))) for x, j in m["jalons"].items()] + [abs(float(m["I"] - (Li2(m["B"]) - LA)))])
        tendus += [(m, h) for h in ECARTS if m["fin"][h]["pres"] <= 3 * float(S[h]) * m["ecart_I"]]
        for x, j in sorted(m["jalons"].items()):
            pire_ecart = max(pire_ecart, abs(float(j["I"] - (Li2(x) - LA))))
            J[x] = {c: ({h: tot[c][h] + j[c][h] for h in ECARTS} if isinstance(tot[c], dict) else tot[c] + j[c]) for c in tot}
        pire_ecart = max(pire_ecart, abs(float(m["I"] - (Li2(m["B"]) - LA))))
        f = m["fin"]
        for h in ECARTS:
            tot["k"][h] += f[h]["k"]
            tot["nA"][h] += f[h]["nA"]
            tot["nB"][h] += f[h]["nB"]
            tot["nC"][h] += f[h]["nC"]
            tot["haut"][h] += f[h]["haut"]
            pres[h] = min(pres[h], f[h]["pres"])
            if not premier[h]:
                premier[h] = f[h]["premier"]
        for c in "RT":
            tot["mene" + c] += m["course"][c]["mene"]
            tot["egal" + c] += m["course"][c]["egal"]
            tot["pos" + c] += m["course"][c]["pos"]
            tot["neg" + c] += m["course"][c]["neg"]
        J[m["B"]] = copy.deepcopy(tot)
    assert pire_ecart < 1e-3
    nX = round(math.log10(X))
    assert X == 10 ** nX
    for h in ECARTS:
        for n in range(5, nX + 1):
            assert J[10 ** n]["k"][h] == OEIS[h][n - 1], (h, n)
    dit(f"\n2. LE CRIBLE, DE 10 000 À {X:.0e}")
    dit(f"   {len(morceaux)} morceaux, chacun parti de l'état où le précédent s'arrête ; l'intégrale suivie par le crible redonne la formule exacte à {pire_ecart:.0e} près au pire")
    dit("   paires jusqu'à " + f"{X:.0e} : " + ", ".join(f"{NOM[h]} {tot['k'][h]}" for h in ECARTS) + f" ; aux puissances de dix, de 10^5 à 10^{nX}, ce sont les comptes publiés")
    B["X"], B["paires"], B["ecart_integrale"] = X, {h: tot["k"][h] for h in ECARTS}, pire_ecart

    # les cases, recollées (une case à cheval sur deux morceaux n'en fait qu'une)
    cases = {c: {} for c in ("2", "4", "6", "R", "T")}
    for m in morceaux:
        for c in cases:
            for b, v in m["cases"][c].items():
                if b in cases[c]:
                    u = cases[c][b]
                    if v["max"] > u["max"]:
                        u["max"], u["xmax"] = v["max"], v["xmax"]
                    if v["min"] < u["min"]:
                        u["min"], u["xmin"] = v["min"], v["xmin"]
                    if v["nmax"] > u["nmax"]:
                        u["nmax"], u["xnmax"] = v["nmax"], v["xnmax"]
                    if v["nmin"] < u["nmin"]:
                        u["nmin"], u["xnmin"] = v["nmin"], v["xnmin"]
                    u["fin"], u["xfin"], u["n"] = v["fin"], v["xfin"], u["n"] + v["n"]
                else:
                    cases[c][b] = dict(v)
    for c in cases:
        cases[c] = [dict(v, b=b) for b, v in sorted(cases[c].items())]
    for h in ECARTS:
        assert sum(v["n"] for v in cases[str(h)]) == tot["k"][h] - OEIS[h][3]

    # ------ contre-épreuve : les extrêmes des jumeaux, par décade, contre ceux de phrase_jumeaux.c
    if temoin:
        dec, nb = lire_temoin(temoin), 0
        for n in range(4, nX):
            cs = [v for v in cases["2"] if n <= 4 + v["b"] / PAR_DECADE < n + 1]
            mx, mn = max(cs, key=lambda v: v["max"]), min(cs, key=lambda v: v["min"])
            assert mx["xmax"] == dec[n]["max"][1] and mn["xmin"] == dec[n]["min"][1], n
            assert abs(mx["max"] - dec[n]["max"][0]) < 1e-3 and abs(mn["min"] - dec[n]["min"][0]) < 1e-3, n
            nb += 1
        dit(f"   contre-épreuve : dans chacune des {nb} décades, le plus haut et le plus bas D_2 sont ceux de phrase_jumeaux.c (autre programme), au même endroit")
        B["temoin_decades"] = nb

    # ------ 3. les phrases prudentes
    dit("\n3. LES PHRASES PRUDENTES :  |pi_h(x) - HL_h(x)| <= racine(x)")
    B["prudente"], B["decades"], B["courbe"] = {}, {}, {}
    debut = lambda b: 10 ** (4 + b / PAR_DECADE)                 # le début de la case b

    def pire_rapport(cs):
        """le plus grand |valeur| / racine(x) : lu au point où |valeur| ln x / racine(x) est extrême dans sa case (ln x n'y bouge que de 0,04 %)"""
        return max(max((abs(v["nmax"]) / math.log(v["xnmax"]), v["xnmax"], v["nmax"] * math.sqrt(v["xnmax"]) / math.log(v["xnmax"])),
                       (abs(v["nmin"]) / math.log(v["xnmin"]), v["xnmin"], v["nmin"] * math.sqrt(v["xnmin"]) / math.log(v["xnmin"]))) for v in cs)
    for h in ECARTS:
        cs = cases[str(h)]
        # D est lu juste après une paire et juste avant la suivante, là où sont ses extrêmes : dans chaque case, |D| reste sous la racine du DÉBUT de la case
        assert all(max(abs(v["max"]), abs(v["min"])) < 0.99 * math.sqrt(debut(v["b"])) for v in cs)
        pire = pire_rapport(cs)
        DX = float(tot["k"][h] - S[h] * Li2(X))
        B["prudente"][h] = {"a_partir_de": B["petits"][h]["a_partir_de"], "pire_x": pire[1], "pire_rapport": pire[0], "pire_D": pire[2], "D_X": DX, "rapport_X": DX / math.sqrt(X)}
        dit(f"   {NOM[h]:8s} : tient pour tous les x de {B['petits'][h]['a_partir_de']} à {X:.0e}. Au-delà de 10 000, jamais plus tendue qu'en x = {pire[1]} : D = {pire[2]:+.1f}, soit {100 * pire[0]:.1f} % de racine(x)."
            f" En x = {X:.0e} : D = {DX:+.1f} ({100 * DX / math.sqrt(X):+.2f} %)")

    # ------ 4. la vraie échelle
    dit("\n4. L'ÉCART À SA VRAIE ÉCHELLE :  n_h(x) = D_h(x) ln x / racine(x)   (si les paires tombaient au hasard avec la même densité, sa taille typique serait racine(S_h))")
    n = lambda d, x: d * math.log(x) / math.sqrt(x)

    def table(cs):
        lignes = []
        dit("   décade            le plus haut         en x =              le plus bas          en x =         taille typique (racine de la moyenne des carrés, fins de case)")
        for d in range(4, nX):
            c = [v for v in cs if d <= 4 + v["b"] / PAR_DECADE < d + 1]
            hi, lo = max(c, key=lambda v: v["nmax"]), min(c, key=lambda v: v["nmin"])
            fins = [n(v["fin"], v["xfin"]) for v in c]
            moy = sum(fins) / len(fins)
            taille = math.sqrt(sum(f * f for f in fins) / len(fins))
            lignes.append({"de": 10 ** d, "haut": hi["nmax"], "x_haut": hi["xnmax"], "bas": lo["nmin"], "x_bas": lo["xnmin"], "taille": taille, "moyenne": moy})
            dit(f"   10^{d:<2d} à 10^{d + 1:<2d}     {hi['nmax']:+8.4f}   {hi['xnmax']:18d}      {lo['nmin']:+8.4f}   {lo['xnmin']:18d}        {taille:.3f}")
        return lignes
    courbe = lambda cs: [[round(math.log10(v["xfin"]), 5), round(v["nmax"], 4), round(v["nmin"], 4), round(n(v["fin"], v["xfin"]), 4)] for v in cs]
    for h in ECARTS:
        cs = cases[str(h)]
        dit(f"   {NOM[h]} : racine(S_{h}) = {math.sqrt(float(S[h])):.3f}")
        lignes = table(cs)
        B["decades"][h] = lignes
        K = max(max(abs(l["haut"]), abs(l["bas"])) for l in lignes)
        Kx = next(l["x_haut"] if abs(l["haut"]) == K else l["x_bas"] for l in lignes if max(abs(l["haut"]), abs(l["bas"])) == K)
        # la phrase audacieuse de constante 2 : son dernier échec
        dernier = B["petits"][h]["audacieuse_dernier_echec"]
        for v in cs:
            for nn, x in ((v["nmax"], v["xnmax"]), (v["nmin"], v["xnmin"])):
                if abs(nn) > 2 and x > dernier:
                    dernier = x
        B["prudente"][h].update({"K_observe": K, "K_x": Kx, "K_en_unites_de_Poisson": K / math.sqrt(float(S[h])), "audacieuse_dernier_echec_connu": dernier})
        dit(f"   de 10 000 à {X:.0e}, |n_{h}(x)| ne dépasse jamais {K:.4f} (en x = {Kx}), soit {K / math.sqrt(float(S[h])):.2f} fois racine(S_{h}) ;"
            f" la barre de 2 est franchie pour la dernière fois, dans ce qu'on a vu, près de x = {dernier}")
        B["courbe"][h] = courbe(cs)
    # les trois écarts bougent-ils ensemble ? (fins de case, au-delà de 10^6)
    fin = {h: {v["b"]: n(v["fin"], v["xfin"]) for v in cases[str(h)]} for h in ECARTS}
    communs = [b for b in fin[2] if b in fin[4] and b in fin[6] and b >= 2 * PAR_DECADE]

    def corr(u, v):
        mu, mv = sum(u) / len(u), sum(v) / len(v)
        return sum((a - mu) * (b - mv) for a, b in zip(u, v)) / math.sqrt(sum((a - mu) ** 2 for a in u) * sum((b - mv) ** 2 for b in v))
    B["correlations"] = {"2-4": corr([fin[2][b] for b in communs], [fin[4][b] for b in communs]), "2-6": corr([fin[2][b] for b in communs], [fin[6][b] for b in communs]),
                         "4-6": corr([fin[4][b] for b in communs], [fin[6][b] for b in communs]), "cases": len(communs)}
    dit(f"   les trois écarts bougent-ils ensemble ? corrélation des fins de case au-delà de 10^6 ({len(communs)} cases, qui ne sont pas indépendantes) :"
        f" jumeaux-cousins {B['correlations']['2-4']:+.2f}, jumeaux-écart 6 {B['correlations']['2-6']:+.2f}, cousins-écart 6 {B['correlations']['4-6']:+.2f}")

    # ------ les paires où D_h frôle zéro : le signe refait avec trente chiffres (fichiers écrits par phrase_ecarts_pres.c)
    exact = {"seuil": None, "morceaux": 0, "paires": {h: 0 for h in ECARTS}, "pire_ecart": 0.0, "plus_pres": None, "tendus": []}
    relus = {}
    if nom_pres:
        cle = None
        for ligne in open(nom_pres, encoding="utf-8"):
            t = ligne.split()
            if t[0] == "#":
                cle = (int(t[2]), int(t[4])); relus[cle] = {"seuil": float(t[6]), "ev": [], "fini": False}
            elif t[0] == "pres":
                relus[cle]["ev"].append((int(t[1]), int(t[2]), int(t[3]), float(t[4]), float(t[5])))
            elif t[0] == "fini":
                relus[cle]["fini"] = True
    par_bornes = {(m["A"], m["B"]): m for m in morceaux}
    for cle, r in sorted(relus.items()):
        m = par_bornes[cle]; assert r["fini"]
        exact["seuil"] = r["seuil"]; exact["morceaux"] += 1
        for h in ECARTS:                                          # le fichier dit bien la même chose que la sortie du crible
            ev = [min(abs(e[3]), abs(e[4])) for e in r["ev"] if e[0] == h]
            if m["fin"][h]["pres"] < r["seuil"]:
                assert ev and abs(min(ev) - m["fin"][h]["pres"]) <= 1e-3 * m["fin"][h]["pres"], (cle, h)
            else:
                assert not ev, (cle, h)
        for h, q, K, Dg, Dp in r["ev"]:
            vrai = K - S[h] * Li2(q)                              # D_h(q), la paire comptée, avec 60 chiffres
            assert signe(vrai) == signe(Dp) and signe(vrai - 1) == signe(Dg), (cle, h, q)
            exact["paires"][h] += 1
            exact["pire_ecart"] = max(exact["pire_ecart"], abs(float(vrai) - Dp))
            v = min(abs(float(vrai)), abs(float(vrai - 1)))
            if exact["plus_pres"] is None or v < exact["plus_pres"]["distance"]:
                exact["plus_pres"] = {"h": h, "q": q, "distance": v, "crible": Dp if abs(Dp) < abs(Dg) else Dg}
    for m, h in tendus:
        assert (m["A"], m["B"]) in relus, ("morceau à repasser avec phrase_ecarts_pres.c", m["A"], m["B"], h, m["fin"][h]["pres"], float(S[h]) * m["ecart_I"])
        exact["tendus"].append({"A": m["A"], "B": m["B"], "h": h, "pres": m["fin"][h]["pres"], "precision": float(S[h]) * m["ecart_I"]})
    exact["relus"] = [list(c) for c in sorted(relus)]
    ailleurs = [(m["fin"][h]["pres"], m["fin"][h]["pres"] / (float(S[h]) * m["ecart_I"])) for m in morceaux if (m["A"], m["B"]) not in relus for h in ECARTS]
    exact["pres_ailleurs"], exact["marge_ailleurs"] = min(v for v, r in ailleurs), min(r for v, r in ailleurs)
    exact["passages_par_zero_dans_un_morceau"] = max(m["fin"][h]["nA"] for m in morceaux for h in ECARTS)
    exact["passages_par_morceau"] = {h: max(({"n": m["fin"][h]["nA"], "A": m["A"], "B": m["B"]} for m in morceaux), key=lambda d: d["n"]) for h in ECARTS}
    assert exact["marge_ailleurs"] > 3

    # ------ 5. les changements de signe
    dit("\n5. LES CHANGEMENTS DE SIGNE de D_h (lu juste après chaque paire, comme M. Wolf, arXiv:1107.2809)")
    lX2 = math.log(X) - math.log(2)
    B["signes"] = {"premier": premier, "total": {h: tot["nA"][h] for h in ECARTS}, "avant_la_paire": {h: tot["nB"][h] for h in ECARTS}, "montees": {h: tot["nC"][h] for h in ECARTS},
                   "part_du_temps_positif": {h: tot["haut"][h] / lX2 for h in ECARTS}, "au_plus_pres_de_zero": pres, "controle_exact": exact, "wolf": [],
                   "jalons": [{"x": x, "nA": J[x]["nA"], "positif": {h: J[x]["haut"][h] / (math.log(x) - math.log(2)) for h in ECARTS}} for x in sorted(J)]}
    for h in ECARTS:
        if not premier[h]:
            dit(f"   {NOM[h]:8s} : D_{h} n'est positif après aucune paire jusqu'à {X:.0e}")
            continue
        dit(f"   {NOM[h]:8s} : D_{h} devient positif pour la première fois après la paire ({premier[h] - h}, {premier[h]}) ; {tot['nA'][h]} changements de signe jusqu'à {X:.0e}"
            f" ({tot['nB'][h]} si on lit D avant de compter la paire ; {tot['nC'][h]} paires font passer D de négatif à positif) ;")
        th = [t for t in exact["tendus"] if t["h"] == h]
        dit(f"              D_{h} > 0 pendant {100 * tot['haut'][h] / lX2:.1f} % du temps (mesuré en ln x, de 2 à {X:.0e}) ; aux paires, D_{h} n'est jamais passé à moins de {pres[h]:.1e} de zéro"
            + (f" : aucun signe ne tient à l'arrondi (l'intégrale est juste à {float(S[h]) * pire_ecart:.0e} près, une fois multipliée par S_{h})" if not th else
               f" ; c'est moins que trois fois la précision de l'intégrale ({float(S[h]) * pire_ecart:.0e}, une fois multipliée par S_{h}) dans {len(th)} morceau(x) : le signe y est refait à part (ci-dessous)"))
    if exact["morceaux"]:
        np_ = sum(exact["paires"].values()); pp = exact["plus_pres"]
        dit(f"   contrôle exact : {exact['morceaux']} morceaux ont été criblés par phrase_ecarts_pres.c (même sortie, octet pour octet), qui note chaque paire où |D_h| < {exact['seuil']:.0e} ;")
        dit(f"              {np_} paires notées (" + ", ".join(f"{NOM[h]} {exact['paires'][h]}" for h in ECARTS) + f"), D_h refait avec 60 chiffres : chaque signe est confirmé ; entre le crible et le calcul exact, {exact['pire_ecart']:.1e} au pire")
        if pp:
            dit(f"              le passage le plus serré : écart {pp['h']}, paire finissant en {pp['q']}, à {pp['distance']:.2e} de zéro (le crible disait {abs(pp['crible']):.2e})")
    dit("   jumeaux, jusqu'à 2^n :      n     ici   Wolf (intégrale par morceaux ; entre parenthèses, sa seconde colonne, par une série, « plus précise » selon lui)")
    for e in sorted(WOLF):
        if 2 ** e <= X:
            ici = J[2 ** e]["nA"][2]
            B["signes"]["wolf"].append({"n": e, "ici": ici, "wolf": WOLF[e], "wolf_serie": WOLF_SERIE.get(e)})
            dit(f"                              {e:3d} {ici:7d} {WOLF[e]:6d}" + (f"   (sa seconde colonne : {WOLF_SERIE[e]})" if e in WOLF_SERIE else "") + ("" if ici == WOLF[e] else "   <-- différent"))
    B["signes"]["wolf_identiques"] = sum(w["ici"] == w["wolf"] for w in B["signes"]["wolf"])

    # ------ 6. les courses
    dit("\n6. LES COURSES (des entiers, aucune intégrale)")
    B["courses"] = {}
    for c, nom, var in (("R", "R(x) = pi_2(x) - pi_4(x), les jumeaux contre les cousins", float(S[2] + S[4])), ("T", "T(x) = pi_6(x) - pi_2(x) - pi_4(x), l'écart 6 contre les deux autres réunis", float(S[2] + S[4] + S[6]))):
        cs = cases[c]
        assert all(max(abs(v["max"]), abs(v["min"])) < 0.99 * math.sqrt(debut(v["b"])) for v in cs)
        pire = pire_rapport(cs)
        pire = (pire[0], pire[1], round(pire[2]))
        dit(f"   {nom}")
        dit(f"   |{c}(x)| <= racine(x) tient pour chaque x jusqu'à {X:.0e} ; au-delà de 10 000, jamais plus tendue qu'en x = {pire[1]} : {c} = {pire[2]:+d}, soit {100 * pire[0]:.1f} % de racine(x)")
        lignes = table(cs)
        K = max(max(abs(l["haut"]), abs(l["bas"])) for l in lignes)
        l2, lX = math.log(2), math.log(X)
        pos, neg = tot["pos" + c], tot["neg" + c]
        B["courses"][c] = {"pire_x": pire[1], "pire_rapport": pire[0], "pire": pire[2], "decades": lignes, "K_observe": K, "poisson": math.sqrt(var), "valeur_X": morceaux[-1]["course"][c]["valeur"],
                           "changements_de_meneur": tot["mene" + c], "egalites": tot["egal" + c], "part_du_temps_positif": pos / (lX - l2), "part_du_temps_negatif": neg / (lX - l2),
                           "courbe": courbe(cs),
                           "jalons": [{"x": x, "mene": J[x]["mene" + c], "egal": J[x]["egal" + c], "pos": J[x]["pos" + c] / (math.log(x) - l2), "neg": J[x]["neg" + c] / (math.log(x) - l2)} for x in sorted(J)]}
        dit(f"   à sa vraie échelle, |{c}(x)| ln x / racine(x) ne dépasse jamais {K:.4f} de 10 000 à {X:.0e} ; si les comptes étaient des tirages de Poisson indépendants, son écart-type serait {math.sqrt(var):.3f}")
        dit(f"   en x = {X:.0e} : {c} = {morceaux[-1]['course'][c]['valeur']:+d} ; {tot['mene' + c]} changements de meneur et {tot['egal' + c]} égalités depuis le début ;")
        dit(f"   part du temps (mesuré en ln x, de 2 à {X:.0e}) : {c} > 0 pendant {100 * pos / (lX - l2):.1f} %, {c} < 0 pendant {100 * neg / (lX - l2):.1f} %")

    # ------ 7. plus loin : les comptes publiés
    dit("\n7. PLUS LOIN, EN QUELQUES POINTS : les comptes publiés (OEIS A007508, A080840, A080841)")
    dit("   x        D_2 / racine    n_2       D_4 / racine    n_4       D_6 / racine    n_6        R / racine   R ln x / racine     T / racine   T ln x / racine")
    B["oeis"] = []
    for e in range(4, 20):
        x = 10 ** e
        L, r, lx = Li2(x), math.sqrt(x), math.log(x)
        k = {h: OEIS[h][e - 1] for h in ECARTS}
        D = {h: float(k[h] - S[h] * L) for h in ECARTS}
        R, T = k[2] - k[4], k[6] - k[2] - k[4]
        B["oeis"].append({"n": e, "k": k, "D": D, "n1": {h: D[h] / r for h in ECARTS}, "n2": {h: D[h] * lx / r for h in ECARTS}, "R": R, "T": T, "R1": R / r, "R2": R * lx / r, "T1": T / r, "T2": T * lx / r})
        dit(f"   10^{e:<2d}    {D[2] / r:+.5f}    {D[2] * lx / r:+.3f}      {D[4] / r:+.5f}    {D[4] * lx / r:+.3f}      {D[6] / r:+.5f}    {D[6] * lx / r:+.3f}       {R / r:+.5f}     {R * lx / r:+.3f}          {T / r:+.5f}     {T * lx / r:+.3f}")
    loin = [o for o in B["oeis"] if o["n"] > nX]
    assert all(abs(o["n1"][h]) < 1 for o in loin for h in ECARTS) and all(abs(o["R1"]) < 1 and abs(o["T1"]) < 1 for o in loin)
    dit(f"   les quatre phrases prudentes tiennent en chacun de ces points ; entre eux, au-delà de {X:.0e}, personne ici n'a regardé (pour les jumeaux : voir phrase_jumeaux.py et M. Wolf).")
    if "--json" in sys.argv:
        json.dump(B, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "etat":
        if sys.argv[2] == "debut":
            print(petits(10 ** 4)[0].etat(10 ** 4))
        else:
            print(etat_fin(lire(sys.argv[2])[-1]))
    else:
        rapport()
