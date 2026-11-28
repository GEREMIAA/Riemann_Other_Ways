# godel.py : le codage de Gödel sur un système minuscule, puis l'hypothèse de Riemann écrite comme un nombre.
#
# Gödel (1931) : on donne un numéro à chaque signe ; une phrase devient alors un nombre, une démonstration aussi, et
# « ce nombre est une démonstration correcte » devient une propriété d'arithmétique, qu'un calcul peut vérifier.
#
# Le système minuscule : sept signes, 0 S + = ( ) ;  codés 1 2 3 4 5 6 7. On écrit simplement les codes à la suite :
# le texte « (S0+S0)=SS0 » (c'est-à-dire 1 + 1 = 2) est le nombre 52132164221.
#   termes   : 0 | S t | (t+u)                        (S t est « le suivant de t » : S0 = 1, SS0 = 2, …)
#   axiomes  : A1  (t+0)=t            A2  (t+Su)=S(t+u)
#   règles   : C   de a=b on tire Sa=Sb               T   de a=b et b=c on tire a=c
# Une démonstration est une suite de lignes séparées par « ; », chacune étant un axiome ou tirée de lignes précédentes.
# La fonction verifie(n) ne reçoit que le nombre n : elle en extrait les chiffres par divisions, et répond oui ou non.
#
# Le programme : 1. code et vérifie la démonstration de 1 + 1 = 2, et essaie tous ses textes voisins ;
#                2. compte les démonstrations parmi tous les textes courts (contrôle de godel_textes.c) ;
#                3. écrit l'hypothèse de Riemann comme une phrase sur les entiers, et calcule son numéro ;
#                4. compare les tailles : une page, la démonstration de novembre 2026.
# Usage : python3 godel.py
import json, math, sys
sys.set_int_max_str_digits(1000000)
SIGNES = "0S+=();"

def numero(texte): return int("".join(str(SIGNES.index(c) + 1) for c in texte))
def chiffres(n):
    """les chiffres de n, obtenus par divisions successives par 10"""
    out = []
    while n: n, r = divmod(n, 10); out.append(r)
    return out[::-1]
def texte(n):
    c = chiffres(n)
    return "".join(SIGNES[d - 1] for d in c) if c and all(1 <= d <= 7 for d in c) else None

def fin_terme(s, i):
    """indice de fin du terme qui commence en i, ou −1"""
    if i >= len(s): return -1
    if s[i] == "0": return i + 1
    if s[i] == "S": return fin_terme(s, i + 1)
    if s[i] == "(":
        j = fin_terme(s, i + 1)
        if j < 0 or j >= len(s) or s[j] != "+": return -1
        k = fin_terme(s, j + 1)
        if k < 0 or k >= len(s) or s[k] != ")": return -1
        return k + 1
    return -1
def equation(l):
    """(gauche, droite) si l est de la forme terme=terme, sinon None"""
    j = fin_terme(l, 0)
    if j < 0 or j >= len(l) or l[j] != "=" or fin_terme(l, j + 1) != len(l): return None
    return l[:j], l[j + 1:]
def axiome(g, d):
    if g[0] != "(": return False
    p = fin_terme(g, 1); t, u = g[1:p], g[p + 1:-1]
    return (u == "0" and d == t) or (u[0] == "S" and d == "S(" + t + "+" + u[1:] + ")")
def justifiee(g, d, avant):
    if axiome(g, d): return True
    if g[0] == "S" and d[0] == "S" and (g[1:], d[1:]) in avant: return True                    # règle C
    return any(a == g and (b, d) in avant for a, b in avant)                                   # règle T
def verifie_texte(s):
    if not s: return False
    avant = []
    for l in s.split(";"):
        e = equation(l)
        if e is None or not justifiee(e[0], e[1], avant): return False
        avant.append(e)
    return True
def verifie(n):
    """n est-il le numéro d'une démonstration correcte ? On ne regarde que le nombre."""
    s = texte(n)
    return s is not None and verifie_texte(s)

def num(k): return "S" * k + "0"
def demonstration(m, n):
    """la démonstration de m + n = (m + n), ligne par ligne"""
    if n == 0: return ["(" + num(m) + "+0)=" + num(m)]
    return demonstration(m, n - 1) + ["(" + num(m) + "+" + num(n) + ")=S(" + num(m) + "+" + num(n - 1) + ")",
                                       "S(" + num(m) + "+" + num(n - 1) + ")=" + num(m + n), "(" + num(m) + "+" + num(n) + ")=" + num(m + n)]

