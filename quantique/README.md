# Quatre expériences sur une vraie puce quantique

> **À lire d'abord.** Rien ici ne touche à l'hypothèse de Riemann, ni à l'infinité des nombres premiers jumeaux. Ce sont quatre **démonstrations** (l'intrication, la recherche d'une période, l'amplification, la transformée de Fourier) : aucune ne bat un ordinateur classique, et aucun calcul quantique actuel ne calcule un zéro de ζ mieux qu'un ordinateur portable.

Les 28 et 29 novembre 2026, quatre programmes ont tourné sur un vrai processeur quantique : `ibm_fez`, un IBM Heron r2 de 156 qubits, avec le plan gratuit IBM Quantum Open. Ce dossier contient les programmes, les résultats bruts et les numéros des travaux IBM, pour que chacun puisse vérifier. Chaque résultat est comparé à ce que donnerait le hasard, et à ce que donnerait une puce parfaite.

| Expérience | Ce qu'on mesure | Vraie puce | Puce parfaite | Hasard ou limite classique |
|---|---|---|---|---|
| Test de Bell | le score S de deux qubits intriqués | **2,719 ± 0,016** | 2,828 | au plus 2 |
| Shor, 15 = 3 × 5 | la part des tirs qui donnent un facteur | **71,2 %** | 75 % | 37,5 % |
| Grover, les jumeaux | la part des tirs qui tombent sur un jumeau, après un tour | **50,8 %** | 88,1 % | 15,6 % |
| Fourier, les jumeaux | la part des tirs sur les quatre fréquences des jumeaux | **15,3 %** | 22,1 % | 12,5 % |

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

C'était la première des « idées pour la suite ». Elle a tourné huit fois le 29 novembre à la mi-journée, 120 200 tirs par circuit en tout, puis deux fois le soir pour une contre-épreuve. Tout le dossier d'exploration tourne autour d'une idée : la musique des jumeaux se range par *conducteurs*, les petits nombres 2, 3, 5… modulo lesquels les jumeaux ont des habitudes (tous sont impairs ; à partir de 5, tous valent 5 modulo 6). Une transformée de Fourier quantique lit exactement cela. Après un tour de Grover, le registre contient surtout les cinq jumeaux ; si on lui applique alors la transformée avant de mesurer, on ne lit plus un nombre mais une **fréquence** k, de 0 à 31. Les écarts entre jumeaux étant presque tous des multiples de 6, la mesure doit se concentrer sur k = 16 (« tous impairs ») et sur k = 5, 11, 21 et 27, les fréquences les plus proches de 1/6, 1/3, 2/3 et 5/6.

![La transformée de Fourier quantique sur la puce ibm_fez : les fréquences mesurées pour les jumeaux et pour les deux contrôles, les quatre pics des jumeaux passage après passage, et la même mesure lue par écarts](fourier_jumeaux.png)

[`fourier_jumeaux.py`](fourier_jumeaux.py) enchaîne quatre circuits dans le même travail : les jumeaux ; un contrôle qui a une **autre habitude** (1, 5, 9, 13, 17 : tous 1 modulo 4), dont les pics doivent se déplacer en k = 8 et 24 ; un contrôle **sans habitude** (1, 5, 7, 21, 31), où il ne doit rien rester ; et le tour de Grover seul. C'est le principe du contrôle a = 11 de Shor : si les pics suivent l'arithmétique quand on la change, ce n'est pas le bruit qui les fait.

Le programme est passé huit fois sur la puce, entre 12 h 35 et 13 h 20 : une fois avec 4 000 tirs par circuit, une fois avec 16 000, six fois avec 16 700. Tout est additionné ici. [`analyse_fourier.py`](analyse_fourier.py) refait chaque nombre de cette section à partir des fichiers bruts ; sa sortie est dans [`analyse_fourier.txt`](analyse_fourier.txt).

