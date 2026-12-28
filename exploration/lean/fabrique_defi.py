#!/usr/bin/env python3
"""fabrique_defi.py : écrit les deux défis du dossier, leurs réponses et leurs réglages, à partir des fichiers Lean publiés

L'outil Comparator, livré avec Lean (« lake comparator »), compare deux fichiers :
  - un défi, qui donne des énoncés avec « sorry » à la place des preuves, et n'importe que Mathlib ;
  - une réponse, qui redonne les mêmes énoncés, démontrés.
Il contrôle que les énoncés sont les mêmes, que les preuves n'emploient que les axiomes permis, puis il n'exporte que
ce dont ces énoncés dépendent et le fait relire par les vérificateurs.

Ce programme recopie, mot pour mot, le texte de chaque énoncé « def Nom : Prop := … » des fichiers publiés :
  - dans le défi, sous la forme « theorem nom : … := by sorry » ;
  - dans la réponse, sous la forme « theorem nom : … := Fichier.nom », où Fichier.nom est le théorème déjà démontré.
Le défi et la réponse ouvrent le même espace de noms que le fichier d'origine, pour que les énoncés se lisent de la même façon.
Le commentaire qui précède chaque énoncé est recopié aussi. Une exception, dans le second défi : le premier énoncé était
à l'origine un but, et son commentaire disait « Rien n'est démontré ici » ; il a été démontré depuis, et le commentaire le dit.

Premier défi (28 décembre 2026, essayé et relevé le jour même) : les seize énoncés d'arithmétique de SommePremiers.lean et
de Minoration.lean. Fichiers : Defi.lean, Reponse.lean, comparator.json.

Second défi (28 décembre 2026 au soir) : les énoncés de Stepanov4.lean sur les courbes y² = f(x) qui se disent avec
Mathlib seul, c'est-à-dire ceux dont le texte ne nomme aucune définition du fichier. Il y en a dix-sept. Les autres
énoncés du fichier parlent de polynômes auxiliaires définis par le dossier ; ils servent dans les preuves des premiers.
Fichiers : DefiCourbes.lean, ReponseCourbes.lean, comparator_courbes.json.

usage : python fabrique_defi.py [--verifier]
Sans option, il écrit les six fichiers à côté de lui. Avec --verifier, il n'écrit rien et dit si les six fichiers
présents sont bien ceux qu'il écrirait.

HONNÊTETÉ. Il n'y a pas de Lean ici : ces fichiers ont été écrits sans être lus par Lean. Ce sont les contrôles
automatiques du dépôt qui disent s'il les accepte. Le premier défi a été accepté ; le second n'a pas été essayé avant
d'être publié. Aucun ne parle de ζ, et rien ici ne démontre l'hypothèse de Riemann."""
import sys, os, re, json

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["SommePremiers", "Minoration"]
AXIOMES = ["propext", "Quot.sound", "Classical.choice"]


def enonces(nom, ouverture="open Finset"):
    t = open(os.path.join(ICI, nom + ".lean"), encoding="utf-8").read()
    assert re.findall(r"^open .*$", t, flags=re.M) == [ouverture] and re.findall(r"^import .*$", t, flags=re.M) == ["import Mathlib"]
    defs = re.findall(r"^(/-- (?:[^-]|-(?!/))*-/)\ndef (\w+) : Prop :=\n((?:[ \t]+\S.*\n)+)", t, flags=re.M)
    preuves = dict((b, a) for a, b in re.findall(r"^theorem (\w+) : (\w+) :=", t, flags=re.M))
    assert len(defs) == len(preuves) and all(d[1] in preuves for d in defs), nom
    return [(doc, preuves[d], corps.rstrip("\n")) for doc, d, corps in defs]


def fichiers():
    tout = [(src, e) for src in SOURCES for e in enonces(src)]
    noms = [e[1] for _, e in tout]
    assert len(noms) == len(set(noms)) == 16
    defi = ["import Mathlib", "",
            "/-! Le défi : les seize énoncés d'arithmétique du dossier, avec `sorry` à la place de leurs preuves,",
            "pour l'outil Comparator. Ce fichier n'importe que Mathlib, et rien ne l'importe. Les preuves sont dans",
            "`SommePremiers.lean` et `Minoration.lean` ; `Reponse.lean` fait le lien. Écrit par `fabrique_defi.py`. -/", "",
            "open Finset", "", "namespace Defi", ""]
    rep = ["import SommePremiers", "import Minoration", "",
           "/-! La réponse au défi : les seize énoncés de `Defi.lean`, redonnés mot pour mot, chacun démontré par le",
           "théorème du même nom de `SommePremiers.lean` ou de `Minoration.lean`. Ce fichier n'importe pas `Defi.lean`.",
           "Écrit par `fabrique_defi.py`. -/", "",
           "open Finset", "", "namespace Defi", ""]
    for src, (doc, nom, corps) in tout:
        defi += [doc, f"theorem {nom} :", corps + " := by", "  sorry", ""]
        rep += [doc, f"theorem {nom} :", corps + " :=", f"  {src}.{nom}", ""]
    defi += ["end Defi"]
    rep += ["end Defi", ""] + [f"#print axioms Defi.{n}" for n in noms]
    conf = {"challenge_module": "Defi", "solution_module": "Reponse", "theorem_names": ["Defi." + n for n in noms], "definition_names": [],
            "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"], "enable_nanoda": True}
    return {"Defi.lean": "\n".join(defi) + "\n", "Reponse.lean": "\n".join(rep) + "\n", "comparator.json": json.dumps(conf, indent=2, ensure_ascii=False) + "\n"}


