# Les fichiers Lean du dossier

Deux fichiers écrits pour ce dossier, tels que Lean les a acceptés sur notre machine le 20 décembre 2026. Ils sont de nous, sous la licence MIT du dépôt.

| Fichier | Ce qu'il contient | Ce qu'il importe | Le rapport qui en rend compte |
|---|---|---|---|
| [`Riemann.lean`](Riemann.lean) | trois phrases sur les zéros de ζ | `Main`, c'est-à-dire la preuve de novembre elle-même | [`../verification/les_deux_enonces.md`](../verification/les_deux_enonces.md) |
| [`Stepanov.lean`](Stepanov.lean) | sept énoncés sur des polynômes modulo p, et la phrase du théorème de Stepanov | `Mathlib` seulement | [`../verification/les_cinq_pieces.md`](../verification/les_cinq_pieces.md) |

## Ce qu'ils démontrent, et ce qu'ils ne démontrent pas

- **`Riemann.lean` ne démontre rien de neuf.** Ses trois phrases redisent l'un des cinq théorèmes de la preuve de novembre, en écartant le point 1 et les zéros triviaux. Elles valent ce que vaut cette preuve, et n'y ajoutent rien.
- **`Stepanov.lean` ne démontre pas le théorème de Stepanov.** Il en démontre sept briques faciles, tirées des pas 1, 3, 4 et 7 de la démonstration en sept pas du dossier (section « Démontre-la, ou réfute-la » du [`README`](../README.md)). La phrase du théorème, `BorneDeStepanov`, y est une définition : Lean l'accepte comme bien formée, rien de plus.
- **Le théorème de Stepanov parle de courbes modulo p, pas de ζ.** Il est connu depuis 1969.

## Comment ils ont été vérifiés

Dans le dossier vérifié de la preuve de novembre, sans rien y reconstruire :

| | |
|---|---|
| Dépôt | `lsernau/grh-lean`, dossier `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Mathlib | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Commande | `lake env lean` suivi du nom du fichier, volume monté en lecture seule, réseau coupé |
| Réponse de Lean | ni erreur ni avertissement ; pour chaque énoncé, les trois axiomes ordinaires : `propext`, `Classical.choice`, `Quot.sound` |
| Durée | 6 secondes par fichier, à peu près |

`Riemann.lean` a été accepté au premier essai. `Stepanov.lean` l'a été au second : à ce commit de Mathlib, `ZMod.euler_criterion` prend p en argument explicite, ce qui a demandé d'ajouter un `p` à la ligne 11. Aucun énoncé n'a été changé.

## Ce que ce dépôt ne fait pas

Il ne revérifie pas ces fichiers : il n'y a pas de Lean ici. Le programme [`../calculs/cinq_pieces.py`](../calculs/cinq_pieces.py) contrôle seulement qu'ils sont, au caractère près, les textes recopiés dans les deux rapports. Pour les relire soi-même, il faut Lean et Mathlib ; `Stepanov.lean` n'a besoin de rien d'autre.

## La suite

Le plan pour aller de ces sept briques au théorème est découpé en treize énoncés, essayés par le calcul dans [`../calculs/stepanov_plan.py`](../calculs/stepanov_plan.py). Aucun n'a encore été soumis à Lean.
