#!/usr/bin/env python3
"""fabrique_defi.py : écrit Defi.lean, Reponse.lean et comparator.json à partir de SommePremiers.lean et de Minoration.lean

L'outil Comparator, livré avec Lean (« lake comparator »), compare deux fichiers :
  - un défi, qui donne des énoncés avec « sorry » à la place des preuves, et n'importe que Mathlib ;
  - une réponse, qui redonne les mêmes énoncés, démontrés.
Il contrôle que les énoncés sont les mêmes, que les preuves n'emploient que les axiomes permis, puis il n'exporte que
ce dont ces énoncés dépendent et le fait relire par les vérificateurs.

Ce programme recopie, mot pour mot, le texte de chaque énoncé « def Nom : Prop := … » des deux fichiers publiés :
  - dans Defi.lean, sous la forme « theorem nom : … := by sorry » ;
  - dans Reponse.lean, sous la forme « theorem nom : … := Fichier.nom », où Fichier.nom est le théorème déjà démontré.
Les deux fichiers ouvrent Finset, comme les fichiers d'origine, pour que les énoncés se lisent de la même façon.

usage : python fabrique_defi.py [--verifier]
Sans option, il écrit les trois fichiers à côté de lui. Avec --verifier, il n'écrit rien et dit si les trois fichiers
présents sont bien ceux qu'il écrirait.

HONNÊTETÉ. Il n'y a pas de Lean ici : ces fichiers ont été écrits sans être lus par Lean. Ce sont les contrôles
automatiques du dépôt qui diront s'il les accepte. Ils ne parlent pas de ζ, et rien ici ne démontre l'hypothèse de Riemann."""
import sys, os, re, json

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["SommePremiers", "Minoration"]


def enonces(nom):
    t = open(os.path.join(ICI, nom + ".lean"), encoding="utf-8").read()
    assert re.findall(r"^open .*$", t, flags=re.M) == ["open Finset"] and re.findall(r"^import .*$", t, flags=re.M) == ["import Mathlib"]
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


if __name__ == "__main__":
    f = fichiers()
    if "--verifier" in sys.argv:
        ok = all(os.path.exists(os.path.join(ICI, n)) and open(os.path.join(ICI, n), encoding="utf-8").read() == t for n, t in f.items())
        print("Defi.lean, Reponse.lean et comparator.json sont ceux que ce programme écrit :", "oui" if ok else "NON")
        sys.exit(0 if ok else 1)
    for n, t in f.items():
        open(os.path.join(ICI, n), "w", encoding="utf-8").write(t)
    print("écrits : " + ", ".join(f) + " ; seize énoncés")