def toutes_les_demonstrations(L):
    """nombre de démonstrations correctes de chaque longueur ≤ L, par construction (sans essayer tous les textes)"""
    termes = {1: ["0"]}
    for k in range(2, (L - 5) // 2 + 1):                            # un axiome de longueur ≤ L n'a que des termes courts
        termes[k] = ["S" + t for t in termes[k - 1]] + ["(" + a + "+" + b + ")" for i in range(1, k - 3) for a in termes[i] for b in termes.get(k - 3 - i, [])]
    T = [t for k in termes for t in termes[k]]
    ax = [("(" + t + "+0)", t) for t in T if 2 * len(t) + 5 <= L] + [("(" + t + "+S" + u + ")", "S(" + t + "+" + u + ")") for t in T for u in T if 2 * len(t) + 2 * len(u) + 8 <= L]
    compte = [0] * (L + 1)
    def suite(avant, long):
        if avant: compte[long] += 1
        reste = L - long - (1 if avant else 0)
        cand = set(e for e in ax if len(e[0]) + len(e[1]) + 1 <= reste)
        for a, b in avant:
            if len(a) + len(b) + 3 <= reste: cand.add(("S" + a, "S" + b))
            for c, d in avant:
                if b == c and len(a) + len(d) + 1 <= reste: cand.add((a, d))
        for e in cand: suite(avant + [e], long + (1 if avant else 0) + len(e[0]) + len(e[1]) + 1)
    suite([], 0)
    return compte

if __name__ == "__main__":
    res = {}
    # ------------------------------------------------------------ 1. 1 + 1 = 2
    phrase = "(S0+S0)=SS0"; demo = ";".join(demonstration(1, 1)); n = numero(demo)
    assert verifie(n) and texte(n) == demo and demo.split(";")[-1] == phrase
    print("La phrase « 1 + 1 = 2 » :", phrase, "→ numéro", numero(phrase))
    print("Sa démonstration (" + str(len(demo)) + " signes) :"); [print("   ", l) for l in demo.split(";")]
    print("   → numéro", n, f"({len(str(n))} chiffres) ; vérifiée à partir du seul nombre : {verifie(n)}")
    voisins = [demo[:i] + c + demo[i + 1:] for i in range(len(demo)) for c in SIGNES if c != demo[i]]
    bons = [v for v in voisins if verifie(numero(v))]; memes = [v for v in bons if v.split(";")[-1] == phrase]
    print(f"   textes voisins (un seul signe changé) : {len(voisins)} ; encore des démonstrations correctes : {len(bons)} ; de la même phrase : {len(memes)}")
    P = []; k = 2
    while len(P) < 60:
        if all(k % p for p in P): P.append(k)
        k += 1
    g = math.prod(p ** (SIGNES.index(c) + 1) for p, c in zip(P, phrase))
    print(f"   à la manière de Gödel (le k-ième nombre premier porte en exposant le code du k-ième signe) : 2^5·3^2·5^1·7^3·… = {g}")
    res["un_plus_un"] = dict(phrase=phrase, numero=str(numero(phrase)), demo=demo, numero_demo=str(n), voisins=len(voisins), bons=len(bons), memes=len(memes), godel=str(g))
    assert not verifie(numero(phrase.replace("SS0", "SSS0"))) and not verifie(numero(demo.replace("=SS0", "=SSS0")))       # 1 + 1 = 3 ne passe pas
    tailles = [(m, len(";".join(demonstration(m, m)))) for m in (1, 2, 3, 5, 10, 20, 50, 100)]
    assert all(verifie_texte(";".join(demonstration(m, m))) for m in (1, 2, 3, 5, 10))
    print("   longueur de la démonstration de m + m = 2m : " + ", ".join(f"m = {m} : {t} signes" for m, t in tailles))
    res["tailles"] = tailles
    # ------------------------------------------------------------ 2. combien de textes sont des démonstrations ?
    L = 30; compte = toutes_les_demonstrations(L)
    print(f"\nDémonstrations correctes parmi tous les textes de sept signes (comptées par construction) :")
    cum = 0; tot = 0; res["comptes"] = []
    for l in range(1, L + 1):
        cum += compte[l]; tot += 7 ** l; res["comptes"].append((l, compte[l], cum, str(tot)))
        if l in (7, 9, 11, 12, 13, 15, 18, 21, 24, 27, 30): print(f"   jusqu'à {l:2d} signes : {cum:6d} démonstrations sur {tot:.3e} textes".replace("e+", "·10^"))
    print(f"   la démonstration de 1 + 1 = 2 a {len(demo)} signes : il y a 7^{len(demo)} ≈ {7 ** len(demo):.2e} textes de cette longueur".replace("e+", "·10^"))
    # ------------------------------------------------------------ 3. l'hypothèse de Riemann, phrase et nombre
    jetons = ["∀", "n", "≥", "3", ":", "|", "ln", "ppcm", "(", "1", ",", "…", ",", "n", ")", "−", "n", "|", "<", "√", "n", "·", "(", "ln", "n", ")", "²"]
    alphabet = list(dict.fromkeys(jetons)); code = {s: i + 1 for i, s in enumerate(alphabet)}
    pos = int("".join(f"{code[j]:02d}" for j in jetons)); gd = math.prod(p ** code[j] for p, j in zip(P, jetons))
    print("\nL'hypothèse de Riemann, en une phrase sur les entiers :  " + " ".join(jetons))
    print("   codes des signes : " + ", ".join(f"{s} = {c}" for s, c in code.items()))
    print(f"   numéro, codes écrits à la suite sur deux chiffres : {pos}")
    print(f"   numéro à la manière de Gödel ({len(str(gd))} chiffres) : {gd}")
    res["riemann"] = dict(jetons=jetons, codes=code, positionnel=str(pos), godel=str(gd), chiffres=len(str(gd)))
    # ------------------------------------------------------------ 4. les tailles
    page = 3000; export = 61570595788
    print(f"\nUne page, c'est environ {page} signes : 7^{page} ≈ 10^{page * math.log10(7):.0f} textes avec nos sept signes, 10^{2 * page} avec cent signes.")
    print(f"La démonstration vérifiée en novembre 2026, exportée pour les vérificateurs : {export} octets, soit un nombre d'environ {export * math.log10(256):.3e} chiffres.".replace("e+", "·10^"))
    print(f"   17 374 215 lignes à 50 lignes par page : {17374215 / 50:,.0f} pages ; version courte, 112 827 lignes : {112827 / 50:,.0f} pages.".replace(",", " "))
    res["tailles_reelles"] = dict(page=page, log7=page * math.log10(7), export=export, chiffres=export * math.log10(256))
    json.dump(res, open("godel.json", "w"), ensure_ascii=False)
