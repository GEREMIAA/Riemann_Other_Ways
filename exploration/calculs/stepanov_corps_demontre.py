#!/usr/bin/env python3
"""stepanov_corps_demontre.py : la borne de Stepanov sur tout corps fini, acceptée par Lean : contrôle du rapport, des
appuis, et ce que le théorème dit en chiffres sur des corps à pⁿ éléments

Suite de stepanov_demontre.py et de stepanov_corps_plan.py. Il lit :
  verification/stepanov_en_lean_3.md                       le rapport : un énoncé de la preuve de novembre, une empreinte,
                                                           puis le fichier Lean de 1 680 lignes et les réponses de Lean ;
  verification/stepanov_en_lean_3_pour_claude_code.md      la marche à suivre, pour les énoncés tels qu'ils ont été donnés ;
  lean/Stepanov2.lean, lean/Stepanov3.lean                 le fichier accepté la fois d'avant, et le fichier final.
Et il fait cinq choses :
  1. il vérifie que chaque ligne citée figure mot pour mot dans le rapport ;
  2. le fichier Lean : il est le texte du rapport, et son empreinte est celle que le rapport donne ; ses dix-huit énoncés
     sont ceux qui ont été donnés, au caractère près ; il ne contient aucun raccourci ; chaque preuve est aux lignes dites ;
  3. les appuis : quelle preuve cite quelle autre, comparé au plan ;
  4. l'énoncé de la preuve de novembre sur les poids ;
  5. en chiffres : une même courbe sur les corps à p, p², p³… éléments ; puis tous les polynômes de degré 3 sur sept
     corps qui ne sont pas des corps à p éléments, comptés un par un.

usage : python stepanov_corps_demontre.py [--json sortie.json]        (quelques secondes)
La sortie publiée est stepanov_corps_demontre.txt.

HONNÊTETÉ. Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici. Le théorème est celui de Stepanov
(1969), étendu par Schmidt et Bombieri : il porte sur des courbes, pas sur la fonction zêta de Riemann. Et il borne un
nombre de points ; l'énoncé sur les zéros de la fonction zêta de la courbe demande une théorie qui n'est pas écrite ici."""
import sys, os, re, json, math, hashlib
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import stepanov_demontre as sd
import stepanov_corps as sc

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",")
mil = lambda v: f"{v:,}".replace(",", " ")