| Circuit | k = 5, 11, 21, 27 ensemble : puce parfaite | bruit imité | **vraie puce** | k = 8 et 24 ensemble : puce parfaite | bruit imité | **vraie puce** |
|---|---|---|---|---|---|---|
| Les jumeaux | 22,1 % | 16,1 % | **15,32 ± 0,15 %** | 0,8 % | 4,5 % | 4,7 % |
| Autre habitude (1 modulo 4) | 0,3 % | 2,9 % | 4,6 % | 19,5 % | 16,0 % | **15,50 ± 0,12 %** |
| Sans habitude | 6,4 % | 6,8 % | 7,8 % | 0,8 % | 4,0 % | 5,4 % |
| Au hasard | 12,5 % | 12,5 % | 12,5 % | 6,2 % | 6,2 % | 6,2 % |

Le bruit imité vient du simulateur (4 000 tirs). Les incertitudes sont élargies quand les passages se dispersent plus que le hasard des tirages (voir plus bas).

**Ce que 120 200 tirs établissent.**

- **Les pics suivent l'arithmétique.** Sur les quatre fréquences des jumeaux, la puce donne 15,3 % avec les jumeaux, 7,8 % sans habitude et 4,6 % avec l'autre habitude : 43 et 63 écarts-types de différence. Sur k = 8 et 24, c'est l'inverse : 15,5 % avec l'autre habitude, 4,7 % avec les jumeaux (80 écarts-types).
- **Chacun des quatre pics, pris seul, dépasse les deux contrôles.** À chacune des quatre fréquences, les jumeaux font 1,7 à 2,2 fois plus que le contrôle sans habitude, et 2,8 à 4,2 fois plus que l'autre contrôle. La plus faible de ces huit différences vaut 14 écarts-types. Avec 4 000 tirs, on ne pouvait pas le dire aussi nettement.
- **Contre le hasard seul**, les quatre pics ensemble sortent de 19 écarts-types (15,3 % pour 12,5 %), les deux pics du contrôle de 77 (15,5 % pour 6,2 %). Et k = 16, « tous impairs », sort dans les trois circuits : 7,6, 7,4 et 8,1 %, pour 3,1 % au hasard.
- **Le tour de Grover seul** donne 50,9 % sur les jumeaux, comme le matin même (50,8 %). Les cinq résultats les plus fréquents sont encore les cinq jumeaux ; le sixième, le nombre 1, n'a que 4,6 %. Chaque circuit compte 130 portes à deux qubits (104 pour Grover seul). Les huit travaux ont pris 146 secondes de temps quantique en tout, d'après le compteur du compte ; leurs numéros IBM sont dans les fichiers de résultats.

**Passage après passage.** Les sept premiers passages se ressemblent comme sept tirages de la même urne : un test du χ² sur les 32 fréquences du circuit des jumeaux donne 192 pour 186 degrés de liberté, ce qu'on attend du hasard seul. Le huitième, lancé moins d'une minute après le septième, est à part (117 pour 31) : Grover seul n'y trouve plus que 47,9 % de jumeaux au lieu de 51,4 %, et k = 0 y tombe de 21,2 à 19,2 %. La puce s'était dégradée entre-temps. Ce passage reste dans les cumuls, car on n'écarte pas une mesure après l'avoir vue ; mais toutes les incertitudes de cette section sont élargies pour tenir compte de cette dispersion. Le dessin des pics, lui, ne bouge pas : k = 27 dépasse les trois autres dans les huit passages (figure, panneau D).

**La même mesure, lue par écarts.** Une transformée de Fourier de plus, faite cette fois sur le papier, et les fréquences redeviennent des écarts. Pour chaque écart d, on calcule la moyenne de cos(2π d k / 32) sur tous les tirs. Pour une puce parfaite, ce nombre vaut 0,375 + 0,125 × (le nombre de paires de nombres marqués séparés de d, modulo 32) : la mesure compte les paires. Le dossier d'exploration compte des paires de nombres premiers selon leur écart ; ici, la puce compte, à sa façon bruitée, les paires de jumeaux (figure, panneau E).

