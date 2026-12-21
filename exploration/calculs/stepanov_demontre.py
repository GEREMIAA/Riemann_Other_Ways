#!/usr/bin/env python3
"""stepanov_demontre.py : la borne de Stepanov acceptée par Lean : contrôle du rapport, des appuis, et ce que le théorème
dit en chiffres ; et deux énoncés de la preuve de novembre, lus en passant

Suite de cinq_pieces.py et de stepanov_plan.py (notations de la preuve : en tête de chaine_tendue.py). Il lit :
  verification/stepanov_en_lean_2.md                         le rapport : deux énoncés de la preuve de novembre, puis le
                                                             fichier Lean de 830 lignes et les réponses de Lean ;
  verification/stepanov_en_lean_2_pour_claude_code.md        la marche à suivre, pour les énoncés tels qu'ils ont été donnés ;
  verification/les_cinq_pieces.md, les_deux_enonces.md       les relevés précédents, pour les lignes qu'on rapproche ;
  lean/Stepanov.lean, lean/Stepanov2.lean                    le fichier accepté la fois d'avant, et le fichier final.
Et il fait cinq choses :
  1. il vérifie que chaque ligne citée figure mot pour mot dans le rapport nommé ;
  2. le fichier Lean : il est le texte du rapport ; ses treize énoncés sont ceux qui ont été donnés, au caractère près ;
     il ne contient aucun raccourci ; chaque preuve est aux lignes que dit le rapport ;
  3. les appuis : quelle preuve cite quelle autre, comparé au plan ; le théorème s'appuie-t-il sur tout ?
  4. les deux énoncés de la preuve de novembre : le prix d'un relèvement, et la comparaison que Lean affiche ;
  5. ce que le théorème dit en chiffres, pour le degré 3 : tous les polynômes x³ + a·x + b, pour tout nombre premier
     de 5 à 1 999, comptés un par un ; la borne démontrée ; la borne de Weil.

usage : python stepanov_demontre.py [--json sortie.json] [--court]        (une à deux minutes ; --court : p < 500)
La sortie publiée est stepanov_demontre.txt.

HONNÊTETÉ. Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici. Il contrôle que le fichier publié est
celui du rapport, et ce que dit son énoncé final. Le théorème est celui de Stepanov (1969) : il porte sur des courbes
modulo p, pas sur la fonction zêta de Riemann."""
import sys, os, re, json, math
from fractions import Fraction as Fr
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct
import second_arrondi as sa

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",")
mil = lambda v: f"{v:,}".replace(",", " ")
AXIOMES = "[propext, Classical.choice, Quot.sound]"

