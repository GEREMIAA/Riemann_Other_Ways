# Les fichiers Lean du dossier

Sept fichiers écrits pour ce dossier, tels que Lean les a acceptés sur notre machine les 20, 21 et 26 décembre 2026 ; un fichier de projet et un script pour les relire ailleurs ; et un contrôle automatique qui le fait sur une machine de GitHub. Ils sont de nous, sous la licence MIT du dépôt.

| Fichier | Ce qu'il contient | Ce qu'il importe | Le rapport qui en rend compte |
|---|---|---|---|
| [`Riemann.lean`](Riemann.lean) | trois phrases sur les zéros de ζ | `Main`, c'est-à-dire la preuve de novembre elle-même | [`../verification/les_deux_enonces.md`](../verification/les_deux_enonces.md) |
| [`Stepanov.lean`](Stepanov.lean) | sept énoncés sur des polynômes modulo p, et la phrase du théorème de Stepanov | `Mathlib` seulement | [`../verification/les_cinq_pieces.md`](../verification/les_cinq_pieces.md) |
| [`Stepanov2.lean`](Stepanov2.lean) | les mêmes, treize énoncés de plus, et la borne de Stepanov pour y² = f(x) modulo p | `Mathlib` seulement | [`../verification/stepanov_en_lean_2.md`](../verification/stepanov_en_lean_2.md) |
| [`Stepanov3.lean`](Stepanov3.lean) | les mêmes, dix-huit énoncés de plus, et la même borne sur tout corps fini de caractéristique impaire | `Mathlib` seulement | [`../verification/stepanov_en_lean_3.md`](../verification/stepanov_en_lean_3.md) |
| [`Stepanov4.lean`](Stepanov4.lean) | les mêmes, et quatre énoncés de plus : la borne dite avec le caractère quadratique, et un lemme sur des sommes de puissances | `Mathlib` seulement | [`../verification/poids_et_caracteres.md`](../verification/poids_et_caracteres.md) |
| [`SommePremiers.lean`](SommePremiers.lean) | dix énoncés sur des sommes de logarithmes de nombres premiers : la borne de Tchebychev, découpée en blocs | `Mathlib` seulement | [`../verification/la_somme_du_troisieme_cas.md`](../verification/la_somme_du_troisieme_cas.md) |
| [`Minoration.lean`](Minoration.lean) | six énoncés sur des factorielles et des valuations : la formule de Stirling par en bas, et le logarithme d'un entier, somme de ses valuations | `Mathlib` seulement | [`../verification/fermer_la_comparaison.md`](../verification/fermer_la_comparaison.md) |

Chaque fichier `Stepanov` contient le précédent : les trois premiers sont gardés pour mémoire. Pour tout lire d'un coup, c'est `Stepanov4.lean` qu'il faut prendre.

## Ce qu'ils démontrent, et ce qu'ils ne démontrent pas