def noms_du_fichier(nom):
    """Tous les noms que le fichier déclare (définitions et théorèmes)."""
    t = open(os.path.join(ICI, nom + ".lean"), encoding="utf-8").read()
    return set(re.findall(r"^(?:noncomputable )?(?:def|theorem|lemma|abbrev|instance|structure|inductive|class) (\w+)", t, flags=re.M))


def courbes():
    """Le second défi : les énoncés de Stepanov4.lean dont le texte ne nomme aucune déclaration du fichier."""
    src = "Stepanov4"
    t = open(os.path.join(ICI, src + ".lean"), encoding="utf-8").read()
    assert re.findall(r"^namespace .*$", t, flags=re.M) == ["namespace Dossier"]
    # rien dans le fichier ne change la façon dont Lean lit un énoncé ailleurs : ni instance, ni notation, ni réglage
    assert not re.search(r"^\s*(?:instance|attribute|notation|infix|prefix|postfix|macro|syntax|set_option|universe|variable|local|scoped)\b", t, flags=re.M)
    declares = noms_du_fichier(src)
    tous = enonces(src, "open Polynomial")
    assert len(tous) == 36
    garde = [(doc, nom, corps) for doc, nom, corps in tous if not (set(re.findall(r"[A-Za-z_][\w']*", corps)) & declares)]
    assert garde[0][1] == "borne_de_stepanov" and "Rien n'est démontré ici" in garde[0][0]
    garde[0] = ("/-- La borne de Stepanov pour la courbe y² = f(x) modulo p, avec une multiplicité ℓ à choisir. À l'origine un but ;\n"
                "démontrée depuis dans le dossier. -/", garde[0][1], garde[0][2])
    noms = [e[1] for e in garde]
    assert len(noms) == len(set(noms)) == 17 and not (set(noms) & set(re.findall(r"[A-Za-z_][\w']*", "\n".join(e[2] for e in garde))))
    defi = ["import Mathlib", "",
            "/-! Le second défi : dix-sept énoncés du dossier sur les courbes y² = f(x) sur un corps fini, avec `sorry` à la",
            "place de leurs preuves, pour l'outil Comparator. Ce sont les énoncés de `Stepanov4.lean` qui se disent avec",
            "Mathlib seul. Ce fichier n'importe que Mathlib, et rien ne l'importe. Les preuves sont dans `Stepanov4.lean` ;",
            "`ReponseCourbes.lean` fait le lien. Écrit par `fabrique_defi.py`. -/", "",
            "open Polynomial", "", "namespace DefiCourbes", ""]
    rep = ["import Stepanov4", "",
           "/-! La réponse au second défi : les dix-sept énoncés de `DefiCourbes.lean`, redonnés mot pour mot, chacun",
           "démontré par le théorème du même nom de `Stepanov4.lean`. Ce fichier n'importe pas `DefiCourbes.lean`.",
           "Écrit par `fabrique_defi.py`. -/", "",
           "open Polynomial", "", "namespace DefiCourbes", ""]
    for doc, nom, corps in garde:
        defi += [doc, f"theorem {nom} :", corps + " := by", "  sorry", ""]
        rep += [doc, f"theorem {nom} :", corps + " :=", f"  Dossier.{nom}", ""]
    defi += ["end DefiCourbes"]
    rep += ["end DefiCourbes", ""] + [f"#print axioms DefiCourbes.{n}" for n in noms]
    conf = {"challenge_module": "DefiCourbes", "solution_module": "ReponseCourbes", "theorem_names": ["DefiCourbes." + n for n in noms],
            "definition_names": [], "permitted_axioms": AXIOMES, "enable_nanoda": True}
    return {"DefiCourbes.lean": "\n".join(defi) + "\n", "ReponseCourbes.lean": "\n".join(rep) + "\n",
            "comparator_courbes.json": json.dumps(conf, indent=2, ensure_ascii=False) + "\n"}


if __name__ == "__main__":
    f = fichiers()
    f.update(courbes())
    if "--verifier" in sys.argv:
        ok = all(os.path.exists(os.path.join(ICI, n)) and open(os.path.join(ICI, n), encoding="utf-8").read() == t for n, t in f.items())
        print("Les six fichiers des deux défis sont ceux que ce programme écrit :", "oui" if ok else "NON")
        sys.exit(0 if ok else 1)
    for n, t in f.items():
        open(os.path.join(ICI, n), "w", encoding="utf-8").write(t)
    print("écrits : " + ", ".join(f) + " ; seize énoncés d'arithmétique, dix-sept sur les courbes")
