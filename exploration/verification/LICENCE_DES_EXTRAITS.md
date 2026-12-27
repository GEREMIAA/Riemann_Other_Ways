# Licence des extraits recopiés dans ce dossier

Rédigé le 19 décembre 2026, complété le 20 décembre pour un sixième, un septième, un huitième, un neuvième, un dixième, un onzième, puis un douzième rapport, et le 21 décembre pour un treizième, un quatorzième et un quinzième, puis le 25 décembre pour un seizième, le 26 pour un dix-septième et un dix-huitième, et le 27 pour un dix-neuvième et un vingtième.

Les textes, les figures et les programmes de ce dépôt sont sous la licence MIT du dépôt (fichier `LICENSE` à sa racine). **Font exception les extraits recopiés depuis deux autres projets**, dans vingt rapports de ce dossier. Ces extraits ne sont pas de nous : ils restent sous la licence de leur projet d'origine, la licence Apache 2.0.

Cette note n'est pas un avis juridique. Elle dit d'où viennent les extraits, sous quelle licence, et ce qui a été changé.

## Les deux projets

| Projet | Version lue | Licence | Titulaire des droits |
|---|---|---|---|
| `lsernau/grh-lean` (la preuve, versions `grh-compact` et `grh`) | commit `72fead102f663d5c7a407964a13dc0cf9d977207` | Apache 2.0 | « Copyright 2026 Anthropic, PBC » (fin du `README.md` de ce dépôt, et début de `grh-compact/NOTICE`) |
| Mathlib (`leanprover-community/mathlib4`) | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` | Apache 2.0 | les auteurs de Mathlib ; chaque fichier de Mathlib nomme les siens dans son en-tête |

Le texte de la licence Apache 2.0 : <https://www.apache.org/licenses/LICENSE-2.0>. Il est aussi dans le fichier `LICENSE` de chacun des deux projets.

## Les vingt rapports

| Rapport | Ce qu'il recopie |
|---|---|
| `rapport_verification_grh.md` | le fichier `Statements.lean` de la preuve en entier, les cinq théorèmes de son fichier `Main.lean`, des sorties de Lean |
| `definitions_mathlib.md` | des définitions et des énoncés de Mathlib, des extraits de ses fichiers |
| `mesure_du_neuf.md` | des noms et des énoncés de la preuve |
| `definition_de_l_erreur.md` | des définitions, des énoncés, deux preuves courtes et des en-têtes de fichiers de la preuve |
| `plan_des_auteurs.md` | l'en-tête du fichier principal, deux guides, des extraits de `README.md`, les lignes « Part of » et « This file » des fichiers, des énoncés |
| `longueur_de_la_chaine.md` | trois fichiers de la preuve en entier (`Magnitudes.lean`, `Weights.lean`, `DataExist.lean`), des énoncés, des extraits de preuves, des sorties de Lean, et deux `diff` |
| `les_cinq_comparaisons.md` | six preuves en entier, des définitions, des énoncés, des sorties de Lean, et deux `diff` |
| `d_ou_vient_le_facteur_m.md` | des énoncés, des commentaires de documentation, des définitions, le début de preuves (quarante lignes au plus), des lignes de trois fichiers trouvées par recherche, des sorties de Lean, et deux `diff` |
| `les_trois_pieces.md` | des énoncés, des commentaires de documentation, des définitions, deux preuves en entier, la fin de cinq autres, des lignes trouvées par recherche, et des sorties de Lean |
| `le_second_arrondi.md` | des énoncés, des commentaires de documentation, une définition, deux preuves en entier, dix lignes d'une troisième, et des sorties de Lean (les grandeurs que seize comparaisons opposent) |
| `les_deux_enonces.md` | des énoncés, des commentaires de documentation, une définition, six preuves en entier, des lignes trouvées par recherche, et des sorties de Lean |
| `les_cinq_pieces.md` | des énoncés, des commentaires de documentation, cinq preuves en entier, dix lignes d'une sixième, deux listes de noms, deux lignes de Mathlib, et des sorties de Lean |
| `stepanov_en_lean_2.md` | deux énoncés, un commentaire de documentation, deux preuves en entier, et des sorties de Lean ; le reste de ce rapport, dont un fichier Lean de 830 lignes, est de nous |
| `stepanov_en_lean_3.md` | un énoncé, son commentaire de documentation, sa preuve d'une ligne, et des sorties de Lean ; le reste de ce rapport, dont un fichier Lean de 1 680 lignes, est de nous |
| `poids_et_caracteres.md` | deux lemmes en entier avec leurs commentaires, deux définitions, un commentaire d'en-tête, une entrée de `lake-manifest.json`, la ligne de `lean-toolchain`, et des sorties de Lean ; le reste de ce rapport, dont 190 lignes de Lean, est de nous |
| `la_perte_locale.md` | les dix premières lignes d'un fichier, un énoncé de lemme, et des sorties de Lean. Et surtout le fichier d'appoint `Perte.lean`, recopié en entier : il contient un lemme des auteurs avec sa preuve (le « témoin »), puis deux énoncés repris du sien et deux preuves adaptées de la sienne. Ces parties sont un travail dérivé du leur, sous Apache 2.0 ; le rapport dit, ligne par ligne, ce qui vient d'eux et ce qui a été changé. Les deux lemmes d'appoint de la fin du fichier et le reste du rapport sont de nous |
| `la_somme_du_troisieme_cas.md` | des sorties de Lean, et le nom d'une définition des auteurs, `lambdaLoss`, cité dans un énoncé et dans une preuve qui sont de nous. Le rapport ne recopie aucune ligne de leur dépôt. Le fichier `SommePremiers.lean`, qu'il donne en entier, n'importe que Mathlib : il est de nous, sous la licence MIT de ce dépôt. Le second fichier, dont le rapport donne la partie neuve, importe leur preuve et en dépend |
| `fermer_la_comparaison.md` | des sorties de Lean, dix-huit lignes des fichiers d'appoint précédents, qui sont de nous, et le nom d'une définition des auteurs, `lambdaLoss`, cité dans des énoncés et des preuves qui sont de nous. Le rapport ne recopie aucune ligne de leur dépôt. Le fichier `Minoration.lean`, qu'il donne en entier, n'importe que Mathlib : il est de nous, sous la licence MIT de ce dépôt. Le second fichier, dont le rapport donne la partie neuve, importe leur preuve et en dépend |
| `la_perte_entiere.md` | des sorties de Lean ; **un lemme des auteurs recopié en entier**, `block_defect_le_at_place` (70 lignes de `New/Selmer/OnePlaceDefect.lean`), sous un autre nom et avec trois mots changés ; une vingtaine de ces mêmes lignes reprises dans la preuve d'un énoncé qui est de nous ; quatre réglages de leur fichier de projet ; et des noms de leurs définitions et de leurs lemmes, cités dans des énoncés et des preuves qui sont de nous. Les deux fichiers du rapport importent leur preuve et en dépendent |
| `les_autres_reseaux.md` | des sorties de Lean, et des noms de définitions et de lemmes des auteurs, cités dans des énoncés et des preuves qui sont de nous. Le rapport ne recopie aucune ligne de leur dépôt. Le fichier dont il donne la partie neuve importe leur preuve et en dépend |

## Ce qui a été changé

Rien dans le texte des extraits. Les programmes qui ont écrit les rapports ont seulement :

- numéroté les lignes ;
- coupé certains extraits (c'est alors dit dans le rapport) ;
- recollé les sauts de ligne dans les tableaux.

Les phrases en français autour des extraits sont de ce dossier. Les commandes Lean d'appoint dont plusieurs rapports donnent le texte (`#socle`, `#graphe`, `#comparaisons`, `#appuis`, `#enonce`, `#valeur` et quelques autres) ont été écrites pour ces relevés : elles sont de ce dossier aussi. De même les fichiers `Comptes.lean`, `Taille.lean`, `Riemann.lean`, `Stepanov.lean`, `Stepanov2.lean`, `Stepanov3.lean` et `Stepanov4.lean`, dont `les_trois_pieces.md`, `le_second_arrondi.md`, `les_deux_enonces.md`, `les_cinq_pieces.md`, `stepanov_en_lean_2.md`, `stepanov_en_lean_3.md` et `poids_et_caracteres.md` donnent le texte : leurs énoncés et leurs preuves sont de nous ; les définitions et les théorèmes qu'ils citent sont ceux de la preuve et de Mathlib. Les cinq derniers sont aussi publiés à part, dans le dossier `lean/` : ils sont sous la licence MIT du dépôt. Les quatre fichiers `Stepanov` ne citent que Mathlib.