CITATIONS = [
    ("lean", "ce que le rapport dit en bref", "**En bref.** Lean a accepté les quatorze énoncés H1 à H14, le théorème `borne_de_stepanov_corps : BorneDeStepanovCorps` et les trois phrases de plus (`exposant_un_demi`, `sur_les_extensions`, `redonne_le_cas_premier`). Aucun énoncé n'a été adapté."),
    ("lean", "la dernière réponse de Lean sur le fichier final", "'Dossier.redonne_le_cas_premier' depends on axioms: [propext, Classical.choice, Quot.sound]"),
    ("lean", "sa durée", "duree 13.85 s"),
    ("lean", "les énoncés adaptés", "**Aucun.** Les trois définitions, les quatorze énoncés, le théorème et les trois phrases sont recopiés de la marche à suivre caractère pour caractère."),
    ("lean", "les énoncés non démontrés", "**Aucun.** Le théorème est donc `borne_de_stepanov_corps : BorneDeStepanovCorps`, sans hypothèse. `borne_de_stepanov_corps_si` n'a pas lieu d'être."),
    ("lean", "l'empreinte du fichier de la fois d'avant, sur la machine", "Elle est égale à celle du fichier publié par le dossier : 830 lignes, 40 971 octets, `55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff`. Les deux fichiers ne diffèrent en rien."),
    ("poids", "l'énoncé affiché par Lean", "Data.w_le_two_mul_b {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ 2 * D.m) (σ : D.Φ) : ↑(D.w j σ) ≤ 2 * D.b"),
    ("poids", "son commentaire", "For j ≤ 2m and every infinite place σ of E, the weight w_j(σ) is at most 2b. "),
    ("poids", "sa preuve, une ligne", "  D.w j σ ≤ 2 * D.b := by grw [w_le_nominalWeight_add _ hj, nominalWeight_add_le]"),
    ("poids", "ses comparaisons de tailles", "@@CMP Data.w_le_two_mul_b : 0 applications, dont 0 retenues ; déclarations parcourues : 1"),
    ("poids", "ce que le rapport signale", "`#comparaisons`, tel qu'il est écrit (section 2 de `Enonces.lean`), ne suit que les auxiliaires d'une déclaration, pas les lemmes écrits à la main qu'elle cite."),
]
ENONCES = [  # (numéro, phrase, théorème, ce qu'il dit)
    ("H1", "RegleDeHasse", "regle_de_hasse", "la dérivée de Hasse d'ordre k de f^n·r est f^(n−k) fois un polynôme"),
    ("H2", "DegreDeT", "degre_de_T", "le degré de ce polynôme"),
    ("H3", "LineariteDeT", "linearite_de_T", "il dépend linéairement de r"),
    ("H4", "PuissancesDeX", "puissances_de_X", "dériver à un ordre < q ne touche pas à x^(q·j)"),
    ("H5", "AuxPointsHasse", "aux_points_hasse", "la valeur des dérivées de Hasse de F en un point"),
    ("H6", "MultipliciteHasse", "multiplicite_hasse", "dérivées de Hasse nulles jusqu'à l'ordre ℓ : racine d'ordre ℓ, sans condition sur ℓ"),
    ("H7", "RacinesHasse", "racines_hasse", "si les Q_k sont nuls, ces dérivées s'annulent aux points voulus"),
    ("H8", "DegreDeQq", "degre_de_Qq", "le degré de Q_k"),
    ("H9", "ExistenceHasse", "existence_hasse", "plus d'inconnues que d'équations : une solution non nulle"),
    ("H10", "BlocDominantq", "bloc_dominant_q", "le degré d'une somme de blocs"),
    ("H11", "NonNulq", "non_nul_q", "F n'est pas nul"),
    ("H12", "DegreDeFq", "degre_de_Fq", "le degré de F"),
    ("H13", "UnSigneq", "un_signe_q", "pour un signe : ℓ fois le nombre de points ne dépasse pas le degré de F"),
    ("H14", "Comptageq", "comptage_q", "le décompte des points de la courbe"),
    ("le théorème", "BorneDeStepanovCorps", "borne_de_stepanov_corps", "la borne de Stepanov sur tout corps fini de caractéristique impaire"),
    ("la forme nette", "ExposantUnDemi", "exposant_un_demi", "l'écart entre N et q vaut au plus 5·d·√q"),
    ("extensions", "SurLesExtensions", "sur_les_extensions", "la même, sur les corps à pⁿ éléments de Mathlib"),
    ("cas premier", "RedonneLeCasPremier", "redonne_le_cas_premier", "le nouveau théorème redonne l'ancien"),
]
PLAN = {"degre_de_T": {"regle_de_hasse"}, "linearite_de_T": {"regle_de_hasse"}, "aux_points_hasse": {"regle_de_hasse", "puissances_de_X"},
        "racines_hasse": {"aux_points_hasse"}, "degre_de_Qq": {"degre_de_T"}, "existence_hasse": {"linearite_de_T", "degre_de_Qq"},
        "non_nul_q": {"bloc_dominant_q"}, "un_signe_q": {"multiplicite_hasse", "racines_hasse", "existence_hasse", "non_nul_q", "degre_de_Fq", "pas_sept_compte"},
        "borne_de_stepanov_corps": {"un_signe_q", "comptage_q", "arithmetique"}, "exposant_un_demi": {"borne_de_stepanov_corps", "comptage_q"},
        "sur_les_extensions": {"exposant_un_demi"}}


def caractere(F):
    """χ[a] = 1 si a est un carré non nul, −1 si a n'est pas un carré, 0 si a = 0 ; et le nombre de y de carré donné"""
    q = F.q; car = F.mul[np.arange(q), np.arange(q)]
    nb = np.bincount(car, minlength=q); chi = np.where(nb > 0, 1, -1); chi[0] = 0
    assert (nb == chi + 1).all()                                                           # nombre de racines carrées = 1 + χ
    return chi, nb


