#!/usr/bin/env python3
"""La même phrase pour les triplets et les quadruplets de nombres premiers, et la course des deux sortes de triplets.

Trois motifs, comptés par leur plus grand nombre q <= x :
   A : les triplets (p, p + 2, p + 6) ;   B : les triplets (p, p + 4, p + 6) ;   Q : les quadruplets (p, p + 2, p + 6, p + 8).
Hardy et Littlewood prévoient pour A comme pour B le compte C3 * I3(x), et pour Q le compte C4 * I4(x), où I3 et I4 sont les
intégrales de 2 à x de dt/ln³t et de dt/ln⁴t. Les phrases, de la même espèce que celle des jumeaux (un seul x les réfuterait) :

      pour tout entier x assez grand :   | compte(x) - prévision(x) |  <=  racine(x)

et une course qui n'a besoin d'aucune intégrale :   | pi_A(x) - pi_B(x) |  <=  racine(x).

Ce programme les met à l'épreuve sur TOUS les x jusqu'où le crible phrase_motifs.c est allé, puis sur les comptes publiés
(suites A055737 et A055738 de l'OEIS).

  python phrase_motifs.py etat debut > etat_a.txt                     l'état en x = 10 000, dont le crible a besoin pour démarrer
  ./phrase_motifs 10000 500000000000 phrase_motifs_morceau_a.txt etat_a.txt
  python phrase_motifs.py etat phrase_motifs_morceau_a.txt > etat_b.txt      l'état à la fin du morceau a, pour lancer le suivant
  python phrase_motifs.py phrase_motifs_morceau_a.txt phrase_motifs_morceau_b.txt [--json f.json]       le rapport

HONNÊTETÉ : rien ici ne démontre quoi que ce soit. Ce sont des phrases précises, qu'un calcul pourrait réfuter, et qui ne le sont
pas jusqu'où on a regardé.
"""
import copy
import json
import math
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
GAMMA = Decimal("0.577215664901532860606512090082402431042159335939923598805767")
C3 = Decimal("2.8582485957192204324301346607263821707663")      # (9/2) produit sur p >= 5 de p² (p - 3) / (p - 1)³
C4 = Decimal("4.1511808632374157571652855619596284117734")      # (27/2) produit sur p >= 5 de p³ (p - 4) / (p - 1)⁴
MOTIFS = ("A", "B", "Q")
S = {"A": C3, "B": C3, "Q": C4}
NOM = {"A": "triplets (p, p+2, p+6)", "B": "triplets (p, p+4, p+6)", "Q": "quadruplets"}
PUISSANCE = {"A": 1.5, "B": 1.5, "Q": 2.0}                      # la vraie échelle : D ln^k x / racine(x)
# les comptes publiés (lus le 5 décembre 2026), tous les nombres du motif sous 10^n, pour n = 1, 2, 3...
OEIS_TRIPLETS = [0, 8, 30, 112, 507, 2837, 17220, 111156, 759256, 5425573, 40174725, 305689269, 2379622234, 18887841658]       # A055737 : A et B réunis
OEIS_QUADRUPLETS = [0, 3, 6, 13, 39, 167, 900, 4769, 28389, 180530, 1209319, 8398279, 60070591, 441296837, 3314576488]          # A055738 : avec (3, 5, 7, 11), que nous ne comptons pas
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


def primitives(x):
    """des primitives de 1/ln³t et de 1/ln⁴t, en x"""
    x = Decimal(x)
    l = x.ln()
    p3 = (F(x) - x / l ** 2) / 2
    return p3, (p3 - x / l ** 3) / 3


P2 = primitives(2)


def integrales(x):
    """I3(x) et I4(x) : les intégrales de 2 à x de dt/ln³t et de dt/ln⁴t"""
    a, b = primitives(x)
    return a - P2[0], b - P2[1]


def prevision(c, x):
    i3, i4 = integrales(x)
    return S[c] * (i4 if c == "Q" else i3)


def dit(*a):
    print(*a, flush=True)


def signe(v):
    return (v > 0) - (v < 0)


