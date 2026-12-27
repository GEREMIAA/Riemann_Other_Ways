#!/usr/bin/env python3
"""perte_entiere.py : la perte locale entière, et son quotient par le besoin, vus par Lean

Suite de comparaison_fermee.py. Il lit le rapport verification/la_perte_entiere.md (27 décembre 2026), sa marche à
suivre, les rapports précédents et lean/Minoration.lean. Il fait six choses :
  1. il contrôle le rapport : verdicts, axiomes, lectures ;
  2. il vérifie que les six définitions et l'énoncé M1 sont ceux de la marche à suivre, au caractère près ;
  3. il reconstitue en entier le fichier d'appoint de la séance, 1 115 lignes, et retrouve son empreinte ; il contrôle
     le second fichier, donné en entier, et, si on lui donne la source des auteurs, ce qui en est recopié ;
  4. il relève ce que chaque preuve cite ;
  5. il refait le compte des constantes de l'énoncé G4, et les deux comparaisons de tailles au pire de l'échelle ;
  6. il dit ce que G4 et M1 donnent en nombres.

usage : python perte_entiere.py [--source dossier] [--json sortie.json]        (quelques secondes)
« dossier » est le dossier grh-compact/src d'une copie du dépôt public lsernau/grh-lean, au commit
72fead102f663d5c7a407964a13dc0cf9d977207. Sans lui, la comparaison à la source est sautée, et le programme le dit.
La sortie publiée, perte_entiere.txt, a été faite avec lui.

HONNÊTETÉ. Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport, tel quel. Les deux fichiers de la
séance importent la preuve de novembre : nous retrouvons leurs empreintes, nous ne pouvons pas les faire relire.
Les points 5 et 6 sont de l'arithmétique sur des tailles. Rien de tout cela ne démontre l'hypothèse de Riemann."""
import sys, os, re, json, math, hashlib

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import comparaison_fermee as cf

fr, mil, sci = cf.fr, cf.mil, cf.sci
E_P5 = "9b858aeb083dcdcccc9a385650415d41cbd5912aac4e9e765b5cff94b344a7c1"       # Perte5.lean
E_MO = "7cc704a0701b0b6821f11f3e854160253bfe7216e640a4b4b720c7d313e49ac7"       # Modere.lean
E_SRC = "cdafa0781aea616d2f1945466a8638746806f6bbcf1b782862bb7c1015c3881f"      # New/Selmer/OnePlaceDefect.lean, chez les auteurs
G = [("E1", "SommeElargie", "somme_elargie"), ("G1", "SommeDeLaPerte", "somme_de_la_perte"), ("G2", "PerteEntiereMinoree", "perte_entiere_minoree"),
     ("G3", "BesoinDeLaLigne", "besoin_de_la_ligne"), ("G4", "LaLigneComparee", "la_ligne_comparee")]
APPOINT = ["entiers_de_la_ligne", "echelle_de_la_ligne", "tailles_de_la_ligne", "comparaison_des_premiers_cas", "comparaison_du_cas_modere",
           "terme_principal", "part_en_rang", "terme_des_premiers_cas", "terme_modere"]
ANCIENS = ["quotient_le_lambdaLoss", "lambdaLoss_le_quotient", "somme_du_troisieme_cas", "valuation_du_grand_produit", "somme_permise",
           "permis_minore", "permis_majore", "premier_au_plus_2b", "terme_des_deux_premiers_cas", "un_terme_du_besoin", "besoin_total"]
PHRASES = [
    "Les cinq énoncés E1, G1, G2, G3 et G4 sont **démontrés, sans adaptation d'énoncé et sans hypothèse ajoutée**.",
    "G4 est accepté à la troisième lecture.",
    "Le témoin et M1 sont acceptés, avec un **énoncé de M1 inchangé**.",
    "**Aucune.** Les énoncés E1, G1, G2, G3, G4 et M1 et la définition `besoinModere` sont ceux des consignes, au caractère près",
    "`<volume>/appoint/perte/Perte5.lean`, 1115 lignes, 53953 octets.",
    "`<volume>/appoint/perte/Modere.lean`, 131 lignes, 9033 octets.",
    "**Lignes 1 à 799** : les lignes 1 à 799 de `Perte4.lean`, sans changement",
    "a pris **230,31 s** à partir de 15:53:26, puis **257,61 s**",
    "Je n'ai pas relevé la limite dans `Perte5.lean`.",
]