| Écart d | 6 | 8 | 12 | 14 | 2 | 16 | 4 | 10 | les huit écarts impairs |
|---|---|---|---|---|---|---|---|---|---|
| Paires de jumeaux à cet écart | 3 | 2 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |
| Puce parfaite | 0,750 | 0,625 | 0,625 | 0,625 | 0,500 | 0,375 | 0,375 | 0,375 | 0,375 |
| **Vraie puce** | **0,304** | **0,268** | **0,267** | **0,269** | **0,243** | 0,219 | 0,185 | 0,137 | 0,100 à 0,183 |

Sur la vraie puce (à ± 0,005 près), l'ordre est exactement celui du nombre de paires. L'écart 6 vient d'abord, avec trois paires : 5 et 11, 11 et 17, et aussi 29 et 3, parce que le compte se fait modulo 32. Puis viennent 8, 12 et 14, à égalité, avec deux paires chacun ; puis 2, avec une seule paire (3 et 5) ; puis tous les écarts sans paire. Les deux vraies paires à l'écart 6 sont les deux quadruplets de nombres premiers au-dessous de 32 : 5, 7, 11, 13 et 11, 13, 17, 19.

Deux réserves. Le bruit a divisé toutes les hauteurs, par 1,7 à 3,7 selon l'écart. Et le plancher n'est pas plat : l'écart 16, sans paire, monte à 0,219, tout près de l'écart 2 qui en a une. Dans les deux contrôles, l'ordre est presque le bon, mais ce même écart 16 est chaque fois trop haut : avec l'autre habitude, il a deux paires et fait 0,362, autant que l'écart 8 qui en a trois (0,359). Deux nombres séparés de 16 ne diffèrent que par un bit, donc leur lien ne repose que sur un seul qubit, et il résisterait mieux au bruit. C'est une lecture plausible, pas une démonstration.

**Ce qui est moins net, et qu'il faut dire.**

- **Le plus petit pic ne dépasse pas le hasard.** k = 5 fait 3,16 ± 0,07 %, pour 3,12 % au hasard. k = 11 et k = 21 font 3,42 et 3,63 % (3,6 et 7,1 écarts-types au-dessus). Seul k = 27 est franc : 5,11 %, pour 5,52 % en théorie. Et k = 2, où la théorie ne met presque rien, monte à 3,59 % : plus haut que deux des quatre pics. Mais k = 2 monte autant dans les deux contrôles (3,20 et 3,55 %) : c'est une raie du bruit, la même dans les trois circuits. Les pics des jumeaux, eux, n'existent qu'avec les jumeaux. C'est la comparaison aux contrôles qui les établit, pas la comparaison au hasard.
- **La dissymétrie est réelle.** En théorie, deux symétries donnent la même hauteur à des fréquences différentes : k et k + 16, parce que tous les nombres marqués sont impairs ; k et 32 − k, parce qu'après un tour de Grover parfait toutes les amplitudes sont des nombres réels. Les quatre pics des jumeaux devraient donc avoir la même hauteur, et les deux pics du contrôle aussi. Sur la puce, k = 24 fait 9,54 % et k = 8, 5,96 % (22 écarts-types) ; k = 27 fait 5,11 % et k = 5, 3,16 % (17 écarts-types). Le rapport entre k = 24 et k = 8 va de 1,51 à 1,79 selon le passage : jamais 1. Ce n'est donc pas le hasard des tirages. Et ce n'est pas propre aux pics : dans les trois circuits, la moitié haute des fréquences (k de 17 à 31) pèse plus que la moitié basse (37 à 40 % contre 31 à 33 %). Le bit qui sépare ces deux moitiés est lu sur le qubit 0 du registre, le dernier que la transformée traite.
- **Ce n'est ni un simple effacement, ni une erreur de lecture.** Un bruit qui efface au hasard (perte de phase, erreurs de bit, relaxation) laisse les amplitudes réelles tant qu'il agit avant la transformée : la symétrie entre k et 32 − k lui survit. C'est vérifié par le calcul sur 60 bruits tirés au hasard, alors qu'une rotation de 20° d'un seul qubit suffit à la casser. Le bruit imité par le simulateur, qui est de cette sorte, ne montre d'ailleurs aucune dissymétrie visible sur ses 4 000 tirs (322 et 319 sur k = 8 et 24 ; 149 et 157 sur k = 5 et 27). Quant à la lecture, il faudrait, pour imiter les mesures, que la puce lise 1 à la place de 0 dans 12 % des cas sur le qubit 0 : plus de dix fois les erreurs de lecture mesurées dans le test de Bell (0,2 à 1,0 %), et dans le sens contraire du défaut habituel, qui fait retomber 1 vers 0.

