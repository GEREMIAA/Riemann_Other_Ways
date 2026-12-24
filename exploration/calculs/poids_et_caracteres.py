#!/usr/bin/env python3
"""poids_et_caracteres.py : les deux lemmes sur les poids, lus ; quatre énoncés de plus acceptés par Lean ; et le fichier
de projet qui doit permettre à d'autres de relancer Lean

Suite de stepanov_corps_demontre.py (notations de la preuve : en tête de chaine_tendue.py). Il lit :
  verification/poids_et_caracteres.md                      le rapport : deux lemmes de la preuve de novembre, la version
                                                           de Lean, puis la partie neuve du fichier Lean et les réponses ;
  verification/poids_et_caracteres_pour_claude_code.md     la marche à suivre, pour les énoncés tels qu'ils ont été donnés ;
  lean/Stepanov3.lean, lean/Stepanov4.lean                 le fichier accepté la fois d'avant, et le fichier final ;
  lean/lean-toolchain, lean/lakefile.toml                  le fichier de projet publié.
Et il fait cinq choses :
  1. il vérifie que chaque ligne citée figure mot pour mot dans le rapport ;
  2. le fichier Lean : ses 1 659 premières lignes sont celles de la fois d'avant, la suite est le texte du rapport, et son
     empreinte est celle que le rapport a relevée sur la machine ; ses quatre énoncés sont ceux qui ont été donnés ;
  3. les poids : les deux comparaisons de tailles que Lean affiche, ce qu'elles disent du poids, et ce que cela change
     au compte des pertes permises ;
  4. le fichier de projet : il fixe la version de Lean et le commit de Mathlib que le rapport a relevés ;
  5. deux petits contrôles par le calcul : le nombre de points par le caractère quadratique (C1, C2), et l'énoncé sur
     les sommes de puissances (C4), sur une courbe où l'on connaît ces sommes.

usage : python poids_et_caracteres.py [--json sortie.json]        (quelques secondes)
La sortie publiée est poids_et_caracteres.txt.

HONNÊTETÉ. Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici. Ce qu'il dit des poids est une lecture
d'énoncés et de comparaisons affichés par Lean, pas une démonstration. Rien ici ne touche à la fonction zêta de Riemann."""
import sys, os, re, json, math, cmath, hashlib, random
from fractions import Fraction as Fr
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct
import stepanov_demontre as sd
import stepanov_corps as sc
import stepanov_corps_demontre as scd

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",")
mil = lambda v: f"{v:,}".replace(",", " ")
blanc = lambda s: re.sub(r"\s+", " ", s).strip()
moins = lambda v: str(v).replace("-", "−")
EXP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v, n=1):
    """v en écriture 1,2·10ⁿ"""
    e = math.floor(math.log10(abs(float(v)))); m = float(v) / 10 ** e
    return f"{m:.{n}f}".replace(".", ",").replace("-", "−") + "·10" + str(e).translate(EXP)