- **`Riemann.lean` ne démontre rien de neuf.** Ses trois phrases redisent l'un des cinq théorèmes de la preuve de novembre, en écartant le point 1 et les zéros triviaux. Elles valent ce que vaut cette preuve, et n'y ajoutent rien.
- **`Stepanov3.lean` et `Stepanov4.lean` démontrent une borne en √q sur tout corps fini de caractéristique impaire.** Soit L un tel corps, à q éléments, f un polynôme de degré impair d à coefficients dans L, et N le nombre de couples (x, y) avec y² = f(x). Alors |N − q| ≤ 5·d·√q : c'est le théorème `Dossier.exposant_un_demi`. Il vient d'une borne plus précise, `Dossier.borne_de_stepanov_corps`, où l'on choisit une multiplicité ℓ : |N − q| ≤ 2d + (d + 1)·q/ℓ + d·ℓ·q/(q − d − ℓ).
- **Sur le corps à p éléments**, la même borne est démontrée deux fois : par `Dossier.borne_de_stepanov`, avec les dérivées ordinaires, et comme cas particulier de la précédente (`Dossier.redonne_le_cas_premier`).
- **C'est un théorème connu** : Stepanov en 1969 pour le corps à p éléments, étendu dans les années suivantes par Stepanov lui-même, Schmidt et Bombieri. Sa constante est trop grande : 5·d, quand la vraie borne, celle de Weil, a d − 1.
- **Il borne un nombre de points.** L'hypothèse de Riemann de ces courbes est un énoncé sur les zéros de leur fonction zêta. On sait qu'une borne en √q sur tous les corps finis l'entraîne ; ce passage n'est écrit dans aucun de ces fichiers.
- **`Stepanov4.lean` la redit avec le caractère quadratique χ de Mathlib** : N = q + Σ χ(f(x)), et |Σ χ(f(x))| ≤ 5·d·√q (`Dossier.somme_de_caracteres`). C'est la forme des livres, avec une constante plus grande. Il contient aussi un lemme d'analyse isolé, `Dossier.sommes_de_puissances` : il servirait à passer de la borne aux zéros, si la fonction zêta de la courbe était écrite. Elle ne l'est pas.
- **`SommePremiers.lean` démontre dix énoncés d'arithmétique élémentaire.** Le principal, `SommePremiers.somme_sur_un_intervalle` : pour un ensemble fini T de nombres premiers compris entre A et C, avec C ≤ 2^k·A, la somme des (2·⌊2b/ℓ⌋ + 3)·log ℓ vaut au plus 8·log 4·k·b + 3·log 4·C. Il s'appuie sur la borne de Tchebychev de Mathlib, découpée en blocs ]a, 2a]. Ce sont des faits classiques, sans rien de neuf. Ils servent, hors de ce dépôt, à borner une somme de la preuve de novembre : le rapport le raconte.
- **`Minoration.lean` démontre six énoncés d'arithmétique élémentaire.** Les deux principaux : `Minoration.stirling_bas`, n·log n − n ≤ log n! pour tout entier n ; et `Minoration.log_par_valuations`, le logarithme d'un entier est la somme de ses valuations, chacune multipliée par le logarithme de son nombre premier. Ce sont des faits classiques, sans rien de neuf. Ils servent, hors de ce dépôt, à minorer une somme de la preuve de novembre et à en majorer une autre : le rapport le raconte.
- **Aucun ne parle de ζ.**
- **Nous ne savons pas si d'autres l'avaient déjà écrit en Lean.**

## Comment ils ont été vérifiés

Dans le dossier vérifié de la preuve de novembre, sans rien y reconstruire :

| | |
|---|---|
| Dépôt | `lsernau/grh-lean`, dossier `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Mathlib | commit `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Commande | `lake env lean` suivi du nom du fichier, volume monté en lecture seule, réseau coupé |
| Réponse de Lean | aucune erreur ; pour chaque énoncé, les trois axiomes ordinaires : `propext`, `Classical.choice`, `Quot.sound` |
| Version de Lean | 4.35.0 |
| Durée | 6 secondes pour chacun des deux premiers fichiers, 12 pour le troisième, 14 pour chacun des deux derniers |

- `Riemann.lean` a été accepté au premier essai.
- `Stepanov.lean` l'a été au second : à ce commit de Mathlib, `ZMod.euler_criterion` prend p en argument explicite. Aucun énoncé n'a été changé.
- `Stepanov2.lean` : 830 lignes. Ses treize énoncés avaient été écrits par le dossier, sans Lean, et essayés par le calcul ; Lean les a acceptés comme phrases du premier coup, et aucun n'a été retouché. Les preuves ont été écrites par Claude Code en une douzaine de minutes.
- `Stepanov3.lean` : 1 680 lignes. De même : dix-huit énoncés écrits sans Lean et essayés par le calcul sur des corps de 3 à 125 éléments, acceptés comme phrases du premier coup, aucun retouché ; des preuves écrites par Claude Code en treize minutes, avec deux corrections, toutes deux sur des noms ou des arguments de Mathlib.
- `Stepanov4.lean` : 1 849 lignes. Ses quatre énoncés ont été acceptés comme phrases du premier coup, aucun retouché ; les preuves, écrites par Claude Code en quatre minutes, sont passées à la première lecture.
- `SommePremiers.lean` : 228 lignes. Ses dix énoncés ont été écrits par le dossier, sans Lean, et essayés par le calcul ; aucun n'a été retouché. Les preuves, écrites par Claude Code en un quart d'heure, ont été acceptées à la première lecture. Une ligne de l'une d'elles a été récrite ensuite, pour qu'elle passe aussi dans un second fichier, qui charge la preuve de novembre. Lean a lu le fichier en 8 secondes, sans avertissement. L'un des dix énoncés ne dépend que de deux des trois axiomes.
- `Minoration.lean` : 127 lignes. Ses six énoncés ont été écrits par le dossier, sans Lean, et essayés par le calcul ; aucun n'a été retouché. Cinq preuves ont été acceptées à la première lecture ; la sixième à la seconde, pour un argument que ce Mathlib veut explicite. Lean a lu le fichier en 5 secondes, sans avertissement. Il ne contient aucun `simp`.
- Pour les fichiers `Stepanov`, Lean signale des avertissements : des noms de Mathlib dépréciés. Aucun fichier ne contient `sorry`, `axiom` ni `native_decide`.