Un cas à part : `longueur_de_la_chaine.md`, `les_cinq_comparaisons.md` et `d_ou_vient_le_facteur_m.md` rendent compte d'essais faits dans une **copie modifiée** de la preuve. Les `diff` qu'ils montrent (dans `Magnitudes.lean`, `SizeEstimates.lean` et `Main.lean`) sont des changements faits par nous, pour ces essais, et non par les auteurs. Les fichiers modifiés eux-mêmes ne sont pas publiés ici. Les lignes de source que ces rapports citent « depuis la copie », hors de ces trois fichiers, viennent de fichiers que les essais n'ont pas modifiés. Tous les autres extraits de ces trois rapports viennent du dossier d'origine, non modifié.

## Les fichiers NOTICE et ATTRIBUTION

Le dépôt de la preuve contient un fichier `NOTICE` et un fichier `ATTRIBUTION.md` dans chacun de ses deux dossiers (`grh-compact/NOTICE` : 21 lignes ; `grh/NOTICE` : 18 lignes ; `ATTRIBUTION.md` : 194 et 253 lignes). Les rapports n'en citent que le début de `grh-compact/NOTICE` :

> GRH: a Lean 4 proof of the Generalized Riemann Hypothesis for Dirichlet L-functions (compact edition)
> Copyright 2026 Anthropic, PBC

Leur texte complet est dans le dépôt d'origine, au commit indiqué plus haut. Les deux fichiers `NOTICE` sont aussi recopiés en entier dans ce même dossier, sous les noms `NOTICE_grh-compact.txt` et `NOTICE_grh.txt`.

## Ce que cette note ne couvre pas

Les brouillons, les articles et les pages web cités ailleurs dans le dossier ne sont pas recopiés : ils sont résumés avec nos mots, et cités par leur titre ou par un lien.