def perte4(R4, R3, R1, F, SP):
    """le fichier d'appoint du 26 décembre au soir, recollé comme dans comparaison_fermee.py"""
    blocs = cf.blocs_lean(R4)
    perte = [b for b in cf.blocs_lean(R1) if b.startswith("import Main\n") and "end Perte" in b][0].split("\n")
    sp = SP.split("\n")[:-1]; a, z = sp.index("namespace SommePremiers"), sp.index("end SommePremiers")
    neuve3 = [b for b in cf.blocs_lean(R3) if b.startswith("-- Partie 3 : P3.")][0].split("\n")
    P3 = blocs[0].split("\n") + sp[a:z + 1] + blocs[1].split("\n") + perte[197:246] + neuve3
    lignes = F.split("\n")[:-1]; a, z = lignes.index("namespace Minoration"), lignes.index("end Minoration")
    P4 = P3[:219] + ["", cf.LIGNE_221] + lignes[a:z + 1] + P3[219:319] + blocs[-1].split("\n")
    assert cf.empreinte(P4) == cf.E_P4
    return P4


def corps(texte, noms):
    """nom → texte de « theorem nom », jusqu'au théorème ou au commentaire de documentation suivant"""
    c = {}
    for n in noms:
        a = texte.index(f"theorem {n} ")
        m = re.search(r"\n(?:theorem |/-- )", texte[a:])
        c[n] = (texte[a:a + m.start()] if m else texte[a:]).rstrip()
    return c


