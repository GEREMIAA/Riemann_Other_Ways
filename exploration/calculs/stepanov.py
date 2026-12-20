#!/usr/bin/env python3
"""stepanov.py : la méthode de Stepanov pour y² = f(x) sur le corps à p éléments, lue dans les sorties de stepanov.c

Le théorème démontré dans le dossier (section « Démontre-la, ou réfute-la ») : p premier impair, f de degré impair d,
N le nombre de solutions de y² = f(x) modulo p. Pour tout entier l avec 1 <= l < p - d :

        | N - p |  <=  2d  +  (d + 1) p / l  +  d l p / (p - d - l).

Le premier terme en p/l est un gain : chaque point absorbe l fois le degré du polynôme auxiliaire. Le terme en l est un
prix : la dérivée d'ordre k coûte K + J - 1 + k(d - 1) équations, et il y en a l. Les deux s'équilibrent pour l voisin
de racine(p) : c'est de là que vient l'exposant 1/2.

Ce programme fait cinq choses :
  1. il relit les essais de stepanov.c (fichier stepanov_essais.txt) et vérifie que chaque ligne est un succès :
     le polynôme construit s'annule bien l fois en chaque point, et la borne tirée de son degré est vraie ;
  2. il compare, pour chaque essai, trois bornes sur | N - p | : celle du théorème (garantie d'avance), celle du
     polynôme de plus petit degré que le programme a trouvé (certifiée cas par cas), et la borne de Weil (d - 1) racine(p) ;
  3. il cherche la multiplicité l la meilleure, et la fenêtre où la borne reste au plus le double de la meilleure ;
  4. il compare le nombre d'équations comptées par la démonstration au rang mesuré : la différence est la part du
     prix en l² qui n'est qu'un arrondi du décompte ;
  5. il suit la fenêtre du théorème quand p grandit, de 10² à 10¹² : elle se referme sur l'exposant 1/2 ;
  6. il essaie l'inégalité du théorème directement, en comptant les points de milliers de courbes tirées au hasard.

usage : python stepanov.py [--json f.json]      (à côté de stepanov_essais.txt)

HONNÊTETÉ : ce théorème est celui de Stepanov (1969), pas le nôtre, et il porte sur les courbes, pas sur la fonction zêta
de Riemann. Le programme vérifie des cas ; la démonstration générale n'est pas vérifiée par une machine. Rien ici ne
démontre l'hypothèse de Riemann.
"""
import sys, os, re, json, math

ICI = os.path.dirname(os.path.abspath(__file__))


