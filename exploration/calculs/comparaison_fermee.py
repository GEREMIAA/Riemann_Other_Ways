#!/usr/bin/env python3
"""comparaison_fermee.py : la perte locale, les deux côtés de la comparaison dans Lean

Suite de perte_locale.py et de troisieme_cas_demontre.py. Il lit le rapport verification/fermer_la_comparaison.md
(26 décembre 2026, au soir), sa marche à suivre, les deux rapports précédents, les fichiers lean/Minoration.lean et
lean/SommePremiers.lean, et deux sorties de calcul : besoin_total.txt et essai_minoration.txt. Il fait six choses :
  1. il contrôle le rapport et le fichier Lean publié : verdicts, axiomes, empreinte, aucun raccourci, Mathlib seul ;
  2. il vérifie que les six énoncés d'arithmétique sont ceux de la marche à suivre, au caractère près ;
  3. il reconstitue en entier les deux fichiers d'appoint, celui du matin et celui du soir, et retrouve leurs empreintes ;
     il vérifie les huit énoncés du soir, le texte du besoin, et relève ce que chaque preuve cite ;
  4. il rappelle les essais sur des nombres qui avaient précédé ;
  5. il compare chaque borne démontrée à la somme entière, calculée pour le plus petit couple que les énoncés permettent ;
  6. il fait le compte aux tailles de la preuve : la perte permise, minorée, divisée par le besoin, majoré.

usage : python comparaison_fermee.py [--json sortie.json]        (quelques secondes)
La sortie publiée est comparaison_fermee.txt.

HONNÊTETÉ. Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport, tel quel. Les deux fichiers d'appoint
importent la preuve de novembre : nous retrouvons leurs empreintes, nous ne pouvons pas les faire relire. Le point 5 est un
calcul fini, pour un seul triplet. Le point 6 est un calcul sur des tailles, lues dans la preuve par le dossier : Lean
n'a pas vu ce quotient. Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, re, json, math, hashlib

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import chaine_tendue as ct

fr = lambda v, n=3: f"{float(v):.{n}f}".replace(".", ",").replace("-", "−")
mil = lambda v: f"{v:,}".replace(",", " ")
EXP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v, n=1):
    e = math.floor(math.log10(v)); a = round(v / 10 ** e, n)
    if a >= 10:
        a /= 10; e += 1
    return fr(a, n) + "·10" + str(e).translate(EXP)


E_MIN = "a426265d5ebe50ac64c8a103403d8693c9d02cf0a7deea2f6b16b0e060f8c84b"      # Minoration.lean
E_P4 = "170a88b828ac938fdd8f26a5dddc60d85c8b8195c37accbd2861573f0a8db5ee"       # Perte4.lean, le fichier d'appoint du soir
E_P3 = "2fa5d7adea5b41162e90cb2c79dc529e151efdd1ada1b98f23d2029b1a8f8251"       # Perte3.lean, celui du matin
E_P1 = "b6bbe3c3305db9d0cb0fa0095f8e7edb761601cfd041a4b0832315db7fbf0e9c"       # Perte.lean, celui du 24 décembre
TROIS = "depends on axioms: [propext, Classical.choice, Quot.sound]"
S = [("S1", "StirlingBas", "stirling_bas"), ("S2", "FactorielleHaut", "factorielle_haut"), ("S3", "LogParValuations", "log_par_valuations"),
     ("S4", "ValuationsSansPoids", "valuations_sans_poids"), ("S5", "LogEntier", "log_entier"), ("S6", "BorneDeC", "borne_de_c")]
T = [("L0", "ValuationDuGrandProduit", "valuation_du_grand_produit"), ("T1", "SommePermise", "somme_permise"),
     ("T2", "PermisMinore", "permis_minore"), ("T3", "PermisMajore", "permis_majore"), ("B1", "PremierAuPlus2b", "premier_au_plus_2b"),
     ("B2", "TermeDesDeuxPremiersCas", "terme_des_deux_premiers_cas"), ("B3", "UnTermeDuBesoin", "un_terme_du_besoin"),
     ("T4", "BesoinTotal", "besoin_total")]
APPOINT = ["grandProduit_ne_zero", "log_grandProduit", "borne_produit"]
ANCIENS = ["quotient_le_lambdaLoss", "lambdaLoss_le_quotient", "somme_du_troisieme_cas"]
PHRASES = [
    "Les six énoncés S1 à S6 sont **démontrés, sans adaptation d'énoncé**.",
    "Les huit énoncés L0, T1, T2, T3, B1, B2, B3 et T4 sont **démontrés, sans adaptation d'énoncé et sans hypothèse**, à la deuxième lecture.",
    "**B2 passe avec la constante 160 000 telle quelle.**",
    "**Aucun énoncé adapté, aucune hypothèse ajoutée.**",
    "`<volume>/appoint/perte/Minoration.lean` : **127 lignes, 5363 octets**, sha256 `" + E_MIN + "`.",
    "`<volume>/appoint/perte/Perte4.lean` : **812 lignes, 38084 octets**, sha256 `" + E_P4 + "`.",
    "Lignes 1 à 219 : les lignes 1 à 219 de `Perte3.lean`, identiques",
    "Lignes 220 à 221 : une ligne vide et un commentaire.",
    "**Lignes 222 à 337 : le premier fichier, de `namespace Minoration` à `end Minoration`** (ses lignes 5 à 120).",
    "Lignes 338 à 437 : les lignes 220 à 319 de `Perte3.lean`, identiques",
    "mêmes mots, aux blancs près : True",
    "| `import Mathlib` seul | 21:00:48 | 108,28 s | 0 |",
    "Toute la séance, de la première lecture au dernier contrôle, a tenu entre 21:00 et 21:10.",
]
# La ligne 221 du fichier du soir est un commentaire que le rapport ne recopie pas. Nous l'avons retrouvée par essais :
# c'est la seule, parmi nos essais de 120 octets, qui donne l'empreinte du rapport. Le contrôle est au point 3.
LIGNE_221 = "-- Partie 1 bis : le premier fichier de cette séance, de `namespace Minoration` à `end Minoration`, recopié tel quel."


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
    """nom → texte de chaque « def Nom … := … », jusqu'à la première ligne qui ne commence pas par un blanc"""
    return {m.group(1): m.group(0).rstrip() for m in re.finditer(r"^def (\w+)[^\n]*:=\n(?:[ \t]+\S.*\n)+", texte, flags=re.M)}


