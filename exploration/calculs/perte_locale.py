#!/usr/bin/env python3
"""perte_locale.py : la perte locale de la preuve de novembre 2026, cas par cas

Suite de pourquoi_un_demi.py. Il lit le rapport verification/la_perte_locale.md (24 décembre 2026), où Lean a relu un
lemme de la preuve, crystalline_defect_le, récrit avec une hypothèse plus faible ; le rapport verification/
les_deux_enonces.md, qui recopie la source de ce lemme ; et somme_troisieme_cas.txt, la sortie de somme_troisieme_cas.c.
Il fait six choses :
  1. il contrôle le rapport : verdicts, axiomes, et l'empreinte du fichier Lean final, reconstitué ;
  2. il compare le « témoin » du rapport à la source recopiée dans un autre rapport, ligne à ligne ;
  3. il relève ce qui change entre le témoin et l'énoncé récrit, et ce que la nouvelle hypothèse demande dans chaque cas ;
  4. il refait sur des entiers la déduction du lemme d'origine à partir du lemme récrit, et montre l'oubli de notre lecture ;
  5. il lit la somme du troisième cas, calculée sur tous les nombres premiers pour le plus petit couple permis ;
  6. il estime ce que la perte permise vaut de trop, aux tailles de la preuve, et ce que cela changerait.

usage : python perte_locale.py [--json sortie.json]        (quelques secondes)
La sortie publiée est perte_locale.txt.

HONNÊTETÉ. Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport, tel quel. Les points 4 à 6 sont des
calculs. Le point 6 est une estimation, que Lean n'a pas vue : la somme sur les nombres premiers n'est pas démontrée.
Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, re, json, math, random, hashlib

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",").replace("-", "−")
mil = lambda v: f"{v:,}".replace(",", " ")
EXP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v, n=1):
    e = math.floor(math.log10(abs(float(v)))); m = float(v) / 10 ** e
    return f"{m:.{n}f}".replace(".", ",").replace("-", "−") + "·10" + str(e).translate(EXP)


EMPREINTE = "b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c"
AXIOMES = "depends on axioms: [propext, Classical.choice, Quot.sound]"
PHRASES = [
    "**Lean l'a accepté à la première lecture, sans rien ajouter au préambule.**",
    "| P1 `defaut_cristallin_cas_par_cas` | démontré après adaptation de l'énoncé (constante du deuxième cas multipliée par 2) |",
    "| P2 `defaut_cristallin_origine` | démontré, avec la constante adaptée de P1 |",
    "| P3 `SommeDuTroisiemeCas` | non démontré ; deux lemmes d'appoint démontrés |",
    "**Ce qui n'a pas changé :** aucun des deux premiers cas n'a demandé le terme μ · v, et le quatrième cas ne se sert pas de `hy`.",
    "Son `b` est le `b + δ` de notre lemme : l'exposant qu'il donne est `10 ^ 4 * (K * (ℓ.log (2 * (b + δ)) + 1))`, et non `… ℓ.log (2 * b) …`.",
    "`<volume>/appoint/perte/Perte.lean` : **254 lignes, 17299 octets**, sha256 `" + EMPREINTE + "`.",
    "**P3 n'est pas démontré.**",
]
HY_NEUVE = """(hy : (if ℓ ≤ Q then 2 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (h ^ 3) + 1)))
  else if h ^ 3 ≤ lambdaLoss h b ℓ then
    4 * 10 ^ 4 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * (ℓ.log (2 * b) + 1)))
  else if h / 5 ≤ lambdaLoss h b ℓ then
    11 * (μ * (2 * lambdaLoss h b ℓ + 3) + finrank O L * (W + 1))
  else 0 : ℕ) ≤ y)"""
HY_ORIGINE = """(hy : (10 ^ 5 * (finrank O L * (2 * lambdaLoss h b ℓ / Q * m) +
  μ * lambdaLoss h b ℓ) : ℕ) ≤ y)"""


def nlog(l, H):
    """Nat.log l H"""
    c = 0
    while H >= l:
        H //= l; c += 1
    return c


def besoin(Q, h, mu, rang, W, l, b, v, c2=4):
    """l'hypothèse récrite : ce que y doit majorer, selon le cas ; c2 est la constante du deuxième cas, en unités de 10⁴"""
    K = 2 * v // Q
    if l <= Q:
        return 1, 2 * 10 ** 4 * (rang * (K * (nlog(l, h ** 3) + 1)))
    if h ** 3 <= v:
        return 2, c2 * 10 ** 4 * (rang * (K * (nlog(l, 2 * b) + 1)))
    if h // 5 <= v:
        return 3, 11 * (mu * (2 * v + 3) + rang * (W + 1))
    return 4, 0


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


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification")
    R = open(os.path.join(V, "la_perte_locale.md"), encoding="utf-8").read()
    J = {}
    print("La perte locale, cas par cas : ce que Lean a accepté, et ce que le calcul en tire")
    print("Sources : verification/la_perte_locale.md, verification/les_deux_enonces.md, somme_troisieme_cas.txt.")
    print("(Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport.)")

    # ---------------------------------------------------------------- 1. le rapport
    manque = [p for p in PHRASES if p not in R]
    assert not manque, manque
    blocs = re.findall(r"```lean\n(.*?)\n```", R, flags=re.S)
    final = [b for b in blocs if b.startswith("import Main\n") and "end Perte" in b]
    assert len(final) == 1
    texte = final[0] + "\n"
    lignes = texte.split("\n")[:-1]
    assert hashlib.sha256(texte.encode("utf-8")).hexdigest() == EMPREINTE and len(lignes) == 254 and len(texte.encode("utf-8")) == 17299
    sans_commentaires = sans_les_commentaires(texte)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", sans_commentaires, flags=re.M)
    assert "def SommeDuTroisiemeCas" not in sans_commentaires and "def SommeDuTroisiemeCas" in texte
    noms = ["temoin", "defaut_cristallin_cas_par_cas", "defaut_cristallin_origine", "quotient_le_lambdaLoss", "lambdaLoss_le_quotient"]
    for n in noms:
        assert f"'Perte.{n}' {AXIOMES}" in R and f"#print axioms {n}" in texte, n
    assert "'crystalline_defect_le' " + AXIOMES in R
    print("\n1. Le rapport.")
    print(f"   Le fichier Lean final, reconstitué à partir du rapport : {len(lignes)} lignes, {mil(len(texte.encode('utf-8')))} octets ; son empreinte")
    print("   sha256 est celle que le rapport donne. Hors commentaires, il ne contient ni « sorry », ni « axiom », ni « native_decide ».")
    print("   Cinq énoncés y sont démontrés, et Lean répond pour chacun : " + AXIOMES[len("depends on axioms: "):] + ".")
    print("      temoin                            le lemme d'origine, recopié : accepté à la première lecture")
    print("      defaut_cristallin_cas_par_cas     P1 : démontré, après une adaptation (une constante doublée)")
    print("      defaut_cristallin_origine         P2 : démontré à partir de P1")
    print("      quotient_le_lambdaLoss            appoint : la valuation vaut au moins la partie entière de 2b/l")
    print("      lambdaLoss_le_quotient            appoint : au troisième cas, pour b ≥ 9801·h⁶, elle vaut au plus cela")
    print("   P3, la somme du troisième cas, n'est pas démontré : son énoncé reste en commentaire.")
    J["rapport"] = {"lignes": len(lignes), "octets": len(texte.encode("utf-8")), "empreinte": EMPREINTE, "demontres": noms}

    # ---------------------------------------------------------------- 2. le témoin et la source
    D2 = open(os.path.join(V, "les_deux_enonces.md"), encoding="utf-8").read()
    i0 = D2.index("Source (énoncé et preuve, 64 lignes) :"); bloc = re.search(r"```lean\n(.*?)\n```", D2[i0:], flags=re.S).group(1)
    source = {}
    for l in bloc.split("\n"):
        m = re.match(r"\s*(\d+)  ?(.*)$", l)
        assert m, l
        source[int(m.group(1))] = m.group(2)
    assert sorted(source) == list(range(11, 75))
    def morceau(nom, suivant):
        a = next(i for i, l in enumerate(lignes) if re.match(r"(lemma|theorem) " + nom + r"\b", l))
        z = next(i for i, l in enumerate(lignes) if i > a and l.startswith(suivant))
        while lignes[z - 1].strip() == "":
            z -= 1
        return a, z
    aT, zT = morceau("temoin", "-- P1"); a1, z1 = morceau("defaut_cristallin_cas_par_cas", "-- P2"); a2, z2 = morceau("defaut_cristallin_origine", "-- P3")
    temoin = lignes[aT:zT]
    src = [source[n] for n in range(17, 75)]; src[0] = src[0].replace("lemma crystalline_defect_le ", "lemma temoin ")
    assert temoin == src, [(a, b) for a, b in zip(temoin, src) if a != b][:2]
    doc = lignes[aT - 6:aT]; assert doc == [source[n] for n in range(11, 17)]
    print("\n2. Le témoin est bien le lemme des auteurs.")
    print(f"   Les lignes 11 à 74 de la source, recopiées le 20 décembre dans un autre rapport (les_deux_enonces.md), sont celles du")
    print(f"   témoin, caractère pour caractère, au nom près : {len(temoin) + 6} lignes comparées. Lean a donc relu la preuve d'origine, dans le")
    print("   fichier d'appoint, avant de lire sa version récrite.")
    J["temoin"] = len(temoin) + 6

    # ---------------------------------------------------------------- 3. ce qui change dans P1
    P1 = "\n".join(lignes[a1:z1]); P2 = "\n".join(lignes[a2:z2]); T = "\n".join(temoin)
    assert HY_NEUVE in P1 and HY_ORIGINE in T and HY_ORIGINE in P2 and HY_ORIGINE not in P1
    enonce = lambda s: s[:s.index(":= by")]
    assert enonce(P1).replace("theorem defaut_cristallin_cas_par_cas", "lemma temoin").replace(HY_NEUVE, HY_ORIGINE) == enonce(T)
    assert enonce(P2).replace("theorem defaut_cristallin_origine", "lemma temoin") == enonce(T)
    preuve = lambda s: s[s.index(":= by") + 5:].split("\n")
    import difflib
    sm = difflib.SequenceMatcher(None, preuve(T), preuve(P1), autojunk=False)
    retire = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ("replace", "delete"))
    ajoute = sum(j2 - j1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ("replace", "insert"))
    garde = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == "equal")
    corps2 = "\n".join(preuve(P2))
    assert "defaut_cristallin_cas_par_cas" in corps2 and "crystalline_defect_le" not in corps2 and "temoin" not in corps2
    assert "μ * v" not in "\n".join(preuve(P1)) and "μ * lambdaLoss" not in "\n".join(preuve(P1))
    print("\n3. Ce qui change entre le témoin et l'énoncé récrit (P1).")
    print("   L'énoncé : le nom, le mot « theorem », et l'hypothèse hy. Tout le reste est identique, caractère pour caractère.")
    print("   L'ancienne hypothèse : y ≥ 10⁵·(rang·K·m + μ·v), pour tous les nombres premiers, avec v = lambdaLoss et K = 2v/Q.")
    print("   La nouvelle, cas par cas :")
    print("      ℓ ≤ Q                          y ≥ 2·10⁴·rang·K·(log_ℓ(h³) + 1)")
    print("      Q < ℓ et h³ ≤ v                y ≥ 4·10⁴·rang·K·(log_ℓ(2b) + 1)        (nous avions écrit 2·10⁴ : voir le point 4)")
    print("      Q < ℓ et h/5 ≤ v < h³          y ≥ 11·(μ·(2v + 3) + rang·(W + 1))")
    print("      Q < ℓ et v < h/5               rien")
    print(f"   La preuve : {garde} lignes de la preuve d'origine sont gardées telles quelles, {retire} sont remplacées par {ajoute}.")
    print("   Le terme du compte, μ·v, ne figure plus que dans le troisième cas. La preuve de P2 applique P1, et ne cite ni le")
    print("   lemme d'origine ni le témoin : le lemme des auteurs est une conséquence de l'énoncé récrit.")
    J["p1"] = {"gardees": garde, "retirees": retire, "ajoutees": ajoute}

    # ---------------------------------------------------------------- 4. la déduction, sur des entiers ; et l'oubli
    random.seed(50); cas = [0, 0, 0, 0]; pire = 0.0; essais = 0
    petits = [p for p in range(2, 120) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    while essais < 200000:
        Q = random.randint(1, 40); W = random.randint(0, 30)
        h = random.randint(10 ** 4, 10 ** 7); G = 99 * h ** 3 + random.randint(0, h ** 3); b = 99 * (G * h ** 3 + G) + random.randint(0, G)
        m_min = math.floor(2 * math.log(4 * b)) + 1; m_max = h // 99 - (Q * Q + (W + 1) * Q + Q + W)
        if m_min > m_max:
            continue
        m = random.randint(m_min, m_max); rang = random.randint(1, 10 ** 6); mu = random.randint(0, rang * m)
        quel = random.randint(1, 4)
        if quel == 1:
            cand = [p for p in petits if p <= Q]
            if not cand:
                continue
            l = random.choice(cand); v = 2 * b // l + random.randint(0, 10 ** 6)
        elif quel == 2:
            l = random.choice([p for p in petits if p > Q]); v = max(h ** 3, 2 * b // l) + random.randint(0, 10 ** 6)
        elif quel == 3:
            v = random.randint(h // 5, h ** 3 - 1); l = 2 * b // (v + 1) + 1 + random.randint(0, 5)
        else:
            v = random.randint(0, h // 5 - 1); l = 2 * b // (v + 1) + 1 + random.randint(0, 5)
        assert 2 * b < l * (v + 1)                                              # le fait Λ de la preuve
        c, n = besoin(Q, h, mu, rang, W, l, b, v)
        origine = 10 ** 5 * (rang * (2 * v // Q * m) + mu * v)
        assert c == quel and n <= origine
        cas[c - 1] += 1; essais += 1; pire = max(pire, n / origine if origine else 0)
    # l'oubli : le lemme du deuxième cas est appliqué à b + δ ; log_ℓ(2(b + δ)) peut dépasser log_ℓ(2b) de 1
    saut = 0; total = 0; exemple = None
    for l in (7, 11, 13, 101):
        for k in range(8, 14):
            b = l ** k // 2 - 3; d = 5
            total += 1
            if nlog(l, 2 * (b + d)) == nlog(l, 2 * b) + 1:
                saut += 1; exemple = exemple or (l, b, d, nlog(l, 2 * b), nlog(l, 2 * (b + d)))
            assert nlog(l, 2 * (b + d)) <= nlog(l, 2 * b) + 1 and nlog(l, 2 * (b + d)) + 1 <= 2 * (nlog(l, 2 * b) + 1)
    assert saut == total
    print("\n4. La déduction de P2, refaite sur des entiers ; et l'oubli de notre lecture.")
    print(f"   Sur {mil(essais)} jeux d'entiers qui respectent les hypothèses de taille du lemme ({mil(cas[0])}, {mil(cas[1])}, {mil(cas[2])} et {mil(cas[3])} par cas),")
    print(f"   le besoin du cas est toujours sous l'ancienne borne ; il en vaut au plus {fr(pire, 2)} fois.")
    print("   Notre marche à suivre écrivait 2·10⁴ au deuxième cas. Lean l'a refusé : le lemme de ce cas est appliqué à la fenêtre")
    print("   b + δ, et son exposant porte log_ℓ(2(b + δ)), pas log_ℓ(2b). Les deux peuvent différer de 1, dès qu'une puissance de ℓ")
    l, b, d, a0, a1_ = exemple
    print(f"   tombe entre 2b et 2(b + δ). Exemple : ℓ = {l}, b = {mil(b)}, δ = {d} : log_ℓ(2b) = {a0}, log_ℓ(2(b + δ)) = {a1_}.")
    print(f"   ({saut} exemples construits sur {total} ; dans tous, l'écart est exactement 1, et doubler la constante suffit.)")
    print("   C'est une erreur de notre lecture, sans effet sur la conclusion : le terme μ·v n'est pas revenu.")
    J["essais"] = {"tirages": essais, "par_cas": cas, "pire": pire, "exemple": exemple}

    # ---------------------------------------------------------------- 5. la somme du troisième cas
    S = [dict(zip(l.split()[0::2], l.split()[1::2])) for l in open(os.path.join(ICI, "somme_troisieme_cas.txt"), encoding="utf-8") if l.startswith("h ")]
    assert len(S) == 2 and S[0]["hi"] == S[1]["lo"] and S[0]["lo"] == "0"
    h, b = int(S[0]["h"]), int(S[0]["b"]); assert b == 9801 * h ** 6 and h == 20
    npr = sum(int(s["premiers"]) for s in S); n3 = sum(int(s["troisieme_cas"]) for s in S)
    ecarts = sum(int(s["ecarts"]) for s in S); hauts = sum(int(s["trop_hauts"]) for s in S)
    S3 = sum(float(s["S3"]) for s in S); S1 = sum(float(s["S1"]) for s in S)
    assert ecarts == 0 and hauts == 0 and int(S[1]["hi"]) == 2 * b // (h // 5) + 1
    permis = math.lgamma(2 * b + 1) + h ** 3 * sum(math.log(k) for k in range(b - 30 * h ** 3 + 1, b + 30 * h ** 3 + 1))
    coef = S3 / (b * math.log(h)); part = S1 / permis; prevu = (4 * b * math.log(5 * h * h) + 3 * 2 * b / (h // 5)) / (b * math.log(h))
    assert coef < 47 < 100 and 0.2 < part < 0.35
    print("\n5. La somme du troisième cas, pour le plus petit couple permis : h = 20, b = 9801·h⁶ = " + mil(b) + ".")
    print(f"   {mil(npr)} nombres premiers parcourus, jusqu'à {mil(int(S[1]['hi']) - 1)} ; {mil(n3)} sont du troisième cas.")
    print("   Pour chacun, la valuation est calculée sans simplification (formule de Legendre, recherche d'un multiple dans la fenêtre).")
    print(f"   Elle est égale à la partie entière de 2b/l pour tous : {ecarts} écart. C'est ce que disent les deux lemmes d'appoint.")
    print(f"   Aucun de ces nombres premiers ne dépasse 12,5·b/h : {hauts} cas. C'est le pas 3 de notre démonstration en mots.")
    print(f"   Somme des (2v + 3)·ln l : {sci(S3, 4)}, soit {fr(coef, 2)}·b·ln h. L'énoncé P3 en permet 100 ; l'estimation 4b·ln(5h²) + 3·(2b/4)")
    print(f"   en donne {fr(prevu, 2)}. À cette taille, le troisième cas porte {fr(100 * part, 1)} % de la somme des v·ln l sur tous les nombres premiers.")
    rapport_petit = 1e6 * permis / (11 * S3)
    print(f"   Pour le seul terme en λ, la perte permise vaut ici {mil(int(round(rapport_petit, -3)))} fois le besoin du troisième cas.")
    J["somme"] = {"h": h, "b": b, "premiers": npr, "troisieme_cas": n3, "ecarts": ecarts, "trop_hauts": hauts, "S3": S3, "coefficient": coef,
                  "part": part, "prevu": prevu, "rapport": rapport_petit}

    # ---------------------------------------------------------------- 6. aux tailles de la preuve
    print("\n6. Aux tailles de la preuve : une estimation, que Lean n'a pas vue.")
    print("   La perte permise, additionnée sur les nombres premiers avec le poids ln ℓ, vaut 10⁶·(m/k)·(b·ln g + ln (2b)! + …),")
    print("   où g est un produit de nombres premiers choisis par la preuve, entre b²⁰ et b²². C'est au moins 10⁶·(m/k)·22·b·ln b.")
    print("   Le besoin, d'après l'énoncé accepté : pour la ligne, de rang r, le troisième cas demande 11·(r·m/k)·(2v + 3) par nombre")
    print("   premier, soit 11·(m/k)·4b·ln(5h²) par unité de rang ; les deux premiers cas en pèsent une part de l'ordre de 1/(m·t), et les nombres")
    print("   premiers qui divisent g demandent une puissance de x, sans b (comparaison affichée par Lean le 20 décembre).")
    pts = ct.PTS; fac = []
    for p in pts:
        B, X = float(p["B"]), float(p["X"]); lh = 40 * X + 25                     # ln h₂ ≤ 40·ln x + 25
        fac.append(22e6 * B / (11 * (8 * lh + 4 * math.log(5))))
    brut = 22e6 / (11 * 8 * 40)
    print(f"   Rapport des deux : 22·10⁶·ln b / (11·(8·ln h + 6,4)), avec ln h ≤ 40·ln x + 25 : environ {mil(int(round(brut, -1)))}·ln b/ln x.")
    print(f"   Sur les {len(pts)} points de la grille : de {sci(min(fac))} à {sci(max(fac))}.")
    print("   Si la perte était définie à la hauteur du besoin, la comparaison des budgets de ligne demanderait")
    print("      m² ≤ x·(ln b)³ / (28 000·ln x), au lieu de m² ≤ x·(ln b)² / (1,9·10⁸) :")
    print("   la chaîne y gagnerait une demi-puissance de ln b. Dans l'arithmétique d'exposants de Lean, qui perd 0,1·ε sur la taille")
    print("   de f : jusqu'à ½ + 1,4·ε environ, au lieu de ½ + 0,9·ε. C'est là que cèdent, telles qu'écrites, les deux comparaisons arrondies.")
    J["tailles"] = {"facteur": brut, "min": min(fac), "max": max(fac)}

    print("\nCe que ça ne montre pas.")
    print("   Lean a accepté un lemme récrit, pas une preuve récrite : la suite de la chaîne (cinq énoncés ou définitions citent la perte locale)")
    print("   n'a pas été reprise avec une perte plus petite. La somme sur les nombres premiers est un calcul : P3 n'est pas démontré,")
    print("   et le point 6 est une estimation. La fenêtre de la chaîne ne change pas : deux autres comparaisons la tiennent à")
    print("   ½ + 0,9·ε. Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
