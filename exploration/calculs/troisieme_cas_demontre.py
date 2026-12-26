#!/usr/bin/env python3
"""troisieme_cas_demontre.py : la somme du troisième cas, démontrée dans Lean

Suite de perte_locale.py. Il lit le rapport verification/la_somme_du_troisieme_cas.md (26 décembre 2026), la marche à
suivre verification/la_somme_du_troisieme_cas_pour_claude_code.md, le fichier lean/SommePremiers.lean, et
somme_troisieme_cas.txt (la sortie de somme_troisieme_cas.c). Il fait cinq choses :
  1. il contrôle le rapport et le fichier Lean publié : verdicts, axiomes, empreinte, aucun raccourci, Mathlib seul ;
  2. il vérifie que les dix énoncés sont ceux de la marche à suivre, au caractère près, et relève quelle preuve cite laquelle ;
  3. il contrôle la partie neuve du second fichier : l'énoncé P3 tel qu'il était donné, et ce que sa preuve cite ;
  4. il refait sur des nombres les essais annoncés dans la marche à suivre, énoncé par énoncé ;
  5. il compare la borne démontrée à la somme calculée, et dit ce qu'elle donne aux tailles de la preuve.

usage : python troisieme_cas_demontre.py [--json sortie.json]        (quelques secondes)
La sortie publiée est troisieme_cas_demontre.txt.

HONNÊTETÉ. Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport, tel quel. Le second fichier n'est pas
reconstitué en entier : son empreinte est celle que le rapport donne. Le point 4 est un essai sur des nombres, le point 5
une estimation. Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, re, json, math, random, hashlib
from fractions import Fraction as Fr

ICI = os.path.dirname(os.path.abspath(__file__))
fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",").replace("-", "−")
mil = lambda v: f"{v:,}".replace(",", " ")

EMPREINTE = "ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b"
EMPREINTE2 = "2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251"
TROIS = "depends on axioms: [propext, Classical.choice, Quot.sound]"
DEUX = "depends on axioms: [propext, Quot.sound]"
ENONCES = [("K1", "Tchebychev", "tchebychev"), ("K2", "UnBloc", "un_bloc"), ("K3", "DesBlocs", "des_blocs"),
           ("K4", "InversesDansUnIntervalle", "inverses_dans_un_intervalle"), ("K5", "LogsJusquA", "logs_jusqu_a"),
           ("K6", "UnTerme", "un_terme"), ("M", "SommeSurUnIntervalle", "somme_sur_un_intervalle"),
           ("N1", "DeuxBornes", "deux_bornes"), ("N2", "BorneDuHaut", "borne_du_haut"), ("R1", "CompteFinal", "compte_final")]
PHRASES = [
    "Les dix énoncés (K1 à K6, M, N1, N2, R1) sont **démontrés, sans aucune adaptation d'énoncé**, et sans lemme d'appoint.",
    "**P3 (`somme_du_troisieme_cas`) est démontré sans hypothèse**, tel qu'il était donné",
    "`<volume>/appoint/perte/SommePremiers.lean` : **228 lignes, 9992 octets**, sha256 `" + EMPREINTE + "`.",
    "`<volume>/appoint/perte/Perte3.lean` : **324 lignes, 14798 octets**, sha256 `" + EMPREINTE2 + "`.",
    "**Lignes 226 à 274 : les lignes 198 à 246 de `Perte.lean`, recopiées sans y toucher**",
    "**Lignes 7 à 219 : le premier fichier, de `namespace SommePremiers` à `end SommePremiers`**",
    "'Perte.somme_du_troisieme_cas' " + TROIS,
    "'SommePremiers.borne_du_haut' " + DEUX,
]
P3 = """def SommeDuTroisiemeCas : Prop :=
  ∀ (h b : ℕ) (T : Finset ℕ), 20 ≤ h → 9801 * h ^ 6 ≤ b →
    (∀ l ∈ T, l.Prime ∧ h / 5 ≤ lambdaLoss h b l ∧ lambdaLoss h b l < h ^ 3) →
    ∑ l ∈ T, ((2 * lambdaLoss h b l + 3 : ℕ) : ℝ) * Real.log l ≤ 100 * b * Real.log h"""


def sans_les_commentaires(texte):
    """le texte Lean sans ses commentaires : blocs /- … -/, qui s'emboîtent, puis fins de ligne après --"""
    out = []; i = 0; niveau = 0
    while i < len(texte):
        if texte.startswith("/-", i):
            niveau += 1; i += 2
        elif texte.startswith("-/", i) and niveau:
            niveau -= 1; i += 2
        else:
            if not niveau:
                out.append(texte[i])
            i += 1
    assert niveau == 0
    return re.sub(r"--[^\n]*", "", "".join(out))