Les empreintes sha256 des fichiers publiés ici :

| Fichier | Empreinte | Relevée aussi sur la machine |
|---|---|---|
| `Stepanov2.lean` | `55ae8794dd4a33dcd80c04595c1ed1f39203800ce89c9ee351c1a900a17db1ff` | oui, la même |
| `Stepanov3.lean` | `d837256d8fb11ef71c92a3e9a439faea8157bfc92fa1517a58112c95147072ff` | oui, la même |
| `Stepanov4.lean` | `d5355b8eafe4c901b58db682a82e2c1f56b18d6f4e1f828511089bc02fcc418d` | oui, la même |
| `SommePremiers.lean` | `ce11772d0227b34015b0d00b76fd73161d304ee42962206e52053d08d73eb15b` | oui, la même |
| `Minoration.lean` | `a426265d5ebe50ac64c8a103403d8693c9d02cf0a7deea2f6b16b0e060f8c84b` | oui, la même |

## Pour les relire ailleurs : le fichier de projet

Deux fichiers fixent ce qu'il faut : [`lean-toolchain`](lean-toolchain) donne la version de Lean, et [`lakefile.toml`](lakefile.toml) le commit de Mathlib. Ce sont ceux du dossier vérifié, relevés dans le rapport [`../verification/poids_et_caracteres.md`](../verification/poids_et_caracteres.md).

Avec Lean installé (par `elan`) et une connexion, depuis ce dossier :

| Commande | Ce qu'elle fait |
|---|---|
| `lake exe cache get` | télécharge Mathlib à ce commit, déjà compilé : plusieurs gigaoctets |
| `bash relire.sh` | fait relire par Lean chaque fichier `Stepanov`, `SommePremiers.lean` et `Minoration.lean`, comme sur notre machine, et contrôle ses réponses : aucune erreur, aucune preuve laissée en blanc, et 59 réponses sur les axiomes, dont aucune ne nomme d'autre axiome que `propext`, `Classical.choice`, `Quot.sound` |
| `lake build` | construit le projet tel que `lakefile.toml` le déclare |

`Riemann.lean` n'y figure pas : il importe la preuve de novembre, qui n'est pas dans ce dépôt.

Ces commandes créent ici un dossier `.lake` et un fichier `lake-manifest.json`, volumineux pour le premier : le fichier `.gitignore` de ce dossier les écarte du dépôt.

## Le contrôle automatique, sur une machine de GitHub

Depuis le 23 décembre 2026, le dépôt contient un contrôle automatique : [`../../.github/workflows/lean.yml`](../../.github/workflows/lean.yml). À chaque changement de ce dossier, une machine de GitHub installe Lean, télécharge Mathlib, lance `relire.sh`, puis `lake build`. On peut aussi le lancer à la main, depuis l'onglet Actions du dépôt.

