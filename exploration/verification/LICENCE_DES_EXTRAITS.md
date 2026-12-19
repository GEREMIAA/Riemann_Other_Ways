# Licence des extraits recopiés dans ce dossier

Rédigé le 19 décembre 2026.

Les textes, les figures et les programmes de ce dépôt sont sous la licence MIT du dépôt (fichier `LICENSE` à sa racine). **Font exception les extraits recopiés depuis deux autres projets**, dans cinq rapports de ce dossier. Ces extraits ne sont pas de nous : ils restent sous la licence de leur projet d'origine, la licence Apache 2.0.

Cette note n'est pas un avis juridique. Elle dit d'où viennent les extraits, sous quelle licence, et ce qui a été changé.

## Les deux projets

| Projet | Version lue | Licence | Titulaire des droits |
|---|---|---|---|
| `lsernau/grh-lean` (la preuve, versions `grh-compact` et `grh`) | commit `72fead102f663d5c7a407964a13dc0cf9d977207` | Apache 2.0 | « Copyright 2026 Anthropic, PBC » (fin du `README.md` de ce dépôt, et début de `grh-compact/NOTICE`) |
| Mathlib (`leanprover-community/mathlib4`) | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` | Apache 2.0 | les auteurs de Mathlib ; chaque fichier de Mathlib nomme les siens dans son en-tête |

Le texte de la licence Apache 2.0 : <https://www.apache.org/licenses/LICENSE-2.0>. Il est aussi dans le fichier `LICENSE` de chacun des deux projets.

## Les cinq rapports

| Rapport | Ce qu'il recopie |
|---|---|
| `rapport_verification_grh.md` | le fichier `Statements.lean` de la preuve en entier, les cinq théorèmes de son fichier `Main.lean`, des sorties de Lean |
| `definitions_mathlib.md` | des définitions et des énoncés de Mathlib, des extraits de ses fichiers |
| `mesure_du_neuf.md` | des noms et des énoncés de la preuve |
| `definition_de_l_erreur.md` | des définitions, des énoncés, deux preuves courtes et des en-têtes de fichiers de la preuve |
| `plan_des_auteurs.md` | l'en-tête du fichier principal, deux guides, des extraits de `README.md`, les lignes « Part of » et « This file » des fichiers, des énoncés |

## Ce qui a été changé

Rien dans le texte des extraits. Les programmes qui ont écrit les rapports ont seulement :

- numéroté les lignes ;
- coupé certains extraits (c'est alors dit dans le rapport) ;
- recollé les sauts de ligne dans les tableaux.

Les phrases en français autour des extraits sont de ce dossier.

## Les fichiers NOTICE et ATTRIBUTION

Le dépôt de la preuve contient un fichier `NOTICE` et un fichier `ATTRIBUTION.md` dans chacun de ses deux dossiers (`grh-compact/NOTICE` : 21 lignes ; `grh/NOTICE` : 18 lignes ; `ATTRIBUTION.md` : 194 et 253 lignes). Les rapports n'en citent que le début de `grh-compact/NOTICE` :

> GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions (compact edition)
> Copyright 2026 Anthropic, PBC

Leur texte complet est dans le dépôt d'origine, au commit indiqué plus haut. Si des copies entières ont été ajoutées ici, elles s'appellent `NOTICE_grh-compact.txt` et `NOTICE_grh.txt`, dans ce même dossier.

## Ce que cette note ne couvre pas

Les brouillons, les articles et les pages web cités ailleurs dans le dossier ne sont pas recopiés : ils sont résumés avec nos mots, et cités par leur titre ou par un lien.