def definitions(texte):
    """nom → texte de chaque « def Nom : Prop := … », jusqu'à la première ligne vide"""
    return {m.group(1): m.group(0).rstrip() for m in re.finditer(r"^def (\w+) : Prop :=\n(?:[ \t]+\S.*\n)+", texte, flags=re.M)}


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification")
    R = open(os.path.join(V, "la_somme_du_troisieme_cas.md"), encoding="utf-8").read()
    Mq = open(os.path.join(V, "la_somme_du_troisieme_cas_pour_claude_code.md"), encoding="utf-8").read()
    F = open(os.path.join(ICI, "..", "lean", "SommePremiers.lean"), encoding="utf-8").read()
    J = {}
    print("La somme du troisième cas, démontrée dans Lean")
    print("Sources : verification/la_somme_du_troisieme_cas.md, sa marche à suivre, lean/SommePremiers.lean, somme_troisieme_cas.txt.")
    print("(Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport.)")

    # ---------------------------------------------------------------- 1. le rapport et le fichier
    manque = [p for p in PHRASES if p not in R]
    assert not manque, manque
    blocs = re.findall(r"```lean\n(.*?)\n```", R, flags=re.S)
    final = [b for b in blocs if b.startswith("import Mathlib\n") and "end SommePremiers" in b]
    assert len(final) == 1 and final[0] + "\n" == F
    lignes = F.split("\n")[:-1]
    assert hashlib.sha256(F.encode("utf-8")).hexdigest() == EMPREINTE and len(lignes) == 228 and len(F.encode("utf-8")) == 9992
    nu = sans_les_commentaires(F)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", nu, flags=re.M)
    assert re.findall(r"^import .*$", F, flags=re.M) == ["import Mathlib"]
    assert not re.search(r"lambdaLoss|\bMain\b|\bLift\b|grh|Perte", nu)
    for _, _, th in ENONCES:
        assert f"#print axioms SommePremiers.{th}" in F
        assert f"'SommePremiers.{th}' " + (DEUX if th == "borne_du_haut" else TROIS) in R, th
    print("\n1. Le rapport et le fichier publié.")
    print(f"   lean/SommePremiers.lean est, caractère pour caractère, le fichier recopié dans le rapport : {len(lignes)} lignes, {mil(len(F.encode('utf-8')))} octets,")
    print("   et son empreinte sha256 est celle que le rapport donne. Il n'importe que Mathlib, ne cite aucun nom de la preuve de")
    print("   novembre, et ne contient, hors commentaires, ni « sorry », ni « axiom », ni « native_decide ».")
    print("   Lean répond pour ses dix théorèmes : [propext, Classical.choice, Quot.sound] ; pour borne_du_haut, deux axiomes")
    print("   seulement, [propext, Quot.sound]. Le rapport dit : dix énoncés démontrés, aucun adapté, aucun lemme d'appoint.")
    J["fichier"] = {"lignes": len(lignes), "octets": len(F.encode("utf-8")), "empreinte": EMPREINTE}

    # ---------------------------------------------------------------- 2. les énoncés, et qui cite qui
    donnes = definitions(re.search(r"```lean\nimport Mathlib\n(.*?)\n```", Mq, flags=re.S).group(1) + "\n")
    publies = definitions(F)
    assert list(donnes) == [e[1] for e in ENONCES] == list(publies)
    assert all(donnes[n] == publies[n] for n in donnes)
    corps = {}
    for i, (_, nom, th) in enumerate(ENONCES):
        a = F.index(f"theorem {th} : {nom} := by")
        z = F.index("/-- ", a) if "/-- " in F[a:] else F.index("end SommePremiers")
        corps[th] = F[a:z]
    cite = {th: [t for _, _, t in ENONCES if t != th and re.search(r"\b" + t + r"\b", corps[th])] for th in corps}
    ordre = [e[2] for e in ENONCES]
    assert all(ordre.index(t) < ordre.index(th) for th in cite for t in cite[th])
    assert cite["somme_sur_un_intervalle"] == ["inverses_dans_un_intervalle", "logs_jusqu_a", "un_terme"]
    assert "Chebyshev.theta_le_log4_mul_x" in corps["tchebychev"]
    print("\n2. Les dix énoncés sont ceux de la marche à suivre, au caractère près : aucun n'a été retouché.")
    print("   Qui cite qui, parmi eux :")
    for sigle, nom, th in ENONCES:
        print(f"      {sigle:<3} {th:<29} {len(corps[th].rstrip().splitlines()):>3} lignes   " + (", ".join(cite[th]) if cite[th] else "aucun des neuf autres"))
    print("   K1 vient de Mathlib : la borne de Tchebychev y est déjà (Chebyshev.theta_le_log4_mul_x). Les neuf autres s'enchaînent")
    print("   jusqu'à M, la somme sur un intervalle ; N1, N2 et R1 sont des comptes, que seul le second fichier assemble.")
    J["citations"] = cite

    # ---------------------------------------------------------------- 3. la partie neuve du second fichier
    neuve = [b for b in blocs if b.startswith("-- Partie 3 : P3.")]
    assert len(neuve) == 1
    N3 = neuve[0]
    assert P3 in N3 and P3 in Mq and "theorem somme_du_troisieme_cas : SommeDuTroisiemeCas := by" in N3
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", sans_les_commentaires(N3), flags=re.M)
    appels = [n for n in ("quotient_le_lambdaLoss", "lambdaLoss_le_quotient", "SommePremiers.deux_bornes", "SommePremiers.somme_sur_un_intervalle",
                          "SommePremiers.compte_final", "SommePremiers.borne_du_haut") if n in N3[N3.index("theorem "):]]
    assert len(appels) == 6
    print("\n3. Le second fichier, celui de P3.")
    print("   Sa partie neuve tient en 50 lignes. L'énoncé P3 y est celui des deux marches à suivre, au caractère près ; son")
    print("   théorème ne prend aucune hypothèse de plus. Sa preuve cite les deux lemmes d'appoint du 24 décembre (la valuation")
    print("   est la partie entière de 2b/l), puis N1, M, R1 et N2. Lean répond : [propext, Classical.choice, Quot.sound].")
    print("   Ce fichier importe la preuve de novembre : il n'est pas publié à part, et nous ne l'avons pas reconstitué en entier.")
    print("   Son empreinte est celle du rapport, non recalculée ici.")
    J["p3"] = {"appels": appels, "empreinte": EMPREINTE2}

    # ---------------------------------------------------------------- 4. les essais sur des nombres
    random.seed(51)
    NMAX = 2_000_000
    sv = bytearray([1]) * (NMAX + 1); sv[0] = sv[1] = 0
    for i in range(2, int(NMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    theta = [0.0] * (NMAX + 1); inv = [0.0] * (NMAX + 1)       # somme des log p, et des log p / p, pour p ≤ n
    for n in range(1, NMAX + 1):
        theta[n] = theta[n - 1] + (math.log(n) if sv[n] else 0.0); inv[n] = inv[n - 1] + (math.log(n) / n if sv[n] else 0.0)
    L4 = math.log(4); E = {}
    E["K1"] = max(theta[n] / (n * L4) for n in range(1, NMAX + 1))
    E["K2"] = max((inv[2 * a] - inv[a]) / (2 * L4) for a in range(1, NMAX // 2 + 1))
    pire = 0
    for a in list(range(1, 300)) + [random.randint(300, 10 ** 4) for _ in range(300)]:
        k = 1
        while 2 ** k * a <= NMAX:
            pire = max(pire, (inv[2 ** k * a] - inv[a]) / (2 * L4 * k)); k += 1
    E["K3"] = pire
    premiers = [n for n in range(2, 200000) if sv[n]][:12000]
    E["K4"] = E["K5"] = E["M"] = 0
    for _ in range(3000):
        A = random.randint(1, 5000); k = random.randint(0, 5); C = random.randint(A, 2 ** k * A)
        T = [p for p in premiers if A < p <= C]
        if random.random() < 0.5:
            T = [p for p in T if random.random() < 0.3]
        b = random.randint(0, 10 ** 9)
        s4 = sum(math.log(l) / l for l in T); s5 = sum(math.log(l) for l in T)
        g = sum((2 * (2 * b // l) + 3) * math.log(l) for l in T); d = 8 * L4 * k * b + 3 * L4 * C
        assert s4 <= 2 * L4 * k + 1e-12 and s5 <= C * L4 + 1e-9 and g <= d * (1 + 1e-12) + 1e-9
        if k:
            E["K4"] = max(E["K4"], s4 / (2 * L4 * k))
        E["K5"] = max(E["K5"], s5 / (C * L4)); E["M"] = max(E["M"], g / d if d else 0)
    for _ in range(100000):
        b = random.randint(0, 10 ** 12); l = random.randint(1, 10 ** 6)
        assert Fr(2 * (2 * b // l) + 3) <= Fr(4 * b, l) + 3                    # K6, après division par log l ≥ 0
    nN = 0; serre = 10 ** 9
    for h in list(range(20, 6000)) + [random.randint(6000, 10 ** 7) for _ in range(4000)]:
        n = h.bit_length() - 1                                                  # Nat.log 2 h : le plus petit n permis
        assert 2 ** n <= h < 2 ** (n + 1)
        for b in (9801 * h ** 6, 9801 * h ** 6 + 1, 9801 * h ** 6 + random.randint(0, h ** 6), 9801 * h ** 6 * random.randint(1, 1000) + random.randint(0, 10 ** 9)):
            C = 2 * b // (h // 5); A = 2 * b // h ** 3
            assert A >= 1 and C <= 2 ** (2 * n + 5) * A and 4 * C <= 2 * b
            serre = min(serre, 2 ** (2 * n + 5) * A / C); nN += 1
    E["R1"] = 0
    for _ in range(200000):
        h = random.choice((20, 21, 31, 32, 63, 64, random.randint(20, 10 ** 9)))
        n = random.randint(0, h.bit_length() - 1); b = random.choice((0, 1, random.randint(0, 10 ** 30))); C = random.randint(0, b // 2)
        g = 8 * L4 * (2 * n + 5) * b + 3 * L4 * C; d = 100 * b * math.log(h)
        assert 2 ** n <= h and 4 * C <= 2 * b and g <= d
        E["R1"] = max(E["R1"], g / d if d else 0)
    assert all(v < 1 for v in E.values()) and serre > 1
    print("\n4. Les essais sur des nombres, refaits. Le rapport est le plus grand quotient trouvé, gauche sur droite.")
    print(f"      K1   tous les n jusqu'à {mil(NMAX)}                                   {fr(E['K1'], 2)}")
    print(f"      K2   tous les a jusqu'à {mil(NMAX // 2)}                                   {fr(E['K2'], 2)}")
    print(f"      K3   600 valeurs de a, tous les k possibles                           {fr(E['K3'], 2)}")
    print(f"      K4, K5, M   3 000 ensembles de nombres premiers tirés au hasard       {fr(E['K4'], 2)} ; {fr(E['K5'], 2)} ; {fr(E['M'], 2)}")
    print("      K6   100 000 couples, en fractions exactes                            tient à chaque fois")
    print(f"      N1, N2   {mil(nN)} couples (h, b), b au plus juste et au-delà             le membre de droite de N1 vaut au moins {fr(serre, 2)} fois l'autre")
    print(f"      R1   200 000 tirages                                                  {fr(E['R1'], 2)}")
    print("   Ce sont les essais de la marche à suivre, refaits avec d'autres tirages. Lean a ensuite accepté les dix preuves.")
    J["essais"] = {**E, "couples": nN, "marge_N1": serre}

    # ---------------------------------------------------------------- 5. la borne démontrée et la somme calculée
    S = [dict(zip(l.split()[0::2], l.split()[1::2])) for l in open(os.path.join(ICI, "somme_troisieme_cas.txt"), encoding="utf-8") if l.startswith("h ")]
    h, b = int(S[0]["h"]), int(S[0]["b"]); S3 = sum(float(s["S3"]) for s in S); n3 = sum(int(s["troisieme_cas"]) for s in S)
    n = h.bit_length() - 1; k = 2 * n + 5; C = 2 * b // (h // 5); A = 2 * b // h ** 3
    bM = 8 * L4 * k * b + 3 * L4 * C; u = b * math.log(h)
    assert h == 20 and b == 9801 * h ** 6 and S3 <= bM <= 100 * u and C <= 2 ** k * A
    print("\n5. La borne démontrée, à côté de la somme calculée.")
    print(f"   Pour le plus petit couple permis, h = 20 et b = {mil(b)}, en unités de b·ln h :")
    print(f"      la somme calculée sur {mil(n3)} nombres premiers      {fr(S3 / u, 2)}")
    print(f"      la borne de l'énoncé M, avec k = {k} blocs                     {fr(bM / u, 1)}")
    print("      la borne de P3, que Lean a acceptée                           100")
    print("   La borne démontrée est donc large : près de dix fois la somme, à cette taille. Elle suffit pour ce qu'on lui demande.")
    lh = lambda X: 40 * X + 25
    sur = 22e6 / (11 * 100 * 40); estime = 22e6 / (11 * 8 * 40)
    print("   Aux tailles de la preuve : le troisième cas demande, par unité de rang, 11·(m/k) fois la somme des (2v + 3)·ln ℓ,")
    print("   donc au plus 1 100·(m/k)·b·ln h d'après P3, avec ln h ≤ 40·ln x + 25. La perte permise vaut au moins")
    print(f"   10⁶·(m/k)·22·b·ln b. Le rapport des deux : au moins {mil(int(sur))}·ln b/ln x avec la borne démontrée ; environ {mil(int(round(estime, -1)))}·ln b/ln x")
    print("   avec l'estimation du 25 décembre. Dans les deux cas, il grandit comme ln b/ln x : c'est ce qui compte pour l'exposant.")
    J["bornes"] = {"h": h, "b": b, "somme": S3 / u, "M": bM / u, "k": k, "facteur_demontre": sur, "facteur_estime": estime}

    print("\nCe que ça ne montre pas.")
    print("   Lean borne la somme du troisième cas, pas la comparaison entière. La minoration de la perte permise (la formule")
    print("   de Stirling pour (2b)!) et la somme des deux premiers cas ne sont pas écrites dans Lean. La suite de la chaîne, qui")
    print("   cite la perte locale, n'est pas reprise avec une perte plus petite : ce serait une autre preuve. La fenêtre de la")
    print("   chaîne ne change pas. Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
