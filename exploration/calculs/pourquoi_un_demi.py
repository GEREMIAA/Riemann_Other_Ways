#!/usr/bin/env python3
"""pourquoi_un_demi.py : pourquoi la chaîne de la preuve de novembre 2026 a la longueur √x

Suite de poids_et_caracteres.py (notations de la preuve : en tête de chaine_tendue.py). Il ne lit que des pièces déjà
publiées dans verification/ : plan_des_auteurs.md, les_cinq_comparaisons.md, longueur_de_la_chaine.md,
d_ou_vient_le_facteur_m.md et definition_de_l_erreur.md. Et deux fichiers de données calculés pour lui :
  reste_m1_d9239.txt     tous les nombres premiers jusqu'à 10^12, pesés comme dans la preuve (reste_m1.c) ;
  zeros_L_d9239.txt      les zéros de L(s, (./9239)) jusqu'à la hauteur 200 et ceux de zêta jusqu'à 400 (zeros_L_reel.py).
Il fait sept choses :
  1. il vérifie que chaque ligne de Lean citée figure mot pour mot dans le rapport nommé ;
  2. le bras de levier : la longueur m de la chaîne multiplie le reste par définition, et le niveau N paie le reste ;
  3. l'étau : les deux bornes que la preuve serre l'une contre l'autre, ce qui en sort, et sa marge ;
  4. d'où vient x : la coupure des nombres premiers est le rapport de deux grandeurs de la preuve ;
  5. le reste R_1(x) de la preuve, mesuré sur les nombres premiers jusqu'à 10^12, sans rien régler ;
  6. le même, recalculé à partir des zéros de deux fonctions : les ondes ;
  7. la fenêtre laissée à la longueur de la chaîne, avec un troisième bord : ce que les ondes interdisent.

usage : python pourquoi_un_demi.py [--json sortie.json]        (une vingtaine de secondes)
La sortie publiée est pourquoi_un_demi.txt.

HONNÊTETÉ. Ce programme ne revérifie pas la preuve : il n'y a pas de Lean ici. Les points 2 à 4 sont une lecture
d'énoncés et de preuves que Lean a acceptés, refaite sur des nombres ; ce n'est pas l'explication d'un mathématicien.
Les points 5 et 6 sont des calculs en virgule flottante, sans encadrement démontré. Le point 7 s'appuie sur un
raisonnement classique qui n'est pas formalisé ici. Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, json, math, random, bisect
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct

getcontext().prec = 40
fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",").replace("-", "−")
sg = lambda v, n=3: ("+" if float(v) >= 0 else "") + fr(v, n)
mil = lambda v: f"{v:,}".replace(",", " ")
EXP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v, n=1):
    e = math.floor(math.log10(abs(float(v)))); m = float(v) / 10 ** e
    return f"{m:.{n}f}".replace(".", ",").replace("-", "−") + "·10" + str(e).translate(EXP)


def dix(x):
    """10ⁿ si x est une puissance de dix, 1,2·10ⁿ sinon"""
    e = round(math.log10(x))
    return "10" + str(e).translate(EXP) if x == 10 ** e else sci(x)


CITATIONS = [
    ("plan_des_auteurs.md", "l'inégalité principale", "lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :="),
    ("plan_des_auteurs.md", "l'unité d'erreur", "    set L := D.logB * D.budget"),
    ("plan_des_auteurs.md", "la hauteur par forme", "    set h := D.mainHeight - D.m * D.remainder + L with def_h"),
    ("plan_des_auteurs.md", "la borne grossière", "    have crude : -h ≤ D.b ^ 2 * D.x ^ 99 := by"),
    ("plan_des_auteurs.md", "l'étau, en une ligne", "      _ ≤ d * h + (d - n) * -h + 2 * δ := (integral_forms_long i big I short).trans_eq (by ring)"),
    ("plan_des_auteurs.md", "les trois majorations", "      grw [crude, index, show d - n ≤ 4 / D.b ^ 2 * d by linarith]"),
    ("plan_des_auteurs.md", "ce qui en sort", "    calc D.m * D.remainder ≤ 4 * L + 4 * D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget := by"),
    ("plan_des_auteurs.md", "la comparaison de tailles qui conclut", "      _ ≤ _ := D.le_of_hasLogBound"),
    ("plan_des_auteurs.md", "la borne du haut : le nombre de formes", "      (1 - 4 / D.b ^ 2) * ↑D.rowDim ≤ ↑n ∧"),
    ("plan_des_auteurs.md", "la borne du haut : l'indice", "        (∃ δ ≤ 5 * ↑D.rowDim * Real.log (1 + D.b ^ 2) * D.budget, D.IndexLe y δ) ∧"),
    ("plan_des_auteurs.md", "la borne du haut : le volume", "              Real.exp (↑n * (D.mainHeight - ↑D.m * D.remainder + D.logB * D.budget))"),
    ("plan_des_auteurs.md", "la borne du bas", "  ↑D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ"),
    ("plan_des_auteurs.md", "la borne grossière, énoncé", "  |D.mainHeight| + ↑D.m * |D.remainder| ≤ D.b ^ 2 * D.x ^ 99"),
    ("plan_des_auteurs.md", "le reste", "fun {P} D => ∑ τ ∈ D.tops, (D.primeSum (↑D.a) τ - D.mainAsk)"),
    ("plan_des_auteurs.md", "la somme sur les nombres premiers", "    lambdaClass P.d 1 ν * (y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ))⁺"),
    ("plan_des_auteurs.md", "le poids nominal", "def nominalWeight (σ : D.Φ) := D.a / ite (σ ∈ D.thick) D.x D.x₁"),
    ("plan_des_auteurs.md", "le budget", "abbrev budget := D.f * D.a * D.logB ^ 3"),
    ("les_cinq_comparaisons.md", "la hauteur par ligne", "  ↑D.m * (∑ τ ∈ D.tops, (D.jetSize D.a - D.primeSum (↑D.a) τ) + ↑D.k * D.dirCost) - ↑D.tops.card * ↑D.a * Real.log ↑D.N"),
    ("les_cinq_comparaisons.md", "la hauteur principale", "fun {P} D => ↑D.m * ↑D.k * D.dirCost"),
    ("longueur_de_la_chaine.md", "le niveau paie : énoncé", "Data.heightPerRow_le {P : Parameters} (D : Data P) : D.heightPerRow ≤ D.mainHeight - ↑D.m * D.remainder + D.budget"),
    ("longueur_de_la_chaine.md", "l'excès d'un relèvement", "    have excess : D.jetSize D.a - D.mainAsk ≤ D.a * (w + G) + (1 + log D.a / 2) := by"),
    ("longueur_de_la_chaine.md", "le choix du niveau", "    have level : D.m * (w + G) - (G + 15 / 2 * D.logB) ≤"),
    ("longueur_de_la_chaine.md", "ce qui reste à payer", "      _ = _ + #D.tops * (D.m * (1 + log D.a / 2) + D.a * (G + 15 / 2 * D.logB)) := by ring"),
    ("longueur_de_la_chaine.md", "le reste, en erreurs sur les nombres premiers", "    ↑D.a * (↑D.thick.card * (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + ↑D.tops.card * primeError P.d 1 D.x₁)"),
    ("d_ou_vient_le_facteur_m.md", "la dernière ligne", "    _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp"),
    ("d_ou_vient_le_facteur_m.md", "son commentaire", "    -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`"),
    ("d_ou_vient_le_facteur_m.md", "la seconde échelle", "w : primeError P.d P.N₀ (rexp u) - ↑(towerDeg D.s) / ↑(#D.thick) * primeError P.d 1 (rexp u) ≤ rexp (-(1e6 * D.logX))"),
    ("d_ou_vient_le_facteur_m.md", "l'exposant final", "    D.logX * (8 * ε + 2⁻¹ - 1)"),
    ("definition_de_l_erreur.md", "l'erreur sur les nombres premiers", "    x := lambdaSum d M 0 x - lambdaSum d M 1 x - x.log / φ M - (logDerivMean d M 1).re"),
    ("definition_de_l_erreur.md", "le poids d'un entier", "def lambdaClass ν := @residueClass M 1 ν * (1 - chiK d ν)"),
    ("definition_de_l_erreur.md", "la constante", "  (∑ ξ, (logDeriv (entireL (quadTwist ξ d)) s - logDeriv (@entireL M _ ξ) s) - 1) / φ M"),
    ("definition_de_l_erreur.md", "la fonction rendue entière", "def entireL := ite (χ = 1) (DirichletCharacter.LFunctionTrivChar₁ N) χ.LFunction"),
    ("definition_de_l_erreur.md", "le critère", "lemma entireL_ne_zero_of_primeError_le {M} [NeZero M] {a : ZMod M} {β} (hβ : 1 / 2 < β)"),
]
D9 = 9239
GAMMA = 0.57721566490153286


def jalon(j):
    """T(j) = partie entière de 10^(j/200), en arithmétique décimale"""
    if j % 200 == 0:
        return 10 ** (j // 200)
    return int((Dc(10) ** (Dc(j) / Dc(200))).to_integral_value(rounding="ROUND_FLOOR"))


def ondes(u, zL, zZ, D0, bloc=4000):
    """√x · R_1(x) d'après les zéros, en x = e^u (u : tableau)"""
    u = np.asarray(u, dtype=float); s = np.zeros_like(u)
    aL = 2.0 / (0.25 + zL * zL); aZ = 2.0 / (0.25 + zZ * zZ)
    for i in range(0, len(u), bloc):
        v = u[i:i + bloc, None]
        s[i:i + bloc] = (np.cos(v * zZ[None, :]) * aZ[None, :]).sum(1) - (np.cos(v * zL[None, :]) * aL[None, :]).sum(1)
    petit = -D0 * np.exp(-u / 2)                                                   # le pôle en s = −1, puis les zéros triviaux
    for k in range(0, 6):
        petit = petit + np.exp(-u * (2 * k + 1.5)) / ((2 * k + 1) * (2 * k + 2))
        if k >= 1:
            petit = petit - np.exp(-u * (2 * k + 0.5)) / (2 * k * (2 * k + 1))
    return s, petit


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification")
    J = {}
    print("Pourquoi ½ : le bras de levier, l'étau, et ce que les ondes interdisent")
    print("Sources : cinq rapports déjà publiés dans verification/, et deux fichiers de données (reste_m1_d9239.txt, zeros_L_d9239.txt).")
    print("(Ce programme ne revérifie pas la preuve : il n'y a pas de Lean ici.)")

    # ---------------------------------------------------------------- 1. citations
    textes = {n: open(os.path.join(V, n), encoding="utf-8").read() for n in sorted({c[0] for c in CITATIONS})}
    manque = [c[1] for c in CITATIONS if c[2] not in textes[c[0]]]
    assert not manque, manque
    print(f"\n1. Les {len(CITATIONS)} lignes de Lean citées figurent mot pour mot dans {len(textes)} rapports publiés.")
    for nom, quoi, ligne in CITATIONS:
        print(f"   {quoi} ({nom[:-3]}) :")
        print(f"      {ligne.strip()[:150]}{' …' if len(ligne.strip()) > 150 else ''}")
    J["citations"] = len(CITATIONS)

    # ---------------------------------------------------------------- 2. le bras de levier
    print("\n2. Le bras de levier : où naît le facteur 1/m.")
    random.seed(49); q = lambda a=1, b=9: Fr(random.randint(a, 10 ** b), random.randint(1, 10 ** 6))
    n_id = 0
    for _ in range(2000):
        m, k, a = random.randint(1, 10 ** 6), random.randint(1, 10 ** 8), random.randint(1, 10 ** 9)
        nt = random.randint(1, 6); jet, U, lN, ask = q(), q(), q(), q()
        somme = [q() for _ in range(nt)]                                         # primeSum(a, τ), une valeur par « sommet » τ
        hauteur = m * (sum(jet - s for s in somme) + k * U) - nt * a * lN        # heightPerRow
        principal = m * k * U                                                    # mainHeight
        reste = sum(s - ask for s in somme)                                      # remainder
        assert hauteur == principal - m * reste + nt * (m * (jet - ask) - a * lN); n_id += 1
        # le choix du niveau : si l'excès et le niveau sont comme dans la preuve, il reste à payer au plus…
        w, G, B, la = q(), q(), q(), q(1, 3)
        jet2 = ask + a * (w + G) + (1 + la / 2) - q(0, 3)                        # excess : jet − ask ≤ a (w + G) + (1 + log a / 2)
        lN2 = m * (w + G) - (G + Fr(15, 2) * B) + q(0, 3)                        # level : log N ≥ m (w + G) − (G + 15/2 log b)
        assert nt * (m * (jet2 - ask) - a * lN2) <= nt * (m * (1 + la / 2) + a * (G + Fr(15, 2) * B))
    print("   D'après les trois définitions citées (hauteur par ligne, hauteur principale, reste), on a l'identité")
    print("      hauteur par ligne = hauteur principale − m·reste + #sommets·(m·(taille d'un jet − part attendue) − a·log N).")
    print(f"   Refaite en fractions exactes sur {mil(n_id)} tirages : elle tient à chaque fois. Lean la prouve par « simp » puis « ring ».")
    print("   Lecture : chacun des m relèvements apporte la même somme sur les nombres premiers. Le reste est donc compté m fois.")
    print("   Le niveau N est choisi pour payer m fois l'excès attendu : m·a·(w̄ + G) s'annule (« m a (w + G) cancels »).")
    print("   Il reste à payer #sommets·(m·(1 + log a / 2) + a·(G + 15/2·log b)) : vérifié sur les mêmes tirages.")
    pts = ct.PTS; Bs = [float(p["B"]) for p in pts]; Xs = [float(p["X"]) for p in pts]
    # la part en m de ce qui reste à payer : m (1 + log a / 2) contre a (G + 15/2 log b), avec a ≥ x·b, m ≤ e²·√x, G ≥ 0
    part = max((2 + X / 2 + math.log(1 + (B + X + 1) / 2)) - (B + X + math.log(7.5 * B)) for B, X in zip(Bs, Xs))
    assert part < -1e20
    print(f"   Dans ce reste à payer, le terme en m pèse au plus e^({sci(part)}) fois le terme en a, sur les {len(pts)} points de la grille :")
    print("   rien. Il ne compterait que pour une chaîne presque aussi longue que a, c'est-à-dire x·b.")
    J["levier"] = {"tirages": n_id, "part_m": part}

    # ---------------------------------------------------------------- 3. l'étau
    print("\n3. L'étau : deux bornes sur le même volume.")
    n_et, serre = 0, 0
    for _ in range(20000):
        d = random.randint(2, 10 ** 6); b2 = Fr(random.randint(5, 10 ** 6)); x99 = q(1, 6); L = q(1, 6); bud = q(1, 6); lb = q(1, 3)
        n = Fr(random.randint(0, 1000), 1000) * (4 / b2) * d; n = d - n                 # (1 − 4/b²)·d ≤ n ≤ d
        H = q(1, 9) * random.choice((1, -1)); delta = Fr(random.randint(0, 1000), 1000) * 5 * d * lb * bud
        # h doit vérifier −h ≤ b²·x⁹⁹, et la borne du bas : d (H − 3L) ≤ n h + 2δ. On tire h, puis m·reste = H + L − h.
        hmin = max(-b2 * x99, (d * (H - 3 * L) - 2 * delta) / n if n > 0 else -b2 * x99)
        h = hmin + (0 if random.random() < 0.2 else q(0, 6)); mr = H + L - h
        assert -h <= b2 * x99 and d * (H - 3 * L) <= n * h + 2 * delta
        borne = 4 * L + 4 * x99 + 10 * lb * bud
        assert mr <= borne; n_et += 1; serre += (mr == borne)
    # le cas d'égalité : n = (1 − 4/b²) d, δ maximal, h = −b² x⁹⁹
    d, b2, x99, L, bud, lb = 1000, Fr(100), Fr(7), Fr(3), Fr(5), Fr(2)
    n = (1 - 4 / b2) * d; delta = 5 * d * lb * bud; h = -b2 * x99; H = (n * h + 2 * delta) / d + 3 * L
    assert H + L - h == 4 * L + 4 * x99 + 10 * lb * bud
    print("   Borne du haut (théorèmes A et B, et le choix du niveau) : il existe n formes indépendantes, n ≥ (1 − 4/b²)·D,")
    print("      d'indice au plus 5·D·log(1 + b²)·budget, dont le volume, au carré, vaut au plus exp(n·h), où h = principal − m·reste + L.")
    print("   Borne du bas (théorème C) : pour une telle famille, D·(principal − 3L) ≤ n·h + 2·indice.")
    print("   Le terme principal s'annule, et il sort : m·reste ≤ 4·L + 4·x⁹⁹ + 10·log(1 + b²)·budget.")
    print(f"   Refait en fractions exactes sur {mil(n_et)} tirages qui respectent les hypothèses : la conclusion tient à chaque fois,")
    print("   et un cas construit à la main l'atteint exactement : rien n'est perdu dans cette déduction.")
    print("   Avec L = log b · budget et log(1 + b²) ≈ 2·log b, cela fait 24·log b·budget : 4 pour les longueurs et le volume,")
    print("   20 pour l'indice. La preuve l'arrondit à (log b)²·budget.")
    marges = []
    for p in pts:
        B, X = float(p["B"]), float(p["X"])
        # (4 L + 4 x⁹⁹ + 10 log(1+b²) budget) / ((log b)² budget), avec budget ≥ e^(11X)·e^(B+X)·B³ : le terme en x⁹⁹ est nul à la précision de la machine
        assert 99 * X - (12 * X + B) < -1e20
        marges.append((4 * B + 20 * B) / (B * B))
    print(f"   Sur les {len(pts)} points de la grille, le petit côté vaut de {sci(min(marges))} à {sci(max(marges))} fois le grand :")
    print("   la marge est log b / 24. En exposant de x : un ε entier, puisque log b = x^ε.")
    print("   Les erreurs de l'étau ne dépendent pas de m. Divisées par m, puis par a·#places épaisses, elles donnent la dernière ligne :")
    print("      erreur sur les nombres premiers ≤ f·(log b)⁵ / (m·#places épaisses), plus un terme négligeable.")
    J["etau"] = {"tirages": n_et, "egalites": serre, "marge_min": min(marges), "marge_max": max(marges)}

    # ---------------------------------------------------------------- 4. d'où vient x
    print("\n4. D'où vient x : la coupure des nombres premiers.")
    n_x = 0
    for _ in range(300):
        a = random.randint(50, 400); x = Fr(random.randint(2, a), 1) + Fr(random.randint(0, 9), 10); lam = [Fr(random.randint(0, 5)) for _ in range(a + 1)]
        w = Fr(a) / x                                                             # le poids nominal a/x
        gauche = sum(lam[nu] * max(Fr(a, nu) - w, 0) for nu in range(1, a + 1))   # la somme de la preuve, en y = a
        droite = a * sum(lam[nu] * (Fr(1, nu) - 1 / x) for nu in range(1, a + 1) if nu <= x)
        assert gauche == droite; n_x += 1
    print("   La somme de la preuve pèse l'entier ν par max(a/ν − poids, 0). Aux places épaisses, le poids nominal vaut a/x.")
    print("   Elle y vaut donc a fois la somme, sur les ν ≤ x, de λ(ν)·(1/ν − 1/x) : c'est la somme de l'erreur de Lean.")
    print("   (Ailleurs, le poids vaut a/x₁, et la coupure est la seconde échelle x₁.)")
    print(f"   Vérifié en fractions exactes sur {n_x} tirages. Donc x n'est pas choisi à part : x = a / poids.")
    print("   Le budget d'erreur est f·a·(log b)³ : proportionnel à a, donc à x fois le poids. Chaque relèvement coûte, lui,")
    print("   à peu près m fois f fois le poids (sections précédentes), et il y en a m. D'où m² ≤ x, aux puissances de log b près.")
    J["coupure"] = n_x

    # ---------------------------------------------------------------- 5. le reste R_1, mesuré
    print(f"\n5. Le reste R_1(x) de la preuve pour d = {mil(D9)}, mesuré sur tous les nombres premiers.")
    lignes = [l.split() for l in open(os.path.join(ICI, f"reste_m1_d{D9}.txt"), encoding="utf-8") if not l.startswith("#")]
    jmax = max(int(l[0]) for l in lignes); Ts = [jalon(j) for j in range(jmax + 1)]
    assert all(Ts[int(l[0])] == int(l[1]) for l in lignes)
    d0 = [Dc(0)] * (jmax + 1); d1 = [Dc(0)] * (jmax + 1); npr = 0; ninerte = 0
    for l in lignes:
        j = int(l[0]); d0[j] += Dc(l[2]); d1[j] += Dc(l[3]); ninerte += int(l[4]); npr += int(l[5])
    xmax = Ts[jmax]
    PI = {10 ** 6: 78498, 10 ** 9: 50847534, 10 ** 10: 455052511, 10 ** 11: 4118054813, 10 ** 12: 37607912018}
    if xmax in PI:
        assert npr == PI[xmax], npr
    # les puissances de nombres premiers : p^k, k ≥ 2 ; poids 2 ln p si p n'est pas un carré modulo d et k impair, ln d si p = d
    carres = {(a * a) % D9 for a in range(1, D9)}; rac = int(math.isqrt(xmax)) + 1
    crible = bytearray([1]) * (rac + 1); crible[0] = crible[1] = 0
    for i in range(2, int(rac ** 0.5) + 1):
        if crible[i]:
            crible[i * i::i] = bytearray(len(crible[i * i::i]))
    npuiss = 0
    for p in range(2, rac + 1):
        if not crible[p]:
            continue
        r = p % D9; w = 1 if r == 0 else (0 if r in carres else 2)
        if w == 0:
            continue
        lp = Dc(p).ln(); v = p * p; k = 2
        while v <= xmax:
            if w == 1 or k % 2 == 1:
                j = bisect.bisect_left(Ts, v); d0[j] += w * lp / v; d1[j] += w * lp; npuiss += 1
            v *= p; k += 1
    # les constantes, lues dans l'en-tête du fichier des zéros
    entete = [l for l in open(os.path.join(ICI, f"zeros_L_d{D9}.txt"), encoding="utf-8") if l.startswith("#")]
    lis = lambda cle: float(next(l for l in entete if cle in l).split("=")[-1].split()[0])
    c = lis("constante c"); D0 = lis("D(0)"); classes = round(lis("L(0)"))
    S0 = Dc(0); S1 = Dc(0); r_mes = {}
    for j in range(jmax + 1):
        S0 += d0[j]; S1 += d1[j]
        if j >= 600:
            T = Dc(Ts[j]); r_mes[j] = float((S0 - S1 / T - T.ln() - Dc(repr(c))) * T.sqrt())
    print(f"   {mil(npr)} nombres premiers jusqu'à {dix(xmax)} (le compte connu), dont {mil(ninerte)} avec un poids non nul ;")
    print(f"   {mil(npuiss)} puissances de nombres premiers ajoutées. Le nombre de classes de Q(√−{D9}) : {classes}.")
    print(f"   La constante de Lean pour le module 1 : c = L'/L(1) − γ − 1 = {fr(c, 12)}, calculée à part, non réglée.")
    print("   On pose r(x) = √x · R_1(x), aux jalons x = 10^(j/200).")
    print("   décade            r le plus bas    r le plus haut    r à la fin")
    dec = []
    for e in range(3, jmax // 200):
        vals = [r_mes[j] for j in range(200 * e, 200 * e + 201)]
        dec.append((e, min(vals), max(vals), vals[-1]))
        print(f"   10{str(e).translate(EXP)} à 10{str(e + 1).translate(EXP)}".ljust(21) + f"{sg(min(vals)):>13}{sg(max(vals)):>18}{sg(vals[-1]):>14}")
    tout = list(r_mes.values())
    print(f"   De 10³ à {dix(xmax)} : r reste entre {sg(min(tout))} et {sg(max(tout))}, pendant que √x est multiplié par {mil(round(math.sqrt(xmax / 1000)))}.")
    J["mesure"] = {"xmax": xmax, "premiers": npr, "inertes": ninerte, "puissances": npuiss, "c": c, "D0": D0, "classes": classes,
                   "decades": dec, "min": min(tout), "max": max(tout)}

    # ---------------------------------------------------------------- 6. les ondes
    print("\n6. Le même reste, recalculé à partir des zéros : une onde par zéro.")
    corps = [l.split() for l in open(os.path.join(ICI, f"zeros_L_d{D9}.txt"), encoding="utf-8") if not l.startswith("#")]
    zL = np.array([float(l[1]) for l in corps if l[0] == "L"]); zZ = np.array([float(l[1]) for l in corps if l[0] == "Z"])
    assert all(np.diff(zL) > 0) and all(np.diff(zZ) > 0) and abs(zZ[0] - 14.134725142) < 1e-8
    TL, TZ = 200.0, 400.0
    # la valeur exacte des deux sommes complètes en x = 1 : la formule explicite en x = 1 donne −c
    sZ_exact = 2 + GAMMA - math.log(4 * math.pi)                                  # somme sur les zéros de zêta de 2/(1/4 + γ²)
    F0_exact = -c + D0 + 1 - 2 * math.log(2)
    sL_exact = sZ_exact - F0_exact
    sZ = float((2 / (0.25 + zZ ** 2)).sum()); sL = float((2 / (0.25 + zL ** 2)).sum())
    qZ, qL = sZ_exact - sZ, sL_exact - sL                                         # ce que pèsent les zéros non calculés
    prevu_Z = (math.log(TZ / (2 * math.pi)) + 1) / (math.pi * TZ); prevu_L = (math.log(D9 * TL / (2 * math.pi)) + 1) / (math.pi * TL)
    assert 0 < qZ < 1.3 * prevu_Z and 0 < qL < 1.3 * prevu_L and qZ > 0.7 * prevu_Z and qL > 0.7 * prevu_L, (qZ, prevu_Z, qL, prevu_L)
    print(f"   {len(zL)} zéros de L(s, (./{D9})) jusqu'à la hauteur {TL:g}, et {len(zZ)} zéros de zêta jusqu'à {TZ:g}, tous sur la droite critique.")
    print("   Formule : √x·R_1(x) = 2·Σ_zêta cos(γ ln x)/(¼ + γ²) − 2·Σ_L cos(γ ln x)/(¼ + γ²) − D(0)/√x + des termes en x^(−3/2).")
    print("   Contrôle en x = 1, où la formule doit donner −c : les sommes complètes y valent")
    print(f"      zêta : {fr(sZ_exact, 6)} (valeur connue, 2 + γ − ln 4π) ; L : {fr(sL_exact, 6)} (tirée de c et de D(0)).")
    print(f"   Les zéros calculés en donnent {fr(sZ, 6)} et {fr(sL, 6)}. Il manque {fr(qZ, 4)} et {fr(qL, 4)} : le poids des zéros plus hauts.")
    print(f"   La densité des zéros prévoit {fr(prevu_Z, 4)} et {fr(prevu_L, 4)}. Aucun zéro ne manque donc à l'appel, à ce contrôle près.")
    js = sorted(r_mes); us = np.array([math.log(Ts[j]) for j in js])
    s, petit = ondes(us, zL, zZ, D0); r_zer = s + petit
    ecart = np.array([r_mes[j] for j in js]) - r_zer
    print("   Comparaison aux nombres premiers, jalon par jalon, sans aucun réglage :")
    print("   décade            plus grand écart    écart quadratique moyen")
    comp = []
    for e in range(3, jmax // 200):
        seg = ecart[200 * (e - 3):200 * (e - 3) + 201]
        comp.append((e, float(np.abs(seg).max()), float(np.sqrt((seg ** 2).mean()))))
        print(f"   10{str(e).translate(EXP)} à 10{str(e + 1).translate(EXP)}".ljust(21) + f"{fr(comp[-1][1], 4):>16}{fr(comp[-1][2], 4):>24}")
    emax = float(np.abs(ecart).max()); eqm = float(np.sqrt((ecart ** 2).mean())); amp = max(tout) - min(tout)
    assert emax < qZ + qL + 1e-3 and emax < 0.02 * amp
    print(f"   Plus grand écart : {fr(emax, 4)}, pour une courbe qui parcourt {fr(amp, 2)} de bas en haut ; il ne peut pas dépasser le poids")
    print(f"   des zéros non calculés, {fr(qZ + qL, 4)}. L'écart quadratique moyen vaut {fr(eqm, 4)}.")
    print("   Les nombres premiers d'un côté, les zéros de l'autre : la même courbe. Une erreur d'un cent-millième sur c")
    print(f"   la ferait dériver de {fr(1e-5 * math.sqrt(xmax), 0)} à la fin du trajet.")
    J["ondes"] = {"zeros_L": len(zL), "zeros_zeta": len(zZ), "somme_zeta": sZ_exact, "somme_L": sL_exact, "queue_zeta": qZ, "queue_L": qL,
                  "prevu_zeta": prevu_Z, "prevu_L": prevu_L, "ecart_max": emax, "ecart_qm": eqm, "amplitude": amp, "comparaison": comp,
                  "premier_zero_L": float(zL[0]), "plus_petit_ecart_L": float(np.diff(zL).min())}
    J["courbes"] = {"j": js, "mesure": [round(r_mes[j], 5) for j in js], "zeros": [round(float(v), 5) for v in r_zer]}

    # la bande ne se referme pas
    print("\n   La somme des ondes, suivie bien au-delà des nombres premiers calculés (les termes en 1/√x y sont nuls) :")
    loin = []
    for u0, u1 in ((math.log(1e3), math.log(xmax)), (math.log(xmax), 100.0), (100.0, 1000.0), (1000.0, 3000.0)):
        u = np.arange(u0, u1, 0.004); f, _ = ondes(u, zL, zZ, D0)
        loin.append((u0, u1, float(f.min()), float(f.max())))
        print(f"      ln x de {fr(u0, 1):>7} à {fr(u1, 1):>7} : de {sg(f.min(), 2)} à {sg(f.max(), 2)}")
    haut = min(l[3] for l in loin); bas = max(l[2] for l in loin)
    assert haut > 1 and bas < -1
    print(f"   Sur chacun de ces trajets elle dépasse {sg(math.floor(haut * 10) / 10, 1)} et descend sous {sg(math.ceil(bas * 10) / 10, 1)} : elle ne s'éteint pas. C'est une somme finie de")
    print("   cosinus ; elle repasse indéfiniment près de chacune de ses valeurs. Les zéros non calculés n'y changent que")
    print(f"   {fr(qZ + qL, 3)} au plus. Tant que ces zéros sont sur la droite, √x·R_1(x) ne tend donc pas vers 0.")
    J["loin"] = loin

    # ---------------------------------------------------------------- 7. la fenêtre à trois bords
    print("\n7. La fenêtre, avec un troisième bord.")
    E = 0.01
    bords = [("la dernière ligne de la preuve : la chaîne doit être assez longue", "à partir de", 0.5 - 1.8 * E, -1.8),
             ("la même, sans l'arrondi de l'inégalité principale", "à partir de", 0.5 - 2.8 * E, -2.8),
             ("trois comparaisons de la preuve : la chaîne coûte trop cher", "jusqu'à", 0.5 + 0.9 * E, 0.9),
             ("les ondes, sans l'arrondi de l'inégalité principale", "jamais au-delà de", 0.5 + 5.2 * E, 5.2),
             ("les ondes : au-delà, la dernière ligne affirmerait une chose fausse", "jamais au-delà de", 0.5 + 6.2 * E, 6.2)]
    print("   Si la chaîne avait la longueur m = x^θ, la dernière ligne donnerait R ≤ (log b)^6,2 / m = x^(6,2·ε − θ), à une constante près.")
    print("   Or √x·R repasse sans cesse au-dessus d'un niveau positif (mesuré pour le module 18 480, expliqué par les ondes pour")
    print("   le module 1). Si c'est bien le cas, il faut 6,2·ε − θ ≥ −½ : une chaîne plus longue que x^(½ + 6,2·ε) ne peut pas")
    print("   à la fois exister et passer toutes les comparaisons. L'une d'elles devait céder avant.")
    for quoi, mot, th, pente in bords:
        print(f"      {mot:>18} θ = ½ {'+' if pente > 0 else '−'} {fr(abs(pente), 1)}·ε  ({fr(th)} pour ε = 0,01) : {quoi}")
    print("   La preuve cède à ½ + 0,9·ε : bien avant le bord des ondes. Les trois bords se rejoignent en ½ quand ε tend vers 0.")
    print("   Réserve : le reste de la dernière ligne est celui du module 18 480, pas du module 1. Pour lui, le dossier n'a que")
    print("   des mesures (cinq courbes qui restent entre −0,20 et +0,25 jusqu'à 10¹⁵), pas les zéros de ses 7 680 fonctions.")
    J["fenetre"] = [{"quoi": b[0], "theta": b[2], "pente": b[3]} for b in bords]

    print("\nCe que ça ne montre pas.")
    print("   Ce n'est pas la raison profonde du ½ : c'est la place de m dans les inégalités, et une borne que la vérité impose.")
    print("   Les points 2 à 4 relisent des énoncés acceptés par Lean ; les preuves des théorèmes A, B et C ne sont pas lues.")
    print("   Le troisième bord suppose que les ondes ne s'éteignent pas : établi ici pour une somme finie et pour le module 1,")
    print("   classique au-delà, non formalisé. Un zéro placé exactement en ½ déplacerait la bande ; pour le module 1, le calcul")
    print("   n'en voit pas (L(½) n'est pas nul).")
    print("   Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
