# caracteres.py : tous les caractères de Dirichlet modulo q, et le coefficient c_χ(H) de la prédiction.
#
# Pour un motif H = (h_1, …, h_k) et un caractère χ modulo q, la prédiction au premier ordre (article_jumeaux.pdf) est
#   c_χ(H) = moyenne, sur les classes a admissibles modulo q (toutes les a + h_i premières à q), de Σ_i χ̄(a + h_i).
# Ce fichier fabrique les caractères (par les générateurs du groupe (Z/q)*), dit lesquels sont primitifs, pairs, réels,
# calcule c_χ(H) par la définition, et vérifie la formule close pour les paires :
#   pour χ primitif de conducteur q, et H = (0, h) :
#     c_χ(h) = 2·μ(q)·χ̄(h) / Π_{p | q} (p − 2)   si q est impair, sans facteur carré, premier à h, et χ pair ;
#     c_χ(h) = 0                                   dans tous les autres cas.
# Usage : python3 caracteres.py        (vérifie la formule pour tous les modules de 3 à 120 et tous les écarts h ≤ 60)
import math, cmath, itertools
import numpy as np

def facteurs(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def mobius(n):
    f = facteurs(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)

def _generateurs(q):
    """générateurs de (Z/q)* et leurs ordres, par le théorème chinois"""
    gens = []
    for p, e in facteurs(q).items():
        pe = p ** e; reste = q // pe
        def releve(g):                                     # x ≡ g (mod p^e), x ≡ 1 (mod le reste)
            return next(x for x in range(1, q + 1) if x % pe == g % pe and (reste == 1 or x % reste == 1))
        if p == 2:
            if e >= 2: gens.append((releve(pe - 1), 2))
            if e >= 3: gens.append((releve(5), 2 ** (e - 2)))
        else:
            phi = (p - 1) * p ** (e - 1)
            g = next(g for g in range(2, pe) if math.gcd(g, p) == 1 and all(pow(g, phi // r, pe) != 1 for r in facteurs(phi)))
            gens.append((releve(g), phi))
    return gens

def caracteres(q):
    """liste de dictionnaires : valeurs (tableau complexe de taille q, nul hors des unités), exposants, primitif, pair, reel.
    Un seul représentant par paire {χ, χ̄} ; le caractère principal est omis."""
    gens = _generateurs(q); unites = [a for a in range(q) if math.gcd(a, q) == 1]
    log = {}
    for expo in itertools.product(*[range(o) for _, o in gens]):
        a = 1
        for (g, _), e in zip(gens, expo): a = a * pow(g, e, q) % q
        log[a] = expo
    assert len(log) == len(unites)
    out = []; vus = set()
    for m in itertools.product(*[range(o) for _, o in gens]):
        if not any(m): continue
        conj = tuple((-mi) % o for mi, (_, o) in zip(m, gens))
        if conj in vus: continue
        vus.add(m)
        v = np.zeros(q, complex)
        for a in unites: v[a] = cmath.exp(2j * math.pi * sum(mi * ei / o for mi, ei, (_, o) in zip(m, log[a], gens)))
        v = np.where(np.abs(v.imag) < 1e-12, v.real, v) + 0j; v = np.where(np.abs(v.real) < 1e-12, 1j * v.imag, v)
        primitif = all(any(abs(v[a] - 1) > 1e-9 for a in unites if (a - 1) % (q // p) == 0) for p in facteurs(q))
        out.append(dict(q=q, m=m, valeurs=v, primitif=primitif, pair=abs(v[q - 1] - 1) < 1e-9, reel=(conj == m)))
    return out

def c_chi(chi, H):
    """le coefficient de la prédiction, par la définition"""
    q, v = chi["q"], chi["valeurs"]
    adm = [a for a in range(q) if all(math.gcd(a + h, q) == 1 for h in H)]
    if not adm: return 0j
    return sum(np.conj(v[(a + h) % q]) for a in adm for h in H) / len(adm)

def c_chi_paire_formule(chi, h):
    """la formule close pour H = (0, h), valable pour χ primitif"""
    q = chi["q"]; f = facteurs(q)
    if q % 2 == 0 or any(e > 1 for e in f.values()) or math.gcd(h, q) > 1 or not chi["pair"]: return 0j
    return 2 * mobius(q) * np.conj(chi["valeurs"][h % q]) / math.prod(p - 2 for p in f)

if __name__ == "__main__":
    n = 0; pire = 0.0
    for q in range(3, 121):
        for chi in caracteres(q):
            if not chi["primitif"]: continue
            for h in range(2, 61, 2):
                pire = max(pire, abs(c_chi(chi, (0, h)) - c_chi_paire_formule(chi, h))); n += 1
    print(f"formule close vérifiée sur {n} couples (caractère primitif, écart) : plus grand écart {pire:.1e}")
    for q in (5, 7, 15, 21, 105):
        ch = [c for c in caracteres(q) if c["primitif"]]
        print(f"q = {q:>3} : {len(ch)} caractères primitifs à conjugaison près, dont {sum(c['pair'] for c in ch)} pairs ; |c| = {max(abs(c_chi(c, (0, 2))) for c in ch):.4f} pour h = 2")