**La dissymétrie reste inexpliquée.** Sept modèles simples du bruit ont été ajustés aux trois circuits à la fois. L'écart aux mesures est donné par un nombre (la déviance par degré de liberté) qui vaut environ 1 quand le modèle est juste.

| Modèle de bruit | Paramètres | Écart aux mesures | k = 8 et k = 24 (mesuré : 5,96 et 9,54 %) | k = 5, 11, 21, 27 (mesuré : 3,16, 3,42, 3,63, 5,11 %) |
|---|---|---|---|---|
| La puce parfaite, fondue dans du hasard pur | 3 | 225 | 6,39 et 6,39 % | 4,12, 4,12, 4,12, 4,12 % |
| … et chaque qubit perd une part de sa phase | 8 | 124 | 7,04 et 7,04 % | 3,69, 3,67, 3,67, 3,69 % |
| … et une phase en trop sur chaque qubit | 13 | 96 | 6,54 et 7,67 % | 3,57, 3,63, 3,61, 3,65 % |
| … et une phase en trop dans chacune des dix portes à deux qubits de la transformée | 23 | 97 | 6,20 et 8,00 % | 3,50, 3,66, 3,60, 3,66 % |
| Perte de phase, et phases en trop au moment de l'oracle (à un et à deux qubits) | 23 | 55 | 5,37 et 9,31 % | 3,28, 4,13, 3,20, 4,31 % |
| Perte de phase, et dernier qubit tourné d'environ 9° juste avant sa mesure | 11 | 99 | 6,05 et 8,08 % | 3,33, 3,30, 4,11, 4,13 % |
| Fondu, puis erreurs de lecture (deux taux par qubit) | 13 | 95 | 6,97 et 7,66 % | 3,30, 3,59, 4,12, 4,53 % |

Plusieurs modèles penchent du bon côté, et celui des phases à l'oracle approche k = 8 et k = 24. Mais aucun n'est juste, de loin : le mieux placé ne donne que 4,53 % à k = 27, pour 5,11 % mesurés. Et l'épreuve décisive échoue. Ajustés sur les deux contrôles seulement, le modèle des phases à l'oracle et celui du dernier qubit tourné ne prédisent pas les pics des jumeaux, qu'ils n'ont pas vus : 3,52, 4,08, 2,94 et 3,90 % pour le premier, 3,33, 3,29, 4,02 et 4,06 % pour le second, là où la puce donne 3,16, 3,42, 3,63 et 5,11 %. Une rotation en trop d'une dizaine de degrés, ou des phases de quelques dizaines de degrés, suffisent donc à fabriquer une dissymétrie dans ce sens et de cet ordre de grandeur. Ce qui se passe vraiment dans la puce, nous ne le savons pas.