if __name__ == "__main__":
    arg = sys.argv[1:]; sortie = arg[arg.index("--json") + 1] if "--json" in arg else None
    source = arg[arg.index("--source") + 1] if "--source" in arg else None
    V = os.path.join(ICI, "..", "verification")
    lire = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
    R = lire(V, "la_perte_entiere.md"); Mq = lire(V, "la_perte_entiere_pour_claude_code.md")
    R4 = lire(V, "fermer_la_comparaison.md"); R3 = lire(V, "la_somme_du_troisieme_cas.md"); R1 = lire(V, "la_perte_locale.md")
    F = lire(ICI, "..", "lean", "Minoration.lean"); SP = lire(ICI, "..", "lean", "SommePremiers.lean")
    J = {}
    print("La perte locale entière, et son quotient par le besoin, vus par Lean")
    print("Sources : verification/la_perte_entiere.md, sa marche à suivre, les rapports du 24 et du 26 décembre, lean/Minoration.lean.")
    print("(Il n'y a pas de Lean ici : ce que Lean a accepté est repris du rapport.)")

    # ---------------------------------------------------------------- 1. le rapport
    manque = [p for p in PHRASES if p not in R]
    assert not manque, manque
    for th in ANCIENS + [g[2] for g in G]:
        assert f"'Perte.{th}' " + cf.TROIS in R, th
    for th in ("block_defect_le_at_place_temoin", "defaut_modere_au_besoin"):
        assert f"'Modere.{th}' depends on axioms: [propext, choice, Quot.sound]" in R
    lect = dict(re.findall(r"^\| (\w+) \| `\w+` \| (?:démontré, énoncé inchangé|accepté[^|]*) \| (\d)", R, flags=re.M))
    assert lect == {"E1": "1", "G1": "1", "G2": "1", "G3": "1", "G4": "3", "témoin": "2", "M1": "2"}, lect
    print("\n1. Le rapport.")
    print("   Cinq énoncés sur des nombres, E1, G1, G2, G3 et G4 : démontrés, sans qu'aucun soit retouché, sans hypothèse ajoutée.")
    print("   Les quatre premiers sont passés à la première lecture. G4 est passé à la troisième : d'un seul tenant, sa preuve")
    print("   dépassait la limite de calcul que Lean accorde à une déclaration. Elle a été découpée en neuf lemmes d'appoint ;")
    print("   la limite n'a pas été relevée, et l'énoncé n'a pas changé.")
    print("   L'énoncé facultatif M1, dans le cadre des auteurs : démontré lui aussi, énoncé inchangé, à la deuxième lecture.")
    print("   Lean répond pour les seize théorèmes du premier fichier : [propext, Classical.choice, Quot.sound] ; pour les deux")
    print("   du second, les mêmes trois axiomes, « choice » étant écrit sans préfixe parce que le fichier ouvre « Classical ».")
    print("   La machine était occupée : 230 puis 258 secondes pour un fichier qui ne contient que « import Mathlib », au-dessus")
    print("   de la limite fixée. Claude Code l'a dit et a attendu ; la consigne a été de continuer. Chaque lecture a pris de")
    print("   4 min 30 à 6 min 20.")

    # ---------------------------------------------------------------- 2. les énoncés
    blocs = cf.blocs_lean(R); donnes = cf.blocs_lean(Mq)
    neuve = [b for b in blocs if b.startswith("-- Partie neuve : la perte entière.")][0]
    d = cf.definitions([b for b in donnes if b.startswith("-- Partie neuve : la perte entière.")][0] + "\n"); p = cf.definitions(neuve + "\n")
    attendus = ["besoinModere"] + [g[1] for g in G]
    assert list(d) == attendus and list(p)[:6] == attendus and all(d[n] == p[n] for n in attendus)
    modere = [b for b in blocs if b.startswith("import Main\n") and "end Modere" in b][0]; mo = modere.split("\n")
    m1_donne = [b for b in donnes if b.startswith("/-- M1.")][0]
    assert m1_donne in modere and cf.definitions(modere + "\n")["besoinModere"] == p["besoinModere"]
    print("\n2. Les énoncés sont ceux de la marche à suivre, au caractère près : la définition du besoin modéré, les cinq")
    print("   énoncés E1 à G4, et l'énoncé M1. Le besoin modéré a le même texte dans les deux fichiers.")
    dit = {"E1": "sur des nombres premiers qui contiennent ceux de N, les valuations pondérées donnent log N",
           "G1": "la perte locale, additionnée : 10⁶·(m/k)·(b₁·log g + log du grand produit), une égalité",
           "G2": "elle vaut au moins 10⁶·(m/k)·b₁·(20·log b + 2·log(2b₁) − 2)",
           "G3": "le besoin de la ligne, additionné : l'énoncé T4 du 26 décembre aux grandeurs de la preuve",
           "G4": "(besoin cristallin + besoin modéré)·400·log b/log x ≤ perte permise, pour la ligne"}
    for sigle, nom, th in G:
        print(f"      {sigle}  {dit[sigle]}")
    print("      M1  le cas modéré du lemme des auteurs, avec le besoin modéré à la place de la perte")

    # ---------------------------------------------------------------- 3. les deux fichiers
    P4 = perte4(R4, R3, R1, F, SP)
    assert cf.blocs_lean(R)[0] == cf.LIGNE_221
    n = neuve.split("\n")
    P5 = P4[:799] + n + [""] + P4[799:810] + ["#print axioms " + g[2] for g in G] + P4[810:]
    assert len(n) == 297 and len(P5) == 1115 and len(("\n".join(P5) + "\n").encode("utf-8")) == 53953 and cf.empreinte(P5) == E_P5
    nu5 = cf.sans_les_commentaires("\n".join(P5)); nuN = cf.sans_les_commentaires(neuve)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b|maxHeartbeats", nu5, flags=re.M) and not re.search(r"\bsimp\b", nuN)
    assert len(mo) == 131 and len((modere + "\n").encode("utf-8")) == 9033 and cf.empreinte(mo) == E_MO
    nuM = cf.sans_les_commentaires(modere)
    assert not re.search(r"\bsorry\b|\bnative_decide\b|^\s*axiom\b", nuM, flags=re.M)
    assert re.findall(r"^set_option (\w+) (\S+)$", modere, flags=re.M) == [("autoImplicit", "false"), ("relaxedAutoImplicit", "false"), ("maxSynthPendingDepth", "3"), ("maxHeartbeats", "4000000")]
    print("\n3. Les deux fichiers de la séance.")
    print("   Le premier, 1 115 lignes, n'est pas donné en entier : ce sont les 799 premières lignes du fichier du 26 décembre au")
    print("   soir, la partie neuve, puis les réponses demandées à Lean. Nous le recollons : son empreinte est celle du rapport.")
    print("   La ligne 221 du fichier du 26, que nous avions retrouvée par essais, est confirmée : le rapport la recopie, et")
    print("   c'est elle. Hors commentaires, le fichier ne contient ni « sorry », ni « axiom », ni « native_decide », et ne relève")
    print("   aucune limite de calcul. Sa partie neuve n'emploie aucun « simp ».")
    print("   Le second, 131 lignes, est donné en entier : son empreinte est celle du rapport. Il recopie quatre réglages du")
    print("   projet des auteurs, dont une limite de calcul vingt fois plus haute : ce sont ceux avec lesquels leur preuve est")
    print("   construite, et qu'une lecture à part ne reçoit pas.")
    if source:
        s = open(os.path.join(source, "New", "Selmer", "OnePlaceDefect.lean"), encoding="utf-8").read()
        assert hashlib.sha256(s.encode("utf-8")).hexdigest() == E_SRC and E_SRC in R
        src = s.split("\n")
        temoin = [l.replace("block_defect_le_at_place_temoin", "block_defect_le_at_place").replace("_root_.loss", "loss") for l in mo[14:84]]
        change = [i + 1 for i in range(14, 84) if mo[i] != src[i]]
        assert temoin == src[14:84] and change == [15, 23, 44, 62]
        assert mo[101:105] == src[23:27] and mo[107:115] == src[28:36] and mo[106] == src[27].replace(" rfl c x H", " rfl c H")
        assert [l[2:] for l in src[38:43]] == mo[117:122] and mo[116] == "  " + src[37][4:]
        assert mo[105] == "  have N : ℓ ∣ D.N₁ * P.d → _ := N" and mo[122:126] == ["  grw [finrank_linearMap_self]", "  unfold besoinModere", "  push_cast", "  exact le_of_eq (by ring)"]
        print("   Comparé à la source des auteurs (copie du dépôt public, au commit vérifié ; son empreinte est celle du rapport) :")
        print("      le témoin est leur lemme, lignes 15 à 84, à deux changements près : son nom, et « loss » écrit « _root_.loss »")
        print("      trois fois, parce qu'un autre « loss » existe une fois toute la preuve chargée ;")
        print("      la preuve de M1 est la leur jusqu'à la ligne 43, branche modérée seule, avec une ligne ajoutée pour fixer une")
        print("      inconnue que l'autre branche fixait ; ses quatre dernières lignes sont neuves, et finissent par une égalité.")
    else:
        print("   (Source des auteurs non donnée : la comparaison du témoin et de M1 à leur texte est sautée.)")
    J["fichiers"] = {"lignes5": len(P5), "lignes_modere": len(mo), "source": bool(source)}

    # ---------------------------------------------------------------- 4. ce que chaque preuve cite
    c = corps(neuve, [g[2] for g in G] + APPOINT)
    tous = [g[2] for g in G] + APPOINT + ANCIENS + ["grandProduit_ne_zero", "Minoration.log_par_valuations", "D.le_of_hasLogBound", "D.nat_le_of_hasLogBound"]
    cite = {th: [t for t in tous if t != th and re.search(r"(?<![\w.])" + re.escape(t) + r"\b", c[th])] for th in c}
    assert cite["la_ligne_comparee"] == ["perte_entiere_minoree", "besoin_de_la_ligne", "echelle_de_la_ligne", "tailles_de_la_ligne", "terme_principal", "part_en_rang", "terme_des_premiers_cas", "terme_modere"]
    assert cite["perte_entiere_minoree"] == ["somme_de_la_perte", "permis_minore"] and cite["besoin_de_la_ligne"] == ["besoin_total", "D.nat_le_of_hasLogBound"]
    assert cite["comparaison_des_premiers_cas"] == ["D.le_of_hasLogBound"] == cite["comparaison_du_cas_modere"]
    print("\n4. Ce que chaque preuve cite, parmi les énoncés du dossier et les deux outils de taille des auteurs.")
    for sigle, nom, th in G:
        print(f"      {sigle}  {th:<24} {len(c[th].splitlines()):>2} lignes   " + ", ".join(x.replace("Minoration.", "") for x in cite[th]))
    print("   G4 emploie donc la minoration de la perte (G2, par la formule de Stirling du 26 décembre) et la majoration du")
    print("   besoin (G3, par T4). Deux de ses lemmes d'appoint sont des comparaisons de tailles, démontrées par le mécanisme")
    print("   des auteurs : leurs instances donnent les exposants, et les conditions d'échelle les ordonnent.")
    J["citations"] = cite

    # ---------------------------------------------------------------- 5. les constantes de G4
    k = {"principal": 17700000, "rang": 100000, "deux": 100000, "modere": 100000}
    for nom, th in (("principal", "terme_principal"), ("rang", "part_en_rang"), ("deux", "terme_des_premiers_cas"), ("modere", "terme_modere")):
        assert f"≤ {k[nom]} * ((rang : ℝ) * ((D.m : ℝ) / D.k) * D.b₁ * D.logX)" in c[th], th
    assert sum(k.values()) == 18000000 and "X * 400 ≤ 18000000 *" in c["la_ligne_comparee"]
    X0 = 100 * 1e12 * 64                                    # le plus petit log x : 100·log log b, et log log b ≥ 10¹²·c, c ≥ 64
    principal = 400 * 1100 * (40 * X0 + 25) / X0
    assert principal <= 17700000 and 400 * 1100 * (40 * 110 + 25) / 110 <= 17700000
    # comparaison des deux premiers cas : 280 000 000·(log b + 3)² ≤ 100 000·m·t, avec m ≥ exp(X/2), t ≥ exp(5X), X ≥ 100·ln(log b)
    pire1 = max(math.log(2.8e8) + 2 * (L + 1) - math.log(1e5) - 5.5 * 100 * L for L in (6.4e13, 1e15, 1e18))
    # comparaison du cas modéré : 8 800·besoinModere·log b·k ≤ 100 000·m·b₁, avec b₁ ≥ exp(B − 2), X ≤ B/10¹²
    lnM = lambda X: math.log(2 * (3 * 9 * 9 * (3 + math.e ** 8) ** 2 + 150 * (math.e ** 50 + 3))) + 80 * X      # majoration large de ln(besoinModere)
    pire2 = lambda B: math.log(8800) + lnM(B / 1e12) + math.log(B) + 5 * B / 1e12 + 3 - math.log(1e5) - B / 2e12 - (B - 2)
    assert pire1 < 0 and all(pire2(B) < 0 for B in (1e30, 1e40, 1e200))
    print("\n5. Le compte de G4, refait.")
    print("   Chaque terme du besoin, multiplié par 400, est borné par une constante fois rang·(m/k)·b₁·log x :")
    print("      le terme des sauts bas (troisième cas, part en μ)      1,77·10⁷     c'est 400·1 100·(40 + 25/log x), et log x ≥ 110")
    print("      la part en rang du troisième cas                       10⁵")
    print("      les deux premiers cas                                  10⁵          par une comparaison de tailles")
    print("      le cas modéré, pour les deux nombres premiers de g     10⁵          par une comparaison de tailles")
    print("   Total : 1,8·10⁷. De l'autre côté, la perte permise vaut au moins 2·10⁷·rang·(m/k)·b₁·log b, par G2.")
    print(f"   À l'échelle de la preuve, log x dépasse 6,4·10¹⁵ : le premier terme vaut {fr(principal / 1e7, 4)}·10⁷, et les trois autres ne")
    print("   pèsent rien. La constante 400 pourrait donc monter jusqu'à 500 à la limite, pas au-delà : 2,2·10⁷/(1 100·40).")
    print("   Les deux comparaisons de tailles, refaites en exposants au pire de l'échelle : larges toutes les deux.")
    print("   L'hypothèse de G4 sur W, 99·(W + 1)·k·t ≤ h₂, est une partie de la condition du lemme des auteurs. La preuve")
    print("   l'emploie avec W = 4·t : elle demande alors un exposant de 15·log x environ, contre 40·log x pour h₂.")
    J["constantes"] = {"total": sum(k.values()), "principal": principal}

    # ---------------------------------------------------------------- 6. en nombres
    print("\n6. Ce que cela donne.")
    print("   G4 : pour la ligne, la perte locale permise, additionnée sur les nombres premiers avec le poids log ℓ, vaut au")
    print("   moins 400·log b/log x fois le besoin additionné. Dans la preuve, log b vaut au moins 10¹²·log x : le quotient")
    print(f"   dépasse {sci(400 * 1e12, 0).replace(',0', '')}. Le 26 décembre, c'était un calcul du dossier sur des tailles lues ; c'est un théorème de Lean.")
    print("   M1 : pour un nombre premier qui divise g, le lemme des auteurs passe avec le besoin modéré, qui ne contient ni b")
    print("   ni m : c'est 300·h₂² à peu de chose près, soit x⁸⁰ fois une constante. La perte que la preuve lui accorde vaut")
    print("   10⁶·(m/k)·b₁ au moins : elle contient b. Le quotient des deux est de l'ordre de b/x^84,5.")

    print("\nCe que ça ne montre pas.")
    print("   G4 parle de la ligne : pour les autres réseaux, la perte et le nombre de sauts permis sont divisés par t, et le")
    print("   compte n'est pas refait. Il compare deux sommes ; il ne récrit aucun énoncé de la preuve de novembre avec une perte")
    print("   plus petite. Et la chaîne ne pouvait pas être plus longue pour autant : deux autres comparaisons la tiennent à")
    print("   ½ + 0,9·ε. Les deux fichiers ne sont pas relus ici. Rien ici ne démontre l'hypothèse de Riemann.")
    if sortie:
        json.dump(J, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