def evenements(limite):
    """les nombres premiers q <= limite qui terminent un motif, avec la liste des motifs"""
    crible = bytearray([1]) * (limite + 1)
    crible[0:2] = b"\x00\x00"
    for i in range(2, int(limite ** 0.5) + 1):
        if crible[i]:
            crible[i * i::i] = bytearray(len(crible[i * i::i]))
    for q in range(11, limite + 1):
        if crible[q] and crible[q - 6]:
            ms = []
            if crible[q - 4]:
                ms.append("A")
            if crible[q - 2]:
                ms.append("B")
                if q >= 13 and crible[q - 8]:
                    ms.append("Q")
            if ms:
                yield q, ms


class Suivi:
    """Les mêmes compteurs que phrase_motifs.c, mais avec les intégrales exactes : pour les petits x et pour contrôler le crible."""

    def __init__(self):
        z = lambda v: {c: v for c in MOTIFS}
        self.k, self.qd, self.Dp, self.pA, self.nA, self.nC, self.premier = z(0), z(0), z(0.0), z(0), z(0), z(0), z(0)
        self.haut, self.tq, self.tD, self.pres = z(0.0), z(2), z(0.0), z(1e300)
        self.U = self.sU = self.meneU = self.egalU = 0
        self.posU = self.negU = 0.0
        self.lnprec = math.log(2)

    def temps(self, x):
        dl = math.log(x) - self.lnprec
        if self.U > 0:
            self.posU += dl
        elif self.U < 0:
            self.negU += dl
        self.lnprec = math.log(x)

    def au_dessus(self, c, x, d):
        if self.tD[c] > 0:
            fin = x if d >= 0 else self.tq[c] + (x - self.tq[c]) * self.tD[c] / (self.tD[c] - d)
            self.haut[c] += math.log(fin) - math.log(self.tq[c])

    def arret(self, x):
        self.temps(x)
        for c in MOTIFS:
            d = float(self.k[c] - prevision(c, x))
            self.au_dessus(c, x, d)
            self.tq[c], self.tD[c] = x, d

    def motif(self, q, ms):
        """renvoie, pour chaque motif c de ms, (D en x = q - 1, D en x = q)"""
        self.temps(q)
        out = {}
        for c in ms:
            Dg, Dm = float(self.k[c] - prevision(c, q)), float(self.k[c] - prevision(c, q - 1))
            self.k[c] += 1
            Dp = Dg + 1
            self.au_dessus(c, q, Dg)
            self.tq[c], self.tD[c] = q, Dp
            self.pres[c] = min(self.pres[c], abs(Dp), abs(Dg))
            s = signe(Dp)
            if s:
                if self.pA[c] and s != self.pA[c]:
                    self.nA[c] += 1
                self.pA[c] = s
                if s > 0 and not self.premier[c]:
                    self.premier[c] = q
            if Dg < 0 <= Dp:
                self.nC[c] += 1
            self.qd[c], self.Dp[c] = q, Dp
            out[c] = (Dm, Dp)
        Un = self.U + ("A" in ms) - ("B" in ms)
        if Un != self.U:
            if Un == 0:
                self.egalU += 1
            else:
                if self.sU and signe(Un) != self.sU:
                    self.meneU += 1
                self.sU = signe(Un)
            self.U = Un
        return out

    def etat(self, A):
        return etat_ligne(A, self.k, self.qd, self.sU)


def etat_ligne(A, k, qd, sU):
    """la ligne que lit phrase_motifs.c : A, les trois comptes, D en A, D après le dernier motif, le dernier meneur de la course"""
    D = [k[c] - prevision(c, A) for c in MOTIFS]
    Dp = [k[c] - prevision(c, qd[c]) for c in MOTIFS]
    return " ".join([str(A)] + [str(k[c]) for c in MOTIFS] + [f"{d:.12f}" for d in D] + [f"{d:.12f}" for d in Dp] + [str(sU)])


