#!/usr/bin/env python3
"""second_defi.py : le second défi, pour les énoncés sur les courbes — ce qu'il contient, et ce que ses preuves appellent

Le premier défi du dossier (lean/Defi.lean) donnait seize énoncés d'arithmétique à l'outil Comparator de Lean ; les cinq
vérificateurs livrés avec Lean les ont acceptés le 28 décembre 2026. Ce programme prépare et contrôle le second, pour les
énoncés de lean/Stepanov4.lean sur les courbes y² = f(x). Il ne lit que du texte. Il fait cinq choses :
  1. il compte ce que Stepanov4.lean déclare, et vérifie que les trois autres fichiers Stepanov en sont le début ;
  2. il trie les énoncés nommés : ceux qui se disent avec Mathlib seul, et ceux qui nomment une définition du fichier ;
  3. il vérifie que lean/DefiCourbes.lean et lean/ReponseCourbes.lean redonnent les premiers, mot pour mot ;
  4. il cherche, dans le texte des preuves, ce que ces énoncés appellent, de proche en proche ;
  5. il vérifie que le premier défi n'a pas bougé.

usage : python second_defi.py        (instantané)
La sortie publiée est second_defi.txt.

HONNÊTETÉ. Il n'y a pas de Lean ici. Le point 4 lit des noms dans un texte : un nom cité est compté comme appelé, et Lean
peut voir les choses autrement. Ce que l'outil exportera vraiment, et ce que les vérificateurs en diront, seule la page du
lancement le dira. Ces énoncés parlent de courbes sur des corps finis. Rien ici ne démontre l'hypothèse de Riemann."""
import os, re, json, hashlib

ICI = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.join(ICI, "..", "lean")
lire = lambda n: open(os.path.join(LEAN, n), encoding="utf-8").read()
MOTS = r"[A-Za-z_][\w']*"
DECL = r"^(?:noncomputable )?(?:def|theorem|lemma|abbrev|instance|structure|inductive|class) (\w+)"


def sans_commentaires(t):
    t = re.sub(r"/-(?:[^-]|-(?!/))*-/", lambda m: "\n" * m.group(0).count("\n"), t)
    return re.sub(r"--.*", "", t)