def points(F, coeffs, chi, nb):
    """(N compté par les racines carrées, somme des χ(f(x))) pour f = Σ coeffs[i]·x^i"""
    x = np.arange(F.q); v = np.zeros(F.q, dtype=np.int64)
    for c in reversed(coeffs):
        v = F.add[F.mul[v, x], c]
    return int(nb[v].sum()), int(chi[v].sum())


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification"); LN = os.path.join(ICI, "..", "lean")
    lis = lambda d, n: open(os.path.join(d, n), encoding="utf-8").read()
    R = lis(V, "stepanov_en_lean_3.md"); MARCHE = lis(V, "stepanov_en_lean_3_pour_claude_code.md")
    S2, S3 = lis(LN, "Stepanov2.lean"), lis(LN, "Stepanov3.lean")
    J = {}
    print("La borne de Stepanov sur tout corps fini, acceptée par Lean : le rapport, le fichier, les appuis, et des chiffres")
    print("Source : verification/stepanov_en_lean_3.md, sa marche à suivre, et les fichiers du dossier lean/.")
    print("(Ce programme ne revérifie pas les preuves : il n'y a pas de Lean ici.)")

    # ---------------------------------------------------------------- 1. citations
    assert all(c[2] in R for c in CITATIONS), [c[1] for c in CITATIONS if c[2] not in R]
    print(f"\n1. Les {len(CITATIONS)} lignes citées figurent mot pour mot dans le rapport.")
    for sujet, quoi, ligne in CITATIONS:
        print(f"   {quoi} :")
        print(f"      {ligne.strip()[:150]}{' …' if len(ligne.strip()) > 150 else ''}")

    # ---------------------------------------------------------------- 2. le fichier Lean
    print("\n2. Le fichier Lean.")
    assert sd.bloc_lean(R, "### 3.5 Le texte final du fichier, en entier") == S3
    lignes = S3.split("\n"); nl = len(lignes) - 1; octets = len(S3.encode("utf-8")); h3 = hashlib.sha256(S3.encode("utf-8")).hexdigest()
    assert f"`<volume>/appoint/stepanov/Stepanov3.lean`, {nl} lignes, {octets} octets, empreinte `{h3}`." in R
    h2 = hashlib.sha256(S2.encode("utf-8")).hexdigest()
    assert h2 == "55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff" and (h2 + "  Stepanov2.lean") in R
    print(f"   lean/Stepanov3.lean est, au caractère près, le texte que le rapport donne comme accepté : {mil(nl)} lignes, {mil(octets)} octets.")
    print(f"   Son empreinte sha256, calculée ici, est celle que le rapport a relevée sur la machine : {h3[:16]}…")
    print(f"   Et celle de lean/Stepanov2.lean, publié la fois d'avant, est celle du fichier que Lean avait accepté : {h2[:16]}…")
    donnes = re.findall(r"```lean\n(.*?)\n```", MARCHE, flags=re.S)
    assert len(donnes) == 1 and donnes[0] in S3
    nphr = len(re.findall(r"^def \w+ : Prop :=", donnes[0], flags=re.M)); nobj = len(re.findall(r"^noncomputable def ", donnes[0], flags=re.M))
    assert (nphr, nobj) == (18, 3)
    deb = S3.index(donnes[0]); l1 = S3[:deb].count("\n") + 1; l2 = l1 + donnes[0].count("\n")
    assert f"les lignes {l1} à {l2} du fichier final sont le bloc de code de la marche à suivre" in R
    print(f"   Le bloc de la marche à suivre ({nobj} objets, {nphr} énoncés) y figure tel quel, aux lignes {l1} à {l2} : aucun énoncé n'a été retouché.")
    garde = [x for x in S2.split("\n") if not x.startswith("#print axioms") and x.strip() != "end Dossier"]
    while garde[-1] == "":
        garde.pop()
    assert S3.startswith("\n".join(garde) + "\n") and len(garde) == 813
    print(f"   Son début ({len(garde)} lignes) est le fichier accepté la fois d'avant, sans ses dernières commandes.")
    sans_com = re.sub(r"--.*", "", re.sub(r"/-.*?-/", "", S3, flags=re.S))
    trouve = {m: len(re.findall(r"(?<![\w.])" + m + r"(?![\w.])", sans_com)) for m in sd.INTERDITS}
    trouve["axiom"] = len(re.findall(r"^\s*axiom\b", sans_com, flags=re.M))
    assert not any(trouve.values()), trouve
    print(f"   Hors commentaires, aucun de ces mots : {', '.join(sd.INTERDITS)} ; et aucune ligne ne déclare un axiome.")
    D = sd.declarations(S3); pos = {d[0]: d for d in D}; assert len(pos) == len(D)
    for num, phrase, th, quoi in ENONCES:
        assert re.search(r"^theorem " + th + r" : " + phrase + r" := by$", S3, flags=re.M), th
    demandes = [l.split()[-1] for l in lignes if l.startswith("#print axioms")]
    assert demandes == [e[2] for e in ENONCES]
    fin = R[R.index("Sortie de Lean sur ce texte, en entier"):R.index("## 4. Étape 3")]
    reponses = re.findall(r"^'Dossier\.(\w+)' depends on axioms: (\[.*\])$", fin, flags=re.M)
    assert [x[0] for x in reponses] == demandes and all(x[1] == sd.AXIOMES for x in reponses) and "error" not in fin and fin.count("warning") == 12
    print(f"   Les {len(ENONCES)} théorèmes attendus y sont, chacun du type de sa phrase ; Lean a répondu pour chacun : {sd.AXIOMES}.")
    print("   Dans cette réponse : aucune erreur, douze avertissements (des noms de Mathlib dépréciés), « code 0 ».")
    tab = re.findall(r"^\| [^|`]*`\w+` \(`(\w+)`\) \| démontré \| (\d) \([^|]*\) \| (\d) \| [^|]* \| (\d+) \(lignes (\d+)–(\d+)\) \|", R, flags=re.M)
    assert len(tab) == 18, len(tab)
    for th, lot, lect, n, a, b in tab:
        assert (pos[th][2], pos[th][3]) == (int(a), int(b)) and int(n) == int(b) - int(a) + 1, (th, pos[th], a, b)
    app = re.findall(r"^- `(\w+)` \(lignes (\d+)–(\d+)\) :$", R, flags=re.M)
    assert len(app) == 16
    for nom, a, b in app:
        assert (pos[nom][2], pos[nom][3]) == (int(a), int(b)), (nom, pos[nom], a, b)
    long_ = {th: int(n) for th, lot, lect, n, a, b in tab}; lots = {th: int(lot) for th, lot, lect, n, a, b in tab}
    lapp = sum(int(b) - int(a) + 1 for nom, a, b in app)
    print(f"   Les lignes que le rapport donne pour les 18 preuves et les {len(app)} appoints sont celles du fichier.")
    print(f"   Les 18 preuves font {sum(long_.values())} lignes, de {min(long_.values())} à {max(long_.values())} ; les {len(app)} appoints, {lapp} lignes.")
    print(f"   Le fichier a {len(D)} déclarations ; la partie neuve va de la ligne {l1} à la fin : {nl - l1 + 1} lignes.")
    J["lean"] = {"lignes": nl, "octets": octets, "sha": h3, "longueurs": long_, "lots": lots, "appoints": len(app), "lignes_appoints": lapp,
                 "lignes_preuves": sum(long_.values()), "declarations": len(D), "neuf": nl - l1 + 1, "bloc": [l1, l2]}

    # ---------------------------------------------------------------- 3. les appuis
    print("\n3. Les appuis : quelle preuve cite quelle autre.")
    theoremes = [d[0] for d in D if d[1] == "theorem"] + [d[0] for d in D if d[1] == "noncomputable def" and d[0].startswith(("appliQ", "polyDe"))]
    corps = lambda n: "\n".join(lignes[pos[n][2] - 1:pos[n][3]])
    cite = {}
    for n in theoremes:
        c = re.sub(r"--.*", "", corps(n))
        cite[n] = {x for x in theoremes if x != n and re.search(r"(?<![\w.])" + re.escape(x) + r"(?![\w'])", c)}
        assert all(pos[x][2] < pos[n][2] for x in cite[n]), n

    def ferme(n, vu=None):
        vu = set() if vu is None else vu
        for x in cite[n]:
            if x not in vu:
                vu.add(x); ferme(x, vu)
        return vu

    par_nom = {e[2]: e[0] for e in ENONCES}; anciens = [d[0] for d in D if d[1] == "theorem" and d[3] < l1]
    print(f"   {'':<16}{'preuve':<26}{'lignes':>7}{'lot':>5}   s'appuie, directement ou par un appoint, sur")
    for num, phrase, th, quoi in ENONCES:
        tout = {y for y in ferme(th) if y in par_nom or y in anciens}
        directs = set()
        for x in cite[th]:
            directs |= ({x} if (x in par_nom or x in anciens) else {y for y in ferme(x) if y in par_nom or y in anciens})
        assert PLAN.get(th, set()) <= directs, (th, PLAN.get(th, set()) - directs)
        txt = ", ".join(sorted((par_nom.get(x, x) for x in directs), key=lambda s: (not s.startswith("H"), int(s[1:]) if s[1:].isdigit() else 0, s)))
        print(f"   {num:<16}{th:<26}{long_[th]:>7}{lots[th]:>5}   {txt or 'aucun énoncé'}")
    F = ferme("exposant_un_demi")
    assert {e[2] for e in ENONCES[:15]} <= F
    du_vieux = sorted(x for x in F if x in anciens)
    assert du_vieux == ["arithmetique", "pas_sept_compte"], du_vieux
    assert ferme("redonne_le_cas_premier") == set()
    print("   Chaque appui prévu par le plan est bien cité. La forme nette s'appuie, directement ou non, sur le théorème et sur")
    print(f"   les quatorze énoncés. Du fichier de la fois d'avant, elle ne se sert que de deux théorèmes : {', '.join(du_vieux)}.")
    print("   Les dérivées ordinaires, la règle du pas 3 et les treize énoncés modulo p n'y servent plus : la démonstration sur")
    print("   tout corps fini est une seconde démonstration, pas un ajout à la première. « redonne_le_cas_premier » dit que")
    print("   l'ancien théorème en découle ; sa preuve ne cite aucun autre énoncé du fichier.")
    J["appuis"] = {th: sorted(cite[th]) for th in theoremes if th in par_nom}

    # ---------------------------------------------------------------- 4. les poids
    print("\n4. La preuve de novembre : le fait sur les poids.")
    print("   Lean affiche l'énoncé : pour tout rang j ≤ 2·m et toute place infinie σ de E, le poids w_j(σ) vaut au plus 2·b.")
    print("   C'est ce qu'on avait lu dans le nom. Sa preuve tient en une ligne et cite deux lemmes écrits à la main :")
    print("   « w_le_nominalWeight_add » et « nominalWeight_add_le ». Nous y lisons : le poids vaut au plus un poids nominal plus")
    print("   un terme, et cette somme au plus 2·b. Ces deux lemmes ne sont pas lus : nous ne savons pas si le poids approche 2·b.")
    print("   La commande qui relève les comparaisons de tailles n'a parcouru que l'énoncé lui-même : son zéro ne dit rien d'eux.")

    # ---------------------------------------------------------------- 5. en chiffres
    print("\n5. Ce que le théorème dit en chiffres, hors des corps à p éléments.")
    print("   La forme nette acceptée : sur un corps fini de caractéristique impaire, à q éléments, pour f de degré impair d,")
    print("   et N = le nombre de couples (x, y) avec y² = f(x) :   |N − q| ≤ 5·d·√q.   La borne de Weil : (d − 1)·√q.")
    print()
    print("   a) Une même courbe, y² = x³ + x + 1, sur les corps à p, p², p³… éléments. « prédit » : ce que donne, à partir du")
    print("      seul compte sur le corps à p éléments, la récurrence t_n = t_1·t_(n−1) − p·t_(n−2), avec N = q − t_n.")
    print("      Cette récurrence vient de la fonction zêta de la courbe : une théorie qui n'est pas écrite dans le fichier Lean.")
    print(f"      {'p':>3} {'n':>2} {'q':>5} {'N compté':>9} {'N prédit':>9} {'|N − q|':>8} {'2·√q':>7} {'15·√q':>8}")
    tours = []
    for p, nmax in ((3, 5), (5, 3), (7, 3), (11, 2), (13, 2)):
        t = [2, None]
        for n in range(1, nmax + 1):
            F = sc.Corps(p, n); chi, nb = caractere(F); q = F.q
            N, S = points(F, [1, 1, 0, 1], chi, nb)
            assert N == q + S                                                              # N = q + Σ χ(f(x))
            if n == 1:
                t[1] = q - N
            else:
                t.append(t[1] * t[n - 1] - p * t[n - 2])
            assert N == q - t[n], (p, n, N, q - t[n])
            assert abs(N - q) <= 2 * math.sqrt(q) + 1e-9 and abs(N - q) <= 15 * math.sqrt(q)
            print(f"      {p:>3} {n:>2} {q:>5} {N:>9} {q - t[n]:>9} {abs(N - q):>8} {fr(2 * math.sqrt(q), 1):>7} {fr(15 * math.sqrt(q), 1):>8}")
            tours.append((p, n, q, N))
    print(f"      Les {len(tours)} comptes sont ceux que la récurrence prédit, et tous sous 2·√q.")
    print()
    print("   b) Tous les polynômes x³ + a·x² + b·x + c, sur sept corps qui ne sont pas des corps à p éléments.")
    print(f"      {'q':>5} {'courbes':>10} {'plus grand |N − q|':>19} {'2·√q':>7} {'borne démontrée':>16} {'pour ℓ':>7} {'5·d·√q':>8}")
    ext = []; total = 0
    for p, n in ((3, 2), (5, 2), (3, 3), (7, 2), (3, 4), (11, 2), (5, 3)):
        F = sc.Corps(p, n); chi, nb = caractere(F); q = F.q; x = np.arange(q)
        x2 = F.mul[x, x]; x3 = F.mul[x2, x]; pire = 0
        for a in range(q):
            ax2 = F.add[x3, F.mul[a, x2]]
            for b in range(q):
                v = F.add[ax2, F.mul[b, x]]                                                 # x³ + a·x² + b·x, pour tout x
                S = chi[F.add[v[:, None], x[None, :]]].sum(axis=0)                          # pour tout c : Σ_x χ(v + c)
                pire = max(pire, int(np.abs(S).max()))
        hasse = math.isqrt(4 * q); bb, l = sd.meilleure(q, 3)
        assert pire <= hasse and pire <= bb and pire <= 15 * math.sqrt(q)
        print(f"      {q:>5} {mil(q ** 3):>10} {pire:>19} {fr(2 * math.sqrt(q), 1):>7} {fr(bb, 1):>16} {l:>7} {fr(15 * math.sqrt(q), 1):>8}")
        ext.append((q, pire, hasse, float(bb), l)); total += q ** 3
    atteint = sum(1 for e in ext if e[1] == e[2])
    print(f"      {mil(total)} courbes en tout. Le plus grand écart ne dépasse jamais 2·√q ; il vaut sa partie entière sur {atteint} des {len(ext)} corps.")
    r1 = [e[3] / e[1] for e in ext]; r2 = [15 * math.sqrt(e[0]) / e[1] for e in ext]
    print(f"      La borne démontrée, avec le meilleur ℓ, vaut de {fr(min(r1), 1)} à {fr(max(r1), 1)} fois cet écart ; sa forme nette, de {fr(min(r2), 1)} à {fr(max(r2), 1)} fois.")
    J["chiffres"] = {"tours": tours, "ext": ext, "total": total, "atteint": atteint, "r1": [min(r1), max(r1)], "r2": [min(r2), max(r2)]}

    print("\nBilan.")
    print("  Lean a accepté, d'après le rapport, les quatorze énoncés du plan, le théorème et ses trois suites, tels qu'écrits.")
    print("  Ce programme a contrôlé le fichier publié, son empreinte et ce que dit son énoncé final ; pas les preuves.")
    print("  Le théorème borne un nombre de points. Il est connu depuis les années 1970, et sa constante est trop grande.")
    print("  Il ne dit rien de la fonction zêta de Riemann, ni de la raison du ½ dans la preuve de novembre.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