def petits(limite):
    """tous les entiers x de 2 à limite, un par un"""
    s, ev = Suivi(), dict(evenements(limite))
    D, U = {c: [] for c in MOTIFS}, []
    for x in range(2, limite + 1):
        if x in ev:
            s.motif(x, ev[x])
        i3, i4 = integrales(x)
        for c in MOTIFS:
            D[c].append(float(s.k[c] - S[c] * (i4 if c == "Q" else i3)))
        U.append(s.U)
    s.arret(limite)
    return s, D, U


def lire(nom):
    morceaux = []
    for ligne in open(nom, encoding="utf-8"):
        t = ligne.split()
        if t[0] == "#":
            m = {"A": int(t[2]), "B": int(t[4]), "mode": t[5], "etat": t[7:], "jalons": {}, "cases": {c: {} for c in ("A", "B", "Q", "U")}, "fin": {}}
            morceaux.append(m)
        elif t[0] == "jalon":
            v = t[2:]
            m["jalons"][int(t[1])] = {"k": {c: int(v[i]) for i, c in enumerate(MOTIFS)}, "nA": {c: int(v[3 + 2 * i]) for i, c in enumerate(MOTIFS)}, "nC": {c: int(v[4 + 2 * i]) for i, c in enumerate(MOTIFS)},
                                      "meneU": int(v[9]), "egalU": int(v[10]), "posU": float(v[11]), "negU": float(v[12]), "I3": Decimal(v[13]), "I4": Decimal(v[14]),
                                      "qd": {c: int(v[15 + i]) for i, c in enumerate(MOTIFS)}, "haut": {c: float(v[18 + i]) for i, c in enumerate(MOTIFS)}}
        elif t[0] == "fin":
            m["fin"][t[1]] = {"k": int(t[2]), "qd": int(t[3]), "Dp": float(t[4]), "premier": int(t[5]), "nA": int(t[6]), "nC": int(t[7]), "haut": float(t[8]), "pres": float(t[9])}
        elif t[0] == "course":
            m["course"] = {"valeur": int(t[2]), "meneur": int(t[3]), "mene": int(t[4]), "egal": int(t[5]), "pos": float(t[6]), "neg": float(t[7])}
        elif t[0] == "integrale":
            m["I3"], m["I4"] = Decimal(t[1]), Decimal(t[2])
        elif t[0] == "case":
            conv = int if t[2] == "U" else float
            m["cases"][t[2]][int(t[1])] = {"n": int(t[3]), "max": conv(t[4]), "xmax": int(t[5]), "min": conv(t[6]), "xmin": int(t[7]), "fin": conv(t[8]), "xfin": int(t[9]),
                                           "nmax": float(t[10]), "xnmax": int(t[11]), "nmin": float(t[12]), "xnmin": int(t[13])}
    return morceaux


def etat_fin(m):
    assert m["mode"] == "global"
    k0 = [int(v) for v in m["etat"][:3]]
    k = {c: k0[i] + m["fin"][c]["k"] for i, c in enumerate(MOTIFS)}
    qd = {c: m["fin"][c]["qd"] for c in MOTIFS}
    assert all(qd.values())
    return etat_ligne(m["B"], k, qd, m["course"]["meneur"])


def memes_etats(a, b):
    a, b = a.split(), b.split()
    return a[:4] == b[:4] and a[10:] == b[10:] and all(abs(float(u) - float(v)) < 2e-6 for u, v in zip(a[4:10], b[4:10]))


