# Les fichiers Lean du dossier

Trois fichiers écrits pour ce dossier, tels que Lean les a acceptés sur notre machine les 20 et 21 décembre 2026. Ils sont de nous, sous la licence MIT du dépôt.

| Fichier | Ce qu'il contient | Ce qu'il importe | Le rapport qui en rend compte |
|---|---|---|---|
| [`Riemann.lean`](Riemann.lean) | trois phrases sur les zéros de ζ | `Main`, c'est-à-dire la preuve de novembre elle-même | [`../verification/les_deux_enonces.md`](../verification/les_deux_enonces.md) |
| [`Stepanov.lean`](Stepanov.lean) | sept énoncés sur des polynômes modulo p, et la phrase du théorème de Stepanov | `Mathlib` seulement | [`../verification/les_cinq_pieces.md`](../verification/les_cinq_pieces.md) |
| [`Stepanov2.lean`](Stepanov2.lean) | les mêmes sept énoncés, treize autres, et le théorème de Stepanov pour la courbe y² = f(x) modulo p | `Mathlib` seulement | [`../verification/stepanov_en_lean_2.md`](../verification/stepanov_en_lean_2.md) |

`Stepanov2.lean` contient tout `Stepanov.lean` : le premier est gardé pour mémoire.

## Ce qu'ils démontrent, et ce qu'ils ne démontrent pas

- **`Riemann.lean` ne démontre rien de neuf.** Ses trois phrases redisent l'un des cinq théorèmes de la preuve de novembre, en écartant le point 1 et les zéros triviaux. Elles valent ce que vaut cette preuve, et n'y ajoutent rien.
- **`Stepanov2.lean` démontre la borne de Stepanov sur le corps à p éléments.** Pour p premier impair, f de degré impair d modulo p, N le nombre de couples (x, y) avec y² = f(x), et tout entier ℓ avec 1 ≤ ℓ et ℓ + d < p : |N − p| ≤ 2d + (d + 1)·p/ℓ + d·ℓ·p/(p − d − ℓ). C'est le théorème `Dossier.borne_de_stepanov`. La démonstration suit les sept pas de la section « Démontre-la, ou réfute-la » du [`README`](../README.md), par treize énoncés intermédiaires.
- **C'est un théorème connu depuis 1969.** Sa constante est trop grande : pour le degré 3, la borne est voisine de 7·√p, quand la vraie borne est 2·√p.
- **Il parle de courbes modulo p, pas de ζ.** Et ce n'est pas l'hypothèse de Riemann de ces courbes : il y faudrait la même borne sur tous les corps à pⁿ éléments, puis la théorie de leur fonction zêta.
- **Nous ne savons pas si d'autres l'avaient déjà écrit en Lean.**

## Comment ils ont été vérifiés

Dans le dossier vérifié de la preuve de novembre, sans rien y reconstruire :

| | |
|---|---|
| Dépôt | `lsernau/grh-lean`, dossier `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Mathlib | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Commande | `lake env lean` suivi du nom du fichier, volume monté en lecture seule, réseau coupé |
| Réponse de Lean | aucune erreur ; pour chaque énoncé, les trois axiomes ordinaires : `propext`, `Classical.choice`, `Quot.sound` |
| Durée | 6 secondes pour chacun des deux premiers fichiers, 12 pour le troisième |

- `Riemann.lean` a été accepté au premier essai.
- `Stepanov.lean` l'a été au second : à ce commit de Mathlib, `ZMod.euler_criterion` prend p en argument explicite, ce qui a demandé d'ajouter un `p` à la ligne 11. Aucun énoncé n'a été changé.
- `Stepanov2.lean` : 830 lignes. Ses treize énoncés avaient été écrits par le dossier, sans Lean, et essayés par le calcul ; Lean les a acceptés comme phrases du premier coup, et aucun n'a été retouché. Les preuves ont été écrites par Claude Code en une douzaine de minutes, en trois lots ; les corrections ont toutes porté sur des noms ou des arguments de Mathlib, ou sur une tactique. Lean signale six avertissements : des noms de Mathlib dépréciés. Le fichier ne contient ni `sorry`, ni `axiom`, ni `native_decide`.

L'empreinte sha256 de `Stepanov2.lean`, tel qu'il est publié ici : `55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff`.

## Ce que ce dépôt ne fait pas

Il ne revérifie pas ces fichiers : il n'y a pas de Lean ici. Deux programmes contrôlent seulement qu'ils sont, au caractère près, les textes recopiés dans les rapports : [`../calculs/cinq_pieces.py`](../calculs/cinq_pieces.py) pour les deux premiers, [`../calculs/stepanov_demontre.py`](../calculs/stepanov_demontre.py) pour le troisième. Ce dernier contrôle aussi que les treize énoncés sont ceux de la marche à suivre, que le fichier ne contient aucun raccourci, et quelle preuve cite quelle autre.

Pour les relire soi-même, il faut Lean et Mathlib ; les deux fichiers `Stepanov` n'ont besoin de rien d'autre.

## La suite

La même borne sur tous les corps finis de caractéristique impaire, avec les dérivées de Hasse : le plan tient en quatorze énoncés, essayés par le calcul dans [`../calculs/stepanov_corps_plan.py`](../calculs/stepanov_corps_plan.py). Aucun n'a encore été soumis à Lean.