**Le premier lancement a réussi.** Le 23 décembre 2026, à 17 h 41, pour le commit `87a8659` qui ajoutait ce contrôle : succès, en 3 minutes et 2 secondes (lancement n° 1, d'après la page Actions du dépôt). Le script `relire.sh` ne réussit que si Lean accepte les quatre fichiers sans erreur, sans preuve laissée en blanc, et répond 43 fois sur les axiomes, chaque fois par les trois ordinaires. Le journal de ce lancement est public, sous l'onglet Actions ; il n'a pas été relu depuis l'endroit où cette notice est écrite.

Ce que ce succès établit : une machine qui n'est pas la nôtre, partie de rien, a installé le même Lean, pris le même Mathlib, et accepté les mêmes preuves. Le fichier de projet et les commandes ci-dessus marchent donc.

**Depuis le 26 décembre 2026**, le contrôle relit cinq fichiers au lieu de quatre, et attend 53 réponses au lieu de 43. Le script a changé pour cela : il admet une réponse qui ne nomme que deux des trois axiomes. Il a été essayé ici avec un faux Lean, pas avec le vrai. Son premier vrai essai est le lancement qui suit la publication de cette version ; son résultat se lit sur l'image plus bas. Le nom du travail, dans le fichier du contrôle, dit encore « quatre fichiers » : nous n'avons pas touché à ce fichier.

**Depuis le 26 décembre au soir**, il en relit six, et attend 59 réponses : `Minoration.lean` s'y ajoute. Le script n'a changé que pour cela ; il a été essayé de la même façon, avec un faux Lean. Nous ne savons pas, d'ici, ce qu'a donné le lancement précédent : l'image plus bas le dit.

**Lu le 27 décembre 2026 sur la page Actions du dépôt :** les trois lancements du 26 décembre ont réussi. Le n° 3, avec cinq fichiers et 53 réponses attendues, en 3 minutes 50 secondes ; le n° 4 en 2 minutes 52 secondes ; le n° 5, avec six fichiers et 59 réponses attendues, en 3 minutes 54 secondes. Le script modifié marche donc avec le vrai Lean.

Le même jour, le lancement n° 6 a réussi aussi, en 4 minutes 2 secondes.

Ce qu'il n'établit pas :

- **Ce n'est pas un second regard.** C'est le même programme, Lean, dans la même version. Une erreur de Lean lui-même passerait deux fois. Un second contrôle, à l'essai, veut y répondre : voir « Un second noyau » plus bas.
- **Mathlib n'y est pas recompilé.** Il est téléchargé déjà compilé, depuis le serveur de Mathlib. Ce sont nos fichiers qui sont relus en entier.
- **Les énoncés ne sont pas relus.** Lean dit que les preuves établissent les énoncés, pas que les énoncés disent ce qu'on croit. Aucun mathématicien ne les a relus.
- **Rien sur ζ.** Ce sont des preuves sur des courbes, sur des sommes de nombres premiers et sur des factorielles.

Son dernier résultat, en direct :

[![Relecture des fichiers Lean](https://github.com/GEREMIAA/Riemann_Other_Ways/actions/workflows/lean.yml/badge.svg)](https://github.com/GEREMIAA/Riemann_Other_Ways/actions/workflows/lean.yml)

- **Si l'image dit « passing »**, une machine qui n'est pas la nôtre a relu les fichiers avec le même Lean et le même Mathlib, et obtenu les mêmes réponses. C'est une seconde vérification des preuves. Ce n'est pas une relecture des énoncés par un mathématicien, et cela ne dit rien de ζ.
- **Si elle dit « failing », ou rien**, ce contrôle ne dit rien : ni le fichier de projet ni ce contrôle n'avaient été essayés avant d'être publiés, et un échec peut venir d'eux plutôt que des preuves. Le détail est dans le journal de l'exécution.

Ce contrôle n'a que le droit de lire le dépôt. Il n'emploie aucun secret, et ne se lance pas sur les propositions de modification venues d'autres comptes.

## Un second noyau : un essai

Depuis le 26 décembre 2026, un second contrôle automatique est en place : [`../../.github/workflows/noyaux.yml`](../../.github/workflows/noyaux.yml). Il lance la commande `lake check`, d'abord seule, puis avec l'option `--paranoid`. Le premier contrôle fait relire les preuves par Lean ; celui-ci veut les faire relire par d'autres programmes que Lean.

- **Ce que dit la documentation de Lean.** `lake check` construit le projet dans un bac à sable, l'exporte, et rejoue le résultat dans un noyau, en refusant tout axiome qui n'est pas l'un des trois ordinaires. Avec `--paranoid`, il emploie en plus les vérificateurs livrés avec Lean. Pour Lean 4.35.0, la documentation de l'action officielle de Lean (version 1.8.0) en nomme cinq : `leanchecker-paranoid`, `con-leche`, `con-ron`, `lean4lean` et `nanoda`. Les deux derniers sont des noyaux écrits indépendamment de celui de Lean, l'un en Lean, l'autre en Rust.
- **Ce que nous ne savons pas.** Ce contrôle n'a jamais été essayé : il n'y a pas de Lean ici. Nous ne savons pas s'il démarre sur une machine de GitHub, combien de temps il prend, ni jusqu'où il remonte dans Mathlib. Son journal le dira.
- **Ce que ses deux premiers lancements ont donné** (lu le 27 décembre 2026 sur la page Actions). Le bac à sable démarre sur une machine de GitHub, et `lake check` a réussi sur les trois fichiers. `lake check --paranoid` tournait encore au bout de trois heures, la limite que nous lui avions donnée : le lancement a été arrêté. Aucun autre noyau n'a donc rendu de verdict. Ce n'est pas un refus. Le premier lancement, lui, avait été annulé par le suivant au bout d'une heure. Les journaux détaillés demandent une connexion à GitHub : nous ne les avons pas lus.
- **Ce qui a changé le 27 décembre.** À chaque changement du dossier, le contrôle ne lance plus que `lake check`. La commande longue, `--paranoid`, ne part que si on lance le contrôle à la main, depuis l'onglet Actions, avec cinq heures vingt devant elle. Chaque étape écrit un résumé sur la page du lancement, lisible sans connexion : l'aide de la commande, les vérificateurs présents, les dernières lignes de chaque sortie.
- **Le troisième lancement** (27 décembre, après ce réglage) a réussi, en 58 minutes 55 secondes : `lake check` seule, sur les trois fichiers. La commande des autres noyaux n'a pas été relancée. **Une correction :** les résumés des étapes ne se lisent pas sans connexion, contrairement à ce que dit la ligne précédente. La page ne les montre qu'à qui est connecté à GitHub.
- **Depuis le 27 décembre au soir**, la commande longue part aussi quand le message du commit poussé sur `main` contient les mots `[autres noyaux]`, crochets compris : il n'y a plus besoin du bouton de l'onglet Actions. Et chaque étape laisse une annotation sur la page du lancement, que tout le monde peut lire sans connexion : l'aide de la commande et les vérificateurs présents, la durée de `lake check`, et la fin de la sortie de `--paranoid`, qu'elle ait fini ou non. Ce réglage n'a pas été essayé sur GitHub ; les étapes qui écrivent ces annotations ont été essayées ici, avec de faux fichiers.
- **Les lancements n° 4 et n° 5** (lus le 27 décembre au soir). Le n° 4 a réussi en 46 minutes 13 secondes : `lake check` seule. Le n° 5 est le premier lancé par un message de commit : `lake check` y a réussi, et la commande des autres noyaux tournait, une heure et dix minutes après le départ. Le déclenchement par le message marche donc. Une faute de réglage : la commande longue avait 320 minutes, mais le travail entier n'en a que 350, `lake check` comprise. Si elle ne finit pas, ce lancement-là peut être arrêté sans laisser d'annotation. La limite est ramenée à 280 minutes pour les suivants.
- **Le premier verdict d'un autre noyau** (lancement n° 5, fin du journal recopiée le 28 décembre : [`../verification/journal_second_noyau.txt`](../verification/journal_second_noyau.txt)). La commande longue a d'abord relancé le noyau de Lean en mode strict, qui accepte. Puis `lean4lean` a relu 712 513 déclarations, celles des trois fichiers et tout ce dont ils dépendent dans Mathlib, et il accepte. C'est un autre programme que le noyau de Lean : une transcription de ce noyau en Lean, par Mario Carneiro, dont des parties importantes sont vérifiées formellement. Le vérificateur suivant, `nanoda`, écrit en Rust, a été tué en route, au bout de deux heures de commande ; les deux derniers, `con-leche` et `con-ron`, n'ont pas commencé. Le lancement est donc marqué en échec, sans qu'aucune preuve ait été refusée.
- **Ce qui a changé le 28 décembre.** Avant la commande longue, la machine reçoit 24 Go de mémoire d'échange : nous supposons, sans l'avoir vérifié, que `nanoda` a manqué de mémoire. Et chaque vérificateur laisse une annotation quand il commence et quand il accepte. Ce réglage n'a pas été essayé sur GitHub ; l'étape a été essayée ici avec un faux Lean qui rejoue le journal.
- **Le second essai** (lancement n° 7, 28 décembre, lu sur sa page). `lake check` a réussi en 42 minutes. La machine avait 4 processeurs et 15 Go de mémoire ; l'échange a bien été ajouté, 26 Go en tout. La commande longue est partie à 9 h 31, temps universel. `lean4lean` a de nouveau accepté les 712 513 déclarations, à 10 h 54. `nanoda` a commencé aussitôt ; cinquante minutes plus tard, GitHub a perdu le contact avec la machine, ce qui arrive quand un programme l'étouffe. Le lancement est marqué en échec ; aucune preuve n'a été refusée. Ces machines n'ont pas la mémoire qu'il faut à `nanoda` pour un export de cette taille. Les annotations de ce lancement ont été perdues avec la machine ; le journal, lui, a été gardé.
- **La piste pour la suite.** Le 19 décembre, sur notre machine, `nanoda` avait fini avec 10 Go pour la preuve de novembre : l'outil d'alors, `lake comparator`, n'exporte que ce dont des théorèmes nommés dépendent. Il lui faut un fichier qui redonne les énoncés sans leurs preuves. Le contrôle écrit maintenant l'aide de cet outil dans son résumé, pour préparer ce fichier.
- **Le défi** (28 décembre au soir, pas encore essayé). Trois fichiers de plus : [`Defi.lean`](Defi.lean) redonne les seize énoncés d'arithmétique de `SommePremiers.lean` et de `Minoration.lean`, mot pour mot, avec `sorry` à la place des preuves, et n'importe que Mathlib ; [`Reponse.lean`](Reponse.lean) les redonne démontrés, chacun par le théorème du même nom ; [`comparator.json`](comparator.json) dit à l'outil lesquels comparer. Ils sont écrits par [`fabrique_defi.py`](fabrique_defi.py), sans Lean. Un second travail du contrôle, « Le défi, relu par tous les vérificateurs », lance `lake comparator --paranoid` : la commande du 19 décembre. Elle doit comparer les énoncés, contrôler les axiomes, n'exporter que ce dont les seize énoncés dépendent, et le faire relire par les cinq vérificateurs. `Defi.lean` laisse ses preuves en blanc, exprès : c'est sa fonction, et il n'est pas dans les fichiers que les autres contrôles relisent. Les énoncés sur les courbes n'y sont pas : ils s'appuient sur des définitions du dossier, qu'il faudrait redonner dans le défi.
- **Le défi est relevé** (lancement n° 9, 28 décembre, lu sur sa page ; fin du journal dans [`../verification/journal_defi.txt`](../verification/journal_defi.txt)). Lean a accepté `Defi.lean` et `Reponse.lean` tels qu'ils étaient écrits. L'outil a comparé les seize énoncés, contrôlé les axiomes, et exporté ce dont ils dépendent : 27 166 déclarations, au lieu de 712 513. Les cinq vérificateurs acceptent : `nanoda`, deux fois ; le noyau de Lean en mode strict ; `lean4lean`, 27 163 déclarations ; `con-leche` et `con-ron`, 27 166 chacun ; puis le noyau de Lean par défaut. La dernière ligne est « Your solution is okay! ». Le travail a pris 4 minutes 34 secondes. Il tourne à chaque changement des fichiers Lean.
- **Un second défi, pour les courbes** (28 décembre, dans la soirée, pas encore essayé). Trois fichiers de plus : [`DefiCourbes.lean`](DefiCourbes.lean) redonne, mot pour mot et sans leurs preuves, les dix-sept énoncés de `Stepanov4.lean` qui se disent avec Mathlib seul ; [`ReponseCourbes.lean`](ReponseCourbes.lean) les redonne démontrés, chacun par le théorème du même nom ; [`comparator_courbes.json`](comparator_courbes.json) dit à l'outil lesquels comparer. On y trouve la borne de Stepanov, l'exposant ½ sur tout corps fini de caractéristique impaire, et la borne des sommes du caractère quadratique. [`fabrique_defi.py`](fabrique_defi.py) écrit maintenant les six fichiers des deux défis ; ceux du premier n'ont pas changé d'un caractère. Les dix-neuf autres énoncés nommés du fichier parlent de polynômes auxiliaires définis par le dossier : ils ne sont pas dans le défi, mais dix-huit d'entre eux servent dans les preuves des dix-sept, d'après le texte ([`../calculs/second_defi.txt`](../calculs/second_defi.txt)). Le travail « Le défi, relu par tous les vérificateurs » lance ce second défi après le premier, même si le premier échouait : `lake comparator --config=comparator_courbes.json --paranoid`, avec 12 Go de mémoire d'échange et quatre heures devant lui. Nous ne savons pas si Lean accepte ces deux fichiers, ni combien l'outil exportera, ni si `nanoda` y tiendra. Deux nouveautés par rapport au premier défi : neuf énoncés valent pour tout univers de types, et quinze demandent une structure, un corps ou un nombre premier.
- **Le second défi est relevé** (lancement n° 11, 28 décembre au soir, lu sur sa page ; fin du journal dans [`../verification/journal_defi_courbes.txt`](../verification/journal_defi_courbes.txt)). Lean a accepté `DefiCourbes.lean` et `ReponseCourbes.lean` tels qu'ils étaient écrits, et l'option s'écrit bien `--config=comparator_courbes.json`. L'outil a comparé les dix-sept énoncés, contrôlé les axiomes, et exporté ce dont ils dépendent : 32 969 déclarations. Les cinq vérificateurs acceptent : `nanoda`, deux fois ; le noyau de Lean en mode strict ; `lean4lean`, 32 966 déclarations ; `con-leche` et `con-ron`, 32 969 chacun ; puis le noyau de Lean par défaut. La dernière ligne est « Your solution is okay! ». Ce second défi a pris deux minutes ; le travail entier, avec le premier défi accepté de nouveau, 6 minutes 17 secondes. Il tourne à chaque changement des fichiers Lean.
- **Trois fichiers seulement** (deux jusqu'au 26 décembre au soir). Il fait relire `Stepanov4.lean`, `SommePremiers.lean` et `Minoration.lean`. `Stepanov4.lean` contient les trois autres fichiers `Stepanov` : les relire ensemble définirait quatre fois les mêmes noms.
- **Ce qu'il change sur la machine de GitHub.** Il y installe le bac à sable `bubblewrap`, et y lève une restriction qui l'empêche de démarrer, comme la documentation l'indique. Cette machine est jetable : elle est détruite à la fin. Comme le premier contrôle, il n'a que le droit de lire le dépôt, n'emploie aucun secret, et ne se lance pas sur les propositions de modification venues d'autres comptes.

Son dernier résultat, en direct :

[![Second noyau](https://github.com/GEREMIAA/Riemann_Other_Ways/actions/workflows/noyaux.yml/badge.svg)](https://github.com/GEREMIAA/Riemann_Other_Ways/actions/workflows/noyaux.yml)

- **Si l'image dit « passing »**, il faut regarder de quel lancement il s'agit. Après un simple changement du dossier, seule `lake check` a tourné : c'est encore le noyau de Lean, par un autre chemin. Après un lancement à la main qui réussit, d'autres programmes que Lean ont accepté les preuves de ces fichiers. Ce serait un second regard sur les preuves ; pas sur les énoncés, et rien sur ζ. Avant d'en dire plus, il faudra lire son journal : quels vérificateurs ont tourné, et sur quoi.
- **Si elle dit « failing », ou rien**, ce contrôle ne dit rien : un échec peut venir de son réglage plutôt que des preuves.

## Ce que ce dépôt ne fait pas

Il ne revérifie pas ces fichiers : il n'y a pas de Lean ici. Six programmes contrôlent seulement qu'ils sont, au caractère près, les textes recopiés dans les rapports : [`../calculs/cinq_pieces.py`](../calculs/cinq_pieces.py) pour les deux premiers, [`../calculs/stepanov_demontre.py`](../calculs/stepanov_demontre.py) pour le troisième, [`../calculs/stepanov_corps_demontre.py`](../calculs/stepanov_corps_demontre.py) pour le quatrième, [`../calculs/poids_et_caracteres.py`](../calculs/poids_et_caracteres.py) pour le cinquième, [`../calculs/troisieme_cas_demontre.py`](../calculs/troisieme_cas_demontre.py) pour le sixième, [`../calculs/comparaison_fermee.py`](../calculs/comparaison_fermee.py) pour le septième. Les cinq derniers contrôlent aussi que les énoncés sont ceux des marches à suivre, que le fichier ne contient aucun raccourci, et quelle preuve cite quelle autre.

Hors de notre machine, seul le contrôle automatique décrit plus haut relance Lean sur ces fichiers.