- **Changer de graine n'a pas changé les qubits.** Le soir même, à 18 h 51, deux passages de 16 000 tirs ont été faits avec d'autres graines (2 et 3), pour poser le circuit autrement sur la puce. La dissymétrie est toujours là : le rapport entre k = 24 et k = 8 vaut 1,52 ± 0,06 et 1,55 ± 0,06, pour 1,60 ± 0,02 à midi ; le rapport entre k = 27 et k = 5 vaut 1,52 ± 0,09 et 1,48 ± 0,09, pour 1,62 ± 0,03. Elle n'était donc pas un accident de midi. Mais l'épreuve n'est pas celle qu'on espérait. Les deux graines ont posé le circuit sur les mêmes cinq qubits de la puce (110, 111, 109, 98, 112), avec le même nombre de portes : parmi les placements possibles, Qiskit prend les qubits les mieux notés du jour, et la graine n'y change presque rien. Et rien ne dit que les passages de midi n'utilisaient pas déjà ces qubits-là : le programme ne les notait pas encore. Les deux passages du soir se ressemblent entre eux (χ² de 28 pour 31 degrés de liberté dans le circuit des jumeaux) et diffèrent de ceux de midi (101 et 99) : k = 27 descend de 5,11 à 4,52 et 4,56 %, k = 11 monte de 3,42 à 3,84 et 3,82 %. Est-ce la puce, six heures plus tard, ou une autre compilation ? Ces mesures ne le disent pas. La dissymétrie peut toujours tenir à ces qubits-là, à l'ordre des portes, ou au calcul lui-même.
- **Le contrôle est plus facile que les jumeaux.** L'habitude « 1 modulo 4 » ne dépend que des deux derniers bits des nombres : deux qubits suffisent à la porter. Celle des jumeaux engage les cinq. Le contrôle garde ainsi 70 % de son signal, les pics des jumeaux 29 %. Il prouve que la puce suit le calcul ; il ne dit pas que le signal des jumeaux est aussi solide.
- **L'estimation faite avant de lancer était trop simple.** Elle supposait que le bruit efface tout de la même façon, et annonçait 16,5 % pour les jumeaux et 11,8 % pour le contrôle. La puce donne 15,3 % et 15,5 %.

**Le programme s'est vérifié lui-même avant de toucher la puce.** La prédiction vient d'un petit simulateur écrit en numpy, à partir de la même liste de portes que celle qui est envoyée à Qiskit. Le mode `--simu` compare d'abord le simulateur parfait de Qiskit à cette prédiction, et s'arrête s'ils ne concordent pas : ils concordent (écarts de 0,02 à 0,03, pour un seuil d'arrêt à 0,08). Vient ensuite le bruit imité, puis seulement la vraie puce.

**Un fichier perdu, puis retrouvé.** Le nom des fichiers de résultats ne portait que la minute : le cinquième passage a été écrasé par le sixième, lancé dans la même minute. Ses comptes ont été récupérés après coup (le fichier le dit : `recupere_apres_coup`). Le programme date maintenant ses fichiers à la seconde, et n'en remplace plus jamais un autre.

**Limite.** La transformée de Fourier n'entend pas la position des nombres, seulement leurs écarts : un ensemble décalé donnerait les mêmes pics. Les trois listes sont données à l'oracle, et un ordinateur ordinaire fait ce calcul en un instant : c'est lui qui fournit la prédiction. La puce ne découvre rien sur les nombres premiers. Enfin, tout vient d'une seule journée, d'une seule puce et, autant qu'on sache, des mêmes cinq qubits.

## Ce que ça ne montre pas

- **Rien ici ne touche à l'hypothèse de Riemann.** Aucun calcul quantique actuel ne calcule de zéros de ζ mieux qu'un ordinateur portable.
- Les quatre expériences sont des démonstrations. Aucune ne bat un ordinateur classique : un téléphone factorise 15 et trouve les jumeaux jusqu'à 31 en un instant.
- Le test de Bell n'est pas « sans échappatoire », le Shor n'est pas général, l'oracle de Grover connaît la réponse, et la transformée de Fourier n'entend que des écarts : chaque limite est dite dans sa section.

## L'idée écartée : jouer la musique des zéros sur la puce

L'idée venait toute seule : faire calculer par la puce la somme de Landau et Gonek, celle de la page d'accueil, où les zéros de ζ font apparaître les nombres premiers. On peut ranger les zéros dans les phases d'un circuit et lire la somme par un « test de Hadamard ». Mais ces phases sont **diagonales** : chaque état de base reçoit la sienne, et aucune interférence entre les zéros ne joue. Le test revient alors à tirer un zéro au hasard et à faire la moyenne d'un cosinus : une moyenne classique, que la puce exécuterait plus lentement et avec du bruit. Le présenter comme un calcul quantique aurait été trompeur ; on ne l'a pas fait.

