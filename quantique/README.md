# Quatre expériences sur une vraie puce quantique

> **À lire d'abord.** Rien ici ne touche à l'hypothèse de Riemann, ni à l'infinité des nombres premiers jumeaux. Ce sont quatre **démonstrations** (l'intrication, la recherche d'une période, l'amplification, la transformée de Fourier) : aucune ne bat un ordinateur classique, et aucun calcul quantique actuel ne calcule un zéro de ζ mieux qu'un ordinateur portable.

Les 28 et 29 novembre 2026, quatre programmes ont tourné sur un vrai processeur quantique : `ibm_fez`, un IBM Heron r2 de 156 qubits, avec le plan gratuit IBM Quantum Open. Ce dossier contient les programmes, les résultats bruts et les numéros des travaux IBM, pour que chacun puisse vérifier. Chaque résultat est comparé à ce que donnerait le hasard, et à ce que donnerait une puce parfaite.

| Expérience | Ce qu'on mesure | Vraie puce | Puce parfaite | Hasard ou limite classique |
|---|---|---|---|---|
| Test de Bell | le score S de deux qubits intriqués | **2,719 ± 0,016** | 2,828 | au plus 2 |
| Shor, 15 = 3 × 5 | la part des tirs qui donnent un facteur | **71,2 %** | 75 % | 37,5 % |
| Grover, les jumeaux | la part des tirs qui tombent sur un jumeau, après un tour | **50,8 %** | 88,1 % | 15,6 % |
| Fourier, les jumeaux | la part des tirs sur les quatre fréquences des jumeaux | **15,0 %** | 22,1 % | 12,5 % |

## 1. Le test de Bell : l'intrication est réelle

Deux qubits voisins de la puce (les numéros 143 et 144) sont intriqués, puis mesurés chacun selon deux réglages : quatre combinaisons en tout. Pour chacune, on calcule une corrélation, entre −1 et 1 ; le score S est la somme des quatre (la dernière changée de signe). John Bell a montré en 1964, et Clauser, Horne, Shimony et Holt sous cette forme en 1969, que dans un monde « classique », où chaque qubit porterait sa réponse fixée d'avance sans que la mesure de l'un influence l'autre, S ne peut pas dépasser 2. La mécanique quantique permet d'aller jusqu'à 2√2 ≈ 2,828.

![Le test de Bell sur la puce ibm_fez : le score S, et les quatre corrélations](bell_chsh.png)

| | S |
|---|---|
| Limite classique | 2 |
| **Vraie puce, mesure brute** | **2,719 ± 0,016** |
| Vraie puce, corrigée des erreurs de lecture | 2,753 |
| Bruit imité (simulateur), mesure brute | 2,785 |
| Maximum quantique (Tsirelson) | 2,828 |