def main():
    S4 = lire("Stepanov4.lean")
    print("Le second défi : les énoncés sur les courbes")
    print("============================================")
    print()
    print("1. Ce que Stepanov4.lean déclare")
    noms = re.findall(DECL, S4, flags=re.M)
    assert len(noms) == len(set(noms))
    defs = re.findall(r"^(/-- (?:[^-]|-(?!/))*-/)\ndef (\w+) : Prop :=\n((?:[ \t]+\S.*\n)+)", S4, flags=re.M)
    preuves = dict((b, a) for a, b in re.findall(r"^theorem (\w+) : (\w+) :=", S4, flags=re.M))
    assert len(defs) == len(preuves) and all(d[1] in preuves for d in defs)
    affiches = []
    for f in ["Stepanov.lean", "Stepanov2.lean", "Stepanov3.lean", "Stepanov4.lean"]:
        t = lire(f)
        affiches += re.findall(r"^#print axioms (\w+)$", t, flags=re.M)
        if f != "Stepanov4.lean":
            assert S4.startswith(t[:t.index("#print axioms")].rstrip()), f
    assert len(affiches) == len(set(affiches)) and set(affiches) <= set(noms)
    directs = [n for n in affiches if n not in preuves.values()]
    print(f"   {len(S4.splitlines())} lignes ; {len(noms)} déclarations, toutes de noms différents.")
    print(f"   Les trois autres fichiers Stepanov en sont le début, mot pour mot : oui.")
    print(f"   Les quatre fichiers demandent à Lean les axiomes de {len(affiches)} théorèmes : {len(directs)} énoncés écrits directement,")
    print(f"   et {len(defs)} énoncés nommés, de la forme « def Nom : Prop := … » puis « theorem nom : Nom ».")
    print(f"   Rien dans le fichier ne change la lecture d'un énoncé ailleurs (ni instance, ni notation, ni réglage) : "
          + ("oui" if not re.search(r"^\s*(?:instance|attribute|notation|infix|prefix|postfix|macro|syntax|set_option|universe|variable|local|scoped)\b", S4, flags=re.M) else "NON") + ".")
    print()
    print("2. Le tri des énoncés nommés")
    declares = set(noms)
    garde, autres = [], []
    for doc, d, corps in defs:
        cites = sorted(set(re.findall(MOTS, corps)) & declares)
        (autres if cites else garde).append((preuves[d], d, corps, cites))
    assert len(garde) == 17 and len(autres) == 19
    print(f"   {len(garde)} énoncés ne nomment aucune déclaration du fichier : ils se disent avec Mathlib seul.")
    for nom, d, corps, _ in garde:
        print(f"      {nom:<26} {'pour tout univers de types' if 'Type*' in corps else ''}".rstrip())
    aux = sorted(set(c for a in autres for c in a[3]))
    print(f"   {len(autres)} énoncés nomment une déclaration du fichier : {', '.join(aux)}.")
    for nom, d, corps, cites in autres:
        print(f"      {nom:<26} {', '.join(cites)}")
    n_univers = sum(1 for g in garde if "Type*" in g[2])
    n_crochets = sum(1 for g in garde if re.search(r"\[(?:Fact|Field|Fintype|DecidableEq)\b", g[2]))
    print(f"   Parmi les premiers, {n_univers} valent pour tout univers de types, et {n_crochets} demandent une structure entre crochets")
    print("   (un corps, un corps fini, un nombre premier). Le premier défi n'avait ni l'un ni l'autre.")
    print()
    print("3. Le défi et la réponse")
    D, R, C = lire("DefiCourbes.lean"), lire("ReponseCourbes.lean"), json.loads(lire("comparator_courbes.json"))
    assert re.findall(r"^import .*$", D, flags=re.M) == ["import Mathlib"] and re.findall(r"^import .*$", R, flags=re.M) == ["import Stepanov4"]
    assert re.findall(r"^open .*$", D, flags=re.M) == ["open Polynomial"] == re.findall(r"^open .*$", R, flags=re.M)
    for nom, d, corps, _ in garde:
        c = corps.rstrip("\n")
        assert f"theorem {nom} :\n{c} := by\n  sorry\n" in D, nom
        assert f"theorem {nom} :\n{c} :=\n  Dossier.{nom}\n" in R, nom
    assert len(re.findall(r"^theorem ", D, flags=re.M)) == 17 == len(re.findall(r"^theorem ", R, flags=re.M))
    assert len(re.findall(r"^  sorry$", D, flags=re.M)) == 17 and "sorry" not in R
    assert C["theorem_names"] == ["DefiCourbes." + g[0] for g in garde] and C["challenge_module"] == "DefiCourbes" and C["solution_module"] == "ReponseCourbes"
    assert C["permitted_axioms"] == ["propext", "Quot.sound", "Classical.choice"] and C["definition_names"] == [] and C["enable_nanoda"] is True
    print(f"   DefiCourbes.lean : {len(D.splitlines())} lignes ; il n'importe que Mathlib ; 17 énoncés, chacun suivi de sorry.")
    print(f"   ReponseCourbes.lean : {len(R.splitlines())} lignes ; il n'importe que Stepanov4 ; 17 énoncés, aucun sorry ;")
    print("      chacun est démontré par le théorème du même nom de Stepanov4.lean.")
    print("   Le texte de chaque énoncé est, au caractère près, celui du fichier d'origine, dans le défi et dans la réponse : oui.")
    print("   comparator_courbes.json : les 17 noms, dans l'ordre du fichier ; les trois axiomes ordinaires ; nanoda demandé.")
    print()
    print("4. Ce que les preuves appellent, d'après le texte")
    sc = sans_commentaires(S4)
    pos = [(m.start(), m.group(1)) for m in re.finditer(DECL, sc, flags=re.M)]
    assert [n for _, n in pos] == noms
    cite = {}
    for i, (p, n) in enumerate(pos):
        fin = pos[i + 1][0] if i + 1 < len(pos) else len(sc)
        cite[n] = (set(re.findall(MOTS, sc[p:fin])) & declares) - {n}
    vu, pile = set(), [g[0] for g in garde]
    while pile:
        n = pile.pop()
        if n not in vu:
            vu.add(n)
            pile += sorted(cite[n])
    hors = [n for n in noms if n not in vu]
    print(f"   En partant des 17 énoncés et en suivant les noms cités, on atteint {len(vu)} des {len(noms)} déclarations du fichier.")
    print(f"   Des {len(affiches)} théorèmes dont les fichiers demandent les axiomes, {sum(1 for n in affiches if n in vu)} sont atteints.")
    print(f"   Non atteints : {', '.join(hors)}.")
    print(f"   Des {len(autres)} énoncés qui nomment une définition du fichier, {sum(1 for a in autres if a[0] in vu)} servent donc dans les preuves des 17.")
    assert len(vu) == 117 and hors == ["RedonneLeCasPremier", "redonne_le_cas_premier"]
    print()
    print("5. Le premier défi")
    e = lambda n: hashlib.sha256(lire(n).encode("utf-8")).hexdigest()
    attendu = {"Defi.lean": "920332f3c432bc9eb1086cbde37ad4c924f286d3e99b6b7973c3922c46687aed", "Reponse.lean": "7bf6fbcb5b5edaf1f587de545287291a07b753c5302b676b59167f35aa7299d5", "comparator.json": "a7c1d99d9d9d55348de4fe3aff2feb8537f5a17fae07be8405ea858e68bdb861"}
    for n, h in attendu.items():
        assert e(n) == h, n
        print(f"   {n:<16} sha256 {e(n)[:16]}… : celui que les vérificateurs ont accepté le 28 décembre.")
    print()
    print("Ce que ce programme ne dit pas : si Lean accepte le second défi et sa réponse. Il n'y a pas de Lean ici.")
    print("Ces énoncés parlent de courbes sur des corps finis. Rien ici ne démontre l'hypothèse de Riemann.")


if __name__ == "__main__":
    main()