def fr(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")


def lire(nom):
    """les essais : une liste de dictionnaires (p, d, e, K, J, N, lignes)"""
    E = []; cur = None
    for ligne in open(nom, encoding="utf-8"):
        m = re.match(r"# p = (\d+) ; d = (\d+) ; e = ([+-]\d) ; K = (\d+) ; J = (\d+) ; inconnues = (\d+) ; \|S_1\| = (\d+) ; \|S_-1\| = (\d+) ; \|S_0\| = (\d+) ; N = (\d+)", ligne)
        if m:
            p, d, e, K, J, U, s1, sm, s0, N = map(int, m.groups())
            cur = dict(p=p, d=d, e=e, K=K, J=J, U=U, s1=s1, sm=sm, s0=s0, N=N, lignes=[]); E.append(cur); continue
        if ligne.startswith("#") or not ligne.strip():
            continue
        t = ligne.split()
        if t[4] == "-":                                   # J trop petit pour ce l : pas de solution cherchée
            continue
        l, Ec, rang, liees, degF = int(t[0]), int(t[1]), int(t[2]), int(t[3]), int(t[4])
        assert t[5] == "oui", ligne                       # la multiplicité a été vérifiée directement
        pts, cert, Jg, gar, blocs = int(t[6]), int(t[7]), int(t[8]), int(t[9]), int(t[10])
        sature = "dernier bloc" in ligne                  # la solution touche le dernier bloc : J était peut-être trop petit
        cur["lignes"].append(dict(l=l, E=Ec, rang=rang, liees=liees, degF=degF, pts=pts, cert=cert, Jg=Jg, gar=gar, blocs=blocs, sature=sature))
    return E


def borne_theoreme(p, d, l):
    """le second membre du théorème"""
    return 2 * d + (d + 1) * p / l + d * l * p / (p - d - l)


def borne_garantie(p, d, l):
    """la borne exacte que donne la construction de la démonstration, avec ses entiers : 2·⌊D/l⌋ − p"""
    K = (p - d) // 2
    J = 1 + (l * (2 * (K - 1) + (d - 1) * (l - 1))) // (2 * (2 * K - l))
    D = l * d + K - 1 + (p - 1) // 2 * d + p * (J - 1)
    return 2 * (D // l) - p


def fenetre(vals, facteur=2.0):
    """vals : liste de (l, borne). Rend (l du minimum, minimum, plus petit et plus grand l où borne <= facteur × minimum)"""
    l0, b0 = min(vals, key=lambda t: (t[1], t[0]))
    bons = [l for l, b in vals if b <= facteur * b0]
    return l0, b0, min(bons), max(bons)


if __name__ == "__main__":
    nom_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    E = lire(os.path.join(ICI, "stepanov_essais.txt"))
    print("LA MÉTHODE DE STEPANOV, EXÉCUTÉE : y² = f(x) sur le corps à p éléments")
    print("=" * 100)
    print(__doc__.split("Ce programme fait")[0].split("\n", 2)[2].rstrip())
    print()

    # ------------------------------------------------------------------ 1. les essais
    print("1. LES ESSAIS : chaque ligne des sorties de stepanov.c est un polynôme construit, puis vérifié point par point")
    total = 0; J = {"essais": []}
    for e in E:
        for L in e["lignes"]:
            assert L["pts"] * L["l"] <= L["degF"] and L["pts"] <= L["cert"]           # la borne tirée du degré est vraie
            assert L["pts"] == (e["s1"] if e["e"] == 1 else e["sm"]) + e["s0"]
            total += 1
    print(f"   {len(E)} essais, {total} polynômes auxiliaires construits ; chacun s'annule au moins l fois en chaque point voulu,")
    print("   et la borne tirée de son degré est vraie dans les", total, "cas.")
    print("   f = x³ + x + 1 (degré 3) et f = x⁵ + 3x³ + x + 2 (degré 5), les deux polynômes de la section « Recopier Weil ».")
    print()

    # ------------------------------------------------------------------ 2. trois bornes
    print("2. TROIS BORNES sur | N − p |, pour la meilleure multiplicité de chaque cas")
    print("   garantie : celle de la démonstration, connue avant tout calcul ; certifiée : tirée du polynôme de plus petit degré")
    print("   trouvé par le programme (pour e = +1 et e = −1) ; Weil : (d − 1)·√p, la vraie borne (Weil, 1948).")
    print()
    print(f"   {'p':>6} {'d':>2} {'√p':>7} | {'N − p':>6} | {'garantie':>9} {'en l =':>6} {'÷ √p':>6} | {'certifiée':>9} {'en l =':>6} {'÷ √p':>6} | {'Weil':>7} | {'degré de F':>10} {'inconnues':>9}")
    cas = {}
    for e in E:
        cas.setdefault((e["p"], e["d"]), {})[e["e"]] = e
    resume = []
    for (p, d), c in sorted(cas.items()):
        if 1 not in c or -1 not in c:
            continue
        rp = math.sqrt(p); N = c[1]["N"]
        Lp = {L["l"]: L for L in c[1]["lignes"]}; Lm = {L["l"]: L for L in c[-1]["lignes"]}
        ls = sorted(set(Lp) & set(Lm))
        cert = [(l, max(2 * Lp[l]["cert"] - p, 2 * Lm[l]["cert"] - p)) for l in ls]
        for l, b in cert:
            assert 2 * p - 2 * Lm[l]["cert"] <= N <= 2 * Lp[l]["cert"] and abs(N - p) <= b       # l'encadrement certifié contient N
        gar = [(l, borne_garantie(p, d, l)) for l in ls]
        for l, b in gar:
            assert b <= borne_theoreme(p, d, l) + 1e-9 and abs(N - p) <= b                        # le théorème majore la construction
            assert Lp[l]["gar"] == (b + p) // 2 and Lp[l]["cert"] <= Lp[l]["gar"]                 # et le programme C dit la même chose
        gar_tout = [(l, borne_garantie(p, d, l)) for l in range(1, p - d)]                      # la garantie se calcule pour tout l, sans construire de polynôme
        lc, bc, lc1, lc2 = fenetre(cert); lg, bg, lg1, lg2 = fenetre(gar_tout)
        weil = (d - 1) * rp
        assert abs(N - p) <= weil
        sat = max(ls) if not any(Lp[l]["sature"] or Lm[l]["sature"] for l in ls) else min(l for l in ls if Lp[l]["sature"] or Lm[l]["sature"]) - 1
        print(f"   {p:>6} {d:>2} {fr(rp):>7} | {N - p:>+6} | {bg:>9} {lg:>6} {fr(bg / rp):>6} | {bc:>9} {lc:>6} {fr(bc / rp):>6} | {fr(weil, 1):>7} | "
              f"{Lp[lc]['degF']:>10} {c[1]['U']:>9}")
        resume.append(dict(p=p, d=d, N=N, garantie=bg, l_garantie=lg, certifiee=bc, l_certifiee=lc, weil=weil, lmax=max(ls), fiable_jusqua=sat,
                           fen_cert=(lc1, lc2), fen_gar=(lg1, lg2), degF=Lp[lc]["degF"], inconnues=c[1]["U"],
                           courbe_cert=cert, courbe_gar=gar, pts_plus=c[1]["s1"] + c[1]["s0"], pts_moins=c[-1]["sm"] + c[-1]["s0"],
                           cert_plus=[(l, Lp[l]["cert"]) for l in ls], cert_moins=[(l, Lm[l]["cert"]) for l in ls],
                           rangs=[(l, Lp[l]["E"], Lp[l]["rang"], Lp[l]["liees"]) for l in ls], K=c[1]["K"], J=c[1]["J"]))
    print()
    print("   Lecture : la borne certifiée vaut entre", fr(min(r["certifiee"] / math.sqrt(r["p"]) for r in resume)), "et",
          fr(max(r["certifiee"] / math.sqrt(r["p"]) for r in resume)), "fois √p ; la garantie, entre",
          fr(min(r["garantie"] / math.sqrt(r["p"]) for r in resume)), "et", fr(max(r["garantie"] / math.sqrt(r["p"]) for r in resume)), "fois √p.")
    print("   Le bon exposant, 1/2, sort de la méthode ; la bonne constante, d − 1, non.")
    print()

    # ------------------------------------------------------------------ 3. la multiplicité, et la fenêtre
    print("3. LA MULTIPLICITÉ : la meilleure, et la fenêtre où la borne reste au plus le double de la meilleure")
    print(f"   {'p':>6} {'d':>2} {'√p':>7} | certifiée : {'l optimal':>9} {'÷ √p':>6} {'fenêtre':>12} {'en exposant de p':>20} | garantie : {'l optimal':>9} {'fenêtre':>12}")
    for r in resume:
        p, rp = r["p"], math.sqrt(r["p"])
        a, b = r["fen_cert"]; ga, gb = r["fen_gar"]
        bord = b >= r["lmax"]
        print(f"   {p:>6} {r['d']:>2} {fr(rp):>7} |             {r['l_certifiee']:>9} {fr(r['l_certifiee'] / rp):>6} {f'{a} à {b}' + ('+' if bord else ''):>12} "
              f"{fr(math.log(a) / math.log(p)) + ' à ' + fr(math.log(b) / math.log(p)) + ('+' if bord else ''):>20} |            {r['l_garantie']:>9} {f'{ga} à {gb}':>12}")
    print("   (+ : la fenêtre certifiée touche la dernière multiplicité essayée ; elle va donc au moins jusque-là.)")
    print("   Trop courte, la multiplicité ne gagne pas assez (terme en p/l) ; trop longue, elle coûte trop (terme en l).")
    print()

    # ------------------------------------------------------------------ 4. le décompte, et le rang
    print("4. LE PRIX EN l² : équations comptées par la démonstration, et rang mesuré")
    print("   La démonstration compte l(K + J − 1) + (d − 1)·l(l − 1)/2 équations. Le rang mesuré est plus petit :")
    ok = 0; tot = 0; exc = []
    for e in E:
        for L in e["lignes"]:
            tot += 1; att = (e["d"] + 1) // 2 * ((L["l"] - 1) ** 2 // 2)
            if L["liees"] == att: ok += 1
            else: exc.append((e["p"], e["d"], e["e"], L["l"], L["liees"], att))
    print(f"   dans {ok} cas sur {tot}, il y a exactement (d + 1)/2 · ⌊(l − 1)²/2⌋ équations liées aux autres.")
    if exc:
        pe = sorted(set((x[0], x[1]) for x in exc))
        print(f"   Les {len(exc)} exceptions : " + " ; ".join(f"p = {p}, d = {d}, l de {min(x[3] for x in exc if x[0] == p and x[1] == d)} à {max(x[3] for x in exc if x[0] == p and x[1] == d)}" for p, d in pe)
              + " (toujours plus d'équations liées que la règle).")
        assert all(x[4] > x[5] for x in exc)
    print("   Le prix en l² compté vaut donc (d − 1)/2 ; le prix réel, (d − 1)/2 − (d + 1)/4 = (d − 3)/4. Pour d = 3, il est nul :")
    print("   ce terme du décompte est tout entier un arrondi. Il reste pourtant un prix en l, celui du terme l·J : la borne")
    print("   certifiée a encore un minimum (point 3).")
    for e in E:
        if e["e"] == 1 and e["d"] in (3, 5) and e["lignes"]:
            L = max((L for L in e["lignes"] if not L["sature"]), key=lambda L: L["l"])
            print(f"      p = {e['p']}, d = {e['d']}, l = {L['l']} : {L['E']} équations comptées, rang {L['rang']}, {L['liees']} liées "
                  f"(la règle en donne {(e['d'] + 1) // 2 * ((L['l'] - 1) ** 2 // 2)})")
    print()

    # ------------------------------------------------------------------ 5. la fenêtre du théorème quand p grandit
    print("5. LA FENÊTRE DU THÉORÈME QUAND p GRANDIT (d = 3) : les multiplicités l où le second membre reste au plus le double de son minimum")
    print(f"   {'p':>8} | {'l optimal':>12} {'exposant':>9} | {'fenêtre : exposants de p':>26} | {'largeur':>8}")
    suivi = []
    for k in range(2, 13):
        p = 10 ** k + 1; d = 3                               # p n'a pas besoin d'être premier pour évaluer le second membre
        ls = sorted(set(int(round(math.exp(t / 2000 * math.log(p - d - 2)))) for t in range(0, 2001)) - {0})
        vals = [(l, borne_theoreme(p, d, l)) for l in ls if 1 <= l < p - d]
        l0, b0, a, b = fenetre(vals)
        ea, eb, e0 = math.log(a) / math.log(p), math.log(b) / math.log(p), math.log(l0) / math.log(p)
        suivi.append(dict(k=k, l0=l0, e0=e0, ea=ea, eb=eb, rapport=b0 / math.sqrt(p)))
        print(f"   10^{k:<4} | {l0:>12} {fr(e0, 3):>9} | {fr(ea, 3) + ' à ' + fr(eb, 3):>26} | {fr(eb - ea, 3):>8}")
    print("   La fenêtre se referme sur 1/2 comme 1/ln p : sa largeur vaut 2·ln(2 + √3)/ln p, soit", fr(2 * math.log(2 + math.sqrt(3)), 2), "/ ln p.")
    print("   Dans la preuve de novembre, lue dans ce dossier, la longueur m de la chaîne est tenue de la même façon :")
    print("   entre les exposants 1/2 − 1,8·ε et 1/2 + 0,9·ε, avec ε = ln ln b / ln x (section « D'où vient le m² »).")
    print()
    # ------------------------------------------------------------------ 6. l'inégalité, essayée directement
    print("6. L'INÉGALITÉ DU THÉORÈME, ESSAYÉE DIRECTEMENT : on compte les points, sans polynôme auxiliaire")
    etat = [20261220]
    def hasard(n):                                           # un générateur congruentiel, pour que le tirage soit le même partout
        etat[0] = (etat[0] * 6364136223846793005 + 1442695040888963407) % 2 ** 64
        return (etat[0] >> 33) % n
    crible = [True] * 2001; crible[0] = crible[1] = False
    for i in range(2, 45):
        if crible[i]:
            for j in range(i * i, 2001, i): crible[j] = False
    ncourbes = 0; pire = 0.0; pire_cas = None
    for p in (q for q in range(7, 2001) if crible[q]):
        carres = [0] * p
        for y in range(p): carres[y * y % p] += 1
        for d in (1, 3, 5, 7, 9):
            if p - d < 3: continue
            second = min(borne_theoreme(p, d, l) for l in range(1, p - d))
            for _ in range(3):
                f = [hasard(p) for _ in range(d)] + [1 + hasard(p - 1)]
                Np = 0
                for x in range(p):
                    v = 0
                    for c in reversed(f): v = (v * x + c) % p
                    Np += carres[v]
                assert abs(Np - p) <= second, (p, f, Np, second)
                ncourbes += 1
                if abs(Np - p) / second > pire: pire, pire_cas = abs(Np - p) / second, (p, d, Np - p, second)
    print(f"   {ncourbes} courbes y² = f(x), f tiré au hasard de degré 1, 3, 5, 7 ou 9, pour tous les nombres premiers p de 7 à 2000 :")
    print(f"   l'inégalité tient dans tous les cas. Le plus grand écart atteint {fr(100 * pire, 0)} % du second membre")
    print(f"   (p = {pire_cas[0]}, degré {pire_cas[1]} : N − p = {pire_cas[2]:+d}, second membre {fr(pire_cas[3], 1)}).".replace("-", "−"))
    print()
    print("Ce relevé refait une démonstration connue, sur des courbes. Il ne dit rien de la fonction zêta de Riemann.")
    if nom_json:
        json.dump({"cas": resume, "suivi": suivi, "polynomes": total, "essais": len(E), "regle_ok": ok, "regle_total": tot,
                   "exceptions": exc, "courbes": ncourbes, "pire": pire}, open(nom_json, "w"), indent=1)
