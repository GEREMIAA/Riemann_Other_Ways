# Les fichiers Lean du dossier

Quatre fichiers écrits pour ce dossier, tels que Lean les a acceptés sur notre machine les 20 et 21 décembre 2026. Ils sont de nous, sous la licence MIT du dépôt.

| Fichier | Ce qu'il contient | Ce qu'il importe | Le rapport qui en rend compte |
|---|---|---|---|
| [`Riemann.lean`](Riemann.lean) | trois phrases sur les zéros de ζ | `Main`, c'est-à-dire la preuve de novembre elle-même | [`../verification/les_deux_enonces.md`](../verification/les_deux_enonces.md) |
| [`Stepanov.lean`](Stepanov.lean) | sept énoncés sur des polynômes modulo p, et la phrase du théorème de Stepanov | `Mathlib` seulement | [`../verification/les_cinq_pieces.md`](../verification/les_cinq_pieces.md) |
| [`Stepanov2.lean`](Stepanov2.lean) | les mêmes, treize énoncés de plus, et la borne de Stepanov pour y² = f(x) modulo p | `Mathlib` seulement | [`../verification/stepanov_en_lean_2.md`](../verification/stepanov_en_lean_2.md) |
| [`Stepanov3.lean`](Stepanov3.lean) | les mêmes, dix-huit énoncés de plus, et la même borne sur tout corps fini de caractéristique impaire | `Mathlib` seulement | [`../verification/stepanov_en_lean_3.md`](../verification/stepanov_en_lean_3.md) |

`Stepanov3.lean` contient tout `Stepanov2.lean`, qui contient tout `Stepanov.lean` : les deux premiers sont gardés pour mémoire. Pour tout lire d'un coup, c'est `Stepanov3.lean` qu'il faut prendre.

## Ce qu'ils démontrent, et ce qu'ils ne démontrent pas

- **`Riemann.lean` ne démontre rien de neuf.** Ses trois phrases redisent l'un des cinq théorèmes de la preuve de novembre, en écartant le point 1 et les zéros triviaux. Elles valent ce que vaut cette preuve, et n'y ajoutent rien.
- **`Stepanov3.lean` démontre une borne en √q sur tout corps fini de caractéristique impaire.** Soit L un tel corps, à q éléments, f un polynôme de degré impair d à coefficients dans L, et N le nombre de couples (x, y) avec y² = f(x). Alors |N − q| ≤ 5·d·√q : c'est le théorème `Dossier.exposant_un_demi`. Il vient d'une borne plus précise, `Dossier.borne_de_stepanov_corps`, où l'on choisit une multiplicité ℓ : |N − q| ≤ 2d + (d + 1)·q/ℓ + d·ℓ·q/(q − d − ℓ).
- **Sur le corps à p éléments**, la même borne est démontrée deux fois : par `Dossier.borne_de_stepanov`, avec les dérivées ordinaires, et comme cas particulier de la précédente (`Dossier.redonne_le_cas_premier`).
- **C'est un théorème connu** : Stepanov en 1969 pour le corps à p éléments, étendu dans les années suivantes par Stepanov lui-même, Schmidt et Bombieri. Sa constante est trop grande : 5·d, quand la vraie borne, celle de Weil, a d − 1.
- **Il borne un nombre de points.** L'hypothèse de Riemann de ces courbes est un énoncé sur les zéros de leur fonction zêta. On sait qu'une borne en √q sur tous les corps finis l'entraîne ; ce passage n'est écrit dans aucun de ces fichiers.
- **Il ne parle pas de ζ.**
- **Nous ne savons pas si d'autres l'avaient déjà écrit en Lean.**

## Comment ils ont été vérifiés

Dans le dossier vérifié de la preuve de novembre, sans rien y reconstruire :

| | |
|---|---|
| Dépôt | `lsernau/grh-lean`, dossier `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Mathlib | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Commande | `lake env lean` suivi du nom du fichier, volume monté en lecture seule, réseau coupé |
| Réponse de Lean | aucune erreur ; pour chaque énoncé, les trois axiomes ordinaires : `propext`, `Classical.choice`, `Quot.sound` |
| Durée | 6 secondes pour chacun des deux premiers fichiers, 12 pour le troisième, 14 pour le quatrième |

- `Riemann.lean` a été accepté au premier essai.
- `Stepanov.lean` l'a été au second : à ce commit de Mathlib, `ZMod.euler_criterion` prend p en argument explicite. Aucun énoncé n'a été changé.
- `Stepanov2.lean` : 830 lignes. Ses treize énoncés avaient été écrits par le dossier, sans Lean, et essayés par le calcul ; Lean les a acceptés comme phrases du premier coup, et aucun n'a été retouché. Les preuves ont été écrites par Claude Code en une douzaine de minutes.
- `Stepanov3.lean` : 1 680 lignes. De même : dix-huit énoncés écrits sans Lean et essayés par le calcul sur des corps de 3 à 125 éléments, acceptés comme phrases du premier coup, aucun retouché ; des preuves écrites par Claude Code en treize minutes, avec deux corrections, toutes deux sur des noms ou des arguments de Mathlib.
- Lean signale des avertissements : des noms de Mathlib dépréciés. Aucun fichier ne contient `sorry`, `axiom` ni `native_decide`.

Les empreintes sha256 des fichiers publiés ici :

| Fichier | Empreinte | Relevée aussi sur la machine |
|---|---|---|
| `Stepanov2.lean` | `55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff` | oui, la même |
| `Stepanov3.lean` | `d837256d8fb11ef71c92a3e9a439faea8157bfc92fa1517a58112c95147072ff` | oui, la même |

## Ce que ce dépôt ne fait pas

Il ne revérifie pas ces fichiers : il n'y a pas de Lean ici. Trois programmes contrôlent seulement qu'ils sont, au caractère près, les textes recopiés dans les rapports : [`../calculs/cinq_pieces.py`](../calculs/cinq_pieces.py) pour les deux premiers, [`../calculs/stepanov_demontre.py`](../calculs/stepanov_demontre.py) pour le troisième, [`../calculs/stepanov_corps_demontre.py`](../calculs/stepanov_corps_demontre.py) pour le quatrième. Les deux derniers contrôlent aussi que les énoncés sont ceux des marches à suivre, que le fichier ne contient aucun raccourci, et quelle preuve cite quelle autre.

Personne d'autre que nous n'a encore relancé Lean sur ces fichiers. Pour le faire, il faut Lean et Mathlib au commit indiqué ; les trois fichiers `Stepanov` n'ont besoin de rien d'autre.