def blocs_lean(texte):
    return re.findall(r"```lean\n(.*?)\n```", texte, flags=re.S)


def empreinte(lignes):
    return hashlib.sha256(("\n".join(lignes) + "\n").encode("utf-8")).hexdigest()


def corps_des_preuves(texte, noms):
    """nom → texte de « theorem nom », jusqu'au commentaire de documentation suivant ou à la fin des preuves"""
    c = {}
    for n in noms:
        a = texte.index(f"theorem {n} ")
        z = min(x for x in (texte.find("/-- ", a), texte.find("\n#print axioms", a), texte.find("\nend ", a)) if x > 0)
        c[n] = texte[a:z].rstrip()
    return c


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    V = os.path.join(ICI, "..", "verification")
    lire = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
    R = lire(V, "fermer_la_comparaison.md"); Mq = lire(V, "fermer_la_comparaison_pour_claude_code.md")
    R3 = lire(V, "la_somme_du_troisieme_cas.md"); R1 = lire(V, "la_perte_locale.md")
    F = lire(ICI, "..", "lean", "Minoration.lean"); SP = lire(ICI, "..", "lean", "SommePremiers.lean")
    J = {}
    print("La perte locale : les deux côtés de la comparaison dans Lean")
    print("Sources : verification/fermer_la_comparaison.md, sa marche à suivre, les rapports du 24 et du 26 décembre au matin,")
    print("lean/Minoration.lean, lean/SommePremiers.lean, besoin_total.txt, essai_minoration.txt.")
    print("(Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport.)")

    # ---------------------------------------------------------------- 1. le rapport et le fichier
    manque = [p for p in PHRASES if p not in R]
    assert not manque, manque
    blocs = blocs_lean(R)
    final = [b for b in blocs if b.startswith("import Mathlib\n") and "end Minoration" in b]
    assert len(final) == 1 and final[0] + "\n" == F
    lignes = F.split("\n")[:-1]
    assert hashlib.sha256(F.encode("utf-8")).hexdigest() == E_MIN and len(lignes) == 127 and len(F.encode("utf-8")) == 5363
    nu = sans_les_commentaires(F)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", nu, flags=re.M)
    assert re.findall(r"^import .*$", F, flags=re.M) == ["import Mathlib"]
    assert not re.search(r"lambdaLoss|\bMain\b|\bLift\b|grh|Perte", nu) and not re.search(r"\bsimp\b", nu)
    for _, _, th in S:
        assert f"#print axioms Minoration.{th}" in F and f"'Minoration.{th}' " + TROIS in R, th
    lectures = dict(re.findall(r"^\| (\w+) `\w+` \| `\w+` \| démontré \| (\d)", R, flags=re.M))
    assert len(lectures) == 14 and [k for k in lectures if lectures[k] == "2"] == ["S1", "T3", "B1", "B2", "B3", "T4"]
    print("\n1. Le rapport et le fichier publié.")
    print(f"   lean/Minoration.lean est, caractère pour caractère, le fichier recopié dans le rapport : {len(lignes)} lignes, {mil(len(F.encode('utf-8')))} octets,")
    print("   et son empreinte sha256 est celle que le rapport donne. Il n'importe que Mathlib, ne cite aucun nom de la preuve de")
    print("   novembre, et ne contient, hors commentaires, ni « sorry », ni « axiom », ni « native_decide », ni aucun « simp ».")
    print("   Lean répond pour ses six théorèmes : [propext, Classical.choice, Quot.sound].")
    print("   Le rapport dit : quatorze énoncés démontrés, aucun adapté, aucune hypothèse ajoutée. Huit preuves ont été acceptées")
    print("   à la première lecture. Trois ont été corrigées, pour la forme : S1 (un argument explicite dans ce Mathlib), T3 (une")
    print("   réécriture qui portait sur le mauvais produit) et B1 (un nom ambigu). Trois attendaient les précédentes : B2, B3, T4.")
    print("   Durées : 108 secondes pour un fichier qui ne contient que « import Mathlib », puis de 5 à 37 secondes par lecture ;")
    print("   la séance entière a tenu en dix minutes.")
    J["fichier"] = {"lignes": len(lignes), "octets": len(F.encode("utf-8")), "empreinte": E_MIN, "lectures": lectures}

    # ---------------------------------------------------------------- 2. les six énoncés
    donnes = blocs_lean(Mq)
    d1 = definitions([b for b in donnes if b.startswith("import Mathlib\n")][0] + "\n"); p1 = definitions(F)
    assert list(d1) == [e[1] for e in S] == list(p1) and all(d1[n] == p1[n] for n in d1)
    c1 = corps_des_preuves(F, [e[2] for e in S])
    cite1 = {th: [t for _, _, t in S if t != th and re.search(r"\b" + t + r"\b", c1[th])] for th in c1}
    assert cite1["valuations_sans_poids"] == ["log_par_valuations"] and sum(len(v) for v in cite1.values()) == 1
    for th, nom in (("stirling_bas", "Real.pow_div_factorial_le_exp"), ("factorielle_haut", "Nat.factorial_le_pow"),
                    ("log_par_valuations", "Real.log_nat_eq_sum_factorization"), ("log_entier", "Nat.pow_log_le_self"), ("borne_de_c", "Nat.div_mul_le_self")):
        assert nom in c1[th], (th, nom)
    print("\n2. Les six énoncés d'arithmétique sont ceux de la marche à suivre, au caractère près : aucun n'a été retouché.")
    dit = {"S1": "n·log n − n ≤ log n!                                      par la série de l'exponentielle (Mathlib)",
           "S2": "log n! ≤ n·log n                                          par n! ≤ nⁿ (Mathlib)",
           "S3": "la somme des valuations de N, fois log p, vaut log N     par la factorisation (Mathlib)",
           "S4": "sur des nombres premiers, la somme des valuations de N vaut au plus log N/log 2      par S3",
           "S5": "(log entier de H en base l, plus 1)·log l ≤ log H + log l",
           "S6": "la partie entière de 2b/⌊h/5⌋ vaut au plus 12,5·b/h, dès que h ≥ 20"}
    for sigle, nom, th in S:
        print(f"      {sigle}  {len(c1[th].splitlines()):>2} lignes   {dit[sigle]}")
    J["citations1"] = cite1

    # ---------------------------------------------------------------- 3. les deux fichiers d'appoint, reconstitués
    perte = [b for b in blocs_lean(R1) if b.startswith("import Main\n") and "end Perte" in b][0].split("\n")
    assert empreinte(perte) == E_P1 and len(perte) == 254
    tete, milieu = blocs[0].split("\n"), blocs[1].split("\n")
    assert tete[:2] == ["import Main", "import Mathlib"] and milieu[3] == "namespace Perte" and len(tete) == len(milieu) == 6
    sp = SP.split("\n")[:-1]; a, z = sp.index("namespace SommePremiers"), sp.index("end SommePremiers")
    neuve3 = [b for b in blocs_lean(R3) if b.startswith("-- Partie 3 : P3.")][0].split("\n")
    P3 = tete + sp[a:z + 1] + milieu + perte[197:246] + neuve3
    assert len(P3) == 324 and empreinte(P3) == E_P3
    neuve = blocs[-1].split("\n")
    assert neuve[0] == "-- Partie neuve : fermer la comparaison." and neuve[-1] == "end Perte" and len(neuve) == 375
    a, z = lignes.index("namespace Minoration"), lignes.index("end Minoration")
    assert (a, z) == (4, 119) and len(LIGNE_221.encode("utf-8")) == 120
    P4 = P3[:219] + ["", LIGNE_221] + lignes[a:z + 1] + P3[219:319] + neuve
    assert len(P4) == 812 and len(("\n".join(P4) + "\n").encode("utf-8")) == 38084 and empreinte(P4) == E_P4
    T4 = "\n".join(P4) + "\n"; nu4 = sans_les_commentaires(T4); N = "\n".join(neuve) + "\n"; nuN = sans_les_commentaires(N)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", nu4, flags=re.M)
    assert re.findall(r"^import .*$", T4, flags=re.M) == ["import Main", "import Mathlib"]
    assert len(re.findall(r"\bsimp\b", nuN)) == len(re.findall(r"\bsimp only \[", nuN)) == 1
    d2 = definitions([b for b in donnes if b.startswith("/-- Le grand produit")][0] + "\n"); p2 = definitions(N)
    attendus = ["grandProduit", "besoin"] + [e[1] for e in T]
    assert list(d2) == attendus == list(p2) and all(d2[n] == p2[n] for n in d2)
    # le texte du besoin : celui de l'hypothèse hy de l'énoncé du 24 décembre, à deux noms près
    hy = re.search(r"\(hy : \(if ℓ ≤ Q then(.*?)else 0 : ℕ\) ≤ y\)", "\n".join(perte), flags=re.S)
    assert hy, "hy introuvable"
    mots = lambda s: s.replace("(", " ( ").replace(")", " ) ").split()
    hy_mots = mots(("if ℓ ≤ Q then" + hy.group(1) + "else 0").replace("finrank O L", "rang").replace("ℓ", "l"))
    assert hy_mots == mots(p2["besoin"].split(":=\n", 1)[1]), "le besoin n'est pas l'hypothèse hy"
    for _, _, th in T:
        assert f"'Perte.{th}' " + TROIS in R and f"#print axioms {th}" in N, th
    for th in ANCIENS:
        assert f"'Perte.{th}' " + TROIS in R
    c2 = corps_des_preuves(N, [e[2] for e in T] + APPOINT)
    tous = [e[2] for e in T] + APPOINT + ANCIENS + ["Minoration." + e[2] for e in S] + ["SommePremiers.logs_jusqu_a"]
    cite2 = {th: [t for t in tous if t != th and re.search(r"(?<![\w.])" + re.escape(t) + r"\b", c2[th])] for th in c2}
    assert cite2["besoin_total"] == ["valuation_du_grand_produit", "permis_majore", "un_terme_du_besoin", "grandProduit_ne_zero",
                                     "quotient_le_lambdaLoss", "lambdaLoss_le_quotient", "somme_du_troisieme_cas",
                                     "Minoration.valuations_sans_poids", "Minoration.borne_de_c", "SommePremiers.logs_jusqu_a"]
    assert cite2["permis_minore"] == ["log_grandProduit", "Minoration.stirling_bas"]
    assert "160000" in p2["TermeDesDeuxPremiersCas"] and "borne_produit (4 * 10 ^ 4)" in c2["terme_des_deux_premiers_cas"]
    print("\n3. Les deux fichiers d'appoint, reconstitués en entier.")
    print("   Ils importent la preuve de novembre : ils ne sont pas publiés à part, et le contrôle automatique ne peut pas les relire.")
    print("   Mais les rapports en donnent tous les morceaux, et nous pouvons les recoller :")
    print("      le fichier du 26 au matin   324 lignes   son empreinte est celle des deux rapports")
    print("      le fichier du 26 au soir    812 lignes   son empreinte est celle du rapport")
    print("   Pour le second, le rapport ne recopie pas la ligne 221, un commentaire de 120 octets. Nous l'avons retrouvée par")
    print("   essais ; avec elle, l'empreinte est la bonne. Le fichier du soir ne contient, hors commentaires, ni « sorry », ni")
    print("   « axiom », ni « native_decide ». Sa partie neuve emploie un seul « simp », avec la liste de ses lemmes.")
    print("   Les deux définitions et les huit énoncés du soir sont ceux de la marche à suivre, au caractère près.")
    print("   Le texte du besoin est, mot pour mot, l'hypothèse de l'énoncé récrit du 24 décembre, où « rang » remplace")
    print("   « finrank O L » et « l » remplace « ℓ » : nous l'avons comparé au fichier du 24, reconstitué lui aussi.")
    print("   Lean répond pour les huit théorèmes, et pour les trois du matin : [propext, Classical.choice, Quot.sound].")
    print("   Ce que chaque preuve cite, parmi les énoncés du dossier :")
    for sigle, nom, th in T:
        print(f"      {sigle}  {th:<28} {len(c2[th].splitlines()):>2} lignes   " + (", ".join(x.replace("Minoration.", "").replace("SommePremiers.", "") for x in cite2[th]) or "aucun"))
    print("   Trois lemmes d'appoint s'y ajoutent, démontrés : le grand produit n'est pas nul ; son logarithme, séparé en deux ;")
    print("   la forme commune des deux premiers cas. Dans B2, la constante 160 000 est atteinte exactement : 4·(4·10⁴).")
    print("   T4 emploie la somme du troisième cas, démontrée le matin, comme un théorème : il n'a aucune hypothèse de plus.")
    J["citations2"] = cite2; J["appoint"] = {"lignes3": len(P3), "lignes4": len(P4)}

    # ---------------------------------------------------------------- 4. les essais qui avaient précédé
    essai = lire(ICI, "essai_minoration.txt")
    for mot in ("S1, S2 :", "S3, S4 :", "S5 :", "S6 :", "B1, B2, B3 :", "Rapport au plus 0,96.", "vaut au plus 0,98"):
        assert mot in essai, mot
    print("\n4. Les essais sur des nombres, faits avant la séance (essai_minoration.py, près de trois minutes).")
    print("   Les six énoncés d'arithmétique et trois des huit autres avaient été essayés sur des tirages : tous tenaient.")
    print("   Les plus serrés : S5, où l'égalité est atteinte ; B2, à 0,98 de sa borne ; S6, à 0,96.")
    print("   Cette fois encore, Lean n'a corrigé aucun énoncé.")

    # ---------------------------------------------------------------- 5. les bornes et la somme entière, pour un triplet
    Sm = [dict(zip(l.split()[0::2], l.split()[1::2])) for l in lire(ICI, "besoin_total.txt").splitlines() if l.strip()]
    h, b, Q = int(Sm[0]["h"]), int(Sm[0]["b"]), int(Sm[0]["Q"])
    assert all((int(s["h"]), int(s["b"]), int(s["Q"])) == (h, b, Q) for s in Sm) and b == 9801 * h ** 6
    assert int(Sm[0]["lo"]) == 0 and all(Sm[i]["hi"] == Sm[i + 1]["lo"] for i in range(len(Sm) - 1)) and int(Sm[-1]["hi"]) == 2 * b + 1
    tot = lambda k: sum(float(s[k]) for s in Sm); ent = lambda k: sum(int(s[k]) for s in Sm)
    A1, A2, A3, A3p, LG = (tot(k) for k in ("A1", "A2", "A3", "A3p", "LG")); Vs = ent("V"); npr = ent("premiers")
    cas = [ent("cas" + str(i)) for i in (1, 2, 3, 4)]
    L2b = math.log(2 * b); lh = math.log(h)
    gp = math.lgamma(2 * b + 1) + h ** 3 * sum(math.log(k) for k in range(b - 30 * h ** 3 + 1, b + 30 * h ** 3 + 1))
    assert sum(cas) == npr and abs(LG / gp - 1) < 1e-12
    t2 = (2 * b * L2b - 2 * b) / gp; t3 = gp / (3 * b * L2b); s4 = Vs / (gp / math.log(2))
    deux = 2e4 * A1 + 4e4 * A2
    rb2 = deux / (160000 * L2b * Vs / Q); r1 = deux / (700000 * b * L2b ** 2 / Q); r2 = 11 * A3 / (1100 * b * lh); r3 = 11 * A3p / (200 * b / h)
    assert max(t2, t3, s4, rb2, r1, r2, r3) < 1 and abs(r1 / (rb2 * s4 * t3 * (480000 / math.log(2)) / 700000) - 1) < 1e-9
    print(f"\n5. Les bornes démontrées et la somme entière, pour h = {h}, b = 9801·h⁶ = {mil(b)} et Q = {Q}.")
    print(f"   besoin_total.c parcourt les {mil(npr)} nombres premiers jusqu'à 2b, et calcule chaque valuation sans")
    print(f"   simplification. Par cas : {mil(cas[0])}, {mil(cas[1])}, {mil(cas[2])} et {mil(cas[3])}.")
    print(f"   T1  la somme des v·ln l vaut {sci(LG, 4)} ; le logarithme du grand produit, calculé à part, lui est égal à 10⁻¹² près.")
    print(f"   T2  la minoration 2b·ln(2b) − 2b vaut {fr(t2, 4)} fois ce logarithme : elle est presque atteinte.")
    print(f"   T3  ce logarithme vaut {fr(t3, 3)} fois la majoration 3b·ln(2b).")
    print(f"   S4  la somme des valuations vaut {fr(s4, 3)} fois ln(grand produit)/ln 2.")
    print("   T4  le besoin entier, morceau par morceau, pour tout choix de μ, du rang et de W :")
    print(f"          les deux premiers cas          {fr(r1, 3)} fois leur borne, 700 000·(rang/Q)·b·ln(2b)²")
    print(f"          le troisième cas, part en μ     {fr(r2, 3)} fois la sienne, 1 100·μ·b·ln h")
    print(f"          le troisième cas, part en rang  {fr(r3, 2)} fois la sienne, 200·rang·(W + 1)·b/h")
    print(f"       La borne des deux premiers cas est large de quatre façons : terme à terme ({fr(rb2, 2)}, par B2), puis par S4 ({fr(s4, 2)}),")
    print(f"       par T3 ({fr(t3, 2)}), et par l'arrondi de 480 000/ln 2 à 700 000 ({fr(480000 / math.log(2) / 700000, 2)}).")
    print("   Ce triplet essaie les énoncés, qui valent dès h = 20. Ce n'est pas une taille de la preuve : le lemme y demande")
    print("   que h dépasse 99·(Q² + m), et b serait hors de portée d'un parcours.")
    J["somme"] = {"h": h, "b": b, "Q": Q, "premiers": npr, "cas": cas, "LG": LG, "t2": t2, "t3": t3, "s4": s4, "rb2": rb2, "r1": r1, "r2": r2, "r3": r3}

    # ---------------------------------------------------------------- 6. aux tailles de la preuve
    # Les hypothèses de T4 suivent de celles du lemme : 99·(Q·Q + (W + 1)·Q + Q + W + m) ≤ h avec Q ≥ 1 donne h ≥ 297 ;
    # 99·h³ ≤ G et 99·(G·h³ + G) ≤ b donnent 9801·h⁶ ≤ b. Et (W + 1)·Q ≤ h/99.
    assert 99 * (1 + 1 + 1) >= 20 and 99 * 99 == 9801
    pts = ct.PTS; lean_seul = []; avec_g = []; pire_delta = -1e300
    for p in pts:
        B, X = float(p["B"]), float(p["X"])
        lnh = 40 * X + 25                       # ln h₂ ≤ 40·ln x + 25
        ln_delta = math.log(160) + (X / 2 + 2) - 5 * X          # ln de 160·m/t, avec ln m ≤ X/2 + 2 et ln t ≥ 5·X
        pire_delta = max(pire_delta, ln_delta + 4 * X)          # … comparé à x⁻⁴
        l2b = B - 2 + math.log(2)               # ln(2·b₁), avec b₁ ≥ b/e²
        lean_seul.append(2e6 * (l2b - 1) / (1100 * lnh))        # le facteur (1 + δ) est égal à 1 à la précision du calcul
        avec_g.append((2e6 * (l2b - 1) + 20e6 * (B - 2)) / (1100 * lnh))
    assert pire_delta < 0 and min(lean_seul) > 1e13
    brut = 2e6 / (1100 * 40); brut_g = 22e6 / (1100 * 40)
    print("\n6. Aux tailles de la preuve : un quotient de deux bornes démontrées, calculé sur des tailles.")
    print("   Le lemme est employé avec Q = k·t, h = h₂, b = b₁ et, pour la ligne, μ au plus égal à rang·m/k (rapport du 20 décembre).")
    print("   Ses propres conditions donnent celles de T4 : h ≥ 99·3, et b ≥ 99·(99·h³·h³) = 9801·h⁶. Elles donnent aussi")
    print("   (W + 1)·Q ≤ h/99 et ln(2b) < m/2. Au-delà de 2b, la valuation est nulle (B1), et le besoin aussi : la somme sur")
    print("   tous les nombres premiers est une somme finie. Par unité de rang, T4 dit donc que le besoin, additionné sur tous")
    print("   les nombres premiers avec le poids ln ℓ, vaut au plus")
    print("        (m/k)·b·(1 100·ln h + (2,03 + 175 000·m)/t),   soit   1 100·(m/k)·b·ln h·(1 + δ),   avec δ < 160·m/t.")
    print("   D'après les tailles lues dans Lean (m au plus e²·√x, t au moins x⁵), δ est plus petit que x⁻⁴ aux " + str(len(pts)) + " points de la")
    print("   grille : les deux premiers cas et la part en rang ne pèsent rien devant le compte des sauts.")
    print("   La perte permise, elle, vaut 10⁶·(m/k)·(b·v(g) + λ) par nombre premier. Sa seconde part, additionnée de même, est")
    print("   10⁶·(m/k) fois le logarithme du grand produit (T1), donc au moins 10⁶·(m/k)·(2b·ln(2b) − 2b) (T2).")
    print(f"   Quotient des deux bornes : 2·10⁶·(ln(2b) − 1)/(1 100·ln h), avec ln h ≤ 40·ln x + 25 : environ {fr(brut, 0)}·ln b/ln x.")
    print(f"   Sur la grille : de {sci(min(lean_seul))} à {sci(max(lean_seul))}.")
    print("   En comptant aussi la première part, b·ln g avec g au moins b²⁰ (lue dans la définition, sans énoncé de nous dans")
    print(f"   Lean) : environ {fr(brut_g, 0)}·ln b/ln x ; sur la grille, de {sci(min(avec_g))} à {sci(max(avec_g))}.")
    print(f"   Le 25 décembre, l'estimation disait 6 250 : la borne démontrée du troisième cas compte large, d'un facteur {fr(1100 / 88, 1)}.")
    print("   Ce qui compte pour l'exposant ne change pas : le besoin est en b·ln h, la perte permise en b·ln b.")
    J["tailles"] = {"facteur": brut, "facteur_g": brut_g, "min": min(lean_seul), "max": max(lean_seul), "min_g": min(avec_g), "max_g": max(avec_g), "points": len(pts)}

    print("\nCe que ça ne montre pas.")
    print("   Lean a accepté une minoration et une majoration ; il n'a pas vu leur quotient, qui dépend de tailles lues dans la preuve.")
    print("   Le besoin est celui d'un lemme, le défaut cristallin : d'après notre lecture, les nombres premiers qui divisent g")
    print("   relèvent d'un autre cas, que nous n'avons pas repris. La preuve de novembre n'est pas récrite avec une perte plus petite. Et la chaîne ne")
    print("   pouvait pas être plus longue pour autant : deux autres comparaisons la tiennent à ½ + 0,9·ε.")
    print("   Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