def rapport():
    args, nom_pres = list(sys.argv[1:]), None
    if "--pres" in args:
        i = args.index("--pres"); nom_pres = args[i + 1]; del args[i:i + 2]
    noms = [a for a in args if not a.startswith("--") and not a.endswith(".json")]
    B = {}
    LIM = 10 ** 4
    s0, D0, U0 = petits(LIM)
    assert s0.k["A"] + s0.k["B"] == OEIS_TRIPLETS[3] and s0.k["Q"] == OEIS_QUADRUPLETS[3] - 1
    dit("1. LES PETITS x, UN PAR UN (de 2 à 10 000)")
    B["petits"] = {}
    for c in MOTIFS:
        ech = [x for x, d in enumerate(D0[c], 2) if abs(d) > math.sqrt(x)]
        x0 = ech[-1] + 1
        pire = max((abs(d) / math.sqrt(x), x, d) for x, d in enumerate(D0[c], 2) if x >= x0)
        i3, i4 = integrales(11 if c != "Q" else 13)
        B["petits"][c] = {"dernier_echec": ech[-1], "nb_echecs": len(ech), "a_partir_de": x0, "pire_x": pire[1], "pire_rapport": pire[0], "pire_D": pire[2], "compte": s0.k[c],
                          "prevu_au_premier": float(S[c] * (i4 if c == "Q" else i3)), "D": [round(d, 4) for d in D0[c]]}
        dit(f"   {NOM[c]:24s} : {s0.k[c]} jusqu'à 10 000. |D(x)| <= racine(x) échoue pour {len(ech)} valeurs de x, la dernière x = {ech[-1]} ; à partir de {x0} elle tient pour chaque x.")
        dit(f"   {'':24s}   Le plus serré ensuite : x = {pire[1]}, D = {pire[2]:+.3f}, soit {100 * pire[0]:.1f} % de racine(x). L'intégrale part de 2 : elle prévoit déjà {B['petits'][c]['prevu_au_premier']:.1f} motifs quand arrive le premier.")
    ech = [x for x, v in enumerate(U0, 2) if abs(v) > math.sqrt(x)]
    pire = max((abs(v) / math.sqrt(x), x, v) for x, v in enumerate(U0, 2))
    assert not ech
    B["petits"]["U"] = {"pire_x": pire[1], "pire_rapport": pire[0], "pire": pire[2], "valeurs": U0}
    dit(f"   la course U(x) = pi_A(x) - pi_B(x) : |U(x)| <= racine(x) tient pour chaque x. Le plus serré : x = {pire[1]}, U = {pire[2]:+d}, soit {100 * pire[0]:.1f} % de racine(x)")

    morceaux = sorted((m for n in noms for m in lire(n)), key=lambda m: m["A"])
    assert morceaux[0]["A"] == LIM and all(a["B"] == b["A"] for a, b in zip(morceaux, morceaux[1:])) and all(m["mode"] == "global" for m in morceaux)
    X = morceaux[-1]["B"]
    attendu = s0.etat(LIM)
    for m in morceaux:
        assert memes_etats(" ".join([str(m["A"])] + m["etat"]), attendu), (m["A"], m["etat"], attendu)
        attendu = etat_fin(m)
    pire_ecart, J = 0.0, {}
    tot = {"k": dict(s0.k), "nA": dict(s0.nA), "nC": dict(s0.nC), "haut": dict(s0.haut), "meneU": s0.meneU, "egalU": s0.egalU, "posU": s0.posU, "negU": s0.negU}
    premier, pres = dict(s0.premier), {c: 1e300 for c in MOTIFS}
    tendus = []                                                   # (morceau, motif) : D y frôle zéro de plus près que 3 fois la précision de l'intégrale
    for m in morceaux:
        a3, a4 = integrales(m["A"])
        b3, b4 = integrales(m["B"])
        e3 = max([abs(float(j["I3"] - (integrales(x)[0] - a3))) for x, j in m["jalons"].items()] + [abs(float(m["I3"] - (b3 - a3)))])
        e4 = max([abs(float(j["I4"] - (integrales(x)[1] - a4))) for x, j in m["jalons"].items()] + [abs(float(m["I4"] - (b4 - a4)))])
        m["ecart_I"] = {"A": e3, "B": e3, "Q": e4}
        tendus += [(m, c) for c in MOTIFS if m["fin"][c]["pres"] <= 3 * float(S[c]) * m["ecart_I"][c]]
        for x, j in sorted(m["jalons"].items()):
            i3, i4 = integrales(x)
            pire_ecart = max(pire_ecart, abs(float(j["I3"] - (i3 - a3))), abs(float(j["I4"] - (i4 - a4))))
            J[x] = {c: ({h: tot[c][h] + j[c][h] for h in MOTIFS} if isinstance(tot[c], dict) else tot[c] + j[c]) for c in tot}
        i3, i4 = integrales(m["B"])
        pire_ecart = max(pire_ecart, abs(float(m["I3"] - (i3 - a3))), abs(float(m["I4"] - (i4 - a4))))
        for c in MOTIFS:
            f = m["fin"][c]
            tot["k"][c] += f["k"]
            tot["nA"][c] += f["nA"]
            tot["nC"][c] += f["nC"]
            tot["haut"][c] += f["haut"]
            pres[c] = min(pres[c], f["pres"])
            if not premier[c]:
                premier[c] = f["premier"]
        tot["meneU"] += m["course"]["mene"]
        tot["egalU"] += m["course"]["egal"]
        tot["posU"] += m["course"]["pos"]
        tot["negU"] += m["course"]["neg"]
        J[m["B"]] = copy.deepcopy(tot)
    assert pire_ecart < 1e-3
    nX = round(math.log10(X))
    assert X == 10 ** nX
    for n in range(5, nX + 1):
        assert J[10 ** n]["k"]["A"] + J[10 ** n]["k"]["B"] == OEIS_TRIPLETS[n - 1] and J[10 ** n]["k"]["Q"] == OEIS_QUADRUPLETS[n - 1] - 1, n
    dit(f"\n2. LE CRIBLE, DE 10 000 À {X:.0e}")
    dit(f"   {len(morceaux)} morceaux, chacun parti de l'état où le précédent s'arrête ; les deux intégrales suivies par le crible redonnent les formules exactes à {pire_ecart:.0e} près au pire")
    dit(f"   jusqu'à {X:.0e} : " + ", ".join(f"{tot['k'][c]} {NOM[c]}" for c in MOTIFS))
    dit(f"   aux puissances de dix, de 10^5 à 10^{nX} : le total des triplets et le compte des quadruplets sont ceux des tables publiées (A055737 ; A055738 moins un)")
    B["X"], B["comptes"], B["ecart_integrale"] = X, dict(tot["k"]), pire_ecart

    cases = {c: {} for c in ("A", "B", "Q", "U")}
    for m in morceaux:
        for c in cases:
            for b, v in m["cases"][c].items():
                if b in cases[c]:
                    u = cases[c][b]
                    for cle, xc, plus in (("max", "xmax", True), ("min", "xmin", False), ("nmax", "xnmax", True), ("nmin", "xnmin", False)):
                        if (v[cle] > u[cle]) if plus else (v[cle] < u[cle]):
                            u[cle], u[xc] = v[cle], v[xc]
                    u["fin"], u["xfin"], u["n"] = v["fin"], v["xfin"], u["n"] + v["n"]
                else:
                    cases[c][b] = dict(v)
    for c in cases:
        cases[c] = [dict(v, b=b) for b, v in sorted(cases[c].items())]
    for c in MOTIFS:
        assert sum(v["n"] for v in cases[c]) == tot["k"][c] - s0.k[c]
    debut = lambda b: 10 ** (4 + b / PAR_DECADE)

    def pire_rapport(cs, k):
        """le plus grand |valeur| / racine(x), lu au point où la valeur à sa vraie échelle est extrême dans sa case"""
        return max(max((abs(v["nmax"]) / math.log(v["xnmax"]) ** k, v["xnmax"], v["nmax"] * math.sqrt(v["xnmax"]) / math.log(v["xnmax"]) ** k),
                       (abs(v["nmin"]) / math.log(v["xnmin"]) ** k, v["xnmin"], v["nmin"] * math.sqrt(v["xnmin"]) / math.log(v["xnmin"]) ** k)) for v in cs)

    dit("\n3. LES PHRASES PRUDENTES :  |compte(x) - prévision(x)| <= racine(x)")
    B["prudente"], B["decades"], B["courbe"] = {}, {}, {}
    for c in MOTIFS:
        cs = cases[c]
        assert all(max(abs(v["max"]), abs(v["min"])) < 0.99 * math.sqrt(debut(v["b"])) for v in cs)
        pire = pire_rapport(cs, PUISSANCE[c])
        DX = float(tot["k"][c] - prevision(c, X))
        B["prudente"][c] = {"a_partir_de": B["petits"][c]["a_partir_de"], "pire_x": pire[1], "pire_rapport": pire[0], "pire_D": pire[2], "D_X": DX, "rapport_X": DX / math.sqrt(X)}
        dit(f"   {NOM[c]:24s} : tient pour tous les x de {B['petits'][c]['a_partir_de']} à {X:.0e}. Au-delà de 10 000, jamais plus tendue qu'en x = {pire[1]} : D = {pire[2]:+.1f}, soit {100 * pire[0]:.1f} % de racine(x)."
            f" En x = {X:.0e} : D = {DX:+.1f} ({100 * DX / math.sqrt(X):+.3f} %)")

    dit("\n4. L'ÉCART À SA VRAIE ÉCHELLE :  D ln^(3/2) x / racine(x) pour les triplets, D ln² x / racine(x) pour les quadruplets")
    dit("   (si les motifs tombaient au hasard avec la même densité, sa taille typique serait racine(C3) ou racine(C4))")

    def table(cs, k):
        lignes = []
        n = lambda d, x: d * math.log(x) ** k / math.sqrt(x)
        dit("   décade            le plus haut         en x =              le plus bas          en x =         taille typique (racine de la moyenne des carrés, fins de case)")
        for d in range(4, nX):
            c = [v for v in cs if d <= 4 + v["b"] / PAR_DECADE < d + 1]
            hi, lo = max(c, key=lambda v: v["nmax"]), min(c, key=lambda v: v["nmin"])
            fins = [n(v["fin"], v["xfin"]) for v in c]
            taille = math.sqrt(sum(f * f for f in fins) / len(fins))
            lignes.append({"de": 10 ** d, "haut": hi["nmax"], "x_haut": hi["xnmax"], "bas": lo["nmin"], "x_bas": lo["xnmin"], "taille": taille, "moyenne": sum(fins) / len(fins)})
            dit(f"   10^{d:<2d} à 10^{d + 1:<2d}     {hi['nmax']:+8.4f}   {hi['xnmax']:18d}      {lo['nmin']:+8.4f}   {lo['xnmin']:18d}        {taille:.3f}")
        return lignes
    courbe = lambda cs, k: [[round(math.log10(v["xfin"]), 5), round(v["nmax"], 4), round(v["nmin"], 4), round(v["fin"] * math.log(v["xfin"]) ** k / math.sqrt(v["xfin"]), 4)] for v in cs]
    for c in MOTIFS:
        dit(f"   {NOM[c]} : racine de la constante = {math.sqrt(float(S[c])):.3f}")
        B["decades"][c] = table(cases[c], PUISSANCE[c])
        B["courbe"][c] = courbe(cases[c], PUISSANCE[c])

    # ------ les motifs où D frôle zéro : le signe refait avec soixante chiffres (fichiers écrits par phrase_motifs_pres.c)
    exact = {"seuil": None, "morceaux": 0, "motifs": {c: 0 for c in MOTIFS}, "pire_ecart": 0.0, "plus_pres": None, "tendus": []}
    relus = {}
    if nom_pres:
        cle = None
        for ligne in open(nom_pres, encoding="utf-8"):
            t = ligne.split()
            if t[0] == "#":
                cle = (int(t[2]), int(t[4])); relus[cle] = {"seuil": float(t[6]), "ev": [], "fini": False}
            elif t[0] == "pres":
                relus[cle]["ev"].append((t[1], int(t[2]), int(t[3]), float(t[4]), float(t[5])))
            elif t[0] == "fini":
                relus[cle]["fini"] = True
    par_bornes = {(m["A"], m["B"]): m for m in morceaux}
    for cle, r in sorted(relus.items()):
        m = par_bornes[cle]; assert r["fini"]
        exact["seuil"] = r["seuil"]; exact["morceaux"] += 1
        for c in MOTIFS:                                          # le fichier dit bien la même chose que la sortie du crible
            ev = [min(abs(e[3]), abs(e[4])) for e in r["ev"] if e[0] == c]
            if m["fin"][c]["pres"] < r["seuil"]:
                assert ev and abs(min(ev) - m["fin"][c]["pres"]) <= 1e-3 * m["fin"][c]["pres"], (cle, c)
            else:
                assert not ev, (cle, c)
        for c, q, K, Dg, Dp in r["ev"]:
            vrai = K - prevision(c, q)                            # D en q, le motif compté, avec 60 chiffres
            assert signe(vrai) == signe(Dp) and signe(vrai - 1) == signe(Dg), (cle, c, q)
            exact["motifs"][c] += 1
            exact["pire_ecart"] = max(exact["pire_ecart"], abs(float(vrai) - Dp))
            v = min(abs(float(vrai)), abs(float(vrai - 1)))
            if exact["plus_pres"] is None or v < exact["plus_pres"]["distance"]:
                exact["plus_pres"] = {"motif": c, "q": q, "distance": v, "crible": Dp if abs(Dp) < abs(Dg) else Dg}
    for m, c in tendus:
        assert (m["A"], m["B"]) in relus, ("morceau à repasser avec phrase_motifs_pres.c", m["A"], m["B"], c, m["fin"][c]["pres"], float(S[c]) * m["ecart_I"][c])
        exact["tendus"].append({"A": m["A"], "B": m["B"], "motif": c, "pres": m["fin"][c]["pres"], "precision": float(S[c]) * m["ecart_I"][c]})
    exact["relus"] = [list(c) for c in sorted(relus)]
    ailleurs = [(m["fin"][c]["pres"], m["fin"][c]["pres"] / (float(S[c]) * m["ecart_I"][c])) for m in morceaux if (m["A"], m["B"]) not in relus for c in MOTIFS]
    exact["pres_ailleurs"], exact["marge_ailleurs"] = min(v for v, r in ailleurs), min(r for v, r in ailleurs)
    assert exact["marge_ailleurs"] > 3

    dit("\n5. LES CHANGEMENTS DE SIGNE de D (lu juste après chaque motif)")
    lX2 = math.log(X) - math.log(2)
    B["signes"] = {"premier": premier, "total": dict(tot["nA"]), "montees": dict(tot["nC"]), "part_du_temps_positif": {c: tot["haut"][c] / lX2 for c in MOTIFS}, "au_plus_pres_de_zero": pres, "controle_exact": exact}
    for c in MOTIFS:
        if not premier[c]:
            dit(f"   {NOM[c]:24s} : D n'est positif après aucun motif jusqu'à {X:.0e}")
            continue
        larg = 6 if c != "Q" else 8
        dit(f"   {NOM[c]:24s} : D devient positif pour la première fois après le motif qui finit en {premier[c]} (il commence en {premier[c] - larg}) ; {tot['nA'][c]} changements de signe jusqu'à {X:.0e} ;")
        tc = [t for t in exact["tendus"] if t["motif"] == c]
        dit(f"   {'':24s}   D > 0 pendant {100 * tot['haut'][c] / lX2:.1f} % du temps (mesuré en ln x, de 2 à {X:.0e}) ; aux motifs, D n'est jamais passé à moins de {pres[c]:.1e} de zéro"
            + (f" (l'intégrale est juste à {float(S[c]) * pire_ecart:.0e} près, une fois multipliée par la constante)" if not tc else
               f" ; c'est moins que trois fois la précision de l'intégrale ({float(S[c]) * pire_ecart:.0e}, une fois multipliée par la constante) dans {len(tc)} morceau(x) : le signe y est refait à part (ci-dessous)"))
    if exact["morceaux"]:
        nm = sum(exact["motifs"].values()); pp = exact["plus_pres"]
        dit(f"   contrôle exact : {exact['morceaux']} morceaux ont été criblés par phrase_motifs_pres.c (même sortie, octet pour octet), qui note chaque motif où |D| < {exact['seuil']:.0e} ;")
        dit(f"   {'':16s}{nm} motifs notés (" + ", ".join(f"{c} : {exact['motifs'][c]}" for c in MOTIFS) + ")" + (f", D refait avec 60 chiffres : chaque signe est confirmé ; entre le crible et le calcul exact, {exact['pire_ecart']:.1e} au pire" if nm else ""))
        if pp:
            dit(f"   {'':16s}le passage le plus serré : motif {pp['motif']}, finissant en {pp['q']}, à {pp['distance']:.2e} de zéro (le crible disait {abs(pp['crible']):.2e})")

    dit("\n6. LA COURSE DES DEUX SORTES DE TRIPLETS (des entiers, aucune intégrale) :  U(x) = pi_A(x) - pi_B(x)")
    cs = cases["U"]
    assert all(max(abs(v["max"]), abs(v["min"])) < 0.99 * math.sqrt(debut(v["b"])) for v in cs)
    pire = pire_rapport(cs, 1.5)
    pire = (pire[0], pire[1], round(pire[2]))
    dit(f"   |U(x)| <= racine(x) tient pour chaque x jusqu'à {X:.0e} ; au-delà de 10 000, jamais plus tendue qu'en x = {pire[1]} : U = {pire[2]:+d}, soit {100 * pire[0]:.2f} % de racine(x)")
    lignes = table(cs, 1.5)
    pos, neg = tot["posU"], tot["negU"]
    B["course"] = {"pire_x": pire[1], "pire_rapport": pire[0], "pire": pire[2], "decades": lignes, "poisson": math.sqrt(2 * float(C3)), "valeur_X": morceaux[-1]["course"]["valeur"],
                   "changements_de_meneur": tot["meneU"], "egalites": tot["egalU"], "part_du_temps_positif": pos / lX2, "part_du_temps_negatif": neg / lX2, "courbe": courbe(cs, 1.5)}
    dit(f"   à l'échelle ln^(3/2) x / racine(x) ; si les deux comptes étaient des tirages au hasard indépendants, la taille typique serait racine(2 C3) = {math.sqrt(2 * float(C3)):.3f}")
    dit(f"   en x = {X:.0e} : U = {morceaux[-1]['course']['valeur']:+d} ; {tot['meneU']} changements de meneur et {tot['egalU']} égalités depuis le début ;")
    dit(f"   part du temps (mesuré en ln x, de 2 à {X:.0e}) : A devant pendant {100 * pos / lX2:.1f} %, B devant pendant {100 * neg / lX2:.1f} %")

    dit("\n7. PLUS LOIN, EN QUELQUES POINTS : les comptes publiés (OEIS A055737 pour les triplets des deux sortes réunis, A055738 pour les quadruplets)")
    dit("   x        triplets A + B : D / racine     à l'échelle ln^(3/2)/racine        quadruplets : D / racine     à l'échelle ln²/racine")
    B["oeis"] = []
    for e in range(4, 16):
        x = 10 ** e
        i3, i4 = integrales(x)
        r, lx = math.sqrt(x), math.log(x)
        o = {"n": e}
        if e <= len(OEIS_TRIPLETS):
            d = float(OEIS_TRIPLETS[e - 1] - 2 * C3 * i3)
            o.update({"triplets": OEIS_TRIPLETS[e - 1], "D3": d, "D3_racine": d / r, "D3_echelle": d * lx ** 1.5 / r})
        if e <= len(OEIS_QUADRUPLETS):
            d = float(OEIS_QUADRUPLETS[e - 1] - 1 - C4 * i4)
            o.update({"quadruplets": OEIS_QUADRUPLETS[e - 1] - 1, "D4": d, "D4_racine": d / r, "D4_echelle": d * lx ** 2 / r})
        B["oeis"].append(o)
        dit(f"   10^{e:<2d}    " + (f"{o['D3_racine']:+.5f}            {o['D3_echelle']:+.3f}" if "D3" in o else " " * 31) + (f"                        {o['D4_racine']:+.5f}            {o['D4_echelle']:+.3f}" if "D4" in o else ""))
    loin = [o for o in B["oeis"] if o["n"] > nX]
    assert all(abs(o.get("D3_racine", 0)) < 2 and abs(o.get("D4_racine", 0)) < 1 for o in loin)
    dit(f"   (pour les triplets réunis, la borne est 2 racine(x) : c'est la somme de deux phrases) ; entre ces points, au-delà de {X:.0e}, personne ici n'a regardé.")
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