La mesure brute est à 44 écarts-types au-dessus de 2 (8 000 tirs par réglage ; l'incertitude est statistique). Les quatre corrélations valent 0,696, 0,696, 0,674 et 0,654 ; l'idéal est 0,707 pour chacune, et il faudrait qu'elles tombent à 0,5 en moyenne pour que S revienne à 2.

La correction de lecture est la méthode habituelle : on prépare les quatre états connus, on regarde comment la puce se trompe en les lisant (elle les lit juste 99,0 à 99,8 fois sur cent), et on corrige. Les valeurs brute et corrigée sont toujours données toutes les deux ; c'est la brute qui compte. Travail IBM : `dc5l3l6q4uuc73aafae0`.

**Limite.** Ce n'est pas un test « sans échappatoire ». Les deux qubits sont voisins sur la même puce : rien, ici, n'interdit par principe qu'ils échangent un signal pendant la mesure. Les tests qui ferment cette porte, avec des détecteurs éloignés et des réglages choisis au dernier moment, datent de 2015 ; les expériences pionnières d'Aspect, de Clauser et de Zeilinger leur ont valu le prix Nobel de physique 2022. Ce que l'expérience montre, c'est que la puce fabrique bien de l'intrication, et de bonne qualité.

## 2. Shor : 15 = 3 × 5, avec un contrôle

L'algorithme de Shor (1994) ramène la factorisation à la recherche d'une **période**. On choisit un nombre a, et on regarde la suite des puissances de a modulo 15. Pour a = 7 : 1, 7, 4, 13, 1, 7, 4, 13… La période est r = 4. Alors 7² − 1 = 48 et 7² + 1 = 50 ont chacun un facteur commun avec 15 : 3 et 5. La puce cherche la période avec 3 qubits « compteurs » et 4 qubits « de travail » ; une transformée de Fourier quantique la fait apparaître dans la mesure des compteurs.

![Shor sur la puce ibm_fez : a = 7, et le contrôle a = 11](shor_15.png)

| a = 7 | Mesure 0 | 2 | 4 | 6 | les quatre autres |
|---|---|---|---|---|---|
| Puce parfaite | 25 % | 25 % | 25 % | 25 % | 0 |
| **Vraie puce** | **24,2 %** | **23,0 %** | **25,4 %** | **22,8 %** | 0,9 à 1,3 % chacune |

Les mesures 2, 4 et 6 donnent un facteur de 15 ; la mesure 0 ne donne rien. Sur la vraie puce, 71,2 % des tirs donnent un facteur (puce parfaite : 75 %). Une mesure tirée au hasard y arrive 37,5 % du temps : factoriser 15 est si facile qu'il faut toujours comparer au hasard.

**Le piège.** Le résultat idéal pour a = 7, quatre valeurs paires à égalité, ressemble à deux tirages à pile ou face. Une puce qui ne calculerait rien, mais brouillerait deux de ses trois qubits compteurs en laissant le troisième à zéro, donnerait exactement la même chose. C'est l'esprit de la critique de Smolin, Smith et Vargo (2013) : dans ces versions simplifiées, la difficulté ne dépend pas de la taille du nombre à factoriser mais de la longueur de la période, et « factoriser » peut se réduire à tirer à pile ou face.

**Le contrôle.** On change donc a. Avec a = 11, la suite est 1, 11, 1, 11… : la période vaut 2, et l'idéal devient « seulement 0 et 4 ». Une puce qui se contenterait de brouiller deux compteurs donnerait encore quatre valeurs à égalité. Or elle suit le calcul :

| a = 11 | Mesure 0 | 4 | 2 | 6 | les quatre autres |
|---|---|---|---|---|---|
| Puce parfaite | 50 % | 50 % | 0 | 0 | 0 |
| **Vraie puce** | **48,5 %** | **46,8 %** | 1,3 % | 1,6 % | 0,3 à 0,7 % chacune |

Les mesures 2 et 6, qui pesaient un quart chacune avec a = 7, retombent à environ 1,5 %. Ici seule la mesure 4 donne un facteur : 46,8 % des tirs (puce parfaite : 50 % ; hasard : 12,5 %). Travaux IBM : `dc5ssv5s2omc738h84lg` (a = 7) et `dc5su9inj2vs73dm0d10` (a = 11).

**Limite.** La multiplication modulo 15 est câblée à la main, pour ce nombre-là (c'est la version du manuel Qiskit), comme dans les démonstrations publiées : le circuit profite de ce qu'on sait déjà de 15. Ce n'est pas un Shor général. Le circuit compte environ 256 portes à deux qubits pour a = 7 et 65 pour a = 11.

## 3. Grover, chasseur de jumeaux premiers

C'est l'expérience qui rejoint le reste du dépôt. Parmi les nombres de 0 à 31 (5 qubits), on cherche les p tels que p et p + 2 sont tous deux premiers : 3, 5, 11, 17 et 29. Il y en a 5 sur 32 : un tirage au hasard tombe dessus 15,6 % du temps. L'algorithme de Grover (1996) fait grossir, par interférence, la probabilité des bonnes réponses.

![Grover sur la puce ibm_fez : la balançoire, et les 32 résultats après un tour](grover_jumeaux.png)

| Tours de Grover | Portes à deux qubits | Puce parfaite | Bruit imité | **Vraie puce** | Hasard |
|---|---|---|---|---|---|
| 0 | 0 | 15,6 % | 15,2 % | **15,8 %** | 15,6 % |
| 1 | 104 | 88,1 % | 62,5 % | **50,8 %** | 15,6 % |
| 2 | 196 | 80,2 % | 47,0 % | **36,0 %** | 15,6 % |
| 3 | 306 | 8,6 % | 18,3 % | **22,0 %** | 15,6 % |

- Après un tour, les cinq résultats les plus fréquents sur la vraie puce sont **exactement** les cinq jumeaux : 3 (11,6 %), 5 (10,8 %), 29 (9,7 %), 11 (9,4 %) et 17 (9,4 %). Le sixième, le nombre 1, n'a que 3,8 %. Ensemble, les jumeaux font 50,8 % des 4 000 tirs : 3,3 fois le hasard, à 61 écarts-types.
- La probabilité monte, puis redescend : c'est la signature de Grover, une balançoire qu'on pousse trop loin. Le bruit la tasse vers le hasard, et de plus en plus à mesure que le circuit s'allonge.
- Un détail que ce tassement n'explique pas : au troisième tour, la puce parfaite descend **sous** le hasard (8,6 %), alors que la vraie puce reste **au-dessus** (22,0 ± 0,7 %), comme le bruit imité (18,3 %). Un simple mélange de l'idéal et du hasard resterait entre les deux. Le bruit ne fait donc pas qu'effacer : tout se passe comme si la balançoire prenait aussi du retard.
- Travail IBM : `dc5t1rls2omc738h89h0`.

**Limite.** L'« oracle », la partie du circuit qui reconnaît un jumeau, est construit à partir de la liste, calculée à l'avance par un programme ordinaire, comme dans les démonstrations habituelles de Grover. La puce **ne découvre rien sur les nombres premiers**. Elle montre l'amplification quantique sur un problème du dépôt.

## 4. La transformée de Fourier des jumeaux : la puce entend leurs habitudes

C'était la première des « idées pour la suite » ; elle a tourné le 29 novembre. Tout le dossier d'exploration tourne autour d'une idée : la musique des jumeaux se range par *conducteurs*, les petits nombres 2, 3, 5… modulo lesquels les jumeaux ont des habitudes (tous sont impairs ; à partir de 5, tous valent 5 modulo 6). Une transformée de Fourier quantique lit exactement cela. Après un tour de Grover, le registre contient surtout les cinq jumeaux ; si on lui applique alors la transformée avant de mesurer, on ne lit plus un nombre mais une **fréquence** k, de 0 à 31. Les écarts entre jumeaux étant presque tous des multiples de 6, la mesure doit se concentrer sur k = 16 (« tous impairs ») et sur k = 5, 11, 21 et 27, les fréquences les plus proches de 1/6, 1/3, 2/3 et 5/6.

![La transformée de Fourier quantique sur la puce ibm_fez : les fréquences mesurées pour les jumeaux, pour un contrôle qui a une autre habitude, et pour un contrôle sans habitude](fourier_jumeaux.png)

[`fourier_jumeaux.py`](fourier_jumeaux.py) enchaîne quatre circuits dans le même travail : les jumeaux ; un contrôle qui a une **autre habitude** (1, 5, 9, 13, 17 : tous 1 modulo 4), dont les pics doivent se déplacer en k = 8 et 24 ; un contrôle **sans habitude** (1, 5, 7, 21, 31), où il ne doit rien rester ; et le tour de Grover seul. C'est le principe du contrôle a = 11 de Shor : si les pics suivent l'arithmétique quand on la change, ce n'est pas le bruit qui les fait.

| Circuit | k = 5, 11, 21, 27 ensemble : puce parfaite | bruit imité | **vraie puce** | k = 8 et 24 ensemble : puce parfaite | bruit imité | **vraie puce** |
|---|---|---|---|---|---|---|
| Les jumeaux | 22,1 % | 16,1 % | **15,0 ± 0,6 %** | 0,8 % | 4,5 % | 5,0 % |
| Autre habitude (1 modulo 4) | 0,3 % | 2,9 % | 4,7 % | 19,5 % | 16,0 % | **15,8 ± 0,6 %** |
| Sans habitude | 6,4 % | 6,8 % | 8,0 % | 0,8 % | 4,0 % | 5,5 % |
| Au hasard | 12,5 % | 12,5 % | 12,5 % | 6,2 % | 6,2 % | 6,2 % |

- **Les pics suivent l'arithmétique.** Sur les quatre fréquences des jumeaux, la puce donne 15,0 % avec les jumeaux, 8,0 % sans habitude et 4,7 % avec l'autre habitude : 9,8 et 15,7 écarts-types de différence, dans le même travail. Sur k = 8 et 24, c'est l'inverse : 15,8 % avec l'autre habitude, 5,0 % avec les jumeaux (16 écarts-types).
- **Contre le hasard seul**, les jumeaux sortent de 4,7 écarts-types (15,0 % pour 12,5 %), le contrôle de 25 (15,8 % pour 6,2 %). Et k = 16, « tous impairs », sort dans les trois circuits : 7,6, 8,0 et 8,0 %, pour 3,1 % au hasard.
- **Le tour de Grover seul** donne 51,3 % sur les jumeaux, comme le matin même (50,8 %) : la puce était dans le même état. Chaque circuit compte 130 portes à deux qubits (104 pour Grover seul), et le tout a pris 7 secondes de temps quantique. Travail IBM : `dc60rsds2omc738hchj0`.

**Ce qui est moins net, et qu'il faut dire.**

- **Un seul des quatre pics des jumeaux tient debout tout seul.** k = 27 garde presque toute sa hauteur : 5,1 % pour 5,5 % en théorie, à 7 écarts-types du hasard. Les trois autres, 3,3, 3,2 et 3,4 %, ne dépassent pas le hasard (3,1 %) de façon significative. Ils dépassent seulement leurs voisines, les fréquences où rien n'est attendu, qui tombent à 2,2 % en moyenne (6 écarts-types). L'excès sur le hasard vient donc surtout de k = 27.
- **Une dissymétrie que la théorie ne prévoit pas.** En théorie, deux fréquences écartées de 16 ont la même hauteur dès que tous les nombres marqués sont impairs : 8 et 24, 11 et 27, 5 et 21. Sur la puce, 24 dépasse 8 (9,6 % contre 6,3 %, 5 écarts-types) et 27 dépasse 11 (4 écarts-types). Le bruit imité, lui, reste symétrique (319 et 322 tirs ; 157 et 160). C'est donc un défaut réel de la puce ce jour-là, que nous n'expliquons pas.
- **Le contrôle est plus facile que les jumeaux.** L'habitude « 1 modulo 4 » ne dépend que des deux derniers bits des nombres : deux qubits suffisent à la porter. Celle des jumeaux engage les cinq. Le contrôle garde ainsi 72 % de son signal, les pics des jumeaux 26 %. Il prouve que la puce suit le calcul ; il ne dit pas que le signal des jumeaux est aussi solide.
- **L'estimation faite avant de lancer était trop simple.** Elle supposait que le bruit efface tout de la même façon, et annonçait 16,5 % pour les jumeaux et 11,8 % pour le contrôle. La puce a donné 15,0 % et 15,8 % : moins que prévu pour les uns, plus pour l'autre.

**Le programme s'est vérifié lui-même avant de toucher la puce.** La prédiction vient d'un petit simulateur écrit en numpy, à partir de la même liste de portes que celle qui est envoyée à Qiskit. Le mode `--simu` compare d'abord le simulateur parfait de Qiskit à cette prédiction, et s'arrête s'ils ne concordent pas : ils concordent (écarts de 0,02 à 0,03, pour un seuil d'arrêt à 0,08). Vient ensuite le bruit imité, puis seulement la vraie puce.

**Limite.** La transformée de Fourier n'entend pas la position des nombres, seulement leurs écarts : un ensemble décalé donnerait les mêmes pics. Les trois listes sont données à l'oracle, et un ordinateur ordinaire fait ce calcul en un instant : c'est lui qui fournit la prédiction. La puce ne découvre rien sur les nombres premiers. Enfin, c'est un seul passage de 4 000 tirs par circuit : la dissymétrie demande à être revue un autre jour avant qu'on en dise plus.

## Ce que ça ne montre pas

- **Rien ici ne touche à l'hypothèse de Riemann.** Aucun calcul quantique actuel ne calcule de zéros de ζ mieux qu'un ordinateur portable.
- Les quatre expériences sont des démonstrations. Aucune ne bat un ordinateur classique : un téléphone factorise 15 et trouve les jumeaux jusqu'à 31 en un instant.
- Le test de Bell n'est pas « sans échappatoire », le Shor n'est pas général, l'oracle de Grover connaît la réponse, et la transformée de Fourier n'entend que des écarts : chaque limite est dite dans sa section.

## L'idée écartée : jouer la musique des zéros sur la puce

L'idée venait toute seule : faire calculer par la puce la somme de Landau et Gonek, celle de la page d'accueil, où les zéros de ζ font apparaître les nombres premiers. On peut ranger les zéros dans les phases d'un circuit et lire la somme par un « test de Hadamard ». Mais ces phases sont **diagonales** : chaque état de base reçoit la sienne, et aucune interférence entre les zéros ne joue. Le test revient alors à tirer un zéro au hasard et à faire la moyenne d'un cosinus : une moyenne classique, que la puce exécuterait plus lentement et avec du bruit. Le présenter comme un calcul quantique aurait été trompeur ; on ne l'a pas fait.

Une note au passage, calculée sur un ordinateur ordinaire (sur la machine de l'auteur ; ce calcul n'est pas dans le dépôt) : avec 32 zéros, cette somme sépare déjà les puissances de nombres premiers des autres nombres jusqu'à 30, sans erreur (29 sur 29), mais avec une marge de 0,03 seulement. Pour la lire sur une puce, il faudrait de l'ordre de 100 000 tirs par nombre.

## Idées pour la suite

Quatre pistes, de la plus proche à la plus lointaine. Aucune ne promet un résultat sur les nombres premiers ; la première ne demande que de relancer un programme. Les nombres de la deuxième viennent de [`idees.py`](idees.py), un programme ordinaire (numpy seul, sans Qiskit) ; ses sorties sont dans [`idees.txt`](idees.txt).

**1. Refaire la transformée de Fourier, et comprendre sa dissymétrie.** Le programme a une option `--tirs`. Avec 16 000 tirs au lieu de 4 000, les incertitudes seraient divisées par deux : assez pour savoir si k = 27 et k = 24 dominent toujours leurs jumelles k = 11 et k = 8, ou si c'était l'humeur de la puce ce jour-là. Pour trancher sur les trois petits pics des jumeaux (3,2 à 3,4 %, presque le hasard), il en faudrait de l'ordre de 100 000.

**2. Compter les jumeaux par le rythme de la balançoire : essayé, raté.** La vitesse à laquelle la balançoire de Grover monte et redescend dépend du nombre de bonnes réponses ; c'est le principe du « comptage quantique » (Brassard, Høyer et Tapp, 1998). Avec les mesures déjà faites aux tours 1, 2 et 3, et un bruit supposé effacer le signal porte après porte, l'ajustement donne 4,0 ± 0,3 jumeaux au lieu de 5, et il colle mal aux trois points. La raison est le détail relevé plus haut : le bruit ne fait pas qu'effacer. Compter ainsi demanderait des circuits plus courts ou un vrai modèle du bruit. Le comptage simple, lui, marche : au tour 0, la puce tire au hasard, et 15,8 % de jumeaux sur 4 000 tirs font 32 × 0,158 = 5,1 ± 0,2. Mais ce n'est qu'un sondage.

**3. L'« état des nombres premiers ».** La chasse aux jumeaux par Grover est le premier pas d'un programme proposé par Latorre et Sierra en 2013 : préparer une superposition de *tous* les nombres premiers au-dessous de 2ⁿ, avec un oracle qui teste lui-même la primalité (un test de Miller–Rabin écrit en portes quantiques), au lieu d'une liste donnée d'avance. Ils décrivent aussi un état des nombres premiers jumeaux, pour les compter. D'après leurs estimations, compter ainsi les nombres premiers serait plus rapide que toute méthode classique connue, avec une précision suffisante pour tester des inégalités liées à l'hypothèse de Riemann. Cela demande un ordinateur quantique corrigé de ses erreurs : il n'existe pas encore. Sur la puce d'aujourd'hui, un oracle qui teste lui-même la primalité, même pour des nombres de 5 bits, demanderait sans doute bien plus que les quelque 300 portes au-delà desquelles le bruit a presque tout effacé ici.

**4. Le monde où un ordinateur quantique calcule vraiment des zéros.** Pour la fonction zêta d'une courbe sur un corps fini, le monde « sans retenue » du dossier d'exploration, où l'hypothèse de Riemann est un théorème de Weil, Kedlaya a montré en 2006 qu'un ordinateur quantique idéal calculerait la fonction zêta, donc ses zéros, en temps polynomial : le calcul se ramène à des questions sur des groupes, du genre de celles que Shor résout. Rien de tel n'est connu pour la fonction ζ de Riemann.

## Refaire les expériences

Chaque programme a deux modes.

```
pip install -r requirements.txt
python bell_chsh.py --simu
python shor_15.py --simu
python shor_15.py --a 11 --simu
python grover_jumeaux.py --simu
python fourier_jumeaux.py --simu
```

- `--simu` est gratuit et tourne sur l'ordinateur : un simulateur parfait, puis une imitation du bruit d'`ibm_fez` (FakeFez).
- `--vraie --oui` lance le calcul sur la vraie puce. Il faut un compte IBM Quantum et sa clé, à placer dans la variable d'environnement `IBM_QUANTUM_TOKEN` (ou dans un fichier personnel, hors du dépôt). Le programme vérifie d'abord que le compte est bien en plan gratuit et qu'il lui reste du temps ; sinon il s'arrête.

**La clé ne doit jamais être écrite dans le dépôt**, ni dans un programme, ni dans un message. Les programmes ne la lisent que dans l'environnement de la machine qui les lance.

## Fichiers

| Fichier | Contenu |
|---|---|
| `bell_chsh.py` | le test de Bell (inégalité CHSH) |
| `shor_15.py` | Shor pour 15 (option `--a 7` ou `--a 11`) |
| `grover_jumeaux.py` | Grover : les jumeaux parmi les nombres de 0 à 31 |
| `fourier_jumeaux.py`, `fourier_jumeaux.txt` | la transformée de Fourier quantique des jumeaux et ses deux contrôles ; la prédiction seule (`--prediction`, sans Qiskit) |
| `idees.py`, `idees.txt` | l'idée 2 chiffrée, et une première estimation de l'idée 1 (sans Qiskit) |
| `resume.json` | les nombres utiles, avec les numéros des travaux IBM |
| `resultats/*_vraie_*.json` | les résultats bruts de la vraie puce (et, pour la transformée de Fourier, le journal du passage : `fourier_vraie_*.log`) |
| `resultats/*_simu_*.json` | les résultats du simulateur (parfait, puis avec le bruit imité) |
| `requirements.txt` | les versions exactes (Qiskit 2.6.2, etc.) |

## Sources

- J. S. Bell (1964) ; J. F. Clauser, M. A. Horne, A. Shimony et R. A. Holt (1969), pour l'inégalité mesurée ici.
- P. W. Shor (1994), *Algorithms for quantum computation: discrete logarithms and factoring*.
- J. A. Smolin, G. Smith et A. Vargo (2013), *Pretending to factor large numbers on a quantum computer*, [arXiv:1301.7007](https://arxiv.org/abs/1301.7007) (paru dans *Nature*).
- L. K. Grover (1996), *A fast quantum mechanical algorithm for database search* ; G. Brassard, P. Høyer et A. Tapp (1998), *Quantum counting*.
- J. I. Latorre et G. Sierra (2013), *Quantum computation of prime number functions*, [arXiv:1302.6245](https://arxiv.org/abs/1302.6245).
- K. S. Kedlaya (2006), *Quantum computation of zeta functions of curves*, [arXiv:math/0411623](https://arxiv.org/abs/math/0411623).

Retour au dossier d'exploration : [exploration/README.md](../exploration/README.md) ; à la page d'accueil du dépôt : [README.md](../README.md).