Une note au passage, calculée sur un ordinateur ordinaire (sur la machine de l'auteur ; ce calcul n'est pas dans le dépôt) : avec 32 zéros, cette somme sépare déjà les puissances de nombres premiers des autres nombres jusqu'à 30, sans erreur (29 sur 29), mais avec une marge de 0,03 seulement. Pour la lire sur une puce, il faudrait de l'ordre de 100 000 tirs par nombre.

## Idées pour la suite

Quatre pistes, de la plus proche à la plus lointaine. Aucune ne promet un résultat sur les nombres premiers ; la première ne demande que de relancer un programme avec une option de plus. Les nombres de la deuxième viennent de [`idees.py`](idees.py), un programme ordinaire (numpy seul, sans Qiskit) ; ses sorties sont dans [`idees.txt`](idees.txt).

**1. Changer vraiment de qubits, pour savoir d'où vient la dissymétrie.** L'option `--graine` n'a pas suffi : les graines 2 et 3 ont repris les mêmes cinq qubits. Le programme a donc maintenant une option `--qubits`, qui impose les cinq qubits de la puce (par exemple `--qubits 0,1,2,3,4` ; ils doivent être voisins sur la carte de la puce), et une option `--machine`, qui impose la puce. Si la dissymétrie change de taille ou de sens sur d'autres qubits, elle tient aux qubits ou aux portes ; si elle reste la même, elle tient au calcul. Cette option n'a pas encore tourné : l'essayer d'abord avec `--simu`, qui est gratuit. Un passage de 16 000 tirs coûte une vingtaine de secondes de temps quantique.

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
python analyse_fourier.py
```

- `--simu` est gratuit et tourne sur l'ordinateur : un simulateur parfait, puis une imitation du bruit d'`ibm_fez` (FakeFez).
- `--vraie --oui` lance le calcul sur la vraie puce. Il faut un compte IBM Quantum et sa clé, à placer dans la variable d'environnement `IBM_QUANTUM_TOKEN` (ou dans un fichier personnel, hors du dépôt). Le programme vérifie d'abord que le compte est bien en plan gratuit et qu'il lui reste du temps ; sinon il s'arrête.
- `analyse_fourier.py` ne touche pas à la puce : il relit les fichiers de `resultats/` et refait les nombres de la section 4. Il lui faut numpy, et scipy (installé avec Qiskit) pour les modèles de bruit ; comptez une minute.

**La clé ne doit jamais être écrite dans le dépôt**, ni dans un programme, ni dans un message. Les programmes ne la lisent que dans l'environnement de la machine qui les lance.

## Fichiers

| Fichier | Contenu |
|---|---|
| `bell_chsh.py` | le test de Bell (inégalité CHSH) |
| `shor_15.py` | Shor pour 15 (option `--a 7` ou `--a 11`) |
| `grover_jumeaux.py` | Grover : les jumeaux parmi les nombres de 0 à 31 |
| `fourier_jumeaux.py`, `fourier_jumeaux.txt` | la transformée de Fourier quantique des jumeaux et ses deux contrôles (options `--tirs`, `--graine`, `--qubits`, `--machine`) ; la prédiction seule (`--prediction`, sans Qiskit) |
| `analyse_fourier.py`, `analyse_fourier.txt` | l'analyse des huit passages : stabilité, pics, dissymétrie, lecture par écarts, modèles de bruit (sans Qiskit) |
| `idees.py`, `idees.txt` | l'idée 2 chiffrée, et l'estimation faite avant de lancer la transformée de Fourier (sans Qiskit) |
| `resume.json` | les nombres utiles, avec les numéros des travaux IBM |
| `resultats/*_vraie_*.json` | les résultats bruts de la vraie puce. Pour la transformée de Fourier : un fichier par passage (huit à la mi-journée, deux le soir), le cumul des six passages de 16 700 tirs fait par l'auteur (`fourier_vraie_100k_cumul_*.json`), et cinq journaux (`fourier_vraie_*.log`) |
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