CITATIONS = [
    ("poids", "premier lemme, énoncé affiché par Lean", "  ↑(D.w j σ) ≤ D.nominalWeight σ + D.x ^ 42"),
    ("poids", "sa condition", "Data.w_le_nominalWeight_add {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) :"),
    ("poids", "son commentaire", "For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) exceeds the nominal weight"),
    ("poids", "sa comparaison de tailles : le petit côté", "  F  = (51 car.) ↑P.N₀ * ↑(towerDeg D.s) + (2 * ↑D.m * ↑D.h + ↑D.h₂)"),
    ("poids", "le grand côté", "  G  = (8 car.) D.x ^ 42"),
    ("poids", "second lemme, énoncé affiché par Lean", "Data.nominalWeight_add_le {P : Parameters} (D : Data P) (σ : D.Φ) : D.nominalWeight σ + D.x ^ 42 ≤ 2 * D.b"),
    ("poids", "sa comparaison de tailles : le petit côté", "  F  = (40 car.) ↑P.N₀ * ↑(towerDeg D.s) / D.x + D.x ^ 42"),
    ("poids", "le grand côté", "  G  = (3 car.) D.b"),
    ("poids", "la définition du poids", "def w (σ : D.Φ) := ite (σ ∈ D.thick) D.b₁ D.b₂ + j * D.h + D.h₂"),
    ("poids", "la définition du poids nominal", "def nominalWeight (σ : D.Φ) := D.a / ite (σ ∈ D.thick) D.x D.x₁"),
    ("poids", "la borne connue de Lean pour la longueur de la chaîne", "  D.HasLogBound u (↑D.m) (D.logX / 2 + if u = true then 2 else 0)"),
    ("lean", "la version de Lean", "leanprover/lean4:v4.35.0"),
    ("lean", "le commit de Mathlib", '  "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",'),
    ("lean", "ce que le rapport dit des énoncés", "**Aucun.** Le bloc de code de la marche à suivre est recopié caractère pour caractère : les lignes 1 661 à 1 689 du fichier final, vérifiées par `cmp`."),
    ("lean", "la dernière réponse de Lean sur le fichier final", "'Dossier.sommes_de_puissances' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("lean", "sa durée", "duree 13.65 s"),
]
ENONCES = [("C1", "PointsEtCaractere", "points_et_caractere", "N = q + la somme des χ(f(x))"),
           ("C2", "SommeDeCaracteres", "somme_de_caracteres", "pour d impair : la somme des χ(f(x)) vaut au plus 5·d·√q en valeur absolue"),
           ("C3", "ExposantUnDemiPremier", "exposant_un_demi_premier", "sur le corps à p éléments : l'écart entre N et p vaut au plus 5·d·√p"),
           ("C4", "SommesDePuissances", "sommes_de_puissances", "des sommes de puissances bornées par C·R^n : chaque nombre est de module au plus R")]
L1 = "max ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0)) (max ((if true = true then 2 else 0) + (D.logX / 2 + if true = true then 2 else 0) + (40 * D.logX + if true = true then 27 else 0)) (40 * D.logX + if true = true then 25 else 0) + if true = true then 1 else 0) + if true = true then 1 else 0"
L2 = "max ((if true = true then ↑P.N₀ else 0) + (11 * D.logX + if true = true then Real.log D.logB / 5 else 0) + -D.logX) (↑42 * D.logX) + if true = true then 1 else 0"

if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification"); LN = os.path.join(ICI, "..", "lean")
    lis = lambda d, n: open(os.path.join(d, n), encoding="utf-8").read()
    R = lis(V, "poids_et_caracteres.md"); MARCHE = lis(V, "poids_et_caracteres_pour_claude_code.md")
    S3, S4 = lis(LN, "Stepanov3.lean"), lis(LN, "Stepanov4.lean")
    J = {}
    print("Les poids lus, quatre énoncés de plus, et le fichier de projet")
    print("Source : verification/poids_et_caracteres.md, sa marche à suivre, et le dossier lean/.")
    print("(Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici.)")

    # ---------------------------------------------------------------- 1. citations
    assert all(c[2] in R for c in CITATIONS), [c[1] for c in CITATIONS if c[2] not in R]
    print(f"\n1. Les {len(CITATIONS)} lignes citées figurent mot pour mot dans le rapport.")
    for sujet, quoi, ligne in CITATIONS:
        print(f"   {quoi} :")
        print(f"      {ligne.strip()[:150]}{' …' if len(ligne.strip()) > 150 else ''}")

    # ---------------------------------------------------------------- 2. le fichier Lean
    print("\n2. Le fichier Lean.")
    i = R.index("### 4.5 La partie neuve du fichier final, en entier"); i = R.index("```lean\n", i) + 8
    neuf = R[i:R.index("\n```", i)] + "\n"
    assert S4 == "\n".join(S3.split("\n")[:1659]) + "\n" + neuf
    lignes = S4.split("\n"); nl = len(lignes) - 1; octets = len(S4.encode("utf-8")); h4 = hashlib.sha256(S4.encode("utf-8")).hexdigest()
    assert f"`<volume>/appoint/stepanov/Stepanov4.lean` : {nl} lignes, {octets} octets, empreinte `{h4}`." in R
    h3 = hashlib.sha256(S3.encode("utf-8")).hexdigest()
    assert f"`Stepanov3.lean` a d'abord été vérifié : 1 680 lignes, 82 394 octets, empreinte `{h3}`, comme attendu." in R
    print("   lean/Stepanov4.lean : ses 1 659 premières lignes sont celles de lean/Stepanov3.lean, et la suite est, au caractère")
    print(f"   près, la partie neuve que donne le rapport. En tout {mil(nl)} lignes, {mil(octets)} octets.")
    print(f"   Son empreinte sha256, calculée ici, est celle que le rapport a relevée sur la machine : {h4[:16]}…")
    print(f"   Celle de lean/Stepanov3.lean, publié la fois d'avant, y a été retrouvée aussi : {h3[:16]}…")
    donnes = re.findall(r"```lean\n(.*?)\n```", MARCHE, flags=re.S)
    assert len(donnes) == 1 and donnes[0] in S4 and len(re.findall(r"^def \w+ : Prop :=", donnes[0], flags=re.M)) == 4
    deb = S4.index(donnes[0]); l1 = S4[:deb].count("\n") + 1; l2 = l1 + donnes[0].count("\n")
    assert (l1, l2) == (1661, 1689)
    print(f"   Le bloc de la marche à suivre (4 énoncés) y figure tel quel, aux lignes {mil(l1)} à {mil(l2)} : aucun n'a été retouché.")
    sans_com = re.sub(r"--.*", "", re.sub(r"/-.*?-/", "", S4, flags=re.S))
    trouve = {m: len(re.findall(r"(?<![\w.])" + m + r"(?![\w.])", sans_com)) for m in sd.INTERDITS}
    trouve["axiom"] = len(re.findall(r"^\s*axiom\b", sans_com, flags=re.M))
    assert not any(trouve.values()), trouve
    print("   Hors commentaires : ni preuve laissée en blanc, ni axiome déclaré, ni aucun des autres mots interdits.")
    D = sd.declarations(S4); pos = {d[0]: d for d in D}
    for num, phrase, th, quoi in ENONCES:
        assert re.search(r"^theorem " + th + r" : " + phrase + r" := by$", S4, flags=re.M), th
    assert [l.split()[-1] for l in lignes if l.startswith("#print axioms")] == [e[2] for e in ENONCES]
    fin = R[R.index("Sortie de Lean sur le fichier entier, en entier"):R.index("## 5. Étape 4")]
    rep = re.findall(r"^'Dossier\.(\w+)' depends on axioms: (\[.*\])$", fin, flags=re.M)
    assert [x[0] for x in rep] == [e[2] for e in ENONCES] and all(x[1] == sd.AXIOMES for x in rep) and "error" not in fin and fin.count("warning") == 12
    tab = re.findall(r"^\| C\d `\w+` \(`(\w+)`\) \| démontré \| [^|]* \| [^|]* \| (\d+) \(lignes (\d+)–(\d+)\) \|", R, flags=re.M)
    assert len(tab) == 4
    for th, n, a, b in tab:
        assert (pos[th][2], pos[th][3]) == (int(a), int(b)) and int(n) == int(b) - int(a) + 1, (th, pos[th])
    app = re.findall(r"^- `(\w+)` \(lignes (\d+)–(\d+)\) :$", R, flags=re.M)
    assert len(app) == 3 and all((pos[n][2], pos[n][3]) == (int(a), int(b)) for n, a, b in app)
    long_ = {th: int(n) for th, n, a, b in tab}
    noms = [d[0] for d in D if d[1] == "theorem"]
    corps = lambda n: re.sub(r"--.*", "", "\n".join(lignes[pos[n][2] - 1:pos[n][3]]))
    cite = {n: {x for x in noms if x != n and re.search(r"(?<![\w.])" + re.escape(x) + r"(?![\w'])", corps(n))} for n in [e[2] for e in ENONCES] + [a[0] for a in app]}
    assert cite["somme_de_caracteres"] == {"points_et_caractere", "exposant_un_demi"} and cite["exposant_un_demi_premier"] == {"exposant_un_demi"}
    assert cite["points_et_caractere"] == {"compte_points_corps", "racines_et_caractere"} and cite["racines_et_caractere"] == {"nb_racines_corps"}
    assert cite["sommes_de_puissances"] == {"norme_somme_geom", "norme_carre_somme"} and not cite["norme_somme_geom"] and not cite["norme_carre_somme"]
    print(f"   Les 4 théorèmes attendus y sont, chacun du type de sa phrase ; Lean a répondu pour chacun : {sd.AXIOMES}.")
    print("   Dans cette réponse : aucune erreur, douze avertissements, tous dans les lignes héritées, « code 0 ».")
    print(f"   {'':<6}{'preuve':<28}{'lignes':>7}   cite, dans le fichier")
    for num, phrase, th, quoi in ENONCES:
        print(f"   {num:<6}{th:<28}{long_[th]:>7}   {', '.join(sorted(cite[th]))}")
    print("   C4 ne cite que ses deux appoints, qui ne citent rien du fichier : c'est une pièce isolée, comme annoncé.")
    J["lean"] = {"lignes": nl, "octets": octets, "sha": h4, "longueurs": long_, "appoints": len(app), "lignes_appoints": sum(int(b) - int(a) + 1 for n, a, b in app)}

    # ---------------------------------------------------------------- 3. les poids
    print("\n3. La preuve de novembre : les poids.")
    A = sd.applications(R); assert len(A) == 2
    a1, a2 = A
    assert (a1["decl"], a1["retenue"], a1["inst_m"], a1["cite_m"]) == ("Data.w_le_nominalWeight_add", True, True, True)
    assert (a2["decl"], a2["retenue"], a2["inst_m"], a2["cite_m"]) == ("Data.nominalWeight_add_le", False, False, False)
    assert blanc(a1["l"]) == L1 and blanc(a1["l'"]) == "↑42 * D.logX" and blanc(a2["l"]) == L2 and blanc(a2["l'"]) == "D.logB"
    print("   Les définitions, recopiées par le rapport :")
    print("     le poids au rang j :   w_j(σ) = (b₁ ou b₂, selon la place σ) + j·h + h₂")
    print("     le poids nominal :     a/x si la place est « épaisse », a/x₁ sinon")
    print("   Premier lemme : pour j ≤ 2·m, w_j(σ) ≤ (poids nominal) + x^42. Sa comparaison de tailles, retenue :")
    print("     N₀·t + (2·m·h + h₂) ≤ x^42      (t : le degré d'une tour de corps ; N₀ : une constante de la preuve)")
    print("     exposants connus de Lean : le petit côté ≤ e^(max(N₀ + 11·X + L/5, 40,5·X + 32) + 1), le grand = e^(42·X)")
    print("     La longueur m y entre par la borne que Lean lui connaît, m ≤ e²·√x. C'est une septième comparaison où m figure.")
    xs = [pt["X"] for pt in ct.PTS]; ls = [pt["L"] for pt in ct.PTS]; bs = [pt["B"] for pt in ct.PTS]
    assert all(Fr(3, 2) * x > 33 for x in xs)
    marge_n0 = min(31 * x - l / 5 - 1 for x, l in zip(xs, ls))
    print(f"     Elle tient dès que N₀ < 31·X − L/5 − 1, soit, aux {len(ct.PTS)} points d'essai, dès que N₀ est plus petit que {sci(marge_n0)}.")
    print("     Nous n'avons pas relevé la valeur de N₀.")
    print("     Avec une chaîne de longueur x^θ, le terme 40,5·X + 32 devient (40 + θ)·X + 32 : elle ne céderait que pour θ")
    seuil = min(2 - Fr(33) / x for x in xs)
    assert seuil > Fr(199, 100)
    print("     voisin de 2. Elle ne tient donc pas la chaîne près de √x : elle est très lâche.")
    print("   Second lemme : (poids nominal) + x^42 ≤ 2·b. Sa comparaison de tailles, non retenue (m n'y figure pas) :")
    print("     N₀·t/x + x^42 ≤ b")
    print("     exposants connus de Lean : le petit côté ≤ e^(max(N₀ + 10·X + L/5, 42·X) + 1), le grand = e^B")
    eps = max((42 * x + 1) / b for x, b in zip(xs, bs))
    assert eps < Fr(1, 10 ** 9)
    print("     Nous y lisons : le poids nominal vaut au plus b + N₀·t/x, et l'énoncé remplace N₀·t/x + x^42 par b.")
    print(f"     Or ce reste est au plus e^(42·X + 1), si N₀ n'est pas énorme : aux points d'essai, au plus b à la puissance {sci(eps)}.")
    print("     Devant b, ce n'est rien.")
    print("   Lecture. Les poids montent d'un pas h à chaque rang, sur une hauteur totale d'au plus x^42, négligeable devant b.")
    print("   Ils valent donc au plus b, à très peu près, et non 2·b : le « 2·b » du fait sur les poids est un arrondi, du double.")
    print("   Pour les pertes permises au niveau N, le compte devient, à cette lecture :")
    print("     (ϱ + 1) paires × 2 emplois × f·b  =  m·f·b,   plus m relèvements d'un prix négligeable,")
    for rho in (0, 1, 7, 4999):
        assert (rho + 1) * 2 * 1 == (2 * rho + 2) * 1
    print("   soit N^(m·f·b), à très peu près, pour 4·m·f·b permis : une marge de 4. Lean énonce 3·m·f·b ; l'écart tient à deux")
    print("   arrondis qui ne touchent pas à m : le poids (2·b pour b) et le prix d'un relèvement (f·b pour presque rien).")
    print("   C'est une constante, pas un exposant : la fenêtre laissée à la chaîne n'en dépend pas, et m reste un compte.")
    J["poids"] = {"marge_n0": float(marge_n0), "seuil": float(seuil), "eps": float(eps), "points": len(ct.PTS)}

    # ---------------------------------------------------------------- 4. le fichier de projet
    print("\n4. Le fichier de projet.")
    outil = lis(LN, "lean-toolchain"); projet = lis(LN, "lakefile.toml")
    assert outil == "leanprover/lean4:v4.35.0\n" and ("```\n" + outil + "```") in R
    rev = re.search(r'^rev = "([0-9a-f]{40})"$', projet, flags=re.M).group(1)
    assert rev == "56a005855ea17e0b0958f73ec801ae140b0a1679" and f'"rev": "{rev}"' in R and f'"inputRev": "{rev}"' in R
    assert 'git = "https://github.com/leanprover-community/mathlib4"' in projet and '"url": "https://github.com/leanprover-community/mathlib4"' in R
    racines = re.search(r"^roots = \[(.*)\]$", projet, flags=re.M).group(1).replace('"', "").replace(" ", "").split(",")
    assert racines == ["Stepanov", "Stepanov2", "Stepanov3", "Stepanov4"] and all(os.path.exists(os.path.join(LN, r + ".lean")) for r in racines)
    assert "Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)" in R
    print("   lean/lean-toolchain fixe Lean 4.35.0, et lean/lakefile.toml fixe Mathlib au commit 56a005855ea1… : ce sont la")
    print("   version et le commit que le rapport a relevés dans le dossier vérifié. Les quatre fichiers Stepanov y sont déclarés.")
    print("   Ce programme ne l'essaie pas : il n'y a pas de Lean ici. Il l'a été le 23 décembre 2026 sur une machine de GitHub,")
    print("   par le contrôle automatique du dépôt : voir lean/LISEZ_MOI.md.")

    # ---------------------------------------------------------------- 5. deux contrôles par le calcul
    print("\n5. Deux contrôles par le calcul.")
    random.seed(20261221); nC = 0; pire = 0.0
    for p, n in ((3, 1), (5, 1), (7, 1), (3, 2), (11, 1), (13, 1), (5, 2), (3, 3), (7, 2), (3, 4), (11, 2), (5, 3)):
        F = sc.Corps(p, n); chi, nb = scd.caractere(F); q = F.q
        for _ in range(200):
            d = random.choice([1, 3, 5, 7, 9])
            f = [random.randrange(q) for _ in range(d)] + [random.randrange(1, q)]
            Np, S = scd.points(F, f, chi, nb)
            assert Np == q + S and abs(S) <= 5 * d * math.sqrt(q); nC += 1                 # C1, puis C2
            pire = max(pire, abs(S) / (5 * d * math.sqrt(q)))
    print(f"   C1 et C2 : sur douze corps de 3 à 125 éléments, {mil(nC)} polynômes de degré 1 à 9 tirés au hasard. Chaque fois")
    print(f"   N = q + Σ χ(f(x)), et |Σ χ(f(x))| atteint au plus {fr(pire, 2)} fois 5·d·√q.")
    print("   C4, sur la courbe y² = x³ + x + 1 modulo p. Sa fonction zêta donne deux nombres ω et ω̄, racines de T² − t·T + p,")
    print("   avec t = p − N, et le nombre de points sur le corps à pⁿ éléments vaut pⁿ − (ω^n + ω̄^n).")
    print(f"      {'p':>3} {'t':>3} {'|ω|':>7} {'√p':>7}   n : pⁿ − N compté, à côté de ω^n + ω̄^n")
    tours = []
    for p, nmax in ((5, 3), (7, 3), (11, 2), (13, 2)):
        ligne = []; w = None
        for n in range(1, nmax + 1):
            F = sc.Corps(p, n); chi, nb = scd.caractere(F); Np, S = scd.points(F, [1, 1, 0, 1], chi, nb)
            if n == 1:
                t = p - Np; assert t * t < 4 * p
                w = complex(t / 2, math.sqrt(4 * p - t * t) / 2)
            s = (w ** n + w.conjugate() ** n).real
            assert abs(s - (F.q - Np)) < 1e-6 and abs(s) <= 2 * math.sqrt(p) ** n + 1e-9
            ligne.append(f"{n} : {moins(F.q - Np)} et {moins(fr(s, 1))}")
        assert abs(abs(w) - math.sqrt(p)) < 1e-12
        print(f"      {p:>3} {moins(t):>3} {fr(abs(w), 4):>7} {fr(math.sqrt(p), 4):>7}   " + " ; ".join(ligne))
        tours.append((p, t))
    print("   Ici les sommes ω^n + ω̄^n sont bornées par 2·(√p)^n, et |ω| = √p : c'est le cas d'égalité de C4, avec R = √p.")
    print("   Dans les livres, C4 sert dans l'autre sens : d'une borne sur tous les comptes, il tire |ω| ≤ √q. Mais il faut")
    print("   d'abord savoir que les comptes s'écrivent ainsi : c'est la théorie de la fonction zêta, qui n'est pas dans le fichier.")
    J["calcul"] = {"essais": nC, "pire": pire, "tours": tours}

    print("\nBilan.")
    print("  Les poids valent au plus b, à très peu près : le compte des pertes permises a une marge de 4, à cette lecture.")
    print("  Lean a accepté, d'après le rapport, quatre énoncés de plus, tels qu'écrits ; le fichier publié a la bonne empreinte.")
    print("  Le fichier de projet n'est pas essayé par ce programme. Rien ici ne touche à la fonction zêta de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