# (rapport, sujet, ce que c'est, la ligne)
CITATIONS = [
    ("R", "lean", "la dernière réponse de Lean sur le fichier final", "'Dossier.borne_de_stepanov' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("R", "lean", "sa durée", "duree 11.75 s"),
    ("R", "lean", "ce que le rapport dit des énoncés", "**Aucun.** Les trois définitions et les treize énoncés sont recopiés de la marche à suivre caractère pour caractère. Le programme l'a vérifié : le bloc de code de la marche à suivre figure tel quel dans le fichier final."),
    ("R", "lean", "et des énoncés non démontrés", "**Aucun.** Le théorème est donc `borne_de_stepanov : BorneDeStepanov`, sans hypothèse. `borne_de_stepanov_si` n'a pas lieu d'être."),
    ("R", "prix", "premier lemme : sa condition et sa borne (énoncé affiché par Lean)", "  [l : IsSplitLevel D.nonInducedPlaces D.N] {i : ℕ} (hi : i ≤ 2 * D.m) (k j : ℕ) (S : Finset (FinPlace D.E)) :"),
    ("R", "prix", "", "    ↑D.N ^ (2 * ↑D.f * D.b)"),
    ("R", "prix", "ses comparaisons de tailles", "@@CMP Data.norm_detCharAt_diagN_le : 0 applications, dont 0 retenues ; déclarations parcourues : 14"),
    ("R", "prix", "la dernière ligne de sa preuve : un fait sur des poids, sous la même condition", "  split <;> grw [← D.w_le_two_mul_b hi τ] <;> simp [norm_p_eq_inv, NeZero.one_le, one_le_pow₀]"),
    ("R", "prix", "second lemme : sa conclusion (énoncé affiché par Lean)", "    (Data.liftKernel ϑ j).raises 1 1 (↑D.N ^ (↑D.f * D.b))"),
    ("R", "prix", "son commentaire", "multiplies ι-gauges by at most N^{fb}. "),
    ("R", "prix", "sa seule comparaison de tailles : le petit côté", "  F  = (57 car.) 2 * ↑(numInfPlaces (P.E D.s)) * (↑(D.n D.m) * ↑(D.n D.m))"),
    ("R", "prix", "le grand côté", "  G  = (10 car.) ↑D.f * D.b"),
    ("R", "prix", "la fin de sa preuve : chaque rang est remplacé par le plus grand, puis la comparaison", "  grw [D.n_mono hj, n_mono _ hj.le]; use D.le_of_hasLogBound))"),
    ("C", "prix", "relevé précédent : le facteur d'une chaîne de paires", "    ‖ιₚ t‖ ≤ ↑D.N ^ (2 * ↑D.m * ↑D.f * D.b) ∧"),
    ("C", "prix", "relevé précédent : les deux emplois du premier lemme", "  103    simp; grw [norm_detCharAt_diagN_le, norm_detCharAt_diagN_le,"),
    ("C", "prix", "relevé précédent : la somme sur les m relèvements", "  GaugeLe (d D.m) (↑p ^ ∑ j ∈ Finset.range D.m, r j)"),
    ("P", "prix", "relevé d'avant : la perte que Lean énonce au niveau N", "  GaugeLe 1 (↑D.N ^ (3 * ↑D.m * ↑D.f * D.b)) ((Data.Bμ ϑ.toTameChar Ψ) φ)"),
]
ENONCES = [  # (numéro, nom de la phrase, nom du théorème, pas, ce qu'il dit)
    ("E1", "RegleIteree", "regle_iteree", "3", "la règle de dérivation, appliquée k fois à un terme"),
    ("E2", "DeriveeDeF", "derivee_de_F", "3", "la dérivée d'ordre k du polynôme auxiliaire F"),
    ("E3", "AuxPoints", "aux_points", "4", "sa valeur en un point"),
    ("E4", "RacinesDeF", "racines_de_F", "4", "si les Q_k sont nuls, F et ses dérivées s'annulent aux points voulus"),
    ("E5", "DegreDeLaSuite", "degre_de_la_suite", "3", "le degré après k dérivations"),
    ("E6", "DegreDeQ", "degre_de_Q", "4", "le degré de Q_k : le nombre d'équations"),
    ("E7", "Existence", "existence", "5", "plus d'inconnues que d'équations : une solution non nulle"),
    ("E8", "BlocDominant", "bloc_dominant", "6", "le degré d'une somme de blocs"),
    ("E9", "NonNul", "non_nul", "6", "F n'est pas nul"),
    ("E10", "DegreDeF", "degre_de_F", "7", "le degré de F"),
    ("E11", "UnSigne", "un_signe", "2 à 7", "pour un signe : ℓ fois le nombre de points ne dépasse pas le degré de F"),
    ("E12", "Arithmetique", "arithmetique", "5 et 7", "le choix de J et de K, et la borne qu'il donne"),
    ("E13", "Comptage", "comptage", "1", "le décompte des points de la courbe"),
    ("le théorème", "BorneDeStepanov", "borne_de_stepanov", "tous", "la borne de Stepanov"),
]
BRIQUES = ["pas_un", "pas_trois_puissances", "pas_trois_regle", "pas_quatre_fermat", "pas_quatre_multiplicite", "pas_sept_compte", "gain_de_stepanov"]
PLAN = {"derivee_de_F": {"regle_iteree"}, "aux_points": {"derivee_de_F"}, "racines_de_F": {"aux_points"}, "degre_de_Q": {"degre_de_la_suite"},
        "existence": {"degre_de_Q"}, "non_nul": {"bloc_dominant"}, "un_signe": {"racines_de_F", "existence", "non_nul", "degre_de_F", "gain_de_stepanov"},
        "borne_de_stepanov": {"un_signe", "arithmetique", "comptage"}}
INTERDITS = ["sorry", "admit", "native_decide", "unsafe", "implemented_by", "opaque", "set_option", "macro", "elab", "syntax", "notation", "instance", "attribute", "extern"]


def bloc_lean(R, repere):
    """le premier bloc ```lean qui suit le repère"""
    i = R.index(repere); i = R.index("```lean\n", i) + 8
    return R[i:R.index("\n```", i)] + "\n"


def declarations(texte):
    """[(nom, genre, première ligne, dernière ligne)] : chaque déclaration va de sa ligne « theorem » ou « def » à la dernière
    ligne non vide qui précède la déclaration, le commentaire ou la commande suivante"""
    L = texte.split("\n"); debut = re.compile(r"(theorem|noncomputable def|def) (\S+)")
    coupe = re.compile(r"(theorem |noncomputable def |def |/--|/-!|#print|#check|end )")
    out = []
    for i, l in enumerate(L):
        m = debut.match(l)
        if m:
            j = i + 1
            while j < len(L) and not coupe.match(L[j]):
                j += 1
            while not L[j - 1].strip():
                j -= 1
            out.append((m.group(2), m.group(1), i + 1, j))
    return out


def applications(R):
    """comme second_arrondi.applications, pour un relevé où la comparaison est suivie d'une ligne @@FINCMP"""
    out = []
    for b in re.split(r"^@@APP ", R, flags=re.M)[1:]:
        tete, reste = b.split("\n@@")[0].split("\n", 1); t = tete.split("\t")
        d = {"regle": t[0], "decl": t[1][len("dans "):], "retenue": t[2].endswith("oui"), "inst_m": t[3].endswith("oui"), "cite_m": t[4].endswith("oui")}
        ch = re.split(r"^  (F |G |l |l') = \((\d+) car\.\) ", reste, flags=re.M)
        for k in range(1, len(ch), 3):
            d[ch[k].strip()] = ch[k + 2].rstrip()
            assert len(d[ch[k].strip()]) == int(ch[k + 1]), (d["decl"], ch[k])            # recopié sans coupe ni retouche
        out.append(d)
    return out


def borne(p, d, l):
    """le second membre du théorème, en fraction exacte"""
    return 2 * d + Fr((d + 1) * p, l) + Fr(d * l * p, p - d - l)


def meilleure(p, d):
    """(la plus petite valeur du second membre, le ℓ qui la donne) ; le minimum est cherché autour de √((d+1)·p/d)"""
    l0 = math.isqrt((d + 1) * p // d)
    cand = [l for l in range(max(1, l0 - 3), l0 + 5) if l + d < p] or [l for l in range(1, p - d)]
    return min((borne(p, d, l), l) for l in cand)


def premiers(n):
    c = bytearray([1]) * (n + 1); c[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if c[i]:
            c[i * i::i] = bytearray(len(c[i * i::i]))
    return [i for i in range(n + 1) if c[i]]


def cubiques(p):
    """pour tout a, b modulo p : N − p pour la courbe y² = x³ + a·x + b, où N compte les couples (x, y). Rend le tableau p × p.
    N − p = somme sur x du symbole de Legendre de x³ + a·x + b : un produit de deux matrices d'entiers (exact en double précision)."""
    X = np.arange(p, dtype=np.int64); chi = -np.ones(p); chi[(X * X) % p] = 1.0; chi[0] = 0.0
    V = ((X * X % p * X % p)[None, :] + X[:, None] * X[None, :]) % p                      # V[a][x] = x³ + a·x
    H = np.bincount((X[:, None] * p + V).ravel(), minlength=p * p).reshape(p, p).astype(np.float64)   # H[a][v] = nombre de x
    M = chi[(X[:, None] + X[None, :]) % p]                                                 # M[v][b] = χ(v + b)
    return np.rint(H @ M).astype(np.int64)


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = None; court = "--court" in arg
    if "--json" in arg:
        sortie = arg[arg.index("--json") + 1]
    V = os.path.join(ICI, "..", "verification"); LN = os.path.join(ICI, "..", "lean")
    lis = lambda d, n: open(os.path.join(d, n), encoding="utf-8").read()
    RAP = {"R": lis(V, "stepanov_en_lean_2.md"), "C": lis(V, "les_cinq_pieces.md"), "P": lis(V, "les_deux_enonces.md")}
    R = RAP["R"]; MARCHE = lis(V, "stepanov_en_lean_2_pour_claude_code.md")
    S1, S2 = lis(LN, "Stepanov.lean"), lis(LN, "Stepanov2.lean")
    J = {}
    print("La borne de Stepanov acceptée par Lean : le rapport, le fichier, les appuis, et ce que le théorème dit en chiffres")
    print("Source : verification/stepanov_en_lean_2.md, deux relevés précédents, et les fichiers du dossier lean/.")
    print("(Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici.)")

    # ---------------------------------------------------------------- 1. citations
    manquantes = [c for c in CITATIONS if c[3] not in RAP[c[0]]]
    assert not manquantes, manquantes
    print(f"\n1. Les {len(CITATIONS)} lignes citées figurent mot pour mot dans les rapports nommés.")
    nomrap = {"R": "stepanov_en_lean_2.md", "C": "les_cinq_pieces.md", "P": "les_deux_enonces.md"}
    for rap, sujet, quoi, ligne in CITATIONS:
        if quoi:
            print(f"   [{nomrap[rap]}] {quoi} :")
        print(f"      {ligne.strip()[:150]}{' …' if len(ligne.strip()) > 150 else ''}")

    # ---------------------------------------------------------------- 2. le fichier Lean
    print("\n2. Le fichier Lean.")
    assert bloc_lean(R, "### 3.5 Le texte final du fichier, en entier") == S2
    lignes = S2.split("\n"); assert lignes[-1] == ""; nl = len(lignes) - 1
    assert f"`<volume>/appoint/stepanov/Stepanov2.lean`, {nl} lignes." in R
    print(f"   lean/Stepanov2.lean est, au caractère près, le texte que le rapport donne comme accepté : {nl} lignes, {mil(len(S2.encode('utf-8')))} octets.")
    donnes = re.findall(r"```lean\n(.*?)\n```", MARCHE, flags=re.S)
    assert len(donnes) == 1 and donnes[0] in S2
    nphr = len(re.findall(r"^def \w+ : Prop :=", donnes[0], flags=re.M)); nobj = len(re.findall(r"^noncomputable def ", donnes[0], flags=re.M))
    assert (nphr, nobj) == (13, 3)
    print(f"   Le bloc de la marche à suivre ({len(donnes[0].split(chr(10)))} lignes : {nobj} objets, {nphr} énoncés) y figure tel quel : aucun énoncé n'a été retouché.")
    garde = [x for x in S1.split("\n") if not x.startswith("#print axioms") and x.strip() != "end Dossier"]
    while garde[-1] == "":
        garde.pop()
    assert S2.startswith("\n".join(garde) + "\n")
    print(f"   Son début ({len(garde)} lignes) est le fichier des sept briques accepté la fois d'avant, sans ses dernières commandes.")
    sans_com = re.sub(r"/-.*?-/", "", S2, flags=re.S); sans_com = re.sub(r"--.*", "", sans_com)
    trouve = {m: len(re.findall(r"(?<![\w.])" + m + r"(?![\w.])", sans_com)) for m in INTERDITS}
    trouve["axiom"] = len(re.findall(r"^\s*axiom\b", sans_com, flags=re.M))
    assert not any(trouve.values()), trouve
    print(f"   Hors commentaires, aucun de ces mots : {', '.join(INTERDITS)} ; et aucune ligne ne déclare un axiome.")
    D = declarations(S2); noms = [d[0] for d in D]; pos = {d[0]: d for d in D}
    assert len(noms) == len(set(noms))
    genres = {g: sum(1 for d in D if d[1] == g) for g in ("theorem", "def", "noncomputable def")}
    print(f"   {len(D)} déclarations : {genres['theorem']} théorèmes, {genres['def']} phrases (« def … : Prop ») et {genres['noncomputable def']} objets.")
    # chaque énoncé donné a son théorème, de ce type exactement
    for num, phrase, th, pas, quoi in ENONCES:
        assert re.search(r"^theorem " + th + r" : " + phrase + r" := by$", S2, flags=re.M), th
    demandes = [l.split()[-1] for l in lignes if l.startswith("#print axioms")]
    assert len(demandes) == len(ENONCES) and set(demandes) == {e[2] for e in ENONCES}
    reponses = re.findall(r"^'Dossier\.(\w+)' depends on axioms: (\[.*\])$", R[R.index("Sortie de Lean sur ce texte, en entier"):R.index("## 4. Étape 3")], flags=re.M)
    assert [x[0] for x in reponses] == demandes and all(x[1] == AXIOMES for x in reponses)
    assert "error" not in R[R.index("Sortie de Lean sur ce texte, en entier"):R.index("## 4. Étape 3")]
    print(f"   Les {len(ENONCES)} théorèmes attendus y sont, chacun du type de sa phrase ; Lean a répondu pour chacun : {AXIOMES}.")
    print("   Dans cette réponse : aucune erreur, six avertissements (des noms de Mathlib dépréciés), « code 0 ».")
    # les lignes du tableau du rapport
    tab = re.findall(r"^\| (E\d+|théorème) `\w+` \(`(\w+)`\) \| démontré \| .*? \| (\d+) \| (\d+) \(lignes (\d+)–(\d+) du fichier final\) \|", R, flags=re.M)
    assert len(tab) == 14
    for _, th, lect, n, a, b in tab:
        assert (pos[th][2], pos[th][3]) == (int(a), int(b)) and int(n) == int(b) - int(a) + 1, (th, pos[th], a, b)
    app = re.findall(r"^- `(\w+)` \(lignes (\d+)–(\d+)\) :$", R, flags=re.M)
    for nom, a, b in app:
        assert (pos[nom][2], pos[nom][3]) == (int(a), int(b)), (nom, pos[nom], a, b)
    assert len(app) == 15
    print(f"   Les lignes que le rapport donne pour les 14 preuves et les {len(app)} appoints sont celles du fichier.")
    long_ = {e[2]: pos[e[2]][3] - pos[e[2]][2] + 1 for e in ENONCES}
    appoints = [n for n in noms if n not in BRIQUES and n not in long_ and pos[n][1] != "def" and n not in ("suite", "polyF", "polyQ")]
    lapp = sum(pos[n][3] - pos[n][2] + 1 for n in appoints)
    print(f"   Les 14 preuves font {sum(long_.values())} lignes, de {min(long_.values())} à {max(long_.values())} ; les {len(appoints)} appoints, {lapp} lignes.")
    lectures = {th: int(lect) for _, th, lect, n, a, b in tab}
    J["lean"] = {"lignes": nl, "octets": len(S2.encode("utf-8")), "declarations": len(D), "longueurs": long_, "lectures": lectures,
                 "appoints": len(appoints), "lignes_appoints": lapp, "lignes_preuves": sum(long_.values())}

    # ---------------------------------------------------------------- 3. les appuis
    print("\n3. Les appuis : quelle preuve cite quelle autre.")
    theoremes = [d[0] for d in D if d[1] == "theorem"] + ["appliQ", "polyDe"]
    corps = lambda n: "\n".join(lignes[pos[n][2] - 1:pos[n][3]])
    cite = {}
    for n in theoremes:
        c = re.sub(r"--.*", "", corps(n))
        cite[n] = {x for x in theoremes if x != n and re.search(r"(?<![\w.])" + re.escape(x) + r"(?![\w'])", c)}
        assert all(pos[x][2] < pos[n][2] for x in cite[n]), n                              # rien n'est cité avant d'être démontré

    def ferme(n, vu=None):
        vu = set() if vu is None else vu
        for x in cite[n]:
            if x not in vu:
                vu.add(x); ferme(x, vu)
        return vu

    par_nom = {e[2]: e[0] for e in ENONCES}
    print(f"   {'':<14}{'preuve':<22}{'lignes':>7}{'lectures':>9}   cite, parmi les énoncés et les briques")
    ecarts = []
    for num, phrase, th, pas, quoi in ENONCES:
        directs = {x for x in cite[th] if x in par_nom or x in BRIQUES}
        par_appoint = set()
        for x in cite[th] - directs:
            par_appoint |= {y for y in ferme(x) | {x} if y in par_nom or y in BRIQUES}
        tout = directs | par_appoint
        attendu = PLAN.get(th, set())
        if not attendu <= tout:
            ecarts.append((th, attendu - tout))
        txt = ", ".join(sorted((par_nom.get(x, x) for x in directs), key=lambda s: (not s.startswith("E"), int(s[1:]) if s[1:].isdigit() else 0, s)))
        if par_appoint - directs:
            txt += (" ; " if txt else "") + "par un appoint : " + ", ".join(sorted(par_nom.get(x, x) for x in par_appoint - directs))
        print(f"   {num:<14}{th:<22}{long_[th]:>7}{lectures[th]:>9}   {txt or 'aucun'}")
    assert not ecarts, ecarts
    F = ferme("borne_de_stepanov")
    assert {e[2] for e in ENONCES[:13]} <= F and set(BRIQUES) <= F
    inutiles = [n for n in theoremes if n not in F and n != "borne_de_stepanov"]
    assert not inutiles, inutiles
    print("   Chaque appui prévu par le plan est bien cité. Le théorème s'appuie, directement ou non, sur les treize énoncés,")
    print(f"   sur les sept briques et sur les {len(appoints)} appoints : rien, dans le fichier, n'est resté sans emploi.")
    J["appuis"] = {th: sorted(cite[th]) for th in theoremes}

    # ---------------------------------------------------------------- 4. les deux énoncés de la preuve de novembre
    print("\n4. La preuve de novembre : le prix d'un relèvement.")
    A = applications(R); assert len(A) == 1
    a = A[0]; assert a["regle"] == "Data.le_of_hasLogBound" and a["decl"] == "Data.name_lastColDatum_mem_raises" and a["cite_m"] and not a["inst_m"]
    assert "@@CMP Data.name_lastColDatum_mem_raises : 1 applications, dont 1 retenues ; déclarations parcourues : 57" in R
    print("   Lean énonce (relevés précédents) : au niveau N la chaîne perd au plus N^(3·m·f·b), pour 4·m·f·b permis.")
    print("   Les trois tiers, d'après les énoncés maintenant lus :")
    print("     2·m·f·b = (ϱ + 1) paires × 2 emplois × 2·f·b    (Data.norm_detCharAt_diagN_le : une norme d'au plus N^(2·f·b))")
    print("       m·f·b = m relèvements × f·b                    (Data.name_lastColDatum_mem_raises : un facteur d'au plus N^(f·b))")
    for rho in (0, 1, 7, 4999):
        m = 2 * rho + 2
        assert (rho + 1) * 2 * 2 + m * 1 == 3 * m
    print("   avec m = 2·(ϱ + 1) : (ϱ + 1)·2·2 + m = 3·m. Le compte tombe juste.")
    print("   Premier lemme : aucune comparaison de tailles (14 déclarations parcourues). Sa preuve finit sur un fait nommé")
    print("   « w_le_two_mul_b », pris sous la même condition i ≤ 2·m : nous y lisons un poids d'au plus 2·b. Ce fait n'est pas lu.")
    print("   Second lemme : une comparaison, par la règle Data.le_of_hasLogBound.")
    print(f"     petit côté  F = {a['F']}")
    print(f"     grand côté  G = {a['G']}")
    marges = []; formes = set()
    for pt in ct.PTS:
        for th in (Fr(0), Fr(1, 2), Fr(3, 5), Fr(100)):
            reg = ct.deplace(th)
            vl, fl = ct.val(sa.exposant(a["l"]), pt, reg); vg, fg = ct.val(sa.exposant(a["l'"]), pt, reg)
            assert vl < vg
            formes.add((tuple(sorted((k, v) for k, v in fl.items() if v)), tuple(sorted((k, v) for k, v in fg.items() if v))))
            marges.append((vg - vl) / pt["B"])
    assert len(formes) == 1
    fl, fg = [dict(x) for x in formes.pop()]
    assert fl == {"X": 22, "L": Fr(1, 5), "c": 1, "1": 26} and fg == {"B": 1, "X": 11}
    print("     exposants connus de Lean : F ≤ e^(22·X + L/5 + c + 26), et G ≥ e^(B + 11·X)     (X = log x, B = log b, L = log log b)")
    print(f"     La comparaison tient aux {len(ct.PTS)} points d'essai, quelle que soit la longueur donnée à la chaîne : m n'y figure que par n_m,")
    print("     le rang du dernier étage, que Lean borne par e¹²·x^5,5.")
    print(f"     La marge : f·b vaut au moins b^{float(min(marges)):.11f}".replace(".", ",") + " fois le petit côté, 2·(places infinies de E)·n_m².")
    print("   Lecture. Les facteurs m et ϱ + 1 sont des comptes : c'est ce que disent les énoncés. Le prix d'un relèvement, lui,")
    print("   est arrondi très largement : la preuve n'a besoin que du petit côté, et l'énoncé écrit f·b. Le dernier tiers,")
    print("   m·f·b, est donc presque tout entier de la marge. Ce que ces deux lemmes établissent est au plus N^(2·m·f·b), à très")
    print("   peu près, pour 4·m·f·b permis : une marge de 2 plutôt que de 4/3. C'est une constante, pas un exposant :")
    print("   la fenêtre laissée à la chaîne n'en dépend pas. Et cet arrondi ne met pas m à la place d'un nombre plus petit.")
    J["prix"] = {"F": a["F"], "G": a["G"], "marge_min": float(min(marges)), "points": len(ct.PTS)}

    # ---------------------------------------------------------------- 5. ce que le théorème dit en chiffres
    print("\n5. Ce que le théorème dit en chiffres.")
    print("   L'énoncé accepté : pour p premier impair, f de degré impair d modulo p, N = le nombre de couples (x, y) avec")
    print("   y² = f(x), et tout entier ℓ avec 1 ≤ ℓ et ℓ + d < p :   |N − p| ≤ 2d + (d + 1)·p/ℓ + d·ℓ·p/(p − d − ℓ).")
    print("   Sans théorème, on sait déjà |N − p| ≤ p (chaque x donne 0, 1 ou 2 points). La borne de Weil : (d − 1)·√p.")
    print()
    print(f"   {'d':>3} {'limite de la borne démontrée':>30} {'Weil':>6} {'rapport':>8} {'la borne démontrée passe sous p':>34}")
    seuils = {}
    PR = premiers(40000)
    for d in (3, 5, 7, 9, 21):
        dernier = max(p for p in PR if p > d + 1 and p % 2 and meilleure(p, d)[0] >= p)
        p0 = PR[PR.index(dernier) + 1]; seuils[d] = p0
        lim = 2 * math.sqrt(d * (d + 1))
        print(f"   {d:>3} {('2·√(d·(d+1))·√p = ' + fr(lim, 2) + '·√p'):>30} {(str(d - 1) + '·√p'):>6} {fr(lim / (d - 1), 2):>8} {('à partir de p = ' + mil(p0)):>34}")
    print("   (limite : quand p grandit, avec le meilleur ℓ, voisin de √((d + 1)·p/d).)")
    print()
    pmax = 500 if court else 2000
    Pc = [p for p in premiers(pmax) if p >= 5]
    courbes = 0; pts = []; egal = 0; pire = (0, None); nontriv = None
    for p in Pc:
        S = cubiques(p); courbes += p * p
        ecart = int(np.abs(S).max()); hasse = math.isqrt(4 * p)
        assert ecart <= hasse                                                              # la borne de Hasse, constatée
        b, l = meilleure(p, 3)
        assert ecart <= b
        egal += ecart == hasse
        if ecart / float(b) > pire[0]:
            pire = (ecart / float(b), p)
        pts.append((p, ecart, hasse, float(b), l))
    print(f"   Degré 3, compté sans théorème : les p² polynômes x³ + a·x + b, pour chacun des {len(Pc)} nombres premiers de 5 à {mil(Pc[-1])},")
    print(f"   soit {mil(courbes)} courbes. Pour {egal} de ces {len(Pc)} nombres premiers, le plus grand écart |N − p| vaut exactement la partie")
    print("   entière de 2·√p : la borne de Hasse est atteinte. Il ne la dépasse jamais.")
    print(f"   {'p':>6} {'plus grand |N − p|':>19} {'2·√p':>7} {'borne démontrée':>16} {'pour ℓ':>7} {'borne/√p':>9} {'évidence : p':>13}")
    for p, ecart, hasse, b, l in pts:
        if p in (5, 7, 11, 23, 47, 53, 59, 101, 199, 499, 997, 1999):
            print(f"   {mil(p):>6} {ecart:>19} {fr(2 * math.sqrt(p), 1):>7} {fr(b, 1):>16} {l:>7} {fr(b / math.sqrt(p), 2):>9} {mil(p):>13}")
    print(f"   La borne démontrée dit plus que l'évidence à partir de p = {seuils[3]}. Le plus grand écart atteint au plus {fr(pire[0], 3)} fois")
    print(f"   la borne démontrée (pour p = {mil(pire[1])}). Pour les grands p, ce rapport tend vers 2/{fr(2 * math.sqrt(12), 2)}, soit {fr(2 / (2 * math.sqrt(12)), 3)} : le bon exposant, ½,")
    print("   et une constante trois fois et demie trop grande.")
    J["chiffres"] = {"premiers": len(Pc), "pmax": Pc[-1], "courbes": courbes, "egal": egal, "seuils": seuils, "pire": pire[0], "pire_p": pire[1],
                     "points": pts, "limite3": 2 * math.sqrt(12)}

    # ---------------------------------------------------------------- bilan
    print("\nBilan.")
    print("  Lean a accepté, d'après le rapport, les treize énoncés du plan et le théorème, tels qu'ils avaient été écrits.")
    print("  Ce programme a contrôlé le fichier publié et ce que dit son énoncé final ; il n'a pas revérifié les preuves.")
    print("  Le théorème est connu depuis 1969, il vaut pour le corps à p éléments seulement, et sa constante est trop grande.")
    print("  Il ne dit rien de la fonction zêta de Riemann, ni de la raison du ½ dans la preuve de novembre.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
