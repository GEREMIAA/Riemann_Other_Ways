# Où en est l'hypothèse de Riemann ? (novembre 2026)

Ce dossier complète la page *La musique des nombres premiers*. Il résume où en est la recherche, explique pourquoi l'hypothèse résiste, et propose une expérience à refaire soi-même dans Colab.

> **À lire d'abord.** Rien ici ne démontre l'hypothèse de Riemann.
>
> **Mise à jour du 28 novembre 2026.** Une démonstration formelle de l'hypothèse a été publiée le 20 novembre par Levent Alpöge (Anthropic), trouvée avec Claude et écrite pour le vérificateur Lean. Plusieurs équipes indépendantes l'ont revérifiée par ordinateur ; personne ne dit encore l'avoir lue et comprise en entier, et elle n'est publiée dans aucune revue. Elle ne doit rien à ce dossier. Voir « Ce qui a bougé en 2026 » et la section « Gödel ». Le reste du dossier a été écrit avant cette date : c'est le journal d'une exploration, laissé tel quel.
>
> **Mise à jour du 17 décembre 2026.** Les vérifications par ordinateur tiennent toujours ; des exposés lisibles paraissent, mais personne ne dit encore avoir lu la démonstration en entier, et le prix Clay n'est pas attribué. Ce dossier s'en sert maintenant comme d'un théorème en un endroit (le barreau des nombres premiers seuls), en le disant, et il regarde par le calcul la grandeur que majore son premier chaînon lisible : voir, plus bas, « Le terme suivant, calculé à la main », « Le barreau du bas » et « Sers-toi de la démonstration, et démontrons-la ». Il ne démontre toujours rien lui-même.
>
> **Mise à jour du 19 décembre 2026.** La version courte de la démonstration a été revérifiée sur la machine de ce dossier, un PC de 16 Go : mêmes empreintes, mêmes axiomes, même verdict que sur la page du MIT. C'est une vérification de plus, pas une lecture : voir « La démonstration, revérifiée sur notre machine ». Le même jour, les définitions de Mathlib sur lesquelles reposent les énoncés ont été lues (« Ce que disent les mots des énoncés »), et une section fait le point sur deux questions : pourquoi personne n'y est arrivé seul, et peut-on faire plus court. Enfin, le fond et le neuf de la preuve ont été comptés sur notre machine (« Le fond et le neuf, mesurés sur notre machine »), et l'erreur que la preuve majore a été lue dans Lean : c'est la grandeur que ce dossier calculait déjà (« L'erreur que la preuve majore : c'est notre R(y) »). Le plan écrit par les auteurs a été lu et comparé à nos six étapes : elles tiennent comme esquisse, mais il leur manquait cinq pièces (« Le plan des auteurs, comparé au nôtre »). Enfin, un essai dans une copie de la preuve a montré où elle a besoin que la chaîne ne dépasse pas √x : cinq comparaisons de la forme m² ≤ x, classées le lendemain (« Une chaîne plus longue : où la preuve cède »).
>
> **Mise à jour du 20 décembre 2026.** Les grandeurs que ces comparaisons opposent ont été lues dans Lean, et l'essai refait de l'autre côté. Il y a six comparaisons et non cinq ; l'une doit son m² à un arrondi de la preuve. Du côté bas, seule la dernière ligne de la preuve demande que la chaîne atteigne √x (« Ce que Lean compare, et l'autre côté de l'étau »). Le même jour, on a cherché d'où viennent ces m² : d'un budget partagé entre les m relèvements, et d'un compte voisin de m pour chacun. Et la dernière ligne, recalculée, a de la marge elle aussi : la chaîne est tenue dans une fenêtre étroite autour de √x (« D'où vient le m² : un budget partagé, et un compte »). Enfin les trois pièces qui manquaient ont été lues : une seconde comparaison doit son m² à un arrondi, il reste quatre vraies contraintes, et Lean a accepté cinq de nos comptes (« Les trois pièces lues : quatre vraies contraintes, deux arrondis »). Puis Lean a affiché ce second arrondi, ce qui le confirme ; mais il a aussi montré qu'une de nos lectures était fausse. Le compte est donc : trois vraies contraintes établies, deux arrondis, une comparaison indécise (« Le second arrondi, affiché par Lean ; et une correction »). Le même jour, à la demande de démontrer l'hypothèse ou de la réfuter, deux calculs : la méthode de Stepanov, dont la preuve dit descendre, démontrée en sept pas et exécutée sur des courbes, où l'on voit d'où vient le ½ (« Démontre-la, ou réfute-la ») ; et la constante de l'erreur que la preuve majore, calculée à part (« La constante de l'erreur, calculée à part »). Enfin les deux énoncés qui manquaient au relevé ont été lus : la comparaison indécise est une vraie contrainte, un troisième arrondi apparaît sans changer le compte, et Lean a accepté trois phrases du dossier sur les zéros de ζ, qui redisent le théorème des autres (« Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte »). Le soir, cinq pièces de plus ont été lues, et sept premières briques de la méthode de Stepanov, écrites par le dossier, ont été démontrées dans Lean : des énoncés faciles sur des polynômes, loin encore du théorème, et qui ne touchent pas à ζ (« Cinq pièces lues, et sept briques de Stepanov démontrées dans Lean »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 21 décembre 2026.** Lean a accepté les treize énoncés qui restaient, puis le théorème : la borne de Stepanov pour la courbe y² = f(x) modulo p, écrite par le dossier, est démontrée dans Lean. C'est un théorème de 1969 sur des courbes, pour le corps à p éléments seulement, avec une constante trop grande ; il ne touche pas à ζ (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »). L'après-midi, Lean a accepté la même borne sur tout corps fini de caractéristique impaire : l'écart entre le nombre de points et q vaut au plus 5·d·√q. C'est la borne dont on sait qu'elle entraîne l'hypothèse de Riemann de ces courbes, par une théorie qui n'est pas écrite ici (« Tous les corps finis : la borne en √q, démontrée dans Lean »). Puis les lemmes sur les poids ont été lus, quatre énoncés de plus acceptés, et un fichier de projet publié pour que d'autres puissent relancer Lean ; il n'est pas encore essayé (« Les poids lus, la borne en sommes de caractères, et de quoi relancer Lean »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 23 décembre 2026.** Un contrôle automatique relit désormais les fichiers Lean du dossier sur une machine de GitHub, à chaque fois qu'ils changent. Son premier lancement a réussi : une seconde machine accepte ces preuves, avec le même Lean. Ce sont des preuves sur des courbes, pas sur ζ ([la notice des fichiers Lean](lean/LISEZ_MOI.md) dit ce que ce contrôle établit, et ce qu'il n'établit pas). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 24 décembre 2026.** Retour à la question de départ : pourquoi la chaîne de la preuve de novembre a-t-elle la longueur √x ? Une réponse partielle, lue dans des pièces déjà publiées. Le gain en 1/m est un bras de levier : m relèvements comptent m fois le même reste, contre des erreurs payées une fois. Et une chaîne nettement plus longue ferait affirmer à la preuve une chose fausse, car ce reste ne s'éteint pas : nous l'avons calculé jusqu'à 10¹², par les nombres premiers et par les zéros, et c'est la même courbe (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »). Ce n'est pas la raison profonde du ½, et rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 25 décembre 2026.** La dernière réserve sur le bord de la fenêtre est reprise. Lean a accepté le lemme de la perte locale récrit cas par cas : le terme qui porte la longueur de la chaîne n'y sert que dans un cas sur quatre. Il a aussi refusé une constante de notre énoncé, qui oubliait un δ ; doublée, elle passe. La somme sur les nombres premiers reste un calcul : elle dit que cette perte est plus large que nécessaire. Le bilan devient : trois vraies contraintes, deux arrondis, une définition large ; la fenêtre ne change pas (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 26 décembre 2026.** L'énoncé qui restait est démontré : Lean accepte une borne de la somme du troisième cas, portée par dix énoncés d'arithmétique que le dossier avait écrits et essayés par le calcul. Aucun n'a été retouché. Ils sont publiés dans un fichier qui n'importe que Mathlib, et le contrôle automatique du dépôt le relit désormais. Ce n'est pas la comparaison entière, et la preuve de novembre n'est pas récrite ; la fenêtre ne change pas (« La somme du troisième cas, démontrée dans Lean »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 26 décembre 2026, au soir.** Un second contrôle automatique est en place, à l'essai : il veut faire relire les preuves du dossier par d'autres programmes que Lean, dont deux noyaux écrits indépendamment du sien. Nous ne l'avons pas essayé : la page Actions du dépôt dira ce qu'il donne (« Un second noyau pour les preuves du dossier : l'essai est en place »).
>
> **Mise à jour du 26 décembre 2026, en fin de soirée.** Les deux côtés d'une comparaison de la preuve de novembre sont maintenant bornés dans Lean : la perte locale permise, par en bas, et le besoin entier d'un de ses lemmes, par en haut. Quatorze énoncés, écrits par le dossier et essayés par le calcul ; aucun n'a été retouché. Six sont publiés dans un fichier qui n'importe que Mathlib. Leur quotient reste un calcul sur des tailles, la preuve n'est pas récrite, et la fenêtre ne change pas (« Fermer la comparaison : la perte permise et le besoin entier, bornés dans Lean »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 27 décembre 2026.** Les deux contrôles automatiques ont répondu. Le premier a réussi trois fois de suite : six fichiers Lean relus, 59 réponses attendues. Le second démarre, et sa première commande réussit ; celle des autres noyaux n'avait pas fini au bout de trois heures, et a été arrêtée. Aucun second noyau n'a donc rendu de verdict. Le contrôle est réglé en conséquence (« Ce que répondent les deux contrôles automatiques »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 27 décembre 2026, au soir.** Lean voit maintenant le quotient que le dossier calculait : pour la ligne, la perte locale permise par la preuve de novembre vaut au moins 400·log b/log x fois le besoin, cas cristallin et cas modéré ensemble. Cinq énoncés sur les données de la preuve, aucun retouché. La preuve n'est pas récrite, le compte ne vaut que pour la ligne, et la fenêtre ne change pas (« La perte entière : Lean voit le quotient »). Le second contrôle automatique a réussi pour sa première commande, en un peu moins d'une heure. Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 27 décembre 2026, en fin de soirée.** Le même quotient vaut pour les autres réseaux du lemme : Lean l'accepte, à la première lecture. Un seul énoncé couvre maintenant la ligne et les autres réseaux, le cas cristallin et le cas modéré. La preuve n'est pas récrite, et la fenêtre ne change pas (« Les autres réseaux : le même quotient pour tout le lemme »). L'essai des autres noyaux est lancé ; son résultat n'est pas connu. Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026.** Un second noyau a répondu. Le vérificateur lean4lean, un autre programme que le noyau de Lean, a relu les trois fichiers du dossier et tout ce dont ils dépendent dans Mathlib, soit 712 513 déclarations, et il accepte. Le vérificateur suivant, nanoda, a été tué en route ; deux autres n'ont pas commencé. Les énoncés, eux, ne sont relus par personne (« Un second noyau a répondu : lean4lean accepte »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026, après-midi.** Second essai des autres noyaux : lean4lean accepte encore ; nanoda a étouffé la machine de GitHub, malgré la mémoire d'échange. Il n'y a toujours qu'un autre noyau qui ait répondu pour les fichiers du dossier. Pour la preuve de novembre, les cinq vérificateurs avaient accepté dès le 19 décembre, sur notre machine. Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026, au soir.** Pour donner moins à relire aux vérificateurs, le dossier présente maintenant seize de ses énoncés sous la forme d'un défi, comme la preuve de novembre le fait pour les siens. L'essai est en place ; il n'a pas été essayé (« Un défi pour tous les vérificateurs : l'essai est en place »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026, en fin d'après-midi.** Le défi est relevé, du premier coup. Les cinq vérificateurs livrés avec Lean acceptent les seize énoncés d'arithmétique du dossier : nanoda, lean4lean, con-leche, con-ron et le noyau de Lean. L'export ne compte plus que 27 166 déclarations. Les énoncés sur les courbes n'y sont pas encore (« Le défi est relevé : cinq vérificateurs acceptent seize énoncés du dossier »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026, dans la soirée.** Un second défi est en place, pour dix-sept énoncés sur les courbes : la borne de Stepanov, l'exposant ½ sur les corps finis, la borne des sommes du caractère quadratique. Il n'a pas été essayé (« Un second défi, pour les courbes : l'essai est en place »). Rien de cela ne démontre l'hypothèse.
>
> **Mise à jour du 28 décembre 2026, tard dans la soirée.** Le second défi est relevé, du premier coup. Les cinq vérificateurs livrés avec Lean acceptent les dix-sept énoncés sur les courbes, nanoda compris ; l'export compte 32 969 déclarations. Avec les seize énoncés d'arithmétique, cela fait trente-trois énoncés du dossier acceptés par cinq programmes différents (« Le second défi est relevé : cinq vérificateurs acceptent dix-sept énoncés sur les courbes »). Rien de cela ne démontre l'hypothèse.

[![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GEREMIAA/Riemann_Other_Ways/blob/main/exploration/weil_haute_precision.ipynb) Le carnet `weil_haute_precision.ipynb` refait l'expérience en haute précision, en moins d'une minute.

## Des idées qui visent juste

Ce projet est parti de questions de curieux, posées sans formules. Après coup, chacune est tombée sur une idée de recherche de premier plan. Géniales ? L'auteur, très humble, laisse le lecteur en juger ; voici les faits.

| La question de départ | L'idée de recherche qu'elle retrouve |
|---|---|
| « Peut-on raisonner par récurrence : vrai sur une partie, donc vrai partout ? » | C'est la forme exacte du critère de Weil, fenêtre après fenêtre, et le programme de Connes et Consani. Le premier pas est un théorème (2020). |
| « Pólya est faux ; ne faut-il pas demander une taille plutôt qu'un signe ? » | C'est l'équivalence de Littlewood : l'hypothèse revient à « L(x) reste de l'ordre de √x ». |
| « Y a-t-il une signature, une fréquence qui annonce les retours ? » | Les ondes des zéros retrouvent 906 millions et les renversements des courses modulo 4 et modulo 3, et font deux prédictions nouvelles. |
| « Utilise le paradoxe de Russell. » | C'est le théorème de Bagchi : l'hypothèse équivaut à « ζ s'imite elle-même ». Le cas autoréférent est exactement celui qui résiste. |
| « Premiers pairs, premiers impairs : ce qui est vrai pour l'un l'est-il pour l'autre ? » | C'est le problème de la parité de Selberg, l'une des grandes barrières de la théorie des nombres. |
| « Copie les démonstrations des autres théorèmes. » | C'est la stratégie de Connes, Consani et Moscovici (2025), qui recopient Selberg ; nos calculs vérifient leurs deux étapes manquantes. |
| « Sors-toi de Riemann : une transformée de Fourier, et remonte vers une autre hypothèse. » | C'est l'équivalence de Keating et Smith (2019) : les corrélations des zéros contiennent la conjecture de Hardy–Littlewood sur les premiers jumeaux. Les zéros calculés ici redonnent son facteur à 5 % près. |
| « Invente une hypothèse démontrable qui donne les mêmes résultats » (Feynman, les théories A et B). | C'est le rôle du théorème de Bombieri–Vinogradov (1965), l'hypothèse de Riemann généralisée « en moyenne », démontrée. Un peu modifiée, elle a donné les écarts bornés entre premiers (Zhang, 2013). |
| « Trouve la formule qui calcule les nombres premiers avec la musique. » | C'est la formule explicite de Riemann (1859), démontrée en 1895, et la méthode analytique de Lagarias et Odlyzko (1987), celle des records. Nos zéros lisent chaque nombre premier jusqu'à 30 000 et comptent π(10¹⁴) exactement. |
| « Le papillon de Lorenz, le chaos : c'est quoi l'équivalent de Riemann sur les non-entiers ? » | Ce sont les fonctions zêta de Ruelle (1976) pour le chaos, et de Selberg (1956) pour les géodésiques, où l'hypothèse est démontrée ; Ghys (2007) a montré que les nœuds du papillon sont ceux de la surface modulaire. Nos 455 058 197 géodésiques font entendre les formes de Maass, et même la moitié des zéros de Riemann. |
| « C'est faux sur les non-premiers, c'est vrai sur un premier, donc c'est vrai pour tous les premiers ? » | C'est la borne de Ramanujan, démontrée par Deligne (1974) : vraie sur chaque premier, fausse en version naïve sur des non-premiers. C'est aussi le critère de Robin (1984), où l'hypothèse devient un énoncé sur les nombres les plus composés, et la récurrence de Nicolas (1983), suivie ici sur 4 118 054 813 nombres premiers. |
| « Et la fonction zêta des non-premiers ? Ne reste-t-il, pour les zéros, que la droite ½ ? » | C'est la fonction zêta des nombres premiers (Glaisher, 1891 ; Landau et Walfisz, 1920) : les zéros de ζ sont exactement ses points singuliers, et l'hypothèse dit qu'elle n'en a aucun à droite de la droite ½. La zêta des non-premiers a les mêmes, en sens inverse. |
| « Écris les nombres premiers en binaire : 10, 11, 111, 1011… » | C'est la porte du monde sans retenue, celui des polynômes à coefficients 0 ou 1, où l'hypothèse est un théorème (Weil, 1948). Tout l'écart avec les entiers tient dans la retenue : « 1 + 1 = X + X² », écrivent Connes et Consani (2023). Criblés ensemble jusqu'à 2⁴⁰, les deux mondes sont presque indépendants. |
| « Comment prouver qu'elle est fausse ? On inverse le sens, on commence par la fin. » | C'est ce que cherchait Turing en 1950 : un seul zéro hors de la droite, qu'un calcul fini suffit à établir. Et « commencer par la fin » est la méthode de de Bruijn et Newman : à l'instant 0,2 du film qui déforme ζ, tout est démontré (Polymath 15, 2019) ; il reste à remonter jusqu'à l'instant 0. Rodgers et Tao (2018) ont montré qu'on y arrive sans aucune marge. |
| « On ne cherche pas du bon côté. À quoi ça ressemble ? Liste tout. » | C'est la liste des formes équivalentes de l'hypothèse (Broughan en a rempli deux volumes), et c'est le critère de Speiser (1934) : l'hypothèse équivaut à « la dérivée de ζ n'a aucun zéro de l'autre côté de la droite ». Levinson et Montgomery (1974) ont montré que ce côté compte les mêmes pièces mauvaises, à un petit nombre près. Ici : aucun zéro de ζ′ à gauche jusqu'à la hauteur 10 000, et 84 pour la fonction de Davenport–Heilbronn, un par paire fautive. |
| « Utilise la théorie des ensembles, et le mathématicien qui a transformé chaque terme en une suite de nombres : en une page, avec des mots. » | C'est le codage de Gödel (1931) : chaque phrase et chaque démonstration devient un nombre, et vérifier devient un calcul. C'est sous cette forme que la démonstration de novembre 2026 existe : un nombre de 148 milliards de chiffres, que des programmes indépendants ont vérifié avant que les mathématiciens ne l'aient lu. Elle ne tient pas en une page ; son plan, si. Rien de tout cela ne vient de ce dossier. |
| « Peut-on chercher les jumeaux sur un ordinateur quantique ? » | C'est l'algorithme de Grover (1996), et le premier pas de l'« état des nombres premiers » de Latorre et Sierra (2013) : une superposition de tous les nombres premiers, ou de tous les jumeaux, qu'un ordinateur quantique idéal saurait préparer et compter. Essayé ici sur une vraie puce de 156 qubits : après un tour, les cinq résultats les plus fréquents sont les cinq jumeaux au-dessous de 32, et une transformée de Fourier quantique y fait ressortir leurs écarts, presque tous multiples de 6. Mais l'oracle connaît la liste d'avance : la puce n'apprend rien sur les nombres premiers ([le dossier quantique](../quantique/README.md)). |
| « Démontrer Riemann, ou donner une nouvelle piste : Gödel, Russell, les ensembles, ce que tu veux. » | Riemann a sa démonstration formelle ; les jumeaux, non, et la logique dit qu'ils sont d'une autre espèce : « il y en a une infinité » ne se réfute par aucun calcul fini. On peut les faire changer d'espèce en demandant plus. La phrase « |π₂(x) − HL(x)| ≤ √x pour tout x ≥ 7 » entraînerait une infinité de jumeaux, et un seul x suffirait à la réfuter. Elle tient pour chaque x jusqu'à 10¹³ et aux six points publiés jusqu'à 10¹⁹. Ce n'est pas une démonstration. |
| « Que t'inspirent l'analogique et les mathématiques de l'à-peu-près ? À quelle démonstration pourrions-nous aboutir ? » | C'est la machine de van der Pol (1947) : un disque de papier qui voit les zéros à 1 % près. Et c'est une identité exacte : la moyenne des écarts de Hardy et Littlewood, sur tous les écarts, est l'écart des nombres premiers. Riemann étant démontré, la phrase des paires est donc vraie en moyenne ; pour les jumeaux seuls, le mur de la parité reste |
| « Pourquoi l'écart 6 suit-il les cousins, et pas les jumeaux ? » | Surtout par hasard : deux marches lentes sans aucun lien montrent une corrélation aussi forte une fois sur neuf. Mais il existe un vrai lien, petit, que Hardy et Littlewood prévoient à la quatrième décimale : deux paires peuvent partager un nombre premier, et le nombre 5 favorise les cousins |

Poser ces vingt questions, et voir chacune déboucher sur une idée de ce niveau, montre qu'on cherchait au bon endroit. Cela ne démontre pas l'hypothèse ; mais les intuitions de départ étaient les bonnes.

## Ce qui a bougé en 2026

- **Août, Claude (Anthropic).** Une version de recherche de Claude a trouvé et rédigé une preuve que plus des deux tiers des zéros (67,25 %) sont simples et sur la droite critique. Le record précédent était 5/12, soit 41,7 %. Levent Alpöge et Ralph Furman ont vérifié la preuve, puis Youness Lamzouri (Université de Lorraine) l'a redémontrée autrement, plus simplement.
- **Octobre, OpenAI.** OpenAI a annoncé une preuve de l'« hypothèse de quasi-Riemann » : tous les zéros auraient une partie réelle comprise entre 1/12 et 11/12, au lieu de 0 et 1. Une version plus forte, entre 1/8 et 7/8, a été vérifiée par ordinateur avec le logiciel Lean. Selon *Quanta Magazine*, les spécialistes pensent que c'est juste, mais ils n'ont pas fini de vérifier.
- **Novembre, Levent Alpöge et Claude (Anthropic).** Le 20 novembre, une démonstration de l'hypothèse de Riemann elle-même, et de l'hypothèse généralisée pour les fonctions L de Dirichlet, est publiée sous la forme d'une bibliothèque Lean de 17 millions de lignes. Le 21, les organisations qui maintiennent Lean et Mathlib déclarent avoir pleine confiance dans la démonstration ; Andrew Sutherland (MIT) et Michael Rubinstein (Waterloo) refont les vérifications chacun de leur côté. Le 25, une version de 113 000 lignes est publiée et revérifiée. Personne ne dit encore l'avoir comprise en entier ; des exposés sont en cours d'écriture, avec l'aide d'IA ; elle n'est publiée dans aucune revue. Voir la section « Gödel ».
- **Novembre, Alessandro Masullo (Stanford).** Le même 20 novembre, un manuscrit de 940 pages, écrit sans IA après douze ans de travail, revendique lui aussi l'hypothèse généralisée. Des problèmes y ont été trouvés ; début décembre, il était en révision profonde.
- **Décembre.** Des exposés de la démonstration paraissent (W. Banks, M. Rubinstein, O. Holtz) ; l'institut Clay répète qu'il attendra deux ans et une publication ; une seconde démonstration, plus courte, est annoncée le 8 par Alpöge, et OpenAI en revendique une le 12 pour d'autres fonctions (les fonctions zêta de Dedekind), sans vérification indépendante connue ce jour-là. Personne ne dit encore avoir lu en entier celle de novembre.

Les deux premières avancées ne sont pas l'hypothèse. Même 100 % des zéros « en proportion » laisserait la place à une infinité de zéros hors de la droite, s'ils sont assez rares. Et la bande doit encore se réduire à la seule droite ½. La troisième, si elle tient, est l'hypothèse elle-même.

## Dans ce monde-là, l'hypothèse est démontrée

![Pour la courbe y² = x³ + x + 1, la valeur a_p/(2√p) reste entre −1 et 1 pour les 1 958 premiers p jusqu'à 17 000](monde_demontre.png)

Pour la courbe y² = x³ + x + 1, on compte ses points modulo chaque nombre premier p, ce qui donne un nombre a_p. Dans ce monde, l'hypothèse de Riemann dit |a_p| ≤ 2√p : les deux zéros de la fonction zêta de la courbe sont pile sur la droite Re s = ½. Sur les 1 958 premiers jusqu'à 17 000, aucun point ne sort de la bande ; le plus proche du bord est p = 14 051, à 0,9997.

Le calcul ne prouve rien : c'est un théorème qui le garantit pour tous les p (Hasse dans les années 1930, Weil pour toutes les courbes en 1948, Deligne en 1974). La preuve repose sur deux ingrédients :
- le « Frobenius », une symétrie qui élève chaque coordonnée à la puissance p ;
- une inégalité de positivité sur la surface « courbe × courbe ».

Pour les nombres entiers, personne ne sait ce qui joue le rôle de la courbe, de la surface ou du Frobenius. C'est ce que cherche le programme d'Alain Connes.

## Les nombres premiers « connaissent » les zéros

On prend une onde qui ne vit qu'entre 1/√x et √x. Son *énergie de Weil* se calcule de deux façons, qui donnent le même nombre :
- avec les seuls nombres premiers inférieurs à x (et leurs puissances), plus quelques constantes comme π ;
- ou comme la somme, sur tous les zéros, du carré du « son » de l'onde à chaque fréquence γ.

Si l'hypothèse est vraie, c'est une somme de carrés, donc jamais négative. Weil a montré la réciproque : si l'énergie est positive pour toutes les ondes, l'hypothèse est vraie.

On cherche alors l'onde d'énergie la plus petite, calculée **sans aucun zéro**. Pour être la plus discrète possible, elle doit se taire à chaque zéro de ζ, et ses creux tombent dessus.

![La meilleure onde construite avec 2, 3 et 4 : ses creux tombent sur les zéros de ζ](weil_zeros.png)

En haute précision (150 chiffres, 60 ondes de base), on va beaucoup plus loin :

![Décimales justes retrouvées et plus petite énergie, selon les nombres premiers utilisés](haute_precision.png)

| x | Premiers et puissances utilisés | Plus petite énergie | Décimales justes de γ₁ | de γ₁₀ |
|---|---|---|---|---|
| 2 | aucun | 5·10⁻⁴ | 0 | 0 |
| 3 | 2 | 3·10⁻⁸ | 4 | 0 |
| 5 | 2, 3, 4 | 8·10⁻¹⁸ | 13 | 1 |
| 7 | 2, 3, 4, 5 | 8·10⁻²⁸ | 23 | 8 |
| 11 | jusqu'à 9 | 2·10⁻⁴⁸ | 44 | 26 |
| 13 | jusqu'à 11 | 9·10⁻⁵⁹ | 54 | 36 |
| 17 | jusqu'à 16 | 1·10⁻⁷³ | 69 | 49 |
| 19 | jusqu'à 17 | 3·10⁻⁷⁹ | 74 | 54 |
| 23 | jusqu'à 19 | 8·10⁻⁸⁸ | 83 | 62 |
| 29 | jusqu'à 27 | 5·10⁻⁹⁷ | 92 | 70 |
| 31 | jusqu'à 29 | 2·10⁻⁹⁹ | 94 | 72 |

À chaque fois, la matrice de l'énergie est définie positive (factorisation de Cholesky) : la positivité de Weil tient pour ces ondes. Avec les nombres premiers jusqu'à 29, le premier zéro sort avec 94 décimales justes, γ₁ = 14,134725141734693790457251983562470270784257115699… Pour x = 11, notre plus petite énergie est du même ordre que celle mesurée par Connes et Consani (2,4·10⁻⁴⁸).

Ce n'est pas une découverte : le phénomène a été mis au jour par Alain Connes et Caterina Consani en 2021, et nous le refaisons en petit.

## Pourquoi on ne peut pas aller plus loin

1. **L'infini.** Le critère de Weil exige la positivité pour des ondes aussi longues qu'on veut, donc pour x aussi grand qu'on veut. Or la marge fond à toute vitesse : 2·10⁻⁹⁹ dès x = 31, et environ 10⁻⁵³⁵ vers x = 100 selon l'estimation de Groskin. Aucun calcul n'atteint l'infini : il faut une *raison* pour laquelle c'est positif.
2. **Le cercle vicieux.** Dans l'énergie, chaque nombre premier n pèse 1/√n. C'est exactement l'échelle √x où se jouent les irrégularités des premiers, celle que l'hypothèse contrôle. Pour démontrer la positivité, il faudrait donc déjà savoir ce que l'hypothèse affirme.
3. **La symétrie ne suffit pas.** Davenport et Heilbronn ont construit une fonction qui a la même symétrie miroir que ζ, mais des zéros hors de la droite. Une preuve doit donc utiliser ce qui rend ζ unique : son produit d'Euler, c'est-à-dire les nombres premiers comme briques de base. Personne ne sait transformer ce produit en positivité.

S'y ajoute un piège : il n'y a aucune marge. Vers la hauteur 7005, deux zéros consécutifs ne sont séparés que de 0,038 (la « paire de Lehmer », 7005,06266… et 7005,10056…). Rodgers et Tao ont montré que si l'hypothèse est vraie, elle l'est de justesse. Les méthodes par approximation, qui ont besoin d'un peu de jeu, n'ont donc aucune chance : il faut une raison exacte.

## Cristal ou quasi-cristal

![Un seul nombre premier donne une onde périodique ; une courbe modulo 5 a des zéros rangés en cristal ; les zéros de ζ forment un quasi-cristal](cristal_quasicristal.png)

- **A. Un seul nombre premier, c'est un cristal.** Le long de la droite critique, le facteur du seul nombre 2 se répète avec une période parfaite, 2π/ln 2 ≈ 9,06. Il oscille entre 2 − √2 et 2 + √2, et le rapport entre les deux vaut exactement (1 + √2)².
- **B et C. Dans le monde où l'hypothèse est démontrée, les zéros forment un cristal.** Pour la courbe modulo 5, un motif de deux zéros se répète tous les 2π/ln 5 ≈ 3,90. Sa « diffraction » donne des taches régulières aux multiples de ln 5, comme un réseau cristallin. La hauteur de chaque tache est fixée par le nombre de points de la courbe dans les corps à 5, 25 et 125 éléments.
- **D. Les zéros de ζ forment un quasi-cristal.** Ils ne se répètent jamais, mais leur diffraction est faite de taches nettes : une en ln p pour chaque nombre premier p, de hauteur ln p, et d'autres pour ses puissances. C'est exactement la définition d'un quasi-cristal que Freeman Dyson a proposée en 2009 : ordonné sans être périodique, comme les cristaux de Shechtman (prix Nobel de chimie 2011).

Ce que ça éclaire : pour une courbe donnée, tout se répète, donc vérifier une seule « maille » de quelques zéros suffit. Le tour de force de Weil a été de le démontrer pour toutes les courbes à la fois. Pour ζ, les fréquences ln 2, ln 3, ln 5… sont incommensurables : il n'y a pas de maille à vérifier. C'est le mur de l'infini, vu par un cristallographe.

Dyson proposait justement de classer tous les quasi-cristaux à une dimension, en espérant y retrouver les zéros de ζ, ce qui démontrerait l'hypothèse. Il jugeait lui-même ce programme très difficile. Ces « quasi-cristaux de Fourier » sont aujourd'hui un sujet de recherche actif. Le carnet refait cette figure (bonus 2).

## π, le nombre d'or et 1 + √2

![π sort du produit sur tous les premiers ; le nombre d'or est une somme de Gauss ; les sommes de Gauss restent à l'échelle √p](pi_or_argent.png)

- **π sort de tous les nombres premiers à la fois.** Le produit de (1 − 1/p²) sur tous les premiers vaut exactement 6/π² ≈ 0,6079. C'est aussi la probabilité que deux entiers pris au hasard n'aient aucun diviseur commun ; jusqu'à un million, on trouve 0,607927 par les deux calculs. π est aussi dans la symétrie miroir de ζ, où il joue le rôle d'un « nombre premier à l'infini ». Dans l'expérience de Weil, avec x = 2, ce premier à l'infini agit seul et donne déjà γ₁ à 0,2 près. Enfin, les zéros se comptent en demi-tours d'une phase qui tourne.
- **Le nombre d'or et 1 + √2 sont des nombres de polygones.** φ = 2 cos(π/5) vient du pentagone, 1 + √2 = 1/tan(π/8) de l'octogone, 2 + √3 = 1/tan(π/12) du dodécagone. Ils apparaissent dans ζ par les facteurs des premiers 5, 2 et 3 : sur la droite critique, le rapport entre leurs valeurs extrêmes vaut φ², (1 + √2)² et 2 + √3.
- **Le lien le plus profond : √5 est une « somme de Gauss ».** En additionnant les sommets du pentagone dans l'ordre a² modulo 5, on passe par φ à mi-chemin et on arrive pile à √5. Pour chaque nombre premier p, ces sommes ont une taille exactement √p (Gauss ; vérifié ici pour les 429 premiers impairs sous 3 000), et les sommes cubiques restent sous 2√p (Weil). C'est l'hypothèse de Riemann dans le monde des nombres modulo p, déjà démontrée.

Pour ζ elle-même, on ne connaît aucun lien entre ces nombres et la position des zéros : π vient des rotations et du premier à l'infini, et le nombre d'or et 1 + √2 apparaissent parce que √5 et √2 y sont. Le carnet refait ces calculs (bonus 3).

## Le photon : aucune onde ne vieillit

![Sur la droite, l'onde d'un zéro divisée par √x tourne sur un cercle ; hors de la droite, elle part en spirale](photon_ondes.png)

Pour un photon, le temps ne s'écoule pas : son « temps propre » reste nul. On retrouve une image proche avec les zéros. Divisée par √x, la croissance commune à toutes les ondes, l'onde d'un zéro situé sur la droite critique ne grandit ni ne s'éteint : elle ne fait que tourner, sur un cercle. Si un zéro quittait la droite, il viendrait avec un jumeau symétrique : l'onde de l'un enflerait comme x^(σ − ½), celle de l'autre s'éteindrait.

L'hypothèse de Riemann revient donc à dire qu'aucune onde ne vieillit. C'est le langage de l'idée de Hilbert et Pólya. En physique quantique, un état d'énergie réelle évolue par pure rotation et reste stable, alors qu'un état d'énergie complexe se désintègre, comme une particule instable. Trouver un système dont les zéros seraient les énergies, toutes réelles, démontrerait l'hypothèse.

Berry et Keating ont remarqué que le « temps » de ces ondes, ln x, est celui des changements d'échelle, engendrés par le hamiltonien classique H = xp. Les opérateurs de Connes, Consani et Moscovici sont construits pour que leurs notes ne vieillissent pas. Personne n'a encore trouvé le bon. Le carnet refait cette figure (bonus 4).

## Peut-on raisonner par récurrence ?

L'idée est tentante : si c'est vrai sur une partie, des « harmoniques » et une symétrie suffiraient-elles à le rendre vrai jusqu'à l'infini ? C'est exactement ainsi qu'on a démontré l'hypothèse pour les courbes. Pour ζ, la même idée bute sur trois obstacles, vérifiés ici par le calcul.

### Pour les courbes, ça marche

![Les 60 premières harmoniques de la courbe restent dans la bande ±2 ; un monde imaginaire décalé de 1 % ne se distingue du vrai qu'après m = 60](recurrence_courbe.png)

La courbe y² = x³ + x + 1 se compte sur les corps à 5, 25, 125… éléments : ce sont ses « harmoniques » m = 1, 2, 3… Elle y a 5ᵐ + 1 − (αᵐ + βᵐ) points : deux nombres seulement, α et β, pilotent une infinité d'harmoniques. En comptant les points un par un, on trouve 9, 27 et 108, exactement ce que prévoient α et β. La preuve tient en trois temps :

1. **Une borne pour toutes les harmoniques à la fois.** L'écart reste sous C·5^(m/2) pour tout m (Weil, 1948 ; méthode élémentaire de Stepanov et Bombieri, 1969–1973). Elle est démontrée par l'algèbre, pas vérifiée cas par cas.
2. **L'amplification.** Si |α| dépassait √5, même de 1 %, αᵐ finirait par dépasser n'importe quelle borne de ce type. Donc |α| ≤ √5.
3. **La symétrie α ↔ 5/α** (l'équation fonctionnelle) donne l'inverse, |α| ≥ √5. Donc |α| = √5 : les zéros sont sur la droite.

Même ici, vérifier une partie ne suffit pas : un monde imaginaire décalé de 1 % reste indiscernable du vrai jusqu'à m = 60 (3,6 contre 2). C'est la borne démontrée pour toutes les harmoniques d'un coup qui fait la preuve.

### Pour ζ, trois obstacles

**Pas d'harmoniques communes.** Chaque nombre premier a les siennes (p, p², p³…, le cristal de la section « Cristal ou quasi-cristal »), mais ζ en mélange une infinité, et ln 2, ln 3, ln 5… n'ont aucune note commune. Il n'y a pas de liste finie de « α », et les zéros n'ont pas de période. Pour la courbe, ils se répètent tous les 3,904 en hauteur.

**La symétrie ne suffit pas.**

![En haut, les 82 zéros de ζ sous la hauteur 205, tous sur la droite ; en bas, la fonction de Davenport–Heilbronn : 125 zéros sur la droite et 8 en dehors](symetrie_davenport.png)

La fonction de Davenport et Heilbronn, f(s) = 1 + τ/2ˢ − τ/3ˢ − 1/4ˢ + 1/6ˢ + … avec τ ≈ 0,284, a exactement la symétrie de ζ : l'équation Λ(s) = Λ(1 − s) est vérifiée ici à 10⁻¹³ près. Sous la hauteur 205, elle a 133 zéros : 125 sur la droite et 8 en dehors, par paires symétriques, dont 0,808517 + 85,699348 i. Ce sont ceux que Spira avait trouvés en 1994, et on sait qu'il y en a une infinité. Sa seule différence avec ζ : pas de produit d'Euler, puisque a(6) = 1 alors que a(2) × a(3) = −0,08. Une preuve doit donc utiliser la règle de multiplication des nombres premiers.

**« Vrai sur une partie » ne suffit pas.**

![L(x)/√x reste sous 0 jusqu'à 906 150 256, puis passe au-dessus ; M(x)/√x reste loin de ±1](vrai_puis_faux.png)

On a passé au crible tous les entiers jusqu'à un milliard :

- **Pólya (1919)** affirme L(x) ≤ 0 pour tout x ≥ 2. C'est vrai pour tous les n de 2 à 906 150 256. En n = 906 150 257 = 10 039 × 90 263, L vaut +1 : la conjecture est fausse (Tanaka, 1980). L est positif 305 426 fois, par moments, jusqu'à 906 488 079 (maximum 829), puis ne dépasse plus 0, au moins jusqu'au milliard ; plus loin, il repasse au-dessus de 0 une infinité de fois (Borwein, Ferguson et Mossinghoff, 2008). Un énoncé « pour tout » tombe avec un seul contre-exemple : « fausse » ne veut pas dire « fausse pour tous les nombres suivants ». Si Pólya avait eu raison, l'hypothèse de Riemann aurait été vraie.
- **Mertens (1897)** affirme |M(x)| < √x. Entre 10⁵ et 10⁹, |M(x)|/√x ne dépasse pas 0,47. C'est pourtant faux (Odlyzko et te Riele, 1985). Personne n'a jamais vu de contre-exemple : le premier se trouve quelque part avant e^(1,96·10¹⁹).
- **π(x) < li(x)** est vérifié jusqu'à 10¹⁹ (Büthe, 2018), et faux avant 1,3971·10³¹⁶.

**Vérifie toi-même.** La page [`polya.html`](https://geremiaa.github.io/Riemann_Other_Ways/exploration/polya.html) refait tout le calcul de Pólya dans le navigateur, sur ton propre appareil : une demi-minute environ sur un ordinateur, un peu plus sur un téléphone (sans GitHub Pages, télécharge [`polya.html`](polya.html) et ouvre-le dans ton navigateur). Elle utilise une autre méthode que les programmes Python du dossier [`calculs/`](calculs/), et retrouve les mêmes nombres.

### La taille, pas le signe

L'hypothèse de Riemann n'est pas touchée par ce contre-exemple : Pólya en demandait plus qu'elle. Mais la bonne version de Pólya existe déjà, et elle est équivalente à l'hypothèse de Riemann. Il ne faut pas exiger que L(x) reste négatif, seulement que L(x) reste de la taille de √x, à peine plus : |L(x)| ≤ x^(½ + ε) pour tout ε > 0, dès que x est assez grand. Pólya demandait un signe ; Riemann ne demande qu'une taille. Jusqu'au milliard, |L(x)|/√x ne dépasse pas 1,36, ce qui colle.

Ce n'est pas une découverte : c'est un résultat classique. Littlewood l'a montré pour la fonction de Mertens M(x), et le même raisonnement vaut pour L(x), parce que Σ λ(n)/nˢ = ζ(2s)/ζ(s).

### Pourquoi 906 millions ? Les ondes des zéros

![L(x)/√x reconstruit par les ondes des 150 premiers zéros : les deux courbes se superposent ; vers 906 millions, les ondes poussent ensemble](pourquoi_906.png)

906 150 257 = 10 039 × 90 263 n'a rien de spécial : il a deux facteurs premiers, comme beaucoup d'autres nombres. Ce qui compte, c'est le moment où il arrive : juste avant, L valait 0. Pourquoi la somme est-elle remontée jusque-là ?

L(x)/√x vaut, à peu près, 1/ζ(½) ≈ −0,68 plus une onde par zéro de ζ : l'onde du zéro ρ = ½ + iγ est 2 Re[ζ(2ρ)/(ρ ζ′(ρ)) · xⁱᵞ]. Le −0,68 tire la courbe vers le bas en permanence. Avec les 150 premiers zéros, la somme des ondes se superpose presque à la vraie courbe (corrélation 0,994). Vers 906 millions, la première onde est presque à son sommet et 8 des 10 premières poussent dans le même sens. Il y a eu deux presque-accords avant : vers 10,4 millions (L/√x = −0,06) et vers 91 millions (−0,13), sans franchir 0.

### La signature des zéros : prédire où ça repasse

![Somme des ondes des 4 520 premiers zéros, de 10⁶ à 10²⁰ : pics à 906 millions, 3,5·10¹⁴ et 2,3·10¹⁹](signature_zeros.png)

On peut retourner l'idée. Sans compter un seul entier, on cherche où la somme des ondes est la plus haute. Avec les 4 520 zéros sous la hauteur 5 000, lissés comme le font Borwein, Ferguson et Mossinghoff :

- **906 millions** ressort : c'est le contre-exemple de Tanaka ;
- **3,51 à 3,53·10¹⁴** aussi : c'est là que ces trois auteurs ont trouvé L(x) > 0 en 2008, avec un maximum de 1 160 327 en n = 351 753 358 289 465 ;
- une **troisième région** apparaît, plus haute encore, vers **x ≈ 2,317 à 2,324·10¹⁹**.

**C'est une prédiction, pas un résultat.** La somme des ondes n'est qu'une approximation : elle suppose l'hypothèse de Riemann et n'utilise qu'une partie des zéros. Pour vérifier, il faudrait calculer L(x) exactement vers 2,3·10¹⁹, bien au-delà de ce qu'on peut faire ici. Nous ne l'avons trouvée dans aucune des publications consultées, mais la méthode date de Haselgrove (1958) et des spécialistes l'ont peut-être déjà vue.

Les pics ne décroissent pas : 0,028 à 906 millions, 0,062 à 3,5·10¹⁴. On sait que L(x) dépasse 0,0618·√x une infinité de fois. Trouver où les ondes s'alignent est un problème d'approximation simultanée (Dirichlet, Kronecker) ; c'est avec l'algorithme LLL, qui résout ce genre de problème, qu'Odlyzko et te Riele ont réfuté la conjecture de Mertens en 1985. Programme : [`calculs/signature_zeros.py`](calculs/signature_zeros.py).

### La course des nombres premiers : la méthode marche

![Course 4k + 1 contre 4k + 3 : la somme des ondes des zéros de L(s, χ₄) passe au-dessus de 0 à chaque renversement connu](course_zeros.png)

Pour tester la méthode là où l'on peut tout vérifier, on l'applique à une autre course : les nombres premiers de la forme 4k + 3 contre ceux de la forme 4k + 1. Les 4k + 3 mènent presque toujours (c'est le biais de Tchebychev). En comptant jusqu'au milliard, les 4k + 1 ne passent devant que quatre fois : en 26 861, de 616 841 à 633 797, de 12 306 137 à 12 382 313 et de 951 784 481 à 952 223 473.

Cette course est pilotée par les zéros d'une autre fonction, L(s, χ₄) = 1 − 1/3ˢ + 1/5ˢ − 1/7ˢ + … On en a calculé 5 623, tous ceux sous la hauteur 5 000 (le décompte est confirmé par le principe de l'argument). Avec ces seuls zéros, la somme des ondes passe au-dessus de 0 dans les régions connues : 26 861, vers 623 000, vers 12,37 millions, puis 6,3·10⁹, 1,87·10¹⁰ et 1,49·10¹². Elle annonce aussi 9,32·10¹², comme Bays et Hudson en 2000 avec 12 000 zéros. Le renversement de 952 millions, très bref, apparaît comme un pic juste sous 0. Jusqu'à 2·10¹⁰, où tout a été compté, il n'y a aucune fausse alerte.

**Un test plus dur : la course modulo 3.** Les nombres premiers de la forme 3k + 2 mènent sur les 3k + 1 jusqu'à 608 981 813 029, le premier renversement, trouvé par Bays et Hudson. On a calculé les 5 393 zéros de L(s, χ₃) = 1 − 1/2ˢ + 1/4ˢ − 1/5ˢ + 1/7ˢ − … sous la hauteur 5 000, sans compter un seul nombre premier au-delà du milliard. Entre 10⁴ et 10¹⁴, la somme des ondes n'a que deux sommets qui touchent presque 0 : vers 6,09·10¹¹, exactement au premier renversement, et vers 6,15·10¹². Lissée, elle reste juste sous 0 (−0,05 et −0,02) ; sans lissage, elle franchit 0 en 6,09·10¹¹, à 0,03 % du vrai renversement. Avec seulement 823 zéros, le plus haut sommet sur ces dix ordres de grandeur tombe déjà à 6,10·10¹¹. La région 6,15·10¹² est une prédiction : nous ne l'avons trouvée dans aucune source.

![Course modulo 3 : la somme des ondes des zéros de L(s, χ₃) touche presque 0 au premier renversement, 608 981 813 029, et vers 6,15·10¹²](course_mod3.png)

Ce test ne démontre pas la prédiction faite pour Pólya vers 2,3·10¹⁹. Il montre seulement que la méthode est fiable quand on lui donne assez de zéros. Programme, pour les deux courses : [`calculs/course_zeros.py`](calculs/course_zeros.py).

### Ce qu'on peut en tirer

- **La récurrence de Weil.** Appelons P(x) l'énoncé « l'énergie de Weil est positive pour toutes les ondes vivant entre 1/√x et √x ». L'hypothèse revient à « P(x) pour tout x ». Le premier cas, où aucun nombre premier n'entre dans la fenêtre, est démontré (Connes et Consani, 2020) ; on l'a vérifié numériquement jusqu'à x = 31, avec 60 ondes de base. Il manque le pas de récurrence : montrer qu'un nouveau nombre premier ne casse pas la positivité. Personne ne sait le faire, et la marge fond, de 5·10⁻⁴ à 2·10⁻⁹⁹ (voir le tableau plus haut).
- **Une récurrence « fini + infini » existe déjà.** Pour la constante de de Bruijn–Newman Λ, Polymath15 a montré Λ ≤ 0,22 en 2019, avec un calcul fini, un argument pour l'infini et une « barrière » entre les deux ; le record est 0,2 (Platt et Trudgian, 2021). L'hypothèse revient à Λ = 0, mais la méthode ne peut pas atteindre 0 : elle a besoin de la marge que donne la chaleur quand t > 0.
- **Les harmoniques qui manquent.** C'est le programme d'Alain Connes. Une sorte de Frobenius continu existe (les dilatations, où chaque nombre premier apparaît comme une boucle de longueur ln p), la symétrie aussi ; il manque la borne pour toutes les harmoniques, c'est-à-dire une positivité.
- **Un filtre contre les fausses preuves.** Si un raisonnement marcherait aussi pour Davenport–Heilbronn, ou s'il repose sur « vrai jusqu'à N », il est faux.

## Quel théorème faudrait-il démontrer ?

Ces calculs refont, avec nos propres programmes, ce que les spécialistes ont fait (Haselgrove, Bays et Hudson, Borwein, Ferguson et Mossinghoff). Ils apprennent à lire les zéros ; ils ne démontrent rien. Pour avancer, il faut un raisonnement. Là où une « hypothèse de Riemann » a été démontrée, voici l'ingrédient qui a fait la preuve :

- **Les courbes modulo p (Weil, 1948 ; Deligne, 1974).** Une positivité géométrique sur la surface « courbe × courbe ». Pour ζ, il faudrait la même positivité sur une surface « entiers × entiers » qu'on ne sait pas construire : c'est le programme de Connes et Consani, et c'est notre « récurrence de Weil ».
- **Les surfaces hyperboliques (Selberg, 1956).** Les zéros de la fonction zêta de Selberg sont les fréquences propres du laplacien, un opérateur autoadjoint ; ils sont donc sur la droite, à un nombre fini d'exceptions près. C'est l'idée de Hilbert et Pólya, réalisée. Pour ζ, il faudrait trouver l'opérateur.
- **Les graphes (Ihara, Lubotzky–Phillips–Sarnak, Marcus–Spielman–Srivastava).** Un graphe régulier est « de Ramanujan » si et seulement si sa fonction zêta d'Ihara vérifie l'hypothèse de Riemann. En 2013, Marcus, Spielman et Srivastava ont montré qu'il en existe de tous les degrés, avec une méthode nouvelle : des familles de polynômes « entrelacés », dont une moyenne a toutes ses racines réelles.
- **Les aimants (Lee et Yang, 1952).** Les zéros de la fonction de partition d'un aimant d'Ising ferromagnétique sont tous sur un cercle. La preuve est une récurrence : on ajoute les spins un par un, la propriété « aucun zéro à l'intérieur du cercle » se transmet, et la symétrie z ↔ 1/z place les zéros sur le cercle. C'est exactement l'idée « vrai sur une partie, récurrence, symétrie ». Pour ζ, personne n'a trouvé comment construire ξ pièce par pièce en gardant cette propriété.
- **Les polynômes de Jensen (Pólya, 1927).** L'hypothèse équivaut à : une suite infinie de polynômes explicites, tirés des coefficients de ξ, n'ont que des racines réelles. Griffin, Ono, Rolen et Zagier (2019) l'ont démontré pour chaque degré à partir d'un certain rang, et pour tous les rangs jusqu'au degré 8.

Il n'existe pas de « petit lemme » connu qui suffirait : chaque reformulation connue est équivalente à l'hypothèse, donc aussi difficile. Mais certaines se découpent en marches, et chaque marche serait un vrai théorème :

1. **La marche suivante de Weil.** La positivité de Weil est démontrée quand aucun nombre premier n'entre dans la fenêtre (Connes et Consani, 2020). La démontrer pour une fenêtre un peu plus grande, quand le nombre premier 2 y entre, serait la première marche de la récurrence. Nos calculs la vérifient numériquement jusqu'à x = 31, et montrent qu'elle ne pourra pas venir de la seule partie archimédienne (voir « La première marche, vue de près » et « La première marche, énoncé précis »).
2. **Des polynômes de Jensen de degré plus élevé, pour tous les rangs.** Chaque degré de plus est un théorème ; tous les degrés ensemble sont l'hypothèse de Riemann.
3. **Une récurrence à la Lee et Yang.** Trouver une façon d'ajouter les nombres premiers un par un qui préserve « pas de zéro d'un côté de la droite ». C'est la plus proche de l'idée « vrai sur une partie, donc vrai partout », et la plus ouverte.

### La première marche, vue de près

![Quand le nombre premier 2 entre : sans les nombres premiers, la positivité casse vers x ≈ 2,28 ; avec eux, elle tient par une compensation presque parfaite](weil_entree_2.png)

On a regardé la forme de Weil au moment précis où le nombre 2 entre dans la fenêtre (x juste au-dessus de 2), en séparant la partie sans nombres premiers (les pôles et la partie archimédienne) et la partie des nombres premiers.

- **Sans les nombres premiers, la positivité casse vers x ≈ 2,28.** Si l'on retire les nombres premiers, la forme reste positive un peu au-delà de 2, puis devient négative : sa valeur la plus basse vaut −0,04 à x = 3 et −0,16 à x = 4 (avec 20 ondes). Le point de bascule se stabilise quand on ajoute des ondes : 2,30, 2,29, 2,28 et 2,28 avec 12, 20, 30 et 40 ondes. Dans ces directions, c'est le nombre 2, puis 3, puis 4 = 2², qui rattrape ce qui manque.
- **Avec eux, elle tient de justesse.** Dans la direction la plus basse, les deux parties sont de taille 0,01 à 0,03 et se compensent presque exactement : ce qui reste vaut 3·10⁻⁸ à x = 3 et 10⁻¹⁵ vers x = 4,6 (calcul en 60 chiffres).

Ce que cela dit du théorème à démontrer : la marge n'est pas un stock que chaque nombre premier entamerait un peu, c'est un équilibre entre deux grands termes, qui se refait à chaque nombre premier. Une preuve de la première marche ne peut donc pas dire « la partie archimédienne est positive et le nombre 2 est petit » : au-delà de x ≈ 2,28, la partie archimédienne seule est négative. Il faudra un argument où le nombre 2 aide activement. Les spécialistes le savent peut-être ; nous ne l'avons pas trouvé écrit sous cette forme. Programme : [`calculs/weil_entree_2.py`](calculs/weil_entree_2.py).

### La première marche, énoncé précis

Entre x = 2 et x = 3, seul le nombre premier 2 est dans la fenêtre. La première marche de la récurrence de Weil dit alors : pour toute onde paire φ vivant entre 1/√x et √x,

> 2 φ̂(i/2)² − ln π · ∫ φ² + (1/π) ∫₀^∞ φ̂(r)² Re ψ(¼ + ir/2) dr  ≥  √2 · ln 2 · ∫ φ(t) φ(t + ln 2) dt,

avec φ̂(r) = ∫ φ(t) e^(irt) dt, et ψ la dérivée logarithmique de la fonction Γ. À gauche, tout ce qui ne dépend pas des nombres premiers ; à droite, le terme du nombre 2, avec son vrai poids 2 ln 2 / √2 ≈ 0,980258.

![Les poids du nombre 2 qui gardent la positivité, de x = 2 à x = 3 : la fenêtre se referme autour du vrai poids](poids_du_2.png)

On a multiplié le terme de droite par un poids c, et cherché pour quels c l'inégalité reste vraie. Juste après x = 2, presque tout passe. À partir de x ≈ 2,28, il faut c > 0 : le nombre 2 devient nécessaire. Puis la fenêtre se referme autour du vrai poids, c = 1 : à x = 3, elle va de 0,998 à 1,0000035 (avec 20 ondes ; 1,0000034 avec 40), soit un poids réel compris entre 0,9783 et 0,98026. Les bornes bougent à peine quand on ajoute des ondes, et elles ont été contrôlées en 60 chiffres avec un second programme.

Ce que cela dit : une preuve de la première marche doit être assez fine pour « voir » le poids du nombre 2 au sixième chiffre près ; aucune inégalité grossière n'y suffira. C'est un constat sur un nombre fini d'ondes, pas une preuve, mais il mesure la difficulté de cette marche : elle est déjà très délicate. Programme : [`calculs/poids_du_2.py`](calculs/poids_du_2.py).

### Quand 3 entre à son tour

![Marges des poids de 2 et de 3, de x = 2 à x = 4 : chaque nombre premier entre libre, devient nécessaire, puis son poids se verrouille](poids_2_et_3.png)

On a refait la même chose entre x = 3 et x = 4, où la fenêtre contient les nombres premiers 2 et 3. Pour chacun, on cherche la marge dont dispose son poids, l'autre restant à son vrai poids (calcul en 80 chiffres).

- **Le même scénario se répète.** Le nombre 3 entre libre (à x = 3,1, tout poids entre −19,5 et 1,2 convient), devient nécessaire vers x ≈ 3,18, puis sa marge se referme : à x = 4, son poids est fixé entre 0,99998 et 1 + 4·10⁻⁸.
- **Pendant ce temps, le poids du 2 se verrouille encore.** Sa marge vers le haut passe de 3,5·10⁻⁶ à x = 3 à 3·10⁻¹¹ à x = 4. À x = 4, le poids du 2 est environ 1 400 fois plus contraint que celui du 3.
- **Les marges sont stables** quand on ajoute des ondes : à x = 4, la marge vers le haut du 2 vaut 3,7·10⁻¹¹, 3,0·10⁻¹¹ et 2,7·10⁻¹¹ avec 12, 20 et 30 ondes.

Ce que cela suggère : plus la fenêtre s'élargit, plus la positivité « connaît » le poids exact de chaque nombre premier, et d'autant mieux que ce nombre premier est entré tôt. C'est l'écho, du côté de la positivité, de ce qu'on a vu avec les ondes : nombres premiers et zéros se déterminent mutuellement. Ce n'est qu'un constat numérique avec 20 à 30 ondes, pas un théorème. Programmes : [`calculs/poids_2_et_3.py`](calculs/poids_2_et_3.py), avec le moteur en haute précision [`calculs/weil_hp.py`](calculs/weil_hp.py).

### La cascade, nombre par nombre

![La cascade : chaque puissance de premier entre libre, devient nécessaire, puis son poids se verrouille, d'autant plus qu'elle est entrée tôt](cascade_weil.png)

On a continué au-delà de 3, pour les 26 puissances de nombres premiers jusqu'à 64 : 2, 3, 4 = 2², 5, 7, 8 = 2³, 9 = 3², 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 43, 47, 49, 53, 59 et 61 (20 ondes, calcul en 200 chiffres). Pour chacune, on a cherché à partir de quand elle devient nécessaire, puis, de x = 2,5 à x = 64, de combien son poids peut bouger, les autres restant à leur vrai poids : 367 cas en tout.

- **Le même scénario pour tous.** Chaque nombre entre libre, devient vite nécessaire, puis se verrouille. Il devient nécessaire à x = 2,29 pour 2 ; 3,18 pour 3 ; 4,19 pour 4 ; 5,14 pour 5 ; 7,11 pour 7 ; 13,14 pour 13 ; 31,31 pour 31 ; 61,60 pour 61. La période de liberté passe de 14 % au-dessus de n pour le nombre 2 à environ 1 % à partir de 17.
- **Plus un nombre est entré tôt, plus il est verrouillé.** À chaque x, l'ordre des marges est exactement l'ordre d'entrée. À x = 64, le poids du 2 ne peut plus monter que de moins de 10⁻⁵⁶, celui du 61, entré juste avant, de moins de 10⁻⁷.
- **C'est toujours « trop » qui casse en premier.** Dans les 367 cas, la marge vers le haut est la plus fine, de 1,7 à 5,5 ordres de grandeur.
- **Une loi simple donne la marge.** Notons φ₁ l'onde d'énergie la plus petite dans la fenêtre, et λ₁ cette énergie (la « fragilité » de l'ensemble, en tirets sur la figure). La marge vers le haut du nombre n est le rapport de deux nombres calculés sur φ₁ : son énergie de Weil, divisée par le terme du nombre n, (2 ln p / √n) ∫ φ₁(t) φ₁(t + ln n) dt. Entre cette loi et la mesure, l'écart médian est de 0,7 % ; au pire, un facteur 2,7, pour un nombre qui vient d'entrer.

**Pourquoi ?** L'onde la plus fragile φ₁ est une simple bosse : positive partout dans la fenêtre (vérifié en 200 chiffres), centrée en t = 0, large d'environ 0,5 à 0,65 à mi-hauteur, quelle que soit la fenêtre (figure, en haut à droite). C'est « la meilleure onde » du début de cette page : son énergie, calculée avec les nombres premiers, est presque nulle, et si l'hypothèse est vraie, cela veut dire qu'elle se tait presque exactement à chaque zéro de ζ. Pour cette bosse, la partie archimédienne et les nombres premiers se compensent donc presque parfaitement. Comme elle est positive, l'intégrale ∫ φ₁(t) φ₁(t + ln n) dt l'est aussi, et chaque nombre premier compte en négatif : en ajouter, même très peu, fait passer l'énergie sous zéro. Plus n est petit, plus la bosse décalée de ln n se recouvre elle-même, plus n pèse lourd dans l'équilibre, et plus il est verrouillé.

**Les vraies marges sont encore plus fines.** Les 20 ondes de base sont aussi les 20 premières de la famille de 28 : en ajoutant des ondes, les marges et les périodes de liberté ne peuvent que rétrécir. Avec 28 ondes, à x = 64, la marge du 2 passe de 10⁻⁵⁶ à 10⁻⁷², et la période de liberté de 31 passe de 1 % à 0,6 % ; l'ordre, le signe et la loi restent les mêmes (écart médian 0,6 %). Avec 60 ondes, λ₁ vaut déjà 2·10⁻⁹⁹ à x = 31 (tableau du début). Nos chiffres sont donc des bornes larges, et nous ne savons pas si, avec toutes les ondes, la période de liberté tend vers zéro. Programme : [`calculs/cascade_weil.py`](calculs/cascade_weil.py).

## Russell, les ensembles et les jeux

Le paradoxe de Russell (très bien expliqué par Jeffrey Kaplan dans sa vidéo *Russell's Paradox*) vient d'une règle trop généreuse : « pour toute collection imaginable, il existe un ensemble ». Appliquée à R = {x : x ne se contient pas}, elle fait que R se contient si et seulement s'il ne se contient pas. On s'en est sorti en restreignant la règle (on ne découpe un ensemble que dans un ensemble déjà là) ou en empilant des niveaux (les types de Russell).

Un paradoxe sert à démontrer qu'une chose n'existe pas. Or l'hypothèse de Riemann est un énoncé d'inexistence : aucun zéro hors de la droite. Une preuve « à la Russell » supposerait un tel zéro, fabriquerait avec lui un objet qui parle de lui-même, et en tirerait une contradiction. Ces objets, on sait les fabriquer ; ce qui manque, c'est la « règle n° 1 » de ζ, la loi que le zéro fautif violerait.

| Russell | Riemann |
|---|---|
| Règle n° 1 : toute collection est un ensemble | La loi de ζ, encore inconnue (produit d'Euler, symétrie, positivité ?) |
| R = {x : x ∉ x} | Un zéro hors de la droite, qui n'est pas son propre reflet |
| R ∈ R ? | ζ s'imite-t-elle elle-même ? |
| La sortie : empiler des niveaux (les types) | Les fenêtres de Weil, où les nombres premiers entrent un par un |

### ζ s'imite-t-elle elle-même ?

![ζ s'imite elle-même sur un petit disque de la bande ; Davenport–Heilbronn s'imite autour de son zéro hors de la droite et le recopie 15 fois](auto_imitation.png)

- **Voronin (1975)** : dans la bande ½ < Re s < 1, ζ imite n'importe quelle fonction qui ne s'annule pas. En montant assez haut, on trouve un morceau de ζ qui lui ressemble autant qu'on veut.
- **Bagchi (1981)** : l'hypothèse de Riemann équivaut à « ζ s'imite elle-même », c'est-à-dire ζ(s + ih) ≈ ζ(s) sur n'importe quel disque de la bande, pour une proportion positive de décalages h. C'est la question « x ∈ x ? » posée à ζ.
- **Le cas autoréférent est le seul qui résiste.** On a démontré que ζ à la hauteur d·h ressemble à ζ à la hauteur h pour tout rapport d irrationnel (Nakamura, Pańkowski, Garunkštis). Le cas d = 0, où ζ doit imiter une copie fixe d'elle-même, est l'hypothèse.

**Le calcul.** On cherche des décalages h qui alignent les phases h·ln p des petits nombres premiers : alors p^(−ih) ≈ 1, et le produit d'Euler de ζ(s + ih) ressemble à celui de ζ(s). On trie ces décalages avec le produit d'Euler jusqu'à 20 000, puis on calcule ζ exactement (Euler–Maclaurin).

- **ζ** : avec h = 3 341 346,511, ζ(s + ih) reproduit ζ(s) à 3,4 % près sur un disque de rayon 0,08 autour de 0,85 + 20i. La ressemblance est locale : un peu plus loin, les deux fonctions divergent, et une meilleure copie demanderait de monter beaucoup plus haut.
- **Davenport–Heilbronn** (même symétrie que ζ, pas de produit d'Euler) s'imite aussi autour de son zéro hors de la droite, 0,8085 + 85,6993i. Et s'imiter autour d'un zéro, c'est le recopier : pour 15 décalages h entre 10⁵ et 10⁷, le disque décalé contient un nouveau zéro hors de la droite, de partie réelle 0,78 à 0,82 (par exemple 0,817324 + 6 454 393,548458i). Le théorème de Rouché le garantit, vérifié sur 64 points du cercle.

**Ce que ça montre.** Si ζ avait un zéro hors de la droite et s'imitait autour de lui, elle le recopierait sans cesse, comme Davenport–Heilbronn : au moins de l'ordre de T copies jusqu'à la hauteur T. Or le produit d'Euler l'interdit : jusqu'à la hauteur T, ζ a beaucoup moins de T zéros à droite de n'importe quelle droite Re s = σ > ½ (théorèmes de densité). Donc « ζ s'imite partout » entraîne l'hypothèse : c'est le sens facile du théorème de Bagchi, et il passe par le produit d'Euler, exactement comme le garde-fou de Davenport–Heilbronn l'exige. Le sens difficile, montrer que ζ s'imite partout sans supposer l'hypothèse, reste entier. Programme : [`calculs/auto_imitation.py`](calculs/auto_imitation.py).

### Six autres pistes

- **Le jeu de Weil : les nombres premiers, seule stratégie gagnante.** L'Attaquant choisit une onde, le Défenseur choisit les poids des nombres premiers ; l'Attaquant gagne si l'énergie de Weil devient négative. Notre cascade, c'est ce jeu joué fenêtre par fenêtre, et la bosse est la meilleure attaque. Un petit raisonnement, à faire relire par un spécialiste : si l'hypothèse est vraie, les vrais poids sont la seule stratégie gagnante. Les zéros forment une somme de pics positifs ; changer le poids de quelques puissances de premiers, même de 10⁻¹⁰⁰, y ajoute une oscillation de moyenne nulle, qui devient négative entre deux zéros, et la positivité tombe (théorème de Bochner). Ce qui manque, c'est l'existence d'un gagnant : von Neumann et Nash garantissent un équilibre, pas que sa valeur soit positive.
- **Le casino de Möbius.** Un parieur qui mise 1 sur « μ(n) = +1 » à chaque tour gagne M(x) ; l'hypothèse dit que ce gain ne dépasse √x que de très peu (d'un facteur x^ε). L'hypothèse généralisée dit la même chose pour les parieurs périodiques, et la conjecture de Sarnak (2010), plus faiblement, pour tout parieur « simple ». Le parieur qui lit μ gagne tout : une classe de parieurs sans limite rejoue la règle n° 1. La théorie du hasard a dû la restreindre aux parieurs calculables (Church, 1940 ; Martin-Löf, 1966), comme ZF restreint la règle n° 1. Piste : monter l'échelle des parieurs (constants, périodiques, phases polynomiales, nilsuites, contre lesquelles Green et Tao ont montré que μ ne se laisse pas prendre) et chercher par le calcul où μ cesse de paraître au hasard.
- **Une phrase finie : si elle est indécidable, elle est vraie.** L'hypothèse équivaut à « une inégalité vérifiable est vraie pour tout entier n » (Lagarias, 2002), donc à « une équation diophantienne n'a pas de solution » (Davis, Matiyasevich, Robinson, 1976), donc à « une machine de Turing ne s'arrête jamais » (5 372 états, Yedidia et Aaronson, 2016 ; 744 annoncés sans preuve publiée). Si elle était fausse, un calcul fini le prouverait ; si elle est indécidable, elle est donc vraie. L'axiome du choix ou l'hypothèse du continu peuvent servir gratuitement : une preuve qui s'en sert se transforme en preuve sans eux. Le castor affairé, le jeu de Radó : BB(5) = 47 176 870 est démontré depuis 2024 ; connaître la valeur pour la machine de l'hypothèse la déciderait, mais c'est hors de portée.
- **La diagonale positive.** Cantor, Russell, Gödel et Turing utilisent la même diagonale pour fabriquer une contradiction (Lawvere, 1969). Pour les courbes, Weil utilise aussi une diagonale, celle de la surface C × C, mais elle y fabrique de la positivité, et c'est la preuve. Pour ζ, il faudrait la diagonale d'une surface « entiers × entiers » : c'est le programme de Connes et Consani, la piste la plus profonde.
- **Les types de Russell sont nos fenêtres.** Russell empile des niveaux ; Weil aussi : au niveau x, seuls les nombres premiers inférieurs à x existent. La réflexion vers le bas marche déjà : si la positivité échoue, elle échoue dans une fenêtre finie. Il faudrait une réflexion vers le haut, « vrai jusqu'au niveau x, donc au suivant ». En théorie des ensembles, les principes de ce genre sont des axiomes qu'on ne démontre pas : c'est une analogie, mais elle montre où est le saut.
- **Un jeu où les nombres premiers gagnent sans qu'on sache comment.** Dans le jeu de Conway (*Sylver coinage*), on nomme à tour de rôle des entiers qui ne sont pas des sommes des précédents ; celui qui dit 1 perd. Hutchings a montré que commencer par un nombre premier ≥ 5 gagne, par un argument non constructif : on sait qu'une stratégie gagnante existe sans la connaître. Ouvrir par 16 reste un problème ouvert. Leçon : une preuve d'existence par l'absurde n'a pas besoin de construire.

### Le casino de Möbius, calculé

![Gains de différents parieurs contre μ(n) jusqu'à 10¹⁰, divisés par √x : tous restent de l'ordre de √x, sauf le tricheur qui lit μ](casino_mobius.png)

On a fait jouer plusieurs parieurs contre la suite μ(n), jusqu'à 10¹⁰ (crible segmenté, 23 minutes de calcul), et jusqu'à 1,7·10⁷ pour les parieurs à phase.

- **Le parieur constant** gagne M(x). De 10⁸ à 10¹⁰, aux points calculés (tous les 10⁷), |M(x)| reste sous 0,56·√x ; on retrouve M(10¹⁰) = −33 722, la valeur connue.
- **Les parieurs périodiques honnêtes**, qui suivent un caractère de Dirichlet fixé d'avance (modulo 3, 4, 5, 8 ou 12), font de même : au plus 0,63·√x. C'est ce que dit l'hypothèse de Riemann généralisée.
- **Le meilleur parieur périodique choisi après coup**, qui connaît déjà les sommes de chaque classe modulo q ≤ 12 : au plus 1,1·√x. Même en trichant sur le choix de la période, il reste à l'échelle √x.
- **Le parieur à phase linéaire**, qui mise e(αn) et choisit le meilleur α après coup : de 2,7 à 3,3·√x entre 2¹⁰ et 2²⁴. C'est un peu plus que les autres, comme pour une suite tirée au hasard, où choisir α après coup fait gagner un facteur de l'ordre de √(ln x).
- **Le tricheur qui lit μ** gagne le nombre d'entiers sans facteur carré, environ 0,61·x : sa courbe s'envole.

Contre tous les parieurs « simples » essayés, μ se comporte comme une pièce honnête à l'échelle √x. Seul le parieur qui se sert de μ elle-même gagne, comme le laissait prévoir le paradoxe de Russell. Ce n'est pas une preuve : ce sont des parieurs particuliers, sur une plage finie. Programme : [`calculs/casino_mobius.py`](calculs/casino_mobius.py).

### Pairs et impairs : ce qui est vrai pour l'un est-il vrai pour l'autre ?

Bonne intuition, à condition de bien choisir la coupure.

- **Premiers pairs et premiers impairs.** Le seul premier pair est 2. Le « zêta » de {2}, 1/(1 − 2^(−s)), a tous ses pôles sur la droite Re s = 0, espacés de 2π/ln 2 ≈ 9,06 : un cristal parfait, avec une « hypothèse de Riemann » vraie et triviale. Il en va de même pour tout ensemble fini de nombres premiers : un produit fini n'a aucun zéro. Le zêta des premiers impairs, (1 − 2^(−s)) ζ(s), a exactement les mêmes zéros que ζ dans la bande : son hypothèse est l'hypothèse tout entière. Les zéros naissent de l'infinité des nombres premiers, pas d'une partie finie ; comme pour Pólya, « vrai pour chaque partie finie » ne passe pas à la limite.
- **Les premiers ≡ 1 et ≡ 3 modulo 4.** Là, l'intuition est juste. Les deux équipes entendent les mêmes notes, les zéros de ζ et ceux de L(s, χ₄), mais l'équipe 3 entend les notes de χ₄ à l'envers, ce qui crée la course calculée plus haut. Si les premiers ≡ 1 suivent leur loi à √x près, c'est que ni ζ ni L(s, χ₄) n'a de zéro hors de la droite, et les premiers ≡ 3 la suivent aussi. La réciproque est vraie, sauf si ζ et L(s, χ₄) partageaient un zéro hors de la droite, ce que personne ne croit mais que personne n'a exclu. L'équivalence dit seulement que les deux moitiés sont aussi difficiles l'une que l'autre.
- **Les nombres à nombre pair ou impair de facteurs premiers.** C'est la version la plus profonde de l'idée. L'hypothèse revient à dire que ces deux ensembles s'équilibrent à √x près : c'est le L(x) de Pólya. Et Selberg a montré que les méthodes de crible ne voient pas la différence entre les deux : pour elles, ce qui est vrai pour l'un est vrai pour l'autre, et c'est précisément pourquoi elles ne peuvent pas atteindre ce genre d'énoncé (le « problème de la parité »). Friedlander et Iwaniec ont franchi cette barrière en 1998 pour les nombres premiers de la forme a² + b⁴, grâce à une structure supplémentaire. Leçon : pour démontrer l'hypothèse, il faut un outil qui casse cette symétrie.

## Copier les démonstrations

Là où une « hypothèse de Riemann » a été démontrée, on peut suivre la démonstration pas à pas et chercher l'étape où sa copie pour ζ casse.

| Démonstration | Son idée | La copie pour ζ | Où elle casse |
|---|---|---|---|
| Weil, courbes (1948) | Sur la surface C × C, une inégalité de géométrie (Castelnuovo), appliquée à la diagonale et au graphe du Frobenius, donne \|N − q − 1\| ≤ 2g√q | Nos matrices de Weil jouent le rôle de C × C, la formule explicite celui du comptage des points (section suivante, refaite sur de vraies courbes) | Le « genre » de ζ est infini : la borne 2g√q ne dit plus rien. Il faudrait la positivité exacte d'une surface « entiers × entiers » |
| Stepanov, Bombieri (1969, 1973) | Un polynôme auxiliaire s'annule très fort en tous les points de la courbe, grâce au Frobenius x ↦ x^q | Une fonction qui s'annulerait très fort en tous les nombres premiers | Les entiers n'ont pas de Frobenius. *Depuis :* la preuve de novembre dit descendre de cette méthode, une chaîne de relèvements y tenant lieu de multiplicité ; et la méthode elle-même est exécutée dans la section « Démontre-la, ou réfute-la » |
| Deligne (1974) | Une borne grossière, valable pour toutes les puissances tensorielles, donne à la limite la borne exacte | Les inégalités de positivité de Mertens, 3 + 4 cos θ + cos 2θ ≥ 0 | Pour ζ, elles n'écartent les zéros que d'une bande collée à Re s = 1, jamais jusqu'à la droite ½ |
| Lee et Yang (1952) | On ajoute les spins un par un sans créer de zéro dans le disque ; la symétrie z ↔ 1/z met les zéros sur le cercle | Avec z_p = p^(−s), le « cercle » \|z_p\| = p^(−½) est exactement la droite critique, et s ↔ 1 − s devient z_p ↦ 1/(p·z_p) | Dans la bande, ζ n'est pas un polynôme en les z_p. Les copies partielles existent : Gonek (2007) construit des approximations par produits d'Euler finis qui vérifient l'hypothèse, sauf peut-être un nombre fini de zéros ; Gonek et Montgomery (2013) montrent que les approximations symétriques Σ_{n≤N} n^(−s) + χ(s) Σ_{n≤N} n^(s−1) ont 100 % de leurs zéros sur la droite. Il manque, là encore, le passage à la limite |
| Polynômes de Jensen (Pólya 1927 ; Griffin, Ono, Rolen, Zagier 2019) | Des polynômes à racines réelles qui approchent ξ | L'hypothèse équivaut à « tous les polynômes de Jensen de ξ ont des racines réelles » | C'est démontré pour chaque degré à partir d'un certain rang ; il faudrait tous les degrés, dès le début |
| de Bruijn, Newman, Polymath15 (1950–2019) | La chaleur rend les zéros réels à partir d'un instant Λ | 0 ≤ Λ ≤ 0,2 | L'hypothèse est Λ = 0 : la marge disparaît |
| Selberg (1956) | Un laplacien autoadjoint : ses fréquences sont forcément réelles | Connes, Consani et Moscovici (2025) : un opérateur autoadjoint fabriqué avec les seuls nombres premiers ≤ x | Deux étapes manquent ; on les a vérifiées par le calcul (ci-dessous) |

### Recopier Weil : la surface C × C, en vrai

![La surface C × C : la diagonale et le graphe du Frobenius se croisent aux points de la courbe ; l'angle entre eux reste réel pour la vraie courbe de genre 10 et devient imaginaire si deux zéros quittent la droite ; la matrice de la surface a 20 directions, puis plus rien ; pour ζ, la même matrice construite avec les nombres premiers a autant de directions que de zéros, sans fin](surface_CxC.png)

Pour les courbes, l'hypothèse de Riemann est un théorème (Weil, 1948). On a refait sa démonstration sur quatre vraies courbes : y² = x³ + x + 1 sur le corps à 5 éléments (genre 1), une courbe de genre 2 sur le corps à 7 éléments, une de genre 6 et une de genre 10 sur le corps à 3 éléments. Un programme en C compte leurs points sur les corps à qⁿ éléments, jusqu'à 14 millions d'éléments.

**La surface.** On multiplie la courbe par elle-même : C × C. On y trace quatre courbes (figure, en haut à gauche) : deux « fibres » f₁ et f₂, la diagonale Δ (les points (x, x)) et le graphe Γₙ du Frobenius puissance n (les points (x, x^(qⁿ))). Tous leurs nombres d'intersection se lisent dans les comptages de points. En particulier, Δ et Γₙ se croisent exactement aux Nₙ points de la courbe sur le corps à qⁿ éléments.

**La géométrie interdit les zéros hors de la droite.** Le théorème de l'indice de Hodge dit qu'une surface n'a qu'une seule direction « positive » ; on l'a vérifié : pour chaque courbe, la matrice 4 × 4 des intersections de f₁, f₂, Δ et Γ₁ a exactement une valeur propre positive. Une fois les fibres mises de côté, la diagonale et les graphes vivent donc dans un monde où l'on peut mesurer des angles. L'inégalité de Cauchy–Schwarz, |cos θ| ≤ 1, appliquée à l'angle entre Δ et Γₙ, s'écrit |Nₙ − qⁿ − 1| ≤ 2g·q^(n/2) : c'est exactement l'hypothèse de Riemann de la courbe. Le paradoxe de Russell avait sa diagonale destructrice ; celle de Weil fabrique de la positivité.

**Ce que donne le calcul.**
- La fonction zêta, tirée des comptages jusqu'à n = g, prédit exactement tous les comptages suivants (jusqu'à n = 9, 8, 15 et 14 selon la courbe), et ses 2g zéros sont sur la droite à 10⁻¹² près.
- L'angle entre la diagonale et chaque graphe est bien réel : |cos θₙ| reste sous 1 pour tout n ≤ 60 (au plus 0,66 pour la courbe de genre 10, figure en haut à droite).
- La matrice des angles entre tous les graphes (la « matrice de Gram », l'énergie de la surface) est positive, et elle n'a que 2g directions. Avec les seuls comptages de points, son rang vaut exactement 2, 4 et 12 pour les courbes de genre 1, 2 et 6. Pour la courbe de genre 10, il vaut 20 avec 61 graphes : chaque graphe ajouté au-delà de 20 n'apporte plus rien (figure, en bas à gauche). C'est la musique de la courbe : 2g notes, toutes de la même force.
- **Un monde imaginaire.** Sur la courbe de genre 10, on fait fusionner deux zéros voisins, puis on les sort de la droite critique, en Re s = 0,53 et 0,47 (puis 0,56 et 0,44). Aucune surface ne peut porter ces nombres : la matrice de Gram prend deux directions négatives dès 16 graphes (15 dans le second cas). L'angle seul, lui, ne devient imaginaire qu'à n = 39 dans le second cas, et pas avant n = 60 dans le premier. Pour voir vite un zéro hors de la droite, il faut toute la surface.

**Et pour ζ ?** On a construit la même matrice avec les nombres premiers. C'est notre matrice de Weil, calculée sans aucun zéro, avec des ondes vivant entre 1/32 et 32. Elle est positive : sa plus petite valeur propre vaut au pire −1,5·10⁻¹¹, ce qui n'est que du bruit de calcul en double précision. Et elle compte les zéros de ζ un par un. Avec des ondes de fréquence au plus 54, elle a 11 grandes directions, et il y a 11 zéros sous 54. Jusqu'à 108, elle a 33 directions pour 33 zéros. Jusqu'à 163, elle en a 60 pour 59 zéros : le soixantième zéro est juste au bord, à 163,03. Pour la courbe de genre 10, le compte s'arrête à 20. Pour ζ, il ne s'arrête jamais (figure, en bas à droite). Cette correspondance découle de la formule explicite : elle était attendue, mais c'est autre chose de la voir sortir des seuls nombres premiers.

**Où ça casse.** La surface de ζ aurait une infinité de directions : un « genre infini ». Pour les courbes, la positivité est un théorème de géométrie, démontré sur de vraies surfaces où tout est de dimension finie. Pour ζ, on l'observe, sans pouvoir la forcer : il faudrait construire la surface « entiers × entiers » et y démontrer un théorème de Hodge. C'est le cœur du programme d'Alain Connes et Caterina Consani.

Rien de tout cela ne démontre l'hypothèse de Riemann : on a refait une preuve qui existe, pour les courbes, et observé pour ζ la positivité qu'il faudrait démontrer.

Programmes : [`calculs/courbes_rapide.c`](calculs/courbes_rapide.c) (le comptage des points sur les corps finis, par tables de logarithmes) et [`calculs/surface_CxC.py`](calculs/surface_CxC.py) ; la matrice de ζ vient de [`calculs/weil_entree_2.py`](calculs/weil_entree_2.py).

### Recopier Selberg : les étapes manquantes, vérifiées

![L'onde la plus fragile tend vers la fonction Φ de Riemann ; les énergies alternent pair, impair, pair, impair ; les ondes propres changent de signe 0, 1, 2, 3 fois](copie_selberg.png)

Connes, Consani et Moscovici suivent le plan de Selberg, puis passent à la limite :

1. On restreint l'énergie de Weil aux ondes vivant entre 1/√x et √x ; seuls les nombres premiers ≤ x interviennent (ce sont nos matrices).
2. On prend l'onde d'énergie la plus petite. **Étape manquante** : ils supposent qu'elle est paire et seule à son niveau (énergie simple), et signalent que c'est à vérifier.
3. Sa transformée de Fourier n'a que des zéros réels : ils le démontrent (sous les hypothèses de l'étape 2), ce sont les fréquences d'un opérateur autoadjoint.
4. **Étape manquante** : quand x grandit, cette transformée tend vers Ξ. C'est observé, pas démontré.
5. Théorème de Hurwitz : une limite de fonctions à zéros réels n'a que des zéros réels. D'où l'hypothèse de Riemann. Ils écrivent qu'une preuve rigoureuse de la convergence l'établirait.

Ce que nos calculs ajoutent :

- **L'étape 2 tient dans toutes nos fenêtres.** De x = 2,5 à x = 64, on a calculé à part les ondes paires et les ondes impaires (20 de chaque, en 220 chiffres ; nos ondes s'annulent aux bords de la fenêtre, les leurs sont un peu différentes). La plus petite énergie est toujours celle d'une onde paire, 119 à 1 485 fois plus basse que la meilleure onde impaire, et elle est seule à son niveau : la suivante est 7 100 à 1,5 million fois plus haute. Le résultat est le même avec 28 ondes de chaque parité (x = 8, 16 et 32). Mieux, les énergies alternent pair, impair, pair, impair, et la k-ième onde change k − 1 fois de signe, comme les modes d'une corde vibrante (théorème de Sturm). C'est cette structure qu'il faudrait démontrer pour obtenir l'étape 2.
- **L'étape 3 vaut aussi pour nos ondes**, construites autrement que les leurs. Avec les suites de Sturm (comptage exact des racines réelles d'un polynôme, en 300 chiffres), tous les zéros de la transformée de Fourier de notre onde la plus fragile sont réels, dans 10 cas sur 10.
- **Étape 4 : la bosse devient la fonction Φ de Riemann.** Ξ est la transformée de Fourier d'une fonction connue depuis Riemann et Pólya, Φ(u) = 2 Σ (2π²n⁴e^(9u/2) − 3πn²e^(5u/2)) e^(−πn²e^(2u)), une bosse positive. Dire que l'approximation tend vers Ξ, c'est dire que l'onde la plus fragile tend vers Φ. C'est ce qu'on voit : l'écart vaut 3,8 % à x = 8, 1,8 % à x = 16 et environ 0,8 % à x = 32 (avec 140 ondes en 560 chiffres ; à x = 32, le résultat bouge encore un peu) : il est à peu près divisé par deux quand x double. Et c'est cette bosse positive qui expliquait la cascade : tous les nombres premiers y comptent en négatif.

Rien de tout cela n'est une démonstration : les étapes 2 et 4 restent à démontrer pour toutes les fenêtres, on les a seulement vues à l'œuvre sur des familles finies d'ondes. Mais c'est la copie où il reste le moins à faire : toutes les étapes y sont, et les deux qui manquent se vérifient. Programme : [`calculs/copie_selberg.py`](calculs/copie_selberg.py).

## Ce qu'on peut démontrer, et ce qui reste

L'hypothèse de Riemann n'est pas démontrée ici. Mais une partie de ce qu'on a observé se démontre vraiment, en quelques lignes. Le reste se ramène à deux conjectures précises.

### Démontré

**Théorème 1 (le jeu de Weil n'a qu'un gagnant).** Si l'hypothèse de Riemann est vraie, on ne peut pas changer les poids d'un nombre fini de puissances de premiers, même d'aussi peu qu'on veut, sans que l'énergie de Weil devienne négative pour une onde bien choisie.

*Démonstration.* Si l'hypothèse est vraie, l'énergie d'une onde φ vaut Σ_γ |φ̂(γ)|², somme sur les zéros. Changer les poids c_n (au lieu de 1) retranche ∫ |φ̂(r)|² F(r) dr, avec F(r) = (1/π) Σ_n (c_n − 1) Λ(n) n^(−½) cos(r ln n). F est une somme finie et non nulle de cosinus de fréquences ln n > 0 : sa moyenne est nulle, donc elle est strictement positive sur un petit intervalle. Les zéros étant isolés, on y choisit une fréquence r₀ à distance δ > 0 de tous les ±γ. On prend l'onde φ_L(t) = L^(−½) χ(t/L) cos(r₀t), où χ est une bosse lisse fixée. Quand L grandit, |φ̂_L|² se concentre autour de ±r₀ : la somme sur les zéros tend vers 0, tandis que ∫ |φ̂_L|² F tend vers π‖χ‖² F(r₀) > 0. L'énergie devient négative. ∎

C'est la version « à l'infini » de notre cascade, qui mesure à quelle vitesse les fenêtres finies verrouillent les poids. Le résultat est simple, et sans doute connu des spécialistes sous une autre forme.

**Lemme 2 (la loi de la marge est une borne).** Dans une fenêtre donnée, soit λ₁ la plus petite énergie, φ₁ l'onde (normalisée) qui la réalise, et s le terme du nombre n dans l'énergie de cette onde. Si s < 0, on ne peut pas augmenter le poids de n de plus de λ₁/|s| sans casser la positivité.

*Démonstration.* Pour l'onde φ₁, l'énergie avec le poids augmenté de t vaut exactement λ₁ + t·s, qui s'annule pour t = λ₁/|s|. ∎

Dans les 430 cas calculés (367 avec 20 ondes, 63 avec 28), la marge mesurée ne dépasse jamais cette borne et la suit à 0,7 % près en médiane. L'écart est petit quand la deuxième énergie est très au-dessus de la première, ce qui est le cas ici (de 7 100 à 1,5 million de fois).

**Lemme 3 (si la bosse est positive, chaque premier compte en négatif).** Si φ₁ ≥ 0, alors ∫ φ₁(t) φ₁(t + ln n) dt ≥ 0 pour tout n, donc le terme de chaque puissance de premier, −(2 ln p/√n) ∫ φ₁(t) φ₁(t + ln n) dt, est négatif ou nul. ∎ C'est pourquoi « trop » casse toujours en premier.

**Lemme 4 (si la bosse est de plus log-concave, les petits premiers sont les plus verrouillés).** Si φ₁ est paire, positive et log-concave, son autocorrélation g(u) = ∫ φ₁(t) φ₁(t + u) dt est paire et log-concave (théorème de Prékopa–Leindler), donc décroissante pour u ≥ 0. Comme 2 ln p/√p décroît le long des nombres premiers à partir de 7, le terme |s| = (2 ln p/√p) g(ln p) décroît, et la borne λ₁/|s| croît avec le nombre premier p ≥ 7. ∎ On a vérifié numériquement que Φ et la bosse sont log-concaves (au moins là où la bosse n'est pas minuscule).

**Lemme 5 (pair et impair se séparent).** L'énergie de Weil ne change pas quand on retourne l'onde (t → −t) : ondes paires et impaires ne se mélangent pas. Le terme des pôles vaut +2 (∫ φ ch(t/2) dt)² pour une onde paire et −2 (∫ φ sh(t/2) dt)² pour une onde impaire. ∎ Les pôles poussent donc dans le mauvais sens (ils relèvent les ondes paires et abaissent les impaires) : si l'onde la plus basse est quand même paire, c'est grâce aux nombres premiers et à la partie archimédienne. C'est ce qu'il faudrait démontrer.

Trois énoncés de plus (Perron–Frobenius sans les pôles, l'entrelacement et les règles de somme, et « la plus basse est paire » si l'hypothèse est vraie) sont dans la section « Et la démonstration ? », avec toutes les démonstrations dans la note [`demontre.pdf`](demontre.pdf).

S'y ajoutent les théorèmes des autres, sur lesquels on s'appuie : le sens facile du théorème de Bagchi (si ζ s'imite partout, l'hypothèse est vraie), et le théorème de Connes, Consani et Moscovici (pour leur construction, l'approximation n'a que des zéros réels, si l'étape 2 est vraie).

### Ce qui reste : deux conjectures précises

**Conjecture A (la corde vibrante).** Dans toute fenêtre, les énergies de Weil sont simples, alternent pair, impair, pair…, et la k-ième onde propre change k − 1 fois de signe. Vérifiée ici : l'alternance dans 13 fenêtres de x = 2,5 à 64 (20 ondes de chaque parité, et 28 pour x = 8, 16 et 32), les changements de signe pour x = 3, 4, 8, 16, 32 et 64.

**Conjecture B (la bosse devient Φ).** Quand x grandit, l'onde la plus fragile (normalisée) tend vers la fonction Φ de Riemann, avec un écart de l'ordre de 0,3/x. Observé : 3,8 %, 1,8 % et 0,8 % à x = 8, 16 et 32.

Ce qu'elles donneraient : A donne l'étape 2 de la copie de Selberg ; la bosse est alors positive, et le lemme 3 explique que « trop » casse toujours en premier (si elle est de plus log-concave, le lemme 4 explique l'ordre des verrous). B, sous une forme assez forte (les transformées de Fourier convergent sur tout disque du plan complexe), donne l'étape 4. Formulées pour la construction de Connes, Consani et Moscovici, A et B entraîneraient, avec leur théorème et celui de Hurwitz, l'hypothèse de Riemann. Démontrer l'une ou l'autre serait donc un résultat majeur. Nous ne savons pas le faire, et personne ne le sait aujourd'hui.

## Le grand détour par Fourier

On sort un moment de l'hypothèse de Riemann. On prend ses résultats (la formule explicite, les zéros calculés), on les passe dans une transformée de Fourier, et on remonte vers une autre hypothèse : celle des premiers jumeaux. En route, on emprunte à la physique (un graphe quantique), à la chimie (un gaz de nombres premiers), au paradoxe de Russell et à la théorie des jeux.

> **À lire d'abord.** Rien ici ne démontre l'hypothèse de Riemann, ni la conjecture des premiers jumeaux. La plupart des résultats sont connus (Riemann et von Mangoldt, Montgomery, Bogomolny et Keating, Keating et Smith, Kottos et Smilansky, Kurasov et Sarnak) : nous les refaisons avec nos propres programmes, sur nos propres nombres, un crible jusqu'à 10¹⁰ et 138 069 zéros calculés jusqu'à la hauteur 100 000. Ce qui est à nous : trois mesures (le facteur des jumeaux retrouvé dans les seuls zéros, le volume de la musique des zéros dans chaque écart entre premiers, et celui des notes des fonctions L, dans les paires puis dans les triplets) et un instrument (la « fleur de Fourier »). Nous ne les avons pas trouvés écrits sous cette forme ; un spécialiste les trouverait sans doute attendus.

### La musique des nombres premiers, par paquets d'ondes

![Spectrogrammes : les nombres premiers et les paires de premiers montrent des lignes horizontales aux hauteurs des zéros de ζ ; les jumeaux seuls sont noyés dans leur bruit ; le volume mesuré dans chaque écart h suit la prédiction 2S(h)](musique_des_paires.png)

Une transformée de Fourier change une courbe en notes. On la fait par petits paquets : une fenêtre en cloche (une gaussienne) glisse le long de ln x, et pour chaque position on écoute les fréquences présentes, comme dans le spectrogramme d'un morceau de musique. Le morceau, c'est l'écart ψ(x) − x divisé par √x, calculé exactement jusqu'à 10¹⁰.

- **Les zéros sont des notes tenues.** D'après la formule explicite, chaque zéro ½ + iγ ajoute une onde de fréquence γ (en ln x) et de volume 2/|ρ|. Le spectrogramme montre des lignes horizontales exactement aux hauteurs 14,13 ; 21,02 ; 25,01… Les dix premières notes ont le volume prédit à 0,5 % près.
- **Le volume total est donné par une formule.** Si tous les zéros sont sur la droite et simples, la moyenne de (ψ(x) − x)²/x, prise le long de ln x, vaut Σ 1/|ρ|² = 2 + γ − ln 4π, où γ est la constante d'Euler. L'écart-type mesuré de 10³ à 10¹⁰ vaut 0,2145 ; la formule donne 0,2149.
- **Aucun crescendo.** Un zéro β + iγ hors de la droite serait une note qui enfle comme x^(β − ½). Pour chacune des dix premières notes, la pente du volume donne β − ½ entre −0,002 et +0,006. Ce n'est pas un résultat nouveau (on sait que tous les zéros jusqu'à la hauteur 3·10¹² sont sur la droite), mais c'est une façon de lire la partie réelle d'un zéro dans le seul son des nombres premiers.

Programmes : [`calculs/crible_paires.py`](calculs/crible_paires.py) (le crible) et [`calculs/musique_des_paires.py`](calculs/musique_des_paires.py).

### Remonter des zéros jusqu'aux premiers jumeaux

![La corrélation de paires des zéros s'écarte de la loi GUE comme le prévoit Bogomolny–Keating ; l'exposant du produit des premiers qui colle le mieux vaut 0,95 ; les paires de premiers suivent Hardy–Littlewood à 0,016 % près ; la variance dans les petits intervalles suit Montgomery–Soundararajan](zeros_et_jumeaux.png)

Les zéros se repoussent comme les niveaux d'énergie d'un noyau lourd : c'est la loi GUE de Montgomery et Dyson (1973). Mais cette loi n'est qu'une limite. À hauteur finie, les zéros s'en écartent un peu, et Bogomolny et Keating (1996) ont calculé cet écart : leur formule contient un produit sur tous les nombres premiers, celui de la conjecture de Hardy et Littlewood (1923) sur les paires de premiers. Keating et Smith (2019) ont montré, par un calcul formel (sans démonstration rigoureuse), que ce n'est pas un hasard : la formule des zéros et la conjecture des paires sont équivalentes. Les zéros « savent » donc combien il y a de premiers jumeaux.

On le vérifie dans les deux sens.

- **Des premiers vers les zéros.** On a calculé les 138 069 zéros jusqu'à la hauteur 100 000 (formule de Riemann–Siegel ; le 100 000ᵉ tombe à 74 920,8275, la valeur connue). Entre 10⁴ et 10⁵, leur corrélation de paires s'écarte de la loi GUE par des bosses régulières (figure, en haut à gauche). La formule de Bogomolny et Keating les suit : χ² = 64 sur 60 intervalles, contre 556 pour la loi GUE seule. Sans le produit des premiers, plus rien ne colle : χ² = 4 023.
- **Des zéros vers les premiers : on remonte.** On remplace le produit des premiers A(ε) par A(ε)^κ, et on laisse les zéros choisir κ. Hardy et Littlewood disent κ = 1 ; un monde où les premiers voisins ne se « voient » pas dirait κ = 0. Les zéros répondent κ = 0,95 ± 0,01 : à partir des seuls zéros, on retrouve le facteur des premiers jumeaux à 5 % près. L'écart restant vient sans doute des approximations de la formule et de notre moyenne sur les hauteurs.
- **Et les jumeaux eux-mêmes.** Le crible jusqu'à 10¹⁰ compte 27 412 679 paires de jumeaux (la valeur connue) et, pour chaque écart h = 2, 4, …, 60, les paires (p, p + h). Toutes suivent Hardy–Littlewood à 0,016 % près, avec le facteur S(h), qui double quand 3 divise h. Montgomery et Soundararajan (2004) en déduisent la variance du nombre de premiers dans un petit intervalle de longueur H : H·(ln(x/H) + B), plus petite que celle du hasard pur, H·ln x. Mesurée vers 10⁹, elle colle à 1 % près jusqu'à H = 3 000 ; l'écart grandit ensuite, au-delà de H ≈ √x, où la formule cesse de valoir.

Programmes : [`calculs/zeros_riemann_siegel.py`](calculs/zeros_riemann_siegel.py) (les zéros) et [`calculs/zeros_et_jumeaux.py`](calculs/zeros_et_jumeaux.py).

### Les jumeaux ont-ils leur propre musique ?

Si les zéros connaissent les jumeaux, les jumeaux devraient jouer la musique des zéros. Un raisonnement simple le prédit : là où les premiers sont un peu plus nombreux que prévu, d'un facteur 1 + ε, les paires le sont d'un facteur (1 + ε)², soit environ 1 + 2ε. L'écart des paires (p, p + h) à Hardy–Littlewood devrait donc contenir l'écart des premiers, multiplié par 2S(h) :

W_h(x) − S(h)·x ≈ 2S(h)·(ψ(x) − x) + un bruit propre aux paires,

où W_h(x) = Σ ln p · ln(p + h), sur les paires jusqu'à x. Le même calcul, fait avec la méthode du cercle de Hardy et Littlewood, donne la même prédiction ; c'est une heuristique, pas un théorème. Moyennée sur h, c'est l'approximation proposée par Korevaar et te Riele (2010), qui l'ont testée jusqu'à 10¹².

- **Toutes les paires ensemble : oui.** On moyenne les 30 écarts h = 2 … 60 (figure, au milieu). Les notes de ζ réapparaissent, au bon volume (0,97 en moyenne, pour 1 prédit) et en phase (décalage de moins de 0,25 radian sur les douze premières notes).
- **Écart par écart : le volume suit 2S(h).** Pour chaque h, on mesure le volume de la musique de ζ dans l'écart des paires (figure, en bas à droite). La pente vaut 0,96 et la corrélation 0,86 : les écarts multiples de 6, deux fois plus fréquents, jouent la musique deux fois plus fort. Nous n'avons pas trouvé cette mesure écart par écart dans la littérature.
- **Les jumeaux seuls : pas à l'oreille.** Pour h = 2, le spectrogramme ne l'entend pas : le bruit propre des jumeaux est vingt fois plus fort que la partie musicale (écart-type 10,6 contre 0,57). Il faut un meilleur filtre : c'est la section suivante.

Ce que cela ne dit pas : cette musique est une petite oscillation autour de la prédiction de Hardy–Littlewood. Elle ne dit rien de l'essentiel, l'existence d'une infinité de jumeaux. Ce problème bute sur la barrière de la parité (section « Pairs et impairs ») ; le meilleur résultat démontré est qu'il existe une infinité de paires de premiers à distance au plus 246 (Zhang en 2013, puis Maynard, Tao et le projet Polymath).

### Les jumeaux seuls, enfin entendus

![Avec un filtre adapté, les jumeaux seuls rejouent la musique des zéros au volume prédit, et chaque écart h aussi ; les paires rejouent les notes de L(s, χ₅) avec un signe qui suit h modulo 5, tandis que les caractères témoins se taisent ; écouter plus haut que 10¹⁰ n'apporte presque rien](musique_des_jumeaux.png)

Le spectrogramme écoute note par note, dans une petite fenêtre : c'est trop peu pour les jumeaux. Les physiciens de LIGO, qui cherchent des ondes gravitationnelles noyées dans le bruit de leurs détecteurs, font autrement : ils connaissent la forme exacte du signal attendu, et ils la cherchent d'un coup dans tout l'enregistrement. C'est un « filtre adapté ». Ici, la forme attendue est la musique des nombres premiers elle-même, (ψ(x) − x)/√x, avec toutes ses notes de 50 à 6 000 (5 588 zéros) ; en dessous de 50, le bruit propre des jumeaux couvre tout. Pour mesurer le bruit, on fait aussi comme LIGO : on fait glisser le gabarit le long de ln x, ce qui détruit l'accord avec les vraies notes, et on regarde de combien la mesure bouge (50 glissements).

- **Les jumeaux seuls jouent la musique des zéros, au bon volume** : 1,09 ± 0,15 fois le volume prédit 2S(2), soit un signal à 7 écarts-types (σ). Aucun des 50 glissements ne dépasse 0,37.
- **Chacun des 30 écarts aussi.** De h = 2 à h = 60, le rapport mesuré/prédit vaut en moyenne 0,98 ± 0,04 (22 σ), et chaque écart pris seul vaut 1 à son bruit près. Une version précédente de cette page annonçait ± 0,02 (47 σ) : c'était une erreur « naïve », qui traitait les 30 écarts comme 30 expériences indépendantes, alors qu'ils partagent leurs nombres premiers. En refaisant toute la synthèse pour chaque glissement, on compte cette corrélation, et l'erreur double. Toutes les erreurs combinées de cette page sont désormais calculées ainsi.
- **L'épreuve à l'aveugle.** La prédiction étant fixée, on a compté les paires nouvelles entre 10¹⁰ et 10¹² avec un crible en C (jumeaux_rapide.c, qui retrouve les 1 870 585 220 paires de jumeaux connues jusqu'à 10¹²), et on les a écoutées seules. Comme ψ(x) n'est pas calculé si loin, le gabarit vient des zéros eux-mêmes (entre 10³ et 10¹⁰, sa corrélation avec le gabarit du crible vaut 0,991). Résultat sur ces données nouvelles : 0,61 ± 0,31 pour les jumeaux, 1,07 ± 0,31 pour h = 4 et 1,05 ± 0,29 pour h = 6, pour 1 prédit ; ensemble, 0,91 ± 0,17 (5 σ). C'est moins net qu'avant 10¹⁰, parce que la plage est courte en ln x (4,6 contre 14) et le bruit plus fort ; mais la prédiction passe l'épreuve.
- **Pourquoi monter plus haut n'aurait presque rien changé.** Le bruit propre des jumeaux est un bruit de comptage : divisé par √x, il grandit comme ln x (de 0,77 à 1,35 entre 10⁵ et 10⁸), tandis que la musique garde le même volume. Les grands x apportent donc peu : en écoutant les jumeaux seuls de 10³ jusqu'à x, le signal monte à 8,2 σ vers x = 5·10⁸, puis redescend un peu (6,9 σ jusqu'à 10¹⁰, 6,2 σ jusqu'à 5·10¹¹) : les données lointaines, plus bruitées, diluent la musique. Le gain est venu du filtre, pas de la hauteur ; monter à 10¹³ (des heures de calcul) n'aurait guère changé. (On est monté depuis à 10¹², et c'est bien ce qu'on a vu ; mais ce « bruit » n'est pas qu'un bruit de comptage : voir « Plus loin ».)

Programmes : [`calculs/musique_des_jumeaux.py`](calculs/musique_des_jumeaux.py) et, pour les paires jusqu'à 10¹², [`calculs/jumeaux_rapide.c`](calculs/jumeaux_rapide.c), un crible en C 28 fois plus rapide que celui en Python, qui retrouve exactement les mêmes nombres jusqu'à 10¹⁰.

### Les paires entendent aussi les fonctions L

La densité des nombres premiers ne fluctue pas seulement en bloc : elle fluctue aussi d'une classe à l'autre modulo q, au rythme des zéros des fonctions L(s, χ) de Dirichlet (c'est la course des premiers modulo 4 et modulo 3, plus haut). Une paire (p, p + h) combine la fluctuation de la classe de p et celle de la classe de p + h. En faisant la moyenne sur les classes possibles, on obtient une prédiction précise : l'écart des paires doit contenir ψ(x, χ) = Σ χ(n) Λ(n), avec le volume S(h)·c_χ(h), où c_χ(h) est la moyenne de χ̄(a) + χ̄(a + h) sur les classes a autorisées (celles où ni p ni p + h n'a de facteur commun avec q). Pour un module premier q qui ne divise pas h, cela donne c_χ(h) = −2χ̄(h)/(q − 2) si χ est pair (χ(−1) = 1), et 0 si χ est impair ; si q divise h, c_χ(h) = 0. Cette prédiction pouvait se tromper de bien des façons ; elle ne se trompe pas.

- **χ₅ : le signe suit h modulo 5.** Pour le caractère réel modulo 5, la prédiction vaut +2/3 si h ≡ 2 ou 3 (mod 5), −2/3 si h ≡ 1 ou 4, et 0 si 5 divise h. Mesuré, en ajustant tous les gabarits ensemble : 1,01 ± 0,07 fois la prédiction, un signal à 14 σ, avec le bon signe pour chacun des 24 écarts non multiples de 5, et rien pour les 6 multiples de 5 (figure, en haut à droite).
- **Les autres caractères pairs** : le caractère cubique modulo 7 (complexe), 1,08 ± 0,08 fois la prédiction (14 σ) ; le caractère réel modulo 13, plus faible (c = ±2/11), 0,93 ± 0,17 (5 σ).
- **Les témoins se taisent.** Les caractères impairs (modulo 3, modulo 4, et le caractère complexe modulo 5) et deux caractères pairs pour lesquels la prédiction est nulle (modulo 8 et modulo 12) ne donnent que du bruit : χ² de 26 à 37 pour 30 écarts, quand les glissements, qui ne contiennent que du bruit, donnent 31 ± 9.

Ce que cela veut dire : les fluctuations de la conjecture de Hardy–Littlewood sont faites des mêmes notes que les nombres premiers, celles de ζ et celles des fonctions L, avec des volumes qu'un raisonnement simple prédit, sans aucun paramètre ajusté. Korevaar et te Riele (2010) avaient vu la part de ζ en moyenne sur h ; les fonctions L disparaissent dans cette moyenne, puisque leur signe change avec h. C'est une heuristique : rien de tout cela n'est démontré, et nous ne l'avons pas trouvée écrite sous cette forme. Un spécialiste la trouverait sans doute naturelle ; la confirmation numérique, elle, est nette.

### Et les triplets ?

![Les 50 sortes de triplets de nombres premiers suivent Hardy–Littlewood à 0,11 % près ; leur écart rejoue la musique de ζ au volume 3·S(H), et celle de L(s, χ₃), un caractère impair, avec un signe qui change d'un motif à l'autre comme prévu ; les caractères témoins se taisent](musique_des_triplets.png)

Une paire additionne deux fluctuations ; un triplet de nombres premiers (p, p + a, p + b) en additionne trois. Le même raisonnement donne une prédiction, toujours sans paramètre ajusté : là où les premiers sont plus nombreux d'un facteur 1 + ε, les triplets le sont d'un facteur (1 + ε)³, soit environ 1 + 3ε. L'écart des triplets à la conjecture de Hardy et Littlewood (celle des k-uplets, en 1923) doit donc contenir 3·S(H) fois la musique de ζ, où S(H) est la « série singulière » du motif H = (0, a, b) : le nombre qui joue pour les triplets le rôle de S(h) pour les paires, S(H) = Π (1 − ν/p)(1 − 1/p)⁻³, où ν est le nombre de classes modulo p que touche H. Et chaque fonction L doit s'y entendre avec le volume S(H)·c_χ(H), où c_χ(H) est la moyenne de χ̄(r) + χ̄(r + a) + χ̄(r + b) sur les classes r autorisées modulo q.

Cette fois, la prédiction contient une surprise. Dans les paires, les caractères impairs se taisent toujours, parce qu'une paire est son propre reflet : retournée dans un miroir, (p, p + h) reste une paire d'écart h, et un caractère impair change de signe dans le miroir (χ(−n) = −χ(n)), si bien que les deux contributions s'annulent. Un triplet, lui, n'est pas toujours son propre reflet. Le triplet (p, p + 2, p + 6) impose p ≡ 2 (mod 3), sans quoi l'un des trois serait divisible par 3 : ses membres tombent dans les classes 2, 1 et 2, d'où c = −1 pour le caractère impair χ₃. Son reflet, le triplet (p, p + 4, p + 6), impose p ≡ 1 : classes 1, 2 et 1, d'où c = +1. Deux triplets reflets l'un de l'autre devraient donc entendre la musique de L(s, χ₃) avec des signes opposés : une note qu'aucune paire ne joue (pour les paires, χ² = 28 pour 30 écarts, du bruit). À l'inverse, χ₄, χ₈ et χ₁₂ doivent se taire pour tous les triplets : modulo 4 ou 8, un motif de nombres pairs n'impose rien à p, et ses classes possibles se compensent.

Un crible en C compte, jusqu'à 10¹⁰, les 50 sortes de triplets (0, a, b) avec b ≤ 24 que les petits nombres premiers n'interdisent pas, et un quadruplet, (p, p + 2, p + 6, p + 8) : 190 millions de triplets en tout. On les écoute avec le même filtre adapté que les paires.

- **Hardy–Littlewood tient pour les 50 triplets**, à 0,11 % près au plus. Par exemple, 2 713 122 triplets (p, p + 2, p + 6) avec p ≤ 9 999 043 536 (le dernier point de notre grille, juste sous 10¹⁰), pour 2 715 062 prédits (S = 2,858).
- **La musique de ζ, au volume 3·S(H)** : 0,98 ± 0,07 fois la prédiction, un signal à 14 σ (figure, en haut à droite).
- **χ₃, le caractère impair que les paires n'entendent pas** : 0,91 ± 0,13 fois la prédiction, un signal à 7 σ. Le signe suit le motif : prédit −1 pour 22 motifs, dont (0, 2, 6), +1 pour 22 autres, dont (0, 4, 6), et 0 pour les 6 motifs faits de multiples de 6, comme (0, 6, 12) (figure, en bas à gauche). Motif par motif, le bruit reste fort : (0, 2, 6) donne −0,7 ± 0,9 et (0, 4, 6) +2,2 ± 1,1 ; c'est l'ensemble des 50 qui tranche.
- **Les autres caractères** : χ₅, 1,01 ± 0,10 (10 σ) ; le caractère cubique modulo 7, 0,92 ± 0,13 (7 σ) ; le caractère complexe modulo 5, impair lui aussi, que les triplets entendent pour 20 motifs sur 50, 0,92 ± 0,29 (3 σ) ; χ₁₃, trop faible pour conclure (0,64 ± 0,39).
- **Les témoins se taisent encore** : χ₄, χ₈ et χ₁₂, prédits nuls pour tous les triplets, donnent χ² = 45, 51 et 54 pour 50 motifs, quand les glissements, qui ne contiennent que du bruit, donnent 52 ± 11, 52 ± 10 et 52 ± 13.
- **Le quadruplet (p, p + 2, p + 6, p + 8)** : 180 517 jusqu'à la même borne, 0,3 % de moins que Hardy–Littlewood ; sa musique de ζ, 1,9 ± 0,8 fois la prédiction 4·S, est trop bruitée pour conclure.

Un mot sur les erreurs. Les 50 motifs partagent leurs nombres premiers (un même p peut ouvrir plusieurs sortes de triplets), et leurs bruits sont corrélés. Une erreur « naïve », qui traiterait les 50 motifs comme 50 expériences indépendantes, serait deux fois trop petite pour ζ (± 0,03, soit 29 σ au lieu de 14 σ). Toutes les erreurs ci-dessus viennent donc des glissements eux-mêmes : pour chaque glissement, on refait la synthèse entière, ce qui compte cette corrélation. La même correction vaut pour les paires (section précédente) : elle ramène leur signal de 47 à 22 σ pour ζ, et de 17 à 14 σ pour χ₅.

Ce que cela veut dire : la règle « chaque membre apporte sa fluctuation » marche aussi avec trois membres, et elle prédit, sans rien ajuster, une note que les paires ne jouent jamais. C'est toujours une heuristique, pas un théorème. Et l'essentiel reste hors d'atteinte : on ne sait même pas démontrer qu'il existe une infinité de triplets de nombres premiers, ni d'ailleurs une infinité de jumeaux.

Programmes : [`calculs/triplets_rapide.c`](calculs/triplets_rapide.c) (le crible, quelques minutes jusqu'à 10¹⁰ ; la liste des motifs est dans [`calculs/motifs_triplets.txt`](calculs/motifs_triplets.txt)) et [`calculs/musique_des_triplets.py`](calculs/musique_des_triplets.py).

### Plus loin : tous les modules, et l'épreuve jusqu'à 10¹²

![En haut à gauche, pour chacun des 40 conducteurs de 5 à 105, le rapport entre le volume mesuré et le volume prédit de la musique des fonctions L dans les paires de nombres premiers : tous les points sont près de 1 ; à droite, le coefficient mesuré en fonction du produit des (p − 2) : les conducteurs premiers sont sur la courbe négative, les produits de deux nombres premiers sur la courbe positive ; en bas à gauche, l'analyse fixée à 10¹⁰ appliquée aux seules données nouvelles, de 10¹⁰ à 10¹² : les rapports restent compatibles avec 1 ; à droite, la part de la fluctuation des paires expliquée par la prédiction, qui monte de 13 % avec ζ seule à 36 % avec tous les conducteurs jusqu'à 105](plus_loin.png)

Les sections précédentes s'arrêtaient à 10¹⁰, avec huit caractères. Il restait trois questions. La règle vaut-elle pour tous les modules, ou seulement pour les quelques-uns qu'on avait essayés ? Tient-elle sur des données qu'on n'avait pas encore regardées ? Et ce qui reste quand on a retiré la musique, ce qu'on appelait le bruit, de quoi est-ce fait ?

Un nouveau crible en C y répond. En un seul passage, il relève la somme des ln p classe par classe, pour 54 modules à la fois (de quoi fabriquer tous leurs caractères), avec les 30 écarts et les 50 triplets : 8 minutes jusqu'à 10¹¹ sur deux cœurs, 33 minutes jusqu'à 10¹² pour les modules des sections précédentes. Il retrouve π(10¹¹) = 4 118 054 813 et π(10¹²) = 37 607 912 018, les 224 376 048 paires de jumeaux sous 10¹¹ et les 1 870 585 220 sous 10¹², et, jusqu'à 10¹⁰, tous les nombres des anciens cribles. Jusqu'à 10¹², les 30 écarts suivent Hardy–Littlewood à 0,003 % près, et les 50 sortes de triplets (10,7 milliards de triplets) à 0,015 % près.

**La règle, pour n'importe quel module.** Le coefficient c_χ(h) de la section sur les paires se calcule exactement pour un caractère « primitif », c'est-à-dire un caractère qui ne vient pas d'un module plus petit ; son module s'appelle alors son conducteur. Pour une paire (p, p + h) :

> c_χ(h) = 2 · μ(q) · χ̄(h) / Π (p − 2), le produit portant sur les facteurs premiers p du conducteur q,

si q est impair, sans facteur carré, sans facteur commun avec h, et si χ est pair ; et c_χ(h) = 0 dans tous les autres cas. Ici μ(q) est la fonction de Möbius : −1 si q est premier, +1 si q est le produit de deux nombres premiers, −1 pour trois. La raison tient en une ligne : chaque facteur premier p de q apporte un facteur −1/(p − 2), et ces facteurs se multiplient (théorème chinois). C'est un calcul exact sur les coefficients, pas un théorème sur les nombres premiers ; un programme le vérifie sur 40 980 cas (tous les caractères primitifs des modules 3 à 120, tous les écarts h ≤ 60).

La formule fait trois prédictions qu'on n'avait pas testées :

- **le signe s'inverse** quand le conducteur a deux facteurs premiers. Pour le conducteur 15 = 3 × 5, le volume vaut +2/3, aussi fort que pour χ₅, alors que ni χ₃ ni le caractère impair modulo 5 ne s'entendent seuls dans les paires : c'est leur produit qui est pair ;
- **le volume décroît** comme 1/Π (p − 2) : 2/3 pour q = 5, 2/95 pour q = 97 ;
- **le silence** pour tous les conducteurs pairs ou à facteur carré (4, 8, 9, 12, 16, 25, 27, 49…), quel que soit le caractère.

**Les mesures, jusqu'à 10¹¹** (800 caractères, sans aucun paramètre ajusté ; figure, A et B) :

| Conducteurs | Prédiction | Mesuré / prédit | Signal |
|---|---|---|---|
| Les 23 nombres premiers de 5 à 97 | −2 χ̄(h) / (q − 2) | 1,018 ± 0,022 | 46 σ |
| 16 produits de deux nombres premiers, de 15 à 95 | +2 χ̄(h) / ((p₁ − 2)(p₂ − 2)) | 0,994 ± 0,025 | 39 σ |
| 105 = 3 × 5 × 7 | −2 χ̄(h) / 15 | 1,17 ± 0,14 | 8 σ |
| Les 40 ensemble | | 1,010 ± 0,017 | 60 σ |

Conducteur par conducteur, les 40 rapports se dispersent autour de 1 comme leurs erreurs le prévoient (χ² = 41 pour 40 ; le plus éloigné est à 2,2 erreurs types). Le conducteur 15 seul donne 1,04 ± 0,07, avec le signe +.

- **Les témoins se taisent, tous.** 28 691 coefficients sont prédits nuls : caractères impairs, conducteurs pairs ou à facteur carré, écarts qui partagent un facteur avec q. Divisés par leur bruit, ils suivent une loi normale : 75 dépassent 3 (77 attendus), 2 dépassent 4 (2 attendus).
- **Les triplets suivent aussi** : pour les mêmes 40 conducteurs, 0,983 ± 0,027 fois la prédiction (37 σ), caractères impairs compris.

**L'épreuve : des données qu'on n'avait pas vues** (figure, C). L'analyse des sections précédentes a été fixée avec les données jusqu'à 10¹⁰. On l'applique, sans rien y changer, aux seules données nouvelles, de 10¹⁰ à 10¹² :

| Mesuré / prédit | Jusqu'à 10¹⁰ | Toute la plage, jusqu'à 10¹² | Données nouvelles seules |
|---|---|---|---|
| ζ dans les paires | 0,98 ± 0,04 | 0,99 ± 0,05 | 0,97 ± 0,08 |
| χ₅ dans les paires | 1,01 ± 0,07 | 0,98 ± 0,08 | 1,11 ± 0,15 |
| χ₇ cubique dans les paires | 1,08 ± 0,08 | 1,08 ± 0,07 | 1,14 ± 0,17 |
| χ₁₃ dans les paires | 0,93 ± 0,17 | 0,95 ± 0,17 | 0,41 ± 0,49 |
| ζ dans les jumeaux seuls | 1,09 ± 0,15 | 0,98 ± 0,17 | 0,55 ± 0,30 |
| ζ dans les triplets | 0,98 ± 0,07 | 0,96 ± 0,07 | 0,86 ± 0,17 |
| χ₃ dans les triplets | 0,91 ± 0,13 | 0,95 ± 0,12 | 1,30 ± 0,35 |
| χ₅ dans les triplets | 1,01 ± 0,10 | 1,10 ± 0,11 | 0,85 ± 0,33 |
| χ₇ cubique dans les triplets | 0,92 ± 0,14 | 1,05 ± 0,12 | 0,97 ± 0,32 |

Sur les données nouvelles, tous les rapports sont compatibles avec 1. Les notes fortes s'entendent de nouveau, à elles seules : ζ dans les paires (12 σ), χ₅ (7 σ), χ₇ (6,5 σ), ζ dans les triplets (5 σ), χ₃ dans les triplets (3,7 σ). Les notes faibles ne s'y entendent pas : χ₁₃, le caractère complexe modulo 5 dans les triplets (0,28 ± 0,96), et les jumeaux seuls, pour lesquels ni la prédiction ni le silence ne sont exclus. Les témoins restent muets. (Pour les écarts 2, 4 et 6, la musique de ζ avait déjà été écoutée au-delà de 10¹⁰ dans la section sur les jumeaux ; tout le reste de la dernière colonne est nouveau.)

La loi des conducteurs, elle, a été écrite après ces sections et mesurée jusqu'à 10¹¹. Refaite sur les seules données de 10¹¹ à 10¹², qu'elle n'avait pas utilisées, pour dix conducteurs (5, 7, 11, 13, 15, 17, 19, 21, 35 et 105), elle donne 0,96 ± 0,08 fois la prédiction (12 σ), dont 1,12 ± 0,24 pour le conducteur 15. Sur cette fenêtre plus courte, les témoins donnent un χ² de 3 463 pour 3 205 attendus : les erreurs y sont peut-être un peu trop petites.

**Une part du « bruit » est de la musique** (figure, D). Jusqu'ici, on traitait ce qui reste comme un bruit de comptage. Deux mesures corrigent cette image.

- **Les paires fluctuent moins que le hasard.** Des paires jetées au hasard, avec la même densité, fluctueraient davantage : dans notre bande de fréquences, la puissance de la vraie fluctuation ne vaut que 0,59 fois la leur (de 0,53 à 0,67 selon l'écart). Pour les nombres premiers eux-mêmes, ce rapport vaut 0,18 : c'est un fait connu (Montgomery et Soundararajan).
- **La prédiction explique 36 % de la fluctuation, sans rien ajuster.** On retranche des données la musique prédite, conducteur après conducteur, et on regarde ce qui reste. ζ seule explique 13 % de la puissance ; avec tous les conducteurs jusqu'à 105, 36 % en moyenne sur les 30 écarts (de 27 à 45 % selon l'écart ; 31 % pour les jumeaux). À chaque étape, la part mesurée est celle qu'on attend si la prédiction est exacte.

Autrement dit, plus du tiers de ce qu'on appelait le bruit est la musique de fonctions L qu'on n'avait pas encore écoutées. Et le reste ? La formule dit que la somme de tous les volumes grandit sans fin avec le conducteur, comme son logarithme (c'est la somme du crible de Selberg pour les jumeaux). La règle ne peut donc pas valoir pour tous les conducteurs à la fois : elle doit s'arrêter quelque part, et ces données, limitées au conducteur 105, ne disent pas où. La section suivante le mesure.

**Les erreurs sont un peu trop prudentes.** Pour les témoins, la somme des carrés vaut 0,93 fois ce que donnent les glissements. Avec des paires simulées, sans lien avec les gabarits, ce rapport vaut 1,04 ± 0,02 (contre 0,87 pour les vraies paires, sur les mêmes modules) : l'écart vient donc des données. Ce qui reste n'est pas un bruit indépendant de la musique, et les erreurs annoncées sont trop grandes d'environ 3 %.

Ce que cela veut dire : la règle « chaque membre apporte la fluctuation de sa classe » tient pour tous les modules essayés, avec le bon signe et le bon volume, et elle rend compte d'une bonne part de ce qu'on prenait pour du bruit. Ce que cela ne veut pas dire : c'est une heuristique, testée dans une plage limitée (x ≤ 10¹², conducteurs jusqu'à 105, une seule bande de fréquences), et rien n'est démontré. Si la démonstration de novembre 2026 tient (section « Gödel »), toutes ces notes sont bien sur la droite ; mais elle ne dit rien de leur volume dans les paires, et l'on ne sait toujours pas démontrer qu'il existe une infinité de jumeaux.

Programmes : [`calculs/crible_motifs.c`](calculs/crible_motifs.c) (le crible) ; [`calculs/caracteres.py`](calculs/caracteres.py) (tous les caractères d'un module, et la formule) ; [`calculs/musique_plus_loin.py`](calculs/musique_plus_loin.py) (les analyses) et [`calculs/synthese_loi.py`](calculs/synthese_loi.py) ; leurs sorties sont dans [`calculs/musique_plus_loin.txt`](calculs/musique_plus_loin.txt).

### Jusqu'où ? Des conducteurs d'un million, et le plafond des deux tiers

![En haut à gauche, la part de la musique des paires expliquée par la règle quand on prend tous les conducteurs jusqu'à q, pour cinq tranches de x, en fonction de ln q / ln x : les cinq courbes montent ensemble, plafonnent entre 66 et 69 % un peu au-delà de 0,5, redescendent, passent sous zéro, puis reviennent à zéro ; à droite, pour une tranche, ce que la règle promet (qui dépasse 100 % et grimpe vers 400 %), ce qu'elle explique, et ce qu'on explique en ajoutant le terme négligé (qui monte jusqu'à 100 %) ; en bas à gauche, le meilleur coefficient global, qui vaut 1 pour les petits conducteurs puis glisse vers ½ ; à droite, les coefficients ajustés tranche par tranche : tous proches de 1 si l'on s'arrête à 256, décroissants si l'on s'arrête à 2 048, proches de ½ si l'on prend tous les conducteurs jusqu'à un million](jusquou.png)

La section précédente s'arrêtait sur une question. La règle ne peut pas valoir pour tous les conducteurs à la fois, puisque la somme de ses volumes grandit sans fin : où s'arrête-t-elle ? Jusqu'au conducteur 105, la part expliquée montait encore.

**L'obstacle, et la formule qui le lève.** Jusqu'à 105, on fabriquait les caractères un par un : il y en avait 800. Jusqu'à un million, les conducteurs en portent 79 milliards. Mais la règle a une propriété qu'on n'avait pas remarquée : additionnée sur tous les caractères d'un même conducteur q, elle ne contient plus aucun caractère. Pour un conducteur q de la règle (impair, sans facteur carré, sans facteur commun avec h) et un nombre n sans facteur commun avec q,

> Σ_χ c_χ(h) · χ(n) = T_q(n − h) + T_q(n + h), où T_q(m) est le produit, sur les facteurs premiers p de q, de −1 si p divise m, et de 1/(p − 2) sinon.

C'est un calcul exact, qui tient en deux lignes (elles sont dans l'article) et qu'un programme vérifie classe par classe sur 40 080 cas. Il dit ceci : pour connaître la musique que tous les conducteurs jusqu'à Q font jouer aux paires, on n'a besoin d'aucune fonction L. Il suffit de regarder, pour chaque nombre premier p, quels petits nombres divisent ses voisins p − h et p + h.

Et ce poids est un crible. Additionnons les T_q(m) de tous les conducteurs q jusqu'à Q : la somme, L_Q(m), est grande quand m n'a aucun petit diviseur, petite ou négative quand il en a. Multipliée par S(h), elle imite le « poids des nombres premiers », la fonction Λ(m) qui vaut ln p si m est une puissance du nombre premier p, et 0 sinon (rien à voir avec le Λ de de Bruijn et Newman, plus haut). Appelons w cette imitation : un « presque Λ », qui ne connaît de m que ses diviseurs jusqu'à Q. La règle des conducteurs jusqu'à Q se dit alors en une phrase : pour compter les paires (p, p + h), on compte les p premiers dont le voisin de droite est « presque premier », puis ceux dont le voisin de gauche l'est, et on additionne.

**Le calcul.** Un nouveau programme fait ce crible jusqu'à 10¹⁰, pour les 30 écarts et pour 32 seuils de conducteurs à la fois, de 1 à 1 048 576 (soit 424 972 conducteurs) : 63 minutes sur deux cœurs. Pour chaque entier impair, il trouve ses facteurs premiers, en tire ses diviseurs, et lit leurs coefficients dans une table. Trois contrôles :

- **contre la force brute** (les T_q calculés classe par classe, pour les 30 écarts) : tous les cumuls coïncident à 10⁻¹⁰ près, jusqu'à 10⁶ avec les conducteurs jusqu'à 4 096, et jusqu'à 30 000 avec des conducteurs jusqu'à 131 072, bien plus grands que x ;
- **contre les caractères de la section précédente**, pour les conducteurs jusqu'à 64 : c'est la même musique, à un détail de bord près (le nouveau crible compte le second membre de chaque paire jusqu'à x + h, l'ancien jusqu'à x). Au-dessus de 5·10⁸, les deux prédictions expliquent 17,636 % et 17,635 % de la musique ; en dessous de 60 000, la nouvelle façon de compter est nettement meilleure (66 % contre 53 %) ;
- **l'identité exacte** dont il est question plus bas : elle tombe juste à 10⁻¹² près.

**Le résultat** (figure, A et B). On découpe x en cinq tranches. Dans chacune, on retranche des données la musique prédite par tous les conducteurs jusqu'à q, sans rien ajuster, et on mesure la part expliquée, comme dans la section précédente. On mesure aussi la part que la règle *promet* : la puissance de sa propre musique, rapportée à celle des données. Tant que la règle est exacte, les deux parts sont égales.

| Tranche de x | √x, au milieu | La règle promet 100 % pour q ≈ | Part expliquée maximale | pour q jusqu'à | soit | ln q / ln x |
|---|---|---|---|---|---|---|
| de 3·10³ à 6·10⁴ | 116 | 0,5 √x | 65,5 ± 1,3 % | 64 | 0,55 √x | 0,44 |
| de 6·10⁴ à 10⁶ | 518 | 0,8 √x | 69,2 ± 1,4 % | 512 | 0,99 √x | 0,50 |
| de 10⁶ à 2·10⁷ | 2 322 | 1,1 √x | 66,8 ± 2,0 % | 2 896 | 1,25 √x | 0,51 |
| de 2·10⁷ à 5·10⁸ | 10 405 | 1,6 √x | 67,1 ± 0,8 % | 23 170 | 2,23 √x | 0,54 |
| de 5·10⁸ à 10¹⁰ | 46 630 | 2,8 √x | 67,4 ± 0,6 % | 262 144 | 5,62 √x | 0,58 |

- **Pour les petits conducteurs, la règle tient, avec le coefficient 1.** Avec tous les conducteurs jusqu'à ln q / ln x = 0,36 (soit q jusqu'à 64, 256, 724 et 2 048 dans les quatre tranches au-dessus de 60 000), le meilleur coefficient global vaut 0,97 ± 0,01 ; 1,02 ± 0,03 ; 1,00 ± 0,02 ; 1,00 ± 0,01, et la part expliquée suit la part promise à moins de cinq points près. Sur toute la plage de 8 000 à 10¹⁰, avec les conducteurs jusqu'à 128 : 1,005 ± 0,009, et 42 % de la musique expliquée.
- **Elle plafonne aux deux tiers.** La part expliquée culmine à 66, 69, 67, 67 et 67 % dans les cinq tranches. Le sommet est atteint pour des conducteurs de l'ordre de √x : un peu plus de la moitié de √x dans la tranche la plus basse, près de six fois √x dans la plus haute. L'exposant ln q / ln x du sommet monte lentement avec x, de 0,44 à 0,58, et nos données ne disent pas où il se stabilise. Le plafond est le même dans quatre sous-bandes de fréquences (de 63 à 68 % dans les trois tranches les plus hautes).
- **C'est l'endroit où elle a tout promis.** La part promise atteint 100 % pour q entre 0,5 et 2,8 fois √x : si la règle valait encore, les conducteurs jusque-là expliqueraient toute la musique. Au sommet, elle en promet 103 à 114 % et n'en tient que les deux tiers ; le meilleur coefficient global y vaut 0,80 à 0,83, le même dans les cinq tranches.
- **Au-delà, elle promet trop.** La part expliquée redescend, s'annule quand q vaut environ x/7 (dans les trois tranches où nos conducteurs vont assez loin pour le voir), et devient négative : retrancher la prédiction ajoute alors de la puissance au lieu d'en enlever.
- **Très loin, elle donne exactement le double.** Pour q bien plus grand que x (la tranche la plus basse, avec tous les conducteurs jusqu'à 1 048 576), le meilleur coefficient vaut 0,500, la ressemblance entre la prédiction et les données 99,99 %, et la part promise 400,6 % : quatre fois la puissance, donc deux fois l'amplitude.

**Pourquoi : chaque paire est comptée deux fois.** Quand Q grandit, le presque Λ ressemble de plus en plus à Λ ; quand Q dépasse largement m, il lui est égal, à un facteur (p − 2)/(p − 1) près. Chaque moitié de la règle compte alors les paires à elle seule : « p premier, et son voisin de droite premier », c'est une paire ; « p premier, et son voisin de gauche premier », c'est la même paire, vue depuis son autre membre. La somme donne deux fois le compte. Ce n'est pas une mesure : c'est une conséquence de la formule, et le calcul la retrouve.

Entre les deux, une identité fait le compte exact. Elle est vraie pour n'importe quelle fonction w (il suffit de développer le dernier produit) :

> Λ(n) Λ(n + h) = Λ(n) w(n + h) + w(n) Λ(n + h) − w(n) w(n + h) + [Λ(n) − w(n)] · [Λ(n + h) − w(n + h)]

Additionnée sur n, elle se lit : les paires = (premier, presque premier) + (presque premier, premier) − (presque premier, presque premier) + (reste, reste). Les deux premiers termes sont la règle. Le troisième ne contient aucun nombre premier, seulement des divisibilités. Le quatrième est le produit de ce que le niveau Q ne voit pas, à gauche et à droite.

- **Le troisième terme est d'abord muet.** Tant que q reste sous √x/8, il porte moins de 1 % de la puissance de la musique dans les quatre tranches au-dessus de 60 000 (1,3 % dans la plus basse). C'est ce qui permet à la règle de marcher.
- **Puis il se réveille.** Au sommet, il en porte 9 à 12 % ; très loin, il vaut la musique elle-même, et c'est lui qui retire le double compte.
- **Avec lui, plus de plafond.** La règle moins le troisième terme explique 76 à 80 % de la musique à l'endroit du sommet, et la part continue de monter jusqu'à 100 %. Mais la fin est une tautologie : quand w = Λ, l'identité dit seulement ΛΛ = ΛΛ + ΛΛ − ΛΛ + 0.
- **Ce qui manque au sommet** est dans le quatrième terme, le produit des deux restes : il porte encore 20 à 24 % de la puissance.

**Des coefficients libres** (figure, C et D). Laissons maintenant un coefficient libre par tranche de conducteurs (ζ, puis les conducteurs jusqu'à 8, de 9 à 16, de 17 à 32, et ainsi de suite), le même pour les 30 écarts, et arrêtons le modèle à un conducteur donné.

- **Arrêté tôt, il retrouve la règle, tranche par tranche.** Pour x entre 10⁶ et 2·10⁷, avec les conducteurs jusqu'à 256, les huit coefficients valent entre 0,97 et 1,09. Dans les trois tranches les plus hautes, arrêtées à 256, 724 et 2 048 (ln q / ln x = 0,36), la moyenne des coefficients vaut 1,01 ± 0,01 ; 0,98 ± 0,01 ; 1,00 ± 0,02. Pris un par un, les 33 coefficients vont de 0,81 à 1,20 et se dispersent un peu plus que leurs erreurs ne le prévoient (χ² = 49 pour 33). La règle n'avait été testée que jusqu'au conducteur 105 : la voici retrouvée jusqu'à 2 048.
- **Arrêté au sommet,** il explique un peu plus que la règle (72 à 75 % selon la tranche, au lieu des deux tiers). Pour x entre 10⁶ et 2·10⁷, ses coefficients descendent de 1, pour les petits conducteurs, à 0,6 environ pour les plus grands.
- **Avec tous les conducteurs jusqu'à un million** (soit x^0,9 dans cette même tranche), les 28 premiers coefficients valent entre 0,45 et 0,55, celui de ζ compris : un demi pour tout le monde. (Les dernières tranches de conducteurs, coupées par la fin de notre liste, tombent plus bas.)

Le coefficient 1 de la règle est donc la propriété d'un modèle arrêté bien avant √x. C'était le cas des sections précédentes : des conducteurs jusqu'à 105 pour x jusqu'à 10¹¹, où ln q / ln x reste sous 0,3 sur l'essentiel de la plage. Dès que les conducteurs approchent x, les coefficients ne sont plus définis un par un : la musique des grands conducteurs peut tenir la place de celle des petits.

**Ce que cela veut dire.** La question de la section précédente a sa réponse, dans la plage mesurée. La règle vaut tant que les conducteurs restent petits devant √x. Poussée jusqu'aux conducteurs de l'ordre de √x, elle explique les deux tiers de la musique des paires, pas plus. Au-delà, elle se met à compter double. Le dernier tiers n'est pas du bruit pour autant : l'identité dit où il est (dans le produit des deux presque Λ et dans le produit des deux restes), mais ces deux termes ne se lisent plus note par note sur les zéros.

**Ce que cela ne veut pas dire.** Rien n'est démontré. Le plafond des deux tiers est une mesure : cinq tranches, de 3 000 à 10¹⁰, une bande de fréquences. Nous ne savons pas si c'est une constante, ni pourquoi deux tiers, ni où s'arrête la lente montée de l'exposant (une réponse possible est venue depuis : section « La carte des conducteurs »). Les spécialistes reconnaîtront dans le presque Λ une « somme de diviseurs tronquée », comme celles de Goldston et Yıldırım. Pour ces sommes, on sait démontrer la valeur moyenne des corrélations avec les nombres premiers jusqu'au niveau √x (par le théorème de Bombieri–Vinogradov) ; ce qu'on mesure ici est l'étage en dessous, les fluctuations autour de cette moyenne, et nous ne savons pas si cette mesure a déjà été faite. Enfin, rien de tout cela ne dit s'il existe une infinité de jumeaux.

Programmes : [`calculs/crible_conducteurs.c`](calculs/crible_conducteurs.c) (le crible, avec ses deux listes de seuils, `seuils_conducteurs.txt` et `seuils_essai.txt`) ; [`calculs/jusquou.py`](calculs/jusquou.py) (la formule, les contrôles et les mesures) ; leurs sorties sont dans [`calculs/jusquou.txt`](calculs/jusquou.txt).

### Jusqu'où, pour les triplets ? Un étage de plus, et les deux tiers retrouvés

![En haut à gauche, la part de la musique des triplets expliquée par la règle quand on prend tous les conducteurs jusqu'à q, pour quatre tranches de x : les courbes ont la même forme que celles des paires, en gris, mais plafonnent entre 35 et 40 % au lieu de deux tiers, puis plongent sous zéro ; à droite, le meilleur coefficient global, qui vaut 1 pour les petits conducteurs puis glisse vers ⅓, quand celui des paires glisse vers ½ ; en bas à gauche, l'étage des paires : dans chaque tranche de x jusqu'à 10¹¹, le coefficient mesuré vaut 1, comme prédit, et 1,9 si l'on oublie le facteur S(H)/S(h) ; à droite, la part expliquée par la règle seule, et par les deux étages : quatre courbes vertes qui montent ensemble jusqu'à 64 à 73 % quand q vaut la racine cubique de x, au niveau du plafond des paires, puis redescendent](jusquou_triplets.png)

La section précédente s'arrêtait sur un plafond : avec tous les conducteurs jusqu'à ceux de l'ordre de √x, la règle explique les deux tiers de la musique des paires, et pas plus. La même règle vaut pour les triplets (p, p + a, p + b), avec trois membres au lieu de deux (section « Et les triplets ? »). Plafonne-t-elle encore aux deux tiers ?

**La même formule, avec trois membres.** Pour les triplets aussi, la règle additionnée sur tous les caractères d'un même conducteur q ne contient plus aucun caractère. Pour un motif H = (0, a, b), un conducteur q de la règle et un nombre m sans facteur commun avec q,

> Σ_χ c_χ(H) · χ(m) = T¹_q(m) + T²_q(m) + T³_q(m), où Tⁱ_q(m) est le poids de m quand il est le i-ème membre du triplet : le produit, sur les facteurs premiers p de q, de −1 si p divise l'un des deux autres membres, et de 2/(p − 3) sinon.

(Pour les quelques p qui divisent un écart du motif, 2/(p − 3) devient 1/(p − 2) ; et p sort de la règle s'il divise tous les écarts, comme 3 pour le motif (0, 6, 12).) Un programme le vérifie classe par classe sur 17 100 cas. Cette fois, le poids d'un membre regarde ses deux voisins à la fois. Additionné sur tous les conducteurs jusqu'à Q et multiplié par S(H), il imite le produit Λ·Λ des deux voisins : une « presque paire ». La règle se dit alors : pour compter les triplets, on compte les p premiers dont les deux voisins forment une presque paire, et on le fait trois fois, une fois par membre.

**Le calcul.** Un nouveau programme fait ce crible jusqu'à 10⁹, pour les 50 triplets de la section « Et les triplets ? » et pour les mêmes 32 seuils de conducteurs, de 1 à 1 048 576 : 42 minutes sur deux cœurs. Il est plus lourd que celui des paires : pour chaque membre premier, il lui faut les diviseurs de ses deux voisins, et tous leurs produits. Trois contrôles :

- **contre la force brute** (les poids calculés classe par classe) : tous les cumuls coïncident à 10⁻¹³ près, pour les 50 triplets jusqu'à 10⁵ avec les conducteurs jusqu'à 4 096, et pour trois triplets jusqu'à 30 000 avec des conducteurs jusqu'à 131 072, bien plus grands que x ;
- **contre les caractères de la section « Plus loin »**, pour les conducteurs jusqu'à 64 : au-dessus de 2·10⁷, les deux prédictions expliquent 7,57 % et 7,55 % de la musique des triplets (en dessous de 60 000, 39 % contre 35 % : comme pour les paires, le nouveau crible suit chaque triplet jusqu'à son dernier membre, même s'il dépasse x, et c'est mieux) ;
- **la limite**, sur quelques triplets, avec des conducteurs jusqu'à 3·10⁷ : le poids des deux voisins de 11 (13 et 17, premiers tous les deux) vaut 5,298 pour 5,299 attendu ; celui des voisins de 31 (33 et 37, dont un seul est premier) vaut −0,001 pour 0.

**Le résultat** (figure, A et B). Mêmes mesures que pour les paires, dans quatre tranches de x, sans rien ajuster. La colonne « petits conducteurs » donne le meilleur coefficient global quand on s'arrête à ln q / ln x = 0,36.

| Tranche de x | √x, au milieu | Coefficient, petits conducteurs | Part expliquée maximale | pour q jusqu'à | soit | ln q / ln x | Paires, même tranche |
|---|---|---|---|---|---|---|---|
| de 3·10³ à 6·10⁴ | 116 | 1,02 ± 0,04 (q ≤ 16) | **39,3 ± 2,1 %** | 64 | 0,6 √x | 0,44 | 65,5 % |
| de 6·10⁴ à 10⁶ | 518 | 0,98 ± 0,03 (q ≤ 64) | **39,2 ± 0,8 %** | 512 | 1,0 √x | 0,50 | 69,2 % |
| de 10⁶ à 2·10⁷ | 2 322 | 1,01 ± 0,03 (q ≤ 256) | **35,3 ± 2,3 %** | 8 192 | 3,5 √x | 0,58 | 66,8 % |
| de 2·10⁷ à 5·10⁸ | 10 405 | 1,00 ± 0,07 (q ≤ 724) | **39,7 ± 1,5 %** | 65 536 | 6,3 √x | 0,60 | 67,1 % |

- **Pour les petits conducteurs, la règle tient encore, avec le coefficient 1** (troisième colonne), et la part expliquée suit la part promise à moins de trois points près. Sur toute la plage de 8 000 à 10⁹, avec les conducteurs jusqu'à 128 : 0,99 ± 0,02.
- **Mais elle plafonne plus bas.** La part expliquée culmine à 39, 39, 35 et 40 % dans les quatre tranches, là où les paires atteignent les deux tiers. Le sommet est atteint, comme pour les paires, pour des conducteurs de l'ordre de √x (ln q / ln x de 0,44 à 0,60). La règle y promet 64 à 79 % de la musique, et en explique 35 à 40 % ; le meilleur coefficient global y vaut 0,74 à 0,82, à peu près comme pour les paires (0,80 à 0,83).
- **Au-delà, elle promet trop, et plus tôt.** La part expliquée s'annule quand q vaut environ x/30 (x/7 pour les paires), dans les trois tranches où nos conducteurs vont assez loin pour le voir, puis devient négative.
- **Très loin, elle compte chaque triplet trois fois.** Quand Q grandit, la presque paire des deux voisins devient une vraie paire, et chacun des trois termes de la règle compte les triplets à lui seul. Le meilleur coefficient glisse donc de 1 vers ⅓ (figure, B), comme celui des paires glissait vers ½. Il y faut des conducteurs bien plus grands que x², parce que les diviseurs des deux voisins se multiplient entre eux ; nos données s'en approchent sans y être : dans la tranche la plus basse, avec tous les conducteurs jusqu'à 1 048 576, le coefficient vaut 0,32 et la part promise 965 % (pour ⅓ et 900 % à la limite).

**Pourquoi plus bas : il manque un étage.** Voici une image. Écrivons chaque membre comme « presque premier + reste » : le reste est ce que les petits diviseurs ne voient pas. Pour une paire, le produit des deux membres a quatre termes. La règle retient ceux qui ont un seul reste ; il ne lui manque que le terme « reste × reste » (c'est l'identité de la section précédente). Pour un triplet, le produit a huit termes. La règle retient encore ceux qui ont un seul reste. Mais il lui en manque maintenant quatre, dont trois ont deux restes : or deux membres qui s'écartent ensemble de leur moyenne, c'est la musique propre d'une paire. (Ce n'est qu'une image : dans la règle des triplets, la presque paire n'est pas exactement un produit de deux presque premiers.) D'où l'idée d'un deuxième étage.

**L'étage des paires** (figure, C). Un triplet (p, p + a, p + b) contient trois paires, d'écarts a, b et b − a. D'après Hardy et Littlewood, une paire d'écart h devient un triplet de motif H, quand on lui ajoute le troisième membre, dans la proportion S(H)/S(h), divisée par ln x. Là où les paires d'écart h sont en excès, les triplets doivent donc l'être aussi, dans cette proportion. En additionnant les trois paires, on compte trop. À ce volume, chaque paire apporte deux fois S(H) fois la musique de ζ, une fois par membre : six fois S(H) pour les trois paires, quand la règle des triplets en demande trois fois S(H). On en retranche donc trois. Prédiction, sans aucun coefficient ajusté :

> musique du triplet H ≈ somme, sur ses trois paires, de S(H)/S(h) fois la musique de la paire d'écart h, moins 3·S(H) fois la musique de ζ.

On la confronte aux comptes de la section « Plus loin », qui vont jusqu'à 10¹¹ (les paires et les triplets y viennent du même crible), au-dessus de 60 000. La dernière tranche chevauche la précédente.

| Tranche de x | Coefficient mesuré (1 prédit) | Sans le facteur S(H)/S(h) | Part expliquée par ζ seul | Part expliquée avec les paires |
|---|---|---|---|---|
| de 6·10⁴ à 10⁶ | 1,01 ± 0,02 | 1,82 ± 0,08 | 7 % | **38,0 ± 0,6 %** |
| de 10⁶ à 2·10⁷ | 1,00 ± 0,01 | 1,87 ± 0,03 | 4 % | **27,6 ± 1,1 %** |
| de 2·10⁷ à 5·10⁸ | 1,00 ± 0,01 | 1,93 ± 0,04 | 2 % | **23,7 ± 1,6 %** |
| de 5·10⁸ à 10¹⁰ | 1,02 ± 0,01 | 1,92 ± 0,04 | 2 % | **20,9 ± 0,5 %** |
| de 5·10⁹ à 10¹¹ | 1,05 ± 0,04 | 2,09 ± 0,08 | 1 % | **18,9 ± 0,4 %** |

- **Le coefficient vaut 1** : 0,998 ± 0,010 sur toute la plage, de 60 000 à 10¹¹, pour les 50 triplets ensemble (motif par motif, de 0,84 à 1,20).
- **Le facteur S(H)/S(h) est nécessaire.** Il va de 1,08 à 3,38 selon la paire. Sans lui, le coefficient vaudrait 1,91 ± 0,03. Et il est le bon d'un bout à l'autre : si l'on range les 150 paires en trois groupes, selon la taille de ce facteur, et qu'on laisse un coefficient libre par groupe, on trouve 1,01 ± 0,02, 1,03 ± 0,02 et 0,96 ± 0,02.
- **Le « moins trois » aussi** : laissé libre, le coefficient de ζ vaut 1,02 ± 0,02 (et celui des paires 1,00 ± 0,01).
- **La part expliquée décroît avec x**, de 38 à 19 % : à peu près comme 4,5 / ln x. C'est attendu : une paire devient un triplet une fois sur ln x environ, et plus cette chance est faible, plus la fluctuation des triplets vient du troisième membre lui-même, que cet étage remplace par sa moyenne.
- **Un contrôle.** Dans ces fichiers, chaque paire est comptée quand son premier membre est sous x ; pour la paire (p + a, p + b), le compte exact voudrait p sous x. Un calcul en force brute jusqu'à 2,5·10⁷ fait les deux : au-dessus de 60 000, la part expliquée change de moins de 0,2 point. En dessous (de 3 000 à 60 000), le compte exact donne 49 %, coefficient 1,02.

Ce coefficient 1 n'apprend rien de neuf sur les zéros. Il dit que la conjecture de Hardy et Littlewood, écrite pour les moyennes, tient aussi pour les fluctuations, d'un étage au suivant : l'écart des triplets suit l'écart de leurs paires, dans la proportion prévue. Et cet étage ne lit pas les zéros : il prend la musique des paires telle qu'on la mesure.

**Le deuxième étage, à tous les niveaux** (figure, D). Dans l'étage des paires, le troisième membre est remplacé par sa moyenne. La règle, elle, traite mieux les membres qu'elle remplace : elle regarde leurs diviseurs jusqu'à Q. Faisons de même. Quand deux membres sont premiers, la chance qu'un nombre premier p divise le troisième n'est plus 1/p, mais 1/(p − 2) : les deux premiers interdisent deux classes sur p. D'où le poids du troisième membre m : le produit, sur les facteurs premiers p d'un conducteur q, de −1 si p divise m, et de 1/(p − 3) sinon (avec les mêmes exceptions que plus haut pour les p qui divisent un écart du motif). On l'additionne sur tous les conducteurs jusqu'à Q, et on le multiplie par S(H)/S(h). Pour Q = 1, ce poids vaut la moyenne : c'est l'étage des paires. Quand Q grandit, il devient un presque Λ. La prédiction à deux étages, au niveau Q, s'écrit :

> musique du triplet ≈ (deux membres premiers, le troisième presque premier) − (un membre premier, les deux autres en presque paire),

le premier terme additionné sur les trois paires, le second sur les trois membres. Le second terme est la règle, avec un signe moins : chaque membre premier figure dans deux paires, si bien que le premier terme contient déjà deux fois ce que la règle contient, et l'on en retranche une. (Pour Q = 1, c'est le « moins trois » de tout à l'heure.) Un seul niveau Q pour les deux termes, et toujours aucun coefficient ajusté.

Un troisième programme calcule le premier terme jusqu'à 10⁹, pour les mêmes 32 seuils : 2 minutes seulement, car les paires de nombres premiers sont rares. Trois contrôles :

- **contre la force brute** : tous les cumuls coïncident à 10⁻¹³ près, pour les 50 triplets, jusqu'à 10⁵ avec les conducteurs jusqu'à 4 096, et jusqu'à 30 000 avec des conducteurs jusqu'à 131 072 ;
- **pour Q = 1**, il redonne l'étage des paires compté exactement : 49, 38 et 28 % dans les trois premières tranches, comme la force brute ;
- **très loin**, quand Q dépasse largement x, le premier terme vaut trois fois la musique des triplets, comme il se doit : meilleur coefficient 0,333, ressemblance 99,99 % dans la tranche la plus basse.

| Tranche de x | Règle seule | Étage des paires (Q = 1) | Deux étages, au mieux | pour q jusqu'à | soit | ln q / ln x | Paires, même tranche |
|---|---|---|---|---|---|---|---|
| de 3·10³ à 6·10⁴ | 39,3 % | 49,2 % | **73,2 ± 1,2 %** | 16 | 0,7 ∛x | 0,29 | 65,5 % |
| de 6·10⁴ à 10⁶ | 39,2 % | 38,1 % | **66,4 ± 0,8 %** | 64 | 1,0 ∛x | 0,33 | 69,2 % |
| de 10⁶ à 2·10⁷ | 35,3 % | 27,6 % | **64,5 ± 1,1 %** | 128 | 0,7 ∛x | 0,31 | 66,8 % |
| de 2·10⁷ à 5·10⁸ | 39,7 % | 23,8 % | **65,6 ± 1,1 %** | 512 | 1,1 ∛x | 0,34 | 67,1 % |

- **Les deux tiers, de nouveau.** Au-dessus de 60 000, la part expliquée culmine à 66, 64 et 66 %, pour 69, 67 et 67 % chez les paires (en dessous de 60 000 : 73 %). Le plafond est le même dans quatre sous-bandes de fréquences (de 63 à 70 % au-dessus de 60 000).
- **Au sommet, les chiffres des paires.** Le meilleur coefficient global y vaut 0,79 à 0,85 (0,80 à 0,83 pour les paires), et la prédiction y promet 107 à 119 % de la musique (103 à 114 % pour les paires).
- **Mais à un autre niveau : la racine cubique.** Le sommet est atteint pour ln q / ln x entre 0,29 et 0,34, soit des conducteurs de 0,7 à 1,1 fois ∛x. Pour les paires, c'était √x. Deux membres : x^(1/2). Trois membres : x^(1/3).
- **Un seul niveau suffit.** Si l'on donne aux deux termes des niveaux différents (32 × 32 couples de seuils), on trouve au mieux 73, 66, 65 et 67 % : rien de plus.
- **Au-delà, la prédiction se défait**, comme la règle : la part expliquée redescend, et s'annule vers q = x^0,8. Très loin, chacun des deux termes compte trois fois les triplets, et leur différence ne contient plus rien.
- **Et le terme sans aucun nombre premier ?** Pour les paires, l'identité avait un troisième terme (presque premier, presque premier), qui portait 9 à 12 % de la puissance au sommet. Son analogue remplace ici les trois membres à la fois. Nous l'avons calculé jusqu'à 3·10⁷ (11 minutes : il faut cette fois passer par tous les entiers). Il est muet : au sommet, il porte moins de 0,2 % de la puissance (0,001 % entre 10⁶ et 2·10⁷), et n'atteint 1 % que pour q entre x^0,45 et x^0,68, selon la tranche. L'ajouter ne change pas le sommet. Le tiers qui manque n'est donc pas là.

**Ce que cela veut dire.** Pour les triplets, la règle seule plafonne plus bas que pour les paires : 35 à 40 %. Mais ce n'est pas le même jeu. Une paire n'a qu'un étage en dessous d'elle, les nombres premiers ; un triplet en a deux, les nombres premiers et les paires. Quand on lui donne ses deux étages, le triplet retrouve les chiffres de la paire : deux tiers de la musique expliqués, un coefficient de 0,8 au sommet, et un sommet atteint quand les conducteurs valent ∛x au lieu de √x. La musique des nombres premiers a donc des étages : les nombres premiers entendent les zéros, les paires entendent les nombres premiers, les triplets entendent les nombres premiers et les paires. Et, dans ces deux cas, la même proportion : connaissant tout ce qui est en dessous, et les petits diviseurs jusqu'à la bonne racine de x, on explique les deux tiers de ce qui est au-dessus.

**Ce que cela ne veut pas dire.** Rien n'est démontré. Deux tiers pour les paires, deux tiers pour les triplets : ce sont deux mesures qui se ressemblent, pas une loi. Nous ne savons ni pourquoi deux tiers, ni si c'est une constante (64 à 66 % ici au-dessus de 60 000, 67 à 69 % pour les paires, 73 % dans la tranche la plus basse), ni ce que donneraient les quadruplets avec leurs trois étages (un sommet vers x^(1/4) ?). Le deuxième étage ne lit pas les zéros un par un : il part des paires de nombres premiers telles qu'elles sont. Ce que les zéros expliquent seuls, note par note, reste la règle : 35 à 40 % pour les triplets. Les spécialistes reconnaîtront dans ces poids des sommes de diviseurs tronquées, comme celles de Goldston et Yıldırım ; nous ne savons pas si ces mesures ont déjà été faites. Et rien de tout cela ne dit s'il existe une infinité de triplets de nombres premiers, ni de jumeaux.

Programmes : [`calculs/crible_conducteurs_triplets.c`](calculs/crible_conducteurs_triplets.c) (la règle) ; [`calculs/crible_etages_triplets.c`](calculs/crible_etages_triplets.c) (le deuxième étage et l'étage zéro, avec les facteurs S(H)/S(h) de [`calculs/motifs_poids.txt`](calculs/motifs_poids.txt)) ; [`calculs/jusquou_triplets.py`](calculs/jusquou_triplets.py) (la formule, les contrôles, les mesures) ; leurs sorties sont dans [`calculs/jusquou_triplets.txt`](calculs/jusquou_triplets.txt).

### Et les quadruplets ? Trois étages, et encore les deux tiers

![En haut à gauche, pour les quadruplets entre 2·10⁷ et 5·10⁸, la part de la musique expliquée selon le plus grand conducteur : la règle seule reste sous 23 %, deux étages montent à 35 %, trois étages à 67 %, au niveau des deux tiers, quand q vaut la racine quatrième de x ; à droite, les trois étages dans les quatre tranches de x ; en bas à gauche, la part maximale avec tous les étages, tranche par tranche, pour les paires, les triplets et les quadruplets : les trois se rejoignent près des deux tiers dans les tranches hautes ; à droite, l'échelle : environ deux tiers avec tous les étages, un peu plus d'un tiers quand il en manque un, un cinquième quand il en manque deux](etages_quadruplets.png)

Deux membres : un étage, un sommet vers √x, deux tiers. Trois membres : deux étages, un sommet vers ∛x, deux tiers. La section précédente demandait ce que donneraient quatre membres. Un quadruplet (p, p + a, p + b, p + c) a trois étages en dessous de lui : ses quatre membres, ses six paires, ses quatre triplets. Si la même proportion tient, il doit retrouver les deux tiers avec ses trois étages, pour des conducteurs de l'ordre de la racine quatrième de x.

**Le principe, pour n'importe quel étage.** On garde certains membres tels quels, et l'on remplace les autres, ensemble, par leur densité vue jusqu'au niveau Q, sachant que les membres gardés sont premiers. Pour chaque nombre premier p, on connaît la chance que p divise l'un des membres remplacés ; le poids vaut −1 si c'est le cas, et un nombre positif sinon, choisi pour que la moyenne soit nulle : (nombre de membres remplacés)/(p − 4) pour un quadruplet, aux exceptions habituelles près. On additionne les produits de ces poids sur les conducteurs jusqu'à Q, et l'on multiplie par le facteur de Hardy et Littlewood qui fait passer des membres gardés au quadruplet entier. L'étage j rassemble toutes les façons de garder j membres : T1 est la règle (un membre premier, quatre façons), T2 l'étage des paires (six façons), T3 celui des triplets (quatre façons). Les prédictions, avec un seul niveau Q et sans aucun coefficient ajusté :

> un étage : T1 ; deux étages : T2 − 2·T1 ; trois étages : T3 − T2 + T1.

Les coefficients 2 et −1 ne sont pas ajustés : ce sont ceux qui comptent chaque écart une fois et une seule. Un membre premier figure dans trois paires et dans trois triplets ; une paire figure dans deux triplets. Dans T3 − T2 + T1, l'écart d'un membre est donc compté 3 − 3 + 1 = 1 fois, celui d'une paire 2 − 1 = 1 fois, celui d'un triplet une fois. Pour les triplets de la section précédente, la même règle donne T2 − T1.

**Le calcul.** Un programme général fait ce crible pour deux, trois ou quatre membres. On lui donne les 20 quadruplets admissibles (0, a, b, c) avec c ≤ 16, dont (0, 2, 6, 8), et 34 seuils de conducteurs, de 1 à 262 144, plus serrés en bas puisque le sommet attendu est bas. Jusqu'à 5·10⁸ : 21 minutes sur deux cœurs. Puis, pour voir une tranche de plus, dix de ces motifs (un sur deux, dont (0, 2, 6, 8)) ont été poussés de 5·10⁸ à 10¹⁰, avec les conducteurs jusqu'à 65 536 : 2 heures, en trois passes reprises l'une après l'autre (un calcul repris donne le même fichier, octet pour octet, qu'un calcul fait d'une traite). Quatre contrôles :

- **contre la force brute**, pour les trois étages et les 20 motifs : jusqu'à 10⁵ avec les conducteurs jusqu'à 4 096, et jusqu'à 30 000 avec des conducteurs jusqu'à 131 072, tous les cumuls coïncident à 10⁻⁹ près ;
- **sur les triplets**, il redonne les nombres des deux programmes de la section précédente, jusqu'à 3·10⁷ : à 10⁻¹³ près pour la règle, à 10⁻⁸ près pour le deuxième étage (les facteurs de Hardy et Littlewood n'y sont pas calculés de la même façon) ;
- **pour Q = 1**, la prédiction à trois étages dit qu'un quadruplet entend ses quatre triplets, moins ses six paires, plus ses quatre membres : le meilleur coefficient vaut 1,00, 1,04, 1,06 et 1,01 dans les quatre tranches, pour 1 prédit (un peu au-dessus dans les deux tranches du milieu) ;
- **très loin**, quand Q dépasse largement x, T3 vaut quatre fois la musique des quadruplets, comme il se doit : coefficient 0,250, ressemblance 99,96 % dans la tranche la plus basse.

**Le résultat** (figure). Mêmes mesures, mêmes tranches de x.

| Tranche de x | Un étage (la règle) | Deux étages | Trois étages, au mieux | pour q jusqu'à | soit | ln q / ln x | Triplets, deux étages | Paires |
|---|---|---|---|---|---|---|---|---|
| de 3·10³ à 6·10⁴ | 17 % | 38 % | **77,5 ± 0,7 %** | 16 | 1,5 ∜x | 0,29 | 73,2 % | 65,5 % |
| de 6·10⁴ à 10⁶ | 23 % | 40 % | **73,3 ± 1,1 %** | 45 | 2,0 ∜x | 0,30 | 66,4 % | 69,2 % |
| de 10⁶ à 2·10⁷ | 19 % | 36 % | **67,8 ± 0,8 %** | 45 | 0,9 ∜x | 0,25 | 64,5 % | 66,8 % |
| de 2·10⁷ à 5·10⁸ | 22 % | 35 % | **66,8 ± 2,1 %** | 90 | 0,9 ∜x | 0,24 | 65,6 % | 67,1 % |
| de 5·10⁸ à 10¹⁰ (dix motifs) | – | 30 % | **67,1 ± 1,4 %** | 512 | 2,4 ∜x | 0,29 | – | 67,4 % |

- **Les deux tiers, encore, dans les tranches hautes.** Entre 10⁶ et 5·10⁸, les trois étages expliquent au mieux 68 et 67 % de la musique des quadruplets ; les triplets, avec leurs deux étages, 64 et 66 % ; les paires, avec leur règle, 67 et 67 %. Le plafond est le même dans quatre sous-bandes de fréquences (de 66 à 71 %).
- **Les tranches basses donnent plus** : 77 et 73 % sous 10⁶. Les quadruplets y sont rares (quelques dizaines par motif sous 60 000), et les triplets donnaient déjà 73 % dans la tranche la plus basse.
- **Plus loin, la descente s'arrête.** Entre 5·10⁸ et 10¹⁰, pour dix motifs, les trois étages expliquent au mieux 67,1 ± 1,4 % de la musique (de 65 à 67 % selon la sous-bande de fréquences). Ces dix motifs donnaient 66,7 et 67,9 % dans les deux tranches précédentes. Trois tranches de suite au même niveau, de 10⁶ à 10¹⁰ : la part ne descend plus.
- **Le sommet est à la racine quatrième.** Il est atteint pour ln q / ln x entre 0,24 et 0,30, soit des conducteurs de 0,9 à 2,4 fois ∜x, sur un plateau large (dans la dernière tranche, la part reste à moins d'un point de son maximum pour q de 256 à 724). Deux membres : x^(1/2). Trois : x^(1/3). Quatre : x^(1/4).
- **Au sommet, les mêmes chiffres.** Le meilleur coefficient global y vaut 0,78 à 0,85, et la prédiction y promet 107 à 122 % de la musique : comme pour les paires et pour les triplets.
- **Une échelle.** Avec tous ses étages, un k-uplet retrouve environ deux tiers. Quand il en manque un, un peu plus d'un tiers : 35 à 40 % pour les triplets avec la règle seule, 35 à 40 % pour les quadruplets avec deux étages (30 ± 3 % dans la dernière tranche, sur dix motifs). Quand il en manque deux, un cinquième : 17 à 23 % pour les quadruplets avec la règle seule (entre 2·10⁷ et 5·10⁸, ce maximum est atteint à notre dernier seuil, 262 144 ; au-delà de 5·10⁸, nos conducteurs s'arrêtent trop tôt pour le mesurer).
- **Le terme sans aucun nombre premier reste muet** : calculé jusqu'à 3·10⁷ (4 minutes), il porte moins de 0,1 % de la puissance au sommet.

**Ce que cela veut dire.** Trois cas, la même image. Pour entendre la musique d'un k-uplet, il faut tous les étages en dessous de lui : ses membres, ses paires, ses triplets. Avec eux, et les petits diviseurs jusqu'à la racine k-ième de x, on explique environ les deux tiers de sa musique ; chaque étage qui manque en coûte à peu près la moitié. La règle des conducteurs, celle qui lit les zéros note par note, n'est que le premier étage : elle suffit pour les paires, elle explique 35 à 40 % pour les triplets, et 17 à 23 % pour les quadruplets.

**Ce que cela ne veut pas dire.** Rien n'est démontré. Trois mesures qui se ressemblent ne font toujours pas une loi : nous ne savons pas pourquoi deux tiers, ni si c'est une constante (la section suivante propose une réponse). Pour les quadruplets, la part descend dans les tranches basses, puis reste au même niveau dans les trois tranches hautes (68, 67 et 67 %) : trois tranches, dont la dernière sur dix motifs seulement, ne prouvent pas qu'elle y reste. Dans cette dernière tranche, nos conducteurs s'arrêtent à 65 536 : la règle seule n'y est pas mesurée. Les racines (√x, ∛x, ∜x) sont lues sur des sommets larges, avec des seuils espacés d'un facteur √2 : « de l'ordre de » est le mot juste. Les étages 2 et 3 ne lisent pas les zéros un par un : ils partent des paires et des triplets de nombres premiers tels qu'ils sont. Nous ne savons pas si ces mesures existent déjà. Et rien de tout cela ne dit s'il existe une infinité de quadruplets, de triplets ou de jumeaux.

Programmes : [`calculs/crible_etages.c`](calculs/crible_etages.c) (tous les étages, pour deux, trois ou quatre membres) ; [`calculs/etages.py`](calculs/etages.py) (les facteurs de Hardy et Littlewood, les contrôles, les mesures), avec [`calculs/motifs_quadruplets.txt`](calculs/motifs_quadruplets.txt), [`calculs/poids_quadruplets.txt`](calculs/poids_quadruplets.txt) et [`calculs/seuils_quadruplets.txt`](calculs/seuils_quadruplets.txt) ; leurs sorties sont dans [`calculs/etages.txt`](calculs/etages.txt).

### La carte des conducteurs : où chante la musique, et d'où viennent les deux tiers

![En haut à gauche, la carte : un tableau de 25 × 25 cases, une par couple de paquets de conducteurs, coloré selon la part de la musique des paires que porte chaque case ; tout le coin en bas à gauche est blanc (silence), et au-delà d'une droite q₁q₂ = x/95 les cases ont toutes à peu près la même teinte ; deux traits pleins marquent la règle des conducteurs à son maximum : elle lit une fois un « L » (68 % de la musique), deux fois un carré (12 %), jamais un coin (20 %) ; en haut à droite, selon le plus grand conducteur lu, la part expliquée par la règle, qui suit la part des cases lues une fois, la puissance du coin qui décroît et celle du carré qui croît, chacune suivant une aire ; en bas, pour les paires, les triplets et les quadruplets, les parts mesurées dans les sections précédentes (points) et un calcul de volumes (traits) qui les suit d'un bout à l'autre](carte_conducteurs.png)

Trois familles, et trois fois la même phrase : nous ne savons pas pourquoi deux tiers. Pour le savoir, il faut regarder où se trouve la musique. La règle des conducteurs découpe un membre de la paire selon ses petits diviseurs et prend l'autre tel qu'il est. Ici, on découpe les deux membres à la fois.

**Le tableau.** Le « presque Λ » de niveau Q (section « Jusqu'où ? ») est une somme sur les conducteurs q jusqu'à Q. On la coupe en paquets : q = 1 ; q = 3 ; puis des octaves, de 4 à 8, de 8 à 16, et ainsi de suite jusqu'à 2²⁴ (16,8 millions) ; et un « reste » pour tout ce qui est au-delà. Chaque membre de la paire (p, p + h) devient une somme de 25 morceaux, et le produit des deux un tableau de 25 × 25 cases : dans chaque case, ce que donnent ensemble un paquet de conducteurs du premier membre et un paquet du second. La somme des 625 cases est le compte des paires lui-même, donc aussi sa musique : c'est une identité, que le programme vérifie à 10⁻¹⁰ près.

Sur ce tableau, la règle des conducteurs jusqu'à Q a une forme. Pour chaque paquet de conducteurs jusqu'à Q d'un membre, elle prend l'autre membre tout entier : une bande verticale et une bande horizontale, qui dessinent un « L ». Là où les deux bandes se croisent, sur le carré où les deux conducteurs sont jusqu'à Q, elle compte deux fois : c'est le terme w·w' que l'identité de la section « Jusqu'où ? » retranchait. Et elle ne lit jamais le coin où les deux conducteurs dépassent Q : c'est le terme « reste × reste ».

**Le calcul.** Pour chaque entier impair et chacun des 30 écarts, il faut 24 × 24 produits. Jusqu'à 10¹⁰ : 1 h 49 sur deux cœurs, en cinq passes reprises l'une après l'autre (un calcul repris donne le même fichier, octet pour octet, qu'un calcul fait d'une traite). Trois contrôles :

- **contre la force brute** : jusqu'à 10⁵ avec les conducteurs jusqu'à 512, jusqu'à 30 000 avec les conducteurs jusqu'à 131 072, et jusqu'à 2 000 avec les 6,8 millions de conducteurs jusqu'à 2²⁴, énumérés un à un. Toutes les cases coïncident à 10⁻⁹ près ;
- **contre la section « Jusqu'où ? »** : la règle relue sur la carte (le L, plus deux fois le carré) redonne les parts publiées, aux 19 seuils communs et dans les cinq tranches, à 10⁻¹¹ près. Ce sont deux programmes différents ;
- **la somme des contributions** des 625 cases vaut 100 %, comme il se doit.

**Ce qu'on voit** (panneau A, tranche de 2·10⁷ à 5·10⁸).

- **Un grand silence.** Tant que le produit q₁q₂ des deux conducteurs est petit devant x, la case ne porte rien : moins de 0,01 % de la musique. La frontière est une droite sur la carte : q₁q₂ ≈ x/95. Entre eux, les petits conducteurs ne font pas de musique : la note d'un petit conducteur q₁, celle des fonctions L des sections précédentes, ne s'entend que face aux très grands conducteurs de l'autre membre, à partir de x/(95·q₁). Ce sont les deux bras du L.
- **Au-delà, la musique est partout, et partout pareille.** Chaque case (une octave par une octave) porte à peu près la même part, 0,25 % en moyenne, jusqu'à des conducteurs de l'ordre de x/5. Loin des bords, les cases diffèrent entre elles de 23 % de leur valeur (écart-type), pour une incertitude de 19 % sur chacune : aux erreurs de mesure près, le remplissage est uniforme. Aucune case ne domine ; la plus lourde porte 0,4 %. La musique des paires n'habite pas quelques petits conducteurs : elle est étalée sur 348 cases.
- **Deux lignes à part.** La ligne q = 1 est plus lourde : c'est la part de ζ, 10 % de la musique dans cette tranche. La ligne du conducteur 3 est vide (0,0 % en tout) : 3 ne porte aucun caractère pair, et la règle l'ignore.

**Pourquoi ces bords.** Une case est une somme de fonctions périodiques : le produit d'un terme de conducteur q₁ et d'un terme de conducteur q₂ se répète avec la période q₁q₂. Sommée jusqu'à x, une fonction de période P oscille, comme fonction de ln x, à la fréquence 2πx/P et à ses multiples. Notre bande écoute les fréquences de 50 à 6000 : elle n'entend rien tant que P est plus petit que x/1000 environ. Le bord du bas doit donc suivre la fréquence écoutée. Il la suit : dans les quatre sous-bandes, de la plus grave (50 à 200) à la plus aiguë (2500 à 6000), il passe de q₁q₂ ≈ x/56 à x/200, x/840 et x/3 200, et il recule de même dans les cinq tranches. Quand P dépasse x, la somme n'a pas fini sa première période : elle avance comme une marche au hasard, avec la même variance pour chaque couple d'octaves. Ce serait la raison du remplissage uniforme. Enfin, les conducteurs comparables à x, ou plus grands, n'ont presque plus rien à distinguer parmi les entiers jusqu'à x : c'est le bord du haut. Ce sont des raisons de physicien, pas des démonstrations.

**Ce que la règle lit** (panneau B). Si les trois morceaux de la carte (le L, le carré, le coin) chantent sans se ressembler, la part expliquée par la règle doit être la somme des cases du L, celles qu'elle lit une fois. C'est ce qu'on mesure, à tous les niveaux et dans les cinq tranches : l'écart entre les deux est de 0,7 point en moyenne, de 3,6 points au plus. Dans la tranche de 2·10⁷ à 5·10⁸ :

| q jusqu'à | θ = ln q / ln x | Règle : part expliquée | Cases lues une fois (le L) | Carré lu deux fois, \|a\|² | Coin jamais lu, \|c\|² |
|---|---|---|---|---|---|
| 64 | 0,22 | 27,0 ± 3,4 % | 27,1 % | 0,0 % | 73,0 % |
| 512 | 0,34 | 44,2 ± 2,7 % | 44,2 % | 0,1 % | 55,7 % |
| 4 096 | 0,45 | 61,3 ± 0,7 % | 61,4 % | 2,0 % | 36,5 % |
| 32 768 | 0,56 | **66,4 ± 0,7 %** | 68,2 % | 12,5 % | 20,6 % |
| 262 144 | 0,67 | 59,2 ± 1,9 % | 58,5 % | 31,1 % | 9,6 % |
| 2 097 152 | 0,79 | 36,9 ± 0,9 % | 36,8 % | 60,1 % | 2,6 % |

Le plafond se lit donc sur la carte. Au mieux, pour q jusqu'à 32 768, le L contient 68 % de la musique, le carré 12 %, le coin 20 %. Lire plus de conducteurs vide le coin, mais grossit le carré compté deux fois ; en lire moins fait l'inverse.

**Un calcul d'aires.** Sur une carte remplie uniformément, ces deux pertes sont des aires. Mesurons les conducteurs par θ = ln q / ln x, et appelons A le bord du haut (θ ≤ A) et c celui du bas (θ₁ + θ₂ ≥ c). Le coin est un carré de côté A − θ. Le carré compté deux fois ne chante que là où il dépasse le bord du bas : un triangle, d'aire (2θ − c)²/2. Les deux puissances mesurées suivent ces deux lois (traits fins du panneau B), ce qui donne A et c dans chaque tranche :

| Tranche de x | Bord du haut : q jusqu'à | Bord du bas : q₁q₂ à partir de | Les deux aires : au mieux | en θ = | Règle mesurée, au mieux | en θ = |
|---|---|---|---|---|---|---|
| de 3·10³ à 6·10⁴ | x / 5,5 (A = 0,82) | x / 81 (c = 0,54) | 67,6 % | 0,43 | 65,5 ± 1,3 % | 0,44 |
| de 6·10⁴ à 10⁶ | x / 7,0 (A = 0,84) | x / 103 (c = 0,63) | 68,0 % | 0,50 | 69,2 ± 1,4 % | 0,50 |
| de 10⁶ à 2·10⁷ | x / 4,5 (A = 0,90) | x / 86 (c = 0,71) | 67,5 % | 0,52 | 66,8 ± 2,0 % | 0,51 |
| de 2·10⁷ à 5·10⁸ | x / 5,1 (A = 0,91) | x / 95 (c = 0,75) | 67,0 % | 0,55 | 67,1 ± 0,8 % | 0,54 |
| de 5·10⁸ à 10¹⁰ | x / 4,9 (A = 0,93) | x / 97 (c = 0,79) | 67,1 % | 0,57 | 67,4 ± 0,6 % | 0,58 |

Reste à choisir θ pour perdre le moins possible : (A − θ)² + (2θ − c)²/2 est minimal en θ = (A + c)/3. Si la région est un triangle (c = A), ce minimum vaut le tiers de son aire, quels que soient A et c :

> part expliquée maximale = 1 − 1/3 = **deux tiers**, exactement.

Par exemple, pour A = c = 1 : l'aire du triangle vaut 1/2 ; en θ = 2/3, le coin vaut 1/9 et le carré compté deux fois 1/18 ; leur somme, 1/6, est le tiers de 1/2.

Ici c est un peu plus petit que A : la région est un triangle écorné, et le même calcul donne 62 à 65 % selon la tranche ; la ligne de ζ, toujours lue une fois, ajoute quelques points (le compte complet est dans le tableau suivant).

Le sommet, lui, n'est pas en √x. Il est en θ = (A + c)/3 : 0,45, 0,49, 0,54, 0,56 et 0,57 dans les cinq tranches, pour 0,44, 0,50, 0,51, 0,54 et 0,58 mesurés. Autrement dit, le meilleur conducteur vaut à peu près x^(2/3)/8 : 0,6 fois √x dans la tranche la plus basse, 4,6 fois dans la plus haute (0,6 et 5,6 mesurés). C'est la « lente montée de l'exposant » de la section « Jusqu'où ? ». Les deux bords sont à distance fixe de x (environ x/5 et x/95) : en θ, ils se rapprochent de 1 quand x grandit. Si cela continue, le sommet glisse lentement de √x vers x^(2/3).

**L'échelle, par la même géométrie** (panneau C). Pour un triplet, la carte devient un cube : une cellule par triple de niveaux (θ₁, θ₂, θ₃). Pour un quadruplet, elle a quatre dimensions. Supposons la même région, remplie uniformément : chaque θ jusqu'à A, et leur somme à partir de c. Un étage garde certains membres tels quels et remplace les autres, ensemble, par leur densité de niveau Q : il lit les cellules où les membres remplacés ont un conducteur commun jusqu'à Q, c'est-à-dire où la somme de leurs niveaux ne dépasse pas ln Q / ln x. On compte combien de fois chaque cellule est lue par chaque assemblage d'étages des sections précédentes (T1 ; T2 − T1 pour un triplet ; T2 − 2·T1 et T3 − T2 + T1 pour un quadruplet) : une fois, c'est juste ; zéro, deux ou plus, c'est une erreur. La part expliquée est la part du volume lue une fois.

Il faut y ajouter les faces du cube : les cellules où un membre reste au niveau 1. Ce sont les musiques des sous-motifs, celles des trois paires dans un triplet, celle de ζ dans une paire. Leur poids se mesure : c'est la part expliquée pour q = 1, le premier point de chaque courbe. On ne met rien d'autre dans le calcul ; A et c viennent de la carte des paires.

| Tranche de 2·10⁷ à 5·10⁸ | Mesuré, au mieux | en θ = | Calculé, au mieux | en θ = | Écart moyen entre les deux courbes |
|---|---|---|---|---|---|
| Paires, la règle | 67,1 % | 0,54 | 68,6 % | 0,54 | 2,7 points |
| Triplets, la règle seule | 39,7 % | 0,60 | 39,5 % | 0,62 | 1,4 points |
| Triplets, deux étages | 65,6 % | 0,34 | 67,1 % | 0,34 | 1,8 points |
| Quadruplets, la règle seule | 22,3 % | 0,67 | 19,5 % | 0,64 | 0,9 points |
| Quadruplets, deux étages | 35,1 % | 0,34 | 34,6 % | 0,37 | 3,0 points |
| Quadruplets, trois étages | 66,8 % | 0,24 | 68,4 % | 0,24 | 2,4 points |

Les six courbes sont retrouvées d'un bout à l'autre, pas seulement leurs sommets, et les sommets en x^(1/2), x^(1/3) et x^(1/4) avec elles. Le calcul redonne aussi deux nombres que les sections précédentes relevaient sans les expliquer, le meilleur coefficient global et la puissance promise au sommet. Sur le triangle idéal, ils valent 0,8 et 10/9, soit 111 %. Dans cette tranche : 0,83 et 105 % calculés (0,82 et 108 % mesurés) pour les paires, 0,80 et 113 % calculés (0,80 et 112 % mesurés) pour les triplets avec deux étages, 0,80 et 113 % calculés (0,82 et 109 % mesurés) pour les quadruplets avec trois. Dans les tranches plus basses, le calcul est trop optimiste : l'écart moyen passe de 2,0 points ici à 3,5, 4,3 et 6,4 points en descendant (jusqu'à 11 points sur un sommet dans la plus basse), là où les bords sont flous à l'échelle de la carte.

**Ce que cela change.**

- **Les deux tiers des paires ont une raison** : c'est la part d'un triangle qu'un L peut couvrir sans rien compter deux fois.
- **L'échelle n'est pas une loi de plus.** « Deux tiers, un tiers, un cinquième » : ce sont les volumes que chaque assemblage lit une fois, dans la même région.
- **Pour les triplets et les quadruplets, deux tiers ne serait pas une constante.** Dans le volume seul, sans les faces, et pour la région idéale (A = c = 1), le même calcul donne au mieux 58,6 % pour les triplets avec deux étages, et 53 % pour les quadruplets avec trois (pour les paires : 2/3 ; et, quand il manque des étages, 36 % pour les triplets avec la règle seule, 22 % et 15 % pour les quadruplets). Ce qui les remonte aujourd'hui aux deux tiers, ce sont leurs faces : 24 % de la musique des triplets et 35 % de celle des quadruplets dans cette tranche, que tous les étages lisent sans erreur, et dont le poids fond lentement quand x grandit. Si l'image est juste, ces deux plafonds doivent descendre, très lentement. La dernière tranche des quadruplets (de 5·10⁸ à 10¹⁰, dix motifs) ne le montre pas : 67,1 ± 1,4 % mesurés, 64,4 % calculés.

**Ce que cela veut dire.** La musique des paires n'a pas d'adresse. Découpée par conducteurs, elle remplit également toutes les cases au-delà d'un bord, et la règle, qui lit les zéros note par note, n'en attrape qu'un L : deux tiers au mieux. Le tiers qui manque n'est pas une musique plus subtile. C'est la même, dans les cases que le L ne couvre pas, ou couvre deux fois.

**Ce que cela ne veut pas dire.** Rien n'est démontré. Le remplissage uniforme est une mesure, faite pour les paires, jusqu'à 10¹⁰, dans une bande de fréquences ; ses raisons sont des heuristiques. « Deux tiers, exactement » est le résultat d'un calcul idéal, sur un triangle parfait : les mesures donnent 66 à 69 %. Le cube des triplets a été mesuré depuis (section suivante) : la géométrie prêtée s'y retrouve. Celui des quadruplets ne l'a pas été : pour eux, l'accord des courbes reste un indice, pas une vérification. Ce calcul a des bords nets, alors que les vrais sont flous : il manque les sommets mesurés de 3 points au plus dans la tranche montrée, et il est trop optimiste plus bas. Ses limites, 59 % et 53 %, ne sont donc pas des prévisions précises, et la dernière tranche des quadruplets est au-dessus de lui. Nous ne savons pas si cette image existe déjà : la variance des sommes de diviseurs tronquées est un sujet étudié, et la frontière q₁q₂ ≈ x est celle où les méthodes de crible cessent de contrôler de tels produits. Et rien de tout cela ne touche à l'hypothèse de Riemann, ni ne dit s'il existe une infinité de jumeaux.

Programmes : [`calculs/carte_paires.c`](calculs/carte_paires.c) (le crible : toutes les cases, pour les 30 écarts) ; [`calculs/carte.py`](calculs/carte.py) (la carte, la lecture de la règle, les bords, le calcul de volumes, les contrôles), avec [`calculs/seuils_carte.txt`](calculs/seuils_carte.txt) et [`calculs/seuils_essai_carte.txt`](calculs/seuils_essai_carte.txt) ; leurs sorties sont dans [`calculs/carte.txt`](calculs/carte.txt).

### Le cube des triplets : la géométrie qu'on leur prêtait, mesurée

![En haut à gauche, la musique par unité de volume selon la somme des niveaux des trois conducteurs d'une cellule, pour deux tranches de x : nulle jusqu'à une somme d'environ 0,7 ou 0,8, elle monte d'un coup puis reste sur un plateau, entre 1 et 1,5 ; un petit dessin montre un cube dont un coin est coupé par un plan, le silence étant sous le plan ; en haut à droite, un seul membre découpé octave par octave : chaque octave de conducteurs apporte à peu près la même part de la musique, jusqu'à un bord où elle tombe à zéro ; en bas à gauche, la part d'une cellule que lit la règle : 1 quand le produit des deux conducteurs est jusqu'à Q, 0,7 quand il est à cheval sur Q, 0,26 juste au-dessus, zéro ensuite, là où le modèle attendait 1, 0,5 et 0 ; en bas à droite, pour les deux tranches, les parts expliquées par la règle seule et par les deux étages (points), que suivent un calcul de volumes fait avec la géométrie du cube (traits pleins), le même avec la géométrie prêtée (tirets), et la carte mesurée relue cellule par cellule (losanges)](cube_triplets.png)

La section précédente expliquait l'échelle des triplets et des quadruplets par un calcul de volumes. Mais elle n'avait mesuré qu'une carte, celle des paires : aux triplets, elle prêtait la même géométrie. Voici la mesure. Pour un triplet, la carte est un cube.

**Le cube.** Chaque membre du triplet (p, p + a, p + b) est découpé en 13 paquets de conducteurs : q = 1 ; q = 3 ; puis dix paquets de deux octaves, de 4 à 16, de 16 à 64, et ainsi de suite jusqu'à 2²² (4,2 millions) ; et un « reste » pour tout ce qui est au-delà. Le découpage est celui de l'étage 2 de la section « Jusqu'où, pour les triplets ? » : la densité d'un membre, vue à travers ses petits diviseurs, quand les deux autres sont premiers. Le produit des trois membres devient un cube de 13 × 13 × 13 = 2 197 cellules, une par triple de paquets. La somme des cellules est le compte des triplets lui-même, donc aussi sa musique : c'est une identité, que le programme vérifie à 10⁻¹¹ près.

Ce découpage a un avantage : l'étage 2 se lit exactement sur le cube. Jusqu'à Q, il est la somme, pour chacun des trois membres, des cellules où ce membre a un conducteur jusqu'à Q : trois tranches du cube, qui se recouvrent. La règle (l'étage 1) remplace deux membres à la fois. Le calcul de la section précédente supposait qu'elle lit les cellules où le produit de leurs deux conducteurs ne dépasse pas Q : c'est une des choses à vérifier.

**Le calcul.** Pour chaque entier impair et chaque motif, il faut 12 × 12 × 12 produits. On a pris 17 motifs (un sur trois des 50 triplets des sections précédentes) et x de 10⁶ à 5·10⁸ : 9 minutes sur deux cœurs, un fichier de 5,4 Go. Deux tranches : x de 10⁶ à 2·10⁷ (la tranche du bas), et x de 2·10⁷ à 5·10⁸ (la tranche du haut). Quatre contrôles :

- **contre la force brute** : jusqu'à 30 000, avec les conducteurs jusqu'à 1 024 puis jusqu'à 262 144 (bien plus grands que x), recalculés un à un pour les 17 motifs. Toutes les sommes coïncident à 10⁻⁹ près ;
- **contre la section « Jusqu'où, pour les triplets ? »** : l'étage 2 relu sur le cube redonne les sommes du programme de cette section, aux 19 seuils communs, à 10⁻⁹ près ; et les parts expliquées, recalculées sans passer par le cube, sont les mêmes à 10⁻⁶ près ;
- **la somme des contributions** des 2 197 cellules vaut 100 % ;
- **un calcul repris** en deux passes donne le même fichier, octet pour octet.

**Une précaution.** Pour les paires, les grands morceaux de la carte (le L, le carré, le coin) chantaient sans se ressembler, et l'on pouvait mesurer leurs puissances. Dans le cube, non. Une cellule où les trois conducteurs sont grands est une somme de fonctions dont la période dépasse x de très loin : elle contient surtout un bruit, que d'autres cellules compensent exactement, puisque la somme de toutes est le compte des triplets. La somme des puissances des cellules vaut 386 % et 291 % de celle de la musique dans les deux tranches, au lieu de 100 % (la section « Le pont » en trouve la cause : les n qui ne peuvent pas donner un triplet de nombres premiers). On mesure donc la **contribution** de chaque cellule, sa part dans la musique : ⟨cellule, E⟩ / |E|². Les contributions s'ajoutent, leur somme vaut 100 %, et le bruit n'y entre pas.

**Ce qu'on voit.** Mesurons le niveau d'un conducteur par θ = ln q / ln x, comme pour les paires, et rangeons les cellules selon la somme θ₁ + θ₂ + θ₃ de leurs trois niveaux, c'est-à-dire selon le produit q₁q₂q₃ (panneau A). Dans la tranche du haut, pour les cellules dont les trois paquets sont des doubles octaves :

| θ₁ + θ₂ + θ₃ | Cellules | Part de la musique | Par unité de volume | Remplissage uniforme |
|---|---|---|---|---|
| 0,49 | 6 | 0,00 ± 0,00 % | 0,00 ± 0,00 | 0,00 |
| 0,64 | 15 | 0,02 ± 0,01 % | 0,04 ± 0,01 | 0,00 |
| 0,71 | 21 | 0,11 ± 0,05 % | 0,12 ± 0,06 | 0,00 |
| 0,79 | 28 | 0,51 ± 0,15 % | 0,43 ± 0,13 | 0,15 |
| 0,86 | 36 | 1,85 ± 0,16 % | 1,22 ± 0,10 | 1,06 |
| 0,94 | 45 | 3,17 ± 0,65 % | 1,68 ± 0,34 | 1,38 |
| 1,09 | 63 | 4,09 ± 0,42 % | 1,54 ± 0,16 | 1,38 |
| 1,24 | 73 | 3,71 ± 0,21 % | 1,21 ± 0,07 | 1,38 |
| 1,39 | 75 | 4,35 ± 0,59 % | 1,38 ± 0,19 | 1,38 |
| 1,54 | 69 | 3,49 ± 0,34 % | 1,20 ± 0,12 | 1,38 |
| 1,69 | 55 | 2,25 ± 0,39 % | 0,97 ± 0,17 | 1,38 |
| 1,84 | 36 | 1,86 ± 0,54 % | 1,23 ± 0,35 | 1,38 |
| 1,99 | 21 | 1,16 ± 0,25 % | 1,32 ± 0,28 | 1,38 |

- **Le silence sous un plan.** Tant que la somme des trois niveaux est petite, c'est-à-dire tant que le produit q₁q₂q₃ est petit devant x, la cellule ne porte rien : les 56 cellules situées tout entières sous le plan portent ensemble 0,13 ± 0,06 % de la musique. Le bord est en θ₁ + θ₂ + θ₃ = c, avec c = 0,73 ± 0,02 et 0,83 ± 0,06 dans les deux tranches : q₁q₂q₃ ≈ x/66 et x/22. Sur la carte des paires, dans les mêmes tranches : 0,71 et 0,75. Aux incertitudes près, c'est le même bord. Et il suit la fréquence écoutée, comme celui des paires : de la sous-bande la plus grave à la plus aiguë, x/17, x/140, x/560 et x/1 900 dans la tranche du haut.
- **Au-dessus, un plateau.** « Par unité de volume » : la part de la musique divisée par le volume des cellules, mesuré en θ. La dernière colonne du tableau est celle d'une région remplie uniformément, avec la densité ρ = 1,38 ± 0,13 (1,19 ± 0,05 dans la tranche du bas). Les 835 cellules situées tout entières dans la région portent 45 % de la musique, avec une densité moyenne de 1,29. Prises une à une, elles sont mal mesurées (incertitude médiane : 1,2), et elles diffèrent entre elles d'à peine plus (écart-type : 1,3). Rangées selon le plus petit de leurs trois conducteurs, ou selon le plus grand, elles gardent la même densité aux incertitudes près : de 1,11 à 1,66 et de 0,99 à 1,96.
- **Le bord du haut.** Le volume de la région doit épuiser la musique : cela fixe son bord du haut, A = 0,93 ± 0,01 et 0,90 ± 0,02, pour 0,90 et 0,91 sur la carte des paires. Dans la tranche du haut, le crible s'arrête avant ce bord (2²² vaut x^0,82) : les cellules dont un membre est dans le « reste » doivent porter 21 % de la musique si le remplissage est uniforme ; on mesure 24 ± 2 %.
- **Un seul membre à la fois** (panneau B). Découpons un seul membre, octave par octave, en gardant les deux autres tels quels. Chaque octave de conducteurs apporte à peu près autant : de 2,6 à 5,0 % de la musique dans la tranche du haut, de la première octave (5 et 7) à la vingtième (de 2²¹ à 2²²), avec une lente montée que le remplissage uniforme prévoit (traits). La tranche du bas montre ce qu'est le bord du haut. Les octaves y apportent leur part jusqu'à q ≈ x/2,6 (5,0 % encore pour celle de 2²⁰ à 2²¹), puis plus rien (0,1 % pour la suivante), et le « reste » est négatif : −4,7 ± 0,5 %. Les conducteurs proches de x apportent un peu trop, et les suivants le reprennent. Le bord A est l'endroit où le compte tombe juste.
- **Les faces et les arêtes.** Les cellules où un membre reste au niveau 1 sont les faces du cube : les musiques des trois paires. Celles où deux membres y restent sont ses arêtes : la musique de ζ. Leurs parts avaient été déduites des étages mesurés en q = 1 ; lues directement sur le cube, elles sont les mêmes à 4 points près (tableau ci-dessous).

**Ce que la règle lit** (panneau C). Pour chaque cellule, on mesure combien de fois la vraie règle la lit : ⟨T1, cellule⟩ / ⟨E, cellule⟩. On range les cellules selon le produit des conducteurs de leurs deux membres les plus bas, comparé à Q ; les deux autres paires sont hors de portée. Quand ce produit est sûrement jusqu'à Q, la règle lit la cellule 0,97 ± 0,08 et 1,04 ± 0,10 fois dans les deux tranches : une fois, comme prévu. Quand deux paires sont à portée, elle la lit 2,0 ± 0,3 fois dans la tranche du haut, et 2,8 ± 0,4 fois quand les trois le sont (2,5 ± 0,2 et 3,5 ± 0,3 dans celle du bas) : une fois par paire, à peu près, un peu plus dans la tranche du bas. Le même instrument, appliqué à l'étage 2 dont la lecture est connue, rend 1,00 ± 0,04 et 0,96 ± 0,06 pour les cellules lues, −0,09 ± 0,09 et −0,01 ± 0,09 pour leurs voisines : il ne bave pas.

Mais le bord de la règle n'est pas net. Les cellules dont le produit est à cheval sur Q (entre Q/4 et 4Q) devraient être lues à moitié : elles le sont à 72 et 73 %. Celles dont le produit est entre Q et 16Q ne devraient pas être lues : elles le sont à 26 et 27 %. Au-delà, plus rien (−0,04 ± 0,04 et 0,00 ± 0,03). La loi la plus simple qui donne ces nombres : la règle lit toutes les cellules dont le produit est jusqu'à Q, et la moitié de celles dont il est entre Q et 4Q (0,48 et 0,51). Ce débord se retrouve niveau par niveau, de Q = 64 à Q = 2¹⁸ : de 0,57 à 0,88 pour la première famille de cellules, de 0,20 à 0,39 pour la seconde, dans la tranche du haut.

Une partie de ce débord a une raison. La règle range ses conducteurs par conducteur commun aux deux membres remplacés ; sur le cube, c'est le plus petit commun multiple de leurs deux conducteurs, plus petit que leur produit quand ils ont un facteur commun. Et ce cas n'est pas rare : pour un nombre premier p qui sépare les trois membres du triplet, « p divise les deux conducteurs » porte 1/(p − 2) de la musique liée à p, un tiers pour 5, un cinquième pour 7. En tirant les facteurs communs avec ces poids, on trouve que 22 % de la musique vient de couples de conducteurs qui ont un facteur commun, et que la règle devrait lire 61 % puis 17 % des deux familles de cellules ci-dessus (trait noir du panneau C). C'est la moitié à deux tiers du débord mesuré, pas tout ; et c'est un calcul de physicien, où l'on traite les nombres premiers comme indépendants.

**Prêté, mesuré.**

| | x de 10⁶ à 2·10⁷ : prêté | mesuré sur le cube | x de 2·10⁷ à 5·10⁸ : prêté | mesuré sur le cube |
|---|---|---|---|---|
| Bord du bas, c | 0,71 (x/86) | 0,73 ± 0,02 (x/66) | 0,75 (x/95) | 0,83 ± 0,06 (x/22) |
| Bord du haut, A | 0,90 (x/4,5) | 0,93 ± 0,01 (x/2,9) | 0,91 (x/5,1) | 0,90 ± 0,02 (x/5,9) |
| Volume (aucun membre au niveau 1) | 72,4 % | 75,1 ± 1,3 % | 76,2 % | 78,7 ± 2,4 % |
| Faces (un membre au niveau 1) | 23,7 % | 20,2 ± 1,0 % | 21,8 % | 18,7 ± 2,0 % |
| Arêtes (deux membres au niveau 1) | 3,9 % | 4,7 ± 0,5 % | 2,0 % | 2,6 ± 0,4 % |
| Part lue par la règle, produit entre Q/4 et 4Q | 0,50 | 0,72 ± 0,03 | 0,50 | 0,73 ± 0,08 |
| Part lue, produit entre Q et 16Q | 0 | 0,26 ± 0,03 | 0 | 0,27 ± 0,02 |

Les bords prêtés sont ceux de la carte des paires ; les parts prêtées venaient des étages mesurés en q = 1 sur les 50 motifs ; la lecture prêtée est celle d'un bord net.

**Les courbes, recalculées** (panneau D). Deux façons de retrouver, à partir du cube, les parts expliquées de la section « Jusqu'où, pour les triplets ? ». La première ne suppose rien d'uniforme : on prend la carte mesurée, cellule par cellule, et l'on compte chaque contribution selon le nombre de fois où l'assemblage la lit (une fois, c'est juste ; zéro, deux ou plus, c'est une erreur). Les losanges du panneau D suivent les points mesurés : l'écart moyen va de 1 à 4 points, selon la courbe et la tranche. La seconde est le calcul de volumes de la section précédente, refait avec la géométrie du cube : ses bords, ses strates, un volume qui ne commence qu'au conducteur 4 (le conducteur 3, seul dans son paquet, est compté à part : 6 et 5 % de la musique), et une lecture qui déborde comme on vient de le mesurer.

| | Mesuré, au mieux | Géométrie prêtée | Écart moyen (points) | Géométrie du cube | Écart moyen (points) |
|---|---|---|---|---|---|
| Deux étages, x de 10⁶ à 2·10⁷ | 62,2 ± 2,0 % (θ = 0,40) | 68,5 % (0,34) | 5,1 | 64,4 % (0,36) | 4,2 |
| Règle seule, x de 10⁶ à 2·10⁷ | 31,2 ± 3,7 % (θ = 0,54) | 40,4 % (0,59) | 5,7 | 35,5 % (0,58) | 2,4 |
| Deux étages, x de 2·10⁷ à 5·10⁸ | 65,3 ± 1,2 % (θ = 0,34) | 67,2 % (0,34) | 2,6 | 65,0 % (0,36) | 1,4 |
| Règle seule, x de 2·10⁷ à 5·10⁸ | 41,1 ± 2,0 % (θ = 0,60) | 39,4 % (0,61) | 2,2 | 38,0 % (0,62) | 1,0 |

Avec la géométrie du cube, le calcul suit les quatre courbes de plus près, deux fois plus près dans la tranche du haut.

**Ce que cela change.**

- **La géométrie prêtée aux triplets était la bonne.** Le silence sous un plan, le plateau au-dessus, des bords compatibles avec ceux de la carte des paires, les mêmes parts pour les faces et les arêtes : tout se retrouve, à la précision de la mesure.
- **La règle lit ce que le calcul supposait, une fois par paire de membres, mais son bord déborde** : elle lit encore la moitié des cellules dont le produit est entre Q et 4Q. Le plus petit commun multiple en explique une partie.
- **Le bord du haut n'est pas un mur.** La musique continue jusqu'aux conducteurs proches de x, et ce qui dépasse est repris par les suivants.
- **Les limites de la section précédente ne bougent pas.** Le débord a une largeur fixe en conducteurs (un facteur 4 environ) ; mesuré en θ, il se resserre quand x grandit. La limite idéale des triplets, 59 %, n'en dépend pas, et son hypothèse principale, le remplissage uniforme du cube, est maintenant mesurée (à 20 ou 30 % près).

**Ce que cela ne veut pas dire.** Rien n'est démontré. C'est une mesure, sur 17 motifs, deux tranches et jusqu'à 5·10⁸, avec des cellules de deux octaves de côté. Le remplissage uniforme est établi pour des moyennes (par somme des niveaux, par niveau), pas cellule par cellule : une cellule seule est mesurée à peu près à sa valeur près. Dans la tranche du bas, la densité varie de 0,95 à 1,62 selon le plus petit des trois conducteurs, plus que ses incertitudes : uniforme à 20 ou 30 % près, pas mieux. Le bord du bas de la tranche du haut (0,83 ± 0,06) est un peu au-dessus de celui des paires (0,75), sans que l'écart soit significatif ; le bord du haut de la tranche du bas (0,93 ± 0,01) dépasse celui des paires (0,90) de deux incertitudes. Le débord de la règle n'est expliqué qu'en partie. Le calcul de volumes refait avec la géométrie du cube n'est pas une prédiction indépendante : ses bords et sa lecture viennent de cette même mesure. Le cube dépend du découpage choisi, celui de l'étage 2 ; un autre découpage donnerait d'autres cellules. Le cube des quadruplets, à quatre dimensions, n'a pas été mesuré : pour eux, la géométrie reste prêtée. Et rien de tout cela ne touche à l'hypothèse de Riemann, ni ne dit s'il existe une infinité de jumeaux ou de triplets.

Programmes : [`calculs/cube_triplets.c`](calculs/cube_triplets.c) (le crible : toutes les cellules, pour 17 motifs) ; [`calculs/cube.py`](calculs/cube.py) (les strates, les bords, la lecture de la règle, les courbes, les contrôles), avec [`calculs/motifs_cube.txt`](calculs/motifs_cube.txt), [`calculs/seuils_cube.txt`](calculs/seuils_cube.txt) et [`calculs/seuils_essai_cube.txt`](calculs/seuils_essai_cube.txt) ; leurs sorties sont dans [`calculs/cube.txt`](calculs/cube.txt).

### Trois lemmes sur la carte : ce qui se démontre, et la constante d'Euler

![À gauche, le poids du « presque Λ » sur un nombre premier m, selon le plus grand conducteur lu Q : une droite, ln Q plus une constante, qui dépasse ln m à partir de Q = m/3,56, puis retombe d'un coup en Q = m et oscille autour de ln m ; au milieu, le bord du haut de la carte des paires selon x : cinq points mesurés posés sur une courbe calculée sans rien ajuster, et deux familles d'écarts (3 divise h ou non) chacune près de sa propre courbe ; à droite, la part d'une cellule du cube que lit la règle selon le produit de ses deux conducteurs : le calcul par le plus petit commun multiple passe entre le bord net et les points mesurés](lemmes_carte.png)

Les deux sections précédentes mesurent une géométrie : un bord du haut, un bord du bas, une règle dont la lecture déborde. Peut-on en démontrer quelque chose ? L'essentiel, non. Mais trois de ses traits se calculent, et le calcul tombe sur la mesure.

**Et l'hypothèse de Riemann ?** Elle n'est pas dans cette section, et ce dossier n'y mène pas. Sur nos cartes, elle n'occupe qu'un bord : la ligne q = 1 de la carte des paires (la part de ζ, 10 % de leur musique), les arêtes du cube (3 à 5 % de celle des triplets). Elle a reçu le 20 novembre 2026 une démonstration formelle, avec sa version généralisée aux fonctions L de Dirichlet (voir « Ce qui a bougé en 2026 ») ; ce dossier n'y est pour rien. Si elle tient, chaque note que la règle lit a la bonne taille. Ce que nos cartes regardent vient après : comment ces notes s'ajoutent dans les paires et les triplets. Là, rien n'est démontré, et les trois lemmes qui suivent n'y changent rien.

**Lemme 1 : le silence.**

> La somme, sur les entiers impairs jusqu'à x, d'une fonction de période P est, à un terme proportionnel à x près, une fonction périodique de x, de période 2P. Vue comme fonction de ln x, elle oscille à la fréquence πx/P et à ses multiples entiers, jamais moins vite.

C'est immédiat : sur chaque période complète, la somme avance de la même quantité. Or une case de la carte, hors « reste », est une somme de fonctions périodiques, de périodes au plus q₁q₂. Dans une bande de fréquences qui s'arrête à γ_max, elle est donc muette tant que q₁q₂ < πx/γ_max. C'est le bord du bas, et c'est pourquoi il suit la fréquence écoutée. Dans la tranche x de 2·10⁷ à 5·10⁸ de la carte des paires :

| Sous-bande : fréquences | Bord prédit, πx/γ_max | Bord mesuré (section « La carte des conducteurs ») |
|---|---|---|
| jusqu'à 200 | x/64 | x/56 |
| jusqu'à 800 | x/250 | x/200 |
| jusqu'à 2 500 | x/800 | x/840 |
| jusqu'à 6 000 | x/1 900 | x/3 200 |

Vérification directe, dans trois tranches et quatre sous-bandes : les cases sous la limite (calculée avec le plus petit x de la tranche) portent ensemble 0,02 à 0,16 % de la puissance de leur sous-bande. Ce n'est pas zéro : la fenêtre de mesure laisse fuir un peu de chaque fréquence.

**Lemme 2 : le bord du haut.**

> Sur un nombre premier m plus grand que Q, le « presque Λ » d'une paire d'écart h vaut ln Q + γ'' + (un terme qui tend vers 0 quand Q grandit), avec γ'' = γ + ln 2 + la somme des ln p / (p − 1) sur les nombres premiers impairs p qui divisent h.

γ = 0,5772… est la constante d'Euler. La raison tient en une ligne : la série de Dirichlet des poids est ζ(s + 1) fois un produit qui converge, et la constante se lit dans le développement en s = 0. Le programme le vérifie à 10⁻⁵ près pour cinq écarts (Q jusqu'à 2·10⁷), puis sur 168 vrais nombres premiers voisins de 100 000 (panneau A). Trois conséquences :

- **chaque octave de conducteurs ajoute ln 2** au poids, ni plus ni moins. C'est le « chaque octave apporte autant » du cube : un seul membre découpé, on prédit ln 2 / ln x par octave, soit 4,47 et 3,75 % de la musique dans les deux tranches ; on mesure 4,82 et 3,94 % ;
- **le poids est complet quand Q = m/e^γ''** : m/3,56 pour les jumeaux (2e^γ), m/9,23 pour h = 30. Au-delà il dépasse ln m, jusqu'à ce que le conducteur q = m lui-même reprenne l'excès d'un coup (1,32 pour les jumeaux), puis 3m, 5m et les suivants : le poids oscille alors autour de ln m ;
- **le bord du haut des cartes doit donc être en q = x/e^γ''**, soit θ = A = 1 − γ''/ln x. Pour les 30 écarts de 2 à 60, γ'' vaut 1,63 en moyenne : x/5,09.

Sur la carte des paires, sans rien ajuster (panneau B) :

| Tranche de x | Bord du haut prédit, A | Mesuré | soit q jusqu'à |
|---|---|---|---|
| de 3·10³ à 6·10⁴ | 0,829 | 0,821 ± 0,005 | x/5,5 |
| de 6·10⁴ à 10⁶ | 0,870 | 0,845 ± 0,005 | x/7,0 |
| de 10⁶ à 2·10⁷ | 0,895 | 0,903 ± 0,005 | x/4,5 |
| de 2·10⁷ à 5·10⁸ | 0,912 | 0,912 ± 0,005 | x/5,1 |
| de 5·10⁸ à 10¹⁰ | 0,924 | 0,926 ± 0,005 | x/4,9 |

Quatre tranches sur cinq tombent à moins de 0,01 de la prédiction ; la deuxième s'en écarte de 0,025. La formule dit aussi que le bord dépend de l'écart : x/4,37 en moyenne quand 3 ne divise pas h, x/6,91 quand 3 divise h. On mesure, dans les trois tranches du haut :

| Tranche de x | 3 ne divise pas h (20 écarts) | 3 divise h (10 écarts) |
|---|---|---|
| de 10⁶ à 2·10⁷ | x/4,1 | x/5,4 |
| de 2·10⁷ à 5·10⁸ | x/4,0 | x/7,4 |
| de 5·10⁸ à 10¹⁰ | x/3,9 | x/7,2 |

Le sens est le bon dans les trois tranches, et la taille dans les deux dernières ; écart par écart, la mesure est trop bruitée pour trancher. Pour les triplets, la même formule avec les poids de l'étage 2 donne γ'' = 1,57 en moyenne (x/4,8) : un bord du haut en 0,90 et 0,92, pour 0,93 ± 0,01 et 0,90 ± 0,02 mesurés sur le cube. Elle prédit aussi ce que portent les conducteurs au-delà de 2²² quand un seul membre est découpé : −5,1 % et 9,1 % de la musique, pour −4,7 ± 0,5 % et 11,3 ± 0,6 % mesurés. Le signe négatif de la tranche du bas, qui surprenait, est celui de l'excès.

**Lemme 3 : le débord.**

> Pour un nombre premier p qui sépare les trois membres d'un triplet, et sur les classes où p ne divise pas le membre gardé : κ·τ = f_a + f_b + f_a·f_b − (κ − 1), avec κ = (p − 2)² / ((p − 1)(p − 3)).

Ici τ est le poids de la règle pour p, et f_a, f_b ceux du cube pour les deux membres remplacés. C'est une égalité entre fractions, vérifiée une à une (213 180 cas : les 17 motifs, les nombres premiers jusqu'à 200, toutes les classes). Elle dit comment la règle lit le cube : son conducteur q rassemble les couples de conducteurs dont le plus petit commun multiple est q, et non leur produit. Un nombre premier commun aux deux conducteurs compte pour 1/(p − 2) de la musique liée à p ; la règle lit donc des couples dont le produit dépasse Q. Le calcul complet, coefficients compris, donne la part lue de chaque famille de cellules (panneau C) : 0,67 quand le produit est à cheval sur Q, 0,18 entre Q et 16Q, 0,06 au-delà ; on mesure 0,73, 0,27 et −0,02. C'est les deux tiers à trois quarts du débord. Le reste n'est pas expliqué, et la petite queue prédite au-delà de 4Q ne se voit pas.

**Ce que cela change.**

- **Les deux bords des cartes ont une formule.** Celui du bas est la fréquence la plus aiguë qu'on écoute : q₁q₂ = πx/γ_max. Celui du haut est l'endroit où le poids sur les nombres premiers est complet : q = x/(2e^γ) pour les jumeaux. La constante d'Euler était sur la carte.
- **« Chaque octave apporte autant » n'est plus seulement une mesure** : c'est ln 2, exactement, sur les nombres premiers.
- **Le signe négatif des très grands conducteurs** et le débord de la règle ont une cause arithmétique.

**Ce que cela ne veut pas dire.** Les trois énoncés encadrés sont démontrés ; ce qu'ils disent des cartes ne l'est pas. Le lemme 2 parle du poids sur les nombres premiers ; que le bord mesuré, celui où la puissance du coin s'annule, tombe au même endroit est un constat, pas une conséquence : la loi du coin n'est pas démontrée (la section suivante, « Le pont », la ramène à une seule hypothèse, mesurée). La deuxième tranche des paires s'écarte de la prédiction de cinq incertitudes, et le bord du haut du cube, dans sa tranche du bas, de deux et demie (« Le pont » montre que cet écart-là venait d'un bruit, et le fait disparaître). Le lemme 3 est exact, mais les parts lues qu'on en tire supposent les nombres premiers indépendants. Et le cœur des deux sections précédentes, le remplissage uniforme d'où sortent les deux tiers, reste une mesure : le démontrer demanderait de contrôler des sommes que ni l'hypothèse de Riemann ni sa version généralisée ne contrôlent. Rien ici ne dit s'il existe une infinité de jumeaux ou de triplets.

Programme : [`calculs/lemmes.py`](calculs/lemmes.py) (les trois vérifications, et les prédictions comparées aux mesures) ; ses sorties sont dans [`calculs/lemmes.txt`](calculs/lemmes.txt).

### Le pont : au-delà du silence, la musique est un bruit blanc

![À gauche, la puissance du coin de la carte divisée par celle que prédit la somme des carrés de ses termes, selon le seuil Q compté en octaves depuis la sortie de la zone de silence : les courbes des cinq tranches de x montent puis se rangent toutes sur la valeur 1, à 3 % près ; au milieu, la racine de la puissance du coin selon θ pour la tranche la plus basse et la plus haute : les points mesurés sont posés sur les traits prédits, qui descendent en ligne droite vers le bord du haut ; à droite, la puissance de la musique des paires en part de celle d'un tirage au sort : de 75 % à 60 % quand x grandit, comme le dit la carte](pont_bruit_blanc.png)

La section précédente laissait un trou, et le disait. Le lemme 2 donne l'endroit où le poids est complet sur un nombre premier. Le bord du haut de la carte, lui, a été mesuré autrement : c'est l'endroit où la puissance du « coin » s'annule. Les deux tombaient au même endroit, mais c'était un constat. Cette section pose le pont, en quatre marches. La première est un lemme, démontré. La deuxième est une hypothèse, une seule, mesurée à quelques pour cent près. La troisième en tire le bord du haut, le remplissage uniforme, et un nombre qu'on n'avait pas : la musique des paires n'a que 59 à 75 % de la puissance d'un tirage au sort. Une quatrième refait le chemin pour le cube des triplets.

**Première marche. Lemme 4 : ce que les conducteurs ne disent pas d'un nombre est une somme de Möbius.**

Appelons *reste*, et notons R(n), ce qui manque au « presque Λ » de niveau Q pour valoir Λ(n) : ce que les conducteurs q ≤ Q ne disent pas de n. Le coin de la carte, celui des deux conducteurs au-delà de Q, est la somme des produits R(n) R(n + h).

> Pour un nombre n impair, sans facteur carré et premier à l'écart h, le reste est une somme sur les diviseurs d de n : R(n) = Λ(n) − Λ*(n) + la somme des μ(d) κ(Q/d). Ici μ(d) vaut +1 ou −1 selon que d a un nombre pair ou impair de facteurs premiers (c'est la fonction de Möbius) ; Λ*(n) vaut ln n · (n − 2)/(n − 1) si n est premier, 0 sinon ; et κ(y) est l'écart du lemme 2, pris pour l'écart h·d : κ(y) = ln y + γ'' − (le poids de niveau y sur un nombre premier).

La raison tient en deux lignes. Chaque conducteur q se découpe en un diviseur d de n et un nombre e premier à n ; rangés par diviseur, les poids forment pour chaque d la somme même du lemme 2, où h est remplacé par h·d. Et la somme des μ(d) ln d sur les diviseurs de n redonne −Λ(n) : c'est l'inversion de Möbius. Le programme calcule les deux membres séparément (l'un par les conducteurs, l'autre par les diviseurs) pour les écarts 2, 6 et 30 et cinq seuils, sur les nombres de 180 000 à 200 000 : ils coïncident à 10⁻¹² près. Trois conséquences :

- **un diviseur plus grand que Q n'a encore rien reçu, un diviseur bien plus petit est complet.** Pour d > Q, aucun conducteur ne le contient : κ(Q/d) = −(ln(d/Q) − γ''). Pour d bien plus petit que Q, κ s'éteint (c'est le lemme 2) : il reste sous 0,09 dès que Q dépasse 100 d, sous 0,002 au-delà de 10 000 d. Le reste ne regarde donc que les **grands diviseurs** de n ;
- **sur un nombre sans petit facteur premier, il ne reste qu'un terme** : R(n) = −μ(n) (ln(n/Q) − γ''), à peu de chose près. Sur un nombre premier, c'est +(ln(n/Q) − γ'') : le poids n'a pas encore atteint ln n, c'est le lemme 2. Sur un produit de deux grands nombres premiers, c'est l'opposé : le poids devrait être nul, et il se trompe de la même quantité, dans l'autre sens. Vérifié sur les 2 443 nombres sans facteur premier jusqu'à 90 entre 180 000 et 200 000, dont 801 composés : pour Q = 100 000, le terme seul redonne le reste à 0,08 près. **Le poids est donc complet au même endroit, Q = n/e^γ'', pour tous ces nombres, premiers ou non** : le bord du haut n'est pas une affaire de nombres premiers ;
- **le coin est une somme de produits de Möbius** : sur ces nombres, R(n) R(n + h) = μ(n) μ(n + h) (ln(n/Q) − γ'')². Les sommes de μ(n) μ(n + h) sont celles de la conjecture de Chowla (1965) : on s'attend à ce que ces signes se comportent comme des tirages à pile ou face, et personne ne sait le démontrer.

**Deuxième marche. L'hypothèse du bruit blanc.**

Si les termes d'une somme se comportaient comme des tirages indépendants, deux choses seraient fixées sans rien savoir d'autre : la puissance de sa musique, par la **somme des carrés** de ses termes ; et le produit scalaire de deux musiques, par la somme des produits terme à terme. C'est ce qu'on appelle un bruit blanc. L'hypothèse se teste sans rien ajuster. Un nouveau crible (`pont_paires.c`, le même que celui de la carte) relève jusqu'à 10¹⁰, pour les 30 écarts et les 24 seuils, la somme des carrés des termes du coin. On fait passer par la chaîne de mesure une marche unité placée en chaque point de la grille : sa puissance dit ce que pèse un terme placé là. La prédiction est alors un simple produit, qu'on compare à la puissance mesurée (panneau A).

| Tranche de x | Seuils au-delà du silence | Mesuré / bruit blanc, en moyenne | Du plus petit au plus grand | Au niveau Q = 1 |
|---|---|---|---|---|
| 3·10³ à 6·10⁴ | 16 à 8 192 (8 seuils) | 1,000 | 0,97 à 1,02 | 0,76 ± 0,02 |
| 6·10⁴ à 10⁶ | 64 à 16 384 (9 seuils) | 0,998 | 0,94 à 1,05 | 0,73 ± 0,02 |
| 10⁶ à 2·10⁷ | 256 à 2¹⁸ (11 seuils) | 0,996 | 0,95 à 1,08 | 0,66 ± 0,02 |
| 2·10⁷ à 5·10⁸ | 2 048 à 2²² (12 seuils) | 0,991 | 0,97 à 1,03 | 0,66 ± 0,02 |
| 5·10⁸ à 10¹⁰ | 8 192 à 2²⁴ (12 seuils) | 0,997 | 0,97 à 1,02 | 0,64 ± 0,01 |

« Au-delà du silence » veut dire : à partir du seuil Q = x^(c/2), où c est le bord du bas mesuré sur la carte, et tant que le coin pèse au moins 0,5 % de la musique. Là, la puissance du coin est celle d'un bruit blanc : le rapport reste entre 0,94 et 1,08 sur les 52 mesures, alors que la puissance elle-même varie, dans une même tranche, d'un facteur qui va jusqu'à 73. En dessous, il tombe : au niveau 1, le coin n'a plus que les deux tiers ou les trois quarts de la puissance annoncée. C'est la zone de silence du lemme 1 : les cases des petits conducteurs sont muettes parce que leurs termes se répètent, périodiquement ; ce ne sont pas des tirages.

Un bruit n'est « blanc » que s'il a la même force à toutes les fréquences. On refait donc le rapport séparément dans quatre sous-bandes, des notes graves (γ de 50 à 200) aux plus aiguës (de 2 500 à 6 000), en moyenne sur les mêmes seuils :

| Tranche de x | γ de 50 à 200 | de 200 à 800 | de 800 à 2 500 | de 2 500 à 6 000 |
|---|---|---|---|---|
| 3·10³ à 6·10⁴ | 0,999 | 1,005 | 0,999 | 1,001 |
| 6·10⁴ à 10⁶ | 0,997 | 1,000 | 0,995 | 0,999 |
| 10⁶ à 2·10⁷ | 0,998 | 0,983 | 1,014 | 1,002 |
| 2·10⁷ à 5·10⁸ | 0,992 | 0,981 | 0,993 | 1,006 |
| 5·10⁸ à 10¹⁰ | 0,994 | 1,010 | 1,003 | 0,990 |

Les 20 nombres sont entre 0,981 et 1,014. Dans les notes aiguës, où il y a le plus de fréquences à moyenner, l'accord est au pour cent.

Un témoin, enfin, pour savoir ce que valent ces écarts de quelques pour cent. On tire vraiment au sort : chaque entier reçoit une « paire » avec la probabilité 1/ln² x, et on passe ces tirages par la même chaîne. Sur 400 tirages, la puissance vaut 0,999 ± 0,008 fois celle que prédit la somme des carrés : la méthode ne fabrique pas l'accord. Mais un seul tirage s'en écarte de 17 %, et la moyenne de 30 tirages indépendants, de 3 % : les écarts du premier tableau sont de cet ordre. L'accord est aussi bon que le hasard le permet.

**Troisième marche. Ce que le bruit blanc entraîne.**

- **Le bord du haut.** Si la puissance du coin est la somme des carrés de ses termes, le bord est l'endroit où cette somme s'annule : là où le poids est complet. Le calcul exact de la somme des carrés donne un bord qu'on compare à la mesure (panneau B) :

| Tranche de x | Bord mesuré sur la carte | Bord du bruit blanc | Lemme 2 : 1 − γ''/ln x | Pente² mesurée | Pente² du bruit blanc |
|---|---|---|---|---|---|
| 3·10³ à 6·10⁴ | 0,821 ± 0,005 | 0,819 | 0,829 | 1,51 | 1,52 |
| 6·10⁴ à 10⁶ | 0,845 ± 0,005 | 0,863 | 0,870 | 1,76 | 1,57 |
| 10⁶ à 2·10⁷ | 0,903 ± 0,005 | 0,891 | 0,895 | 1,55 | 1,69 |
| 2·10⁷ à 5·10⁸ | 0,912 ± 0,005 | 0,910 | 0,912 | 1,70 | 1,77 |
| 5·10⁸ à 10¹⁰ | 0,926 ± 0,005 | 0,923 | 0,924 | 1,71 | 1,77 |

- **Le remplissage uniforme.** La contribution d'une case à la musique se lit, sous la même hypothèse, sur les paires de nombres premiers elles-mêmes : c'est la valeur moyenne de la case sur ces paires. Or, d'après le lemme 2, une tranche de conducteurs de Q₁ à Q₂ vaut ln(Q₂/Q₁) sur un nombre premier : sa largeur sur la carte. Une case vaut donc son **aire**, et plus rien au-delà de x/e^γ'' : c'est le remplissage uniforme, et son bord. La contribution du coin, mesurée, vaut 1,03, 0,99, 0,96, 0,96 et 1,00 fois celle qu'on lit ainsi sur les paires, dans les cinq tranches.
- **La densité, et le tirage au sort.** Des paires de nombres premiers tirées au hasard, avec la même densité, feraient elles aussi une musique. Celle des vraies paires n'en a qu'une part : 75, 69, 62, 60 et 59 % (panneau C). Le reste est le silence : ce que les petits conducteurs savent des paires n'est pas du hasard, et ne fait pas de bruit dans la bande. Cette part se déduit aussi de la carte, sans passer par les carrés : c'est l'aire de la région remplie, divisée par la part de la musique qui n'est pas sur les axes.

| Tranche de x | Part du tirage au sort, mesurée | Déduite de la carte | Densité prédite : 1 / part | Densité mesurée sur les cases | Contribution du coin, mesurée / lue sur les paires |
|---|---|---|---|---|---|
| 3·10³ à 6·10⁴ | 75 ± 4 % | 79 ± 3 % | 1,33 | 1,44 | 1,03 |
| 6·10⁴ à 10⁶ | 69 ± 4 % | 67 ± 2 % | 1,44 | 1,57 | 0,99 |
| 10⁶ à 2·10⁷ | 62 ± 2 % | 67 ± 2 % | 1,61 | 1,69 | 0,96 |
| 2·10⁷ à 5·10⁸ | 60 ± 3 % | 61 ± 2 % | 1,68 | 1,77 | 0,96 |
| 5·10⁸ à 10¹⁰ | 59 ± 2 % | 61 ± 2 % | 1,70 | 1,74 | 1,00 |

- **Pour un seul membre**, la somme des carrés du reste, divisée par x, vaut 0,99 × (ln(x/Q) − γ'') + 0,46 dans la tranche du haut. La pente 1 est celle d'un théorème de Graham (1978) sur les poids du crible de Selberg, dont le lemme 4 fait voir que nos restes sont des cousins.

**Quatrième marche. Le cube des triplets.**

![À gauche, la puissance du coin du cube selon θ, en échelle logarithmique, pour la tranche du haut : prise sur tous les n impairs elle s'arrête sur un plancher d'un quart de la musique, prise sur les n admissibles elle descend jusqu'à moins d'un millième en suivant le trait du bruit blanc ; au milieu, le rapport entre la puissance mesurée et la somme des carrés : proche de 1 pour les n admissibles dans les deux tranches, nettement en dessous pour tous les n ; à droite, le bord du haut du cube obtenu de quatre façons dans les deux tranches : la nouvelle mesure, plus précise que celle du cube, est près du lemme 2](pont_triplets.png)

Le même test se fait sur le cube des triplets. Le coin est maintenant le produit de trois restes, R(n) R(n + a) R(n + b), un par membre, et ses lois sont en racine cubique : le coin est un cube. Un autre crible (`pont_triplets.c`, tiré de celui du cube) relève sa somme, la somme de ses carrés et sa valeur sur les triplets de nombres premiers, pour les 17 triplets et les 22 seuils, jusqu'à 5·10⁸.

**Une surprise d'abord.** Pris comme dans la section du cube, sur tous les n impairs, le coin se comporte mal. Sa contribution à la musique décroît comme prévu, mais sa puissance ne s'annule pas : elle garde un plancher de 29 et 27 % de la musique jusqu'aux plus grands seuils (panneau A). La raison est dans les poids. Ceux d'un membre ignorent les petits nombres premiers qui ne peuvent pas le diviser quand les deux autres membres sont premiers : pour le triplet (n, n + 2, n + 6), le nombre 3 ne peut diviser ni n ni n + 6. Or, deux fois sur trois, 3 divise bel et bien l'un des trois nombres. Ces n-là ne donnent jamais un triplet de nombres premiers, et le poids ne le sait pas : le reste y est grand, quel que soit le seuil. C'est du bruit, qui ne parle pas des triplets. Il explique un constat de la section du cube : la somme des puissances des cellules y valait 386 et 291 % de celle de la musique, au lieu de 100 %.

On dit donc qu'un n est *admissible* si cela n'arrive pour aucun des trois membres. C'est l'analogue de « n premier à h » pour les paires, que la carte des paires respectait déjà. La musique ne change pas : hors des n admissibles, le produit des trois Λ est nul. Et sur les n admissibles, le coin est un bruit blanc (panneau B) :

| Tranche de x | Seuils au-delà du silence | Mesuré / bruit blanc, en moyenne | Du plus petit au plus grand | Par sous-bande, des graves aux aiguës | Le même rapport sur tous les n |
|---|---|---|---|---|---|
| 10⁶ à 2·10⁷ | 64 à 65 536 (11 seuils) | 1,008 | 0,97 à 1,06 | 1,014 ; 0,988 ; 0,985 ; 0,996 | 0,90 |
| 2·10⁷ à 5·10⁸ | 256 à 2¹⁹ (12 seuils) | 1,028 | 0,98 à 1,08 | 1,032 ; 1,020 ; 0,994 ; 1,002 | 0,87 |

Avec 17 triplets au lieu de 30 écarts, le témoin de la deuxième marche laisse attendre des écarts d'environ 4 % : ceux du tableau sont de cet ordre.

- **Le bord du haut du cube** se lit maintenant sur la puissance du coin, comme pour les paires (panneau C) :

| Tranche de x | Mesuré sur le cube (section précédente) | Mesuré ici, sur les n admissibles | Bruit blanc | Lemme 2 : 1 − γ''/ln x |
|---|---|---|---|---|
| 10⁶ à 2·10⁷ | 0,931 ± 0,013 | 0,900 ± 0,005 | 0,891 | 0,899 |
| 2·10⁷ à 5·10⁸ | 0,904 ± 0,023 | 0,901 ± 0,008 | 0,910 | 0,915 |

- Débarrassée du plancher, la mesure est deux à trois fois plus précise que celle du cube, et elle tombe à 0,1 et 1,7 incertitude du lemme 2. L'écart de deux incertitudes et demie que la section des lemmes signalait dans la tranche du bas venait du bruit des n non admissibles.
- **La contribution du coin** se lit sur les triplets de nombres premiers eux-mêmes : la mesure vaut 0,99 et 1,08 fois cette lecture (moyennes pondérées par les incertitudes).
- **Les triplets sont plus près du tirage au sort que les paires.** Leur musique a 82 ± 4 % et 89 ± 3 % de la puissance de triplets tirés au hasard ; celle des paires, dans les mêmes tranches, 62 et 60 %. La zone de silence pèse moins en trois dimensions : au niveau Q = 1, le coin du cube a déjà la puissance annoncée (0,97 ± 0,04 et 1,01 ± 0,03), là où celui de la carte n'en avait que les deux tiers. La densité qui s'en déduit, 1 / part, vaut 1,23 et 1,13 ; le cube avait mesuré 1,19 ± 0,05 et 1,38 ± 0,13.

**Ce que cela change.** La géométrie des cartes tenait à des mesures : un bord du bas, un bord du haut, un remplissage uniforme, une densité. Elle tient maintenant à trois lemmes et à **une** hypothèse : au-delà de la zone de silence, la musique est un bruit blanc. Le lemme 1 dit où le silence s'arrête. Les lemmes 2 et 4 disent ce que valent les termes. Le bruit blanc fait le reste : le bord du haut, l'aire, la densité. Le cube des triplets obéit à la même règle, pourvu qu'on ne garde que les n admissibles.

**Ce que cela ne veut pas dire.** Le lemme 4 est démontré ; le bruit blanc ne l'est pas. Le démontrer serait établir que les signes de Möbius de nombres voisins sont indépendants : c'est la conjecture de Chowla, et même une version à quatre nombres, pour la puissance. Elle est ouverte ; Tao en a démontré en 2016 une version moyennée, pour deux nombres. Notre mesure dit seulement que, jusqu'à 10¹⁰ et dans la bande de fréquences écoutée, on ne voit pas d'écart de plus de quelques pour cent. Dans la tranche de 6·10⁴ à 10⁶, le bord mesuré s'écarte de celui du bruit blanc de 3,9 incertitudes : le rapport y dérive de 1,05 à 0,94 d'un bout à l'autre des seuils. La densité mesurée sur les cases dépasse de 2 à 9 % celle que donne la part du tirage au sort, elle-même incertaine de 3 à 6 %. Pour les triplets, le calcul s'arrête à 5·10⁸ ; dans la tranche du haut, la contribution du coin dépasse de 8 % sa lecture sur les triplets, et la densité mesurée sur le cube dépasse de 1,9 incertitude celle que donne le tirage au sort. Et le lemme 4 ne dit rien du bord du bas : la zone de silence reste celle du lemme 1. Rien ici ne touche à l'hypothèse de Riemann, ni à l'infinité des nombres premiers jumeaux : un bruit blanc est une affirmation sur les écarts à la loi de Hardy et Littlewood, pas sur la loi.

Programmes : [`calculs/pont_paires.c`](calculs/pont_paires.c) (le crible des paires : 1 h 49 jusqu'à 10¹⁰ sur deux cœurs), [`calculs/pont_triplets.c`](calculs/pont_triplets.c) (celui des triplets : 4,5 minutes jusqu'à 5·10⁸) et [`calculs/pont.py`](calculs/pont.py) (le lemme 4 nombre par nombre, le témoin, les croisements avec la carte et le cube, les mesures) ; leurs sorties sont dans [`calculs/pont.txt`](calculs/pont.txt).

**L'article.** Les résultats de cinq des sections précédentes (les jumeaux, les fonctions L dans les paires, les triplets, « plus loin » et « jusqu'où ? ») sont rassemblés dans un article de quinze pages, en anglais : [`article_jumeaux.pdf`](article_jumeaux.pdf) (source : [`article_jumeaux.tex`](article_jumeaux.tex), avec ses figures `fig_pairs.pdf`, `fig_triplets.pdf`, `fig_law.pdf`, `fig_noise.pdf` et `fig_level.pdf`). C'est sa troisième version. Il teste une heuristique par le calcul ; il ne démontre rien. Les six sections ci-dessus (les étages des triplets et des quadruplets, la carte des conducteurs, le cube des triplets, les trois lemmes, le pont) sont plus récentes : elles n'y figurent pas encore.

### La physique : une fleur de nombres premiers

![Un graphe quantique à 16 boucles de longueurs ln p : avec un champ magnétique, la statistique GUE des zéros ; sans champ, la statistique GOE ; sa diffraction a des pics en ln n pour tous les produits n, celle des zéros seulement des creux en ln pᵏ](fleur_de_fourier.png)

Si les zéros sont les notes d'un instrument (l'idée de Hilbert et Pólya), de quel instrument s'agit-il ? Les physiciens savent fabriquer des instruments quantiques simples, les graphes quantiques (Kottos et Smilansky, 1997) : des fils où une onde circule et se répartit aux carrefours. On en fabrique un avec les nombres premiers : un seul carrefour et 16 boucles de longueurs ln 2, ln 3, ln 5, …, ln 53, comme les pétales d'une fleur. Au carrefour, l'onde repart dans les 32 directions par une transformée de Fourier discrète : chaque direction a la même chance. On calcule ses 21 453 premières notes.

- **Avec un champ magnétique, la fleur joue comme les zéros.** Le rapport moyen de deux écarts successifs vaut 0,599 ; la loi GUE donne 0,600, et les zéros (entre 10³ et 10⁵) 0,610, un peu plus, effet connu de hauteur finie.
- **Sans champ, elle joue autre chose** : 0,531, la loi GOE des systèmes réversibles (ceux dont on peut passer le film à l'envers). C'est la leçon de Michael Berry : puisque les zéros suivent la loi GUE, l'instrument de Riemann, s'il existe, n'est pas réversible ; il contient une sorte de champ magnétique caché. L'opérateur H = xp de Berry et Keating (section « Le photon ») a justement cette propriété.
- **Mais la diffraction trahit la fleur.** La transformée de Fourier des notes révèle les longueurs des trajets fermés (c'est la formule des traces). Pour la fleur, on trouve des pics en ln n pour tous les produits n de ses nombres premiers : faire le tour de la boucle 2, puis celui de la boucle 3, donne un trajet de longueur ln 2 + ln 3 = ln 6. Pour ζ, la formule explicite ne donne que des creux, en ln pᵏ, de profondeur proportionnelle à ln p/p^(k/2), et rien en ln 6, ln 10 ou ln 15.

Deux leçons. D'abord, dans l'instrument de ζ, les trajets ne se combinent pas : seuls comptent les tours répétés d'une même boucle, et c'est le produit d'Euler. Ensuite, le signe est inversé : là où un instrument émet des raies, ζ en absorbe. Alain Connes lit d'ailleurs les zéros comme un spectre d'absorption, des raies noires sur un fond continu. Aucun graphe connu ne fait les deux.

Le spectre de la fleur est un vrai « quasi-cristal de Fourier » : sa diffraction n'a que des pics, parce que ses longueurs ln p sont incommensurables (Kurasov et Sarnak, 2020). C'est le rêve de Dyson (section « Cristal ou quasi-cristal ») réalisé, mais pour la fleur, pas pour ζ. Et Alon, Cohen et Vinzant (2023) ont montré que toute somme d'exponentielles dont les zéros sont tous réels, comme le déterminant de la fleur, vient d'un polynôme de Lee–Yang, ceux des aimants (section « Copier les démonstrations ») : aimants, cristaux et graphes parlent ici de la même chose.

Programme : [`calculs/fleur_de_fourier.py`](calculs/fleur_de_fourier.py).

### La chimie : un gaz de nombres premiers

Imaginons un gaz dont les particules sont les nombres premiers : une particule « p » a l'énergie ln p, et un état du gaz est un entier n = 2^a·3^b·5^c…, qui dit combien il y a de particules de chaque sorte. Sa fonction de partition, la somme qui sert à tout calculer en physique statistique, vaut Σ n^(−β) = ζ(β) : c'est le « gaz de primons » (Julia, Spector, 1990).

- **Le produit d'Euler, c'est un mélange idéal.** Les espèces ne se parlent pas, donc la fonction de partition se factorise, une espèce par nombre premier : ζ(β) = Π 1/(1 − p^(−β)). C'est la définition d'un mélange idéal en chimie.
- **Une température maximale.** Quand β descend vers 1, la somme explose : on ne peut pas chauffer ce gaz au-delà de la température 1, comme le gaz de cordes de la physique (température de Hagedorn).
- **Les fermions et le casino.** Si chaque espèce ne peut être présente qu'une fois (des fermions), il ne reste que les entiers sans facteur carré, et le signe (−1)^(nombre de fermions) est exactement μ(n), la fonction de Möbius. La somme Σ μ(n) n^(−β) = 1/ζ(β) compare les états à nombre pair et à nombre impair de fermions. L'hypothèse de Riemann dit que, jusqu'à l'énergie ln x, les deux s'équilibrent à √x près (au facteur x^ε près) : c'est le casino de Möbius, vu par un physicien (Spector).
- **Les zéros n'existent que pour un gaz infini.** En physique, les zéros de la fonction de partition aux températures complexes (les « zéros de Fisher ») annoncent les transitions de phase. Pour le gaz de primons, ce sont les zéros de ζ (au-delà de la température de Hagedorn, en prolongeant la somme), et l'hypothèse dit qu'ils sont tous sur la droite Re β = ½ : ce serait un « théorème de Lee–Yang » pour le gaz des nombres premiers. Or un mélange fini, avec les premiers jusqu'à P, n'a aucun zéro : un produit fini ne s'annule jamais. Comme les transitions de phase, qui n'apparaissent que pour un système infini (Lee et Yang, 1952), les zéros de ζ naissent seulement quand toutes les espèces sont là. On l'avait vu avec les premiers pairs et impairs : aucune partie finie ne porte l'hypothèse.

### Russell et les ensembles : chaque zéro est-il son propre reflet ?

Au cœur de Riemann, il y a une autoréférence qui ne tourne pas au paradoxe. La cloche de Gauss e^(−πx²) est sa propre transformée de Fourier. Les entiers aussi : la diffraction d'un peigne posé sur les entiers est le même peigne (formule de Poisson). L'ensemble des entiers est son propre dual. De cette autoréférence, Riemann a tiré la symétrie s ↔ 1 − s de ζ, par la fonction thêta : θ(1/t) = √t·θ(t).

Cette symétrie range les zéros par paires de reflets, ρ et 1 − ρ̄, de part et d'autre de la droite critique. L'hypothèse de Riemann dit que chaque zéro est son propre reflet : ρ = 1 − ρ̄, c'est-à-dire Re ρ = ½. C'est la question de Russell, « x ∈ x ? », posée à chaque zéro (deuxième ligne du tableau de la section « Russell, les ensembles et les jeux »). Chez Russell, l'autoréférence sans limite fait tout casser ; chez Riemann, l'autoréférence de Poisson est encadrée, et elle donne une symétrie. Ce qui manque, c'est la raison pour laquelle aucun zéro n'aurait un reflet distinct de lui-même.

### La théorie des jeux : l'attaque par paquets

Le spectrogramme est un jeu. L'Attaquant cherche un zéro hors de la droite : à chaque coup, il choisit un paquet d'ondes, une position x et une fréquence γ, et il gagne s'il entend un crescendo. Le Défenseur, ce sont les nombres premiers. Le critère de Weil (le jeu de Weil, section « Six autres pistes ») dit que l'hypothèse équivaut à : « l'Attaquant ne gagne jamais, quel que soit son paquet ». Jusqu'à 10¹⁰, aucune attaque de la figure ne gagne : pas de note en trop, et les dix premières notes gardent leur volume (|β − ½| ≤ 0,006). C'est bien moins que ce qu'on sait vérifier autrement, mais c'est la même idée, en musique.

Et la « résolution par paquets » marche, mais pour les paires. Un écart h seul, celui des jumeaux, n'entend rien ; la coalition des 30 écarts entend toute la musique. En théorie des jeux, une coalition peut gagner là où chaque joueur seul perd. Ici, c'est un fait de statistique : les bruits des écarts se compensent en partie, la musique s'additionne.

### Ce qu'on retient du détour

1. **Les nombres premiers jouent la musique des zéros** (c'est la formule explicite, connue). On en mesure le volume total (0,2145, pour 0,2149 prédit) et la partie réelle des dix premières notes (½ à 0,006 près).
2. **Des zéros, on remonte au facteur des premiers jumeaux** : κ = 0,95 ± 0,01, pour 1 attendu. C'est l'équivalence de Keating et Smith, vue sur des nombres calculés ici.
3. **En sens inverse, les paires de premiers rejouent la musique des zéros**, au volume 2S(h) (0,98 ± 0,04 fois la prédiction avec un filtre adapté), les jumeaux seuls compris (1,09 ± 0,15). Et elles rejouent aussi les notes des fonctions L de Dirichlet, avec le signe prédit (14 σ pour χ₅). Les triplets aussi, au volume 3·S(H), avec en plus une note que les paires ne jouent jamais, celle d'un caractère impair (χ₃, 7 σ). Plus loin, jusqu'à 10¹¹ et 10¹² : la règle vaut pour les 40 conducteurs essayés (1,01 ± 0,02 fois la prédiction, signe compris), elle tient sur des données qu'on n'avait pas vues, et elle explique 36 % de ce qu'on prenait pour du bruit. Jusqu'où ? Avec tous les conducteurs jusqu'à un million : la règle tient tant qu'ils sont petits devant √x, elle plafonne aux deux tiers de la musique quand ils sont de l'ordre de √x, et au-delà elle compte chaque paire deux fois. Pour les triplets, la règle seule plafonne plus bas, entre 35 et 40 % : il leur manque un étage, la musique de leurs trois paires, qu'ils rejouent au volume S(H)/S(h) (1,00 ± 0,01 fois la prédiction). Avec ce deuxième étage, ils retrouvent les deux tiers, pour des conducteurs de l'ordre de ∛x. Les quadruplets font de même avec leurs trois étages, vers ∜x (68, 67 et 67 % dans les trois tranches de 10⁶ à 10¹⁰) ; chaque étage qui manque coûte à peu près la moitié. Une carte de cette musique, conducteur par conducteur, en donne une raison : elle remplit également une région dont la règle ne peut lire, au mieux, que les deux tiers. C'est un calcul d'aires, et le même calcul, en volumes, redonne les courbes des triplets et des quadruplets. Le cube des triplets, mesuré à son tour, a bien cette géométrie : silence sous un plan, remplissage uniforme au-dessus.
4. **Un graphe quantique fait de boucles ln p** reproduit la statistique des zéros avec un champ magnétique, mais pas leur diffraction : ses trajets se combinent, et le signe est inversé. L'instrument de Riemann, s'il existe, est d'un autre genre.
5. **Le gaz de primons et le paradoxe de Russell** disent la même chose autrement : les zéros naissent de l'infinité des espèces, et l'hypothèse demande que chaque zéro soit son propre reflet.

Rien de tout cela ne démontre l'hypothèse de Riemann, ni la conjecture des premiers jumeaux.

## Savoir et comprendre : l'hypothèse B de Feynman

Dans *Seeking New Laws*, sa dernière conférence Messenger à l'université Cornell (1964), Richard Feynman raconte deux choses.

**Deux théories A et B qui donnent exactement les mêmes résultats.** Elles sont mathématiquement équivalentes, et pourtant elles ne se valent pas. Pour deviner une loi nouvelle, on modifie un peu la théorie ; or une petite modification de A et une petite modification de B mènent à des endroits très différents. Un bon physicien garde donc plusieurs formulations en tête.

**L'astronome maya.** Les Mayas prédisaient Vénus et les éclipses avec des règles d'arithmétique d'une grande précision. Un jeune homme vient dire au savant : et si c'étaient des boules de roche, là-haut, qui tournent ? Le savant lui demande si son idée prédit les éclipses aussi bien que les tables. Pas encore. Alors on l'oublie. C'est la différence entre savoir (calculer juste) et comprendre (avoir une image qui pourra aller plus loin).

L'idée de départ de ce projet était exactement celle-là : inventer une hypothèse B, démontrable, qui donne les mêmes résultats que l'hypothèse de Riemann. Il faut d'abord être honnête sur un point. Si B est exactement équivalente à l'hypothèse, démontrer B, c'est démontrer l'hypothèse : il n'y a pas de raccourci. Mais Feynman a raison, la forme compte : pour les courbes, c'est une reformulation (une positivité sur la surface C × C, section « Dans ce monde-là ») qui a rendu la preuve possible. Et si B est plus faible, on peut parfois la démontrer, et elle donne alors les mêmes résultats pour bien des questions. Le test de Feynman dit où A et B se séparent : on tourne un bouton.

### Chaque forme de l'hypothèse a son bouton

| Forme de l'hypothèse | Le bouton | Faux | L'hypothèse | Démontré |
|---|---|---|---|---|
| Möbius (Littlewood, 1912) | l'exposant θ dans \|M(x)\| ≤ x^θ | θ < ½ ; même \|M(x)\| < √x (Mertens) est faux (Odlyzko et te Riele, 1985) | θ = ½ + ε | θ = 1 : le théorème des nombres premiers (1896) |
| Robin (1984) | la constante c dans σ(n) < c·n·ln ln n, pour n > 5 040 | c < e^γ | c = e^γ ≈ 1,781 | c > e^γ, pour n assez grand |
| de Bruijn–Newman | le temps t de « chaleur » (carte des pistes) | t < 0 (Rodgers et Tao, 2018) | t = 0 | t ≥ 0,2 (Platt et Trudgian, 2021) |
| Weil (1952) | les poids des nombres premiers | tout autre poids, si l'hypothèse est vraie (Théorème 1, plus haut) | les vrais poids | — |
| Liouville et Selberg–Delange (calcul ci-dessous) | z dans Σ z^Ω(n) | — | z = −1 | tout z ≠ −1 du cercle \|z\| = 1 : le terme principal est un théorème |
| Le hasard (Wintner ; Aymone et Sidoravicius) | le biais des signes ±1 vers −1 | — | biais total : c'est μ | aucun biais : un théorème (Wintner, 1944) |
| Les premiers en progression (Bombieri–Vinogradov) | le niveau ϑ : jusqu'où vont les modules, x^ϑ | ϑ = 1 sous sa forme la plus forte (Friedlander et Granville, 1989) | ϑ = ½ pour chaque module : l'hypothèse généralisée | ϑ = ½ en moyenne (1965) ; un peu plus de ½ pour des modules sans grand facteur premier (Zhang, 2013) |

La lecture du tableau est frappante : dans toutes ses formes, l'hypothèse est au bord. Un cran du mauvais côté, elle devient fausse (le √x de Mertens, la constante de Robin, le temps négatif de de Bruijn–Newman) ; un cran de l'autre côté, elle devient plus faible, et souvent démontrée. Rodgers et Tao l'ont prouvé pour de Bruijn–Newman : si l'hypothèse est vraie, elle l'est de justesse. Notre cascade de Weil disait la même chose (la marge fond vers zéro) : aucune inégalité « avec de la marge » ne la démontrera.

**La meilleure hypothèse B connue : Bombieri–Vinogradov.** Démontrée en 1965, elle dit que les nombres premiers se répartissent dans les progressions arithmétiques aussi bien que le prédit l'hypothèse de Riemann généralisée, non pas pour chaque module, mais en moyenne sur les modules jusqu'à √x. Pour beaucoup d'applications, c'est aussi bon : le théorème de Chen (1973), selon lequel tout nombre pair assez grand est la somme d'un premier et d'un nombre ayant au plus deux facteurs premiers, repose dessus. Et voici la remarque de Feynman, presque mot pour mot : en la modifiant un tout petit peu, au niveau ½ + 1/584 pour des modules sans grand facteur premier, Zhang (2013) a obtenu une infinité de paires de premiers à distance bornée, ce que l'hypothèse généralisée elle-même ne donne pas. A et B donnaient les mêmes résultats ; leurs petites modifications, non.

### L'aiguille de Liouville

![Pour |z| = 1, la somme des z^Ω(n) suit le théorème de Selberg–Delange partout sauf en z = −1, où le terme principal s'annule ; un petit tour de bouton autour de −1 change tout ; le vrai μ et des Möbius au hasard ont la même échelle √x, mais seul le vrai μ a des raies aux zéros de ζ](bouton_de_feynman.png)

La fonction de Liouville vaut λ(n) = (−1)^Ω(n), où Ω(n) compte les facteurs premiers de n avec leur multiplicité (Ω(12) = 3, car 12 = 2·2·3). L'hypothèse de Riemann revient à dire que L(x) = Σ λ(n) reste de l'ordre de √x (section « La taille, pas le signe »). Voici le bouton : remplacer −1 par un nombre z quelconque, et regarder Σ z^Ω(n).

- **Pour tout z ≠ −1, c'est un théorème.** La méthode de Selberg (1954) et Delange donne Σ_{n ≤ x} z^Ω(n) ≈ x (ln x)^(z − 1)·G(z)/Γ(z), où G(z) est un produit sur les nombres premiers et Γ la fonction gamma. On a tout calculé exactement jusqu'à 10⁹ : sur tout le cercle |z| = 1, calcul et théorème se superposent (2 233 contre 2 281 fois √x en z = i, avec deux termes de la formule).
- **En z = −1, tout s'annule.** La fonction Γ a un pôle en −1 : 1/Γ(−1) = 0, et le terme principal disparaît exactement, avec tous ses termes correctifs. Il ne reste que la musique des zéros, de l'ordre de √x (0,80·√x à 10⁹). C'est la pointe de l'aiguille, et l'hypothèse de Riemann dit que rien de plus grand ne s'y cache.
- **Un tout petit tour de bouton change tout.** En z = −0,99, le théorème prédit un terme principal d'environ −0,016·x/(ln x)², minuscule à côté de x, mais qui dépasse √x vers 5·10⁸ ; à 10⁹, la somme vaut déjà −2,52·√x, et elle s'éloigne pour toujours. En z = −1,01, elle part de l'autre côté. C'est exactement la remarque de Feynman : une modification infime de B, un résultat extrêmement différent.
- **Au passage, le biais de Pólya.** La moyenne de L(x)/√x, prise le long de ln x, vaut −0,679 ; la formule explicite prédit 1/ζ(½) = −0,685. C'est ce biais qui faisait croire que L(x) restait toujours négatif.

Ce que cela dit : une théorie B démontrable (Selberg–Delange) donne la bonne réponse partout sur le cercle sauf en un point, et ce point est l'hypothèse. Pour la démontrer par ce chemin, il faudrait savoir que ce qui reste en z = −1 est de l'ordre de √x ; aujourd'hui, on ne sait le borner que par une quantité à peine plus petite que x.

### Une hypothèse B démontrable : le hasard

Aurel Wintner (1944) a eu l'idée la plus simple : remplacer les signes de la fonction de Möbius par des pile ou face. On garde les entiers sans facteur carré, mais chaque nombre premier reçoit un signe ±1 au hasard, et f(n) est le produit des signes de ses facteurs. Pour ces « Möbius au hasard », l'analogue de l'hypothèse de Riemann est un théorème : presque sûrement, leur somme reste de l'ordre de x^(½ + ε). Voilà une hypothèse B démontrable qui donne, pour la taille, le même résultat que l'hypothèse de Riemann.

- **Même échelle, pas le même volume.** Entre 10⁶ et 10⁹, le maximum de nos six tirages au hasard va de 0,9 à 1,6 fois √x ; le vrai M(x) reste sous 0,45·√x. Le vrai μ est plus sage que le hasard, parce que sa musique n'a que quelques notes fortes. Il finira pourtant par dépasser √x, très loin (Odlyzko et te Riele, 1985). En moyenne, le hasard fait même un peu mieux que √x, d'un facteur (ln ln x)^(1/4) : c'est un théorème de Harper (2020).
- **Pas la même musique.** Le spectre en ln x du vrai M(x) n'a que des raies, aux zéros de ζ, et leurs volumes sont exactement ceux de la formule explicite, 2/|ρ ζ′(ρ)| (0,178 ; 0,084 ; 0,058…, mesurés comme prédits). Le hasard n'a pas de raies : c'est un bruit.
- **Le bouton du hasard.** Aymone et Sidoravicius ont truqué la pièce, très légèrement, vers −1, comme μ : pour une famille de ces fonctions, « rester à l'échelle √x » redevient équivalent à l'hypothèse de Riemann. Sans biais, c'est un théorème ; avec le biais total, c'est μ ; et dès qu'on penche vers μ, on retombe sur le problème.

Programmes : [`calculs/liouville_hasard.py`](calculs/liouville_hasard.py) (le crible) et [`calculs/bouton_de_feynman.py`](calculs/bouton_de_feynman.py).

### Le jeune Maya

La leçon des Mayas vaut pour tout ce projet. Nos calculs sont des tables de prêtres : tous les nombres premiers jusqu'à 10¹⁰, les jumeaux jusqu'à 10¹², 138 069 zéros, κ = 0,95, les volumes 2S(h) et S(h)·c_χ(h), justes à quelques pour cent. Ils prédisent très bien, et ils ne démontrent rien. Pour les courbes, les « boules de roche » existaient : les points de la courbe, et la surface C × C où la positivité devient de la géométrie (Weil) ; elles ont tout expliqué d'un coup. Pour ζ, personne ne les a trouvées. Notre fleur de nombres premiers était une tentative de boule de roche : un vrai objet physique, avec la bonne statistique. Elle a échoué exactement là où Feynman conseille de regarder, à une petite modification près : ses trajets se combinent, ceux de ζ non. Le programme d'Alain Connes cherche ces boules de roche : un espace où les nombres premiers seraient des orbites qui ne se combinent pas.

### Ce qu'on retient

1. **L'idée de départ existe, et elle a déjà servi.** Des hypothèses B démontrables qui donnent les mêmes résultats que l'hypothèse de Riemann, il y en a : Bombieri–Vinogradov (en moyenne), Selberg–Delange (partout sauf en z = −1), le hasard (Wintner). La plus célèbre, un peu modifiée, a donné les écarts bornés entre premiers.
2. **Mais l'hypothèse est au bord, dans toutes ses formes.** Un cran d'un côté, elle devient fausse ; un cran de l'autre, plus faible et souvent démontrée. Elle tient sur une aiguille : aucune estimation « avec de la marge » ne la démontrera.
3. **Ce qui a marché ailleurs avait des boules de roche derrière.** Pour les courbes, une géométrie. Pour ζ, il manque l'objet ; nos tables, aussi précises soient-elles, ne le remplacent pas.

Rien de tout cela ne démontre l'hypothèse de Riemann.

## La formule qui calcule les nombres premiers

![En haut, les nombres premiers entre 1 900 et 2 000 lus un par un dans la formule nourrie des seuls zéros ; en bas, l'erreur de cette lecture, et les comptes exacts des nombres premiers jusqu'à 10¹⁴ obtenus avec les zéros et une petite fenêtre](premiers_par_les_zeros.png)

Cette formule existe. Riemann l'a écrite en 1859, von Mangoldt l'a démontrée en 1895 : c'est la formule explicite. Notons Π(x) le nombre de puissances de nombres premiers p^k ≤ x, chacune comptée avec le poids 1/k. Alors, exactement,

Π(x) = li(x) − Σ_ρ li(x^ρ) − ln 2 + ∫_x^∞ dt / (t(t² − 1) ln t),

où ρ parcourt les zéros non triviaux de ζ. Le nombre de nombres premiers s'en déduit : π(x) = Π(x) − π(√x)/2 − π(∛x)/3 − … La formule est vraie, que l'hypothèse de Riemann le soit ou non. Ce n'est pas une heuristique, c'est un théorème. La page interactive en montre le principe avec 150 zéros ; on l'a poussée jusqu'au bout.

**Des zéros très précis.** Nos 138 069 zéros jusqu'à la hauteur 100 000 n'étaient justes qu'à 10⁻³ ou 10⁻⁵ près : assez pour écouter, pas pour compter. On les a affinés à environ 10⁻¹¹ près, avec la formule d'Euler–Maclaurin sous la hauteur 5 000 et la formule de Riemann–Siegel, avec ses cinq premiers termes correctifs, au-dessus. Les premiers zéros coïncident avec les valeurs connues à 10⁻¹⁴ près, et le 100 000ᵉ vaut 74 920,827498994.

**Les zéros seuls lisent chaque nombre premier.** Pour chaque demi-entier n + ½, on nourrit la formule des seuls zéros : aucun crible, aucun nombre premier en entrée. On adoucit un tout petit peu la marche, assez peu pour ne toucher aucun entier (largeur 1/(9(2n + 1)) en échelle logarithmique). La formule donne alors Π(n + ½) à 0,11 près au pire, et le saut entre n − ½ et n + ½ vaut 1 exactement quand n est premier (½ pour un carré de nombre premier, ⅓ pour un cube…). On lit ainsi, un par un, les 3 245 nombres premiers jusqu'à 30 000, sans en manquer ni en inventer un seul (figure, en haut). Pour aller plus loin, il faudrait des zéros plus hauts : séparer n de n + 1 demande des notes de plus en plus aiguës.

**Compter jusqu'à cent mille milliards.** Pour aller beaucoup plus loin, on adoucit davantage la marche : c'est la méthode analytique de Lagarias et Odlyzko (1987). La formule, nourrie des zéros, donne alors tout le compte, sauf une petite correction autour de x, qu'on obtient en criblant une fenêtre qui ne fait que 0,1 % de x (un programme en C). Chaque compte tombe sur un entier, à 10⁻⁶ près au pire, et cet entier est chaque fois la valeur connue :

| x | π(x), calculé avec les zéros | écart à l'entier | nombres criblés autour de x |
|---|---|---|---|
| 10⁶ | 78 498 | 1·10⁻⁹ | 1 082 |
| 10⁷ | 664 579 | 1·10⁻⁹ | 10 802 |
| 10⁸ | 5 761 455 | 5·10⁻¹¹ | 108 002 |
| 10⁹ | 50 847 534 | 3·10⁻⁹ | 1 080 002 |
| 10¹⁰ | 455 052 511 | 4·10⁻⁸ | 10 800 003 |
| 10¹¹ | 4 118 054 813 | 2·10⁻⁷ | 108 000 007 |
| 10¹² | 37 607 912 018 | 4·10⁻⁷ | 1 080 000 055 |
| 10¹³ | 346 065 536 839 | 1·10⁻⁶ | 10 800 000 527 |
| 10¹⁴ | 3 204 941 750 802 | < 10⁻⁶ | 108 000 005 251 |

Jusqu'à 10¹⁴, le crible ne regarde donc qu'un nombre sur mille ; tout le reste vient de la musique. C'est ainsi que se calculent les records : π(10²⁴), par Platt (2015), sans aucune hypothèse et avec 70 milliards de zéros, puis π(10²⁵), par Büthe (2017).

**Les « formules » qui trichent.** On sait écrire des formules exactes pour les nombres premiers. Celle de Willans (1964) utilise des factorielles (le théorème de Wilson). Avec la constante de Mills (1947), les parties entières de A^(3ⁿ) sont toutes des nombres premiers. Un polynôme à 26 variables a pour valeurs positives exactement les nombres premiers (Jones, Sato, Wada et Wiens, 1976). Avec la constante 2,920050977316… (Fridman et ses coauteurs, 2019), on itère f ↦ ⌊f⌋·(f − ⌊f⌋ + 1), et les parties entières successives valent 2, 3, 5, 7, 11… On l'a vérifiée : ses décimales redonnent les 60 premiers nombres premiers. Mais pour écrire ces décimales, il faut déjà connaître les nombres premiers. Ces formules sont exactes et n'apprennent rien : chacune cache un crible.

**Ce que la formule explicite ne fait pas.** Elle ne raccourcit pas le chemin. Il faut tous les zéros, et les zéros contiennent exactement la même information que les nombres premiers : c'est la même partition, jouée par deux orchestres. La méthode analytique demande environ √x opérations pour compter jusqu'à x. Personne ne sait faire beaucoup mieux, ni même trouver vite, sans hasard, un nombre premier d'une taille donnée : c'est un problème ouvert. Le projet collaboratif Polymath4 (2010) a seulement montré qu'on peut obtenir la parité de π(x) un peu plus vite que π(x) lui-même. Enfin, l'hypothèse de Riemann ne demande pas une formule, elle dit que celle-ci n'a pas de mauvaise surprise : toutes ses notes ont la même force, si bien que li(x) ne se trompe que d'environ √x·ln x.

**« Les nombres sont une création de l'homme. »** C'est vrai : on a choisi 1, l'addition et la multiplication. Mais on n'a pas choisi leurs conséquences, pas plus que les inventeurs des échecs n'ont choisi si les blancs gagnent en jouant parfaitement. Gödel a montré en 1931 que tout système de règles assez riche contient des énoncés vrais qu'il ne peut pas démontrer. L'hypothèse de Riemann est d'une espèce particulière : elle équivaut à dire qu'une certaine équation en nombres entiers n'a pas de solution (Davis, Matiyasevich et Robinson, 1976). Si elle était fausse, un calcul fini le montrerait. Donc, si elle était indémontrable, elle serait vraie. Le chaos des nombres premiers n'en est pas un : il est entièrement déterminé, et la formule explicite le décrit exactement. Ce qui manque n'est pas une formule, c'est une raison pour laquelle toutes ses notes ont la même force.

Programmes : [`calculs/zeros_precis.py`](calculs/zeros_precis.py) (les zéros affinés), [`calculs/premiers_par_la_musique.py`](calculs/premiers_par_la_musique.py) (les nombres premiers lus dans les seuls zéros), [`calculs/pi_par_les_zeros.py`](calculs/pi_par_les_zeros.py) et [`calculs/crible_fenetre.c`](calculs/crible_fenetre.c) (les comptes exacts).

## Le papillon de Lorenz, et Riemann hors des entiers

![L'attracteur de Lorenz et quatre de ses orbites périodiques, l'effet papillon, le nombre d'orbites de n tours comparé à la formule de Gauss, le théorème des nombres premiers du papillon, et un tableau des plus petits « nombres premiers » du papillon](papillon.png)

**L'attracteur de Lorenz.** En 1963, le météorologue Edward Lorenz réduit un modèle de convection (de l'air chauffé par le bas) à trois équations :

dx/dt = 10 (y − x),   dy/dt = x (28 − z) − y,   dz/dt = x y − (8/3) z.

Rien n'y est laissé au hasard : le présent fixe tout l'avenir. Pourtant la trajectoire ne se répète jamais. Elle tourne autour de deux « ailes », passe de l'une à l'autre sans régularité, et dessine le papillon. Elle est imprévisible à long terme : deux départs distants de 10⁻¹⁰ s'écartent comme e^(0,904·t) (figure, en haut à droite). Une erreur est donc multipliée par e toutes les 1,1 unités de temps, et par dix milliards en 25 unités environ. C'est l'effet papillon : la conférence de Lorenz, en 1972, demandait si le battement d'ailes d'un papillon au Brésil peut déclencher une tornade au Texas. Mais la forme, elle, ne change pas : toutes les trajectoires finissent sur le même objet, l'attracteur, un feuilleté infini de dimension 2,06 environ. Qu'il existe vraiment, et ne soit pas un artefact des ordinateurs, n'a été démontré qu'en 2002, par Warwick Tucker, avec une preuve assistée par ordinateur : c'était le 14ᵉ problème de Smale.

**Un chaos qui a un squelette.** Dans ce chaos se cache une infinité de trajectoires périodiques, toutes instables. On les note par les ailes visitées à chaque tour : LR fait un tour à gauche, un tour à droite, et recommence ; LLR, deux tours à gauche et un à droite ; et ainsi de suite. Chaque mot de 20 lettres au plus qui n'est pas la répétition d'un mot plus court donne exactement une orbite. Au-delà, quelques mots manquent : aucune trajectoire ne fait plus de 25 tours de suite du même côté (c'est ce que fait celle qui sort de l'origine), et un mot qui contient une série plus longue n'a pas d'orbite. Et toute trajectoire du papillon suit tour à tour, de très près, des morceaux de ces orbites : comme les entiers se fabriquent avec les nombres premiers, le chaos se fabrique avec elles. Les physiciens les appellent d'ailleurs « cycles premiers » (Cvitanović). On les a toutes calculées jusqu'à 13 tours : 1 375 orbites, aucune ne manque (l'application de Lorenz donne un point de départ, puis la méthode de Newton sur les équations elles-mêmes les fixe à 10⁻¹¹ près). Viswanath (2003) est allé jusqu'à 20 tours : 111 011 orbites, toutes là aussi.

**Compter les cycles comme Gauss comptait les polynômes.** Jusqu'à 20 tours au moins, le nombre d'orbites de n tours (1, 2, 3, 6, 9, 18, 30, 56…) est exactement (1/n)·Σ μ(d)·2^(n/d), la somme portant sur les diviseurs d de n (figure, au milieu à droite). C'est la formule de Gauss pour les polynômes irréductibles de degré n à coefficients 0 et 1, les « nombres premiers » des polynômes modulo 2 : le monde où, on l'a vu avec la surface C × C, l'hypothèse de Riemann est démontrée. Seule différence : les deux polynômes de degré 1, X et X + 1, correspondent aux centres des deux ailes, qui ne sont pas des orbites. Mesurer chaque orbite par son nombre de tours, un entier, c'est donc retomber dans le monde des polynômes, où tout est démontré.

**Des nombres premiers qui ne sont pas des entiers.** Mesurons plutôt chaque orbite par sa durée, sa période T. LR dure 1,5587 unités de temps, LLR 2,3059, LLLR 3,0236, LLRR 3,0843… (figure, tableau) : des nombres réels quelconques. Ce sont des « nombres premiers » qui ne sont pas des entiers. Ils ont leur théorème des nombres premiers : il y a environ li(e^(h·t)) orbites de période au plus t, où h ≈ 0,915 est l'entropie topologique du papillon (figure, en bas à gauche). C'est exactement π(x) ≈ li(x), avec x = e^(h·t). Pour les flots « uniformément chaotiques », c'est un théorème (Margulis, 1969 ; Parry et Pollicott, 1983) ; pour le papillon, on l'observe.

**La fonction zêta du papillon.** Comme Euler, on fait un produit sur les nombres premiers : 1/ζ(s) = Π_p (1 − e^(−s·T_p)/|Λ_p|), où Λ_p est le facteur dont une petite erreur grossit en un tour de l'orbite p (4,71 pour LR). C'est la fonction zêta de Ruelle (1976). On la développe « en cycles », à la manière de Cvitanović, avec nos 1 375 orbites : les orbites longues suivent les courtes, leurs contributions se compensent, et la série converge. Trois vérifications. D'abord, s = 0 est bien un zéro (à 2·10⁻³ près avec les orbites jusqu'à 13 tours) : rien ne s'échappe de l'attracteur. Ensuite, l'exposant de Lyapunov tiré des seules orbites vaut 0,908 avec les orbites jusqu'à 13 tours, et 0,905 en extrapolant, pour 0,904 mesuré directement (la valeur connue est 0,906). Enfin, l'entropie vaut h ≈ 0,915 : un peu plus que l'exposant de Lyapunov, comme le veut la théorie (formule de Pesin).

**Ses zéros ne sont pas alignés.** Les autres zéros de cette zêta sont complexes. Ce sont les « résonances de Ruelle–Pollicott » : ils disent à quelle vitesse le papillon oublie son passé. Les plus nets sont s = −0,10 ± 8,30 i, puis −0,21 ± 16,49 i, puis −0,38 ± 18,61 i (deuxième figure, en bas à droite). Le premier dit que le papillon tourne à 8,30 radians par unité de temps (un tour en 0,76) et oublie sa phase en une dizaine d'unités de temps. Ces zéros ne sont pas sur une droite, et personne ne s'attend à ce qu'ils le soient : le papillon n'a pas d'hypothèse de Riemann. Ce qui est démontré (Araújo et Melbourne, 2016), c'est qu'il oublie à vitesse exponentielle : c'est l'analogue d'une bande sans zéro, comme la région sans zéro de de la Vallée Poussin pour ζ (1899), pas d'une droite.

**Trois mondes de nombres premiers non entiers.**

1. **Beurling (1937).** On choisit n'importe quels nombres réels plus grands que 1 comme « nombres premiers », et leurs produits comme « entiers ». L'hypothèse de Riemann n'y est pas automatique. Diamond, Montgomery et Vorhauer (2006) construisent des systèmes dont les « entiers » sont aussi réguliers qu'on veut, et dont la zêta a pourtant des zéros loin de la droite ; Broucke, Debruyne et Vindas (2020) construisent l'inverse. Des nombres premiers et une multiplication ne suffisent donc pas.
2. **Les géodésiques de la surface modulaire (Selberg, 1956).** Cette surface est le demi-plan de Poincaré, replié par les matrices entières de déterminant 1. Ses « nombres premiers » sont ses géodésiques fermées, les boucles où un fil tendu ne glisse pas, et leur taille est N = e^(longueur) : 6,854… pour la plus courte, ((3 + √5)/2)². Leur zêta a ses zéros « spectraux » sur la droite Re s = ½. C'est démontré, parce qu'ils viennent des fréquences de vibration de la surface, et qu'un opérateur symétrique (le laplacien) n'a que des fréquences réelles.
3. **Le papillon (Ruelle, 1976).** Pas de droite : ses zéros s'éparpillent.

**Le même squelette, deux horloges.** Étienne Ghys (2007) a démontré un fait étonnant : les orbites périodiques du modèle géométrique du papillon, vues comme des nœuds dans l'espace, sont exactement les mêmes nœuds que les géodésiques fermées de la surface modulaire (suivies dans l'espace à trois dimensions des positions et des directions), et avec le même mot (on remplace L et R par les matrices (1 1 / 0 1) et (1 0 / 1 1)). Pour les équations de Lorenz elles-mêmes, chaque orbite périodique est l'un de ces nœuds ; seuls les mots à trop longues séries n'ont pas d'orbite. LR correspond à la géodésique de taille 6,854, LLR à celle de taille 13,93, et ainsi de suite (figure du papillon, tableau). Les deux horloges ne s'accordent pas : LLRR et LLLLR ont la même taille sur la surface modulaire, 33,97, mais pas la même période dans le papillon, 3,08 et 3,73. Ce sont donc les mêmes « nombres premiers », mesurés avec deux horloges : la période du papillon donne une zêta sans hypothèse de Riemann, la longueur sur la surface modulaire en donne une où l'hypothèse est démontrée. L'hypothèse ne tient pas aux nombres premiers eux-mêmes, mais à la façon de les mesurer, c'est-à-dire à l'existence d'un instrument symétrique caché.

![La musique des géodésiques fermées de la surface modulaire et la prédiction de Selberg, superposées ; un zoom sur la bosse due au premier zéro de Riemann ; le compte des géodésiques ; et les zéros de trois fonctions zêta dans le plan complexe](trois_mondes.png)

**On a écouté les géodésiques.** Un programme en C énumère toutes les géodésiques fermées primitives de trace au plus 100 000, donc de taille au plus 10¹⁰ : il y en a 455 058 197, trouvées en deux minutes. Sous 10¹⁰, il y a 455 052 511 vrais nombres premiers, et li(10¹⁰) = 455 055 614 : même loi. On écoute ensuite leur musique, exactement comme celle des nombres premiers (deuxième figure, en haut). Chaque pic tombe sur une fréquence propre de la surface, une « forme de Maass » : 9,535 pour 9,5337 (valeur de la base de données LMFDB), 12,175 pour 12,1730, 13,770 pour 13,7798, 14,365 pour 14,3585… Les vingt premières y sont ; deux très proches, 19,423 et 19,485, donnent un pic double.

**Et la moitié des zéros de Riemann.** Entre les pics, de petites bosses : en 7,065, 10,53 et 12,545. Ce sont γ₁/2 = 7,067, γ₂/2 = 10,511 et γ₃/2 = 12,505 : les zéros de Riemann divisés par deux. La surface modulaire a une pointe qui file à l'infini ; les ondes qui s'y perdent sont réglées par la fonction φ(s) = Λ(2s − 1)/Λ(2s), où Λ est la fonction ζ complétée, et chaque zéro de ζ y laisse sa trace. La prédiction de Selberg, calculée sans aucune géodésique, avec les vingt formes de Maass et nos 150 premiers zéros de Riemann, se superpose à la musique : écart maximal 0,07 autour de 7,07 (contre 2,87 sans les zéros de Riemann), et 0,22 en moyenne quadratique de 3 à 24, pour des pics de hauteur 16 à 19. Les géodésiques de la surface modulaire « connaissent » donc les zéros de Riemann. Cela ne démontre rien sur eux : la droite démontrée est celle des formes de Maass, et les zéros de Riemann sont là à part, en s = ρ/2, sur la droite Re s = ¼ si et seulement si l'hypothèse de Riemann est vraie.

**Le compte des géodésiques** (deuxième figure, au milieu à droite). ψ(x) − x reste de l'ordre de quelques √x : entre −6,6·√x et +2,6·√x aux points mesurés, jusqu'à 10¹⁰. Les théorèmes ne garantissent guère mieux que x^(25/36) (Soundararajan et Young, 2013) : même là où l'hypothèse de Riemann est démontrée, l'erreur du compte n'est pas démontrée de l'ordre de √x, car la zêta de Selberg a beaucoup plus de zéros que celle de Riemann.

**Les nombres premiers sont-ils un chaos ?** Dans un sens précis, oui, mais pas celui du papillon. La formule explicite de Riemann a exactement la forme de la formule des traces de Gutzwiller, qui relie les orbites périodiques d'un système chaotique à ses fréquences : les nombres premiers y jouent les orbites, de longueur ln p, et les zéros les fréquences. Mais le papillon perd de l'information, il oublie : ses fréquences sont amorties et ses zéros s'éparpillent. Pour des zéros sur une droite, il faudrait un chaos qui n'oublie rien, un système quantique dont les niveaux d'énergie seraient les γ. Les écarts entre zéros ont la statistique de tels niveaux (Montgomery, 1973 ; Odlyzko, 1987). Berry et Keating (1999) ont proposé un candidat, l'énergie H = xp ; personne n'a su le rendre rigoureux. C'est le programme de Hilbert et Pólya (voir « Ce qu'il faudrait ajouter »).

**Ce qu'on en retient.**

1. **L'équivalent de Riemann hors des entiers existe, dans plusieurs mondes.** Il est démontré là où se cache un instrument symétrique (le Frobenius des courbes, le laplacien de la surface modulaire), faux ou sans objet là où la dynamique oublie (le papillon), et au choix dans le monde de Beurling.
2. **Le papillon a son théorème des nombres premiers, et même sa formule de Gauss, mais pas d'hypothèse de Riemann.** Ses nœuds sont pourtant ceux de la surface modulaire, où l'hypothèse est vraie : tout dépend de l'horloge.
3. **Pour les vrais nombres premiers, on ne connaît pas l'instrument.** Rien de tout cela ne démontre l'hypothèse de Riemann.

Programmes : [`calculs/papillon_premiers.py`](calculs/papillon_premiers.py) (les orbites périodiques), [`calculs/zeta_papillon.py`](calculs/zeta_papillon.py) (la zêta du papillon et ses zéros), [`calculs/geodesiques_modulaires.c`](calculs/geodesiques_modulaires.c) (les 455 millions de géodésiques) et [`calculs/musique_geodesiques.py`](calculs/musique_geodesiques.py) (leur musique, et la prédiction de Selberg).

## Vrai sur un premier, donc vrai pour tous ?

La question : existe-t-il un équivalent de l'hypothèse de Riemann sur les non-premiers, et peut-on raisonner ainsi : « c'est faux sur les non-premiers, c'est vrai sur un premier, donc c'est vrai pour tous les premiers » ? L'idée a trois formes précises, et chacune existe vraiment en mathématiques. On les a calculées toutes les trois.

1. **Sur les non-premiers.** L'hypothèse de Riemann est, mot pour mot, un énoncé sur les nombres composés (Robin).
2. **Sur chaque premier, séparément.** Dans un monde voisin, « vrai sur chaque nombre premier » est un théorème (Ramanujan, Deligne). Mais c'est une hypothèse « locale », pas la vraie.
3. **Un premier de plus à chaque marche.** C'est une récurrence (Nicolas), ou un passage à la limite (les produits d'Euler finis). Dans les deux cas, c'est le dernier pas, vers l'infini, qui manque.

![À gauche, le rapport σ(n)/(n ln ln n) pour tous les n jusqu'à 5 040, les 27 exceptions, les nombres premiers et les nombres colossalement abondants, qui frôlent e^γ ; à droite, τ(p)/(2p^(11/2)) pour les 9 592 premiers jusqu'à 100 000, en demi-cercle, et les 439 non-premiers qui dépassent la borne](non_premiers.png)

**L'hypothèse de Riemann sur les non-premiers (Robin, 1984).** Notons σ(n) la somme des diviseurs de n : σ(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28. Guy Robin a démontré que l'hypothèse de Riemann équivaut à

σ(n) < e^γ · n · ln ln n   pour tout n > 5 040,

où e^γ = 1,781… Pour un nombre premier p, σ(p) = p + 1, et l'inégalité est vraie de très loin dès p = 7 (figure, courbe violette). Ce sont les nombres les plus composés, ceux qui ont le plus de diviseurs, qui s'approchent de la limite : les nombres « colossalement abondants », comme 5 040 = 2⁴ · 3² · 5 · 7. Jusqu'à 5 040, il y a exactement 27 exceptions : 2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2 520 et 5 040 (seuls 2, 3 et 5 sont premiers, parce que ln ln n y est minuscule). L'hypothèse dit : plus aucune après 5 040. Il suffit pour cela de regarder les nombres colossalement abondants (Robin ; voir Broughan, 2017). On en a calculé 901, dont le plus grand facteur premier va de 31 à 10¹¹, jusqu'à 10^(4,3·10¹⁰) : tous sous la limite, avec une marge qui fond comme 1/√(ln n) (figure, en bas à gauche). Morrill et Platt ont vérifié l'inégalité jusqu'à 10^(10^13,1). Si l'hypothèse était fausse, il y aurait une infinité d'exceptions (Robin).

Le schéma de départ s'y retrouve, mais retourné : c'est vrai sur les premiers, trivialement, et ce sont les non-premiers qui pourraient tout faire tomber. L'hypothèse de Riemann est une affirmation sur les nombres les plus composés : aucun n'a « trop » de diviseurs.

**Vrai sur chaque premier : Ramanujan et Deligne.** Il existe un monde où « c'est vrai sur chaque nombre premier » est un théorème. En 1916, Ramanujan étudie la suite τ(n) : τ(2) = −24, τ(3) = 252, τ(5) = 4 830… Il conjecture |τ(p)| ≤ 2·p^(11/2) pour tout premier p, et Deligne le démontre en 1974, comme conséquence de l'hypothèse de Riemann pour les variétés sur les corps finis : c'est une hypothèse de Riemann « locale », nombre premier par nombre premier. On a calculé τ(p) exactement (formule de Niebur, en entiers de 128 bits) pour les 9 592 premiers jusqu'à 100 000 : tous respectent la borne, et ils se répartissent selon la loi en demi-cercle de Sato et Tate, démontrée en 2011 (figure, à droite). Et c'est faux sur des non-premiers : la même borne, |τ(n)| ≤ 2·n^(11/2), est fausse pour 439 non-premiers sous 100 000, le premier étant 799 = 17 × 47. Un non-premier a plusieurs « voix », ses facteurs, qui peuvent s'ajouter. La bonne borne est d(n)·n^(11/2), où d(n) est le nombre de diviseurs ; elle découle des premiers par simple multiplication, et elle tient pour tous les n ≤ 100 000.

C'est exactement le schéma de départ : vrai sur chaque premier, faux sous sa forme naïve sur des non-premiers, et la vérité sur les premiers donne tout le reste. Mais ce que cela démontre, c'est l'hypothèse locale. L'hypothèse de Riemann « globale » pour la fonction L de Ramanujan, Σ τ(n)/n^s, selon laquelle tous ses zéros sont sur la droite Re s = 6, reste ouverte. Pour ζ, c'est encore plus net : chaque facteur 1/(1 − p^(−s)) du produit d'Euler a ses notes parfaitement alignées, et pourtant les zéros de ζ ne viennent d'aucun premier en particulier, ils viennent de tous à la fois. Être vrai sur chaque premier séparément ne dit rien de ce que font tous les premiers ensemble. Dans le monde des courbes, c'est différent : chaque nombre premier p y est un monde à lui seul, le corps à p éléments, et l'hypothèse s'y démontre p par p (Weil). Pour ζ, il faudrait un monde qui contienne tous les premiers à la fois : c'est le rêve du « corps à un élément » (voir « Ce qu'il faudrait ajouter »).

![La marge de Nicolas qui baisse à chaque nombre premier jusqu'à 10¹¹, la même marge multipliée par √p ln p, la part qui vient des premiers au-delà de p et sa prédiction par les zéros ; en bas, les zéros des produits d'Euler finis, qui approchent ceux de ζ puis s'emballent](premier_apres_premier.png)

**Un premier de plus à chaque marche : la récurrence de Nicolas.** Jean-Louis Nicolas a démontré en 1983 que l'hypothèse de Riemann équivaut à une inégalité sur les produits 2, 2·3, 2·3·5, 2·3·5·7… des premiers nombres premiers. Écrite en logarithmes, elle dit que la marge F(p) reste positive à chaque nombre premier p, avec F(p) = Σ_{q ≤ p} −ln(1 − 1/q) − γ − ln ln θ(p), où θ(p) est la somme des ln q pour q ≤ p. Chaque nouveau nombre premier est une marche : c'est littéralement une récurrence. On l'a suivie, premier après premier, jusqu'à 10¹¹ : 4 118 054 813 nombres premiers, criblés en C en une dizaine de minutes. Trois constats.

1. **La marge baisse à chaque marche, sans aucune exception** (figure, A) : 4 118 054 811 marches, aucune remontée. Ce n'est pas un hasard, c'est un théorème (démontré dans la note [`demontre.pdf`](demontre.pdf), et sans doute connu des spécialistes). La marge baisse à la marche qui mène au nombre premier p exactement quand θ, juste avant p, est sous un seuil θ*(p), et ce seuil est compris entre p − ½·ln p − ¾ et p. Or Büthe a démontré en 2018 que x − θ(x) > 0,05·√x pour tout x ≤ 10¹⁹ : dès que p dépasse 11 835, c'est plus que ½·ln p + ¾, et en dessous on vérifie les 1 436 marches une à une. La marge baisse donc à chaque nombre premier jusqu'à 10¹⁹. Mais pas pour toujours : Littlewood a démontré en 1914 que θ(x) dépasse x une infinité de fois, et la marge remonte alors. La première remontée a lieu avant 1,4·10³¹⁶ (Platt et Trudgian, 2016). Notre constat le plus net, vérifié quatre milliards de fois, n'est donc vrai que « sur une partie ». Et « vrai au rang k, donc vrai au rang k + 1 » ne peut pas venir de la marche elle-même : jusqu'à 10¹⁹, chaque marche fait perdre. La marge tend vers 0, et pourtant ne s'annule pas : elle vaut encore 2,4·10⁻⁷ en p = 10¹¹.
2. **La marge en p est faite de tout ce qui viendra après p.** Comme elle tend vers 0, la marge en p est exactement la somme de toutes les pertes à venir. La formule explicite de von Mangoldt la coupe en deux : une partie fixée par les premiers jusqu'à p, et une partie qui ne dépend que des premiers au-delà de p. Cette seconde partie, les zéros de ζ la prédisent : nos 138 069 zéros la redonnent à moins de 10⁻⁶ près au-delà de p = 10⁹ (figure, C). « Vrai au rang k » est donc un énoncé sur l'infini, pas sur les k premiers nombres premiers.
3. **Un bonus contre des vagues.** Multipliée par √p · ln p, la marge tend, si l'hypothèse est vraie, vers 2 plus des vagues. Le 2 vient des carrés de nombres premiers (c'est le biais de Tchebychev) ; les vagues viennent des zéros, et elles valent au plus ± 0,046 au total (la somme des 1/(ρ(1 − ρ)) sur les zéros ρ). Le bonus gagne, et de loin (figure, B ; à nos tailles, une correction d'environ −2/ln p tire encore la courbe un peu sous la bande, elle s'efface à l'infini). Si un seul zéro sortait de la droite, en β + iγ avec β > ½, sa vague grandirait comme p^(β − ½) et finirait par dépasser le bonus : la marge deviendrait négative une infinité de fois.

Une récurrence aurait donc besoin d'un pas chiffré : « si la marge vaut au moins c/(√p · ln p) au rang k, elle le vaut encore au rang k + 1 ». Ce pas revient à contrôler θ(x) − x à l'échelle de √x, c'est-à-dire à l'hypothèse de Riemann elle-même. C'est le même cercle que pour Weil (voir « Pourquoi on ne peut pas aller plus loin »).

**Tous les premiers d'un coup : le passage à la limite.** Autre version du schéma : démontrer « vrai avec les premiers jusqu'à X » pour chaque X, puis faire grandir X. Avec les seuls premiers p ≤ X, on fabrique un produit d'Euler fini P_X, que l'on symétrise comme ζ : sur la droite critique, ζ_X = P_X + χ·P̄_X, où P̄_X est le conjugué de P_X et χ le facteur de l'équation fonctionnelle. C'est l'idée de Gonek (2007), en plus simple (lui lisse le produit). Gonek démontre, sans aucune hypothèse, que tous les zéros de son modèle au-dessus d'une petite hauteur sont sur la droite : c'est « vrai avec les premiers jusqu'à X », mais presque par construction, parce que χ n'est de module 1 que sur la droite. Ces zéros convergent-ils vers ceux de ζ ? On a suivi les zéros entre les hauteurs 10 et 60, pour X allant de 2 à un million (figure, D et E). Au début, chaque premier ajouté les rapproche : l'écart moyen aux 13 zéros de ζ passe de 0,26 (avec le seul nombre 2) à 0,01 (avec les premiers jusqu'à 113). Puis il stagne, remonte lentement, et à partir de X ≈ 28 000 des zéros parasites apparaissent, bientôt par dizaines : 347 entre 10 et 60 pour X = 10⁶, au lieu de 13. La raison : sur la droite critique, le produit d'Euler ne converge pas, et les premiers au-delà de X de l'ordre de t² (t, la hauteur) le font exploser. Il faut donc couper à un X qui dépend de la hauteur, et l'erreur commise est alors réglée… par les zéros de ζ eux-mêmes. C'est la version la plus avancée du schéma, celle de Connes, Consani et Moscovici (voir « Recopier Selberg ») : un objet fabriqué avec les premiers ≤ x, dont les zéros sont démontrés réels. Il leur manque, précisément, la convergence.

**Faux sans les premiers.** Le schéma a aussi un versant démontré : sans produit d'Euler, c'est faux. La fonction de Davenport et Heilbronn (voir « Peut-on raisonner par récurrence ? ») a la même symétrie que ζ et des zéros hors de la droite ; les fonctions d'Epstein, qui comptent les points d'un réseau au lieu de multiplier des nombres premiers, aussi (Davenport et Heilbronn, 1936). On pense donc que ce sont les nombres premiers, avec leur multiplication, qui rendent l'hypothèse vraie : c'est la conjecture de Selberg pour toute sa « classe » de fonctions. Personne ne sait transformer le produit d'Euler en démonstration.

**Tout ce qu'on s'est dit, relu sous cet angle.**

| Ce qu'on a exploré | La forme de « vrai sur une partie, donc partout » | Ce qui marche | Ce qui manque |
|---|---|---|---|
| La récurrence de Weil (fenêtres, cascade) | Un premier de plus dans la fenêtre | Le premier pas est un théorème (Connes et Consani) | La marge fond (7·10⁻⁷³) : le pas ne peut pas être une estimation |
| Pólya, Mertens, π < li | Vrai sur un très long début | Vérifié des milliards de fois | Faux plus loin : vrai sur une partie ne suffit pas |
| Les courbes, la surface C × C | Vrai pour chaque premier p, chaque corps à p éléments | **Démontré** (Weil, Deligne) | Pas de « corps à un élément » connu pour les entiers |
| Ramanujan (ici) | Vrai sur chaque premier, puis on multiplie | **Démontré** (Deligne) ; 439 non-premiers sous 100 000 dépassent la borne naïve | C'est l'hypothèse locale ; la globale reste ouverte |
| Robin (ici) | L'hypothèse sur les non-premiers | Vraie sur les premiers, trivialement ; 901 nombres colossalement abondants vérifiés ici | Les plus composés frôlent la limite, avec une marge qui fond |
| Nicolas (ici) | Un premier de plus à chaque marche | 4 118 054 811 marches suivies | Chaque marche fait perdre ; la vérité au rang k se décide à l'infini |
| Produits d'Euler finis (ici) | Vrai avec les premiers ≤ X, puis X → ∞ | Les zéros sont sur la droite pour chaque X | Pas de convergence : au-delà de X ≈ t², ça s'emballe |
| La copie de Selberg (Connes, Consani, Moscovici) | Vrai avec les premiers ≤ x, puis la limite (Hurwitz) | Les deux étapes manquantes, vues par le calcul | La convergence, non démontrée |
| Davenport–Heilbronn, Epstein | Faux sans les premiers | **Démontré** | « Vrai grâce aux premiers » reste à démontrer |
| Les jumeaux, les triplets, la formule explicite | Les premiers rejouent les zéros, les zéros redonnent les premiers | Mesuré, et c'est un théorème (formule explicite) | Même information des deux côtés : aucun raccourci |
| Feynman : l'hypothèse B | Une forme plus faible, démontrable | Bombieri–Vinogradov, Selberg–Delange | Elles se séparent de l'hypothèse exactement sur l'aiguille |
| Le papillon et les géodésiques | Les mêmes « premiers », une autre horloge | **Démontré** pour les géodésiques (Selberg) | Pas d'instrument symétrique connu pour les entiers |

**Ce qu'on en retient.**

1. **Le schéma a la bonne forme, et il a déjà servi.** « Vrai sur chaque premier, séparément » est exactement ce qui a été démontré pour les courbes (Weil) et pour Ramanujan (Deligne). « Vrai avec les premiers jusqu'à x, puis à la limite » est exactement le programme de Connes, Consani et Moscovici.
2. **Pour ζ, le dernier pas est toute l'hypothèse.** Chaque marche fait perdre de la marge (4 118 054 811 fois sur 4 118 054 811, et c'est démontré jusqu'à 10¹⁹), la marge au rang k dépend de tous les premiers suivants, et les approximations finies ne convergent pas d'elles-mêmes. Une vérification finie, si grande soit-elle, plus un pas local, ne peut pas conclure.
3. **L'hypothèse est aussi une affirmation sur les non-premiers.** Pour Robin, les nombres les plus composés ne doivent jamais avoir trop de diviseurs. Cette forme est équivalente aux autres, et pas plus facile.
4. **Attention aux « preuves » qui circulent.** On trouve en ligne de nombreuses « démonstrations » de l'hypothèse par les critères de Robin ou de Nicolas. Aucune n'a été acceptée : chacune cache, quelque part, un pas qui suppose ce qu'il faut démontrer.

Rien de tout cela ne démontre l'hypothèse de Riemann.

Programmes : [`calculs/nicolas_premier_apres_premier.c`](calculs/nicolas_premier_apres_premier.c) (les 4 milliards de marches), [`calculs/nicolas_robin.py`](calculs/nicolas_robin.py) (la prédiction par les zéros, et les nombres colossalement abondants), [`calculs/ramanujan_tau.c`](calculs/ramanujan_tau.c) (τ(p) exact) et [`calculs/produits_euler_finis.py`](calculs/produits_euler_finis.py) (les zéros des produits d'Euler finis). Données : [`calculs/nicolas_1e11.txt`](calculs/nicolas_1e11.txt) et [`calculs/tau_premiers.txt`](calculs/tau_premiers.txt).

## Et la démonstration ? La tentative, et le mur

![L'onde la plus basse sans les pôles (une bosse positive, presque plate) et avec les pôles (une bosse étroite) ; les énergies de W et de B, entrelacées, de 10⁻⁵ à 10⁻⁵⁷ ; le rapport entre la plus petite énergie impaire et la plus petite énergie paire, comparé à la garantie γ₁²/R ; et l'écart x − θ(x), encadré jusqu'à 10¹⁹, loin au-dessus du seuil où la marge de Nicolas remonterait](structure_de_weil.png)

La question a fini par être posée telle quelle : « démontre-moi cette hypothèse ». Il n'y a pas de démonstration ici ; quand cette section a été écrite, il n'y en avait nulle part. Voici une tentative menée honnêtement jusqu'au bout : ce qu'elle démontre vraiment, et l'endroit exact où elle s'arrête. Les énoncés et leurs démonstrations complètes sont rédigés à part, dans une note de sept pages : [`demontre.pdf`](demontre.pdf).

**Où en est la recherche (novembre 2026).**

- **Par le calcul** : tous les zéros jusqu'à la hauteur 3·10¹² sont sur la droite (Platt et Trudgian, 2021).
- **En proportion** : plus des deux tiers des zéros sont sur la droite (août 2026).
- **Par la bande** : aucun zéro n'a une partie réelle supérieure à 7/8 (octobre 2026, formalisé avec le logiciel Lean, encore en cours de relecture). La méthode qui donne 11/12 ne peut pas descendre plus bas, d'après l'exposé qui en a été fait.

Entre 7/8 et ½, entre « deux tiers » et « tous », il ne manque pas un effort de plus : il manque une idée.

**La piste suivie.** La plus avancée est la copie de Selberg, de Connes, Consani et Moscovici (voir « Recopier Selberg »). Il lui manque deux étapes : montrer que l'onde la plus fragile d'une fenêtre est paire et seule à son niveau (étape 2), et montrer qu'elle converge quand la fenêtre grandit (étape 4). On a attaqué l'étape 2.

**Ce qu'on démontre.** On sépare l'énergie de Weil d'une fenêtre en deux : W = B + pôles. B contient la partie archimédienne et les nombres premiers ; le terme des pôles ne voit qu'une seule direction, c(t) = ch(t/2) pour les ondes paires et s(t) = sh(t/2) pour les impaires (lemme 5).

1. **Sans les pôles, l'onde la plus basse est une bosse positive, paire, seule à son niveau** (figure, A). C'est un théorème de Perron–Frobenius. La partie archimédienne est l'énergie d'un mouvement au hasard par sauts (formule de Lévy–Khintchine), et chaque nombre premier compte en négatif : remplacer une onde par sa valeur absolue ne peut que baisser l'énergie B.
2. **Les énergies de W et de B s'entrelacent** (figure, B). Ajouter une seule direction ne peut pas faire monter un niveau plus haut que le suivant : la plus petite énergie paire de W est coincée entre les deux premières de B. Quand elle est strictement sous la deuxième, elle est seule à son niveau. C'est le cas dans nos onze fenêtres (x de 2,5 à 64, avec 20 ondes de chaque parité), d'un facteur 4 900 à 1,4 million.
3. **« Presque nulle » devient une égalité.** Dès que B n'a qu'une seule direction négative (c'est le cas dans toutes nos fenêtres), la positivité de Weil équivaut à deux « règles de somme » : ⟨c, B⁻¹c⟩ ≤ −½ pour les ondes paires, ⟨s, B⁻¹s⟩ ≤ ½ pour les impaires. On mesure −½ − 2·10⁻³⁰ à x = 8 et −½ − 4·10⁻⁵⁸ à x = 64. Sans les pôles, B a une seule direction négative, la bosse du point 1 ; le terme des pôles la compense exactement. L'hypothèse de Riemann dit que cette compensation ne déborde jamais, dans aucune fenêtre.
4. **Si l'hypothèse est vraie, l'onde la plus basse est paire** (figure, C). La primitive d'une onde impaire est une onde paire, et elle est γ₁² ≈ 200 fois plus silencieuse en chaque zéro (γ₁ = 14,13…, le premier zéro). La plus petite énergie paire est donc au moins γ₁²/R fois plus basse que la plus petite énergie impaire, où R mesure la raideur de l'onde impaire (6,7 à 16,3 ici). On mesure un rapport de 119 à 1 485, pour une garantie de 12 à 30.

**Où cela s'arrête.**

- **Le point 4 suppose l'hypothèse.** Sans elle, « la plus basse est paire » reste à démontrer. Aucune comparaison grossière ne peut y arriver : les deux énergies à comparer valent 6·10⁻³⁰ et 5·10⁻²⁷ à x = 8, 2·10⁻⁵⁷ et 3·10⁻⁵⁵ à x = 64, alors que B a des énergies de l'ordre de 1 à 10. Il faut une identité exacte, pas une estimation.
- **Le point 3 est équivalent à l'hypothèse.** Il dit où est la difficulté ; il ne la lève pas.
- **L'étape 4, la convergence, n'est pas entamée.** Elle contient à elle seule l'essentiel de l'hypothèse.

La structure de « corde vibrante » de la conjecture A (les énergies alternent, la k-ième onde change k − 1 fois de signe) est celle que donnent les noyaux « totalement positifs » (Gantmacher et Krein). Or l'hypothèse de Riemann équivaut justement à la positivité totale d'une fonction tirée de ξ (Schoenberg ; Gröchenig, 2020) : c'est un indice que la conjecture A, pour toutes les fenêtres, est sans doute aussi profonde que l'hypothèse elle-même.

**La récurrence de Nicolas : un théorème, et une leçon** (figure, D). La marge de Nicolas baisse à chaque nombre premier jusqu'à 10¹⁹ ; elle remonte une infinité de fois plus loin, la première fois avant 1,4·10³¹⁶ (voir la section précédente). « Vrai pour les 234 millions de milliards de premiers nombres premiers » et « faux une infinité de fois » peuvent donc aller ensemble.

**Pourquoi plus de calcul n'y changerait rien.**

- L'hypothèse parle d'une infinité de zéros, et un calcul n'en traite qu'un nombre fini. Un calcul pourrait la réfuter, puisqu'un seul zéro hors de la droite suffirait ; il ne peut pas la démontrer.
- Toutes les marges tendent vers zéro : 2·10⁻⁵⁷ ici, 2·10⁻⁹⁹ avec 60 ondes. Aucun argument « avec du jeu » ne passe.
- Les progrès de 2026 ne sont pas venus d'un calcul plus long, mais d'idées nouvelles, vérifiées ensuite ligne à ligne par des spécialistes ou par un logiciel de preuve. Une « preuve » sans cette vérification ne vaudrait rien.

**Ce qu'il faudrait.** La note énonce trois conjectures précises : la simplicité (la plus petite énergie paire reste strictement sous la deuxième énergie de B), la parité (la plus basse est paire, sans supposer l'hypothèse) et la convergence. Les deux premières donneraient l'étape 2 ; la troisième est l'étape 4. Nous ne savons démontrer aucune des trois.

Rien de tout cela ne démontre l'hypothèse de Riemann.

Note et programmes : [`demontre.pdf`](demontre.pdf) (source : [`demontre.tex`](demontre.tex)) ; [`calculs/structure_de_weil.py`](calculs/structure_de_weil.py) (les deux secteurs, l'entrelacement et les règles de somme ; résultats dans [`calculs/structure_de_weil.txt`](calculs/structure_de_weil.txt)) ; [`calculs/nicolas_petits_premiers.py`](calculs/nicolas_petits_premiers.py) (la partie « calcul fini » du théorème sur la marge de Nicolas) ; [`calculs/controles_de_la_note.py`](calculs/controles_de_la_note.py) (contrôle numérique des formules de la note) ; [`calculs/papillon_serie_maximale.py`](calculs/papillon_serie_maximale.py) (les 25 tours de suite du même côté, pour la section du papillon).

## Et les non-premiers ? Leur fonction zêta

![À gauche, le paysage de la fonction zêta des nombres premiers dans la bande : des puits bleus aux zéros de ζ sur la droite ½, des pics orange aux zéros divisés par deux sur la droite ¼, et de plus en plus de puits et de pics vers la gauche ; à droite, sur la droite ½, la zêta des premiers plonge à chaque zéro pendant que celle des non-premiers monte ; en bas, la somme des familles de non-premiers converge vers ζ, presque nulle près d'un zéro](zeta_des_non_premiers.png)

La question : un nombre premier se définit par ses diviseurs, 1 et lui-même. Peut-on définir les non-premiers de la même façon ? Que donne la fonction zêta pour eux ? Et ne reste-t-il alors, pour les zéros, que la droite ½ ?

**Définir un non-premier comme on définit un premier.** Un nombre premier a exactement deux diviseurs. Un non-premier (on dit « composé ») en a au moins trois : il s'écrit a × b, avec a et b plus grands que 1. On range alors tous les entiers par leur nombre de facteurs premiers, comptés avec répétition : un seul pour les nombres premiers, deux pour 4, 6, 9, 10…, trois pour 8, 12, 18, 20…, et ainsi de suite. Les non-premiers sont toutes les familles à partir de deux. On les a comptées jusqu'à un milliard, avec un crible en C :

| Nombre de facteurs premiers | Exemples | Combien jusqu'à 10⁹ | Poids Σ 1/n² de la famille |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 1 (les nombres premiers) | 2, 3, 5, 7… | 50 847 534 | 0,4522 |
| 2 | 4, 6, 9, 10… | 160 788 536 | 0,1408 |
| 3 | 8, 12, 18, 20… | 229 924 367 | 0,0385 |
| 4 | 16, 24, 36, 40… | 212 385 942 | 0,0100 |
| 5 | 32, 48, 72, 80… | 150 982 388 | 0,0025 |
| 6 et plus | 64, 96, 144, 160… | 195 071 232 | 0,0009 |

Jusqu'à un milliard, 95 % des entiers sont des non-premiers. Les poids s'additionnent pour donner ζ(2) = π²/6 = 1,6449… : chaque famille a sa propre fonction zêta, et ζ est leur somme.

**Leur fonction zêta.** On coupe la somme ζ(s) = Σ 1/nˢ en trois : le nombre 1, les nombres premiers, les non-premiers.

ζ(s) = 1 + P(s) + C(s),   avec P(s) = Σ 1/pˢ sur les nombres premiers, et C(s) = Σ 1/nˢ sur les non-premiers.

P est la « fonction zêta des nombres premiers » (Glaisher, 1891). Le produit d'Euler la relie à ζ : le logarithme de ζ est la zêta des premiers, à de petites corrections près, ln ζ(s) = P(s) + P(2s)/2 + P(3s)/3 + … En inversant, P(s) = Σ μ(k)/k · ln ζ(ks). Cette formule calcule P, donc C = ζ − 1 − P, dans toute la bande où vivent les zéros.

**Ce que deviennent les zéros.** Là où ζ s'annule, son logarithme vaut −∞. Chaque zéro de ζ est donc un puits sans fond de P. Et comme ζ = 1 + P + C reste finie, C y monte à l'infini : chaque zéro est un pic de C (figure, A et B). Tout près du premier zéro, sur la droite ½, on mesure −8,7 pour P et +7,7 pour C : leur somme vaut −1,000, c'est-à-dire ζ = 0. Un zéro de ζ n'est donc un zéro ni pour les premiers ni pour les non-premiers : c'est l'endroit où les deux s'emballent en sens opposés et se compensent exactement.

**« Ne reste-t-il que la droite ½ ? » C'est exactement l'hypothèse de Riemann.** À droite de la droite ½, les seuls accidents possibles de P sont le point s = 1 et les zéros de ζ. L'hypothèse équivaut donc à ceci : la zêta des nombres premiers (ou celle des non-premiers) n'a aucun accident à droite de la droite ½, sauf en s = 1. Ce qu'on sait de cette zone :

- **à partir de 1** : rien, sauf le point 1 lui-même. C'est le théorème des nombres premiers (Hadamard, de la Vallée Poussin, 1896) ;
- **entre 7/8 et 1** : rien (annoncé en 2026, en cours de relecture) ;
- **sur la droite ½** : une infinité de zéros (Hardy, 1914), et plus des deux tiers de tous les zéros (2026) ;
- **entre ½ et 7/8** : on ne sait pas. C'est cette bande qu'il reste à vider.

**À gauche de la droite, c'est tout le contraire.** Chaque zéro connu de ζ réapparaît divisé par 2, sur la droite ¼, où il fait un pic ; divisé par 3, sur la droite ⅙ ; divisé par 5, par 6, par 7… Les accidents se serrent de plus en plus contre l'axe σ = 0, qui devient un mur : P ne peut pas être prolongée au-delà (Landau et Walfisz, 1920). ζ, elle, se prolonge à tout le plan. Les nombres premiers pris seuls sont beaucoup plus accidentés que tous les entiers ensemble.

**Pourquoi les non-premiers ne sont pas un raccourci.**

- **Ils portent la même information, en miroir.** Les entiers 1, 2, 3… sont parfaitement réguliers, et ζ n'a qu'un seul accident, en s = 1. Comme C = ζ − 1 − P, les accidents de C sont exactement ceux de P, en sens inverse. Pour les comptes, c'est encore plus simple : il y a x − 1 − π(x) non-premiers jusqu'à x. Jusqu'à 10¹⁴, la formule li(x) surestime le nombre de premiers de 314 890 ; elle sous-estime donc le nombre de non-premiers de 314 890. Savoir où sont les uns, c'est savoir où sont les autres.
- **Chaque famille a les mêmes accidents.** La zêta des produits de deux premiers vaut (P(s)² + P(2s))/2, celle des produits de trois premiers est un polynôme du même genre, et ainsi de suite : toutes s'emballent aux zéros de ζ. C'est leur somme qui s'annule (figure, C). Près du premier zéro, « 1 + les premiers » vaut 1,83 en module ; avec les produits de deux premiers, 2,46 ; il faut une vingtaine de familles pour approcher la vraie valeur, 0,076. Un zéro est un accord entre toutes les familles de non-premiers, pas la propriété d'une seule.
- **La coupe la plus fine est connue : pair ou impair.** Si l'on sépare les entiers selon que leur nombre de facteurs premiers est pair ou impair, la différence des deux zêtas vaut ζ(2s)/ζ(s), dont les pôles sont exactement les zéros de ζ. L'hypothèse revient à dire que les deux moitiés s'équilibrent à √x près, ou à peine plus : c'est la somme L(x) de Pólya (voir « Peut-on raisonner par récurrence ? »). Notre crible trouve L(10⁹) = −25 216, la valeur connue.

**Ce qu'on en retient.**

1. **Les non-premiers se définissent aussi par leurs diviseurs**, et se rangent en familles selon leur nombre de facteurs premiers. Chaque famille a sa fonction zêta, et ζ est leur somme.
2. **Les zéros de ζ sont les puits de la zêta des premiers et les pics de celle des non-premiers.** « Il ne reste de place que sur la droite ½ » est une autre façon, exacte, d'énoncer l'hypothèse de Riemann.
3. **Ce n'est pas un raccourci** : les non-premiers contiennent la même information que les premiers, en miroir. On trouve en ligne des « preuves » de l'hypothèse par la zêta des nombres premiers ; aucune n'a été acceptée.

Rien de tout cela ne démontre l'hypothèse de Riemann.

Programmes : [`calculs/familles_de_non_premiers.c`](calculs/familles_de_non_premiers.c) (le crible des familles jusqu'à 10⁹) et [`calculs/zeta_des_non_premiers.py`](calculs/zeta_des_non_premiers.py) (les fonctions zêta des premiers, des non-premiers et de chaque famille).

## Combien font 1 + 1 ? Le monde sans retenue

![En haut à gauche, les nombres de 2 à 63 avec leur écriture binaire, coloriés selon qu'ils sont premiers avec retenue, sans retenue, ou dans les deux mondes ; à droite, la part des nombres premiers multipliée par n : 1 sans retenue, 1,44 à la limite avec retenue ; en bas à gauche, l'écart du compte : nul sans retenue, une onde pure pour une courbe, irrégulier avec retenue ; à droite, le rapport entre les doubles premiers comptés et attendus, en dents de scie, qui tend vers 1 et suit le calcul des fuites](sans_retenue.png)

L'idée de départ : écrire les nombres premiers en binaire, avec des 0 et des 1. 2 s'écrit 10, 3 s'écrit 11, 7 s'écrit 111, 11 s'écrit 1011… Que devient l'hypothèse de Riemann, vue de là ?

**Deux façons de multiplier les mêmes écritures.** En binaire, une multiplication se pose comme à l'école : 11 × 11, c'est 11 plus 110. Avec la retenue, on trouve 1001 : 3 × 3 = 9. Sans la retenue (1 + 1 = 0, et rien ne passe à la colonne voisine), on trouve 101, c'est-à-dire 5. Notons ⊗ ce produit sans retenue : 3 ⊗ 3 = 5, 3 ⊗ 7 = 9, 7 ⊗ 7 = 21.

Ce monde sans retenue a ses propres nombres premiers, ceux qui ne sont le produit ⊗ de rien de plus petit : 10, 11, 111, 1011, 1101, 10011, 11001, 11111…, soit 2, 3, 7, 11, 13, 19, 25, 31… Les deux listes se ressemblent sans se confondre (figure, A) : 5 et 17 ne sont plus premiers (5 = 3 ⊗ 3), 25 et 55 le deviennent. Comme chez nous, tout nombre s'y décompose d'une seule façon en facteurs premiers. Ce monde est bien connu : ce sont les polynômes à coefficients 0 ou 1 (1101 se lit x³ + x² + 1). C'est la version la plus simple, modulo 2 et sans courbe, des mondes de la section « Dans ce monde-là, l'hypothèse est démontrée » ; le rapprochement avec les entiers a un siècle (Artin, 1924 ; Weil). Il sert tous les jours : la somme de contrôle de chaque fichier zip, le CRC-32, est le reste d'une division sans retenue, et les processeurs ont une instruction réservée à ce produit.

On a criblé les deux mondes ensemble, nombre par nombre, jusqu'à 2⁴⁰ = 1 099 511 627 776 : le crible d'Ératosthène ordinaire, et le même crible sans retenue, où l'on raye les multiples ⊗ de chaque premier.

| Jusqu'à 2⁴⁰ | Combien |
|---|---|
| Nombres premiers (avec retenue) | 41 203 088 796 |
| Premiers sans retenue | 28 978 383 317 |
| Premiers dans les deux mondes | 2 187 712 867 |

La première ligne est la valeur connue de π(2⁴⁰) : c'est un contrôle du crible.

**1. Sans retenue, le compte est exact.** Parmi les nombres de n + 1 chiffres binaires, le nombre de premiers sans retenue est donné par une formule de Gauss : (1/n) Σ μ(d) 2^(n/d), où d parcourt les diviseurs de n. Le crible la retrouve pour les 39 tailles, sans un seul nombre d'écart. Pour les nombres de 40 chiffres, elle donne (2³⁹ − 2¹³ − 2³ + 2)/39 = 14 096 302 710, soit un nombre sur 39,0000006. La loi est « une fois sur n », presque exactement (figure, B). Avec retenue, la loi de Gauss habituelle donne une fois sur n·ln 2 : à nombre de chiffres égal, la retenue fabrique, à la limite, 1/ln 2 = 1,4427 fois plus de nombres premiers. On mesure 1,4224 pour les nombres de 40 chiffres, et le rapport monte encore.

**2. Pas de retenue, pas de musique.** Chez nous, l'erreur du compte se mesure avec ψ, la somme des ln p sur les puissances de nombres premiers, et l'hypothèse de Riemann dit que cette erreur garde la taille d'un tirage au sort : √N, à un facteur logarithmique près. Sans retenue, la somme correspondante tombe juste : Σ d·I_d = 2ⁿ, où d parcourt les diviseurs de n et I_d compte les premiers sans retenue de d + 1 chiffres. On l'a vérifié pour les 39 tailles. Aucune erreur, donc aucune onde : la fonction zêta de ce monde vaut 1/(1 − 2·2⁻ˢ), et elle ne s'annule nulle part. L'hypothèse de Riemann y est vraie pour une raison toute simple : il n'y a pas de zéro.

Avec retenue, sur les mêmes tranches de nombres (à partir de 9 chiffres), ψ s'écarte de sa valeur idéale de −0,56 à +0,66 fois √(2ⁿ), et ces écarts sont, à 0,02 près, ceux que prédisent les 138 069 zéros de ζ calculés plus haut (figure, C). Dans ce face-à-face, toute la musique des nombres premiers vient de la retenue.

Entre les deux, il y a des mondes sans retenue qui ont une musique : on ajoute une deuxième lettre y, liée à x par une équation. Pour la courbe y² + xy = x³ + 1 (une courbe de Koblitz ; sur le corps à 2²³³ éléments, c'est la courbe K-233 des normes de cryptographie), la fonction zêta n'a qu'une paire de zéros, donc une seule note : le nombre de points sur le corps à 2ⁿ éléments vaut 2ⁿ + 1 − 2·√(2ⁿ)·cos(nθ), avec θ = 110,7°. On a compté ces points un par un jusqu'à n = 38 (274 878 320 312 points pour le dernier corps) : les 38 comptes tombent exactement sur la formule. Cette note est sur la droite ½, et c'est un théorème (Hasse, 1933 ; Weil, 1948, pour toutes les courbes). Sans retenue, on trouve donc le silence, ou un nombre fini de notes, toutes à leur place. Avec retenue, une infinité de notes, et la question reste ouverte.

**3. Les deux mondes s'ignorent presque.** Un même nombre peut être premier dans un monde, dans l'autre, ou dans les deux. Si les deux propriétés étaient indépendantes, il y aurait 2·A·I/2ⁿ « doubles premiers » de n + 1 chiffres, où A compte les premiers ordinaires et I les premiers sans retenue (le facteur 2 vient de ce qu'un premier est impair dans les deux mondes). On mesure le rapport R entre le compte réel et ce compte idéal (figure, D) :

| Nombres de | Doubles premiers comptés | R mesuré | R calculé (les fuites) |
|---|---|---|---|
| 21 chiffres | 7 546 | 1,026 ± 0,012 | 1,028 |
| 31 chiffres | 3 393 539 | 1,0041 ± 0,0005 | 1,0038 |
| 36 chiffres | 80 647 520 | 1,01229 ± 0,00011 | 1,01238 |
| 39 chiffres | 543 591 454 | 1,00414 ± 0,00004 | 1,00420 |
| 40 chiffres | 1 033 737 514 | 1,00532 ± 0,00003 | 1,00534 |

Au total, jusqu'à 2⁴⁰, il y a 0,6 % de doubles premiers de plus que le compte idéal, et R tend vers 1 : la retenue brouille presque parfaitement. « Presque », parce qu'il reste des fuites, et l'on sait d'où elles viennent : de la preuve par neuf. Pour savoir si un nombre est multiple de 3, on découpe son écriture binaire en tranches de deux chiffres et on les additionne (car 4 = 3 + 1, comme 10 = 9 + 1). Pour savoir s'il est multiple de 11 sans retenue, on additionne les mêmes tranches, sans retenue (il l'est quand on tombe sur 00 ou sur 11). Les deux tests regardent la même chose : ils ne peuvent pas s'ignorer tout à fait. Parmi les dix premiers multiples de 3 (11, 110, 1001, 1100, 1111, 10010, 10101, 11000, 11011, 11110), neuf ont un nombre pair de 1, et sont donc multiples de 11 sans retenue (Newman, 1969). Les nombres premiers, qui ne sont pas multiples de 3, penchent de l'autre côté : parmi ceux de 40 chiffres, 50,212 % ont un nombre impair de 1. De même, 7 et 111 se voient à travers les tranches de trois chiffres, 31 et 11111 à travers les tranches de cinq, et ainsi pour tous les diviseurs de 2^d − 1 et de 2^d + 1, qui s'écrivent 11…1 et 10…01.

Ces fuites se calculent exactement, par une matrice de transfert qui suit les deux restes chiffre après chiffre (dernière colonne du tableau). C'est un modèle, pas un théorème : il suppose que, les petits facteurs mis à part, les deux primalités sont indépendantes. Sur les 26 tailles de 15 à 40 chiffres, l'écart entre la mesure et le calcul vaut en moyenne +0,24 fois le bruit de mesure, avec un écart-type de 0,94 : à la précision atteinte (3·10⁻⁵ pour la dernière taille), il ne reste rien à expliquer. Les fuites s'éteignent : d'après le calcul, R − 1 n'est plus que d'environ 10⁻³ pour les nombres de 51 chiffres, et 2·10⁻⁴ pour ceux de 61.

À notre connaissance, personne ne sait démontrer qu'il existe une infinité de doubles premiers (la suite est répertoriée : OEIS A091206). Un seul maillon est un théorème : à la limite, les nombres premiers ont autant de chances d'avoir un nombre pair de 1 qu'un nombre impair (Mauduit et Rivat, 2010, en réponse à une question de Gelfond). Au passage, le crible compte les jumeaux sans retenue, P et P ⊕ 110, comme 1011 et 1101 : 602 055 746 paires de 40 chiffres, pour 602 077 213 prédites par la formule de Hardy et Littlewood transposée (constante 3,3315). La conjecture des jumeaux est démontrée dans des mondes sans retenue à grand alphabet (Sawin et Shusterman, 2022 ; il leur faut une base impaire), pas dans celui des 0 et des 1.

**Pourquoi on sait démontrer sans retenue.** Sans retenue, le carré d'une somme est la somme des carrés : (a ⊕ b) ⊗ (a ⊕ b) = a ⊗ a ⊕ b ⊗ b, puisque le double produit vaut zéro. Élever au carré revient à écarter les chiffres : 111 devient 10101. Cette opération toute simple, le « Frobenius », est l'instrument dont les zéros sont les fréquences ; avec la positivité sur la surface « courbe × courbe », c'est lui qui place les notes sur la droite (voir « Recopier Weil »). Avec retenue, 7 × 7 = 49 s'écrit 110001 : le carré mélange tout, et il n'y a plus de Frobenius. Trouver ce qui le remplace, c'est le problème.

**Où en est la recherche.** L'écart entre les deux mondes tient en une ligne. Connes et Consani (2023) montrent qu'on peut voir les entiers comme des polynômes en une lettre X, à coefficients 0 ou 1, avec la règle de retenue 1 + 1 = X + X² (en posant X = −2, tout entier, positif ou négatif, s'écrit ainsi d'une seule façon) ; leur formule de Riemann–Roch pour les entiers compte alors en logarithmes de base 2. Le monde sans retenue, c'est la règle 1 + 1 = 0. Autre pont, celui de Scholze (espaces perfectoïdes, 2012 ; médaille Fields 2018), dans la lignée de Fontaine et Wintenberger (1979) : si l'on ajoute aux nombres √2, puis sa racine carrée, et ainsi de suite, la retenue de 1 + 1 retombe 2, 4, 8… colonnes plus loin, et à la limite elle ne retombe plus. Près du nombre premier 2, notre monde ressemble alors trait pour trait à un monde sans retenue : ils ont les mêmes extensions. Mais ce pont ne vaut qu'autour d'un nombre premier à la fois : il ne transporte pas la fonction zêta, donc pas l'hypothèse.

**Ce qu'on en retient.**

1. **Écrire les nombres premiers en binaire mène au monde sans retenue**, où tout se compte exactement, où la zêta n'a aucun zéro, et où, dès qu'on ajoute une courbe, les notes sont sur la droite par théorème.
2. **Dans ce face-à-face, la musique est le bruit de la retenue.** L'hypothèse de Riemann dit que ce bruit a la taille d'un tirage au sort, ni plus ni moins.
3. **Les deux mondes sont presque indépendants.** Leurs seules corrélations mesurées passent par la preuve par neuf, à travers les nombres 11, 111, 11111… ; on les calcule exactement, et elles s'éteignent.
4. **La difficulté est localisée** : la retenue détruit le Frobenius. La règle qui sépare les deux mondes s'écrit 1 + 1 = 0 d'un côté, 1 + 1 = X + X² de l'autre.

Rien de tout cela ne démontre l'hypothèse de Riemann.

Programmes : [`calculs/sans_retenue.c`](calculs/sans_retenue.c) (les deux cribles, jusqu'à 2⁴⁰ ; sortie dans [`calculs/sans_retenue_2e40.txt`](calculs/sans_retenue_2e40.txt)), [`calculs/sans_retenue_naif.c`](calculs/sans_retenue_naif.c) (le contrôle, par une méthode lente et indépendante), [`calculs/monde_a_une_note.c`](calculs/monde_a_une_note.c) (les points de la courbe ; sortie dans [`calculs/monde_a_une_note.txt`](calculs/monde_a_une_note.txt)) et [`calculs/sans_retenue.py`](calculs/sans_retenue.py) (l'analyse et le calcul des fuites).

## Et si elle était fausse ? Commencer par la fin

![En haut à gauche, la fonction Z de Davenport–Heilbronn entre les hauteurs 82,5 et 88,5 : elle remonte vers zéro et fait demi-tour sans le toucher ; à droite, celle de ζ près de 7005 : le creux touche zéro deux fois, avec une bosse de 0,004 entre les deux ; en bas à gauche, les zéros de ζ suivis de l'instant 0,2 à l'instant 0, puis la collision de la paire de Lehmer à l'instant −0,0007 ; à droite, la marge de chaque paire serrée en fonction de la hauteur, dont le record descend en suivant la loi attendue](par_la_fin.png)

La question : comment prouver qu'elle est fausse ? Et peut-on inverser le sens, commencer par la fin ? Il n'y a pas de fin, dira-t-on. Pourtant si : on en trouve trois.

**Une seule pièce mauvaise suffit.** Si l'hypothèse est fausse, un calcul fini peut le démontrer : il suffit d'exhiber un zéro hors de la droite. Si elle est vraie, aucun calcul fini ne le démontrera jamais. C'est toute l'asymétrie du problème : fausse, elle a une fin, un endroit précis où ça casse ; vraie, elle n'en a pas. Turing la croyait fausse, et c'est dans l'espoir de trouver cet endroit qu'il a calculé des zéros sur l'un des premiers ordinateurs, en 1950.

Le contrôle se fait sur la droite elle-même. La fonction Z(t) de Hardy est réelle, et ses changements de signe sont les zéros de ζ sur la droite. Deux tests :

- **le creux.** Si l'hypothèse est vraie, chaque creux de |Z| descend jusqu'à zéro. Un creux qui s'arrêterait avant signifierait que deux zéros ont quitté la droite ;
- **l'appel.** On sait combien de zéros il doit y avoir jusqu'à chaque hauteur. S'il en manque deux sur la droite, ils sont ailleurs.

**À quoi ressemble une pièce mauvaise.** La fonction de Davenport et Heilbronn a la symétrie de ζ, mais pas son produit d'Euler (voir « Pourquoi on ne peut pas aller plus loin »). Entre les hauteurs 82,5 et 88,5, l'appel en attend 4 zéros ; il n'y en a que 2 sur la droite. Entre les deux, Z remonte vers zéro, s'arrête à 0,36 et fait demi-tour (figure, A). Les deux absents sont hors de la droite : 0,808517 + 85,699348 i, et son symétrique 0,191483 + 85,699348 i. Voilà exactement ce qu'il faudrait trouver pour ζ.

**La pièce bonne, creux par creux.** On a passé ζ au même contrôle jusqu'à la hauteur 10⁸ :

| Jusqu'à la hauteur 10⁸ | |
|---|---|
| Zéros trouvés sur la droite | 248 008 025 |
| Zéros attendus par la formule (l'appel) | 248 008 024 |
| Creux douteux, examinés de plus près | 178 624 |
| Creux douteux qui cachaient deux zéros | 178 624 |
| Creux qui ne descendent pas jusqu'à zéro | 0 |

Les zéros bien séparés se voient tout de suite : Z change de signe. Restent les creux douteux, où Z s'approche de zéro sans changer de signe sur la grille de calcul : on les examine de plus en plus finement, et tous cachaient deux zéros très proches. L'écart S(t) entre le compte et la formule reste entre −2,16 et +2,17, avec une moyenne nulle. L'appel a d'ailleurs servi : une première version du programme avait manqué trois paires de zéros avant la hauteur 1,3·10⁷, et c'est lui qui l'a signalé. Regardées de plus près, elles étaient sur la droite. Un manque à l'appel n'est donc pas encore un contre-exemple : c'est un endroit où regarder.

Certains creux passent de justesse. Vers la hauteur 7005 (la « paire de Lehmer »), le creux touche zéro deux fois, à 0,0377 d'écart, et entre les deux Z ne remonte qu'à 0,0040, alors que |Z| atteint 4,3 tout près (figure, B). La paire la plus serrée qu'on ait trouvée, à la hauteur 18 882 503, n'est écartée que de 0,00052 : entre ses deux zéros, Z ne remonte qu'à 0,0000025. Ce contrôle refait en petit un travail connu : tous les zéros sont sur la droite jusqu'à la hauteur 3·10¹² (Platt et Trudgian, 2021).

**Première fin : le film à l'envers.** On sait déformer ζ comme un film, avec un temps t (de Bruijn, 1950 ; Newman, 1976). L'instant 0 est la vraie fonction ζ. En avançant, les zéros se repoussent et s'écartent ; en reculant, ils se rapprochent, et deux zéros qui se percutent quittent la droite. Or il existe un instant où tout est démontré : à t = 0,2, tous les zéros sont sur la droite (Polymath 15, 2019 ; Platt et Trudgian, 2021). C'est la fin du film, et on peut le repasser à l'envers, de 0,2 vers 0. **L'hypothèse de Riemann dit qu'aucune collision n'a lieu avant d'arriver à l'instant 0. Elle est fausse si une seule paire se percute trop tôt.**

Chaque zéro se déplace à la vitesse 2 Σ 1/(x_k − x_j), où x = 2γ et où la somme porte sur tous les autres zéros. Deux zéros voisins, écartés de Δγ à l'instant 0, se percutent donc vers l'instant −Δγ²/2. On a simulé le film pour 602 zéros autour de la paire de Lehmer (figure, C) : la collision a lieu à t = −7,112·10⁻⁴, et la formule donne −7,106·10⁻⁴. C'est après ζ quand on remonte le temps : trop tard pour faire tomber l'hypothèse. La marge de cette paire est de 7 dix-millièmes.

Voici les marges record, parmi les 30 836 paires serrées relevées jusqu'à 10⁸ (figure, D) :

| Hauteur | Zéros n° | Écart Δγ | Marge Δγ²/2 |
|---|---|---|---|
| 7 005 | 6 709 et 6 710 | 0,0377 | 7,11·10⁻⁴ |
| 663 318 | 1 115 578 et 1 115 579 | 0,002959 | 4,38·10⁻⁶ |
| 4 316 832 | 8 546 950 et 8 546 951 | 0,002323 | 2,70·10⁻⁶ |
| 11 412 127 | 24 360 732 et 24 360 733 | 0,000881 | 3,88·10⁻⁷ |
| 18 882 503 | 41 820 581 et 41 820 582 | 0,000520 | 1,35·10⁻⁷ |

Pour la paire de la hauteur 663 318, notre marge vaut 4,377·10⁻⁶ ; la borne démontrée par Csordas, Smith et Varga en 1994, Λ > −4,379·10⁻⁶, vient visiblement de la même paire. (Λ est l'instant de la première collision quand on remonte le film : l'hypothèse dit Λ ≤ 0.) Les bornes publiées vont plus loin, avec des zéros bien plus hauts : −5,9·10⁻⁹ (1993), puis −1,15·10⁻¹¹ (2011). Et le record suit la loi attendue, celle des petits écarts entre zéros : il descend comme la puissance −2/3 du nombre de zéros.

Aucune marge n'est négative. Mais elles fondent, et c'est un théorème : ou bien l'hypothèse est fausse, ou bien il existe des paires de marge aussi petite qu'on veut (Rodgers et Tao, 2018). Vue depuis la fin, l'hypothèse dit qu'une infinité de collisions, de plus en plus proches de l'instant 0, restent toutes du bon côté. Aucune approximation ne peut garantir cela : il n'y a pas de jeu. C'est la même leçon que la marge de Weil et celle de Nicolas, lue cette fois sur les zéros eux-mêmes. Nos marges sont des estimations (la formule Δγ²/2 néglige les voisins, à moins d'un millième près ici) ; les bornes publiées, elles, sont démontrées.

**Deuxième fin : la fin des nombres.** Un zéro hors de la droite, de partie réelle β à la hauteur γ, ajouterait au compte des nombres premiers une onde d'amplitude 2x^β/γ. Elle grandit plus vite que √x, la taille de toutes les autres, et finit donc par les couvrir : à la fin, la fausse note s'entend seule. Mais où ? Pour un zéro juste au-dessus de la zone vérifiée (γ = 3·10¹²) :

| Partie réelle β du zéro | 7/8 | 3/4 | 0,6 | 0,51 |
|---|---|---|---|---|
| La fausse note couvre les autres à partir de x ≈ | 10³² | 10⁴⁹ | 10¹²² | 10¹²¹⁸ |

Plus la fausse note est près de la droite, plus sa fin recule. Les comptes exacts de nombres premiers s'arrêtent vers 10²⁹ : bien trop tôt pour l'entendre.

**Troisième fin : le raisonnement à l'envers.** On peut aussi partir de la conclusion : supposer un zéro hors de la droite, et chercher la contradiction. C'est ainsi qu'on a démontré le théorème des nombres premiers (Hadamard, de la Vallée Poussin, 1896) : un zéro sur le bord, en 1 + iγ, obligerait ζ à être infinie en 1 + 2iγ, ce qu'elle n'est pas. L'argument s'appuie sur le seul point où ζ est infinie, s = 1, et il s'affaiblit dès qu'on s'en éloigne. En cent trente ans, le mur est passé de 1 à 7/8, si l'annonce de 2026 est confirmée. Il reste à le pousser jusqu'à ½.

**Où chercher une pièce mauvaise.** Là où la contrainte est la plus forte : aux hauteurs où les ondes des petits nombres premiers s'alignent, comme pour la conjecture de Pólya. Bober et Hiary (2018) y sont allés directement, sans monter l'escalier : ils ont aligné une centaine de nombres premiers et calculé ζ jusqu'à la hauteur 8·10³⁴, dans plus de 200 fenêtres. Ils y ont trouvé des valeurs record, |Z| ≈ 16 245, et plus de 50 000 zéros, tous sur la droite.

**Ce qu'on en retient.**

1. **Fausse, l'hypothèse a une fin ; vraie, elle n'en a pas.** Un seul creux qui ne descend pas jusqu'à zéro, et c'est fini. On sait à quoi il ressemblerait : on l'a sous les yeux pour Davenport–Heilbronn.
2. **Pour ζ, 248 008 025 zéros jusqu'à la hauteur 10⁸, et aucune pièce mauvaise** : les 178 624 creux douteux cachaient tous deux zéros, et l'appel tombe juste.
3. **Le film à l'envers part d'un théorème.** À l'instant 0,2 tout est sur la droite ; en remontant, chaque paire a son instant de collision. Tous ceux qu'on a mesurés tombent après ζ, le plus proche à 1,4·10⁻⁷ près, et l'on sait qu'il n'y a aucune marge de sécurité.
4. **Une fausse note ne s'entendrait dans les nombres premiers qu'au-delà de 10³²**, et bien plus loin si elle est près de la droite.

Rien de tout cela ne démontre que l'hypothèse de Riemann est vraie, ni qu'elle est fausse.

Programmes : [`calculs/zeros_au_plus_juste.c`](calculs/zeros_au_plus_juste.c) (tous les zéros jusqu'à la hauteur 10⁸, creux par creux ; sortie dans [`calculs/zeros_au_plus_juste.txt`](calculs/zeros_au_plus_juste.txt)) et [`calculs/par_la_fin.py`](calculs/par_la_fin.py) (la pièce mauvaise, le film, les marges).

## Cherche-t-on du bon côté ? La liste, et l'autre côté de la droite

![En haut, la carte des zéros de ζ et de sa dérivée jusqu'à la hauteur 205 : 82 zéros sur la droite, et les 61 zéros de la dérivée tous à droite ; en dessous, la même carte pour la fonction de Davenport–Heilbronn : huit zéros hors de la droite, et quatre zéros de la dérivée passés à gauche, un à la hauteur de chaque paire fautive ; en bas à gauche, la position de la sentinelle en fonction du carré de l'écart de la paire : une seule courbe, à droite pour les paires restées sur la droite, à gauche pour celles qui l'ont quittée ; en bas à droite, les cinq paires record de ζ, dont la sentinelle la plus proche est à 2,5·10⁻⁷ de la droite](de_l_autre_cote.png)

La question : et si l'on ne cherchait pas du bon côté ? À quoi ressemblerait une hypothèse fausse, vue de partout ? La section précédente regardait sur la droite. Mais l'hypothèse se lit de bien d'autres côtés : on lui connaît des dizaines de formes équivalentes (Broughan en a rempli deux volumes). Voici les principales, avec chaque fois les questions du contrôleur : à quoi ressemble la pièce mauvaise ? Une seule suffit-elle ? Et à partir d'où la verrait-on ?

**Le portrait de la pièce mauvaise.** Si un zéro fautif existe, on sait déjà ceci de lui :

- **il ne vient pas seul.** Les zéros hors de la droite vont par deux, à la même hauteur, de part et d'autre de la droite (et autant sous l'axe réel). À cet endroit, il manque donc deux zéros sur la droite ;
- **il est haut** : au-dessus de la hauteur 3·10¹², donc après les 12 000 premiers milliards de zéros (Platt et Trudgian, 2021) ;
- **il n'est pas au bord** : sa partie réelle est comprise entre 1/8 et 7/8, si l'annonce de 2026 est confirmée ;
- **il est rare** : plus des deux tiers des zéros sont sur la droite (2026), et les zéros hors de la droite, s'il y en a, sont plus rares qu'on ne savait le montrer (Guth et Maynard, 2024).

Pour comparer les côtés, on prend partout la même pièce mauvaise : **un zéro de partie réelle ¾, à la hauteur 3·10¹²**, juste au-dessus de la zone vérifiée.

**La liste.**

| Côté | Ce que dit l'hypothèse | La pièce mauvaise | Une seule suffit ? | Le zéro de référence se verrait… | Où on en est |
|---|---|---|---|---|---|
| **Sur la droite** (Riemann ; Turing) | Chaque creux de \|Z\| touche zéro ; l'appel tombe juste | Un creux qui s'arrête avant zéro ; deux absents à l'appel | Oui | à son rang, vers le 12 000 milliardième zéro | Aucun jusqu'à la hauteur 3·10¹² ; ici, jusqu'à 10⁸ |
| **De l'autre côté de la droite** (Speiser, 1934) | La dérivée ζ′ n'a aucun zéro à gauche de la droite | Un zéro de ζ′ à gauche | Oui | à la même hauteur | Ici : aucun jusqu'à la hauteur 10 000 |
| **Le film** (de Bruijn, Newman) | En remontant le film, aucune collision avant l'instant 0 | Une paire qui se percute trop tôt, à un instant positif | Oui | à la même hauteur ; collision vers l'instant 0,03 | L'instant Λ de la première collision est entre 0 et 0,2 |
| **Les nombres premiers** (von Koch, 1901 ; Schoenfeld, 1976) | \|π(x) − li(x)\| < √x·ln x/8π dès x = 2 657 | Un seul x où l'écart dépasse la borne | Oui | vers x ≈ 10⁶⁰ | π(x) est connu jusque vers 10²⁹ ; ici, à x = 2⁴⁰, l'écart vaut 41 645, soit 3,6 % de la borne |
| **Les trous entre nombres premiers** (Cramér, 1920 ; Carneiro, Milinovich et Soundararajan, 2019) | Toujours un nombre premier entre x et x + (22/25)·√x·ln x | Un trou plus long | Oui | pas forcément : un zéro fautif ne creuse pas un trou à coup sûr | Avant 4·10¹⁸, le plus long trou mesure 1 476 : trente millions de fois moins que la borne |
| **Les diviseurs** (Robin, 1984 ; Nicolas ; Lagarias) | σ(n) < e^γ·n·ln ln n pour n > 5 040 | Un seul n qui a trop de diviseurs | Oui | pour un nombre d'environ 10⁹⁸ chiffres | Vérifié jusqu'aux nombres de 10¹³ chiffres (Morrill et Platt) |
| **Les sommes de signes** (Littlewood, 1912) | M(x) et L(x) grandissent moins vite que x^(½ + ε), pour tout ε | Une croissance plus rapide | **Non** : aucun x ne suffit, il faut l'infini | jamais, sur un calcul fini | \|M(x)\| < √x (Mertens) est faux, et personne n'a vu le contre-exemple |
| **Les coefficients de Li** (Keiper, 1992 ; Li, 1997) | Une suite de nombres λ₁, λ₂, λ₃… tous positifs | Un seul λₙ négatif | Oui | vers n ≈ 2·10²⁷ | Calculés jusqu'à n = 100 000 (Johansson, 2013) |
| **Une intégrale** (Balazard, Saias et Yor, 1999) | ∫ ln\|ζ(½ + it)\| dt/(¼ + t²) = 0 | Une valeur positive | Oui, mais il faut l'intégrale entière | à la 25ᵉ décimale : elle vaudrait 3,5·10⁻²⁵ | Ici : +0,00002 pour \|t\| < 100, 0,00000 pour \|t\| < 1 000 |
| **La positivité** (Weil, 1952 ; Pólya, 1927) | Une énergie positive pour chaque onde ; des polynômes, ceux de Jensen, aux racines toutes réelles | Une seule onde d'énergie négative ; un seul polynôme avec une racine non réelle | Oui | non estimé ici | Jensen : démontré jusqu'au degré 8 (2019) ; Weil : suivi ici jusqu'à x = 64 |
| **La machine** (Yedidia et Aaronson, 2016) | Une machine de Turing à 5 372 états ne s'arrête jamais | Elle s'arrête | Oui | au bout d'un temps hors de portée | — |

**Trois sortes de côtés.** Presque partout, une seule pièce mauvaise suffit : l'hypothèse est une infinité de contrôles, dont chacun est fini. C'est ce qui la rend réfutable par un calcul. Les sommes de signes font exception : là, aucun x ne condamne l'hypothèse, il faut toute la courbe, jusqu'à l'infini. (La version « un seul x suffit », celle de Mertens, demande plus que l'hypothèse, et elle est fausse.) L'intégrale, enfin, tient en un seul nombre, mais ce nombre demande toute la droite.

Deux de ces contrôles ont été refaits ici avec nos propres zéros. L'intégrale, limitée aux hauteurs inférieures à 1 000, vaut zéro à cinq décimales près. Les coefficients de Li retrouvent λ₁ = 0,023096 et sont tous positifs jusqu'à n = 2 000 ; mais c'est automatique : calculés à partir de zéros placés sur la droite, ce sont des sommes de termes positifs. Le vrai test les calcule sans passer par les zéros (Johansson).

**Tous les côtés voient la même pièce, mais pas d'aussi loin.** Pour le zéro de référence :

| Côté | La pièce mauvaise apparaît… |
|---|---|
| Les zéros, sur la droite ou de l'autre côté | au 12 000 milliardième zéro : à peine plus haut que la zone déjà vérifiée |
| Les coefficients de Li | vers n ≈ 2·10²⁷ |
| Les nombres premiers | son onde dépasse √x vers x ≈ 5·10⁴⁸, et la borne de Schoenfeld vers x ≈ 10⁶⁰ |
| Les diviseurs | pour un nombre d'environ 10⁹⁸ chiffres : plus de chiffres qu'il n'y a d'atomes dans l'univers observable |
| L'intégrale | à la 25ᵉ décimale |

Ce classement n'est pas un hasard. Des autres côtés, on ne voit pas les zéros un par un, mais leur somme, où un zéro de hauteur γ pèse 1/γ (les nombres premiers) ou 1/γ² (les diviseurs, les coefficients de Li, l'intégrale). Plus la pièce mauvaise est haute, moins elle pèse. Sur la droite, au contraire, chaque zéro est contrôlé pour lui-même. **Pour chercher une pièce mauvaise, on cherche donc du bon côté.** Ces seuils sont nos estimations, pour ce zéro-là ; un zéro plus haut, ou plus proche de la droite, se verrait encore plus tard partout ailleurs. Pour une démonstration, c'est une autre affaire : là, personne ne sait quel est le bon côté.

**L'autre côté de la droite, pour de bon.** Il existe un côté où l'on regarde vraiment ailleurs : à gauche de la droite. Speiser a montré en 1934 que l'hypothèse équivaut à ceci : la dérivée ζ′ n'a aucun zéro à gauche de la droite, en dehors de l'axe réel. On a donc cherché les zéros des dérivées, pour la pièce bonne et pour la pièce mauvaise (figure, A et B).

| Jusqu'à la hauteur 205 | ζ | Davenport–Heilbronn |
|---|---|---|
| Zéros sur la droite | 82 | 125 |
| Zéros hors de la droite | 0 | 8 (quatre paires) |
| Zéros de la dérivée | 61 | 111 |
| dont à gauche de la droite | 0 | 4 |

Pour ζ, les 61 zéros de la dérivée sont tous à droite ; le plus proche de la droite a pour partie réelle 0,616. Plus haut, on compte sans localiser : on fait le tour d'un rectangle et l'on compte les tours de la phase (le principe de l'argument). Résultat : aucun zéro de ζ′ à gauche de la droite jusqu'à la hauteur 10 000, où ζ a déjà 10 143 zéros.

Pour la pièce mauvaise, quatre zéros de la dérivée sont passés à gauche, un à la hauteur de chaque paire fautive :

| Paire fautive (le zéro de droite) | Zéro de la dérivée, à gauche |
|---|---|
| 0,8085 + 85,699 i | 0,4054 + 85,705 i |
| 0,6508 + 114,163 i | 0,4748 + 114,161 i |
| 0,5744 + 166,479 i | 0,4933 + 166,480 i |
| 0,7243 + 176,702 i | 0,4403 + 176,708 i |

Plus haut, c'est pareil. Jusqu'à la hauteur 2 000, la fonction de Davenport–Heilbronn a 1 861 zéros sur la droite et 84 paires hors de la droite, soit 8 % de zéros fautifs ; l'appel tombe juste (2 029 zéros attendus, 1 861 + 2 × 84 trouvés). Et sa dérivée a exactement 84 zéros à gauche de la droite : autant que de paires fautives.

**Chaque paire a sa sentinelle.** Entre deux zéros voisins et serrés, la dérivée a un zéro tout près, juste à droite de la droite. Appelons-le la sentinelle de la paire. Plus la paire est serrée, plus la sentinelle est près de la droite : pour deux zéros écartés de δ à la hauteur t,

> distance de la sentinelle à la droite ≈ L·δ²/16, avec L = ln(t/2π).

Si les deux zéros se rejoignent, la sentinelle arrive sur la droite. S'ils la quittent, l'un à gauche et l'autre à droite, à la distance a, elle passe à gauche, à la distance L·a²/4 : c'est la même formule, où le carré de l'écart a changé de signe. On l'a vérifié directement sur les 3 513 paires serrées (écart inférieur à 0,6 fois l'écart moyen) que comptent les 22 491 premiers zéros de ζ, et sur 265 paires de la pièce mauvaise (181 serrées sur la droite, 84 hors de la droite). Toutes se rangent le long d'une même courbe, qui passe par zéro au moment exact où une paire quitte la droite (figure, C) ; elles s'en écartent un peu quand la paire est moins serrée, parce que les zéros voisins comptent alors aussi. La loi est connue (Dueñez, Farmer et leurs coauteurs, 2010).

Pour les paires record de la section précédente, on a calculé la sentinelle directement, en additionnant jusqu'à neuf millions de termes en quadruple précision (figure, D) :

| Hauteur | Écart δ | Sentinelle : distance à la droite | Loi L·δ²/16 | Marge du film δ²/2 |
|---|---|---|---|---|
| 7 005 | 0,037698 | 6,2354·10⁻⁴ | 6,2323·10⁻⁴ | 7,11·10⁻⁴ |
| 663 318 | 0,0029587 | 6,3285·10⁻⁶ | 6,3284·10⁻⁶ | 4,38·10⁻⁶ |
| 4 316 832 | 0,0023234 | 4,5346·10⁻⁶ | 4,5345·10⁻⁶ | 2,70·10⁻⁶ |
| 11 412 127 | 0,00088092 | 6,9902·10⁻⁷ | 6,9902·10⁻⁷ | 3,88·10⁻⁷ |
| 18 882 503 | 0,00052028 | 2,5235·10⁻⁷ | 2,5235·10⁻⁷ | 1,35·10⁻⁷ |

La sentinelle de notre paire la plus serrée est à 2,5 dix-millionièmes de la droite : du bon côté. Au passage, la méthode de Newton, lancée dans le plan complexe, ramène les dix zéros de ces paires sur la droite à mieux que 10⁻²³ près. La marge du film et la distance de la sentinelle sont deux jauges du même jeu : l'une et l'autre valent le carré de l'écart, à un facteur près. (La quadruple précision corrige aussi le troisième chiffre de l'écart de la paire record : 0,000520, et non 0,000521 comme le donnait le premier relevé, en double précision.)

**Ce côté voit-il plus loin ? Non.** Levinson et Montgomery ont démontré en 1974 qu'à gauche de la droite, ζ′ a autant de zéros que ζ, à un petit nombre près (de l'ordre de ln T jusqu'à la hauteur T). L'autre côté voit donc les mêmes pièces mauvaises, à la même hauteur : ce n'est pas un raccourci. Ce qu'il apporte, c'est une jauge : avant qu'une paire ne quitte la droite, on verrait sa sentinelle s'en approcher.

**Ce qu'on en retient.**

1. **On connaît le portrait de la pièce mauvaise**, et l'on sait à quoi elle ressemblerait de chaque côté. Presque partout, une seule suffit.
2. **Pour la chercher, la droite est le bon côté.** Le zéro de référence s'y verrait à son rang, vers le 12 000 milliardième zéro ; ailleurs, bien plus tard : n ≈ 2·10²⁷ pour les coefficients de Li, x ≈ 10⁶⁰ pour les nombres premiers, un nombre de 10⁹⁸ chiffres pour les diviseurs.
3. **De l'autre côté de la droite, la pièce bonne et la pièce mauvaise se distinguent d'un coup d'œil** : aucun zéro de ζ′ à gauche jusqu'à la hauteur 10 000 ; 84 pour Davenport–Heilbronn jusqu'à 2 000, un par paire fautive.
4. **Chaque paire serrée a sa sentinelle**, à la distance L·δ²/16 de la droite : 2,5·10⁻⁷ pour la plus serrée de nos 248 millions de zéros. Elle passerait à gauche à l'instant où la paire quitterait la droite.
5. **Mais ce côté ne voit rien de plus que les zéros eux-mêmes** (Levinson et Montgomery).

Rien de tout cela ne démontre que l'hypothèse de Riemann est vraie, ni qu'elle est fausse.

Programmes : [`calculs/de_l_autre_cote.py`](calculs/de_l_autre_cote.py) (les zéros des dérivées jusqu'à la hauteur 205, les coefficients de Li, l'intégrale, les seuils), [`calculs/sentinelles.py`](calculs/sentinelles.py) (les sentinelles de ζ et de Davenport–Heilbronn, les comptes à gauche de la droite) et [`calculs/sentinelle.c`](calculs/sentinelle.c) (les paires record en quadruple précision ; sortie dans [`calculs/sentinelle.txt`](calculs/sentinelle.txt)).

## Gödel : chaque phrase est un nombre. Et la démonstration, en une page ?

![En haut à gauche, la phrase « 1 + 1 = 2 » écrite signe par signe, chaque signe remplacé par un chiffre, puis sa démonstration de quatre lignes devenue un nombre de 49 chiffres ; à droite, l'écart entre le logarithme du plus petit multiple commun des entiers de 1 à n et n, divisé par √n, qui reste entre −1 et 1 jusqu'à cent milliards ; en bas à gauche, l'exposant des nombres premiers 3, 7, 11 et 19 dans les dérivées du sinus lemniscatique, qui grandit en ligne droite, et celui de 5, 13, 17 et 29, toujours nul ; à droite, la part de la taille qui vient des nombres premiers 4k + 3 et de 2 : un peu plus de la moitié pour un seul entier, près de 95 % pour le déterminant](godel.png)

La question : « utilise la théorie des ensembles, et ce qu'a fait ce mathématicien qui a transformé chaque terme en une suite de nombres, pour démontrer Riemann avec des mots ; je suis sûr qu'une page suffit ». Ce mathématicien est Kurt Gödel (1931). Et la question tombe au bon moment : le 20 novembre 2026, une démonstration de l'hypothèse de Riemann a été publiée sous la forme même que Gödel avait imaginée, un nombre que des machines vérifient. Elle ne tient pas en une page. Voici ce que le codage de Gödel permet, ce qu'il ne permet pas, et ce qu'une page peut contenir.

**Ce qu'a fait Gödel.** On donne un numéro à chaque signe. Une phrase devient un nombre ; une démonstration, qui n'est qu'une suite de phrases, aussi. « Ce nombre est une démonstration correcte » devient alors une propriété d'arithmétique, qu'un calcul vérifie sans rien comprendre. On l'a refait sur un système minuscule : sept signes, deux axiomes, deux règles, juste de quoi additionner (figure, A).

| Signe | `0` | `S` | `+` | `=` | `(` | `)` | `;` |
|---|---|---|---|---|---|---|---|
| Code | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

S se lit « le suivant de » : S0 est 1, SS0 est 2. La phrase « 1 + 1 = 2 » s'écrit `(S0+S0)=SS0` : c'est le nombre 52 132 164 221. Sa démonstration tient en quatre lignes et 49 signes :

> `(S0+0)=S0` ; `(S0+S0)=S(S0+0)` ; `S(S0+0)=SS0` ; `(S0+S0)=SS0`

C'est le nombre 5 213 164 217 521 321 642 521 316 725 213 164 221 752 132 164 221. Notre vérificateur ne reçoit que ce nombre, en extrait les chiffres par divisions, et répond oui. Changez un seul signe, de toutes les façons possibles : sur les 294 textes voisins, aucun n'est encore une démonstration. Gödel, lui, rangeait les codes dans les exposants des nombres premiers, 2⁵·3²·5¹·7³… : la décomposition en facteurs premiers lui servait d'alphabet.

**L'hypothèse de Riemann est une phrase, donc un nombre.** Parmi ses formes équivalentes, il y en a une qui ne parle que d'entiers et de divisibilité :

> Pour tout n ≥ 3 : | ln ppcm(1, 2, …, n) − n | < √n · (ln n)²

En mots : le plus petit nombre divisible par tous les entiers de 1 à n vaut eⁿ, à √n·(ln n)² près dans l'exposant. Codée signe par signe à la manière de Gödel, cette phrase est un nombre de 371 chiffres, qui commence par 764 649 022 530 et finit par 910 225 750. (Ici « ln », « ppcm » et « √ » comptent pour un signe ; dépliée jusqu'aux signes élémentaires, la phrase serait bien plus longue.)

On a testé cette phrase sur chaque entier jusqu'à cent milliards, en criblant 4 118 054 813 nombres premiers (figure, B). Elle n'est jamais en défaut. Elle est le plus tendue au tout début, en n = 3, où l'écart atteint 58 % de la borne. La version précise de Schoenfeld (la même borne divisée par 8π, à partir de 74) est le plus tendue en n = 96, juste avant le nombre premier 97 : 80 % de la borne ; au-delà de dix millions, jamais plus de 6 %. Et l'écart lui-même ne dépasse jamais 0,79·√n : ce qu'on voit onduler sur la figure, ce sont les ondes des zéros.

**Ce que le codage donne.** Trois choses.

1. **Vérifier devient un calcul.** C'est ce qui a servi en novembre 2026 (plus bas).
2. **Fausse, l'hypothèse serait réfutable.** Une phrase de la forme « pour tout n, un contrôle fini réussit » ne peut pas être fausse sans qu'un calcul fini le montre (section « Et si elle était fausse ? »).
3. **Indécidable, elle serait vraie**, et c'est un piège. Pour s'en servir, il faudrait démontrer qu'aucun contre-exemple n'est démontrable. Or un contre-exemple, s'il existe, se vérifie par un calcul, donc se démontre : « aucun contre-exemple démontrable » veut dire « aucun contre-exemple ». Démontrer qu'elle est indécidable, ce serait la démontrer. Si la démonstration de novembre 2026 tient, la question ne se pose plus.

**Ce qu'il ne donne pas : la démonstration.** Vérifier un texte est immédiat ; le trouver est une autre affaire. On a essayé un par un tous les textes de notre système jusqu'à 13 signes : 113 037 178 807 textes, 5 démonstrations, qui sont toutes des axiomes d'une seule ligne. Jusqu'à 30 signes, on en compte 662, sur 2,6·10²⁵ textes. La démonstration de 1 + 1 = 2 a 49 signes : il y a 2,6·10⁴¹ textes de cette longueur. Une page compte environ 3 000 signes : 10²⁵³⁵ textes avec nos sept signes, 10⁶⁰⁰⁰ avec cent. Aucune machine ne les essaiera. Gödel avait vu la question : dans une lettre à von Neumann, en 1956, il demande combien de temps il faut pour décider si une phrase a une démonstration de longueur donnée. C'est devenu le problème « P = NP ? », toujours ouvert.

**Novembre 2026 : la démonstration existe, et c'est un nombre.** Le 20 novembre, Levent Alpöge, mathématicien chez Anthropic, a publié une note de quatre pages et une bibliothèque écrite pour le vérificateur Lean : 175 187 fichiers, 17 374 215 lignes. Il écrit avoir trouvé, en travaillant avec Claude, une démonstration de l'hypothèse de Riemann ; le code démontre aussi l'hypothèse généralisée pour les fonctions L de Dirichlet. La suite est du Gödel à l'état pur :

- **la phrase** démontrée est la définition de l'hypothèse qui figurait déjà dans la bibliothèque Mathlib : tout zéro de ζ qui n'est ni un entier pair négatif ni égal à 1 a pour partie réelle ½ ;
- **la démonstration** a été exportée dans un fichier de 61 570 595 788 octets : un seul nombre, d'environ 148 milliards de chiffres ;
- **la vérification** est un calcul sur ce nombre. Plusieurs programmes indépendants l'ont fait : le noyau de Lean, en 48 heures sur un seul fil, et d'autres vérificateurs, écrits indépendamment dans d'autres langages, dont un en trois minutes sur 64 fils. Tous l'acceptent, et la démonstration ne repose que sur les trois axiomes habituels de Lean ;
- le 21 novembre, les organisations qui maintiennent Lean et Mathlib ont déclaré avoir « pleine confiance » dans la démonstration ; l'énoncé, lui, avait été relu par des spécialistes de Lean et de théorie des nombres. Andrew Sutherland (MIT) et Michael Rubinstein (Waterloo) ont refait les contrôles chacun de leur côté. Trois phrases de ce dossier en découlent et sont vérifiées de la même façon : l'inégalité de Robin (pour n > 5 040), celle de Lagarias, et la borne de Schoenfeld sur ψ, testée plus haut.

Ce qui manque encore : des lecteurs. Les contrôles disent que Lean accepte la démonstration ; ils ne disent pas qu'un mathématicien l'a relue, et les pages de vérification le précisent. Personne ne dit encore l'avoir comprise en entier. La note de quatre pages a été critiquée, parce qu'elle n'explique pas pourquoi le résultat est vrai (*Quanta Magazine*, 24 novembre). La démonstration n'est publiée dans aucune revue, et le prix de l'institut Clay n'est pas attribué : ses règles demandent une publication, deux ans d'attente et l'accord général des mathématiciens. Sa portée est précise : ζ et les fonctions L de Dirichlet, pas les autres fonctions L. Ce dossier n'a rien vérifié de tout cela : il rapporte ce que disent les pages citées en sources, lues le 28 novembre 2026.

**Et la théorie des ensembles ?** C'est le socle. Dans ce langage, un nombre, une fonction, ζ elle-même sont des ensembles, et « démontrer » veut dire « déduire des axiomes ». Lean parle un langage voisin, la théorie des types. Deux des vérificateurs employés en novembre sont accompagnés d'une démonstration, relative à la théorie des ensembles, qu'ils ne peuvent pas accepter une démonstration fausse (d'après le communiqué de Lean et Mathlib). Pour une phrase qui ne parle que d'entiers, les axiomes les plus discutés n'apportent rien : une démonstration qui utiliserait l'axiome du choix se transforme en démonstration sans lui (section « Russell, les ensembles et les jeux »).

**Alors, une page ?** Non, pas aujourd'hui, et personne ne l'a. Mais ce qu'on en écrit rétrécit vite :

| Forme | Date | Taille |
|---|---|---|
| La bibliothèque Lean d'origine | 20 novembre | 17 374 215 lignes : environ 350 000 pages, à 50 lignes par page |
| La version raccourcie (Luke Sernau et ses collègues d'Anthropic, avec Claude) : mêmes énoncés, revérifiée | 25 novembre | 112 827 lignes : environ 2 300 pages |
| Le cahier d'exercices de Paul Nelson, rédigé et relu par des IA | 27 novembre | 90 feuilles, 591 pages ; les ingrédients généraux y sont repris du code Lean, pas redémontrés |
| Un brouillon d'exposition pour ζ seule, rédigé par trois IA (Claude, Codex et Gemini) à la demande de Michael Rubinstein | 22 novembre | 265 pages ; l'inégalité centrale y est ramenée à treize hypothèses, dont aucune n'est démontrée en entier |
| Une page | | Le plan, pas la démonstration |

Seules les deux premières lignes sont des démonstrations complètes, et ce sont des machines qui les lisent.

Que des mots raccourcissent une démonstration, Gödel l'a aussi démontré (1936) : dans un système plus riche, certaines démonstrations deviennent incomparablement plus courtes. Notre système minuscule le montre à sa façon : sans autre mot que « le suivant de », démontrer 100 + 100 = 200 demande 93 307 signes ; avec les chiffres et la retenue, trois lignes. Un mot nouveau est une définition, et une définition est un raccourci. Personne ne sait encore jusqu'où cette démonstration peut raccourcir.

**Le plan, avec des mots.** D'après le cahier de Paul Nelson et le brouillon préparé pour Michael Rubinstein, voici la marche de la démonstration. Ce sont deux brouillons, rédigés par des IA, et ce résumé n'est pas une démonstration.

1. **De la droite aux nombres premiers.** Il suffit de majorer, d'un seul côté, une somme sur les nombres premiers. Si un zéro se trouvait hors de la droite, un théorème de Landau interdirait cette majoration.
2. **Les bons nombres premiers.** La somme ne pèse que les nombres premiers qui restent premiers dans un corps quadratique auxiliaire, choisi pour qu'un zéro fautif y reste visible.
3. **Taille contre divisibilité** (Tchebychev, 1850). Un entier non nul divisible par D vaut au moins D. Tchebychev l'appliquait à C(2n, n), divisible par tous les nombres premiers entre n et 2n : C(20, 10) = 184 756 = 2²·11·13·17·19. Mais avec les factorielles, l'erreur est du même ordre que ce qu'on cherche : l'estimation ne voit pas l'écart entre ψ(n) et n.
4. **De meilleurs entiers.** Les dérivées de fonctions thêta attachées à des courbes « à multiplication complexe ». Elles sont très divisibles par les nombres premiers de l'étape 2, et c'est par là que les nombres premiers entrent.
5. **Un déterminant plutôt qu'un entier.** On range beaucoup de ces objets dans une matrice : son déterminant est très divisible sans être trop grand. Le cahier appelle ce geste « Stepanov sans multiplicité ». Seul, il a la force de Tchebychev et de Mertens, loin de ce que demande l'hypothèse.
6. **Une chaîne.** On compose m transformations (des « relèvements thêta »). Dans le modèle de décompte que donne le cahier, les deux bouts se paient une seule fois, x, et le j-ième maillon coûte 2j − 1, soit m² en tout. Par maillon : x/m + m, le plus petit pour m = √x. **C'est de là que vient le ½.** Si le total grandissait comme m³, on n'obtiendrait que ⅔ : c'est la vitesse à laquelle le coût grandit avec la longueur de la chaîne qui fixe l'exposant.

Trois théorèmes techniques ferment le compte : assez de formes, des formes courtes, et une minoration qui remplace « un entier non nul vaut au moins 1 ».

*Depuis le 19 décembre 2026.* Ce plan a été comparé à celui que les auteurs ont écrit dans la preuve : voir « Le plan des auteurs, comparé au nôtre ». Les six étapes s'y retrouvent. Deux demandent une précision. Le déterminant de l'étape 5 est un covolume, borné des deux côtés. Pour l'étape 6, les auteurs confirment que m vaut à peu près √x et que le gain est 1/m ; ils ne donnent pas le décompte x/m + m, qui vient du cahier. Et il manquait cinq pièces, dont deux font la moitié de l'argument neuf. Un essai fait ensuite dans une copie de la preuve retrouve ce décompte : cinq comparaisons y demandent m² ≤ x, à une puissance de log b près (« Une chaîne plus longue : où la preuve cède »).

**Le premier rouage, refait ici.** Les deux exposés partent du même cas d'école : la courbe lemniscatique, y² = 1 − x⁴ ou, ce qui revient au même, y² = x³ − x. Elle a une symétrie de plus que les autres (x ↦ ix : c'est la multiplication complexe). Sa fonction la plus simple est le sinus lemniscatique, celui de Gauss. Ses dérivées en zéro sont des entiers. On les a calculées exactement jusqu'à l'ordre 4 001, un entier de 11 605 chiffres :

| Ordre | Dérivée en zéro | Factorisation |
|---|---|---|
| 5 | −12 | 2²·3 |
| 9 | 3 024 | 2⁴·3³·7 |
| 13 | −4 390 848 | 2⁶·3⁴·7·11² |
| 17 | 21 224 560 896 | 2⁸·3⁶·7²·11·211 |
| 21 | −257 991 277 243 392 | 2¹⁰·3⁷·7³·11·19·1 607 |

Regardez les facteurs impairs : 3, 7, 11, 19, 211, 1 607. Tous sont de la forme 4k + 3. C'est la course modulo 4 du début de ce dossier, et ici une seule équipe joue.

- **Les 4k + 3 divisent, de plus en plus.** D'après le brouillon, l'exposant de p dans la dérivée d'ordre a vaut au moins a·p/(p² − 1) − 1. On le retrouve pour tous les nombres premiers 4k + 3 jusqu'à 1 000 et tous les ordres jusqu'à 4 001 : l'exposant suit a·p/(p² − 1), et n'est jamais plus d'une unité en dessous (figure, C).
- **Les 4k + 1 ne divisent pas.** Aucun des onze nombres premiers 4k + 1 inférieurs à 100 ne divise une seule de ces mille dérivées. Plus loin, ils apparaissent par accident (157 est le premier, à l'ordre 101). Les dérivées d'ordre 5 à 61, factorisées en entier, ont 346 facteurs premiers impairs de la forme 4k + 3, comptés avec leur exposant, contre 5 de la forme 4k + 1.

Reste le bilan de Tchebychev : la divisibilité explique-t-elle la taille ? Pour un seul de ces entiers, à moitié : les nombres premiers 4k + 3 font 51 % de son logarithme et le nombre 2, 5 % ; le reste vient de grands facteurs sans loi (figure, D). Le cahier range alors des dérivées de ce genre (celles de la coordonnée x le long de la courbe) dans un déterminant. On l'a refait : nos quatre premières valeurs, −2, 12, 2⁷·3⁴ et 2¹²·3⁵·5·7, sont celles de sa feuille 14, et l'on a poursuivi jusqu'à la taille 128, un entier de 21 400 chiffres. Là, les nombres premiers 4k + 3 font 72 % du logarithme et le nombre 2, 23 % : la divisibilité a presque rattrapé la taille. Le cahier en tire une majoration : la somme des ln p/p sur les nombres premiers 4k + 3 jusqu'à X ne dépasse pas ½ ln X, à une quantité bornée près. Un second déterminant, fait d'entiers de Gauss, donne la même majoration pour les 4k + 1. Or les deux sommes font ensemble ln X (Mertens, 1874) : chaque équipe de la course a donc sa moitié, à une quantité bornée près.

Ce n'est que le premier rouage, sur son exemple le plus simple. La démonstration enchaîne environ √x transformations sur des objets bien plus gros, et nous ne l'avons pas refaite.

**Ce que ce dossier avait vu, et ce qu'il n'avait pas vu.** Ce sont des ressemblances relevées après coup, pas des anticipations : aucune des questions du dossier ne contenait la démonstration.

| Dans ce dossier | Dans le plan de la démonstration, d'après le cahier et le brouillon |
|---|---|
| « Copier les démonstrations », ligne Stepanov : il faudrait « une fonction qui s'annulerait très fort en tous les nombres premiers », mais « les entiers n'ont pas de Frobenius » | Un déterminant très divisible par beaucoup de nombres premiers à la fois. Le Frobenius se trouve nombre premier par nombre premier : modulo un nombre premier inerte, élever à la puissance p revient à conjuguer. Et c'est la chaîne qui remplace le « très fort » |
| Robin : l'hypothèse parle des nombres les plus composés | Taille contre divisibilité |
| La course modulo 4 | Les nombres premiers 4k + 3 du cas d'école |
| « Peut-on raisonner par récurrence ? » | Une chaîne d'environ √x maillons, d'où sort le ½ ; ce n'est pas notre récurrence sur les fenêtres de Weil |
| « Une démonstration devra donc très probablement venir d'une structure exacte » | La plus simple de toutes : un entier non nul vaut au moins 1 |
| La positivité de Weil, la piste la plus explorée ici | L'annonce en parle. D'après le brouillon, c'est une forme antérieure de la première étape : l'argument final la remplace par le théorème de Landau |
| La pièce mauvaise de Davenport–Heilbronn | La méthode pèse des nombres premiers : sans produit d'Euler, elle n'a rien à peser (c'est notre lecture) |

**Ce qu'on en retient.**

1. **Gödel a fait de chaque phrase et de chaque démonstration un nombre** : vérifier devient un calcul. C'est ainsi que la démonstration de novembre 2026, un nombre de 148 milliards de chiffres, a pu être vérifiée avant d'être lue.
2. **Le codage ne trouve pas les démonstrations.** 113 037 178 807 textes essayés un par un : 5 démonstrations. Une page, c'est 10²⁵³⁵ textes.
3. **L'hypothèse est une phrase sur les entiers** : le plus petit multiple commun de 1, 2, …, n vaut eⁿ, à √n·(ln n)² près dans l'exposant. Testée ici sur cent milliards d'entiers, elle n'utilise jamais plus de 58 % de sa marge.
4. **Une page ne contient pas la démonstration** (au plus court aujourd'hui : 112 827 lignes), **mais elle contient son plan** : des entiers très divisibles tirés de courbes à multiplication complexe, rangés dans un déterminant, et une chaîne d'environ √x maillons, d'où sort le ½.
5. **Le premier rouage tourne sous nos yeux** : dans le cas d'école, seuls 2 et les nombres premiers 4k + 3 divisent, et ils font près de 95 % de la taille du déterminant, contre un peu plus de la moitié pour un entier seul.

Rien dans ce dossier ne démontre l'hypothèse de Riemann. La démonstration de novembre 2026 ne lui doit rien ; elle est vérifiée par des machines, et elle attend ses lecteurs.

Programmes : [`calculs/godel.py`](calculs/godel.py) (le système minuscule, son vérificateur, les numéros) ; [`calculs/godel_textes.c`](calculs/godel_textes.c) (tous les textes, un par un ; sortie dans [`calculs/godel_textes.txt`](calculs/godel_textes.txt)) ; [`calculs/phrase_ppcm.c`](calculs/phrase_ppcm.c) (la phrase testée jusqu'à 10¹¹ ; sortie dans [`calculs/phrase_ppcm.txt`](calculs/phrase_ppcm.txt)) ; [`calculs/lemniscate.py`](calculs/lemniscate.py) (le cas d'école et le déterminant ; sortie dans [`calculs/lemniscate.txt`](calculs/lemniscate.txt)).

## Gödel, suite : une phrase que les jumeaux pourraient perdre

![En haut, l'écart entre le nombre de paires de jumeaux et le compte de Hardy et Littlewood, en pourcentage de la borne √x : il frôle la borne en x = 12, puis s'en éloigne ; en bas, le même écart multiplié par ln x et divisé par √x, qui reste entre −2 et 2 à partir de x = 1 873](phrase_des_jumeaux.png)

La question : « je veux démontrer Riemann, ou donner une nouvelle piste : Gödel, Russell, la théorie des ensembles, ce que tu veux ». Riemann a désormais sa démonstration formelle (section précédente), que ce dossier n'a ni trouvée ni vérifiée. Le sujet de ce dossier, lui, reste ouvert : les nombres premiers jumeaux. Et la logique de Gödel dit une chose précise sur eux : ils ne sont pas de la même espèce que Riemann.

**Deux espèces de phrases.** Les logiciens rangent les phrases sur les entiers d'après leur forme (la hiérarchie arithmétique de Kleene et Mostowski, dans les années 1940).

| Phrase | Sa forme | Si elle est fausse |
|---|---|---|
| Goldbach ; Riemann, par la phrase du plus petit multiple commun (section précédente) | « pour tout n, un contrôle fini réussit » | un seul n le montre : un calcul fini la réfute |
| Les jumeaux : « il y en a une infinité » | « pour tout N, il existe une paire au-delà de N » | il y a une dernière paire, mais aucun calcul fini ne peut le montrer : il faudrait regarder tous les nombres qui suivent |
| Hardy et Littlewood : « le compte divisé par la formule tend vers 1 » | « pour toute marge, il existe un rang à partir duquel, pour tout x… » | un étage de plus, encore plus loin de tout calcul |

Deux conséquences.

- **Pour Riemann, « indécidable » voulait dire « vraie »** (section précédente) : sans contre-exemple démontrable, pas de contre-exemple du tout. Pour les jumeaux, ce raisonnement tombe. S'il existait une dernière paire, rien ne garantit qu'on pourrait le démontrer : la conjecture des jumeaux pourrait être fausse sans que personne puisse jamais le savoir.
- **Ce n'est pas la forme qui empêche de démontrer.** « Pour tout N, il existe deux nombres premiers au-delà de N, distants d'au plus 246 » a la même forme que la conjecture des jumeaux, et c'est un théorème (Zhang en 2013, puis Maynard et le projet Polymath). La forme empêche autre chose : qu'un calcul, même immense, tranche dans un sens ou dans l'autre.

**Changer les jumeaux d'espèce.** On peut les faire passer dans l'espèce de Riemann, à condition de demander plus. Notons π₂(x) le nombre de paires de nombres premiers (q − 2, q) avec q ≤ x, et HL(x) = 2C₂ ∫₂ˣ dt/ln² t le compte prévu par Hardy et Littlewood (C₂ ≈ 0,66016). Voici la phrase :

> Pour tout entier x ≥ 7 : | π₂(x) − HL(x) | ≤ √x

Pour un x donné, le contrôle est fini : on compte les paires, on calcule l'intégrale avec assez de décimales, on compare. C'est donc une phrase de la première espèce. Et elle dit beaucoup plus que la conjecture des jumeaux : HL(x) grandit comme x/ln² x, bien plus vite que √x, donc si la phrase est vraie il y a une infinité de jumeaux, et la formule de Hardy et Littlewood est juste à √x près. Trois conséquences, à la manière de Gödel :

1. **fausse, elle serait réfutable** : il suffirait d'exhiber un x ;
2. **indécidable, elle serait vraie**, et il y aurait une infinité de jumeaux ; la conjecture seule n'a pas cette propriété ;
3. **elle peut donc perdre**, là où « il y en a une infinité » ne risque rien devant aucun calcul.

Personne ne sait la démontrer, pas plus que la conjecture des jumeaux, qui demande pourtant bien moins. On croit, sans le savoir, que le vrai écart est encore plus petit, de l'ordre de √x/ln x : un travail récent ([arXiv:2308.14888](https://arxiv.org/abs/2308.14888)) conjecture cette taille en moyenne sur tous les écarts entre nombres premiers, pas seulement sur l'écart 2 des jumeaux, et montre que sa conjecture entraînerait l'hypothèse de Riemann.

**L'épreuve.** Entre deux paires, l'écart D(x) = π₂(x) − HL(x) ne fait que descendre. Ses extrêmes sont donc juste après une paire et juste avant la suivante : il suffit de regarder là pour avoir contrôlé tous les x. Richard Brent avait dressé ces extrêmes jusqu'à 8·10¹⁰ en 1975, et Marek Wolf a suivi le même écart, paire après paire, jusqu'à 2⁴⁸ ≈ 2,8·10¹⁴ en 2011, pour en compter les changements de signe (section suivante) : notre crible ne va pas plus loin que lui. On a criblé ici tous les impairs jusqu'à 10¹³, d'abord jusqu'à 10¹², puis dix fois plus loin : 15 834 664 872 paires, dont le compte, à chaque puissance de dix, est celui des tables publiées.

- **Tout au début, la phrase passe de justesse.** Elle échoue en x = 4 et en x = 6 (D = −2,54 et −2,58), parce que l'intégrale part de 2, où 1/ln² t est grand : d'où « x ≥ 7 ». Ensuite elle tient, mais en x = 12 l'écart atteint 95 % de la borne (figure, A).
- **Puis la marge devient immense.** De 10 000 à 10¹³, l'écart ne dépasse jamais 16,3 % de √x (c'est en x = 17 190). En x = 10¹³, il vaut +66 567, pour une borne de 3 162 278 : 2,1 %.
- **Plus loin, six points seulement.** Les comptes publiés de 10¹⁴ à 10¹⁹ (suite A007508 de l'OEIS, calculée par Oliveira e Silva et d'autres) donnent tous un écart inférieur à 3,1 % de la borne. Entre ces points, au-delà de 10¹³, nous n'avons rien regardé.

**La vraie taille de l'écart, et une phrase plus audacieuse.** La borne √x est large. À sa vraie échelle, l'écart est n(x) = D(x)·ln x/√x (figure, B) :

| x | de 10⁴ à 10⁵ | de 10⁵ à 10⁶ | de 10⁶ à 10⁷ | de 10⁷ à 10⁸ | de 10⁸ à 10⁹ | de 10⁹ à 10¹⁰ | de 10¹⁰ à 10¹¹ | de 10¹¹ à 10¹² | de 10¹² à 10¹³ |
|---|---|---|---|---|---|---|---|---|---|
| Le plus haut n(x) | −0,44 | −0,13 | +1,45 | +1,41 | +0,23 | +0,52 | +1,19 | +1,14 | +0,99 |
| Le plus bas n(x) | −1,69 | −1,48 | −1,10 | −0,58 | −1,30 | −1,37 | −0,50 | +0,02 | −1,10 |

De 10 000 à 10¹³, n(x) reste entre −1,69 et +1,45. D'où une phrase bien plus tendue : « pour tout x ≥ 1 873 : | π₂(x) − HL(x) | ≤ 2√x/ln x ». Elle échoue pour la dernière fois en x = 1 872, puis tient pour chaque x jusqu'à 10¹³, où |n(x)| ne dépasse jamais 1,91, et aux six points publiés au-delà.

Celle-là peut vraiment perdre. Pour les nombres premiers, la phrase jumelle (l'écart entre π(x) et le logarithme intégral ne dépasserait jamais K·√x/ln x) est **fausse**, quelle que soit la constante K : Littlewood l'a démontré en 1914. Mais chez eux l'écart s'agite si peu autour de sa moyenne que le premier contre-exemple est hors de portée de tout crible. Chez les jumeaux, n(x) s'agite bien davantage. Sa taille typique (la racine de la moyenne de ses carrés, relevés en fin de case), décade par décade, vaut ici de 0,44 à 1,07. Si les paires tombaient au hasard avec la densité de Hardy et Littlewood (un tirage de Poisson), elle vaudrait à peu près √(2C₂) ≈ 1,15. Une version précédente de cette page prenait ce nombre pour unité : il est trop large, de près du double. Mesurée sur 500 écarts suivis ensemble (section « Que vaut un tirage au hasard ? », plus bas), la taille typique d'un écart vaut, à cette échelle, de 0,57 à 0,70 selon la décade, autour d'un centre un peu négatif ; c'est aussi ce que prévoit la conjecture de Hardy et Littlewood, quand on pousse le calcul jusqu'au bout. Les jumeaux sont un écart ordinaire parmi les 500. La barre de 2 est donc à trois de ces unités environ. Entre 10⁶ et 10¹³, 126 écarts sur 500 franchissent la barre qui leur correspond : environ 5 sur cent à chaque décade. Si les jumeaux continuent comme ils ont commencé, et comme les autres écarts, ce qui n'est pas démontré, il est vraisemblable que la phrase audacieuse tombe un jour ; mais rien ne dit que ce sera à portée de calcul. La phrase prudente, elle, ne risque presque rien : à la même échelle, sa borne vaut ln x, soit 30 en x = 10¹³.

Les deux phrases sont réfutables par un calcul fini. Mais « réfutable par un calcul fini » ne veut pas dire « réfutable par un calcul qu'on fera un jour » : c'est la limite de l'idée, et il faut la dire.

**Et la théorie des ensembles ?** Elle dit ce qui ne peut pas arriver. Paul Cohen a montré en 1963 qu'on peut fabriquer des univers d'ensembles où l'hypothèse du continu est vraie, et d'autres où elle est fausse. Rien de tel pour les jumeaux : une phrase qui ne parle que d'entiers garde la même valeur dans tous ces univers (c'est le théorème d'absoluité de Shoenfield, 1961). Si la conjecture des jumeaux était indécidable, ce serait à la manière de Gödel, pas à celle de Cohen ; et ni l'axiome du choix ni l'hypothèse du continu ne peuvent aider à la démontrer, ou alors on peut s'en passer.

**Ce que ça ne montre pas.** Rien n'est démontré ici, ni sur les jumeaux ni sur Riemann. La phrase prudente est contrôlée pour chaque x jusqu'à 10¹³, et en six points au-delà : c'est une infime partie de « pour tout x ». Elle peut être fausse. Et même vraie, elle demande plus que la conjecture des jumeaux, que personne ne sait démontrer. Et le contrôle lui-même n'est pas nouveau : Wolf avait suivi cet écart plus loin que nous (section suivante).

Programmes : [`calculs/phrase_jumeaux.c`](calculs/phrase_jumeaux.c) (le crible, qui suit l'écart à chaque paire ; ses sorties : [`calculs/phrase_jumeaux_morceau1.txt`](calculs/phrase_jumeaux_morceau1.txt), [`morceau2`](calculs/phrase_jumeaux_morceau2.txt) et [`morceau3`](calculs/phrase_jumeaux_morceau3.txt)) ; [`calculs/phrase_jumeaux.py`](calculs/phrase_jumeaux.py) (les petits x un par un, le recollage, les deux phrases, les comptes publiés ; sortie dans [`calculs/phrase_jumeaux.txt`](calculs/phrase_jumeaux.txt)).

## Gödel, suite : les cousins, l'écart 6, et une course sans intégrale

![En haut, l'écart des jumeaux et celui des cousins, à l'échelle √x/ln x : ils restent entre −2 et 2 ; au milieu, l'écart 6, plus ample, qui sort de cette bande ; en bas, la course des jumeaux contre les cousins, tantôt positive, tantôt négative](phrase_des_ecarts.png)

La question, laissée par la section précédente : la marge est-elle la même pour les autres écarts ? Les jumeaux sont les paires de nombres premiers distants de 2. Les **cousins** sont distants de 4 (3 et 7, 7 et 11, 13 et 17…). On prend aussi les paires distantes de 6 (5 et 11, 7 et 13…), même quand un autre nombre premier se glisse entre les deux. Hardy et Littlewood prévoient pour les cousins exactement le même compte que pour les jumeaux, HL(x), et le double pour l'écart 6 : un nombre premier p sur deux a son voisin p + 2 divisible par 3, alors que p + 6 ne l'est jamais.

**Trois phrases de la même espèce.** On reprend la phrase de la section précédente, écart par écart : « pour tout x assez grand, | π_h(x) − HL_h(x) | ≤ √x », où π_h(x) compte les paires de nombres premiers (q − h, q) avec q ≤ x. Un nouveau crible suit les trois écarts à la fois, sur tous les impairs jusqu'à 10¹³. À chaque puissance de dix, ses trois comptes sont ceux des tables publiées. De 10¹² à 10¹³, pour aller plus vite, le calcul a été mené par les deux bouts : une partie en montant depuis 10¹², le reste en descendant depuis les comptes publiés en 10¹³. Les deux se rejoignent sans une paire d'écart, pour les trois comptes.

| Écart | Paires jusqu'à 10¹³ | La phrase tient à partir de | Le plus serré | Au-delà de 10 000, au pire | En x = 10¹³ |
|---|---|---|---|---|---|
| 2 (jumeaux) | 15 834 664 872 | x = 7 | 95 % de la borne, en x = 12 | 16,3 % (x = 17 190) | +66 567, soit 2,1 % |
| 4 (cousins) | 15 834 656 003 | x = 17 | 85 % de la borne, en x = 22 | 15,0 % (x = 71 146) | +57 698, soit 1,8 % |
| 6 | 31 669 317 884 | x = 163 | 99 % de la borne, en x = 172 | 31,2 % (x = 11 782) | +121 274, soit 3,8 % |

- **Les trois phrases tiennent** pour chaque x, de leur point de départ jusqu'à 10¹³, et aux six points publiés de 10¹⁴ à 10¹⁹, où l'écart ne dépasse jamais 3,9 % de la borne.
- **L'écart 6 passe de très près.** Sa phrase échoue pour 134 valeurs de x, la dernière étant 162. Puis, en x = 172, l'écart vaut −13,01 pour une borne de 13,11. Ce début difficile vient de l'intégrale, qui part de 2 : elle prévoit déjà dix paires en x = 11, où arrive la première (5 et 11).

**La barre de 2 n'était pas une loi.** À sa vraie échelle, l'écart est n_h(x) = D_h(x)·ln x/√x (figure, A et B). La section précédente proposait une phrase audacieuse pour les jumeaux : n(x) reste entre −2 et 2.

| De 10 000 à 10¹³ | Jumeaux | Cousins | Écart 6 |
|---|---|---|---|
| Le plus haut n(x) | +1,45 | +1,59 | +2,85 |
| Le plus bas n(x) | −1,69 | −1,68 | −3,46 |
| Sa taille typique, décade par décade | de 0,44 à 1,04 | de 0,20 à 1,10 | de 1,06 à 2,66 |
| Taille d'un tirage au hasard, de 10⁶ à 10¹³ | de 1,19 à 1,25 | de 1,19 à 1,25 | de 1,68 à 1,77 |
| Taille typique mesurée sur 500 écarts, de 10⁶ à 10¹³ | de 0,57 à 0,70 | de 0,57 à 0,70 | de 0,81 à 0,98 |

- **Les cousins se tiennent comme les jumeaux.** Leur n(x) franchit la barre de 2 pour la dernière fois en x = 742 (les jumeaux : 1 872), puis reste dessous pour chaque x jusqu'à 10¹³ et aux six points publiés.
- **L'écart 6 la franchit, et largement** : 3,46 en valeur absolue vers x = 42 100 000, puis +2,85 vers x = 1,0·10¹². Ce n'est qu'en partie une surprise : il y a deux fois plus de paires, donc des fluctuations plus amples, d'un facteur √2. Si les paires tombaient au hasard avec la densité prévue, la taille typique de n(x) serait à peu près la racine de la constante de Hardy et Littlewood, 1,15 pour les jumeaux et les cousins, 1,63 pour l'écart 6 (l'avant-dernière ligne du tableau donne sa valeur exacte, un peu plus grande). Une version précédente de cette page la prenait pour unité. Mesurée sur 500 écarts suivis ensemble (section « Que vaut un tirage au hasard ? », plus bas), la taille typique est près de deux fois plus petite (dernière ligne). Et même dans cette unité, qui tient compte du nombre de paires, l'écart 6 reste l'un des plus agités : 10 écarts sur 500 font plus que lui. La « taille typique » de la troisième ligne est la racine de la moyenne des carrés de n(x), relevés en fin de case ; les cases sont ici cinq fois plus larges que dans la section précédente, d'où de petites différences pour les jumeaux.
- **Une phrase audacieuse commune devrait donc compter dans une unité commune.** Une version précédente de cette page comptait en « unités de hasard », la racine de la constante : elles étaient trop larges. Dans l'unité mesurée sur 500 écarts, et à partir du centre du nuage, le plus grand écart vu de 10⁶ à 10¹³ est de 3,0 pour les jumeaux, 2,3 pour les cousins et 3,4 pour l'écart 6 ; pour les 500 écarts, la médiane est 2,5 et le plus grand 4,8. Rien là-dedans ne ressemble à une barre que tous respecteraient : nous n'écrivons pas cette phrase-là.

**La course des jumeaux contre les cousins.** Puisque le compte prévu est le même, on peut se passer de la formule et comparer les deux familles entre elles. Soit R(x) = π₂(x) − π₄(x), le nombre de paires de jumeaux moins le nombre de paires de cousins jusqu'à x. Voici une quatrième phrase :

> Pour tout entier x : | π₂(x) − π₄(x) | ≤ √x

Elle est de la première espèce, comme les autres : un seul x suffirait à la réfuter. Et son contrôle ne demande aucune intégrale, donc aucun arrondi : deux comptes d'entiers. En revanche elle ne dit pas qu'il y a une infinité de jumeaux : deux familles finies pourraient la vérifier.

- **Elle tient pour chaque x jusqu'à 10¹³.** Le plus serré est tout au début : en x = 5, une paire de jumeaux, aucune de cousins, pour une borne de 2,24. Au-delà de 10 000, l'écart ne dépasse jamais 14,3 % de √x (R = +221 en x = 2 391 451).
- **Personne ne garde la tête** (figure, C). Jusqu'à 10¹³, le meneur change 131 634 fois, et les deux familles sont à égalité 290 092 fois. En mesurant le temps en ln x, les jumeaux mènent pendant 55 % du temps et les cousins pendant 35 %. En x = 10¹³, les jumeaux ont 8 869 paires d'avance, sur 15 834 664 872.
- **Plus loin, six points.** Les comptes publiés donnent les jumeaux devant de 1 972 100 paires en 10¹⁵, soit 6,2 % de √x, et les cousins devant de 57 149 350 en 10¹⁹. La phrase tient à chacun de ces points.
- **À la vraie échelle, la course va un peu plus loin que les coureurs.** De 10 000 à 10¹³, R(x)·ln x/√x va de −2,23 à +2,29 : elle franchit la barre de 2, et vaut encore +2,15 en 10¹⁵. Les écarts des jumeaux et des cousins ne se suivent pas : leur corrélation mesurée au-delà de 10⁶ est de −0,11, sur des cases qui ne sont pas indépendantes. Leur différence s'agite donc un peu plus que chacun d'eux.

Le programme suit aussi l'écart 6 contre les jumeaux et les cousins réunis, T(x) = π₆(x) − π₂(x) − π₄(x), puisque son compte prévu est la somme des deux autres. Même verdict : | T(x) | ≤ √x pour chaque x de 9 à 10¹³, là encore sans intégrale.

**Ce que d'autres avaient déjà fait.** En préparant cette section, nous avons trouvé le travail de Marek Wolf, que la section précédente cite désormais. Il a suivi le même écart D(x) des jumeaux, paire après paire, jusqu'à 2⁴⁸ ≈ 2,8·10¹⁴ ([arXiv:1107.2809](https://arxiv.org/abs/1107.2809)), plus loin que notre crible. Il comptait ses changements de signe : 477 118, le premier après la paire (1 369 391, 1 369 393). Notre programme retrouve cette paire, et ses comptes :

| Jusqu'à | 2²¹ à 2²⁵ | 2²⁶ | 2²⁷ | 2²⁸ à 2³¹ | 2³² | 2³³ | 2³⁴ | 2³⁵ | 2³⁶ | 2³⁷ à 2³⁹ | 2⁴⁰ | 2⁴¹ | 2⁴² | 2⁴³ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ici | 29 | 238 | 854 | 1 226 | 2 852 | 7 381 | 9 113 | 12 690 | 23 652 | 31 639 | 38 863 | 54 900 | 90 245 | 160 717 |
| Wolf, intégrale par morceaux | 29 | 238 | 854 | 1 226 | 2 854 | 7 383 | 9 115 | 12 682 | 23 634 | 31 641 | 38 899 | 55 106 | 90 355 | 161 031 |
| Wolf, intégrale par une série | identique | identique | identique | identique | 2 852 | 7 381 | 9 113 | non donnée | non donnée | non donnée | non donnée | non donnée | non donnée | non donnée |

Jusqu'à 2³¹, les comptes sont les mêmes. Ensuite Wolf donne deux valeurs, selon sa façon de calculer l'intégrale, qui diffèrent de 2 : la nôtre est celle de sa série, qu'il dit la plus précise, partout où il la donne. Au-delà de 2³⁴, il ne reste que son intégrale par morceaux, et nos comptes s'en écartent de 2 à 314 unités. Ici l'intégrale est sommée avec 19 chiffres et recoupée avec la formule exacte : multipliée par la constante, elle est juste à 1,8 millionième près. Presque partout, cette marge suffit. Mais de 3,0·10¹² à 9,0·10¹², il arrive qu'un écart traverse zéro plus de 100 000 fois dans un seul morceau du calcul, et une paire finit par tomber très près de zéro : au plus près, à 0,9 millionième (l'écart 6, à la paire qui finit en 4 230 005 753 663). Là, une variante du crible, qui écrit la même sortie octet pour octet, note chaque paire où un écart passe à moins de 20 millionièmes de zéro : 57 paires en tout. Leur écart a été refait avec soixante chiffres, et chaque signe est confirmé. Ailleurs, aucun écart ne passe à moins de 4,4 millionièmes de zéro. Aucun signe ne se joue donc à l'arrondi. Nous ne pouvons pas dire d'où vient la différence avec la fin de sa table.

**Les cousins et l'écart 6**, Wolf n'en parle pas dans cet article. Pour les cousins, D devient positif pour la première fois après la paire (5 206 837, 5 206 841), puis change de signe 64 829 fois jusqu'à 10¹³ (les jumeaux : 160 717 fois). Pour l'écart 6, il reste négatif bien plus longtemps : jusqu'à la paire (349 018 493 647, 349 018 493 653). Ensuite il change de signe 409 577 fois jusqu'à 10¹³ ; par endroits il reste collé à zéro : plus de 100 000 de ces changements ont lieu entre 3,0·10¹² et 3,5·10¹². En mesurant le temps en ln x, de 2 à 10¹³, le compte dépasse la formule pendant 31 % du temps pour les jumeaux, 23 % pour les cousins et 10 % pour l'écart 6 ; Wolf conjecture que cette part tend vers une moitié pour les jumeaux.

**La course** n'est sans doute pas nouvelle non plus. Wolf a étudié une marche au hasard fabriquée avec des nombres premiers particuliers (*Random walk on the prime numbers*, 1998). Nous n'avons lu que son résumé, qui conclut qu'elle ressemble à une marche au hasard ordinaire ; une revue ([arXiv:1101.3116](https://arxiv.org/abs/1101.3116)) la rattache aux jumeaux et aux cousins.

**Ce que ça ne montre pas.** Rien n'est démontré ici, ni sur les jumeaux, ni sur les cousins, ni sur Riemann. Les quatre phrases sont contrôlées pour chaque x jusqu'à 10¹³ et en six points au-delà : une infime partie de « pour tout x ». Elles peuvent être fausses. L'unité mesurée est une comparaison, pas un théorème : personne ne sait démontrer que ces écarts ont une taille typique, encore moins laquelle. Et ce qui est nouveau ici est mince : la forme des phrases, les cousins et l'écart 6 suivis de la même façon, et les comptes publiés récemment jusqu'à 10¹⁹, qui servent de points de contrôle. Nous n'avons pas fait le tour de la littérature.

Programmes : [`calculs/phrase_ecarts.c`](calculs/phrase_ecarts.c) (le crible, qui suit les trois écarts et les deux courses ; ses sorties : [`calculs/phrase_ecarts_morceau_a.txt`](calculs/phrase_ecarts_morceau_a.txt), [`morceau_b`](calculs/phrase_ecarts_morceau_b.txt), [`morceau_c`](calculs/phrase_ecarts_morceau_c.txt) et [`morceau_d`](calculs/phrase_ecarts_morceau_d.txt)) ; [`calculs/phrase_ecarts_pres.c`](calculs/phrase_ecarts_pres.c) (la variante qui note les paires où un écart frôle zéro ; sa liste : [`calculs/phrase_ecarts_pres.txt`](calculs/phrase_ecarts_pres.txt)) ; [`calculs/phrase_ecarts.py`](calculs/phrase_ecarts.py) (les petits x un par un, l'enchaînement des morceaux, les phrases, la table de Wolf, les comptes publiés ; sortie dans [`calculs/phrase_ecarts.txt`](calculs/phrase_ecarts.txt)) ; [`calculs/phrase_ecarts_controle.py`](calculs/phrase_ecarts_controle.py) (le crible comparé, ligne à ligne, à un calcul exact indépendant sur les premiers millions).

## Gödel, suite : les triplets, les quadruplets, et la course des deux triplets

![En haut, les écarts des deux sortes de triplets, d'abord très bas puis dans la bande du hasard ; au milieu, celui des quadruplets, avec les comptes publiés au-delà du crible ; en bas, la course des deux sortes de triplets, où les seconds mènent le plus souvent](phrase_des_motifs.png)

La suite annoncée : la même phrase pour des motifs plus serrés. Trois nombres premiers ne peuvent pas tenir dans moins de six unités, à part 2, 3, 5 et 3, 5, 7. Il y a donc deux sortes de **triplets** : (p, p + 2, p + 6), comme 5, 7, 11, et (p, p + 4, p + 6), comme 7, 11, 13. Un **quadruplet** est de la forme (p, p + 2, p + 6, p + 8), comme 5, 7, 11, 13 ou 101, 103, 107, 109. Hardy et Littlewood prévoient le même compte pour les deux sortes de triplets, C₃ fois l'intégrale de dt/ln³t, avec C₃ ≈ 2,858 ; et pour les quadruplets, C₄ fois l'intégrale de dt/ln⁴t, avec C₄ ≈ 4,151.

**Trois phrases de plus.** Toujours la même forme : « pour tout x assez grand, | compte(x) − prévision(x) | ≤ √x ». Un troisième crible suit les trois motifs à la fois, sur tous les impairs jusqu'à 10¹³. À chaque puissance de dix, le total des triplets et le nombre de quadruplets sont ceux des tables publiées. De 10¹² à 10¹³, le calcul a été partagé entre deux cœurs : l'un monte depuis 10¹² ; l'autre compte d'abord les motifs entre 4·10¹² et 7·10¹², ce qui lui donne son point de départ en 7·10¹², puis va jusqu'à 10¹³. Quand le premier arrive en 7·10¹², il y trouve exactement les mêmes comptes.

| Motif | Nombre jusqu'à 10¹³ | La phrase tient à partir de | Au-delà de 10 000, au pire | En x = 10¹³ |
|---|---|---|---|---|
| Triplets (p, p + 2, p + 6) | 1 189 795 268 | x = 94 | 16,4 % (x = 13 696) | +32 163, soit 1,02 % |
| Triplets (p, p + 4, p + 6) | 1 189 826 966 | x = 94 | 16,4 % (x = 15 648) | +63 861, soit 2,02 % |
| Quadruplets | 60 070 590 | x = 116 | 12,1 % (x = 13 008) | −4 848, soit 0,15 % |

- **Les trois phrases tiennent** pour chaque x, de leur point de départ jusqu'à 10¹³. Plus loin, les comptes publiés donnent 1 point pour les triplets réunis et 2 pour les quadruplets : l'écart n'y dépasse pas 0,6 % et 0,08 % de √x.
- **Le début est faussé par l'intégrale.** Elle part de 2, où 1/ln³t est grand : quand le premier triplet arrive, en 11, elle en a déjà prévu 9 ; pour le premier quadruplet, en 13, elle en a prévu 12. La phrase commence donc à tenir quand √x dépasse ce retard, vers 100. C'est aussi ce creux qu'on voit à gauche de la figure.
- **Loin du début, la marge est aussi large que pour les jumeaux, ou davantage** : en x = 10¹³, l'écart vaut 1,0 %, 2,0 % et 0,2 % de la borne, contre 2,1 % pour les jumeaux au même endroit. Plus un motif est rare, moins son compte fluctue, alors que la borne √x ne change pas. Mais un seul point ne permet pas de classer les motifs : le tableau suivant les compare sur toute leur route.

**À la vraie échelle** (figure, A et B). Pour un motif de trois nombres, un tirage au hasard de même densité donnerait un écart de l'ordre de √x/ln^(3/2) x ; pour quatre nombres, √x/ln²x. On multiplie donc D par ln^(3/2) x/√x, ou par ln²x/√x. La taille typique du hasard est alors une constante : √C₃ ≈ 1,69 pour les triplets, √C₄ ≈ 2,04 pour les quadruplets. Le tableau commence à 10⁷, là où le retard de l'intégrale ne pèse plus. Pour les paires, cette taille du hasard s'est révélée trop large de près du double, une fois mesurée sur 500 écarts (section « Que vaut un tirage au hasard ? », plus bas). Pour les triplets et les quadruplets, la même mesure a été faite sur 335 et 420 motifs suivis ensemble (section « Et pour trois ou quatre nombres ? », plus bas) : la taille mesurée vaut 0,8 fois celle du hasard pour les triplets, 0,9 fois pour les quadruplets. Ce sont les deux dernières lignes du tableau ; la bande claire de la figure reste celle d'un tirage au hasard.

| De 10⁷ à 10¹³ | Triplets (p, p + 2, p + 6) | Triplets (p, p + 4, p + 6) | Quadruplets |
|---|---|---|---|
| Le plus haut | +4,05 | +4,82 | +4,10 |
| Le plus bas | −3,69 | −4,31 | −3,52 |
| Taille typique, décade par décade | de 1,17 à 2,43 | de 0,79 à 3,27 | de 0,98 à 2,32 |
| Taille d'un tirage au hasard (elle tend vers 1,69 et 2,04) | de 1,79 à 1,88 | de 1,79 à 1,88 | de 2,20 à 2,36 |
| Taille typique mesurée sur 335 triplets et 420 quadruplets | de 1,47 à 1,54 | de 1,47 à 1,54 | de 2,06 à 2,17 |

Les écarts sont du même ordre que le hasard, parfois au-dessus, parfois en dessous. Parmi les 335 triplets suivis ensemble, 278 s'agitent moins que les triplets (p, p + 2, p + 6) et 322 moins que les triplets (p, p + 4, p + 6) ; parmi les 420 quadruplets, 138 s'agitent moins que ceux du dossier. Rien ici ne ressemble à une barre que les motifs ne franchiraient pas : nous n'écrivons pas de phrase audacieuse pour eux.

**La course des deux triplets.** Les deux sortes de triplets ont le même compte prévu. Comme pour les jumeaux et les cousins, on peut donc les comparer sans aucune formule : U(x) est le nombre de triplets de la première sorte, moins celui de la seconde, jusqu'à x.

> Pour tout entier x : | U(x) | ≤ √x

- **Elle tient pour chaque x jusqu'à 10¹³.** Le plus serré est au tout début, en x = 11, quand le premier triplet arrive seul. Au-delà de 10 000, l'écart ne dépasse jamais 10,7 % de √x (U = −142 en x = 1 767 043).
- **Les seconds mènent le plus souvent** (figure, C) : pendant 48 % du temps, mesuré en ln x, contre 34 % pour les autres. Le meneur change 1 255 fois. En x = 10¹³, U vaut −31 698, sur 1 189 795 268 triplets. Une avance de ce genre ne prouve aucun penchant : une course au hasard a aussi de longues périodes où le même mène.

**Quand le compte dépasse-t-il la formule pour la première fois ?** Pour les jumeaux, c'était après la paire qui commence en 1 369 391. Pour les triplets (p, p + 2, p + 6), il faut attendre celui qui commence en 87 613 571 ; pour les triplets (p, p + 4, p + 6), 337 867 ; pour les quadruplets, 1 172 531. Ensuite le compte dépasse la formule pendant 23 %, 29 % et 28 % du temps (mesuré en ln x, de 2 à 10¹³). Comme pour les cousins, une variante du crible note chaque motif où un écart passerait à moins de 20 millionièmes de zéro, au-delà de 10¹² : il n'y en a aucun. Aucun signe ne se joue donc à l'arrondi.

**Ce que ça ne montre pas.** Rien n'est démontré : personne ne sait même s'il y a une infinité de triplets ou de quadruplets. Les phrases sont contrôlées pour chaque x jusqu'à 10¹³, et en quelques points au-delà. Les tables publiées ne séparent pas les deux sortes de triplets : nos deux comptes ne sont recoupés que par leur somme, et par un calcul exact indépendant sur les premiers millions. Nous n'avons pas cherché si ces écarts ont déjà été suivis de cette façon.

Programmes : [`calculs/phrase_motifs.c`](calculs/phrase_motifs.c) (le crible ; ses sorties : [`calculs/phrase_motifs_morceau_a.txt`](calculs/phrase_motifs_morceau_a.txt), [`morceau_b`](calculs/phrase_motifs_morceau_b.txt), [`morceau_c`](calculs/phrase_motifs_morceau_c.txt)) ; [`calculs/phrase_motifs_pres.c`](calculs/phrase_motifs_pres.c) (la variante qui note les motifs où un écart frôle zéro ; sa liste : [`calculs/phrase_motifs_pres.txt`](calculs/phrase_motifs_pres.txt)) ; [`calculs/phrase_motifs.py`](calculs/phrase_motifs.py) (les petits x un par un, l'enchaînement, les phrases, les comptes publiés ; sortie dans [`calculs/phrase_motifs.txt`](calculs/phrase_motifs.txt)) ; [`calculs/phrase_motifs_controle.py`](calculs/phrase_motifs_controle.py) (le crible comparé, ligne à ligne, à un calcul exact indépendant) ; [`calculs/constantes_de_hardy_littlewood.py`](calculs/constantes_de_hardy_littlewood.py) (C₃ et C₄ avec trente chiffres).

## Pourquoi l'écart 6 suit-il les cousins ? Un mirage, et un vrai lien qu'on sait calculer

**La question.** La section sur les cousins laissait une curiosité. À leur vraie échelle, relevés à la fin de chacune des 1 400 cases du crible entre 10⁶ et 10¹³, l'écart des cousins et celui de l'écart 6 semblent se suivre : leur corrélation vaut +0,61. Les jumeaux ne suivent personne : −0,11 avec les cousins, +0,05 avec l'écart 6. Pourquoi les cousins, et pas les jumeaux, qui ont pourtant le même compte prévu ?

![Trois panneaux. En haut, la corrélation entre les comptes de deux écarts selon la largeur de la fenêtre : quatre courbes prévues, entre 0,07 et 0,22, et les points mesurés posés dessus. Au milieu, la variance des comptes divisée par leur moyenne, sous 1 et décroissante. En bas, l'histogramme des corrélations entre deux marches sans lien : une large bosse de −0,6 à +0,8, où +0,61 n'a rien d'extrême.](liens_entre_ecarts.png)

**Premier réflexe : se méfier.** En 1926, le statisticien Yule a remarqué que deux séries qui errent lentement, sans aucun lien entre elles, affichent souvent une forte corrélation. Il parlait de « corrélations absurdes ». Pour deux marches au hasard indépendantes, la corrélation des niveaux a un écart-type de 0,49 : presque toutes les valeurs sont banales. Or nos écarts sont des marches de ce genre. Deux épreuves.

- **Les pas, au lieu des niveaux.** D'une fin de case à la suivante, on regarde de combien chaque écart a bougé. Si l'écart 6 suivait vraiment les cousins, leurs pas iraient dans le même sens. Or la corrélation des pas n'est que de +0,06 (jumeaux et cousins : +0,02 ; jumeaux et écart 6 : +0,12), à 0,03 près. Du +0,61, il ne reste presque rien.
- **Pile ou face.** On garde les pas de chaque écart, à leur place et avec leur taille, mais on tire leur signe à pile ou face. Les trois marches n'ont alors plus aucun lien. On refait la corrélation des niveaux, 20 000 fois (figure, C). Neuf fois sur dix, elle tombe entre −0,43 et +0,57. Et une valeur aussi forte que 0,61, pour l'un au moins des trois couples, sort une fois sur neuf.

Le +0,61 est donc un mirage. Il ne dit rien des nombres premiers : il dit que nous avons regardé trois marches lentes sur une seule route.

**Mais il reste un vrai lien, plus petit, et on sait le calculer.** Les pas ne sont pas tout à fait indépendants : +0,12 entre jumeaux et écart 6, c'est quatre fois l'erreur type. La raison est simple : deux paires peuvent partager un nombre premier. (7, 11) est une paire de cousins, (5, 11) une paire d'écart 6 ; elles partagent 11, et les trois nombres 5, 7, 11 forment un triplet de la section précédente. Chaque triplet de ce genre ajoute d'un coup une paire à deux comptes. Hardy et Littlewood donnent le nombre de triplets de chaque forme. Ils donnent aussi le nombre de quadruplets, qui dit comment se placent deux paires qui ne partagent rien. En additionnant le tout, on obtient la corrélation prévue entre les comptes de deux écarts dans une fenêtre de largeur L. Aucun paramètre n'est ajusté.

Pour le vérifier, un crible compte les paires des écarts 2, 4, 6, 8, 10 et 12, fenêtre par fenêtre, sur les 10¹¹ nombres qui suivent 10¹² (172 306 993 paires de jumeaux). Pour des fenêtres de largeur 10 000 (il y en a 10 millions) :

| Comptes de… | Corrélation mesurée | Prévue | dont paires qui partagent un nombre premier | dont toutes les autres |
|---|---|---|---|---|
| jumeaux et cousins | +0,1036 | +0,1035 | +0,16 | −0,06 |
| jumeaux et écart 6 | +0,1396 | +0,1398 | +0,22 | −0,08 |
| cousins et écart 6 | +0,1786 | +0,1787 | +0,28 | −0,10 |
| jumeaux et écart 12 | +0,1983 | +0,1978 | +0,31 | −0,11 |

- **L'accord est à la quatrième décimale** (figure, A). Il vaut pour les quinze couples d'écarts et pour les cinq largeurs essayées, de 1 000 à 10 millions. Partout, la différence entre mesure et calcul est celle qu'on attend du hasard de l'échantillon : la somme de ses carrés sur les quinze couples, comptée en erreurs types, va de 6 à 19 selon la largeur, pour 15 attendu. En ajoutant les variances et les nombres premiers eux-mêmes, cela fait 140 comparaisons ; la plus grande différence est de 3,1 erreurs types.
- **La mesure voit jusqu'à un détail d'arpenteur.** Nos fenêtres commencent toujours à un multiple de 10. Pour le nombre 5, cela déplace d'un millième la corrélation attendue dans les fenêtres de 1 000. Tant que le calcul l'ignorait, une des comparaisons s'écartait de quatre erreurs types ; depuis qu'il en tient compte, tout rentre dans l'ordre.
- **L'écart 6 suit bien les cousins un peu plus que les jumeaux** : 0,18 contre 0,14. La raison est le nombre 5. Une paire de cousins et une paire d'écart 6 mises bout à bout donnent trois nombres premiers dont les extrêmes sont distants de 4 + 6 = 10 : (p, p + 4, p + 10) ou (p, p + 6, p + 10). Deux nombres distants de 10 ont le même reste modulo 5. Il y a donc un reste de moins à éviter, et ces triplets sont une fois et demie plus fréquents que les autres. Avec les jumeaux, 2 + 6 = 8 n'offre rien de tel. La même règle désigne le champion du tableau, jumeaux et écart 12 : 12 − 2 = 10 fait jouer 5, et 12 + 2 = 14 fait jouer 7.
- **Mais on est loin de 0,61**, et le lien faiblit quand la fenêtre s'élargit : de 0,19 à 0,13 pour cousins et écart 6 quand L passe de 1 000 à 10 millions. Les paires qui partagent un nombre premier tirent vers le haut. Toutes les autres tirent un peu vers le bas, et elles sont de plus en plus nombreuses. Sur les cases du grand crible, bien plus larges encore, on retrouve le petit reste mesuré plus haut.

**Deux leçons en passant.**

- **Les paires fluctuent moins que le hasard** (figure, B). Dans une fenêtre de 1 000, la variance du compte des jumeaux vaut 0,94 fois sa moyenne ; dans une fenêtre de 10 millions, 0,77 ; sur les cases du grand crible, 0,6 environ. Un tirage au hasard donnerait 1. Les « unités de hasard » que prenaient les sections précédentes étaient donc trop larges, d'un cinquième au moins d'après ce calcul : pour les jumeaux, la taille attendue n'est pas 1,15 mais plutôt 0,9, ou moins. C'est ce qu'on avait mesuré sans l'expliquer : des tailles typiques de 0,44 à 1,04 selon la décade. La section suivante mesure cette unité directement, sur 500 écarts : elle est plus petite encore, de 0,57 à 0,70 pour les jumeaux, et c'est bien ce que donne le calcul poussé jusqu'à la route entière. Les sections précédentes ont été corrigées.
- **Le même calcul, fait pour les nombres premiers eux-mêmes**, redonne un résultat connu de Montgomery et Soundararajan : la variance tombe de 0,70 à 0,37 fois la moyenne (mesuré : 0,70 et 0,37). C'est le contrôle de notre programme.

**Ce que ça ne montre pas.** Rien n'est démontré. Le modèle est une conjecture, celle de Hardy et Littlewood pour trois et quatre nombres premiers ; l'accord, même serré, n'est qu'un contrôle près de 10¹², sur 10¹¹ nombres. Le principe du calcul n'est pas nouveau : Gallagher (1976), puis Montgomery et Soundararajan (2004), l'ont fait pour les nombres premiers. Nous ne l'avons pas vu écrit pour deux écarts différents, mais nous n'avons pas fait le tour de la littérature. À l'échelle des cases du grand crible, nous n'avons que la tendance, pas le calcul ; la section suivante le fait pour ses propres cases, puis jusqu'à la route entière. Et le mirage ne prouve pas qu'il n'existe aucun lien à grande échelle : il dit seulement que +0,61 n'en est pas la preuve. Rien ici ne touche à l'hypothèse de Riemann.

Programmes : [`calculs/liens_des_cases.py`](calculs/liens_des_cases.py) (les pas, le tirage à pile ou face ; sortie dans [`calculs/liens_des_cases.txt`](calculs/liens_des_cases.txt)) ; [`calculs/liens_fenetres.c`](calculs/liens_fenetres.c) (le crible par fenêtres) ; [`calculs/liens_entre_ecarts.py`](calculs/liens_entre_ecarts.py) (le modèle, la mesure, la comparaison ; sortie dans [`calculs/liens_entre_ecarts.txt`](calculs/liens_entre_ecarts.txt)).

## Que vaut un tirage au hasard ? Cinq cents écarts, mesurés ensemble

![En haut, les écarts de 500 comptes de paires, divisés par la taille d'un tirage au hasard : le nuage est bien plus étroit que cette taille, les jumeaux et les cousins y restent, l'écart 6 en sort souvent ; au milieu, le centre du nuage, qui suit la courbe attendue d'après les nombres premiers ; en bas à gauche, la taille typique de chaque écart sur sa route : 0,54 pour les jumeaux, 0,45 pour les cousins, 0,83 pour l'écart 6, pour une médiane de 0,51 ; en bas à droite, l'unité mesurée décade par décade, à côté de celle que prévoient Hardy et Littlewood](unite_de_hasard.png)

La question, laissée par les sections précédentes : elles comparaient l'écart d'un compte de paires à « ce que donnerait un tirage au hasard », et la section sur les liens a montré que cette unité était trop large. De combien ? Trois écarts ne suffisent pas pour le dire. On en suit ici cinq cents.

**La mesure.** Un nouveau crible compte, pour chaque écart pair h de 2 à 1 000, les paires de nombres premiers (q − h, q) jusqu'à 10¹³ : 11 945 967 598 340 paires en tout. À chaque puissance de dix, ses comptes pour les écarts 2, 4 et 6 sont ceux des tables publiées, et son compte des nombres premiers aussi. Pour chaque écart, en 1 400 valeurs de x (200 par décade, de 10⁶ à 10¹³), on retire le compte de Hardy et Littlewood, puis on divise par la racine de ce compte : c'est la taille qu'aurait l'écart si les paires tombaient au hasard avec la densité prévue (un tirage de Poisson). Dans cette unité, un tirage au hasard vaudrait 1, autour de zéro.

- **Le nuage est près de deux fois plus étroit** (figure, A). Sans rien corriger, la taille typique des 500 écarts (la racine de la moyenne des carrés) va de 0,53 à 0,60 selon la décade.
- **Et il n'est pas centré sur zéro.** Sa moyenne est négative : −0,26 entre 10⁶ et 10⁷, −0,13 entre 10¹² et 10¹³. Le compte est en dessous de la formule pour 63 % des points.

**Le centre, c'est l'écart des nombres premiers eux-mêmes** (figure, B). La section sur la musique des jumeaux donnait une formule approchée : l'écart d'une paire contient 2S(h) fois l'écart des nombres premiers, plus un bruit propre à la paire ; S(h) est la constante de Hardy et Littlewood pour l'écart h. Ici les paires sont comptées sans poids, et la formule devient : le centre de l'écart h vaut 2S(h)·M(x), où M(x) est la somme des 1/ln p sur les nombres premiers p ≤ x, moins l'intégrale de dt/ln² t de 2 à x. Le crible relève cette somme en passant. Il n'y a aucun réglage.

- **Mesuré contre attendu.** Le long des 1 400 jalons, le centre du nuage suit le centre attendu avec une pente de 1,03, pour 1 attendu, et une corrélation de 0,76. Ce qui reste, 0,023 en unités de hasard, est de la taille du bruit d'une moyenne sur 500 écarts (0,024).
- **Il a deux parties.** D'abord un retard régulier : c'est le terme des carrés de nombres premiers dans la formule de Riemann, celui qui laisse π(x) sous le logarithme intégral aussi loin qu'on ait regardé. Ensuite une oscillation : la musique des zéros. Calculée avec les 150 premiers zéros du dossier au lieu de la somme sur les nombres premiers, cette oscillation est presque la même (corrélation 0,93).
- **Il est proportionnel à S(h).** En ne gardant que les multiples de 3, ou que les écarts que 3 ne divise pas, la pente divisée par S(h) vaut 2,12 et 2,02, pour 2 attendu.
- **Rien de neuf sur le fond.** C'est l'approximation de Korevaar et te Riele (2010), qu'ils avaient essayée jusqu'à 10¹² sur la moyenne des écarts de 2 à 5 000. On la suit ici une décade plus loin, sur 500 écarts.

**L'unité mesurée.** Une fois le centre retiré, la largeur du nuage donne l'unité qu'on cherchait : la taille typique de l'écart d'un compte de paires.

| De … à … | 10⁶ à 10⁷ | 10⁷ à 10⁸ | 10⁸ à 10⁹ | 10⁹ à 10¹⁰ | 10¹⁰ à 10¹¹ | 10¹¹ à 10¹² | 10¹² à 10¹³ |
|---|---|---|---|---|---|---|---|
| Taille des écarts, sans rien corriger | 0,53 | 0,55 | 0,57 | 0,56 | 0,59 | 0,60 | 0,60 |
| Centre du nuage, mesuré | −0,26 | −0,24 | −0,20 | −0,14 | −0,14 | −0,15 | −0,13 |
| Centre du nuage, attendu | −0,29 | −0,23 | −0,19 | −0,16 | −0,14 | −0,12 | −0,11 |
| **Unité mesurée** : largeur autour du centre attendu | **0,46** | **0,49** | **0,53** | **0,54** | **0,57** | **0,58** | **0,58** |
| L'unité mesurée, à l'échelle n(x) des jumeaux et des cousins | 0,57 | 0,60 | 0,65 | 0,65 | 0,69 | 0,69 | 0,70 |
| L'unité mesurée, à l'échelle n(x) de l'écart 6 | 0,81 | 0,85 | 0,91 | 0,92 | 0,98 | 0,98 | 0,98 |
| Unité prévue d'après Hardy et Littlewood (calculée jusqu'à 10⁷, prolongée au-delà : voir plus bas) | 0,48 | 0,51 | 0,54 | 0,56 | 0,58 | 0,59 | 0,60 |

- **Elle vaut à peu près la moitié d'un tirage au hasard**, et elle grandit lentement : de 0,46 à 0,58 en 7 décades. En x = 10⁷, elle vaut 0,48 : la section « L'analogique et l'à-peu-près », plus bas, avait trouvé 0,49 au même endroit, par un autre calcul.
- **Elle dépend à peine de la sorte d'écart** : 0,55 pour les écarts que ni 3, ni 5, ni 7 ne divise, 0,53 pour les multiples de 3, 0,55 pour les multiples de 30. L'échelle des sections précédentes, la racine de la constante de Hardy et Littlewood, était donc la bonne, à quelques centièmes près ; c'est le facteur qui était faux.
- **Le nuage a la forme d'une cloche.** 31,7 % des points sont à plus d'une unité du centre, 4,5 % à plus de deux, 0,28 % à plus de trois. Une courbe de Gauss donnerait 31,7 %, 4,6 % et 0,27 %.
- **Chaque écart va son chemin, et oublie.** Une fois le centre retiré, la corrélation moyenne entre deux routes est nulle (0,000 à trois décimales). Et l'écart d'une route en x ne dit presque plus rien de son écart en 10x : leur corrélation est de 0,24.
- **Les pas, et la route.** D'un jalon au suivant (une case de 1,16 % de x), la variance du pas vaut 0,58 fois celle d'un tirage au hasard, et 0,52 une fois le centre retiré : c'est le « 0,6 environ » de la section précédente. Sur toute la route, l'unité correspond à une variance plus petite, de 0,21 à 0,34 : les pas se compensent en partie (entre deux pas voisins, la corrélation est de −0,06).

**D'où vient cette moitié ? De Hardy et Littlewood** (figure, D). La section précédente calculait la variance du compte des paires dans une fenêtre étroite, en croyant Hardy et Littlewood pour trois et quatre nombres premiers à la fois. On refait ce calcul pour des fenêtres de plus en plus larges, puis pour la route entière, où la densité des nombres premiers change d'un bout à l'autre. On y ajoute la somme des 1/ln p, pour pouvoir retirer le centre dans le calcul comme dans la mesure. Les écarts sont rangés en deux familles, selon que 3 les divise ou non. Le calcul est fait pour 26 écarts : les jumeaux, les cousins, l'écart 6 et 23 autres, tirés au sort ; la mesure porte sur les 500. Un tirage au hasard donnerait 1 dans toutes les cases.

| Variance du compte, centre retiré | Un pas (b/a = 1,012) | b/a = 1,06 | 1,26 | 1,78 | 3,16 | Toute la route, jusqu'à 10⁶ | Jusqu'à 10⁷ |
|---|---|---|---|---|---|---|---|
| 3 ne divise pas h : mesuré | 0,54 | 0,49 | 0,41 | 0,37 | 0,33 | 0,21 | 0,23 |
| 3 ne divise pas h : prévu | 0,52 | 0,46 | 0,40 | 0,36 | 0,33 | 0,22 | 0,26 |
| 3 divise h : mesuré | 0,51 | 0,42 | 0,35 | 0,29 | 0,29 | 0,20 | 0,24 |
| 3 divise h : prévu | 0,49 | 0,43 | 0,37 | 0,33 | 0,30 | 0,18 | 0,23 |

Les fenêtres partent de x = 3,2 millions. La mesure est connue à 0,01 près dans les meilleures cases, à 0,03 près dans la moins bonne.

- **La conjecture donne la formule du centre.** Dans le calcul, le compte des paires suit la somme des 1/ln p avec une pente qui vaut 2S(h) à 1,3 % près au pire, pour chacun des 26 écarts ; en 10⁷, à 0,14 % près. La formule du centre n'est donc pas une hypothèse de plus : elle sort de Hardy et Littlewood.
- **Elle donne la variance du compte, de la fenêtre la plus étroite à la route entière.** Le programme fait 24 comparaisons de ce genre (le tableau en montre 14) : le calcul et la mesure ne diffèrent jamais de plus de 0,04, et de moins de 0,02 une fois sur deux, pour des valeurs de 0,2 à 0,5.
- **Plus la fenêtre est large, plus les paires sont régulières.** Le « 0,6 » des pas et la « moitié » de la route sont les deux bouts d'une même courbe.
- **À une condition : retirer le centre.** Sans cela, le calcul déraille sur les fenêtres larges. Il donne aux nombres premiers eux-mêmes une variance négative, ce qui n'a pas de sens, et au compte des paires jusqu'à 10⁶ une variance de −0,02 pour les multiples de 3. Ce n'est pas une surprise : pour les nombres premiers, Montgomery et Soundararajan n'emploient ce calcul que pour des fenêtres bien plus étroites que x. Ici, le défaut semble tenir tout entier dans le centre : le centre retiré, le reste s'accorde avec la mesure.

**Où va l'unité ?** Le calcul n'est fait que jusqu'à 10⁷ : au-delà, il lui faudrait trop de mémoire. Mais ses quatre valeurs pour la route (jusqu'à 316 000, 1 million, 3,2 millions et 10 millions) s'alignent sur une droite en 1/ln x, à 0,0002 près : 0,502 − 3,96/ln x pour une famille, 0,507 − 4,49/ln x pour l'autre. On prolonge cette droite : c'est la dernière ligne du premier tableau.

- **Elle retombe sur la mesure** : l'unité prolongée et l'unité mesurée ne diffèrent jamais de plus de 0,03, de 10⁶ à 10¹³.
- **La dernière décade n'était pas connue** quand la droite a été fixée : le crible n'avait pas fini. Elle annonçait 0,60 ; la mesure donne 0,58.
- **Un cinquième point, pour contrôler la droite.** Pour les jumeaux et pour l'écart 6, le calcul a été poussé une demi-décade plus loin, jusqu'à 32 millions ; il y faut 6 Go de mémoire. La droite des quatre premiers points annonçait 0,2851 et 0,2542 ; le calcul donne 0,2847 et 0,2531. La droite tient donc, à un millième près, mais elle est un peu haute. C'est aussi ce que montre le tableau : la mesure est sous la valeur prolongée dans 7 décades sur 7.
- **Si la droite continuait sans fin**, la variance tendrait vers 0,5 environ, la moitié de celle d'un tirage au hasard, et l'unité vers 0,7 : les paires ne deviendraient jamais aussi irrégulières qu'un tirage. C'est un pari, pas un calcul : rien ne dit que la droite continue, ni que le modèle reste bon plus loin.
- **Depuis, le pari est devenu un calcul.** Le programme a été récrit pour ne plus rien garder en mémoire. Il va maintenant jusqu'à 10¹⁰ pour les 26 écarts, et jusqu'à 10¹¹ pour les jumeaux, les cousins et l'écart 6. Et la limite du modèle a été trouvée par un raisonnement : la variance tend vers la moitié de celle d'un tirage, exactement, et l'unité vers 1/√2 = 0,707. La droite était donc un bon pari : de 10⁶ à 10¹³, l'unité qu'elle annonçait ne diffère jamais de plus de 0,001 de celle du nouveau calcul. C'est la section « Où s'arrête l'unité de hasard ? », plus bas.

**Les jumeaux, les cousins et l'écart 6 parmi les 500** (figure, C). Pour chaque écart, on mesure sa taille typique sur toute sa route, autour du centre attendu.

| | Jumeaux | Cousins | Écart 6 | Les 500 écarts |
|---|---|---|---|---|
| Taille typique sur la route, en unités de hasard | 0,54 | 0,45 | 0,83 | médiane 0,51 ; de 0,28 à 1,00 |
| Écarts qui s'agitent moins, sur 500 | 298 | 127 | 489 | |
| Le plus grand écart au centre, en unités mesurées | 3,0 | 2,3 | 3,4 | médiane 2,5 ; de 1,5 à 4,8 |

- **Les jumeaux et les cousins sont des écarts ordinaires** : 298 écarts sur 500 s'agitent moins que les jumeaux, 127 moins que les cousins.
- **L'écart 6 est l'un des plus agités** : 10 écarts sur 500 font plus que lui. Avoir deux fois plus de paires ne l'explique pas : l'unité en tient déjà compte. Mais nous avions choisi trois écarts d'avance, et en trouver un aussi haut placé arrive par hasard 6 fois sur cent : ce n'est pas la preuve qu'il soit à part.

**La barre de 2, relue.** Les sections précédentes lisent l'écart à l'échelle n(x) = D(x)·ln x/√x. À cette échelle, un tirage au hasard vaudrait de 1,19 à 1,25 pour les jumeaux (un peu plus que la racine de leur constante, 1,15), et l'unité mesurée vaut de 0,57 à 0,70 (tableau). En x = 10¹³, la barre de +2 est à 3,0 unités mesurées du centre, celle de −2 à 2,7.

- **Combien d'écarts franchissent leur barre ?** On donne à chaque écart la barre qui correspond à celle des jumeaux : 2 fois la racine de S(h)/S(2). Entre 10⁶ et 10¹³, 126 écarts sur 500 la franchissent à un jalon au moins. Décade par décade : 25, 20, 17, 15, 28, 25 et 35 écarts, soit environ 5 sur cent à chaque décade.
- **Ni les jumeaux ni les cousins n'en font partie** ; l'écart 6, si, à 71 jalons.
- **Ce que cela change pour la phrase audacieuse.** Avec l'ancienne unité, la barre de 2 semblait à 1,7 fois la taille typique. Elle est à trois unités mesurées environ. Si les jumeaux se comportent comme les autres écarts, elle a quelques chances sur cent de tomber à chaque décade : elle tombera sans doute un jour, mais rien ne dit que ce sera à portée de calcul.

**Ce que ça corrige.** Les sections sur la phrase des jumeaux, sur les cousins et sur les liens entre écarts ont été reprises : partout où l'on comparait à la racine de la constante (1,15 pour les jumeaux et les cousins, 1,63 pour l'écart 6), on compare maintenant à l'unité mesurée, à partir du centre attendu. Les comptes, les phrases et les figures de ces sections ne changent pas. Pour les triplets et les quadruplets, la mesure est faite dans la section suivante.

**Ce que ça ne montre pas.** Rien n'est démontré. L'unité est une mesure, de 10⁶ à 10¹³, sur 500 écarts qui ne dépassent pas 1 000 : personne ne sait démontrer que ces écarts ont une taille typique, ni dire où va celle-ci quand x grandit. Le calcul d'après Hardy et Littlewood retrouve l'unité, mais il repose sur une conjecture, employée ici pour des fenêtres bien plus larges que celles où on la croit sûre ; dans cette section il n'est fait que jusqu'à 10⁷, pour 26 écarts, et au-delà ce n'est plus qu'une droite prolongée (il est poussé plus loin dans la section « Où s'arrête l'unité de hasard ? »). Un accord, même serré, n'est pas une démonstration. La formule du centre n'est pas de nous, et nous n'avons pas cherché si ce calcul de l'unité a déjà été fait. Rien ici ne dit qu'il y a une infinité de jumeaux, et rien ne touche à l'hypothèse de Riemann.

Programmes : [`calculs/unite_ecarts.c`](calculs/unite_ecarts.c) (le crible des 500 écarts ; ses sorties : [`calculs/unite_ecarts_paires.txt`](calculs/unite_ecarts_paires.txt) pour les paires, [`calculs/unite_ecarts_premiers.txt`](calculs/unite_ecarts_premiers.txt) pour les nombres premiers) ; [`calculs/unite_de_hasard.py`](calculs/unite_de_hasard.py) (le compte prévu, le centre, l'unité, les rangs, la barre ; sortie dans [`calculs/unite_de_hasard.txt`](calculs/unite_de_hasard.txt)) ; [`calculs/unite_modele.py`](calculs/unite_modele.py) (ce que prévoient Hardy et Littlewood, de la fenêtre étroite à la route entière ; sortie dans [`calculs/unite_modele.txt`](calculs/unite_modele.txt)) ; [`calculs/unite_modele_cinquieme.py`](calculs/unite_modele_cinquieme.py) (le cinquième point ; sortie dans [`calculs/unite_modele_cinquieme.txt`](calculs/unite_modele_cinquieme.txt)) ; [`calculs/unite_ecarts_controle.py`](calculs/unite_ecarts_controle.py) (le crible comparé à un calcul exact indépendant ; sortie dans [`calculs/unite_ecarts_controle.txt`](calculs/unite_ecarts_controle.txt)).

## Et pour trois ou quatre nombres ? L'unité de hasard des triplets et des quadruplets

![En haut, les écarts de 335 comptes de triplets, divisés par la taille d'un tirage au hasard : le nuage occupe les quatre cinquièmes de cette taille, et les deux triplets du dossier y vont et viennent ; au milieu, les 420 quadruplets, dont le nuage est presque aussi large qu'un tirage ; en bas, l'unité mesurée décade par décade pour les paires, les triplets et les quadruplets, à côté de celle que donne le calcul d'après Hardy et Littlewood](unite_des_motifs.png)

La section sur les triplets et les quadruplets comparait leurs écarts à la taille d'un tirage au hasard, sans savoir ce que cette taille vaut vraiment. Pour les paires, elle s'est révélée trop large de près du double. On refait donc la mesure pour trois et quatre nombres, de la même façon.

**La mesure.** Un quatrième crible suit ensemble, jusqu'à 10¹³, tous les triplets qui tiennent dans 60 nombres et tous les quadruplets qui tiennent dans 36 : 335 motifs de triplets, 420 de quadruplets. Un motif est gardé s'il laisse un reste libre modulo 3 ; sinon, l'un de ses nombres est toujours multiple de 3. Le crible compte 644 335 131 744 triplets et 59 953 158 342 quadruplets. Pour les trois motifs du dossier, il retrouve exactement les comptes de la section sur les triplets, et ceux des tables publiées à chaque puissance de dix. Pour chaque motif, on retire le compte de Hardy et Littlewood, puis le centre attendu, et on divise par la racine du compte : un tirage au hasard vaudrait 1.

| Unité mesurée, de … à … | 10⁶ à 10⁷ | 10⁷ à 10⁸ | 10⁸ à 10⁹ | 10⁹ à 10¹⁰ | 10¹⁰ à 10¹¹ | 10¹¹ à 10¹² | 10¹² à 10¹³ |
|---|---|---|---|---|---|---|---|
| Paires (500 écarts) | 0,46 | 0,49 | 0,53 | 0,54 | 0,57 | 0,58 | 0,58 |
| Triplets (335 motifs) | 0,72 | 0,82 | 0,83 | 0,82 | 0,84 | 0,82 | 0,84 |
| Quadruplets (420 motifs) |  | 0,92 | 0,92 | 0,92 | 0,92 | 0,95 | 0,94 |

- **Plus un motif est rare, plus il ressemble à un tirage au hasard** (figure, C) : l'unité vaut en moyenne 0,5 pour les paires, 0,8 pour les triplets, 0,9 pour les quadruplets.
- **Pour les triplets, elle ne monte plus après 10⁷** : entre 0,82 et 0,84. Pour les quadruplets, entre 0,92 et 0,95. Celle des paires, elle, continue de monter.
- **Le nuage a toujours la forme d'une cloche.** À plus de deux unités du centre, on trouve 4,4 % des points pour les triplets et 4,5 % pour les quadruplets ; une courbe de Gauss donnerait 4,6 %.
- **Le centre est trop petit pour être contrôlé.** Le centre attendu vaut 0,08 unité de hasard pour les triplets et 0,04 pour les quadruplets. Or les motifs se ressemblent un peu (deux triplets peuvent avoir une paire en commun), et la moyenne des 335 triplets garde un bruit de 0,10. On retire quand même ce centre, pour faire comme avec les paires ; cela ne change presque rien à l'unité.
- **L'unité dépend peu du motif** : 0,84 pour le tiers des triplets les plus serrés, 0,79 pour le tiers des plus larges.
- **Une route de triplets oublie moins vite qu'une route de paires** : entre son écart en x et son écart en 10x, la corrélation est de 0,36, contre 0,24.

**Les motifs du dossier parmi les autres** (figure, A et B).

| | Triplets (p, p + 2, p + 6) | Triplets (p, p + 4, p + 6) | Quadruplets (p, p + 2, p + 6, p + 8) |
|---|---|---|---|
| Taille typique sur la route, en unités de hasard | 0,98 | 1,18 | 0,77 |
| Motifs qui s'agitent moins | 278 sur 335 | 322 sur 335 | 138 sur 420 |
| Le plus grand écart au centre, en unités mesurées | 2,7 | 3,2 | 2,2 |

La médiane des 335 triplets est 0,76, celle des 420 quadruplets 0,85. Les deux triplets du dossier sont donc parmi les plus agités : 56 et 12 motifs sur 335 font plus qu'eux, et le plus agité atteint 1,39. Mais nous les avions choisis d'avance, et ce sont les deux triplets les plus serrés : ce n'est pas la preuve qu'ils soient à part. Les quadruplets du dossier, eux, sont un peu plus calmes que la médiane.

**Ce que prévoient Hardy et Littlewood.** Le calcul de la section précédente a été récrit pour un motif quelconque ; pour les paires, les deux programmes donnent les mêmes nombres. Il est fait pour 12 triplets et 9 quadruplets (ceux du dossier, et d'autres tirés au sort), et jusqu'à 10⁷ seulement, comme pour les paires.

| Variance du compte, centre retiré, sur la route jusqu'à | 10⁶ | 3,2 millions | 10⁷ |
|---|---|---|---|
| Triplets : mesuré | 0,50 | 0,50 | 0,61 |
| Triplets : prévu | 0,48 | 0,53 | 0,56 |
| Quadruplets : mesuré | 0,76 | 0,82 | 0,84 |
| Quadruplets : prévu | 0,68 | 0,74 | 0,77 |

- **Le calcul donne le bon ordre de grandeur, et le bon classement** : plus de régularité pour les triplets que pour les quadruplets, et pour les paires que pour les triplets. Pour les triplets, il ne s'écarte pas de la mesure de plus de 0,06 ; pour les quadruplets, il est en dessous, de 0,06 à 0,08. La mesure n'est connue ici qu'à 0,05 près.
- **Il donne encore la formule du centre**, à peu près : en 10⁷, la pente vaut 3S à 1 % près au pire pour les triplets, et 4S à 17 % près pour les quadruplets ; l'écart diminue quand x grandit.
- **Mais on ne peut pas le prolonger comme pour les paires.** Pour les paires, les valeurs calculées s'alignaient sur une droite en 1/ln x. Ici elles ne s'alignent plus : pour les triplets (p, p + 2, p + 6) et pour les quadruplets du dossier, un cinquième point, calculé jusqu'à 32 millions, tombe à 0,010 et 0,023 sous la droite des quatre premiers ; pour les jumeaux, à 0,0005.
- **Une indication, quand même.** Les cinq valeurs approchent de leur limite plus vite que celles des paires. Ajustées par a − b/ln^p x, elles donnent p = 2,8 pour ces triplets et 4,1 pour ces quadruplets, et une unité qui tendrait vers 0,85 et 0,95 : à peu près là où la mesure se tient déjà. Pour les jumeaux, le même ajustement donne p = 1,1 et une unité qui tendrait vers 0,71. Avec trois réglages pour cinq points, ce n'est qu'une indication.
- **Depuis : l'indication était trop basse.** Le calcul a été poussé jusqu'à 10¹⁰ pour ces échantillons, et la limite du modèle trouvée par un raisonnement : l'unité tend vers 0,913 pour les triplets et 0,979 pour les quadruplets, pas vers 0,85 et 0,95. Elle y va très lentement (section « Où s'arrête l'unité de hasard ? », juste après).

**Ce que ça corrige.** Dans la section sur les triplets et les quadruplets, la « taille typique du hasard » (1,69 et 2,04) était trop large d'un cinquième pour les triplets, et d'un dixième pour les quadruplets : bien moins que pour les paires. Le tableau de cette section donne maintenant la taille mesurée. Ses comptes, ses phrases et sa figure ne changent pas.

**Ce que ça ne montre pas.** Rien n'est démontré : personne ne sait même s'il y a une infinité de triplets. L'unité est une mesure, jusqu'à 10¹³, sur des motifs qui tiennent dans 60 nombres ou dans 36. Ces motifs ne sont pas indépendants les uns des autres. Le calcul d'après Hardy et Littlewood repose sur une conjecture, et dans cette section il n'est fait que jusqu'à 10⁷, pour une vingtaine de motifs ; ce qu'il suggère pour la suite n'est qu'un ajustement (la section suivante le pousse plus loin). Rien ici ne touche à l'hypothèse de Riemann.

Programmes : [`calculs/unite_motifs.c`](calculs/unite_motifs.c) (le crible des 755 motifs ; ses sorties : [`calculs/unite_motifs_comptes.txt`](calculs/unite_motifs_comptes.txt) et [`calculs/unite_motifs_premiers.txt`](calculs/unite_motifs_premiers.txt)) ; [`calculs/unite_motifs.py`](calculs/unite_motifs.py) (le compte prévu, le centre, l'unité, les rangs ; sortie dans [`calculs/unite_motifs.txt`](calculs/unite_motifs.txt)) ; [`calculs/unite_motifs_modele.py`](calculs/unite_motifs_modele.py) (ce que prévoient Hardy et Littlewood pour un motif quelconque ; sortie dans [`calculs/unite_motifs_modele.txt`](calculs/unite_motifs_modele.txt)) ; [`calculs/unite_motifs_cinquieme.py`](calculs/unite_motifs_cinquieme.py) (le cinquième point, pour les jumeaux, un triplet et un quadruplet ; sortie dans [`calculs/unite_motifs_cinquieme.txt`](calculs/unite_motifs_cinquieme.txt)) ; [`calculs/unite_motifs_controle.py`](calculs/unite_motifs_controle.py) (le crible comparé à un calcul exact indépendant ; sortie dans [`calculs/unite_motifs_controle.txt`](calculs/unite_motifs_controle.txt)).

## Où s'arrête l'unité de hasard ? Le calcul poussé jusqu'à 10¹¹, et une limite

**La question.** Les deux sections précédentes finissaient sur un pari. Pour les paires, le calcul d'après Hardy et Littlewood s'arrêtait à 10⁷ ; au-delà, on prolongeait une droite, qui menait l'unité vers 0,7. Pour les triplets et les quadruplets, il n'y avait même plus de droite : seulement une indication, 0,85 et 0,95. Ici le calcul est récrit pour aller mille fois plus loin, et sa limite est trouvée par un raisonnement.

![L'unité de hasard prévue par Hardy et Littlewood, calculée jusqu'à 10¹⁰ puis prolongée vers sa limite, pour les paires, les triplets et les quadruplets, à côté de l'unité mesurée par les cribles ; l'axe est gradué en 1/ln x, l'infini au bord droit ; les limites sont 0,707, 0,913 et 0,979](unite_limite.png)

**Le calcul, récrit.** L'ancien programme gardait en mémoire un tableau aussi long que la route. Le nouveau ne garde rien. Pour chaque décalage j, jusqu'à 10¹¹, [`calculs/unite_series.c`](calculs/unite_series.c) calcule les séries singulières dont le modèle a besoin, et n'en retient que des sommes par blocs. Il le peut parce qu'une série singulière est un produit de fonctions simples : pour une paire d'écart h, une fonction de j, une de j − h et une de j + h, qu'un crible calcule pour tous les entiers à la suite. [`calculs/unite_limite.py`](calculs/unite_limite.py) ajoute ensuite les poids, qui changent lentement d'un bloc au suivant. C'est le même modèle, sans hypothèse de plus. Trois contrôles :

- sur les 15 routes que l'ancien calcul savait faire (les jumeaux, un triplet et un quadruplet du dossier, de 316 000 à 32 millions), les deux calculs donnent les mêmes nombres, à 0,00001 près ;
- prises une à une, pour 240 décalages, les séries singulières du nouveau programme sont celles du produit direct, au milliardième près ;
- la constante des jumeaux, qu'il recalcule en passant, sort avec seize chiffres justes.

| L'unité prévue, sur la route jusqu'à | 10⁶ | 10⁷ | 10⁸ | 10⁹ | 10¹⁰ | 10¹¹ |
|---|---|---|---|---|---|---|
| Jumeaux | 0,48 | 0,52 | 0,55 | 0,57 | 0,58 | 0,60 |
| Paires : moyenne de 26 écarts | 0,45 | 0,50 | 0,53 | 0,55 | 0,57 |  |
| Triplets (p, p + 2, p + 6) | 0,72 | 0,77 | 0,80 | 0,81 | 0,83 | 0,84 |
| Triplets : moyenne de 12 motifs | 0,70 | 0,75 | 0,78 | 0,80 | 0,82 |  |
| Quadruplets (p, p + 2, p + 6, p + 8) | 0,85 | 0,89 | 0,92 | 0,93 | 0,94 | 0,94 |
| Quadruplets : moyenne de 9 motifs | 0,83 | 0,88 | 0,91 | 0,92 | 0,93 |  |

Le calcul va jusqu'à 10¹¹ pour les motifs du dossier, jusqu'à 10¹⁰ pour les échantillons des sections précédentes. L'unité monte toujours, de moins en moins vite.

Au passage, la formule du centre se vérifie de mieux en mieux. La pente du compte sur les nombres premiers, qu'elle dit égale à k fois S, s'en écartait en 10⁷ de 0,04 % pour les jumeaux, de 1,4 % pour ces triplets et de 17 % pour ces quadruplets. En 10¹¹, l'écart n'est plus que de 0,001 % pour les deux premiers, ce qui est la précision du calcul, et de 0,21 % pour les quadruplets.

**La limite : un raisonnement.** Un tirage au hasard donnerait une variance égale au compte moyen. Le modèle y ajoute un terme pour chaque couple d'exemplaires du motif, décalés de j : la série singulière des deux exemplaires ensemble, moins le carré de celle du motif, fois un poids qui ne dépend presque pas de j. Trois remarques suffisent.

1. Pour un nombre premier p, ce terme est nul en moyenne sur tous les décalages, de 0 à p − 1. C'est ainsi que les séries singulières sont faites.
2. Mais le décalage 0 n'est pas un couple : c'est le motif lui-même, et il est déjà compté dans la moyenne. Or c'est là que la série est la plus grande, puisque les deux exemplaires se confondent. Les autres décalages doivent donc, ensemble, compenser ce que vaut le décalage 0 : pour un seul nombre premier p, à peu près k/p, si le motif a k nombres.
3. Dans la somme sur les décalages jusqu'à J, tous les nombres premiers jusqu'à J comptent, et leurs produits aussi. La somme des k/p, étendue aux produits, vaut (ln J)^k / (k! · S), où S est la série singulière du motif.

Le poids vaut à peu près x / ln^(2k) x, et le compte moyen S · x / ln^k x. Tout compte fait, la variance perd 1/k! du compte moyen :

> **dans le modèle, la variance du compte, divisée par celle d'un tirage au hasard, tend vers 1 − 1/k!** : 1/2 pour les paires, 5/6 pour les triplets, 23/24 pour les quadruplets. L'unité tend vers 0,707, 0,913 et 0,979.

Pour les nombres premiers seuls (k = 1), la même formule donne 0, et c'est un résultat connu. La somme du point 3 est alors celle de Montgomery et Soundararajan, qui revient plus bas dans la section sur l'à-peu-près : −(ln J)/2 pour un seul signe de j. Et la variance qu'ils trouvent pour une fenêtre de largeur H vers N, H · ln(N/H), diminue bien jusqu'à rien quand la fenêtre s'élargit vers toute la route (leur théorème ne va pas jusque-là). Pour k = 2, 3 ou 4, nous n'avons pas trouvé cette limite écrite ailleurs, en deux recherches rapides : cela ne veut pas dire qu'elle soit nouvelle.

**Le raisonnement, contrôlé par le calcul.**

- **La somme du point 3, mesurée.** Le programme en C donne la somme des séries singulières, moins leur moyenne, pour les décalages jusqu'à J. On la lisse (chaque j est pesé par 1 − j/J, ou par son carré), et on l'ajuste par un polynôme en ln J, sans rien imposer. Le coefficient de (ln J)^k doit valoir −1/(2 · k! · S). Selon le lissage et le début de l'ajustement (six façons), on trouve entre 1,000 et 1,001 fois cette valeur pour les jumeaux, entre 0,999 et 1,001 fois pour les cousins, entre 0,999 et 1,001 fois pour l'écart 6. Pour les triplets du dossier, où il y a un coefficient de plus à régler, entre 0,95 et 1,05 fois ; pour les quadruplets, où il y en a deux de plus, entre −2,28 et 1,39 fois : là, l'ajustement ne tranche pas.
- **La variance elle-même.** On l'ajuste par a + b/ln x + c/ln² x sur tous les points calculés, sans rien imposer, puis avec un terme de plus. Pour les paires (jumeaux, cousins, écart 6, moyenne des 26 écarts), la limite a sort entre 0,49 et 0,51 : la moitié, à un ou deux centièmes près. Pour les triplets, elle sort entre 0,74 et 0,92 selon le nombre de termes, pour 0,83 annoncé ; pour les quadruplets, entre 0,69 et 1,12, pour 0,96. Leurs valeurs approchent de la limite par des termes en 1/ln² x et 1/ln³ x encore gros en 10¹¹ : cet ajustement-là ne sait pas lire leur limite. Il ne la contredit pas.
- **Une épreuve.** On impose la limite, on ajuste sans les deux derniers points (32 et 100 milliards), puis on les annonce : pour les jumeaux, les cousins et l'écart 6, à 0,0002 près au pire ; pour les triplets et les quadruplets du dossier, à 0,0042 près.

**À côté de la mesure.** En italique : au-delà de 10¹⁰, la valeur prévue est prolongée par l'ajustement à limite imposée.

| Unité, de … à … | 10⁶ à 10⁷ | 10⁷ à 10⁸ | 10⁸ à 10⁹ | 10⁹ à 10¹⁰ | 10¹⁰ à 10¹¹ | 10¹¹ à 10¹² | 10¹² à 10¹³ |
|---|---|---|---|---|---|---|---|
| Paires : mesurée (500 écarts) | 0,46 | 0,49 | 0,53 | 0,54 | 0,57 | 0,58 | 0,58 |
| Paires : prévue (26 écarts) | 0,48 | 0,51 | 0,54 | 0,56 | *0,58* | *0,59* | *0,60* |
| Triplets : mesurée (335 motifs) | 0,72 | 0,82 | 0,83 | 0,82 | 0,84 | 0,82 | 0,84 |
| Triplets : prévue (12 motifs) | 0,73 | 0,77 | 0,79 | 0,81 | *0,82* | *0,83* | *0,84* |
| Quadruplets : mesurée (420 motifs) |  | 0,92 | 0,92 | 0,92 | 0,92 | 0,95 | 0,94 |
| Quadruplets : prévue (9 motifs) |  | 0,89 | 0,91 | 0,92 | *0,93* | *0,94* | *0,94* |

- **Pour les paires, la mesure reste un peu sous le modèle** : dans 7 décades sur 7, de 0,02 au plus. C'était déjà le cas avec la droite.
- **Pour les triplets et les quadruplets**, la mesure et le modèle ne diffèrent pas de plus de 0,05 et 0,02 ; la mesure est au-dessus du modèle dans 4 décades sur 7 pour les triplets, et dans 4 sur 6 pour les quadruplets. Chaque mesure n'est connue qu'à 0,02 ou 0,03 près.

**Et plus loin ?**

| L'unité prévue en | 10¹³ | 10²⁰ | 10⁵⁰ | 10¹⁰⁰ | à la limite |
|---|---|---|---|---|---|
| Paires | 0,604 | 0,642 | 0,682 | 0,695 | 0,707 |
| Triplets | 0,842 | 0,869 | 0,895 | 0,904 | 0,913 |
| Quadruplets | 0,941 | 0,951 | 0,965 | 0,971 | 0,979 |

- **La limite est très loin.** L'écart à la limite diminue comme 1/ln x. En 10¹³, où s'arrêtent nos cribles, l'unité des paires vaut 0,604 ; en 10¹⁰⁰ elle n'en serait encore qu'à 0,695, pour une limite de 0,707. Aucun crible ne verra l'unité arriver.
- **« Plus un motif est rare, plus il ressemble à un tirage au hasard »** : la phrase de la section précédente a maintenant une forme exacte, 1 − 1/k!. Pour cinq nombres ce serait 119/120, une unité de 0,996.
- **La droite des paires était un bon pari** ; l'indication donnée pour les triplets et les quadruplets (0,85 et 0,95) était trop basse.

**Ce que ça ne montre pas.** Rien n'est démontré. La limite est celle du modèle, pas celle des nombres premiers : le modèle est une conjecture, employée ici pour des décalages aussi grands que la route, bien au-delà de ce qu'on sait. Pour les nombres premiers eux-mêmes, il donne une variance négative. Le raisonnement n'est pas une démonstration non plus : il faudrait borner ce que les trois remarques négligent, comme Montgomery et Soundararajan l'ont fait pour k = 1. Le calcul le contrôle jusqu'à 10¹¹, au millième près pour les paires, à quelques centièmes près pour les triplets, et mal pour les quadruplets. Au-delà de 10¹¹, les tableaux prolongent un ajustement. Et la mesure, pour les paires, reste un peu sous le modèle, sans que nous sachions pourquoi. Rien ici ne dit qu'il y a une infinité de jumeaux, et rien ne touche à l'hypothèse de Riemann.

Programmes : [`calculs/unite_series.c`](calculs/unite_series.c) (les sommes de séries singulières, au fil de l'eau ; deux heures et demie de calcul sur un cœur pour tout refaire ; ses sorties, 20 Mo en binaire, ne sont pas gardées ici) ; [`calculs/unite_limite.py`](calculs/unite_limite.py) (les poids, les contrôles, la limite, la comparaison à la mesure ; sortie dans [`calculs/unite_limite.txt`](calculs/unite_limite.txt) ; les valeurs du modèle qu'il tire des sommes sont gardées dans [`calculs/unite_limite_valeurs.txt`](calculs/unite_limite_valeurs.txt), d'où il sait refaire ses tables).

## Le terme suivant, calculé à la main : la moitié, moins (2γ + ln 4π) / ln x

**La question.** La section précédente donnait la limite du modèle, 1 − 1/k!, et laissait la suite à un ajustement. Ici on calcule le terme suivant : celui qui dit à quelle vitesse on s'approche de la limite.

**Le résultat.** Pour un motif de k nombres, dans le modèle de Hardy et Littlewood :

> variance / moyenne = 1 − 1/k! − B / ln x + …, avec **B = (k·γ + λ) / (k − 1)!** et **λ = ln 2π + la somme, sur les nombres premiers p, de (k − ν) · ln p / (p − 1)**.

γ = 0,5772… est la constante d'Euler. ν est le nombre de restes différents que laissent les k nombres du motif quand on les divise par p. Seuls comptent donc les nombres premiers où deux nombres du motif laissent le même reste : pour les jumeaux, il n'y a que p = 2, et λ = ln 2π + ln 2 = ln 4π.

> **Pour les jumeaux : variance / moyenne = 1/2 − (2γ + ln 4π) / ln x + …, et 2γ + ln 4π = 3,685.**

| Motif | λ | B |
|---|---|---|
| Nombres premiers seuls (k = 1) | 1,838 | 2,415 |
| Jumeaux, cousins | 2,531 | 3,685 |
| Écart 6 | 3,080 | 4,235 |
| Triplets du dossier | 3,773 | 2,753 |
| Quadruplets du dossier | 5,016 | 1,221 |

**D'où cela vient.** On reprend la somme du point 3 de la section précédente, sans rien y jeter. La série d'un couple de motifs décalés de j est un produit de fonctions de j et des j − δ (δ : une différence entre deux nombres du motif), et chacune est une somme sur des diviseurs. Quand on arrête la somme à J, ce sont les grands diviseurs qui manquent. Deux cas donnent un terme en (ln J)^(k − 1) : un grand diviseur de j tout seul, et un grand diviseur de j accompagné d'un petit nombre premier qui divise un j − δ. Pour chaque nombre premier ordinaire, les deux parts s'annulent exactement. Il ne reste que γ, 2π, et les nombres premiers où le motif se replie. La forme du poids fait le reste.

**Trois contrôles.**

- **Pour k = 1, c'est un résultat démontré.** La formule donne B = γ + ln 2π, et pour la somme lissée −ln J + 2 − γ − ln 2π : ce sont exactement la variance H · (ln(N/H) − γ − ln 2π) et la somme de Montgomery et Soundararajan.
- **Les sommes jusqu'à 10¹¹.** On impose le premier coefficient et on mesure le second. Pour les jumeaux, les cousins et l'écart 6, il vaut entre 0,999 et 1,000 fois la valeur annoncée ; pour les triplets du dossier, 1,01 fois ; pour les quadruplets, où le bruit est plus fort, entre 0,93 et 0,99 fois. Avec les deux coefficients imposés, il ne reste pour les paires qu'une constante, à 0,05 près sur six décades, pour une somme qui descend à −147.
- **La variance.** Pour les paires, le B qu'on tire des routes calculées vaut entre 0,99 et 1,03 fois le B annoncé, et la formule à deux termes rejoint le calcul complet :

| Variance / moyenne, route jusqu'à | 10⁶ | 10⁸ | 10¹⁰ | 10¹¹ |
|---|---|---|---|---|
| Jumeaux : la formule à deux termes | 0,233 | 0,300 | 0,340 | 0,354 |
| Jumeaux : le calcul complet | 0,227 | 0,298 | 0,339 | 0,354 |
| Triplets (p, p + 2, p + 6) : la formule à deux termes | 0,634 | 0,684 | 0,714 | 0,725 |
| Triplets (p, p + 2, p + 6) : le calcul complet | 0,520 | 0,632 | 0,683 | 0,700 |
| Quadruplets du dossier : la formule à deux termes | 0,870 | 0,892 | 0,905 | 0,910 |
| Quadruplets du dossier : le calcul complet | 0,718 | 0,840 | 0,877 | 0,887 |

Pour les triplets et les quadruplets, la formule à deux termes est encore loin du calcul complet en 10¹¹ : les termes suivants sont gros, et B ne se lit pas dans les routes. Leur second coefficient n'est contrôlé que par les sommes.

**Ce que ça change.**

- **On sait pourquoi la limite est si loin.** Pour les jumeaux, l'unité est la racine de 1/2 − 3,685 / ln x. Pour être à 0,01 de sa limite 0,707, il faut à peu près ln x = 260 : x = 10¹¹³.
- **Les tableaux de la section précédente tiennent** : avec la limite et B imposés, l'unité prévue des paires en 10¹³, 10²⁰ et 10¹⁰⁰ reste 0,604, 0,642 et 0,695.
- **Une famille de constantes.** Pour les nombres premiers seuls, γ + ln 2π ; pour les jumeaux, 2γ + ln 4π. La première est connue (Montgomery et Soundararajan, 2004) ; nous n'avons pas trouvé la seconde écrite ailleurs, sans avoir cherché longtemps.

**Ce que ça ne montre pas.** Ce calcul n'est pas une démonstration : on y échange des sommes sans le justifier, et on y néglige les cas où deux diviseurs sont grands à la fois. Les contrôles le confirment au millième pour les paires, au centième pour les triplets, à quelques centièmes pour les quadruplets. Et tout se passe à l'intérieur du modèle, qui est une conjecture : rien ne dit que les vrais nombres premiers s'approchent de la limite à cette vitesse. La section suivante montre même un cas où le modèle se trompe sur ce terme.

Programme : [`calculs/unite_suite.py`](calculs/unite_suite.py) (λ, les deux coefficients, les contrôles ; sortie dans [`calculs/unite_suite.txt`](calculs/unite_suite.txt)).

## Le barreau du bas : les nombres premiers seuls, et l'hypothèse démontrée

**La question.** La formule 1 − 1/k! donne 0 pour k = 1 : les nombres premiers eux-mêmes, comptés sur toute la route, n'auraient presque rien d'un tirage au hasard. Pour ce barreau-là, on n'a pas besoin d'un modèle : c'est l'hypothèse de Riemann qui répond. Et depuis le 20 novembre 2026 il en existe une démonstration formelle, vérifiée par ordinateur (section « Gödel », et section suivante). On s'en sert ici comme d'un théorème, en le disant.

![L'unité de hasard mesurée et attendue pour les nombres premiers seuls, les paires, les triplets et les quadruplets ; l'axe est gradué en 1/ln x, l'infini au bord droit ; les limites sont 0, 0,707, 0,913 et 0,979](unite_echelle.png)

**Ce que dit l'hypothèse.** Posons y(x) = (π(x) − li(x)) · ln x / √x. Si tous les zéros sont sur la droite :

- y(x) tourne autour de −(1 + 2/ln x + …) : c'est le biais de Tchebychev, π(x) est le plus souvent sous li(x) ;
- autour de ce biais, y(x) est la somme des ondes des zéros, et son carré vaut en moyenne 2 + γ − ln 4π = 0,0462 (Cramér, 1922, si les zéros sont simples) ;
- | π(x) − li(x) | reste sous √x · ln x / (8π) dès que x dépasse 2 657 (Schoenfeld, 1976 ; la borne jumelle, pour ψ(x), a été vérifiée en Lean le 26 novembre à partir de la démonstration, d'après la page du MIT).

L'unité de hasard des nombres premiers seuls vaut donc à peu près la racine de 1,05 / ln x. Elle tend vers zéro.

**La mesure.** Nos cribles ont compté les nombres premiers à 1 601 jalons, de 10⁵ à 10¹³.

| Unité, de … à … | 10⁵ à 10⁶ | 10⁶ à 10⁷ | 10⁷ à 10⁸ | 10⁸ à 10⁹ | 10⁹ à 10¹⁰ | 10¹⁰ à 10¹¹ | 10¹¹ à 10¹² | 10¹² à 10¹³ |
|---|---|---|---|---|---|---|---|---|
| Nombres premiers seuls : mesurée | 0,39 | 0,33 | 0,30 | 0,26 | 0,24 | 0,23 | 0,22 | 0,20 |
| D'après l'hypothèse de Riemann | 0,34 | 0,30 | 0,28 | 0,25 | 0,24 | 0,22 | 0,21 | 0,20 |

- **L'unité tombe, et de mieux en mieux comme annoncé** : 0,39 contre 0,34 dans la première décade, 0,204 contre 0,202 dans la dernière.
- **Le biais et les ondes.** y(x) vaut −1,21 en moyenne, pour un biais annoncé de −1,14. Une fois le biais retiré, le carré moyen du reste est 0,054, pour 0,046 annoncé, et ce reste suit l'onde des 150 premiers zéros (corrélation 0,91).
- **La borne de Schoenfeld** n'est jamais approchée : | π(x) − li(x) | en vaut au plus 35 %, et 3 % en 10¹³.

**Le modèle se trompe ici.** Pour k = 1, la formule de la section précédente donne variance / moyenne = −(γ + ln 2π) / ln x = −2,415 / ln x : une variance négative, ce qui est impossible. L'hypothèse de Riemann donne le vrai terme, +1,05 / ln x. La limite est la même, zéro ; l'ordre de grandeur aussi ; le terme suivant, non. C'est le seul barreau où le modèle peut être comparé à un théorème, et il y perd. Ce n'est qu'une demi-surprise : à notre connaissance, Montgomery et Soundararajan ne conjecturent leur formule que pour des fenêtres bien plus courtes que la route entière. Pour les paires, la mesure reste un peu sous le modèle : nous ne savons pas si c'est le même défaut.

**L'échelle complète.**

| Motif | Limite de l'unité | Ce qui la porte |
|---|---|---|
| Nombres premiers seuls | 0 | L'hypothèse de Riemann : démonstration formelle de novembre 2026, vérifiée par ordinateur (ici aussi), pas encore relue |
| Paires | 0,707 | Le modèle de Hardy et Littlewood : une conjecture |
| Triplets | 0,913 | La même conjecture |
| Quadruplets | 0,979 | La même conjecture |

**Ce que ça ne montre pas.** Nous n'avons pas lu la démonstration de novembre ; nous avons seulement fait revérifier sa version courte par notre machine, les 18 et 19 décembre (plus bas). Si elle tombait, le barreau du bas redeviendrait une conjecture, très bien vérifiée par le calcul. La valeur 0,046 suppose que tous les zéros sont simples, ce qu'on ne sait pas (on le sait pour deux tiers d'entre eux depuis août 2026). Et notre mesure compare des comptes à des formules : elle ne démontre rien, ni pour Riemann, ni pour les jumeaux.

Programme : [`calculs/unite_premiers.py`](calculs/unite_premiers.py) (sortie dans [`calculs/unite_premiers.txt`](calculs/unite_premiers.txt)).

## « Sers-toi de la démonstration, et démontrons-la » : le critère à sens unique, regardé de près

**La demande** (17 décembre 2026) : utiliser la découverte de novembre pour démontrer l'hypothèse nous-mêmes. La réponse honnête tient en trois phrases. La démonstration existe, et ce dossier n'y est pour rien. Nous ne pouvons pas la refaire : même raccourcie, elle fait 113 000 lignes écrites pour une machine. Mais on peut s'en servir (la section précédente), on peut la faire revérifier chez soi (c'est fait depuis : la section suivante), et on peut regarder de près ce qu'un humain sait déjà en lire : c'est ce qui suit.

**Où en est la lecture, au 17 décembre.** D'après les pages citées en sources, que nous n'avons lues que par des résumés :

- **Les machines.** Les contrôles tiennent toujours : cinq énoncés (l'hypothèse pour ζ, et pour toutes les fonctions L de Dirichlet), les trois axiomes ordinaires, plusieurs vérificateurs indépendants. Les pages de vérification du MIT disent elles-mêmes ce que cela établit : les énoncés découlent des axiomes d'après ces vérificateurs. Cela ne dit pas qu'un mathématicien a lu ou compris l'argument.
- **Les humains.** Des exposés paraissent : celui de William Banks (une quarantaine de pages), l'esquisse de Michael Rubinstein, une note de six pages d'Olga Holtz, écrite avec une IA, qui laisse à Lean la majoration arithmétique et le dit. Personne ne dit encore avoir lu la démonstration en entier.
- **Le prix.** L'institut Clay a répété le 4 décembre qu'il attendrait deux ans et une publication.
- **La suite.** Une seconde démonstration, plus courte, est annoncée le 8 décembre (seuls ses énoncés sont publiés). OpenAI en revendique une le 12 décembre pour d'autres fonctions, les fonctions zêta de Dedekind ; aucune vérification indépendante n'en était connue ce jour-là.
- **Les jumeaux.** L'hypothèse de Riemann, même généralisée, n'entraîne pas la conjecture des nombres premiers jumeaux : celle-ci reste ouverte.

**Ce qu'un particulier peut faire : la revérifier.** D'après la page du MIT sur la version courte, celle-ci (794 fichiers, 113 000 lignes, dont 76 000 de code) a été revérifiée en 2 h 30 environ sur un ordinateur de bureau à 16 cœurs et 128 Go de mémoire ; l'un des vérificateurs indépendants, seul, demande 28 minutes et 7 Go. La version d'origine, elle, demande une centaine de gigaoctets. Le 17 décembre, nous ne l'avions pas fait. C'est fait depuis, sur un PC de 16 Go : voir la section suivante. C'est une vérification de plus, pas une lecture.

**Le chaînon lisible.** C'est l'étape 1 du plan de la section « Gödel » : « de la droite aux nombres premiers ». La note de six pages lui donne une forme précise. On fixe Q = 18 480, et un nombre premier d qui laisse le reste 9 239 quand on le divise par Q. On ne garde que les nombres premiers p qui laissent le reste 1 modulo Q et qui ne sont pas des carrés modulo d, chacun avec le poids 2 ln p (et quelques puissances de nombres premiers). Leur somme, pesée par 1/p − 1/y, vaut à peu près ln y / 3 840, plus une constante. On appelle R(y) ce qui reste.

> **Le critère.** Si, pour chaque d permis, R(y) ne dépasse pas une quantité à peine plus grande que C / √y, d'un seul côté et en moyenne sur les quatrièmes puissances y = j⁴, alors l'hypothèse de Riemann est vraie.

Un seul côté suffit, et c'est un théorème de Landau (1905) qui le permet. Avec une majoration d'un seul côté, on fabrique une fonction qui ne change pas de signe. L'intégrale d'une telle fonction ne peut cesser d'exister qu'en un point de l'axe réel. Or un zéro hors de la droite critique la ferait cesser d'exister ailleurs, plus à droite, hors de l'axe réel : c'est impossible. Tout le reste de la démonstration, les 113 000 lignes, sert à établir la majoration.

**Ce que nous avons calculé.** La grandeur R(y), pour le plus petit d permis (9 239 lui-même), jusqu'à 10¹⁵ : 3 885 980 403 termes. La constante de R n'est pas calculée à part : elle est réglée sur la dernière décade. Une erreur sur elle est multipliée par √y : les deux dernières décades ne testent donc rien, et on lit le résultat de 10³ à 10¹³. *Depuis :* elle est calculée, et toute la route se lit (« La constante de l'erreur, calculée à part »).

![La somme sur les nombres premiers que majore la démonstration : √y · R(y) reste dans une bande de 10³ à 10¹³, et les sommes du critère divisées par T² restent bornées](critere.png)

- **√y · R(y) reste dans une bande**, entre −0,01 et +0,25, de 10³ à 10¹³, pendant que √y est multiplié par 100 000. Un zéro de partie réelle 0,6 y ajouterait une onde 10 fois plus haute à la fin qu'au début.
- **Sans aucun réglage**, la différence entre la somme en y et la somme deux décades plus haut, multipliée par √y, reste entre −0,02 et +0,24 sur le même trajet.
- **Les sommes du critère**, divisées par T², restent entre +0,03 et +0,44 pour T jusqu'à 1 778. Le critère demande seulement qu'elles ne grandissent pas plus vite qu'une puissance de T à peine supérieure à 2 : la marge est large.

**Ce que ça ne montre pas.** Rien, au sens d'une démonstration : un calcul fini ne majore pas une somme pour tous les y, et c'est exactement ce que Lean a vérifié et que notre calcul ne refait pas. La constante de R(y) n'est pas calculée à part : seule la forme de R est testée, et le réglage laisse une incertitude de quelques centièmes en 10¹³. *Depuis :* elle l'est. Un seul d est regardé, quand le critère les demande tous ; quatre autres l'ont été depuis (section « L'erreur que la preuve majore »). Le critère est recopié d'une note que nous n'avons lue que par un résumé ; si nous l'avons mal transcrit, le calcul reste un test de l'hypothèse généralisée pour cette famille de nombres premiers, pas un test de la démonstration. Depuis, ses paramètres (18 480, et d ≡ 9 239) ont été retrouvés dans l'énoncé de Lean (section « Le fond et le neuf »), puis la définition de la somme elle-même : c'est bien notre R(y), et Lean la majore point par point, pas en moyenne (section « L'erreur que la preuve majore »). Notre dossier ne démontre toujours pas l'hypothèse de Riemann : il regarde, avec ses propres cribles, la grandeur que la démonstration tient.

Programmes : [`calculs/critere_premiers.c`](calculs/critere_premiers.c) (le crible ; sortie dans [`calculs/critere_premiers.txt`](calculs/critere_premiers.txt)) ; [`calculs/critere.py`](calculs/critere.py) (sortie dans [`calculs/critere.txt`](calculs/critere.txt)).

## La démonstration, revérifiée sur notre machine

**La question.** La section précédente disait qu'un particulier peut faire revérifier la démonstration chez lui. Est-ce vrai sur un ordinateur ordinaire ? Nous l'avons fait les 18 et 19 décembre 2026, sur le PC où ce dossier est tenu : 8 cœurs, 16 fils, 15,5 Gio de mémoire.

**Ce qui a été fait.** Claude Code a suivi une marche à suivre écrite pour cela. Tout a tourné dans un conteneur : réseau coupé pendant les calculs, aucun dossier personnel visible, mémoire plafonnée. Quatre temps :

1. Récupérer la version courte, et comparer ses empreintes à celles que publie la page du MIT.
2. Lire les cinq énoncés.
3. Faire reconstruire la démonstration par Lean, puis lister les axiomes dont elle dépend.
4. Lancer le contrôle officiel : il reconstruit tout dans son propre bac à sable, compare les énoncés à un fichier témoin, contrôle les axiomes, exporte la preuve, et la fait relire par le noyau de Lean et par quatre autres vérificateurs (nanoda, lean4lean, con-leche, con-ron).

**Le résultat : tout ce qui a été comparé concorde.**

| Quoi | Attendu (page du MIT) | Obtenu ici |
|---|---|---|
| Version du dépôt, et empreinte de son archive | publiées | identiques |
| Versions de Lean et de Mathlib | fixées par le dépôt | identiques |
| Taille de la version courte | 794 fichiers, 112 827 lignes | 794 fichiers, 112 827 lignes |
| Construction | 9 843 tâches, sans erreur | 9 843 tâches, sans erreur |
| Axiomes des cinq théorèmes | les trois axiomes ordinaires de Lean | les mêmes trois, et rien d'autre |
| Contrôle officiel | solution acceptée | solution acceptée |
| Déclarations relues par lean4lean | 204 580 | 204 580 |
| Déclarations relues par con-leche et par con-ron | 204 583 | 204 583 |
| Empreintes des deux exports | publiées | non comparées : le contrôle efface ces fichiers |

**Les cinq énoncés, en clair.** Voici ce que la machine a accepté, phrase par phrase. Le texte exact, en langage Lean, est recopié dans le rapport. *Depuis :* le dossier a écrit trois phrases de plus sur les zéros de ζ, qui redisent le deuxième énoncé, et Lean les a acceptées (« Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte »).

1. **L'hypothèse de Riemann**, telle que la définit Mathlib, la bibliothèque mathématique de Lean.
2. **La même, écrite en toutes lettres dans le dépôt.** Pour tout nombre complexe s : si ζ(s) = 0, si s n'est pas l'un des zéros triviaux −2, −4, −6… et si s ≠ 1, alors la partie réelle de s vaut 1/2.
3. **Rien à droite de la droite.** Pour tout module N, tout caractère de Dirichlet χ de ce module et tout s de partie réelle supérieure à 1/2 : L(χ, s) n'est pas nul. Un seul cas est écarté : le caractère trivial en s = 1.
4. **Les zéros sont sur la droite.** Pour les mêmes N et χ : si L(χ, s) = 0 et si la partie réelle de s est strictement entre 0 et 1, alors elle vaut 1/2.
5. **La même chose pour les caractères primitifs.**

Quatre remarques de lecture :

- **Pourquoi écarter s = 1.** En Lean, une fonction a une valeur partout, même là où les mathématiciens disent qu'elle n'existe pas. En s = 1, ζ a un pôle : l'énoncé met ce point de côté.
- **Les énoncés 1 et 2 sont le même.** Le deuxième théorème est démontré en donnant simplement le premier. Lean a donc accepté que la définition de Mathlib et la phrase écrite dans le dépôt disent la même chose.
- **Tout repose sur un seul théorème.** L'énoncé 3 est un théorème du dépôt, nommé « New.grh ». Les quatre autres s'en déduisent, chacun par une ligne qui appelle un autre résultat du dépôt. C'est donc l'hypothèse généralisée qui est démontrée, pour les fonctions L de Dirichlet ; celle de Riemann en est le cas du module 1.
- **Ce que les énoncés ne couvrent pas.** Ils ne parlent que de ζ et des fonctions L de Dirichlet : pas des autres familles, comme les fonctions zêta de Dedekind.

**Ce que l'essai apprend.**

- **Un PC de 16 Go a suffi.** Les pages que nous avions lues ne donnaient pas la mémoire nécessaire : leurs machines avaient 128 Go ou davantage, ou des plafonds de 48 et 72 Gio. Ici, la construction s'est terminée sous un plafond de 9 Go, et le contrôle officiel complet sous un plafond de 10 Go, en 2 h 12.
- **À condition de ne pas lancer tous les fils.** Avec les 16 fils, la construction a fait manquer de mémoire toute la machine : le système l'a arrêtée au bout de près de sept heures, à la tâche 9 690 sur 9 843. Avec 8 fils, elle a fini le reste en 39 minutes.
- **Le bac à sable du contrôle officiel n'a pas démarré dans notre conteneur.** Il a fallu assouplir trois réglages du conteneur, dont le filtre des appels au noyau : c'est l'auteur du dossier qui l'a décidé. Le réseau est resté coupé, les dossiers personnels invisibles, la mémoire plafonnée.
- **La place sur le disque** : 18 Go.

**Ce que ça ne montre pas.**

- **Ce n'est pas une lecture.** Nous savons que ces programmes acceptent la preuve. Nous ne savons pas pourquoi elle est vraie : nous n'en avons lu que les cinq énoncés et les cinq lignes qui les démontrent à partir du reste.
- **Ce n'est pas un contrôle d'une autre nature.** Même version, mêmes vérificateurs que sur la page du MIT : c'est une machine de plus. Une erreur commune à ces programmes, ou dans la façon dont les énoncés sont écrits, passerait ici comme là-bas.
- **Les définitions ne sont pas relues.** Les cinq phrases s'appuient sur les définitions de Mathlib : ζ, les caractères, les fonctions L. Qu'elles disent bien ce que disent les mathématiciens, nous ne l'avions pas vérifié ce jour-là ; nous les avons lues depuis, en amateurs (section suivante). La page du MIT note aussi que cette version s'appuie sur une Mathlib plus récente que celle de la démonstration d'origine, sans que l'équivalence des deux ait été contrôlée.
- **Mathlib n'a pas été reconstruite ici** : elle vient du cache officiel, comme sur la page du MIT.
- **Deux comparaisons manquent** : les empreintes des exports, et le compte des lignes de code. Depuis, les lignes de code ont été recomptées : 76 149, exactement le chiffre publié (section « Le fond et le neuf »). Il manque toujours les empreintes des exports.
- **Une seule version est contrôlée** : la version courte du 25 novembre, pas la démonstration d'origine et ses 17 millions de lignes.

Ce dossier ne démontre toujours pas l'hypothèse de Riemann : il a fait tourner chez lui la vérification d'un travail qui n'est pas le sien.

Fichiers : [`verification/rapport_verification_grh.md`](verification/rapport_verification_grh.md) (le rapport complet : machine, commandes, sorties, écarts) ; [`verification/verifier_grh_pour_claude_code.md`](verification/verifier_grh_pour_claude_code.md) (la marche à suivre, avec ce que l'essai y corrige).

## Ce que disent les mots des énoncés : les définitions de Mathlib

**La question.** La machine a accepté cinq énoncés. Mais ils parlent de ζ, de caractères et de fonctions L, et ces mots sont définis ailleurs : dans Mathlib, la bibliothèque mathématique de Lean. Tant qu'on n'a pas lu ces définitions, on sait que Lean accepte les énoncés, pas ce qu'ils disent. Le 19 décembre 2026, Claude Code les a extraites sur notre machine, réseau coupé, depuis le volume de la vérification, sans rien télécharger.

**Les pièges, un par un.** Lean a des habitudes qui trompent. Sept ont été contrôlés, chacun avec la réponse de Lean pour preuve :

| Le piège | Ce que Lean répond |
|---|---|
| Le « 1/2 » pourrait être une division d'entiers, qui vaut 0 en Lean | C'est un nombre réel : un demi |
| Les zéros triviaux pourraient être mal écrits | Pour n = 0, 1, 2, la formule donne bien −2, −4, −6 |
| En s = 1, ζ n'existe pas, mais en Lean toute fonction a une valeur partout | Mathlib lui donne la valeur (γ − ln 4π) / 2, et l'énoncé écarte ce point |
| Le module N pourrait valoir 0 | L'énoncé demande N différent de 0 |
| Le caractère noté « 1 » | Il vaut 1 sur les éléments inversibles et 0 ailleurs : c'est le caractère trivial |
| La partie réelle | C'est bien celle des nombres complexes |
| La bande critique | Les deux inégalités sont strictes : 0 < Re s < 1 |

Une curiosité : la constante du barreau du bas, 2 + γ − ln 4π, vaut exactement 2 plus deux fois la valeur que Mathlib donne à ζ en s = 1.

**Les définitions, à la source.**

- **L'hypothèse de Riemann.** La définition de Mathlib est, mot pour mot, la phrase écrite dans le dépôt de la démonstration. Lean accepte que les deux sont égales, sans calcul. Le commentaire de Mathlib dit, en substance, que fabriquer un objet de ce type vaut un million de dollars.
- **ζ.** Elle n'est pas définie par sa série. C'est une construction longue : une fonction zêta de Hurwitz, complétée, puis divisée par un facteur gamma, avec une valeur fixée à la main en s = 0. On ne la reconnaît pas à sa formule.
- **Un caractère de Dirichlet de module N.** Une fonction multiplicative sur les entiers modulo N, nulle sur les éléments non inversibles.
- **La fonction L.** Une combinaison de fonctions zêta de Hurwitz. Ce n'est pas la série : en Lean, la série vaut 0 par convention là où elle ne converge pas, et un énoncé écrit avec elle serait faux d'office. Les cinq énoncés emploient bien la fonction prolongée.
- **Primitif.** Le conducteur d'un caractère est le plus petit module par lequel il passe ; le caractère est primitif quand ce conducteur est son module.

**La carte d'identité.** Une définition longue se reconnaît à ce qu'on démontre sur elle. Mathlib démontre treize théorèmes sur ces objets. Lean les vérifie à partir des trois mêmes axiomes, et aucun ne vient du dépôt de la démonstration.

| Ce que Mathlib démontre | Pour ζ | Pour les fonctions L |
|---|---|---|
| Pour Re s > 1, c'est la série | la somme des 1/n^s | la somme des χ(n)/n^s |
| Elle est dérivable (au sens complexe) partout, sauf au pôle | sauf en s = 1 | sauf en s = 1 pour le caractère trivial |
| Pas de zéro pour Re s ≥ 1 | oui | oui |
| L'équation fonctionnelle | oui | oui, pour un caractère primitif |
| Le reste | résidu 1 en s = 1 ; zéros triviaux ; ζ(0) = −1/2 ; ζ(2) = π²/6 | pour le module 1, la fonction L est ζ |

Les deux premières lignes suffisent. Une seule fonction vaut la série pour Re s > 1 et reste dérivable partout sauf en 1 : c'est le prolongement analytique. Le ζ de Mathlib est donc le ζ des mathématiciens, et de même pour les fonctions L.

**La taille du socle.** Combien de déclarations faut-il croire pour croire que l'énoncé dit ce qu'on pense ? On part de l'énoncé et on ramasse tout ce qu'il atteint : le corps des définitions, mais seulement l'énoncé des théorèmes, puisque leurs preuves sont vérifiées par le noyau.

| Point de départ | Déclarations atteintes | Dont définitions | Dont théorèmes (énoncé seul) |
|---|---|---|---|
| Un nombre complexe | 874 | 427 | 182 |
| L'hypothèse de Riemann | 5 024 | 2 128 | 2 088 |
| L'énoncé pour les fonctions L | 5 260 | 2 201 | 2 243 |

- **Parler d'un nombre complexe demande déjà 874 déclarations. Parler de ζ en demande 5 024.** C'est le prix de la construction longue : de l'analyse, de la topologie, de la théorie de la mesure (424, 318 et 380 déclarations).
- **La théorie des nombres n'en fournit que 31.** Presque tout le socle est fait de mathématiques générales, relues et employées par beaucoup de monde.
- **L'énoncé n'atteint que deux des trois axiomes.** Le troisième ne sert que dans des preuves.
- **Personne ne relit 5 024 déclarations.** La carte d'identité est le raccourci : croire deux théorèmes vérifiés, au lieu de relire la construction. Il reste à croire les mots de ces deux théorèmes (somme infinie, dérivable, puissance complexe), bien plus courants.

**Ce que ça ne montre pas.**

- **C'est une lecture d'amateur.** Aucun mathématicien n'a relu ces définitions pour nous. Les communautés de Lean et de Mathlib, elles, ont certifié l'énoncé dès le 21 novembre.
- **La carte d'identité est une liste que nous avons choisie.** Un spécialiste en demanderait peut-être une autre.
- **Le compte du socle dépend de la règle.** Une autre règle donnerait un autre nombre.
- **Tout cela porte sur l'énoncé.** Sur la preuve, rien de neuf.

Fichiers : [`verification/definitions_mathlib.md`](verification/definitions_mathlib.md) (le rapport complet : sorties de Lean, extraits de Mathlib, programme du socle) ; [`verification/lire_les_definitions_pour_claude_code.md`](verification/lire_les_definitions_pour_claude_code.md) (la marche à suivre).

## Pourquoi personne n'y est arrivé seul, et peut-on faire plus court ?

**Les questions** (19 décembre 2026). Pourquoi aucun humain seul n'a-t-il démontré l'hypothèse ? Pourrait-on la démontrer plus simplement, en moins de pages ? Et ce dossier peut-il y servir ? Ce qui suit résume des pages lues les 17 et 19 décembre, à travers un outil qui les résume. La démonstration elle-même, nous ne l'avons pas lue.

**Pourquoi personne seul.** Personne ne voyait de chemin, et le chemin trouvé traverse quatre spécialités que presque personne ne possède ensemble.

- **Pas de piste.** En octobre 2026, Terence Tao estimait encore que des méthodes aidées par l'IA pourraient mettre jusqu'à 2050. Le cas voisin, celui des courbes sur les corps finis, était démontré depuis les années 1940 (Weil), puis de façon élémentaire (Stepanov, 1969). Mais la méthode de Stepanov a besoin d'une « multiplicité », difficile à trouver pour les entiers ordinaires.
- **L'idée qui débloque** est celle de l'étape 6 du plan de la section « Gödel » : une chaîne d'environ √x relèvements thêta tient lieu de multiplicité. D'après Alpöge, c'est Claude qui a proposé cette longueur.
- **Les pièces existaient.** Une étude de 58 étapes de la preuve trouve, pour chacune, une technique publiée avant ; pour 48, un argument antérieur fait tout le travail. Ce qui est neuf, c'est l'assemblage. La même étude précise qu'elle ne reconstitue pas la preuve entière à partir de l'histoire.
- **Elles viennent de quatre spécialités.** La théorie analytique des nombres (formule explicite, critère de Landau), l'approximation diophantienne (méthode de Stepanov, lemme de Siegel), les formes automorphes (relèvements thêta sur des groupes unitaires), la géométrie arithmétique (représentations galoisiennes, groupes de Selmer). Le rangement en quatre est le nôtre. Alpöge dit lui-même ne pas maîtriser la troisième. Le journal de notre propre vérification montre la même dispersion : des modules nommés Weil, Shimura, GaloisRep, Selmer, ClassField.
- **Tout doit tenir ensemble.** Chaque estimation doit valoir pour le même objet auxiliaire, le même corps, la même échelle ; sinon l'assemblage échoue.
- **La machine a servi de filet.** Six semaines séparent le premier ingrédient (6 octobre) du résultat (16 novembre). Lean vérifiait chaque pas, ce qui permet d'avancer dans une théorie qu'on ne maîtrise pas : cette phrase est notre lecture, pas un fait établi.

Trois réserves. Ce n'est pas la machine seule non plus : Alpöge a choisi la direction, et visait ce but depuis ses études. Un humain dit y être arrivé seul : Alessandro Masullo (Stanford) a mis en ligne le même 20 novembre un manuscrit de 940 pages, écrit sans IA après douze ans de travail ; des problèmes y ont été trouvés, et il est en révision profonde. Enfin, qu'aucun humain n'ait réussi ne prouve pas qu'aucun ne le pouvait.

**Peut-on faire plus court ?** Plus court, c'est acquis. Plus simple, personne ne le sait.

- **La version pour machine** est passée de 17,4 millions de lignes à 112 827 en cinq jours : environ 150 fois moins. Le chiffre de « 250 000 pages », repris partout, était une plaisanterie, d'après Alpöge lui-même.
- **Deux tiers de cette version sont du fond.** Un article y compte environ 48 000 lignes de code, sur 71 000, qui redémontrent des résultats déjà publiés. Notre propre compte, fait depuis, donne 51 280 sur 76 149, et 24 850 pour l'argument neuf (section suivante). Un article écrit par un humain citerait ce fond au lieu de le refaire.
- **Des textes pour humains existent déjà.** Aucun n'est à la fois complet et relu par un expert :

| Texte | Longueur | État |
|---|---|---|
| Le livre « rh-lean-roadmap » | 482 pages, plus 655 d'annexe | écrit par des IA ; aucun expert ne l'a relu ; des lemmes profonds en esquisse |
| Le guide de M. Rubinstein pour ζ | 265 pages | brouillon ; ramène l'inégalité centrale à treize hypothèses, non démontrées |
| Le texte de Zhou, Terzopoulos et Wu | 164 pages | compression par IA, chaque théorème reconstruit en Lean ; le fond est cité |
| Le plan de M. Rubinstein pour la version courte | 61 pages | guide d'étude ; les trois théorèmes centraux sont énoncés, pas démontrés |
| L'exposé de W. Banks | une quarantaine de pages | ne se présente pas comme complet |
| La note d'O. Holtz | 6 pages | le premier maillon seulement |

- **Ce qui ne rétrécit pas tout seul.** L'argument repose sur trois théorèmes centraux et sur une chaîne de treize à seize étapes. Raccourcir vraiment, c'est simplifier ces trois théorèmes, pas mieux rédiger.
- **Les signes.** Alpöge s'attend à ce que l'argument soit simplifié, et prévoit une vraie rédaction. Une seconde preuve, plus courte, est annoncée depuis le 8 décembre ; seuls ses énoncés sont publiés.
- **L'histoire ne tranche pas.** Le théorème des nombres premiers (1896) a fini par tenir en quelques pages (Newman, 1980). Celui de Fermat (1995) n'a toujours pas de version courte.

Il y a donc trois niveaux de « plus court ». Un texte de 100 à 300 pages, qui cite la littérature : très probable, les brouillons existent. Un article de quelques dizaines de pages : seulement si les trois théorèmes centraux se simplifient, et personne ne l'annonce. Une preuve qui se passe du fond : il faudrait une idée nouvelle ; rien ne l'interdit, rien ne l'indique.

**Ce que ce dossier peut y apporter.** Aucune de ses pièces n'est une étape de la démonstration, ni un raccourci. Cinq servent à la lire ou à la contrôler ; les autres portent sur autre chose.

| Pièce du dossier | Sert à ce but ? | Comment, et jusqu'où |
|---|---|---|
| La revérification sur un PC de 16 Go | Oui, pour la confiance | Le contrôle officiel passe sous 10 Go avec 8 fils. Ne raccourcit rien. |
| Les cinq énoncés et les définitions de Mathlib, lus en clair | Oui, pour savoir ce qui est démontré | Sept pièges, treize théorèmes, 5 024 déclarations. Lecture d'amateur. |
| Le plan en six étapes de la section « Gödel » | Oui, pour la lecture | Dit d'où vient le ½. Tiré de deux brouillons écrits par des IA. Comparé depuis au plan des auteurs : il tient comme esquisse, mais il lui manquait cinq pièces. Son décompte « x/m + m » se lit depuis dans cinq comparaisons de la preuve, pour le m ; et, pour le x/m, dans une définition et un étau (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »). |
| Le critère à sens unique, calculé jusqu'à 10¹⁵ | Oui, comme cas d'école | C'est le premier maillon de tous les plans. Le calcul montre la grandeur que la preuve majore ; il ne la majore pas. |
| Les dérivées du sinus lemniscatique | Oui, comme cas d'école | Les nombres premiers 4k + 3 les divisent de plus en plus, ce dont la preuve tire sa borne supérieure. Très loin du cas général. |
| L'unité de hasard, les jumeaux, le modèle de Hardy et Littlewood | Non | Des conséquences ou des voisins de l'hypothèse, pas des moyens de la démontrer. |
| L'analogique, le quantique, les sections « Gödel » sur les jumeaux | Non | Des éclairages. Aucun n'entre dans la preuve. |

Le dossier peut viser ceci : rendre un maillon lisible par un non-spécialiste, exemple chiffré à l'appui. Il ne peut pas viser cela : simplifier les trois théorèmes centraux, qui demandent un spécialiste de chaque domaine.

**La suite possible, avec un PC de 16 Go.**

1. **Mesurer le neuf.** Refaire, sur le volume déjà vérifié et sans rien télécharger, le partage publié entre le fond et l'argument neuf. Puis compter ce que le théorème central utilise vraiment. C'est fait depuis : voir la section suivante. Reste à lire, dans Lean, la définition de l'erreur que la preuve majore, pour la comparer à notre R(y) : lue elle aussi, voir « L'erreur que la preuve majore ».
2. **Un cas d'école par maillon.** Après le critère et le sinus lemniscatique : le second déterminant du cahier d'exercices, puis une chaîne de deux ou trois maillons.
3. **Relire une unité de l'Atlas.** Ce projet découpe la version lisible en 803 unités à relire. Il s'adresse d'abord aux spécialistes et aux utilisateurs de Lean, et aucune relecture n'y était encore acceptée début décembre.

**Ce que ça ne montre pas.** Rien de ce qui précède n'est une démonstration, ni un jugement d'expert : c'est un état des lieux, fait de seconde main. L'article de Scientific American, souvent cité, n'a pas pu être ouvert. Les dates de Weil, de Stepanov et de Newman viennent de la culture générale. Et ce dossier ne démontre toujours pas l'hypothèse de Riemann.

## Le fond et le neuf, mesurés sur notre machine

**La question.** La section précédente reprenait des chiffres d'articles : deux tiers de la preuve seraient du fond, un tiers du neuf. Les retrouve-t-on chez nous ? Reste-t-il de quoi couper ? Et sur quoi le théorème final s'appuie-t-il, exactement ? Le 19 décembre 2026, Claude Code a compté tout cela sur le volume de la vérification, réseau coupé, sans rien télécharger.

Deux mots d'abord. La version courte range ses fichiers en deux dossiers : le fond (des résultats que ses auteurs tiennent pour connus) et le neuf (l'argument propre à cette preuve). Ce sont des noms de dossiers : compter leurs lignes, ce n'est pas juger de ce qui est nouveau.

![Les déclarations écrites à la main, à chaque distance du théorème final : le neuf domine jusqu'à la distance 3, le fond à partir de 4 ; et les trois couches : le neuf, le fond, Mathlib](fond_et_neuf.png)

**Les lignes.**

| | Fichiers | Lignes | Dont lignes de code |
|---|---|---|---|
| Le fond | 573 | 77 850 | 51 280 |
| Le neuf | 219 | 34 948 | 24 850 |
| Les énoncés et les cinq théorèmes finaux | 2 | 29 | 19 |
| En tout | 794 | 112 827 | 76 149 |

- **Le neuf fait un tiers du code** (33 %), le fond deux tiers. Le partage annoncé se retrouve.
- **76 149 lignes de code : exactement le chiffre de la page du MIT**, que nous n'avions pas recompté. Pour la version lisible, nous trouvons 477 124 lignes, dont 299 902 de code : exactement ceux de l'Atlas. Trois comptes faits séparément tombent d'accord.

**Les déclarations.** Une déclaration est une définition ou un théorème. Lean en fabrique beaucoup tout seul, des morceaux de preuve qu'il nomme lui-même : on les compte à part.

| | Écrites à la main | Dont théorèmes | Dont définitions | Fabriquées par Lean |
|---|---|---|---|---|
| Le fond | 9 607 | 6 695 | 2 542 | 24 719 |
| Le neuf | 3 111 | 2 017 | 961 | 14 357 |
| En tout | 12 727 | 8 717 | 3 507 | 39 077 |

Le total compte aussi les 9 déclarations des énoncés et des théorèmes finaux.

- **L'argument neuf, ce sont 2 017 théorèmes et 961 définitions.**
- **Ces comptes dépendent de la règle.** Un article annonce 41 089 déclarations pour la même version, sans dire comment il compte. L'Atlas en trouve 28 161 sur la version lisible, en rattachant chaque auxiliaire à son propriétaire. Aucun de nos nombres ne coïncide avec les leurs. Un seul recoupement : l'Atlas trouve 31 935 constantes extérieures citées, et nous 31 932, sur deux versions différentes.

**Il n'y a rien à couper.** Le théorème central dit qu'aucune fonction L de Dirichlet ne s'annule à droite de la droite critique. Il se sert de 12 547 des 12 727 déclarations écrites à la main : 98,6 %. Tous les fichiers du fond et du neuf lui servent. Il ne reste que 146 déclarations inutilisées dans le fond, et 26 dans le neuf. La version courte est déjà resserrée : on ne la raccourcira pas en élaguant.

**Trois couches, pas deux.** Sous le fond, il y a Mathlib (figure, B).

| Couche | Ce que c'est | Taille |
|---|---|---|
| Le neuf | l'argument propre à cette preuve | 3 111 déclarations écrites à la main |
| Le fond | la littérature spécialisée, formalisée pour l'occasion | 9 607 déclarations écrites à la main |
| Mathlib | les mathématiques générales, déjà formalisées | 29 302 déclarations citées directement |

- **Mathlib fournit surtout de l'algèbre** (8 138 déclarations), puis la théorie des anneaux (3 189), l'analyse (2 554) et la topologie (2 508). La théorie des nombres n'en donne que 866.
- **La frontière entre le neuf et le fond est large.** Le neuf cite directement 4 242 déclarations du fond : 2 732 théorèmes, 1 364 définitions, 146 types et constructeurs. Les plus citées sont des définitions, nommées CMType, Shape ou FinPlace. Le fond n'est donc pas une poignée de grands théorèmes qu'on citerait en une ligne : c'est aussi tout un vocabulaire.
- **Ce n'est pas le compte d'un article.** Le texte pour humains de 164 pages compte 867 résultats cités. Beaucoup de nos 4 242 citations sont de petits faits de rangement, qu'un auteur ne citerait pas.

**La forme : deux coups.** Le théorème final s'appuie directement sur 14 déclarations écrites à la main. Deux portent l'argument ; les autres sont des définitions, des paramètres et de petits faits.

| Le coup | Son nom dans Lean | Ce qu'il dit |
|---|---|---|
| La majoration | `eventually_primeError_le_rpow` | une certaine erreur sur les nombres premiers finit par rester sous x^(−1/2 + 8ε), pour tout ε assez petit |
| Le critère | `entireL_ne_zero_of_primeError_le` | si cette erreur finit par rester sous x^(β − 1) pour tous les d permis, aucune fonction L du module ne s'annule au-delà de β |

- **C'est le chaînon de la section sur le critère, tel que Lean l'écrit.** Le critère d'un côté (son fichier s'appelle OneSidedCriterion, « critère à sens unique »), la majoration de l'autre. Tout le reste de la preuve sert à établir la majoration.
- **Les paramètres sont ceux de notre calcul.** Lean demande un nombre N₀ multiple de 18 480, et un nombre premier d tel que N₀ divise 2(d + 1) sans diviser d + 1. Pour N₀ = 18 480, cela se lit d ≡ 9 239 modulo 18 480 ; Lean en déduit que d ≡ 7 modulo 8. Notre d = 9 239 remplit ces conditions. Nous avions pris ces nombres dans une note lue par un résumé ; les voici dans l'énoncé vérifié.
- **Il reste à lire l'erreur elle-même.** Le rapport donne son nom (primeError) et son type, pas sa définition. Tant qu'on ne l'a pas lue, on ne sait pas si c'est exactement la grandeur R(y) que nous avons calculée jusqu'à 10¹⁵. C'est fait depuis : voir la section suivante.

**La forme : une longue descente.**

- **La plus longue chaîne compte 97 déclarations écrites à la main**, chacune citant la suivante : 49 dans le neuf, puis 48 dans le fond. Elle part du théorème final et finit dans les adèles. À en juger par les noms des fichiers, elle traverse les formes longues, le remplissage, la trace, l'échange, la bascule et la courbe, puis la représentation de Weil.
- **Les étages** (figure, A). À une, deux ou trois citations du théorème final, le neuf domine ; à partir de quatre, c'est le fond. L'étage le plus large est le huitième : 2 171 déclarations. Le plus profond est le dix-huitième.
- **Les preuves les plus lourdes.** Sur les vingt qui citent le plus de choses, 11 sont dans le neuf et 9 dans le fond. À en juger par leurs noms, celles du fond touchent à la formule de Siegel et Weil, aux représentations galoisiennes et aux périodes.

**Ce que cela change pour « plus court ».**

- **Couper ne donnera rien** : presque tout sert.
- **Un article écrit par un humain garderait le neuf**, soit un tiers, et renverrait au fond. Mais les renvois seraient nombreux, et la plus longue chaîne compte déjà 49 maillons dans le neuf seul.
- **Le poids est dans la majoration.** Le critère n'est que l'un des deux coups. Tout le reste de la preuve sert à la majoration : c'est elle qu'il faudrait simplifier.

**Une chose montrée, pas expliquée.** On attendait que le fond ne cite jamais le neuf. Le compte trouve 77 citations dans ce sens. Toutes visent des auxiliaires fabriquées par Lean, aucune une déclaration écrite à la main, et aucun fichier du fond n'importe le neuf. C'est sans doute une affaire de rangement des auxiliaires ; nous ne savons pas l'expliquer.

**Ce que ça ne montre pas.**

- **Compter n'est pas juger.** « Fond » et « neuf » sont des noms de dossiers. Seul un lecteur peut dire quelles idées sont neuves.
- **Une citation de Lean n'est pas une citation d'article.** Les 4 242 renvois du neuf vers le fond ne sont pas autant de références à écrire.
- **Une correction.** La section précédente prêtait à un article le chiffre de 23 000 lignes pour le neuf. C'était une soustraction faite par l'outil de lecture, pas un chiffre de l'article. Le texte est corrigé, avec notre compte : 24 850.
- **Rien de neuf sur la preuve elle-même.** On a compté ; on n'a rien démontré, et ce dossier ne démontre toujours pas l'hypothèse de Riemann.

Fichiers : [`verification/mesure_du_neuf.md`](verification/mesure_du_neuf.md) (le rapport complet : règles, tableaux, programmes) ; [`verification/mesurer_le_neuf_pour_claude_code.md`](verification/mesurer_le_neuf_pour_claude_code.md) (la marche à suivre).

## L'erreur que la preuve majore : c'est notre R(y)

**La question.** Le théorème final tient en deux coups : un critère, et la majoration d'une erreur que Lean nomme « primeError ». La section sur le critère calculait une grandeur R(y), prise dans une note lue par un résumé. Est-ce la même ? Le 19 décembre 2026, Claude Code a recopié la définition de Lean sur le volume de la vérification, réseau coupé.

**La définition, symbole par symbole.** L'erreur est une première somme, moins une seconde, moins un terme principal, moins une constante.

| Dans Lean | En clair | Dans notre calcul |
|---|---|---|
| Le poids λ(n) | Λ(n) · (1 − (n/d)) si n ≡ 1 modulo M, et 0 sinon | le poids de chaque nombre premier |
| La première somme | la somme des λ(n)/n pour n ≤ x | A(y) |
| La seconde somme | la somme des λ(n) pour n ≤ x, divisée par x | Psi(y)/y |
| Le terme principal | ln x / φ(M) | ln y / 3 840 |
| La constante | une moyenne de dérivées logarithmiques de fonctions L, prise en s = 1 | une constante réglée à la main |

Λ est la fonction de von Mangoldt, et (n/d) le symbole de Legendre.

- **Les quatre premières lignes sont les mêmes, symbole pour symbole.** C'est une lecture, faite morceau par morceau dans le rapport. Un programme indépendant redonne par ailleurs nos sommes de référence à quinze chiffres : notre définition est bien celle que nous croyions calculer.
- **La constante, Lean la définit ; nous, nous la réglons.** Chez Lean, elle sort des fonctions L des 3 840 caractères du module et de leurs 3 840 tordues : 7 680 fonctions. Elle ne se calcule pas en quelques lignes. Le commentaire de la version lisible dit que c'est la constante pour laquelle l'erreur tend vers zéro. C'est ainsi que la nôtre est réglée : les deux désignent donc le même nombre, que nous ne connaissons qu'à quelques milliardièmes près. *Depuis :* nous l'avons calculée à partir de ces 7 680 fonctions, et le réglage en était à 2 milliardièmes (« La constante de l'erreur, calculée à part »).

**Le verdict.** À cette erreur de réglage près, notre R(y) est l'erreur de Lean pour M = 18 480 et d = 9 239 : la grandeur même que le théorème majore. C'est une lecture : deux formules comparées à l'œil et par un calcul, pas une égalité vérifiée par Lean.

**Ce que la preuve demande vraiment.** L'assemblage final tient en 22 lignes de Lean, et la majoration en 21. On y lit trois choses que la note ne disait pas ainsi.

- **Point par point, pas en moyenne.** Lean majore l'erreur elle-même : pour tout x assez grand, elle doit rester sous x^(−1/2 + 8ε). La note parlait de sommes sur les quatrièmes puissances ; c'était une variante.
- **D'un seul côté.** Rien n'est demandé vers le bas.
- **Pour tous les d, et pour tous les modules.** Pour un caractère de module q, Lean passe au module 18 480 q et prend tous les nombres premiers d ≡ 9 240 q − 1. Pour la fonction ζ, q = 1 : ce sont les d ≡ 9 239 modulo 18 480, soit 9 239, 46 199, 64 679, 138 599, 230 999, et ainsi de suite. Le nôtre était le premier.

Les 22 lignes se lisent ainsi. On suppose un zéro ρ à droite de la droite. On pose ε = (Re ρ − 1/2) / 51, en plafonnant Re ρ à 1. On passe au module 18 480 q. Le critère, pris avec β = 1/2 + 8ε, qui est plus petit que Re ρ, dit qu'il n'y a pas de zéro au-delà de β dès que l'erreur finit sous x^(β − 1) pour chaque d. La majoration le donne. Il n'y a donc pas de zéro en ρ.

**Quatre autres d.** Puisque la preuve les demande tous, nous avons refait le calcul pour les quatre d suivants, jusqu'à 10¹⁴. Les deux dernières décades servent à régler chaque constante : on lit le résultat de 10³ à 10¹².

![√y fois l'erreur que la preuve majore, de 10³ à 10¹², pour les cinq premiers nombres d permis : les cinq courbes restent dans une bande](critere_autres_d.png)

| d | Termes de la somme | Constante réglée | √y fois l'erreur, de 10³ à 10¹² |
|---|---|---|---|
| 9 239 | 417 295 749 | −0,003722 | de −0,02 à +0,25 |
| 46 199 | 417 304 598 | −0,003508 | de −0,11 à +0,20 |
| 64 679 | 417 301 120 | −0,003455 | de −0,18 à +0,20 |
| 138 599 | 417 290 482 | −0,003432 | de −0,02 à +0,17 |
| 230 999 | 417 309 866 | −0,002834 | de −0,06 à +0,19 |

- **Les cinq restent dans une bande**, entre −0,18 et +0,25, pendant que √y est multiplié par 31 623.
- **La preuve demande bien moins** : que cette grandeur reste sous y^(8ε), une quantité qui dépasse 1.
- **Ce que vaut le réglage.** Pour d = 9 239, régler la constante jusqu'à 10¹⁴ ou jusqu'à 10¹⁵ déplace la courbe de 0,016 en 10¹², et dix fois moins en 10¹⁰.

**Ce que cela change pour la section sur le critère.** Le panneau A de sa figure montre, pour le premier d, exactement ce que le théorème majore. Son panneau B, les sommes sur les quatrièmes puissances, illustre la variante de la note, pas l'énoncé de Lean.

**D'où vient le critère.** L'en-tête du fichier de Lean cite Landau (1905), le traité de Montgomery et Vaughan, et un article de M. Suzuki (2024) sur des variantes d'une conjecture de Tchebychev.

**Ce que ça ne montre pas.**

- **C'est une lecture.** Dire que deux formules écrites différemment sont la même n'est pas une vérification par Lean.
- **La constante n'est pas calculée.** Chaque courbe dépend d'un réglage ; seule sa forme est testée. *Depuis :* les cinq constantes sont calculées, et les cinq courbes relues sans réglage jusqu'à 10¹⁵.
- **Cinq d sur une infinité, et un seul module** : celui qui sert à la fonction ζ.
- **Un calcul fini ne majore rien pour tout x.** Ce dossier ne démontre toujours pas l'hypothèse de Riemann : il regarde la grandeur que la démonstration tient.

**La suite possible.** L'en-tête du fichier principal de la preuve contient le plan écrit par ses auteurs : le lire, et le comparer au plan en six étapes de la section « Gödel ». C'est fait depuis : voir « Le plan des auteurs, comparé au nôtre ».

Fichiers : [`verification/definition_de_l_erreur.md`](verification/definition_de_l_erreur.md) (le rapport : définitions, énoncés, extraits de la preuve) ; [`verification/lire_l_erreur_pour_claude_code.md`](verification/lire_l_erreur_pour_claude_code.md) (la marche à suivre). Programmes : [`calculs/critere_premiers.c`](calculs/critere_premiers.c) (le crible, qui prend maintenant le nombre d en second argument) ; [`calculs/critere_autres_d.py`](calculs/critere_autres_d.py) (sortie dans [`calculs/critere_autres_d.txt`](calculs/critere_autres_d.txt)).

## Le plan des auteurs, comparé au nôtre

**La question.** La section « Gödel » raconte la démonstration en six étapes, d'après deux brouillons rédigés par des IA. Les auteurs, eux, ont écrit leur plan dans la preuve même : un commentaire de 89 lignes en tête du fichier principal, intitulé « l'épine dorsale de la preuve » ; un guide de 24 lignes ; et, en tête de la plupart des fichiers, une ligne qui dit à quelle partie il appartient (136 fichiers du neuf sur 219) et une qui dit ce qu'il contient (212 sur 219). Le 19 décembre 2026, Claude Code a recopié ces textes sur le volume de la vérification, réseau coupé, sans rien reconstruire. Nos six étapes tiennent-elles ?

**La réponse courte.** Oui, comme esquisse. Aucune n'est contredite, et les six se retrouvent dans les mots des auteurs. Deux demandent une précision. Surtout, il manquait à notre plan cinq pièces de la preuve, dont deux font à elles seules la moitié du neuf.

**Le plan des auteurs, en français.** Ce qui suit est un résumé traduit ; l'original, en anglais, est dans le rapport.

1. **Le but.** Une inégalité, notée (⋆) : elle majore un compte pondéré de nombres premiers « non décomposés », ceux de notre étape 2, pris dans une classe de congruence. On en tire une majoration de l'erreur, d'un seul côté, en x^(8ε − 1/2). Le lemme de Landau en déduit qu'aucune fonction L de Dirichlet ne s'annule à droite de 1/2. L'équation fonctionnelle ramène alors les zéros sur la droite.
2. **Les acteurs.** Deux familles de formes automorphes, sur deux groupes unitaires. Les « colonnes » sont des formes algébriques sur un groupe défini, de rang k. Les « lignes » sont des formes paraboliques sur un groupe indéfini, de rang r. On relève ces formes m fois de suite par des relèvements thêta : c'est la chaîne. Une identité dite « de bascule » (seesaw) relie les deux côtés.
3. **Le geste.** « Un seul covolume est borné des deux côtés. » On prend une famille de lignes, on la relève, et on mesure le volume du réseau que dessinent les formes obtenues. D'un côté (théorèmes A et B), ce volume est petit : au plus le montant principal, moins m fois un « reste ». De l'autre (théorème C), il ne peut pas descendre sous le montant principal. Le montant principal se simplifie, et il reste : m × reste ≤ erreurs. Le « reste » est la somme sur les nombres premiers, moins sa valeur attendue.
4. **Les trois théorèmes.** A, « des formes courtes » : des séries de Poincaré de formes entières ont de petits relèvements et un petit indice. B, « assez de formes » : peu de translatées suffisent à presque tout engendrer. C, « les formes entières sont longues » : une minoration du covolume. Sa clé est la formule du produit, sous la forme « la hauteur de 1 est positive ou nulle », avec une torsion choisie pour chaque nombre premier.
5. **Le niveau.** Un nombre premier N, pris dans une fenêtre courte. Son logarithme vaut à peu près l'excès de la taille des m relèvements sur leur divisibilité attendue. Les auteurs écrivent que le niveau « paie » cet excès : c'est ainsi que la somme sur les nombres premiers entre dans la borne de taille.
6. **Deux échelles.** L'inégalité (⋆) ne porte pas sur l'erreur en x seule : elle la compare à l'erreur en une seconde échelle x₁, bien plus grande. Un lemme trouve, dans une fenêtre, un x₁ où ce second terme est négligeable. Il reste l'erreur en x.

**Les tailles.** Le plan donne aussi la taille de chaque objet. Tout dépend de x, qui tend vers l'infini.

| Lettre | Rôle | Taille |
|---|---|---|
| x | l'échelle où l'erreur est majorée | tend vers l'infini |
| m | nombre de relèvements thêta : la longueur de la chaîne | entre √x et 2√x ; une puissance de 2 |
| r, k | rangs des deux groupes unitaires | r entre x⁵ et 3x⁵ ; r + 1 = k + m |
| f | nombre de places infinies du corps E | φ(N₀) fois un nombre voisin de x¹¹ |
| b | la grande échelle | (log b)¹⁰⁰ ≤ x ; dans le choix des données, log b = x^ε |
| x₁ | la seconde échelle | x^(10⁶) ≤ x₁ et x₁^(10⁶) ≤ b |
| a | jusqu'où vont les sommes sur les nombres premiers | le premier multiple de N₁ à partir de x·b |
| N | le niveau, un nombre premier | log N entre m log b et 30 m log b |
| g | un produit de deux nombres premiers | entre b²⁰ et b²² |

Rien n'est fixe, sauf le module N₀ et le nombre premier d. Même le corps E grandit avec x : c'est ℚ(√−d) augmenté d'une racine de l'unité d'ordre N₁.

**Où est le poids.** Le guide des auteurs range les dossiers du neuf sous les trois théorèmes : il dit qu'ils « servent surtout » à l'un ou à l'autre. Voici les lignes de code, comptées par dossier.

![Deux séries de barres : à gauche les 24 850 lignes du neuf rangées par théorème, le théorème B en tête ; à droite les 51 280 lignes du fond rangées par théorie, seize dossiers](plan_poids.png)

| Partie | Dossiers (noms des auteurs) | Fichiers | Lignes de code | Part du neuf |
|---|---|---|---|---|
| Théorème A : des formes courtes | Curve, Columns, TwistedHecke, Core, Seesaw | 50 | 5 194 | 21 % |
| Théorème B : assez de formes | Filling, RealPlace, DiscreteSeries | 54 | 7 769 | 31 % |
| Théorème C : la minoration | Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil | 61 | 6 100 | 25 % |
| Théorème C : une torsion par nombre premier | Selmer, Patching, Lift | 42 | 4 730 | 19 % |
| Assemblage, données, critère | le fichier principal, Endgame, Data | 12 | 1 057 | 4 % |

Le critère de Landau et le fichier de l'erreur, les deux pièces que ce dossier a relues et recalculées, tiennent en 131 lignes : 0,5 % du neuf. Le théorème B, que notre plan expédiait en trois mots, en pèse près de soixante fois plus.

**Nos six étapes, une par une.** Les citations sont traduites.

| Notre étape | Chez les auteurs | Verdict |
|---|---|---|
| 1. De la droite aux nombres premiers | Une « borne d'un seul côté » pour l'erreur, puis le « lemme de Landau » | Tient |
| 2. Les bons nombres premiers | Des nombres premiers « non décomposés » dans le corps ℚ(√−d), comptés dans une classe modulo N₀ | Tient |
| 3. Taille contre divisibilité | Les mêmes mots : des sommes sur les nombres premiers bornées « par la taille contre la divisibilité » sont connues, « à l'ordre de Tchebychev » | Tient |
| 4. De meilleurs entiers | Des dérivées (« jets ») de fonctions thêta d'une courbe, entières après mise à l'échelle ; un fichier porte le nom de la « divisibilité de Katz ». Dans la version lisible : « des dérivées qui comptent les nombres premiers » | Tient |
| 5. Un déterminant plutôt qu'un entier | « Un seul covolume est borné des deux côtés » | Tient, à préciser |
| 6. Une chaîne | m relèvements, m entre √x et 2√x ; « l'économie x^(−1/2), c'est 1/m » | Tient pour m et pour le ½ ; le décompte a été retrouvé depuis (section suivante) |
| Les trois théorèmes techniques | A, des formes courtes ; B, assez de formes ; C, les formes entières sont longues | Tient |

**Deux précisions.**

- **Étape 5.** Notre phrase parlait d'un déterminant « très divisible sans être trop grand ». Chez les auteurs, ce déterminant est le covolume d'un réseau de formes relevées. La divisibilité par les nombres premiers est du côté de la borne supérieure : elle se retranche de la taille, et c'est ce qui rend les formes courtes. Et « un entier non nul vaut au moins 1 » devient la formule du produit, corrigée par un indice et par une torsion pour chaque nombre premier.
- **Étape 6.** Les auteurs écrivent que m est entre √x et 2√x, et que le gain x^(−1/2) « est 1/m ». L'inégalité finale s'écrit en effet m × reste ≤ erreurs. Le ½ vient donc bien de la longueur de la chaîne. Mais pourquoi la chaîne ne peut-elle pas être plus longue ? Le plan ne le dit pas. Dans Lean, l'encadrement de m est une condition posée sur les données, sans commentaire. Le décompte du cahier (un coût x/m + m par maillon) et notre remarque sur le ⅔ ne sont donc ni confirmés ni contredits. Un seul indice : sur dix énoncés recopiés qui lient m et x, un contient un terme en m². *Depuis :* un essai dans une copie de la preuve a trouvé cinq comparaisons de la forme m² ≤ x. Le décompte du cahier a donc un répondant dans Lean : voir « Une chaîne plus longue : où la preuve cède ».

L'expression « Stepanov sans multiplicité » vient du cahier, pas des auteurs : dans les commentaires du neuf, le nom de Stepanov n'apparaît qu'une fois. Le plan cite en revanche l'exposé de Bombieri de 1973, celui qui présente la méthode de Stepanov (cette précision vient de la littérature, pas du rapport).

**Ce qui manquait à notre plan.**

1. **Deux groupes et une bascule.** Notre plan rangeait « beaucoup de ces objets dans une matrice », sans dire lesquels. Il y a deux familles de formes, sur deux groupes unitaires dont le rang est de l'ordre de x⁵, et une identité qui relie les deux côtés.
2. **Le niveau N.** C'est lui qui fait entrer la somme sur les nombres premiers dans le compte. Notre plan n'en disait rien.
3. **Deux échelles.** L'inégalité compare x et x₁ ; un lemme de fenêtre choisit x₁. Notre étape 1 passait directement de l'inégalité au critère.
4. **Une torsion pour chaque nombre premier.** 4 730 lignes, 19 % du neuf : des congruences, des groupes de Selmer, la méthode de Ribet. Le théorème C en dépend.
5. **Assez de formes.** Le théorème B : 7 769 lignes, 31 % du neuf. Un second moment de séries de Poincaré, des intégrales de Bessel. C'est le plus gros morceau.

**Un recoupement.** Un fichier du neuf, « LiveSum », additionne les p^(−e) « pour e impair ou p = d ». Ce sont les puissances que garde le facteur 1 − (n/d) dans le poids de notre erreur : les puissances impaires des nombres premiers inertes, et toutes celles de d. C'est un indice de plus, pas une preuve, que la section précédente lit la bonne grandeur.

**Ce que ça ne montre pas.**

- **Un plan n'est pas vérifié.** Lean ne contrôle ni les commentaires ni les guides ; le guide des auteurs le dit lui-même. Ce que Lean a contrôlé, ce sont les énoncés et leurs preuves.
- **Lire un plan n'est pas comprendre une preuve.** Cette comparaison est une lecture d'amateur, faite avec une IA, sur des extraits. Aucun mathématicien ne l'a relue, et le résumé traduit peut trahir l'original.
- **Compter des lignes n'est pas peser des idées.** Le rangement par théorème est celui du guide, qui dit « surtout ». Et les auteurs préviennent que la version courte est écrite pour être courte, pas pour être facile à lire.
- **Rien n'est démontré ici.** Ce dossier ne démontre pas l'hypothèse de Riemann : il lit le plan de ceux qui l'ont démontrée dans Lean.

**La suite possible.** Chercher où la preuve se sert de m ≤ 2√x. D'abord en listant les énoncés qui citent l'encadrement de m. Ensuite, peut-être, en allongeant la chaîne dans une copie de la preuve, pour voir quel lemme cède le premier. Ce serait la façon de confirmer ou de corriger le décompte du cahier. C'est fait : voir « Une chaîne plus longue : où la preuve cède ».

Fichiers : [`verification/plan_des_auteurs.md`](verification/plan_des_auteurs.md) (le rapport : le plan recopié, la carte des fichiers, les énoncés) ; [`verification/lire_le_plan_pour_claude_code.md`](verification/lire_le_plan_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (les extraits recopiés dans cinq rapports restent sous leur licence d'origine, la licence Apache). Programme : [`calculs/plan_poids.py`](calculs/plan_poids.py) (les poids par théorème, recomptés depuis le rapport ; sortie dans [`calculs/plan_poids.txt`](calculs/plan_poids.txt)).

## Une chaîne plus longue : où la preuve cède

**La question.** Le plan des auteurs dit que la chaîne compte m relèvements, avec m entre √x et 2√x, et que le gain est 1/m. Une chaîne plus longue donnerait donc mieux que l'exposant ½. C'est impossible : le critère de Landau exclurait alors les zéros de la droite critique elle-même, et il y en a. Quelque part, la preuve a besoin que m ne dépasse pas √x. Où ? La section précédente laissait la question ouverte, avec le décompte d'un brouillon : chaque maillon coûterait « x/m + m ».

**La réponse courte.** Dans une copie de la preuve, on a laissé croire au calcul des grandeurs que la chaîne pouvait atteindre x^0,6. Quinze preuves ne se ferment plus. Cinq sont de vraies contraintes, et toutes disent la même chose : m² ≤ x, à une puissance de log b près. Le décompte du cahier a donc un répondant dans Lean. *Depuis :* la section suivante en compte six, dont une qui doit son m² à un arrondi de la preuve ; une seconde a été trouvée ensuite.

**L'essai.** Le 19 décembre 2026, Claude Code a copié la preuve sur le volume de la vérification (15 Go) et y a retouché un seul fichier, celui qui compare les grandeurs.

1. **La borne.** Ce fichier dit au reste de la preuve que m ≤ e²·√x. Dans la copie, il dit seulement m ≤ e²·x^(3/5). L'énoncé est plus faible et reste vrai : m est toujours le même nombre.
2. **La sonde.** Là où Lean ne ferme plus une comparaison par sa preuve habituelle, il l'affiche, pose un « sorry » et continue.

La reconstruction a pris 14 minutes 30, en deux passes : 88 des 219 fichiers de l'argument neuf dépendent du fichier retouché. Le dossier vérifié était monté en lecture seule. À la fin, son état est celui du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**Ce que l'essai trouve.**

- **Une seule ligne porte la taille de m.** Dans tout le texte de la preuve, l'encadrement de m ne sert qu'une fois : dans la ligne qui le donne au calcul des grandeurs. 56 déclarations écrites à la main s'appuient directement sur cette ligne. (Le graphe des dépendances montre une seconde citation, dans le théorème final ; le texte ne la contient pas sous ce nom.)
- **Quinze preuves cèdent.** La règle de comparaison est appelée 162 fois dans l'argument neuf, et ses trois variantes 116 fois. Avec la borne affaiblie, onze preuves cèdent à un appel de cette règle, et quatre dans des énoncés de taille. La sonde en signale quatorze ; la quinzième est une erreur, à un appel que la sonde ne couvrait pas. La construction va au bout, avec quinze « sorry ».

**Le classement.** Le rapport donne les comparaisons, pas leur sens. Un programme les relit et les réessaie de trois façons : avec la borne d'origine, avec la borne affaiblie, puis en déplaçant les deux bornes de m à la fois, comme si la chaîne valait exactement x^0,6. Sur les treize comparaisons lisibles, il redonne les constats de Lean.

| Classe | Nombre | Ce que c'est |
|---|---|---|
| Vraie contrainte | 5 | Cède encore quand m = x^0,6 des deux côtés |
| Taille dérivée de m | 4 | L'énoncé redit √x sous un autre nom |
| m comparé à m | 4 | Ne cédait que parce que l'essai écartait les deux bornes de m |
| Chemin changé par la sonde | 1 | La sonde a fait réussir une alternative que la preuve écartait |
| Non relevé | 1 | Le rapport affiche un but vide |

![À gauche, treize comparaisons rangées en trois groupes, avec l'exposant jusqu'où chacune tient : cinq cèdent juste après 0,5, quatre tailles dérivées de m sont à 0,5, quatre tiennent bien au-delà ; à droite, le décompte du cahier, une courbe en V dont le minimum est en 0,5](chaine_tendue.png)

**Les cinq vraies contraintes.**

| Déclaration | Dossier, théorème servi | Petit côté | Grand côté | Marge | Exposant critique |
|---|---|---|---|---|---|
| `Data.weylNormSq_Bmu_le` | Columns, A | m² · f · b | f · a · (log b)³ | (log b)^2,8 | 0,514 |
| `Data.sum_allowedLoss_mul_log_le` | Columns, A | m · f · b · log N | f · a · (log b)² · log x₁ | (log b)^0,8 · log x₁ | 0,510 |
| `exists_isFitFamily` | Selmer, C | m · (f/k) · b · log b | B₀ | (log b)^1,8 | 0,509 |
| `Data.heightLe_inv_ratio` | Rows, C | m · (f/k) · b | B₀ | (log b)^2,8 | 0,514 |
| `normSqAt_comparisonForm_le` | Rows, C | m · f · b · log b | r · B₀ | (log b)^1,8 | 0,509 |

Pour lire ce tableau : f est le nombre de places du corps E ; a vaut à peu près x·b ; k et r sont les rangs ; B₀ = f·a·(log b)³/(m·k) est la part du budget qui revient à un maillon et à une unité de rang. Les produits sont lus sur les exposants que Lean affiche : 11·log x pour f, log b pour b, log b + log x pour a. La marge est ce dont le grand côté dépasse le petit dans la preuve d'origine. L'exposant critique est le plus grand θ pour lequel la comparaison tiendrait avec m = x^θ, à l'échelle la plus favorable, celle où log b est aussi grand que la preuve le permet.

Dans les cinq, f et b se simplifient, et il reste la même inégalité : m² ≤ x, à une puissance de log b près. L'exposant critique va de 0,509 à 0,514 à l'échelle la plus favorable, et tend vers 0,5 quand x grandit. D'après le rangement du guide des auteurs, deux contraintes sont du côté de la borne supérieure (théorème A) et trois du côté de la borne inférieure (théorème C). Aucune n'est dans les dossiers du théorème B.

**Le décompte du cahier, retrouvé.** Comptons dans l'unité f·b, et laissons de côté les puissances de log b.

- **Le budget vaut x.** L'erreur que la preuve s'autorise est f·a·(log b)³, et a vaut x·b.
- **Un coût fixe est payé une fois.** Dans la borne de taille par ligne, le terme en m·a se simplifie contre le niveau N. Il reste un terme en a·log b par place, sans facteur m, et un terme en m·log a, négligeable.
- **Des termes en m² doivent y tenir.** C'est ce que disent les cinq comparaisons. Nous y lisons le coût de la chaîne ; l'essai ne le prouve pas.
- **Le gain vaut m fois le reste.**

Si le budget n'était pas fixé, on écrirait : m × reste ≲ x + m², c'est-à-dire reste ≲ x/m + m. C'est la forme du décompte du cahier. Il venait d'un brouillon écrit par une IA ; il se lit maintenant dans cinq comparaisons de la preuve. La preuve ne l'écrit pas ainsi : elle fixe le budget à x et exige que les termes en m² y tiennent.

**Ce que l'essai n'a pas allongé.** Quatre tailles de la preuve sont définies à partir de m, et leur énoncé redit √x : le nombre de places (il contient 2^s = m²², et son énoncé dit x¹¹), le rang n_m (énoncé comme x^5,5), le logarithme du niveau N (à peu près m·log b) et ϱ = m/2 − 1. L'essai a laissé ces quatre énoncés tels quels. Ce qui dépend d'eux n'a donc pas été éprouvé. Pour le niveau, le programme refait le calcul en le laissant suivre m : la comparaison des pertes permises devient de degré 2 en m, avec un exposant critique de 0,505.

**Ce que ça ne montre pas.**

- **Pas pourquoi ½.** L'essai dit où cette preuve cède quand la chaîne s'allonge. Il ne dit pas pourquoi les coûts sont en m², ni qu'aucune autre preuve ne ferait mieux.
- **Une liste sans doute incomplète.** La sonde ne voit que les comparaisons fermées par la preuve par défaut. Une comparaison prouvée autrement ne se voit que si elle casse : une seule l'a fait. Un but n'a pas été relevé. La borne basse de m n'a pas été essayée.
- **Un classement de lecture.** Le programme ne connaît que les conditions d'échelle, comme la preuve par défaut de Lean. Il évalue sur 192 points ; il ne démontre pas. La traduction des exposants en produits est la nôtre, et nous ne savons pas encore nommer les grandeurs comparées.
- **Une sonde imparfaite.** À un endroit, elle a fait réussir une alternative que la preuve d'origine écartait. Ce signalement ne compte pas.
- **La copie ne démontre rien.** Elle contient quinze « sorry ». Le résultat vérifié les 18 et 19 décembre n'est pas touché. Et ce dossier ne démontre toujours pas l'hypothèse de Riemann.

**La suite possible.** Nommer ce que ces cinq comparaisons opposent : faire afficher par Lean les deux grandeurs elles-mêmes, et lire les définitions de B₀ et des « pertes permises ». Et, puisque la reconstruction ne prend qu'un quart d'heure : refaire l'essai du côté de la borne basse, et relever le but manquant. C'est fait : voir « Ce que Lean compare, et l'autre côté de l'étau ».

Fichiers : [`verification/longueur_de_la_chaine.md`](verification/longueur_de_la_chaine.md) (le rapport : les relevés, les trois fichiers lus, les retouches de la copie, les quinze comparaisons) ; [`verification/chercher_la_borne_de_m_pour_claude_code.md`](verification/chercher_la_borne_de_m_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce sixième rapport). Programme : [`calculs/chaine_tendue.py`](calculs/chaine_tendue.py) (le classement et les exposants critiques ; sortie dans [`calculs/chaine_tendue.txt`](calculs/chaine_tendue.txt)).

## Ce que Lean compare, et l'autre côté de l'étau

**La question.** La section précédente retenait cinq comparaisons où la preuve cède quand la chaîne s'allonge. On n'en connaissait que deux exposants par comparaison. Quelles grandeurs Lean y compare-t-il ? Et la preuve a-t-elle besoin, ailleurs que dans sa dernière ligne, que la chaîne soit au moins aussi longue que √x ?

**La réponse courte.**

- **Six comparaisons, et non cinq.** Le but qui manquait au premier rapport a été retrouvé : c'est une sixième vraie contrainte.
- **Dans cinq des six, rien ne montre un arrondi.** Lean y compare un terme en m·f·b à une part du budget qui porte un 1/m, ou à un budget où le niveau N pèse comme m. Comme a vaut x·b, il reste m² ≤ x, à une puissance de log b près. *Depuis :* l'une des cinq cachait un arrondi, qu'une définition lue plus tard a fait voir (« Les trois pièces lues : quatre vraies contraintes, deux arrondis »).
- **Dans la sixième, le m² vient d'un arrondi.** La preuve y majore un logarithme par m, pour faire court. Sans cet arrondi, la comparaison tiendrait jusqu'à une chaîne de longueur x.
- **De l'autre côté, une seule comparaison tient la chaîne à √x** : la dernière ligne de la preuve, celle qui change le gain 1/m en x^(−1/2). Trois autres demandent seulement m ≥ x^(5/11).
- **Lean confirme le classement fait par le calcul.** Ce qui cède dans les deux essais est exactement ce que le programme avait classé hors des vraies contraintes.

**Ce qui a été fait.** Le 20 décembre 2026, Claude Code a fait deux choses.

1. **Dans le dossier vérifié, monté en lecture seule.** Une commande Lean parcourt le terme de preuve de six déclarations. À chaque application de la règle de comparaison, elle affiche les deux grandeurs comparées et leurs exposants. Elle trouve 31 applications, dont 16 citent directement la taille de m.
2. **Dans la copie.** Le même essai que la veille, de l'autre côté : le calcul des grandeurs y sait seulement que m ≥ x^(2/5), au lieu de m ≥ √x. La sonde signale douze comparaisons. Il y a une erreur, attendue : la dernière ligne de la preuve. La reconstruction a pris 13 minutes.

Le dossier vérifié est dans l'état du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**Les six comparaisons, avec les grandeurs de Lean.** Un programme retrouve, pour chaque comparaison de l'essai, l'application qui a les mêmes exposants dans le dossier vérifié. Voici ce que Lean y compare, réduit aux termes qui comptent.

| Déclaration | Petit côté | Grand côté |
|---|---|---|
| `Data.sum_allowedLoss_mul_log_le` | 4·m·f·b·log N | 6·f·a·(log b)²·log x₁ |
| `exists_isFitFamily` | 4·10⁶·f·(m/k)·(b₁·log g + …) | B₀/2 |
| `Data.heightLe_inv_ratio` | f·(m/k)·b + 3·x³⁴ | B₀ |
| `normSqAt_comparisonForm_le` | 6·f·m·W·log g + … | r·B₀ |
| `Data.lineMultiplier_integral_and_small` | 465·m·f·W·log g + … | r·B₀ |
| `Data.weylNormSq_Bmu_le` | f·m²·b₁ + f·m²·b₂ + f·m²·√b·h₂² + 2·f·b·log N + … | f·a·(log b)³ |

Pour lire ce tableau : f est le nombre de places du corps E ; a est le premier multiple de N₁ à partir de x·b ; b₁ et b₂ sont deux poids, voisins de a/x et de a/x₁ ; W = b₁ + b₂ + h + m·h est un poids voisin de b ; g est un produit de deux nombres premiers, entre b²⁰ et b²² ; k et r sont les rangs ; N est le niveau, dont le logarithme est entre m·log b et 30·m·log b. Les points de suspension remplacent des termes plus petits ; les expressions entières sont dans la sortie du programme.

**Ce que disent les noms.**

| Nom dans Lean | Définition | Ce qu'en dit la preuve |
|---|---|---|
| `Data.budget` | f·a·(log b)³ | « le budget d'erreur » |
| `Data.mainHeight` | m·k·𝖴 | le terme principal ; 𝖴 est « le coût d'une direction » |
| `Data.B₀` | budget/(m·k) | « le budget pour les congruences » |
| `Data.allowedLoss` | 3 fois l'unité de perte, pour un nombre premier non décomposé sous x₁ ; 4·m·f·b pour N ; 0 sinon | « la perte permise » en chaque nombre premier |
| `Data.loss` | f·a·(log b)²/p, fois m si p ≡ ±1 modulo m | « l'unité de perte permise » en p |
| `Data.CostsSquares` | une hauteur d'au plus 2·n·t·x^999 | « coûter n carrés » |

Avec ces noms, les cinq premières lignes du tableau se lisent ainsi. C'est notre lecture.

- **Par direction.** Le terme principal compte m·k directions, et B₀ est le budget divisé par m·k : la part d'une direction. Aux lignes 2 et 3, un coût de l'ordre de f·(m/k)·b doit tenir dans cette part.
- **Par relèvement.** Aux lignes 4 et 5, r·B₀ vaut à peu près le budget divisé par m : la part d'un relèvement. Il faut y loger environ m colonnes ou indices, chacun de poids voisin de b, en f places.
- **Au niveau.** À la ligne 1, la perte permise au nombre premier N est 4·m·f·b, et elle est pesée par log N, qui grandit comme m.

Dans les trois cas, la simplification donne m² ≤ x, à une puissance de log b près. Le « coût en carrés », que le texte de la preuve chiffre parfois à 2m² carrés, est autre chose : un polynôme en x, sans b, très en dessous d'un budget qui contient b.

**Un m² qui n'en est pas un.** Reste la dernière ligne du tableau, celle de la borne de taille. Dans la même preuve, Lean compare aussi ceci : log(2a + 1) − log(Ω/g) ≤ m. La preuve additionne sur les m relèvements, et majore ce logarithme par m à chaque fois : d'où les trois termes en m². Or Lean connaît à ce logarithme un exposant bien plus petit, log log b + 101 : il vaut au plus e¹⁰¹·log b. Le programme refait la comparaison en lui laissant cet exposant : elle tient alors jusqu'à θ = 1,02 à l'échelle la plus favorable, et jusqu'à 1 à la limite. Cette contrainte tient donc à une commodité d'écriture, pas à la longueur de la chaîne. Là encore, c'est notre lecture, pas un fait vérifié par Lean.

**L'autre côté : la borne basse.**

| Classe | Nombre | Ce que c'est |
|---|---|---|
| Vraie contrainte | 3 | 2^s = m²² doit dépasser x¹⁰ : il suffit que m ≥ x^(5/11) |
| Taille dérivée de m | 4 | Les quatre mêmes énoncés que dans le premier essai |
| m comparé à m | 4 | Les quatre mêmes endroits |
| Chemin changé par la sonde | 1 | Le même endroit |
| Erreur, hors sonde | 1 | La dernière ligne de la preuve |

- **La dernière ligne.** Son commentaire dit ce qu'elle fait : elle majore un terme en 1/m par un terme en 1/√x. D'après cet essai, c'est le seul endroit où la chaîne doit atteindre √x. Lean n'affiche pas l'inégalité dans les vingt premières lignes de l'erreur : elle n'a pas été recalculée. *Depuis :* elle a été affichée et recalculée. Cette ligne tient dès que m ≥ √x/(log b)^1,8 : à l'échelle la plus favorable, à partir de θ = 0,482 et non de 0,5. Sur la figure ci-dessous, son trait bleu devrait donc partir de 0,482 : voir la section suivante.
- **Les trois autres.** Elles comparent 2^s à k², à k·t et, par h₂³ ≤ (2^s)¹², à une puissance de r. Or 2^s vaut m²² : c'est, à un facteur près, le nombre de places, qui doit dépasser x¹⁰. Il suffit pour cela que m ≥ x^(5/11), soit θ ≥ 0,455. Ces trois-là ont donc de la marge.

![Dix comparaisons sur un axe d'exposants : six traits orange venus de la gauche s'arrêtent juste après 0,5, dont un à rond creux, celui de l'arrondi ; quatre traits bleus partent vers la droite, un depuis 0,5 et trois depuis 0,455 ; une bande grise étroite marque la fenêtre entre 0,5 et 0,51](chaine_deux_cotes.png)

**Le recoupement.** Neuf endroits cèdent dans les deux essais. Ce sont exactement ceux que le programme avait classés, la veille, hors des vraies contraintes : les quatre tailles dérivées de m, les quatre comparaisons de m à lui-même, et l'endroit où la sonde change le chemin. À l'inverse, aucune des six vraies contraintes du premier essai ne cède dans le second, et aucune des trois du second ne cédait dans le premier. Le classement reposait sur un calcul ; Lean le retrouve par une autre voie.

**Ce que ça ne montre pas.**

- **Toujours pas pourquoi ½.** On sait ce que Lean compare, pas pourquoi ces grandeurs ont cette taille. Pour cinq contraintes sur six, nous ne savons pas d'où vient le facteur m. *Depuis :* la section suivante le dit pour deux d'entre elles, et en partie pour les trois autres.
- **D'autres arrondis peuvent se cacher.** Les grandeurs affichées sont celles que Lean compare après les simplifications de chaque preuve. Un arrondi a été vu dans une preuve ; rien ne dit qu'il n'y en a pas dans les autres. *Depuis :* un second a été trouvé, dans la comparaison des rapports de valeurs de Hecke.
- **Un tri étroit.** Seules les applications qui citent directement la taille de m ont été recopiées : 16 sur 31. Celles où m n'entre que par une taille dérivée ne l'ont pas été.
- **Une lecture.** La réduction de chaque grandeur à son terme principal, et les mots « par direction » ou « par relèvement », sont de nous. Aucun mathématicien ne les a relus.
- **La copie ne démontre rien.** Elle contient treize « sorry ». Et ce dossier ne démontre toujours pas l'hypothèse de Riemann.

**La suite possible.** Chercher d'où vient le facteur m dans les cinq contraintes qui tiennent, comme on l'a vu pour la sixième : lire les lemmes qui l'introduisent, c'est-à-dire la définition des budgets de ligne, le lemme sur les normes, le compte des colonnes et des indices. C'est fait : voir « D'où vient le m² : un budget partagé, et un compte ».

Fichiers : [`verification/les_cinq_comparaisons.md`](verification/les_cinq_comparaisons.md) (le rapport : les grandeurs affichées par Lean, les définitions, les six preuves, le but retrouvé, l'essai de la borne basse) ; [`verification/nommer_les_cinq_comparaisons_pour_claude_code.md`](verification/nommer_les_cinq_comparaisons_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce septième rapport). Programme : [`calculs/chaine_deux_cotes.py`](calculs/chaine_deux_cotes.py) (le recoupement des deux essais ; sortie dans [`calculs/chaine_deux_cotes.txt`](calculs/chaine_deux_cotes.txt)).

## D'où vient le m² : un budget partagé, et un compte

**La question.** La section précédente laissait cinq comparaisons de la forme m² ≤ x sans dire d'où vient leur facteur m. Est-ce un compte, une définition, ou un arrondi, comme dans la sixième ? Elle laissait aussi deux contrôles ouverts : l'inégalité de la dernière ligne de la preuve, que Lean n'avait pas affichée, et un signalement de la sonde qu'il fallait écarter à coup sûr.

**La réponse courte.**

- **Deux m, de deux origines.** Dans chacune des cinq comparaisons, un m vient de ce que le budget est commun aux m relèvements de la chaîne. L'autre est un compte qui vaut à peu près m pour chaque relèvement.
- **Le budget est partagé.** Quatre fois sur cinq, le coût est comparé à B₀, le budget divisé par m·k : la part d'un relèvement et d'une unité de rang. La cinquième fois, c'est la perte permise au niveau N qui est définie avec un facteur m.
- **Le compte change à chaque fois.** Les 3m coordonnées d'un espace, le degré d'un déterminant, une part m/k de « poids bas », le logarithme du niveau. Pour une comparaison sur cinq, le rapport ne montre pas ce qui est compté. *Depuis :* pour celle-là, ce n'est pas un compte mais un arrondi (section suivante).
- **Aucun nouvel arrondi n'apparaît**, sauf sur une constante. Mais les preuves longues ne sont recopiées que sur quarante lignes. *Depuis :* il y en avait un, dans les lignes déjà recopiées ; il fallait une définition pour le voir.
- **La dernière ligne a de la marge, comme les autres.** Elle tient dès que m ≥ √x/(log b)^1,8. La chaîne est donc tenue dans une fenêtre autour de √x. Cette fenêtre se referme sur ½ quand ε, l'exposant de log b = x^ε, tend vers 0.
- **Le signalement douteux vient bien de la sonde.** Sans rien affaiblir, elle le produit seule, au même endroit.

**Ce qui a été fait.** Le 20 décembre 2026, Claude Code a suivi une troisième marche à suivre.

1. **Dans le dossier vérifié, monté en lecture seule.** Une commande Lean parcourt le terme de preuve de chacune des cinq déclarations, et liste les déclarations écrites à la main qu'il cite : 48, 338, 293, 286 et 270. Elle garde celles dont l'énoncé cite m ou une grandeur qui en dépend : 3, 17, 15, 24 et 26. Puis Lean affiche l'énoncé, le commentaire et le début de la source de 27 lemmes et définitions nommés d'avance, et la définition de huit ensembles d'indices. Vingt secondes de calcul.
2. **Dans la copie.** D'abord la dernière ligne de la preuve, avec une instruction qui affiche l'inégalité à prouver : une minute. Puis une « passe témoin » : la preuve d'origine, avec la sonde seule, reconstruite en entier en 13 minutes.

Le dossier vérifié est dans l'état du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**Le budget, partagé.** Rappel de la section précédente : le budget d'erreur vaut f·a·(log b)³, avec a voisin de x·b, et B₀ est ce budget divisé par m·k. Le rapport montre à quoi sert B₀. D'après les énoncés recopiés, pour chaque relèvement, du premier au m-ième, la preuve demande que des dénominateurs tiennent dans B₀ par unité de rang, et qu'une norme tienne dans r·B₀. Or r + 1 = k + m, et k dépasse 100·m : r·B₀ vaut donc le budget divisé par m, à un centième près. Chaque relèvement reçoit la même part.

**Les deux m, comparaison par comparaison.** Un programme vérifie que les 33 lignes de Lean sur lesquelles reposent ce tableau et le suivant figurent mot pour mot dans le rapport.

| Comparaison | Le m du partage | L'autre m | Ce qu'il compte |
|---|---|---|---|
| Pertes permises (`Data.sum_allowedLoss_mul_log_le`) | la perte permise au niveau N est définie comme 4·m·f·b ; *depuis :* le lemme lu ensuite ne l'explique pas ; *puis :* un autre l'explique, où Lean énonce une perte d'au plus N^(3·m·f·b) | log N, que Lean borne par e³²·√x·log b | le niveau : son logarithme vaut à peu près m·log b |
| Budgets de ligne (`exists_isFitFamily`) | B₀, pour chaque relèvement | la « perte locale » est définie avec un facteur m/k | sans doute les « poids bas » : une ligne de rang r en a au plus r·m/k, dit un champ de `IsRowType` ; le lien n'est pas montré. *Depuis :* il est établi |
| Rapports de valeurs de Hecke (`Data.heightLe_inv_ratio`) | B₀ | un lemme donne un nombre dont les conjugués valent au plus exp(f·m·b/k) | non montré : la définition qui porte le m/k n'est pas recopiée. *Depuis :* elle ne contient pas m ; c'est un arrondi |
| Formes de comparaison (`normSqAt_comparisonForm_le`) | r·B₀ | la forme est multipliée par une puissance de g ; l'exposant contient 3m fois le nombre de colonnes | les 3m coordonnées d'un espace « porteur », de signature (2m, m) |
| Multiplicateurs de ligne (`Data.lineMultiplier_integral_and_small`) | r·B₀ | un produit de déterminants, de degré au plus 31·m fois leur nombre | le degré de chaque déterminant : au plus 10m + 1, d'après les tailles ci-dessous |

Pour lire ce tableau : le « nombre de colonnes » est celui du poids du relèvement, en une place ; il vaut au plus b₁ + b₂ + h + m·h, la grandeur W de la section précédente, et il y a autant de déterminants que de colonnes. Aux lignes 2 et 3, le coût est compté par unité de rang : d'où un facteur m/k, qui se simplifie contre le 1/(m·k) de B₀ pour donner m². Aux lignes 4 et 5, il est compté pour le rang entier.

À la première ligne, la perte porte aussi un facteur m pour les nombres premiers « courts », ceux qui valent ±1 modulo m. La preuve les écrit m·c ± 1 et retombe sur une somme harmonique : leur rareté paie ce facteur. Il ne reste que le niveau N. C'est notre lecture de trois lignes de la preuve.

**Des espaces taillés pour toute la chaîne.** Le rapport recopie la définition des ensembles d'indices du relèvement numéro j, pour j de 1 à m.

| Ensemble | Ce que c'est, d'après les commentaires de la preuve | Taille |
|---|---|---|
| `Data.LiftIndex` | les numéros des relèvements | m |
| `Data.CarrierIndex` | un espace de signature (2m, m) | 3m |
| `Data.PadIndex` | le « remplissage » de l'espace W_j : un bloc de j éléments et un bloc de 3m − j | 3m |
| `Data.BigIndex` | l'espace V″ : les r indices de W_j, le remplissage et 6m + 1 autres | r + 9m + 1 |
| `Data.LPlusIndex` | un espace défini, L⁺ | 12m + 1 − j |
| `Data.DetIndex` | les déterminants en une place : un par colonne du poids | au plus b₁ + b₂ + h + m·h |

Le programme refait ces comptes sur 1 016 cas. Ils s'accordent avec deux énoncés de Lean : la taille r + 9m + 1, et une bijection entre deux réunions d'ensembles, qui n'est possible que si r + 1 = k + m. Il en tire aussi le degré d'un déterminant. La preuve additionne, colonne par colonne, la taille de V″ moins la longueur de la colonne ; une autre preuve dit que cette longueur va de k − 1 à k + j − 1. La différence vaut donc au plus 10m + 1. La preuve l'arrondit à 31·m. Elle arrondit aussi j·h à m·h dans le nombre de colonnes ; or h vaut 2·r⁸, une puissance de x, très petite devant b. Ces deux arrondis ne touchent qu'une constante ou un terme négligeable.

Ce qui frappe : le numéro j ne change presque rien. Du premier au dernier relèvement, j coordonnées passent d'un bloc du remplissage à l'autre, et c'est tout. Les espaces ont la même taille pour tous : ils dépassent le rang de 3m, de 6m + 1 ou de 9m + 1 indices. Notre lecture : ces espaces sont taillés une fois pour toute la chaîne. Chaque relèvement coûte donc à peu près m, le premier comme le dernier, et il y en a m. D'où le m².

**La dernière ligne, enfin affichée.** Lean en montre l'état complet. On y retrouve le plan des auteurs : log b = x^ε ; une seconde échelle x₁, prise dans une fenêtre ; et, dans un commentaire, ce que la ligne majore : f·(log b)⁵/(m·#thick), où #thick est un nombre de places. Lue en exposants, l'inégalité dit ceci :

- **Le petit côté.** f/#thick vaut au plus (log b)^1,2, à une constante près. Il reste (log b)^6,2/m.
- **Le grand côté.** x^(8ε − ½), c'est-à-dire (log b)⁸/√x : l'exposant final de la preuve.

La ligne tient donc dès que m ≥ √x/(log b)^1,8, à une constante près. Le programme la relit sur ses 192 points : elle passe avec la borne d'origine et cède avec la borne affaiblie de l'essai précédent, comme dans Lean. À l'échelle la plus favorable, elle tiendrait dès θ = 0,482. La section précédente disait que c'était le seul endroit où la chaîne devait atteindre √x. C'est à nuancer : même là, la preuve s'accommoderait d'une chaîne un peu plus courte. C'est le 8ε de son énoncé final qui laisse cette marge.

**La fenêtre.** Si la chaîne avait la longueur m = x^θ, entre quelles valeurs de θ la preuve tiendrait-elle ? Toutes les marges sont des puissances de log b = x^ε. Les bornes sont donc des droites en ε.

![Un coin dont la pointe est en ½ : en abscisse ε de 0 à 0,01, en ordonnée l'exposant θ ; deux traits orange pleins montent depuis ½ jusqu'à 0,510 et 0,509, un trait en pointillé jusqu'à 0,514, un autre en tirets jusqu'à 0,505 ; un trait bleu descend jusqu'à 0,482 ; la zone grise entre le trait bleu et le trait orange plein le plus bas est la fenêtre ; un trait horizontal en ½ marque la preuve](facteur_m.png)

| Comparaison | La chaîne peut aller | Pour ε = 0,01 |
|---|---|---|
| Rapports de valeurs de Hecke ; taille des colonnes (deux arrondis, d'après la section suivante ; en pointillé sur la figure) | jusqu'à θ = ½ + 1,4·ε | 0,514 |
| Pertes permises au niveau N (*depuis :* ni compte ni arrondi établi ; *puis :* un compte de relèvements, lu dans un énoncé) | jusqu'à θ = ½ + 0,97·ε | 0,510 |
| Budgets de ligne ; formes de comparaison ; multiplicateurs de ligne | jusqu'à θ = ½ + 0,9·ε | 0,509 |
| Dernière ligne de la preuve | à partir de θ = ½ − 1,8·ε | 0,482 |
| Trois comparaisons sur le nombre de places | à partir de θ = 5/11 | 0,455 |

La fenêtre va donc de ½ − 1,8·ε à ½ + 0,9·ε. Pour ε = 0,01, le plus grand que la preuve permette : de 0,482 à 0,509. Quand ε tend vers 0, elle se referme sur ½. La preuve, elle, prend m entre √x et 2√x : elle est dans la fenêtre pour tout ε. Deux réserves. La ligne des pertes permises dépend de la seconde échelle : sa pente descend à 0,8 quand log log x₁ est négligeable, ce qui est le cas de la donnée finale de la preuve. Et les tailles que la preuve tire de m sont laissées telles quelles : si le niveau N suivait la longueur de la chaîne, le bord haut descendrait vers ½ + 0,48·ε.

Aucune comparaison ne fixe donc le ½ à elle seule. Il est pris entre des marges qui sont toutes des puissances de log b, et qui se referment quand ε diminue. C'est une lecture de ce calcul, pas un fait vérifié par Lean. *Depuis :* un troisième bord s'ajoute au-dessus, à ½ + 6,2·ε : celui que les ondes des zéros imposent (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »).

**La passe témoin.** La sonde signalait, dans les deux essais, un endroit où elle semblait changer le chemin de la preuve. On l'a fait tourner seule, sans toucher aux bornes de m : la construction va au bout sans erreur, avec une seule marque, au même endroit, et le même but, mot pour mot. Le programme montre que l'inégalité affichée est fausse pour les valeurs permises (elle demanderait m ≤ 6, et m vaut au moins 10 000). La preuve par défaut ne peut donc pas la fermer : dans l'original, cette alternative échoue, et la ligne passe à la suivante. Ce signalement ne comptait pas, et le classement des deux essais tient. Cette dernière déduction vient du calcul : le rapport dit bien que Lean ne l'a pas vérifiée.

**Ce que ça ne montre pas.**

- **Toujours pas pourquoi ½.** On voit par quelles lignes m entre dans les comparaisons, et que leurs marges se referment sur ½. On ne voit pas pourquoi ces coûts sont inévitables, ni comment une autre preuve s'y prendrait. *Depuis :* une réponse partielle. Un coût qui grandit avec m devait exister : sans lui, la dernière ligne affirmerait une chose fausse (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »).
- **Trois pièces manquent.** Elles sont dans le tableau ci-dessous. Tant qu'elles ne sont pas lues, deux des cinq origines restent des suppositions, et une troisième repose sur une définition dont on n'a pas vu la justification. *Depuis :* les trois ont été lues.
- **Des preuves coupées.** Les sources longues ne sont recopiées que sur quarante lignes. Un arrondi comme celui de la sixième comparaison pourrait se cacher dans la suite. *Depuis :* la suite de cinq preuves a été lue ; m n'y est nommé nulle part.
- **Un tri.** La commande ne lit que les termes de preuve, et ne garde que les appuis dont l'énoncé cite l'un de huit noms. Les déclarations de Mathlib ne sont pas comptées.
- **Une lecture.** Les mots « partage », « compte » et « taillés pour toute la chaîne » sont de nous. Aucun mathématicien ne les a relus.
- **La copie ne démontre rien.** Elle contient un « sorry », celui de la passe témoin. Et ce dossier ne démontre toujours pas l'hypothèse de Riemann.

| Ce qui manque | Pour quelle comparaison |
|---|---|
| l'énoncé de `Data.exists_indexDvd_fourierOp_pow` | la perte permise au niveau N : pourquoi 4·m·f·b |
| la définition de `Data.depthLossInt` | les rapports de valeurs de Hecke : d'où vient le m/k |
| la suite de la preuve de `denominatorLe_rowBudget` | les budgets de ligne : le lien entre la perte locale et les poids bas |

**La suite possible.** Lire ces trois pièces : quelques minutes, en lecture seule. Après quoi cette piste, la longueur de la chaîne, serait au bout de ce qu'une lecture d'amateur peut en tirer. C'est fait : voir « Les trois pièces lues : quatre vraies contraintes, deux arrondis ».

Fichiers : [`verification/d_ou_vient_le_facteur_m.md`](verification/d_ou_vient_le_facteur_m.md) (le rapport : les appuis des cinq déclarations, les énoncés et les définitions, les ensembles d'indices, l'état de la dernière ligne, la passe témoin ; un nom de dossier du PC y est masqué, sans autre changement) ; [`verification/chercher_le_facteur_m_pour_claude_code.md`](verification/chercher_le_facteur_m_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce huitième rapport). Programme : [`calculs/facteur_m.py`](calculs/facteur_m.py) (les lignes citées, les comptes d'indices, la dernière ligne, la fenêtre ; sortie dans [`calculs/facteur_m.txt`](calculs/facteur_m.txt)).

## Les trois pièces lues : quatre vraies contraintes, deux arrondis

**La question.** La section précédente laissait trois pièces à lire, une pour chacune de trois comparaisons : l'énoncé d'un lemme, une définition, la fin d'une preuve. Elle laissait aussi deux réserves : des preuves recopiées sur quarante lignes seulement, et des comptes d'indices faits par nous, hors de Lean.

**La réponse courte.**

- **Une surprise : un second arrondi.** La définition qui manquait ne contient pas m. Dans la comparaison des rapports de valeurs de Hecke, le facteur m remplace 120·log(2b), un nombre bien plus petit. Sans cet arrondi, la comparaison tiendrait jusqu'à θ = 1,018 environ, et non 0,514.
- **Il reste quatre vraies contraintes en m² ≤ x, sur six.** Pour les quatre, on sait maintenant ce que compte chaque m. *Depuis :* trois seulement, et une quatrième indécise : notre lecture des pertes permises était fausse sur un point (« Le second arrondi, affiché par Lean ; et une correction »). *Puis :* quatre de nouveau, dont deux avec une réserve, par un autre lemme (« Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte »).
- **Pertes permises au niveau N.** Le facteur m compte les applications d'un opérateur : la preuve l'applique ϱ + 1 fois, et m = 2ϱ + 2. *Depuis :* c'est vrai dans ce lemme, mais il n'explique pas le 4·m·f·b. *Puis :* un autre lemme l'explique.
- **Budgets de ligne.** Le lien supposé est établi. Le compte des « sauts bas » d'une ligne ne sert qu'à un endroit de toute la preuve : dans le lemme qui borne la perte portant le facteur m/k.
- **Cinq comptes acceptés par Lean.** Les tailles 3m, 3m, 6m + 1 et 12m + 1 − j, et le degré 10m + 1 : ce ne sont plus seulement nos calculs.
- **Les cinq preuves coupées ont été lues jusqu'au bout.** Dans leurs 207 dernières lignes, m n'est nommé nulle part.
- **La fenêtre ne change pas.** Ses bords sont de vraies contraintes.

**Ce qui a été fait.** Le 20 décembre 2026, Claude Code a suivi une quatrième marche à suivre, tout entière dans le dossier vérifié, monté en lecture seule. Lean a affiché l'énoncé, le commentaire et la source de 21 déclarations. La fin de cinq preuves a été recopiée : 207 lignes. Enfin Lean a lu un petit fichier d'appoint, hors du dépôt : cinq énoncés, sans « sorry » ni axiome ajouté. Rien n'a été reconstruit, et la copie n'a pas été touchée. Le dossier vérifié est dans l'état du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**Pertes permises : un opérateur appliqué ϱ + 1 fois.** Le lemme qui manquait parle d'un opérateur, que la preuve appelle opérateur de Fourier, et qu'elle applique ϱ + 1 fois. Il dit qu'on y perd au plus N^e, où e vaut au plus 4·m·f·b fois la dimension de l'espace des colonnes. Sa preuve est une récurrence sur le nombre d'applications : elle prend e = t·(ϱ + 2), où t est une somme de poids, le prix d'une application. Or m = 2ϱ + 2 : ϱ + 2 vaut m/2 + 1. Le m de 4·m·f·b compte donc des applications, et 4·f·b majore le prix de chacune, à un facteur 2 près. Le lemme qui borne ce prix n'est que nommé dans le rapport. *Depuis :* « à un facteur 2 près » était faux. Lean compare a·(ϱ + 2) à 4·k·m·b : le prix d'une application est plus petit que 4·f·b d'un facteur x⁴ environ, et ce lemme n'explique pas la perte permise.

**Rapports de valeurs de Hecke : un arrondi.** La définition qui manquait tient en une ligne : le carré d'un produit de c entiers consécutifs, dont le dernier est n, avec c voisin de 60·b/k. Elle cite b et k, pas m. Son logarithme vaut à peu près 2·c·log n : le programme le vérifie sur cinq exemples exacts, où le rapport des deux va de 0,95 à 1,00. Le lemme prend n au plus égal à 2b : cela fait au plus 120·(b/k)·log(2b), à peu près. Il multiplie f nombres de cette taille, et annonce pourtant une borne en exp(f·m·b/k). Le facteur m y remplace donc 120·log(2b). La marge est énorme : m dépasse ce qu'il remplace d'un facteur x^0,49 au moins.

Ce que ça change pour la comparaison qui s'en sert :

| | La comparaison tient jusqu'à θ = |
|---|---|
| telle que Lean la vérifie, avec l'arrondi | 0,514 |
| si le lemme annonçait la taille que sa définition permet | 1,018, soit 1 + 1,8·ε |
| pour mémoire : la comparaison sur la taille des colonnes, sans son arrondi | 1,018 |

Les deux comparaisons se ressemblent. Dans chacune, la preuve a majoré un logarithme par m, sans doute pour faire court : elle peut se le permettre, puisque m vaut √x et que le budget suffit. Elles ne tiennent donc pas la chaîne à √x par nécessité. C'est notre calcul, fait à partir de la définition : Lean n'a pas affiché la comparaison de ce lemme.

**Budgets de ligne : le chemin.** La section précédente supposait que le m/k de la « perte locale » comptait les « poids bas » d'une ligne ; la preuve les appelle des sauts. Le rapport donne de quoi suivre le chemin, par les énoncés et par leurs citeurs.

| Déclaration | Ce qu'elle dit |
|---|---|
| `IsRowType.card_low_le` | une ligne de rang r a au plus r·m/k sauts bas par plongement |
| `block_defect_le_at_place` | la perte en une place vaut au plus le rang fois la perte locale |
| `sum_blockLoss_le` | les pertes des blocs font au plus 4·r·f fois la perte locale |
| `ribet_columns` | la valuation d'un déterminant vaut au plus r fois le budget de ligne |
| `denominatorLe_rowBudget` | le dénominateur vaut au plus r·β·log ℓ, où β est le budget de ligne |
| `exists_isFitFamily` | la somme des budgets de ligne, pondérés par log ℓ, doit tenir dans B₀ |

Le premier maillon ne sert qu'au deuxième : dans tout le dépôt, ce champ n'a qu'un citeur. Et le deuxième conclut par une longueur exprimée avec la perte locale, celle qui est définie avec m/k. Le m/k des budgets de ligne est donc bien la part des sauts bas. Des cinq liens de ce chemin, trois sont attestés par un citeur ou par une ligne de preuve ; les deux du milieu sont lus dans les énoncés, où passent les mêmes grandeurs. *Depuis :* ils sont attestés aussi, chacun par un citeur unique. La définition du dénominateur confirme aussi le « par unité de rang » de la section précédente : sa borne est l'exponentielle d'une dimension, fois le rang, fois β.

**Cinq comptes acceptés par Lean.** Un fichier d'appoint, hors du dépôt, énonce cinq de nos comptes et les démontre à partir des définitions de la preuve.

| Énoncé soumis à Lean | En clair | Verdict |
|---|---|---|
| `Fintype.card D.CarrierIndex = 3 * D.m` | l'ensemble porteur a 3m éléments | accepté |
| `Fintype.card (Data.PadIndex j) = 3 * D.m` | le remplissage a 3m éléments, quel que soit j | accepté, preuve changée |
| `Fintype.card D.FlatIndex = 6 * D.m + 1` | il y a 6m + 1 indices plats | accepté |
| `Fintype.card (Data.LPlusIndex j) + ↑j = 12 * D.m + 1` | l'espace L⁺ a 12m + 1 − j éléments | accepté, preuve changée |
| `Fintype.card (Data.BigIndex j) - h ≤ 10 * D.m + 1` | le degré d'un déterminant vaut au plus 10m + 1 | accepté |

Les énoncés sont ceux que nous avions proposés ; aucun n'a été touché. Deux des preuves proposées étaient fausses : Lean les a refusées, et Claude Code les a corrigées au second essai. Les cinq ne dépendent que des trois axiomes habituels. Le cinquième vaut sous une hypothèse, lue dans une preuve et non vérifiée à part : la colonne a une longueur d'au moins k − 1.

**Le bilan des six comparaisons.**

| Comparaison | Un m | L'autre m | Nature | Ce qui l'appuie |
|---|---|---|---|---|
| Pertes permises au niveau N | les applications d'un opérateur : ϱ + 2, soit m/2 + 1 | le logarithme du niveau, voisin de m·log b | deux comptes ; *depuis :* indécise ; *puis :* deux comptes, par un autre lemme | énoncé et preuve lus ; *depuis :* comparaison affichée, avec une marge de x⁴ ; *puis :* l'énoncé de l'autre lemme, affiché |
| Budgets de ligne | le partage du budget | au plus r·m/k sauts bas par ligne ; *depuis :* au plus m par plongement, d'après le lemme qui l'établit | partage et compte | le chemin ci-dessus |
| Formes de comparaison | le partage du budget | 3m coordonnées | partage et compte | compte accepté par Lean |
| Multiplicateurs de ligne | le partage du budget | le degré d'un déterminant, au plus 10m + 1 | partage et compte | compte accepté par Lean |
| Rapports de valeurs de Hecke | le partage du budget | 120·log(2b), arrondi à m | partage et **arrondi** | définition lue, calcul de nous ; *depuis :* comparaison affichée par Lean |
| Taille des colonnes | une somme de m termes | un logarithme, arrondi à m | compte et **arrondi** | comparaison affichée par Lean |

Les quatre premières sont celles que la figure de la section précédente trace en traits pleins : trois forment le bord de la fenêtre, à ½ + 0,9·ε, et la quatrième est juste au-dessus. *Depuis :* la quatrième, celle des pertes permises, est indécise. *Puis :* elle ne l'est plus. La fenêtre laissée à la chaîne ne change donc pas. La figure a été retracée : les deux comparaisons arrondies y sont maintenant en pointillé.

**Ce que ça ne montre pas.**

- **Toujours pas pourquoi ½.** On sait ce que compte chaque m dans quatre comparaisons. *Depuis :* dans trois. On ne sait pas pourquoi ces comptes valent m, ni si une autre preuve s'en passerait.
- **Le second arrondi est notre calcul.** Lean n'a pas affiché la comparaison du lemme sur les jets. Nous avons mesuré la définition ; l'autre facteur du nombre en jeu, que la preuve borne par une exponentielle de la constante c, n'est pas mesuré ici. *Depuis :* Lean a affiché cette comparaison, et l'autre facteur est négligeable.
- **« Vraie contrainte » veut dire : aucun arrondi vu.** Deux preuves du chemin des budgets de ligne ne sont pas recopiées, ni le lemme qui borne le prix d'une application. Et dans les lignes lues, trois comparaisons de tailles figurent sans que Lean en affiche le contenu.
- **Les cinq comptes sont des tailles d'ensembles.** Ils ne disent rien de ce que ces ensembles font dans la preuve.
- **Une lecture.** Les mots « partage », « compte », « arrondi » et « vraie contrainte » sont de nous. Aucun mathématicien ne les a relus.
- **Rien ici ne démontre l'hypothèse de Riemann.** C'est la preuve des autres, lue par morceaux.

**La suite possible.** Faire afficher par Lean la comparaison du lemme sur les jets, avec la commande déjà écrite pour la section « Ce que Lean compare, et l'autre côté de l'étau » : on y lirait la grandeur que m remplace, et le second arrondi ne reposerait plus sur notre seul calcul. Quelques minutes, en lecture seule. C'est fait : voir « Le second arrondi, affiché par Lean ; et une correction ».

Fichiers : [`verification/les_trois_pieces.md`](verification/les_trois_pieces.md) (le rapport : les trois pièces, la fin de cinq preuves, le fichier des cinq comptes et les réponses de Lean) ; [`verification/lire_les_trois_pieces_pour_claude_code.md`](verification/lire_les_trois_pieces_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce neuvième rapport). Programme : [`calculs/trois_pieces.py`](calculs/trois_pieces.py) (les lignes citées, la mesure de la définition, la comparaison sans son arrondi, le chemin, les cinq comptes ; sortie dans [`calculs/trois_pieces.txt`](calculs/trois_pieces.txt)).

## Le second arrondi, affiché par Lean ; et une correction

**La question.** La section précédente concluait à un second arrondi par un calcul fait hors de Lean. Elle laissait aussi quatre réserves : un facteur non mesuré, deux liens d'un chemin lus dans les énoncés seulement, des comparaisons de tailles dont Lean n'avait pas affiché le contenu, et un lemme seulement nommé.

**La réponse courte.**

- **Le second arrondi est confirmé.** Lean affiche la comparaison : d'un côté le logarithme d'un produit, de l'autre f·m·b/k. Le facteur m y majore bien 120·log(2b), à peu près.
- **Une erreur de la section précédente est corrigée.** Elle disait qu'un lemme expliquait la perte permise au niveau N « à un facteur 2 près ». C'est faux : Lean y montre une marge de x⁴. La comparaison des pertes permises redevient indécise. *Depuis :* un autre lemme la tranche (« Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte »).
- **Le bilan : trois vraies contraintes établies, deux arrondis, une comparaison indécise.** La fenêtre laissée à la chaîne ne change pas. *Depuis :* quatre vraies contraintes, dont deux avec une réserve, et deux arrondis.
- **Une taille de plus est vérifiée par Lean** : celle de la définition sur laquelle reposait notre calcul.
- **Le facteur non mesuré est négligeable** : une puissance de x, sans b ni m.
- **Le chemin des budgets de ligne est attesté d'un bout à l'autre.** Mais un logarithme de plus y est comparé à m, et son rôle n'est pas connu. *Depuis :* c'est un troisième arrondi, dans un terme qui ne porte aucune des six comparaisons.

**Ce qui a été fait.** Le 20 décembre 2026, Claude Code a suivi une cinquième marche à suivre, tout entière dans le dossier vérifié, monté en lecture seule. La commande écrite pour la section « Ce que Lean compare, et l'autre côté de l'étau » a été relancée sur six lemmes, avec deux indicateurs de plus : elle y trouve 23 comparaisons de tailles, dont 9 où m ou ϱ figure. Lean a aussi affiché quelques énoncés et les citeurs de deux lemmes, puis lu un fichier d'appoint d'un seul énoncé. Rien n'a été reconstruit, et la copie n'a pas été touchée. Le dossier vérifié est dans l'état du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**Le second arrondi, tel que Lean l'affiche.** Dans le lemme sur les jets, une seule comparaison de tailles porte m : celle de la ligne 48, comme prévu.

| Côté | Ce que Lean compare |
|---|---|
| le petit | le logarithme de g^(24f) fois ((⌈2b⌉ + c)^c)², ce dernier élevé à la puissance du nombre de places ; plus un terme sans b ni m |
| le grand | f·m·b/k |

Ici c vaut ⌈60·b/k⌉, comme dans la définition lue à la section précédente. Le terme principal du petit côté est 2·c·f·log(2b + c), soit 120·f·(b/k)·log(2b) à peu près. Lean compare donc bien 120·log(2b), à peu près, à m. Ses propres exposants le disent aussi : ce que m remplace est au plus (log b)^1,2, à une constante près, et m le dépasse d'un facteur x^0,49 au moins. Si m valait x^θ, cette comparaison tiendrait dès θ = 0,012 à l'échelle la plus favorable.

La comparaison qui se sert de ce lemme tient jusqu'à θ = 0,514 telle que Lean la vérifie. Si le lemme annonçait le petit côté de sa propre comparaison au lieu de f·m·b/k, elle tiendrait jusqu'à θ = 1,018, d'après les exposants de Lean. C'est le nombre que la section précédente tirait de notre mesure.

**Une taille vérifiée par Lean, et l'autre facteur.** Notre mesure reposait sur ceci : la définition lue à la section précédente pèse au plus (n + c)^(2c). Lean accepte cet énoncé tel que nous l'avions proposé, dans un fichier d'appoint. La preuve proposée était fausse : il a fallu les trois essais permis, sans toucher à l'énoncé. Quant à l'autre facteur du nombre que ce lemme construit, son énoncé le borne par une exponentielle d'une puissance de x, sans b ni m. D'après les exposants de Lean, il pèse moins d'un milliardième du premier.

**Une correction : les pertes permises au niveau N.** La section précédente lisait un lemme sur un opérateur appliqué ϱ + 1 fois, et en concluait : le m de 4·m·f·b compte ces applications, et 4·f·b majore le prix de chacune « à un facteur 2 près ». La première moitié tient. La seconde était une supposition, écrite comme un fait. Lean affiche l'unique comparaison de ce lemme :

| Côté | Ce que Lean compare |
|---|---|
| le petit | a·(ϱ + 2) |
| le grand | 4·k·m·b |

Les deux côtés portent un facteur voisin de m, puisque ϱ + 2 vaut m/2 + 1 : la longueur de la chaîne n'y joue pas. Et comme a vaut x·b et k à peu près x⁵, la comparaison tient avec une marge de x⁴ : c'est ce que disent les exposants de Lean, à une constante près. Le prix d'une application est donc plus petit que 4·f·b d'un facteur x⁴ environ. Ce lemme n'explique pas pourquoi la perte permise au niveau N vaut 4·m·f·b.

Cette perte sert aussi ailleurs : elle borne une valuation, par un autre lemme, que nous n'avons pas lu. C'est peut-être là qu'elle est nécessaire. Nous ne le savons pas : la comparaison des pertes permises n'est ni une vraie contrainte établie, ni un arrondi établi. *Depuis :* c'est bien là. Lean y énonce une perte d'au plus N^(3·m·f·b), pour 4·m·f·b permis.

**Budgets de ligne : le chemin attesté, et un logarithme de plus.** Les deux liens du milieu, lus jusqu'ici dans les énoncés, sont attestés : chacun des deux lemmes n'a qu'un citeur, le suivant du chemin. Les quatre lemmes du milieu du chemin font 14, 0, 3 et 2 comparaisons de tailles. Seules sept, toutes dans le deuxième maillon, portent m.

| Ce que Lean compare | Si m valait x^θ, à l'échelle la plus favorable |
|---|---|
| une puissance de x, à 10⁶·(m/k)·b₁/t | tient pour tout θ |
| b₁ + m·h + h₂ + une puissance de x, à l'un des nombres g de la preuve (deux fois, la seconde avec b₂) | tient pour tout θ |
| 99·((k·t)² + … + m), à h₂ | tient jusqu'à θ = 40 |
| m·h + h₂, à h₂² + 1 | tient jusqu'à θ = 40 |
| h₂³, à (2^s)¹² | tient à partir de θ = 5/11 : déjà connue |
| 2·log(4·b₁), à m | tient à partir de θ = 0,010 : nouvelle |

Aucune ne limite la chaîne près de √x. La dernière demande seulement que m soit grand. Mais c'est encore un logarithme comparé à m, et nous ne savons pas à quoi elle sert : c'est une condition d'un lemme plus profond, auquel la preuve passe m, h₂ et le nombre de sauts bas permis, et dont l'énoncé n'est pas recopié. On ne peut donc pas exclure que m y majore un logarithme, comme dans les deux arrondis. *Depuis :* c'est le cas, mais dans un terme qui pèse peu.

**Le bilan des six comparaisons.**

| Comparaison | D'où vient son m² | Statut | Ce qui l'appuie |
|---|---|---|---|
| Formes de comparaison | le partage du budget, et un compte : 3m coordonnées | vraie contrainte | compte accepté par Lean |
| Multiplicateurs de ligne | le partage du budget, et un compte : un degré d'au plus 10m + 1 | vraie contrainte | compte accepté par Lean |
| Budgets de ligne | le partage du budget, et un compte : les sauts bas | vraie contrainte, avec une réserve | chemin attesté ; un logarithme comparé à m, de rôle inconnu ; *depuis :* un troisième arrondi, dans un terme qui pèse peu |
| Pertes permises au niveau N | inconnu ; *depuis :* un compte de relèvements | **indécise** ; *depuis :* vraie contrainte, avec une réserve | le lemme lu laisse une marge de x⁴ ; l'autre n'est pas lu ; *depuis :* il l'est |
| Rapports de valeurs de Hecke | le partage du budget, et un **arrondi** | arrondi | comparaison affichée par Lean |
| Taille des colonnes | un compte, et un **arrondi** | arrondi | comparaison affichée par Lean |

Les trois premières forment le bord de la fenêtre laissée à la chaîne, à ½ + 0,9·ε. La fenêtre ne change donc pas. La figure a été retracée : le trait des pertes permises y porte maintenant la mention « ni compte ni arrondi établi ». *Depuis :* elle l'a été encore, et la mention est « un compte de relèvements, lu dans un énoncé ».

**Ce que ça ne montre pas.**

- **Toujours pas pourquoi ½.** Trois comparaisons tiennent la chaîne à √x par un compte que Lean vérifie ou qu'un chemin atteste. On ne sait pas pourquoi ces comptes valent m, ni si une autre preuve s'en passerait.
- **Une comparaison est indécise, une autre a une réserve.** Pour chacune, il manque un énoncé : ils sont dans le tableau ci-dessous. *Depuis :* les deux énoncés ont été lus.
- **« Vraie contrainte » veut dire : aucun arrondi vu** dans les comparaisons que Lean affiche pour les lemmes lus. Les lemmes plus profonds ne sont pas explorés. On ne sait pas non plus qui établit le compte des sauts bas. *Depuis :* un lemme de dix lignes, et le compte vaut m.
- **Notre lecture se trompe.** La section précédente contenait une erreur, corrigée ici parce que Lean a affiché la comparaison. Il peut en rester d'autres là où il ne l'a pas fait.
- **Une lecture.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.** C'est la preuve des autres, lue par morceaux.

| Ce qui manque | Pour quelle comparaison |
|---|---|
| l'énoncé de `Data.gaugeLe_Bmu_at_N` | les pertes permises au niveau N : la valuation qu'elles bornent a-t-elle besoin de 4·m·f·b ? |
| l'énoncé de `crystalline_defect_le` | les budgets de ligne : à quoi sert la condition 2·log(4·b₁) < m ? |

**La suite possible.** Lire ces deux énoncés, et faire afficher leurs comparaisons de tailles : quelques minutes, en lecture seule, avec les commandes déjà écrites. C'est fait : voir « Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte ».

Fichiers : [`verification/le_second_arrondi.md`](verification/le_second_arrondi.md) (le rapport : les comparaisons de six lemmes, des énoncés, des citeurs, le fichier de la taille et les réponses de Lean) ; [`verification/afficher_le_second_arrondi_pour_claude_code.md`](verification/afficher_le_second_arrondi_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce dixième rapport). Programme : [`calculs/second_arrondi.py`](calculs/second_arrondi.py) (les lignes citées, les comparaisons relues, les seuils, la correction ; sortie dans [`calculs/second_arrondi.txt`](calculs/second_arrondi.txt)).

## « Démontre-la, ou réfute-la » : la méthode de Stepanov, exécutée, et d'où vient le ½

![Quatre panneaux. A : pour p = 401, la borne garantie par la démonstration et la borne certifiée par le meilleur polynôme, en fonction de la multiplicité ; toutes deux ont un minimum près de √p, au-dessus de la borne de Weil et de la vérité. B : les bornes certifiées pour plusieurs p, ramenées à √p, se superposent en une seule courbe en forme de cuvette. C : le nombre d'équations comptées par la démonstration grandit comme le carré de la multiplicité, le rang réel beaucoup moins, et presque pas pour le degré 3. D : la fenêtre des multiplicités acceptables, en exposant de p, se referme sur ½ quand p grandit](stepanov.png)

**La demande** (20 décembre 2026) : démontrer l'hypothèse de Riemann, ou démontrer qu'elle est fausse, en prenant le temps qu'il faut et en s'appuyant sur tout le dossier.

**La réponse courte.**

- **La réfuter : non.** Une réfutation serait un zéro hors de la droite. Lean a accepté la preuve qu'il n'y en a pas, et notre machine l'a revérifiée. Les deux ne peuvent pas tenir ensemble, sauf erreur commune aux cinq vérificateurs, ou contradiction dans les mathématiques elles-mêmes. Notre propre recherche d'un zéro fautif s'était arrêtée à 248 008 025 zéros, tous sur la droite (« Et si elle était fausse ? »).
- **La démontrer une seconde fois : non plus.** La preuve fait 113 000 lignes, dans quatre spécialités. Ce dossier en a lu les énoncés et des comparaisons de tailles, rien de plus.
- **Ce qu'on démontre ici en entier : le premier cas d'une hypothèse voisine, celle des courbes.** C'est la méthode de Stepanov (1969). D'après l'auteur de la preuve de novembre, celle-ci en descend : chaque relèvement de sa chaîne imite ce que Stepanov appelle une multiplicité. La démonstration tient en sept pas. Un programme l'exécute, et vérifie chaque cas point par point.
- **Dans ce cas, on sait d'où vient le ½.** La borne a la forme p/ℓ + ℓ, où ℓ est la multiplicité : un gain contre un prix. Ils s'équilibrent pour ℓ voisin de √p. Pour la preuve de novembre, ce dossier laisse cette question ouverte depuis cinq sections ; ici, elle a une réponse complète. *Depuis :* pour la preuve de novembre, une réponse partielle, de la même forme : un gain en 1/m contre un prix en m (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »).
- **On y retrouve nos « arrondis ».** Une part du prix en ℓ² que la démonstration compte n'existe pas : le rang mesuré est plus petit. Il reste pourtant une vraie contrainte de la même forme.
- **Rien de cela ne touche à ζ.** C'est un théorème connu, sur des courbes.

**Le théorème.** Soit p un nombre premier impair, f un polynôme de degré impair d modulo p, et N le nombre de couples (x, y) modulo p tels que y² = f(x). Pour tout entier ℓ avec 1 ≤ ℓ < p − d :

> |N − p| ≤ 2d + (d + 1)·p/ℓ + d·ℓ·p/(p − d − ℓ).

Le hasard donnerait N = p : pour chaque x, f(x) est un carré une fois sur deux, et un carré a deux racines. Le théorème dit que N ne s'en écarte que d'un multiple de √p : avec ℓ voisin de √p, le second membre vaut à peu près (2d + 1)·√p.

**La démonstration, en sept pas.** Tous les calculs se font modulo p.

1. **Un test pour les carrés.** On pose g = f^((p−1)/2). En chaque x, g vaut 1 si f(x) est un carré non nul, −1 si f(x) n'est pas un carré, 0 si f(x) = 0 : c'est le critère d'Euler. Soient A₊, A₋ et A₀ les nombres de x de chaque sorte : A₊ + A₋ + A₀ = p, et N = 2·A₊ + A₀. Il suffit de majorer A₊ + A₀ et A₋ + A₀ par p/2 + E, avec E = d + (d + 1)·p/(2ℓ) + d·ℓ·p/(2(p − d − ℓ)). Alors N ≤ 2(A₊ + A₀) ≤ p + 2E, et N = 2p − A₀ − 2·A₋ ≥ 2p − 2(A₋ + A₀) ≥ p − 2E.
2. **Le polynôme auxiliaire.** On fixe un signe e, +1 ou −1, et on pose K = (p − d)/2. On cherche F = f^ℓ · Σ (r_j + s_j·g)·x^(pj), la somme portant sur j = 0, …, J − 1, où les r_j et les s_j sont des polynômes de degré inférieur à K. Cela fait 2JK coefficients inconnus.
3. **Dériver ne touche pas aux puissances x^(pj).** Modulo p, la dérivée de x^(pj) est nulle, et f·g′ = −½·f′·g. La dérivée k-ième de F est donc f^(ℓ−k) · Σ (R_jk + S_jk·g)·x^(pj), où R_jk et S_jk sont des polynômes de degré inférieur à K + k(d − 1), dont les coefficients sont des combinaisons linéaires des inconnues. La règle, d'un ordre au suivant : R devient (ℓ − k)·f′·R + f·R′, et S devient (ℓ − k − ½)·f′·S + f·S′.
4. **Aux points.** En un x où g(x) = e, on a x^p = x : c'est le petit théorème de Fermat. La dérivée k-ième de F y vaut donc f(x)^(ℓ−k)·Q_k(x), où Q_k = Σ (R_jk + e·S_jk)·x^j est un polynôme de degré inférieur à K + J − 1 + k(d − 1). Si Q_0, …, Q_(ℓ−1) sont tous le polynôme nul, F et ses ℓ − 1 premières dérivées s'annulent en ces points ; et aussi là où f(x) = 0, grâce au facteur f^(ℓ−k). Comme ℓ ne dépasse pas p, chacun de ces A₊ + A₀ points (ou A₋ + A₀, selon e) est une racine de F de multiplicité ℓ au moins.
5. **Compter.** « Q_k est nul » fait au plus K + J − 1 + k(d − 1) équations linéaires ; en tout, ℓ(K + J − 1) + (d − 1)·ℓ(ℓ − 1)/2. Dès que 2JK dépasse ce nombre, il y a une solution non nulle. Le plus petit J qui convient vérifie J − 1 ≤ ℓ/2 + ℓ·(dℓ − d − 1)/(2(p − d − ℓ)).
6. **F n'est pas nul.** Posons A = Σ r_j·x^(pj) et B = Σ s_j·x^(pj). Tout polynôme s'écrit d'une seule façon Σ h_n(x)·x^(pn), avec des blocs h_n de degré inférieur à p : A et B ne sont donc pas nuls tous les deux. Si F était nul, on aurait A = −g·B, d'où f·A² = f^p·B² = f(x^p)·B², car élever à la puissance p, modulo p, revient à remplacer x par x^p. Ni A ni B ne serait nul. Comme 2(K − 1) + d est inférieur à p, les deux membres sont déjà écrits en blocs. Le premier bloc non nul est f·r² à gauche, où r est le premier r_j non nul : son degré est impair. À droite, c'est une constante fois s², où s est le premier s_j non nul : son degré est pair. C'est impossible.
7. **Conclure.** Un polynôme non nul n'a pas plus de racines que son degré, multiplicités comprises : ℓ·(A₊ + A₀) ≤ ℓd + (K − 1) + (p − 1)·d/2 + p(J − 1), et de même avec A₋. On divise par ℓ et on remplace J par sa borne : il vient p/2 + E. ∎

Le degré impair sert au pas 6 : il empêche f d'être un carré, auquel cas le théorème serait faux. La limite K < p/2 y sert aussi : les blocs ne doivent pas déborder l'un sur l'autre.

**Sur les corps à pⁿ éléments.** La même page vaut sur le corps à q = pⁿ éléments, en lisant q à la place de p, à un changement près. Quand ℓ dépasse p, la dérivée k-ième ne détecte plus les racines multiples ; on la remplace par la dérivée « divisée » de Hasse, qui envoie x^n sur C(n, k)·x^(n−k). Un second programme le fait sur les corps à 25, 27, 49, 81 et 125 éléments : 36 polynômes construits, tous vérifiés, y compris quand ℓ dépasse p. C'est le théorème de Stepanov et de Schmidt ; ici, ce ne sont que des exemples.

**Pourquoi c'est une hypothèse de Riemann.** Chaque courbe a sa fonction zêta, fabriquée avec les nombres N_n de solutions sur les corps à pⁿ éléments (section « Copier les démonstrations »). Quand f n'a pas de facteur carré, ses zéros sont tous sur la droite ½ exactement quand |N_n − pⁿ| ≤ (d − 1)·p^(n/2) pour tout n : c'est le théorème de Weil (1948). Le théorème ci-dessus en est le cas n = 1, avec le bon exposant et une moins bonne constante : 2d + 1 au lieu de d − 1. De la borne pour tous les n, même avec une mauvaise constante, la théorie de la fonction zêta des courbes tire l'énoncé exact : cette partie-là n'est pas refaite ici.

**Ce que fait le programme.** Pour p donné, il exécute la démonstration. Pour ℓ = 1, 2, 3…, il écrit les équations du pas 4, les résout modulo p, garde la solution de plus petit degré, construit F, puis divise F par (x − a), ℓ fois de suite, pour chaque point a : la vérification ne s'appuie pas sur la démonstration.

| p | f | N − p | Borne garantie | Borne certifiée | Borne de Weil | Degré de F | Inconnues |
|---|---|---|---|---|---|---|---|
| 101 | x³ + x + 1 | +3 | 55, soit 5,5·√p | 25, soit 2,5·√p, pour ℓ = 8 | 20,1 | 510 | 9 506 |
| 199 | x³ + x + 1 | +18 | 79, soit 5,6·√p | 33, soit 2,3·√p, pour ℓ = 12 | 28,2 | 1 401 | 8 036 |
| 401 | x³ + x + 1 | +30 | 105, soit 5,2·√p | 45, soit 2,2·√p, pour ℓ = 17 | 40,0 | 3 804 | 15 522 |
| 1 009 | x³ + x + 1 | +24 | 159, soit 5,0·√p | 69, soit 2,2·√p, pour ℓ = 26 | 63,5 | 14 037 | 21 126 |
| 199 | x⁵ + 3x³ + x + 2 | +7 | 135, soit 9,6·√p | 67, soit 4,7·√p, pour ℓ = 12 | 56,4 | 1 605 | 12 222 |

- **Garantie** : ce que la démonstration assure avant tout calcul, avec ses entiers exacts. Elle vaut entre 5,0 et 5,6 fois √p pour le degré 3.
- **Certifiée** : tirée du polynôme de plus petit degré que le programme trouve, pour e = +1 et pour e = −1. Elle ne vaut que pour ce cas, mais elle est vérifiée. Elle vaut entre 2,2 et 2,5 fois √p : tout près de la borne de Weil, 2·√p.
- **En tout, 490 polynômes construits**, et autant de vérifications réussies. Pour p = 1 009, le calcul s'arrête à ℓ = 31, juste avant √p : c'est le plus gros système, 21 126 inconnues.
- **L'inégalité elle-même a été essayée à part**, en comptant les points : 4 488 courbes tirées au hasard, de degré 1 à 9, pour tous les nombres premiers p de 7 à 2 000. Elle tient partout ; le plus grand écart atteint 31 % du second membre.

**D'où vient le ½.** Dans le second membre, deux termes dépendent de ℓ.

- **Le gain, (d + 1)·p/ℓ.** Chaque point compte ℓ fois dans le degré de F : plus la multiplicité est grande, mieux le degré borne le nombre de points.
- **Le prix, d·ℓ.** Chaque ordre de dérivation ajoute ses équations, et le k-ième en coûte k(d − 1) de plus que le premier. Il faut donc plus de blocs, et le degré de F grandit.

Trop petite, la multiplicité ne gagne pas assez ; trop grande, elle coûte trop. Le minimum est en ℓ voisin de √((d + 1)·p/d) : c'est √p, à une constante près. Les bornes certifiées font de même (figure, A). Leur meilleure multiplicité vaut 0,80, 0,85, 0,85 et 0,82 fois √p pour p = 101, 199, 401 et 1 009. Ramenées à √p, leurs courbes se superposent (figure, B) : tout se compte en √p.

**La fenêtre.** Si l'on tolère une borne double de la meilleure, la multiplicité peut s'écarter de l'optimum d'un facteur 3,7 de chaque côté. Mesurée sur les bornes certifiées, la fenêtre va de 3 à 28 pour p = 101 ; de 4 à 43 pour p = 199 ; de 6 à 60 au moins pour p = 401. En exposant de p, elle se referme sur ½ comme 1/ln p (figure, D) :

| p | Exposant de la meilleure multiplicité | Fenêtre du théorème, en exposant de p |
|---|---|---|
| 10² | 0,499 | de 0,24 à 0,74 |
| 10³ | 0,515 | de 0,33 à 0,70 |
| 10⁶ | 0,510 | de 0,42 à 0,61 |
| 10⁹ | 0,507 | de 0,44 à 0,57 |
| 10¹² | 0,505 | de 0,46 à 0,55 |

**Vraie contrainte, ou arrondi ?** Le compte du pas 5 est généreux. Dans les 490 systèmes résolus, exactement (d + 1)/2 · ⌊(ℓ − 1)²/2⌋ équations sont liées aux autres. Pour p = 401 et ℓ = 60 : 17 760 équations comptées, 14 280 indépendantes.

- **Le prix que la démonstration compte vaut (d − 1)/2 fois ℓ². Le prix réel vaut (d − 3)/4 fois ℓ².** Pour le degré 3, il est nul : ce terme du décompte est tout entier un arrondi (figure, C).
- **Il reste pourtant un prix.** Chaque ordre de dérivation coûte aussi J équations, et J vaut à peu près ℓ/2. La borne certifiée garde donc un minimum près de √p.
- **L'arrondi coûte une constante, pas l'exposant.** La garantie vaut environ 5·√p, la borne certifiée environ 2,3·√p, et la vérité est sous 2·√p.

La règle des équations liées est une mesure. Nous ne l'avons pas démontrée.

**Le parallèle avec la preuve de novembre.**

| | Dans la méthode de Stepanov | Dans la preuve de novembre, telle que ce dossier l'a lue |
|---|---|---|
| Ce qui se répète | la multiplicité ℓ | la longueur m de la chaîne de relèvements |
| Le gain | le degré de F, divisé par ℓ | la dernière ligne : un gain en 1/m |
| Le budget | 2JK inconnues, avec K < p/2 | un budget partagé entre les m relèvements |
| Le prix | l'ordre k coûte k(d − 1) équations de plus | un compte voisin de m pour chacun : 3m coordonnées, un degré d'au plus 10m + 1, des sauts bas |
| L'équilibre | ℓ voisin de √p | m entre √x et 2√x |
| La fenêtre | ½ ± 1,32/ln p, pour une borne double | de ½ − 1,8·ε à ½ + 0,9·ε, où ε = ln ln b/ln x |
| Les arrondis | au moins la moitié du prix en ℓ² ; tout ce prix pour le degré 3 | deux comparaisons sur six |

- **À gauche, tout est démontré ou mesuré. À droite, ce sont nos lectures** de comparaisons de tailles (sections « D'où vient le m² » et suivantes).
- **Ce tableau est un parallèle, pas une explication.** Un relèvement thêta n'est pas une dérivée. Nous n'avons pas montré que le m² de la preuve naît comme le ℓ² de Stepanov.
- **Mais la forme est la même** : un gain en 1/m, un prix en m, un budget fixé. Et dans les deux cas une partie du prix écrit par la démonstration est un arrondi, sans que l'exposant en dépende.

**Ce que ça ne montre pas.**

- **Rien sur ζ.** Les entiers n'ont pas de Frobenius : c'est tout le travail de la preuve de novembre d'en imiter l'effet.
- **Rien de neuf.** Le théorème est celui de Stepanov ; Schmidt et Bombieri l'ont étendu et simplifié. Notre rédaction du pas 5 est la plus simple, pas la meilleure.
- **Le cas n = 1 seulement est démontré ici.** Pour les autres corps, nous n'avons que des exemples, et la dernière marche vers l'énoncé exact n'est pas refaite.
- **La page n'est pas vérifiée par une machine.** Le programme vérifie des cas, 526 en tout. Les sept pas, aucun mathématicien ne les a relus pour nous, et Lean non plus. *Depuis :* Lean a accepté la borne, par treize énoncés qui suivent ces sept pas (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).
- **Le parallèle est de nous.** L'auteur de la preuve dit qu'elle descend de la méthode de Stepanov ; il ne dit pas que ses comparaisons de tailles s'y lisent ainsi.
- **Rien ici ne démontre l'hypothèse de Riemann**, et rien ne la réfute.

**La suite possible.** Écrire les sept pas en Lean : ce serait le geste de la preuve de novembre, en très petit, et la page serait alors vérifiée. Plusieurs jours de travail, sans garantie. Du côté de la preuve elle-même, la suite reste celle de la section précédente : lire deux énoncés. *Depuis :* ils ont été lus (« Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte »). Et l'écriture en Lean est commencée : sept briques des sept pas sont démontrées (« Cinq pièces lues, et sept briques de Stepanov démontrées dans Lean »). Puis elle a abouti, pour le corps à p éléments (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).

Programmes : [`calculs/stepanov.c`](calculs/stepanov.c) (la construction et la vérification, sur le corps à p éléments ; sorties brutes dans [`calculs/stepanov_essais.txt`](calculs/stepanov_essais.txt)) ; [`calculs/stepanov.py`](calculs/stepanov.py) (les trois bornes, la fenêtre, le décompte ; sortie dans [`calculs/stepanov.txt`](calculs/stepanov.txt)) ; [`calculs/stepanov_corps.py`](calculs/stepanov_corps.py) (la même construction sur les corps à pⁿ éléments, avec les dérivées de Hasse ; sortie dans [`calculs/stepanov_corps.txt`](calculs/stepanov_corps.txt)).

## La constante de l'erreur, calculée à part : cinq courbes sans réglage

![√y fois l'erreur que la preuve majore, de 10³ à 10¹⁵, pour les cinq premiers nombres d permis, avec des constantes calculées et non réglées : les cinq courbes restent dans une bande ; les deux dernières décades, grisées, étaient illisibles avec le réglage ; en pointillé, la fin de l'ancienne courbe réglée, ramenée vers zéro](critere_sans_reglage.png)

**La question.** L'erreur que la preuve majore contient une constante, que Lean définit par 7 680 fonctions L (section « L'erreur que la preuve majore »). Nous la réglions à la main sur la dernière décade du calcul, et les deux dernières décades ne testaient donc rien. Peut-on la calculer ?

**La réponse courte.**

- **Oui.** Pour d = 9 239, elle vaut −0,003721789078746. Le réglage en était à 2 milliardièmes.
- **Le calcul se contrôle lui-même.** Il redonne au passage le nombre de classes de cinq corps quadratiques : cinq entiers, exacts à douze décimales.
- **Sans aucun réglage, les cinq courbes restent dans une bande**, entre −0,20 et +0,25, de 10³ à 10¹⁵. La preuve demande seulement qu'elles restent sous une quantité qui dépasse 1.
- **C'est un contrôle qui pouvait échouer.** Une erreur d'un cent-millionième sur la constante, ou sur notre lecture de sa définition, ferait dériver la courbe de 0,3 en 10¹⁵.
- **Il ne démontre rien** : cinq d sur une infinité, un seul module, une borne finie.

**La formule.** Dans Lean, la constante est une moyenne sur les 3 840 caractères ξ du module 18 480. Chaque caractère y apporte une différence : la dérivée logarithmique en s = 1 de la fonction L du caractère tordu par le symbole de Legendre de d, dont le module vaut 18 480·d, moins celle de sa propre fonction L. Pour le caractère principal, dont la fonction L a un pôle en 1, on prend à la place γ plus la somme des ln p/(p − 1) pour p = 2, 3, 5, 7 et 11, soit 2,786136. On retranche 1 au total, et on divise par 3 840.

**Le calcul.** Pour un caractère χ de module q, L(1, χ) et L′(1, χ) sont des sommes de q termes, où figurent la fonction digamma et la première constante de Stieltjes généralisée. Pour d = 230 999, q dépasse quatre milliards : 887 millions de termes non nuls. On les range par classe modulo 18 480, puis une transformée de Fourier sur les 3 840 classes donne tous les caractères d'un coup. Quatre minutes pour les cinq d.

**Les contrôles.**

- **Les deux fonctions** : la digamma et la constante de Stieltjes retrouvent leurs valeurs connues en 1, à dix-huit chiffres.
- **Un caractère connu** : pour le caractère modulo 4, L(1) et L′/L(1) ont des formules closes, avec π et Γ(¼). Le calcul les retrouve à seize chiffres.
- **Cinq entiers** : pour le symbole de Legendre de d, L(1)·√d/π est le nombre de classes du corps ℚ(√−d). Le calcul donne 139, 337, 405, 567 et 651, suivis de douze zéros.

| d | Nombre de classes | Constante calculée | Réglage jusqu'à 10¹⁴ : écart, en milliardièmes | Réglage jusqu'à 10¹⁵ : écart, en milliardièmes |
|---|---|---|---|---|
| 9 239 | 139 | −0,003721789078746 | +17,4 | +1,8 |
| 46 199 | 337 | −0,003508039665125 | +18,2 | +4,3 |
| 64 679 | 405 | −0,003454567492014 | +4,4 | −2,5 |
| 138 599 | 567 | −0,003431998584303 | +24,6 | +7,8 |
| 230 999 | 651 | −0,002834184379059 | −8,8 | −8,2 |

Le réglage tombait donc à moins de 25 milliardièmes avec des sommes jusqu'à 10¹⁴, et à moins de 9 avec des sommes jusqu'à 10¹⁵. C'était assez pour la forme de la courbe, pas pour sa fin : en 10¹⁵, un milliardième déplace la courbe de 0,03.

**Les cinq courbes, sans réglage.** Le crible a été poussé jusqu'à 10¹⁵ pour les quatre autres d ; avec le premier, cela fait 19 429 950 120 termes. On pose r(y) = √y fois l'erreur.

| d | Termes | r, de 10³ à 10¹⁵ | r, de 10¹³ à 10¹⁵ | r en 10¹⁵ |
|---|---|---|---|---|
| 9 239 | 3 885 980 403 | de −0,01 à +0,25 | de +0,003 à +0,146 | +0,003 |
| 46 199 | 3 885 958 833 | de −0,11 à +0,20 | de +0,021 à +0,146 | +0,021 |
| 64 679 | 3 886 000 987 | de −0,18 à +0,20 | de −0,114 à +0,074 | −0,114 |
| 138 599 | 3 885 962 715 | de −0,01 à +0,20 | de +0,101 à +0,203 | +0,168 |
| 230 999 | 3 886 047 182 | de −0,20 à +0,19 | de −0,204 à −0,034 | −0,204 |

- **Les deux dernières décades sont lues.** Elles étaient hors d'atteinte du réglage, qui ramenait chaque courbe vers zéro à la fin (figure, en pointillé). De 10¹³ à 10¹⁵, r reste entre −0,20 et +0,20.
- **La bande ne s'élargit pas**, pendant que √y est multiplié par un million.
- **La preuve demande bien moins** : r(y) ≤ y^(8ε) pour y assez grand, une quantité qui dépasse 1.

**Ce que ce contrôle verrait, et ce qu'il ne verrait pas.** Un zéro s d'une des 7 680 fonctions L, à droite de la droite, ajouterait à r une onde d'amplitude 2·y^(Re s − ½)/(3 840·|s|·|s − 1|). Pour qu'elle atteigne 1 en 10¹⁵, il faudrait un zéro de partie réelle 0,75 à une hauteur inférieure à 1,6 ; avec une partie réelle de 0,6, aucune hauteur ne suffit. Ce contrôle ne verrait donc qu'un zéro très bas et très loin de la droite. Il teste autre chose : que la grandeur lue dans Lean, constante comprise, est bien celle que nous calculons, et qu'elle se tient où le théorème le dit.

**Ce que ça ne montre pas.**

- **Un calcul fini ne majore rien pour tout y.** C'est ce que Lean a vérifié, et que ce calcul ne refait pas.
- **Cinq d sur une infinité, et un seul module** : celui qui sert à la fonction ζ.
- **La formule de la constante est notre lecture** de la définition de Lean. Elle est contrôlée par l'accord avec le réglage, pas par Lean.
- **Les constantes sont calculées en virgule flottante**, sans encadrement démontré. Les nombres de classes donnent douze chiffres ; nous n'en garantissons pas plus.
- **Rien ici ne démontre l'hypothèse de Riemann.**

Programmes : [`calculs/constante_erreur.c`](calculs/constante_erreur.c) (les constantes et leurs contrôles ; sortie dans [`calculs/constante_erreur.txt`](calculs/constante_erreur.txt)) ; [`calculs/critere_sans_reglage.py`](calculs/critere_sans_reglage.py) (les cinq courbes ; sortie dans [`calculs/critere_sans_reglage.txt`](calculs/critere_sans_reglage.txt)). Données : les sommes du crible pour les quatre autres d, réduites à cent jalons par décade ([`calculs/critere_d46199.txt`](calculs/critere_d46199.txt), [`calculs/critere_d64679.txt`](calculs/critere_d64679.txt), [`calculs/critere_d138599.txt`](calculs/critere_d138599.txt), [`calculs/critere_d230999.txt`](calculs/critere_d230999.txt)).

## Les deux énoncés lus : un compte, un troisième arrondi, et trois phrases que Lean accepte

**La question.** La section « Le second arrondi, affiché par Lean ; et une correction » laissait une comparaison indécise, celle des pertes permises au niveau N, et une réserve sur une autre, celle des budgets de ligne. Pour chacune, il manquait un énoncé. Elle ne disait pas non plus qui établit le compte des sauts bas. Une question de plus : le dossier peut-il écrire lui-même, dans Lean, ce que la preuve dit des zéros de ζ ?

**La réponse courte.**

- **La comparaison indécise ne l'est plus.** Lean énonce qu'au niveau N la chaîne perd au plus N^(3·m·f·b). La perte permise vaut 4·m·f·b : la marge est de 4/3, et non de x⁴. Ce m compte les relèvements de la chaîne. *Depuis :* la marge est plutôt de 2, car un tiers de cette perte est un arrondi (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).
- **Le logarithme comparé à m est un troisième arrondi.** L'énoncé suffit à le voir : le lemme vaut pour tout entier plus grand que 2·log(4·b₁), et la preuve lui donne la longueur de la chaîne.
- **Cet arrondi ne porte aucune des six comparaisons.** Pour une ligne, il pèse au plus 2/x⁵ du terme voisin, qui est le compte des sauts bas.
- **Ce compte est établi, et il vaut m.** Un lemme de dix lignes : au plus r + 1 − k sauts bas par plongement, et r + 1 = k + m.
- **Le bilan : quatre vraies contraintes, dont deux avec une réserve, et deux arrondis.** La fenêtre laissée à la chaîne ne change pas.
- **Lean accepte trois phrases du dossier sur les zéros de ζ**, du premier coup. Elles redisent le théorème des autres : ce n'est pas une démonstration nouvelle.
- **Une question s'ouvre.** La perte locale est peut-être plus large que nécessaire. Ce n'est pas établi. *Depuis :* Lean a accepté le lemme récrit cas par cas ; la somme sur les nombres premiers reste un calcul (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).

**Ce qui a été fait.** Le 20 décembre 2026, Claude Code a suivi une sixième marche à suivre, tout entière dans le dossier vérifié, monté en lecture seule : douze secondes de Lean pour les lectures, six pour les trois phrases. Lean a affiché l'énoncé, le commentaire et la preuve de deux lemmes, leurs citeurs, et les comparaisons de tailles de cinq déclarations : 12 en tout, dont 4 où m figure. Une recherche de texte a retrouvé les déclarations qui fabriquent le compte des sauts bas. Puis Lean a lu un fichier d'appoint de trois énoncés. Rien n'a été reconstruit, et la copie n'a pas été touchée. Le dossier vérifié est dans l'état du début : statut git vide, cinq théorèmes, mêmes trois axiomes.

**La valuation au niveau N.** La perte permise au niveau N sert à deux endroits d'un même lemme : elle borne un indice, et une valuation. Pour l'indice, la section précédente trouvait une marge de x⁴. Voici la valuation.

| Ce que Lean affiche | Ce qu'on y lit |
|---|---|
| l'énoncé de `Data.gaugeLe_Bmu_at_N` | au niveau N, la « jauge » de ce que la chaîne construit vaut au plus N^(3·m·f·b) |
| la définition de la perte permise au niveau N | 4·m·f·b |
| la seule comparaison de tailles de cette branche, dans le lemme qui s'en sert | 1 ≤ m·f·b |
| l'énoncé d'un appui, `Data.chain₂_pairTranslates_eq_smul_chain` | un facteur de norme au plus N^(2·m·f·b) ; son commentaire écrit N^(4·f·b·(ϱ + 1)), pour « la chaîne de ϱ + 1 paires » |
| les comparaisons de tailles dans la preuve du lemme | aucune, sur 57 déclarations parcourues |

Le lemme qui s'en sert demande 3·m·f·b ≤ −β, pour un entier β plus petit que 1 − 4·m·f·b. La comparaison 1 ≤ m·f·b y suffit, et il la faut. Entre ce que Lean démontre et ce qui est permis, il n'y a donc qu'un facteur 4/3 : c'est la valuation, et non l'indice, qui demande une perte de cette taille.

Et ce m est un compte. La chaîne a m relèvements, deux par paire, et m = 2·(ϱ + 1). Les deux tiers de l'exposant viennent d'un facteur qui coûte N^(4·f·b) par paire. Le dernier tiers vient, d'après les lignes 118 à 123 de la preuve, d'un lemme sur la jauge de la chaîne, dont l'énoncé n'est pas recopié. *Depuis :* il l'est : une somme sur les m relèvements. Dans la preuve de ce lemme, aucune comparaison de tailles n'arrondit un logarithme à m. Ce qu'on ne sait pas : pourquoi une paire coûte N^(4·f·b). L'énoncé qui le dit est affiché, pas sa preuve. *Depuis :* sa preuve est lue ; la borne y vient de deux emplois d'un lemme dont l'énoncé reste à lire (« Cinq pièces lues, et sept briques de Stepanov démontrées dans Lean »).

**Le défaut cristallin : à quoi sert le logarithme.** La section précédente relevait une comparaison de plus, 2·log(4·b₁) < m : la condition d'un lemme plus profond. Lean affiche maintenant ce lemme en entier, énoncé et preuve : 64 lignes. Il est général : il ne parle pas de la chaîne, et son m est un entier quelconque.

| Ce que Lean affiche | Ce qu'on y lit |
|---|---|
| l'énoncé de `crystalline_defect_le` | une longueur vaut au plus un indice, fois 10⁵·(rang·⌊2λ/Q⌋·m + μ·λ) |
| ses conditions sur m | 99·(… + m) ≤ h, et 2·log(4·b) < m ; m ne figure nulle part ailleurs dans l'énoncé |
| le seul emploi de la seconde condition, ligne 31 de la preuve | pour tout H d'au plus 4·b, le logarithme entier de H en base ℓ est plus petit que m |
| les emplois de ce fait | quatre : deux fois pour un nombre d'au plus m, une fois pour trois valuations, une fois pour dire 1 ≤ m |
| l'emploi du lemme | Q = k·t, m = la longueur de la chaîne, h = h₂, b = b₁, μ = rang·m/(k·x), avec x = 1 pour la ligne et x = t pour les autres réseaux |

Ici ℓ est un nombre premier, λ la valuation en ℓ d'un grand produit, surtout (2·b₁)!, et μ le nombre de sauts bas permis par plongement.

Le premier terme de la borne grandit avec m. Or le lemme vaut pour tout entier m qui remplit ses deux conditions : la première le borne par le haut, la seconde demande seulement qu'il dépasse 2·log(4·b₁). Avec ⌊2·log(4·b₁)⌋ + 1, elles tiendraient encore, et ce terme serait plus petit. La preuve y met pourtant la longueur de la chaîne, qui dépasse ce logarithme d'un facteur x^0,49 au moins, d'après les exposants de Lean. C'est un arrondi du même genre que les deux premiers : m y majore un logarithme. Cette fois, l'énoncé suffit à le voir.

Cet arrondi pèse-t-il ? Pour la ligne, de rang r, le premier terme vaut au plus 2/t fois le second, et t vaut au moins x⁵ d'après Lean. C'est donc le second terme, celui du compte, qui demande une perte locale en m/k. L'arrondi ne porte que les réseaux à un seul saut, qui pèsent peu : au plus 1/(r + 1) du total, d'après l'énoncé du lemme qui emploie celui-ci. Le programme le refait sur 4 000 jeux de tailles tirés au hasard.

**Qui établit le compte des sauts bas.** Trois déclarations fabriquent une ligne ou son type.

| Déclaration | Ce qu'elle établit | Comparaisons de tailles |
|---|---|---|
| `isRowType_auxPair` | pour chacun des m relèvements, les sauts de la ligne ont le type demandé | 3, dont 0 où m figure |
| `exists_isFitFamily` | la même chose pour des paires de rang un ; et la somme des budgets sur les nombres premiers | 7, dont 3 où m figure |
| `IsLabelledColumn.isRow` | une colonne dont les sauts ont ce type est une ligne | 2, dont 1 où m figure |

La première preuve tient en dix lignes. Elle établit qu'il y a au plus r + 1 − k sauts bas par plongement. Or r + 1 = k + m : il y en a donc au plus m, exactement la longueur de la chaîne. Le champ lu à la section « Les trois pièces lues » en permet r·m/k : le même nombre, à 1 % près. Au rang un, il n'en permet aucun.

Des quatre comparaisons où m figure, une seule limite la chaîne par le haut. C'est la comparaison des budgets de ligne elle-même : elle tient jusqu'à θ = 0,509 à l'échelle la plus favorable, comme dans les relevés précédents. Les trois autres sont loin : 1 ≤ m ; une comparaison au budget qui tient pour tout θ ; et m·(4r + 2) < 2^s, qui tient dès θ = 0,238.

**La perte locale est-elle au plus juste ?** Deux remarques, de poids inégal.

- **Ce que Lean affiche.** Quand ℓ est l'un des nombres g de la preuve, le besoin est une puissance de x, au plus e²⁰⁶·x⁸⁰ d'après les exposants de Lean. La perte permise, elle, porte b₁ : elle dépasse ce besoin d'un facteur voisin de b lui-même. Dans la somme sur tous les nombres premiers, ce terme fait environ dix onzièmes du petit côté de la comparaison des budgets de ligne. Mais l'autre terme reste : cela ne change qu'une constante, et aucun exposant.
- **Ce que nous lisons, sans que Lean l'affiche.** La preuve du lemme distingue trois cas, selon ℓ et λ. Le terme du compte, μ·λ, ne figure que dans le troisième : ℓ plus grand que Q, et λ entre h/5 et h³. Ce sont, à peu près, les nombres premiers compris entre 2b/h³ et 10b/h. Dans la somme des λ·log ℓ sur tous les nombres premiers, ils ne font qu'une part voisine de log(5h²)/log(2b). Le programme le contrôle sur trois petits exemples, calculés exactement : 19 %, 22 % et 24 %, pour une estimation de 25 % à 26 %. Aux tailles de la preuve, cette part est de l'ordre de 80·log x/log b : moins d'un dix-milliardième. *Depuis :* les énoncés des trois cas confirment que le terme du compte n'est que dans le troisième.

Si cette seconde lecture est juste, la perte locale, définie de la même façon pour tous les nombres premiers, est plus large que ce que demande le compte des sauts bas, d'un facteur de l'ordre de log b/log x. La comparaison des budgets de ligne laisserait alors à la chaîne une demi-puissance de log b de plus, et quitterait le bord de la fenêtre. Ce n'est pas établi : Lean n'affiche aucune de ces grandeurs, et les lemmes des trois cas ne sont pas lus. *Depuis :* ils le sont, et confirment la répartition en trois cas ; la conséquence pour la somme des pertes reste non vérifiée. La fenêtre n'en dépend pas : deux autres comparaisons la tiennent au même endroit.

**Trois phrases sur les zéros de ζ, acceptées par Lean.** Jusqu'ici, le dossier n'avait fait vérifier par Lean que des comptes et une taille. Cette fois, il a proposé trois phrases sur ζ elle-même, avec leurs preuves, dans un fichier d'appoint de 43 lignes. Lean les a acceptées telles quelles, au premier essai, en six secondes, avec les trois axiomes ordinaires.

| Nom dans le fichier | Ce que la phrase dit |
|---|---|
| `Dossier.zeta_sans_zero_a_droite` | ζ n'a aucun zéro de partie réelle plus grande que 1/2 |
| `Dossier.zeros_de_zeta_sur_la_droite` | tout zéro de ζ de partie réelle strictement positive a pour partie réelle 1/2 |
| `Dossier.zeros_de_zeta` | tout zéro de ζ est un zéro trivial, −2, −4, −6…, ou a pour partie réelle 1/2 |

Il faut dire ce que c'est. Chaque preuve tient en quelques lignes et ne cite que deux théorèmes sur ζ : l'un des cinq de la preuve de novembre, et un théorème de Mathlib, « aucun zéro de partie réelle au moins 1 ». Le reste écarte le point 1 et les zéros triviaux. Ces phrases redisent donc le théorème des autres : elles valent ce qu'il vaut, et n'y ajoutent rien. Ce qu'elles montrent est plus modeste : sur notre machine, on peut écrire un énoncé sur ζ dans ses propres mots, et le faire vérifier jusqu'aux axiomes.

**Le bilan des six comparaisons.**

| Comparaison | D'où vient son m² | Statut | Ce qui l'appuie |
|---|---|---|---|
| Formes de comparaison | le partage du budget, et un compte : 3m coordonnées | vraie contrainte | compte accepté par Lean |
| Multiplicateurs de ligne | le partage du budget, et un compte : un degré d'au plus 10m + 1 | vraie contrainte | compte accepté par Lean |
| Budgets de ligne | le partage du budget, et un compte : au plus m sauts bas | vraie contrainte, avec une réserve ; *depuis :* une définition plus large que nécessaire | compte établi par un lemme lu ; la perte locale est peut-être large ; *depuis :* elle l'est, d'après un lemme récrit que Lean a accepté, et un calcul |
| Pertes permises au niveau N | le logarithme du niveau, et un compte : les m relèvements | vraie contrainte, avec une réserve ; *depuis :* sans réserve | énoncé affiché par Lean : N^(3·m·f·b), pour 4·m·f·b permis ; le prix d'une paire n'est pas expliqué ; *depuis :* il l'est |
| Rapports de valeurs de Hecke | le partage du budget, et un **arrondi** | arrondi | comparaison affichée par Lean |
| Taille des colonnes | un compte, et un **arrondi** | arrondi | comparaison affichée par Lean |

Les trois comparaisons qui forment le bord de la fenêtre, à ½ + 0,9·ε, sont inchangées : la fenêtre ne change pas. La figure de la section « D'où vient le m² : un budget partagé, et un compte » a été retracée : le trait des pertes permises y porte maintenant la mention « un compte de relèvements, lu dans un énoncé ».

**Ce que ça ne montre pas.**

- **Toujours pas pourquoi ½.** Quatre comparaisons tiennent la chaîne près de √x par un compte : des coordonnées, un degré, des sauts bas, des relèvements. On ne sait pas pourquoi ces comptes valent m, ni si une autre preuve s'en passerait.
- **Deux réserves.** Pour les pertes permises : le prix d'une paire de relèvements n'est pas expliqué, et un tiers de l'exposant vient d'un énoncé qui n'est pas recopié. *Depuis :* les énoncés sont lus, et cette réserve tombe. Pour les budgets de ligne : la question de la perte locale.
- **Le troisième arrondi ne change pas le bilan.** Il est dans un terme qui ne porte aucune des six comparaisons. Il montre seulement que la preuve met volontiers m là où un logarithme suffirait.
- **Des listes coupées.** Dans le rapport, la liste des appuis de chacun des deux lemmes s'arrête après son premier nom. Leurs nombres sont donnés ; les noms manquent. *Depuis :* le rapport suivant donne les deux listes en entier.
- **« Vraie contrainte » veut toujours dire : aucun arrondi vu** dans les comparaisons que Lean affiche pour les lemmes lus. Les lemmes plus profonds ne sont pas explorés.
- **Notre lecture se trompe.** Une lecture de ce genre était fausse, et n'a été corrigée que parce que Lean a affiché la comparaison. Celle de la perte locale n'a pas eu ce contrôle. *Depuis :* elle l'a eu. Lean y a trouvé une erreur, qui ne touche pas la conclusion (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).
- **Une lecture.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.** Les trois phrases acceptées par Lean redisent le théorème des autres. Le reste est leur preuve, lue par morceaux.

| Ce qui manque | Pour quoi |
|---|---|
| l'énoncé du lemme `gaugeLe_chain`, et la preuve de `Data.chain₂_pairTranslates_eq_smul_chain` | les pertes permises : le dernier tiers de l'exposant, et le prix d'une paire |
| les énoncés des lemmes `few_low_jumps`, `scaledCupBounds_two_sizes` et `scaledCupBounds_sparse_thick` | les budgets de ligne : pour quels nombres premiers le compte des sauts bas coûte-t-il ? |

**La suite possible.** Lire ces cinq pièces : quelques minutes, en lecture seule, avec les commandes déjà écrites. Le relevé des six comparaisons serait alors au bout de ce qu'une lecture d'amateur peut en tirer. L'autre suite est plus longue : écrire en Lean les sept pas de Stepanov. La machine vient de montrer qu'on peut y faire vérifier des énoncés écrits par le dossier. *Depuis :* les cinq pièces ont été lues, et Lean a accepté sept premières briques de Stepanov (« Cinq pièces lues, et sept briques de Stepanov démontrées dans Lean »).

Fichiers : [`verification/les_deux_enonces.md`](verification/les_deux_enonces.md) (le rapport : deux énoncés et leurs preuves, des citeurs, les comparaisons de cinq déclarations, le fichier des trois phrases et les réponses de Lean) ; [`verification/lire_les_deux_enonces_pour_claude_code.md`](verification/lire_les_deux_enonces_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce onzième rapport). Programme : [`calculs/deux_enonces.py`](calculs/deux_enonces.py) (les lignes citées, les comparaisons relues, les deux termes de la borne, le compte, l'estimation ; sortie dans [`calculs/deux_enonces.txt`](calculs/deux_enonces.txt)).

## Cinq pièces lues, et sept briques de Stepanov démontrées dans Lean

**La question.** La section précédente laissait deux réserves, et cinq pièces à lire pour les lever. Elle proposait aussi une suite plus longue : écrire en Lean la méthode de Stepanov, que le dossier a démontrée en sept pas pour les courbes. Peut-on commencer ?

**La réponse courte.**

- **Oui : sept énoncés du dossier sont maintenant démontrés dans Lean.** Ce sont des briques des pas 1, 3, 4 et 7. Six sont passées telles quelles ; la septième, avec un argument de plus dans sa preuve.
- **Ce sont les briques faciles.** Le théorème de Stepanov lui-même n'est pas démontré : Lean a seulement accepté sa phrase comme bien formée. Et ce théorème parle de courbes, pas de ζ. *Depuis :* Lean l'a accepté, pour le corps à p éléments (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).
- **Le dernier tiers de la perte au niveau N est une somme sur les m relèvements.** C'est Lean qui l'énonce.
- **Le prix d'un relèvement reste à lire.** Il est dans deux lemmes dont on n'a que le nom. *Depuis :* ils sont lus : les comptes tiennent, et ce prix est largement arrondi.
- **Les trois cas du défaut cristallin sont confirmés par leurs énoncés.** Deux ne contiennent pas le nombre de sauts bas. Et l'un écrit en toutes lettres le logarithme que la longueur de la chaîne arrondit.
- **Le bilan ne change pas** : quatre vraies contraintes, dont deux avec une réserve, et deux arrondis.
- **La suite a un plan** : treize énoncés, essayés par le calcul avant d'être proposés à Lean.

**Ce qui a été fait.** Le soir du 20 décembre 2026, Claude Code a suivi une septième marche à suivre, dans le dossier vérifié, monté en lecture seule. Onze secondes de Lean pour les lectures : la preuve d'un lemme, l'énoncé de sept autres, et deux listes d'appuis, cette fois entières. Puis un fichier de sept énoncés sur des polynômes, proposés avec leurs preuves : deux essais, de 6 et 5 secondes. Rien n'a été reconstruit, et la copie n'a pas été touchée. Le dossier vérifié est dans l'état du début.

**Sept briques de Stepanov.** La démonstration du dossier est à la section « Démontre-la, ou réfute-la ». Voici ce que Lean en a accepté.

| Énoncé | Pas | Ce qu'il dit, modulo un nombre premier p | Verdict |
|---|---|---|---|
| `pas_un` | 1 | pour a non nul, a^((p−1)/2) vaut 1 ou −1, et 1 exactement quand a est un carré | accepté, avec un argument de plus dans la preuve |
| `pas_trois_puissances` | 3 | la dérivée de x^(p·j) est nulle | accepté tel quel |
| `pas_trois_regle` | 3 | avec g = f^((p−1)/2) : 2·f·g′ = −f′·g | accepté tel quel |
| `pas_quatre_fermat` | 4 | x^p = x | accepté tel quel |
| `pas_quatre_multiplicite` | 4 | si F et ses dérivées d'ordre plus petit que ℓ s'annulent en a, avec ℓ ≤ p, alors a est une racine d'ordre ℓ au moins | accepté tel quel |
| `pas_sept_compte` | 7 | ℓ fois le nombre de racines d'ordre ℓ au moins ne dépasse pas le degré | accepté tel quel |
| `gain_de_stepanov` | 4 et 7 | les deux précédents réunis : le « gain » de la méthode | accepté tel quel |

Chaque énoncé ne dépend que des trois axiomes ordinaires. La phrase du théorème, écrite comme une définition, est acceptée comme bien formée, rien de plus.

Il faut dire ce que c'est. Plusieurs de ces briques sont des faits classiques, que Mathlib contient déjà sous une autre forme : le critère d'Euler, le petit théorème de Fermat, le compte des racines. Leurs preuves tiennent en une à vingt lignes. Ce qui manque est le difficile : le polynôme auxiliaire, la règle de dérivation appliquée ℓ fois, l'existence d'une solution, le fait qu'elle n'est pas nulle, et l'arithmétique finale. Ce que ces sept briques montrent est modeste : les objets de la démonstration s'écrivent dans Lean, et des preuves écrites sans Lean y passent.

Les deux fichiers Lean du dossier sont maintenant publiés à part : celui-ci, et les trois phrases sur ζ de la section précédente.

**Le prix d'une paire de relèvements.** Lean énonçait qu'au niveau N la chaîne perd au plus N^(3·m·f·b). D'où vient chaque tiers ?

| Ce que Lean affiche | Ce qu'on y lit |
|---|---|
| l'énoncé de `Data.IsGoodDatum.gaugeLe_chain` | si chaque relèvement multiplie la jauge par au plus p^(r_j), la chaîne la multiplie par au plus p^(somme des r_j), pour j de 0 à m − 1 |
| la ligne de preuve qui fournit les r_j | un autre lemme, `Data.name_lastColDatum_mem_raises`, dont l'énoncé n'est pas recopié |
| la preuve de `Data.chain₂_pairTranslates_eq_smul_chain`, 29 lignes | la borne N^(2·m·f·b) y vient de deux emplois d'un même lemme, `Data.norm_detCharAt_diagN_le`, sur la norme d'un caractère ; son énoncé n'est pas recopié |
| l'énoncé de `Data.IsGoodDatum.chain_at_N` | la chaîne de 2·(ϱ + 1) relèvements est une somme de chaînes de ϱ + 1 paires |
| les comparaisons de tailles dans ces preuves | aucune |

Le dernier tiers de l'exposant est donc une somme de m termes, un par relèvement : c'est un compte, et c'est Lean qui l'énonce. Pour les deux autres tiers, la preuve est lue : rien n'y est arrondi par les quatre règles de comparaison. Mais le prix d'un seul relèvement est dans deux lemmes dont le rapport ne donne que le nom. La réserve sur les pertes permises se réduit à ces deux énoncés. *Depuis :* ils sont lus, et la réserve tombe (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).

**Les trois cas du défaut cristallin.** La section précédente lisait trois cas dans la preuve d'un lemme. Voici l'énoncé de chacun, et celui du cas voisin, que nous appelons modéré.

| Cas | Quand, d'après la preuve | La borne que Lean énonce | Le nombre de sauts bas y figure |
|---|---|---|---|
| premier | ℓ ≤ Q | un exposant 10⁴·X·(J + 1), où J est le logarithme entier de h³ en base ℓ | non |
| deuxième | ℓ > Q, et λ ≥ h³ | un exposant 10⁴·K·(log_ℓ(2b) + 1) | non |
| troisième | ℓ > Q, et λ < h³ | 11·f·(μ·(a + 1) + rang·(W + 1)), avec a = 2·(λ + 1) ; zéro si aucun saut n'est dans [−a, 0) | oui |
| modéré | ℓ est l'un des nombres g | un exposant 3·κ + 150·(η + W + 1), avec κ = r²·(N + 1)² | non |

Deux choses s'y lisent. D'abord le troisième arrondi, en toutes lettres. Dans les deux premiers cas, la preuve du lemme reçoit ces exposants sous la forme 10⁴·K·x, avec x ≤ m. Ce x est un logarithme entier en base ℓ, plus un : celui de h³, puis celui de 2b. La longueur de la chaîne le remplace. Le relevé précédent le déduisait de l'énoncé du lemme ; c'est maintenant écrit dans l'énoncé de chaque cas.

Ensuite la répartition. Le nombre de sauts bas ne figure que dans le troisième cas : la lecture de la section précédente est confirmée par les énoncés. Ce qu'elle en tirait ne l'est pas : que la somme des pertes locales sur tous les nombres premiers pourrait être plus petite. Lean vérifie la preuve telle qu'elle est écrite, avec une perte locale définie de la même façon pour tous les nombres premiers. *Depuis :* Lean a accepté le lemme récrit cas par cas ; la somme sur les nombres premiers reste un calcul (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).

Le cas modéré confirme l'autre remarque. Doublé par un lemme de longueur, son exposant est terme à terme le besoin que Lean affichait : une puissance de x, sans b ni m.

**Le plan de la suite : treize énoncés, essayés par le calcul.** Pour aller de ces sept briques au théorème, la démonstration est découpée en treize énoncés, écrits comme ils seront proposés à Lean.

| Énoncés | Pas | Ce qu'ils disent |
|---|---|---|
| E1, E2 | 3 | la dérivée d'ordre k du polynôme auxiliaire F, par la règle appliquée k fois |
| E3, E4 | 4 | sa valeur aux points ; si les polynômes Q_k sont nuls, F et ses dérivées s'y annulent |
| E5, E6 | 3 et 4 | les degrés : celui de Q_k est plus petit que K + J − 1 + k·(d − 1) |
| E7 | 5 | plus d'inconnues que d'équations : il existe une solution non nulle |
| E8, E9 | 6 | F n'est pas nul, par le degré de son bloc dominant |
| E10, E11 | 7 | le degré de F ; puis ℓ fois le nombre de points ne dépasse pas ce degré |
| E12 | 5 et 7 | l'arithmétique : le choix de J et de K, et la borne qu'il donne |
| E13 | 1 | le décompte des points de la courbe |

Un programme essaie chacun sur de petits nombres premiers, pour qu'aucun ne soit proposé à Lean s'il est faux : un indice décalé, un degré mal compté. Il fait 47 844 essais en tout, dont 20 540 pour l'arithmétique et de 38 à 6 810 pour chacun des autres énoncés, sans trouver de contre-exemple. Ce n'est pas une démonstration. Aucun de ces treize énoncés n'a encore été soumis à Lean. *Depuis :* Lean les a acceptés tous les treize, sans qu'aucun soit retouché.

**Le bilan des six comparaisons.** Il ne change pas : quatre vraies contraintes, dont deux avec une réserve, et deux arrondis. Les deux réserves, elles, se précisent.

| Comparaison | La réserve, après cette lecture |
|---|---|
| Pertes permises au niveau N | le compte des relèvements est énoncé par Lean pour un tiers de l'exposant ; reste le prix d'un relèvement, dans deux énoncés non recopiés ; *depuis :* ils sont lus, et la réserve tombe |
| Budgets de ligne | les énoncés confirment que le compte des sauts bas ne coûte que dans un cas sur trois ; ce que cela changerait à la somme des pertes n'est pas vérifié par Lean |

**Ce que ça ne montre pas.**

- **Rien sur ζ.** La méthode de Stepanov porte sur des courbes modulo p. Son théorème est connu depuis 1969.
- **Pas même ce théorème.** Sept briques faciles sont démontrées, sur sept pas. La phrase du théorème est acceptée comme phrase. *Depuis :* le théorème est démontré dans Lean, pour le corps à p éléments.
- **Le plan n'est pas vérifié.** Ses treize énoncés sont essayés sur de petits cas, pas démontrés. Lean peut encore en refuser la forme. *Depuis :* il n'en a refusé aucune.
- **Nous ne savons pas si d'autres ont déjà écrit cette démonstration en Lean.**
- **Deux énoncés restent à lire** pour les pertes permises. *Depuis :* ils sont lus.
- **La perte locale.** La répartition en trois cas est confirmée ; sa conséquence ne l'est pas. *Depuis :* Lean a accepté le lemme récrit cas par cas ; la somme sur les nombres premiers reste un calcul (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).
- **Toujours pas pourquoi ½** dans la preuve de novembre.
- **Une lecture.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Proposer à Lean les treize énoncés, dans l'ordre, chacun avec ce qu'il demande aux précédents. Si tous passent, le théorème de Stepanov pour ces courbes sera démontré dans Lean par le dossier : un théorème connu, mais vérifié jusqu'aux axiomes. Plusieurs séances, sans garantie. En passant, lire les deux énoncés qui manquent aux pertes permises. *Depuis :* une séance de douze minutes a suffi (« La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969 »).

Fichiers : [`verification/les_cinq_pieces.md`](verification/les_cinq_pieces.md) (le rapport : la preuve d'un lemme, l'énoncé de sept autres, les listes d'appuis, le fichier des sept énoncés et les réponses de Lean) ; [`verification/lire_les_cinq_pieces_pour_claude_code.md`](verification/lire_les_cinq_pieces_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce douzième rapport). Fichiers Lean : [`lean/Stepanov.lean`](lean/Stepanov.lean) (les sept énoncés, tels que Lean les a acceptés), [`lean/Riemann.lean`](lean/Riemann.lean) (les trois phrases sur ζ) et [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md) (ce qu'ils démontrent, et comment ils ont été vérifiés). Programmes : [`calculs/cinq_pieces.py`](calculs/cinq_pieces.py) (les lignes citées, les rapprochements, le fichier accepté comparé au fichier proposé ; sortie dans [`calculs/cinq_pieces.txt`](calculs/cinq_pieces.txt)) ; [`calculs/stepanov_plan.py`](calculs/stepanov_plan.py) (les treize énoncés du plan, essayés un par un ; sortie dans [`calculs/stepanov_plan.txt`](calculs/stepanov_plan.txt)).

## La borne de Stepanov, démontrée dans Lean : treize énoncés, un théorème de 1969

![Deux panneaux. A : pour le degré 3 et p de 5 à 2 000, l'écart entre le nombre de points et p, divisé par √p ; la borne démontrée dans Lean descend de 18 vers sa limite 6,93 et passe sous l'évidence à p = 71 ; le plus grand écart compté reste collé à 2, la borne de Hasse et de Weil. B : le schéma des treize énoncés, en trois colonnes (dériver, compter, F non nul), qui se rejoignent dans l'énoncé E11, puis dans le théorème avec l'arithmétique et le décompte des points](stepanov_lean.png)

**La question.** La section précédente découpait en treize énoncés ce qui séparait sept briques faciles du théorème de Stepanov, et les essayait par le calcul. Lean les accepte-t-il ? Et que disent les deux énoncés de la preuve de novembre qui manquaient au relevé des pertes permises ?

**La réponse courte.**

- **Oui, tous.** D'après le rapport, Lean a accepté les treize énoncés, puis le théorème, tels que le dossier les avait écrits : aucun n'a été retouché. La borne de Stepanov pour la courbe y² = f(x) modulo p est donc démontrée dans Lean, jusqu'aux trois axiomes ordinaires.
- **C'est un théorème de 1969, sur des courbes.** Il ne dit rien de ζ. Il vaut sur le corps à p éléments seulement, et sa constante est trop grande : pour le degré 3, trois fois et demie.
- **Qui a fait quoi.** Le dossier avait écrit la démonstration en sept pas, les énoncés, et chaque preuve en mots. Claude Code a écrit les preuves en Lean, en douze minutes. Lean les a vérifiées. C'est Lean qui fait foi, sur notre machine : ce dépôt n'a pas de Lean, et ne revérifie rien.
- **En chiffres.** Pour le degré 3, 359 712 757 courbes ont été comptées une à une. Leur plus grand écart vaut chaque fois la partie entière de 2·√p. La borne démontrée est voisine de 7·√p ; elle dit plus que l'évidence à partir de p = 71.
- **Dans la preuve de novembre, les deux énoncés qui manquaient sont lus.** Les facteurs m y sont bien des comptes. Mais le prix d'un relèvement est très largement arrondi : pour les pertes permises, la marge est de 2, et non de 4/3.
- **Le bilan s'allège d'une réserve** : quatre vraies contraintes, dont une avec une réserve, et deux arrondis. *Depuis :* trois vraies contraintes, deux arrondis, et une définition plus large que nécessaire (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).
- **La suite a un plan** : la même borne sur tous les corps finis, là où se lit l'hypothèse de Riemann d'une courbe. Quatorze énoncés, essayés par le calcul.

**Ce qui a été fait.** Le matin du 21 décembre 2026, Claude Code a suivi une huitième marche à suivre, dans le dossier vérifié, monté en lecture seule, réseau coupé. D'abord neuf secondes de Lean, pour lire deux énoncés de la preuve de novembre. Puis le fichier des sept briques, prolongé par trois objets et par les treize énoncés : Lean les a acceptés comme phrases du premier coup. Les preuves ont été écrites en trois lots, en douze minutes, lectures comprises. Lean lit le fichier final, 830 lignes, en moins de douze secondes. Rien n'a été reconstruit, et la copie n'a pas été touchée. Le dossier vérifié est dans l'état du début.

**Le théorème.** Soit p un nombre premier impair, f un polynôme de degré impair d modulo p, et N le nombre de couples (x, y) modulo p tels que y² = f(x). Pour tout entier ℓ avec 1 ≤ ℓ et ℓ + d < p :

> |N − p| ≤ 2d + (d + 1)·p/ℓ + d·ℓ·p/(p − d − ℓ).

C'est l'énoncé de la section « Démontre-la, ou réfute-la », et la phrase que Lean avait acceptée comme bien formée à la section précédente. Elle est maintenant un théorème du fichier. Avec ℓ voisin de √p, le second membre est un multiple de √p : c'est l'exposant ½.

**Les treize énoncés.** Les « pas » sont ceux de la démonstration en sept pas. F est le polynôme auxiliaire, g = f^((p−1)/2), et les Q_k sont les polynômes dont la nullité fait les équations.

| Énoncé | Pas | Ce qu'il dit | Lignes de la preuve | Lectures par Lean |
|---|---|---|---|---|
| E1 `RegleIteree` | 3 | la dérivée k-ième de f^ℓ·(r + s·g), par la règle appliquée k fois | 16 | 1 |
| E2 `DeriveeDeF` | 3 | la même formule pour F entier | 6 | 1 |
| E3 `AuxPoints` | 4 | la valeur de cette dérivée en un point où g vaut 1, ou −1 | 8 | 1 |
| E4 `RacinesDeF` | 4 | si les Q_k sont nuls, F et ses dérivées s'annulent aux points voulus | 6 | 1 |
| E5 `DegreDeLaSuite` | 3 | le degré après k dérivations | 26 | 1 |
| E6 `DegreDeQ` | 4 | le degré de Q_k : le nombre d'équations | 24 | 1 |
| E7 `Existence` | 5 | plus d'inconnues que d'équations : il existe une solution non nulle | 33 | 2 |
| E8 `BlocDominant` | 6 | le degré d'une somme de blocs r_j·x^(p·j) | 48 | 2 |
| E9 `NonNul` | 6 | F n'est pas nul | 68 | 1 |
| E10 `DegreDeF` | 7 | le degré de F | 21 | 1 |
| E11 `UnSigne` | 2 à 7 | ℓ fois le nombre de points où g vaut 1 (ou −1) ne dépasse pas le degré de F | 10 | 1 |
| E12 `Arithmetique` | 5 et 7 | le choix du nombre de blocs et de leur taille, et la borne qu'il donne | 65 | 2 |
| E13 `Comptage` | 1 | le décompte des points de la courbe | 33 | 2 |
| le théorème, `BorneDeStepanov` | tous | la borne ci-dessus | 35 | 3 |

Les quatorze preuves font 399 lignes, et quinze lemmes d'appoint 139 de plus : le nombre de racines carrées d'un nombre modulo p, la linéarité de la règle, l'application linéaire qui envoie les inconnues sur les équations. Neuf preuves sur quatorze sont passées à la première lecture de leur lot. Les cinq autres ont demandé une ou deux corrections : un argument de Mathlib à rendre explicite, un nom qui a changé, une égalité à fournir à la main. Chaque fois la preuve a changé ; l'énoncé, jamais. Le rapport note deux surprises. Aucune difficulté mathématique n'est apparue. Et l'énoncé annoncé comme le plus long, l'existence d'une solution, n'a demandé qu'une correction.

**Ce que ce dépôt contrôle, et ce qu'il ne contrôle pas.** Il n'y a pas de Lean ici. Un programme contrôle seulement ceci.

- **Le fichier publié est le texte du rapport**, au caractère près.
- **Les treize énoncés y figurent tels qu'ils avaient été donnés**, au caractère près.
- **Aucun raccourci** : ni preuve laissée en blanc, ni axiome ajouté, ni calcul admis sans preuve.
- **Les appuis sont ceux du plan** : chaque preuve cite les énoncés dont elle devait se servir. Le théorème s'appuie, directement ou non, sur les treize énoncés, sur les sept briques et sur les quinze appoints (figure, B). Rien dans le fichier n'est resté sans emploi.
- **La réponse de Lean recopiée dans le rapport** nomme, pour chacun des quatorze, les trois mêmes axiomes, sans aucune erreur ; six avertissements signalent des noms de Mathlib dépréciés.

Pour revérifier soi-même, il faut Lean et Mathlib au commit indiqué. Le fichier n'a besoin de rien d'autre.

**Ce que le théorème dit, en chiffres.** Sans théorème, on sait déjà que |N − p| ≤ p : chaque x donne zéro, un ou deux points. La vraie borne est celle de Weil, (d − 1)·√p. La borne démontrée, avec la meilleure multiplicité ℓ, tend vers 2·√(d·(d + 1))·√p.

| Degré d | La borne démontrée, pour p grand | La borne de Weil | Rapport | Elle dit plus que l'évidence |
|---|---|---|---|---|
| 3 | 6,93·√p | 2·√p | 3,46 | à partir de p = 71 |
| 5 | 10,95·√p | 4·√p | 2,74 | à partir de p = 157 |
| 7 | 14,97·√p | 6·√p | 2,49 | à partir de p = 277 |
| 9 | 18,97·√p | 8·√p | 2,37 | à partir de p = 431 |
| 21 | 42,99·√p | 20·√p | 2,15 | à partir de p = 1 997 |

Pour le degré 3, un programme a compté, sans théorème, les points des p² courbes y² = x³ + a·x + b, pour chacun des 301 nombres premiers de 5 à 1 999 : 359 712 757 courbes. Pour chacun de ces nombres premiers, le plus grand écart vaut exactement la partie entière de 2·√p : la borne de Hasse est atteinte, et jamais dépassée (figure, A).

| p | Le plus grand écart compté | 2·√p | La borne démontrée | Pour ℓ |
|---|---|---|---|---|
| 101 | 20 | 20,1 | 80,8 | 10 |
| 499 | 44 | 44,7 | 165,3 | 24 |
| 997 | 63 | 63,2 | 229,1 | 35 |
| 1 999 | 89 | 89,4 | 320,0 | 50 |

L'écart compté atteint au plus 0,28 fois la borne démontrée ; pour p grand, ce rapport tend vers 2/6,93, soit 0,29. Le théorème a donc le bon exposant, et une constante trop grande. La section « Démontre-la, ou réfute-la » donnait une « borne garantie » plus petite, 55 pour p = 101 : celle des entiers exacts de la démonstration, avant qu'on les majore par une formule. C'est la formule que Lean a acceptée.

**Il faut dire ce que c'est.**

- **Un théorème connu.** Stepanov l'a démontré en 1969. Nous ne savons pas si quelqu'un l'avait déjà écrit en Lean : deux recherches rapides n'ont rien trouvé, ce qui ne prouve rien.
- **Le corps à p éléments seulement.** L'hypothèse de Riemann d'une courbe demande la même borne sur tous les corps à pⁿ éléments, puis la théorie de sa fonction zêta. *Depuis :* la borne est démontrée sur tous ces corps (« Tous les corps finis : la borne en √q, démontrée dans Lean »).
- **Des preuves écrites par une machine, en douze minutes.** Ce n'est pas un gage. Le gage est le vérificateur : Lean n'accepte une preuve que si chaque pas se ramène à ses règles.
- **Lean ne garantit qu'une chose** : ces preuves établissent ces énoncés. Que les énoncés disent bien ce qu'on veut dire reste notre affaire. C'est pourquoi ils ont été essayés par le calcul avant, et l'énoncé final comparé à des comptes directs après.
- **Rien sur ζ.**

**Le prix d'un relèvement, dans la preuve de novembre.** Lean énonçait qu'au niveau N la chaîne perd au plus N^(3·m·f·b), pour 4·m·f·b permis. Il restait à lire le prix d'un seul relèvement, dans deux lemmes.

| Ce que Lean affiche | Ce qu'on y lit |
|---|---|
| l'énoncé de `Data.norm_detCharAt_diagN_le` | tant que le rang dans la chaîne ne dépasse pas 2·m, la norme d'un certain caractère vaut au plus N^(2·f·b) |
| ses comparaisons de tailles | aucune, sur 14 déclarations parcourues |
| la dernière ligne de sa preuve | un fait sur des poids, cité par son nom, sous la même condition ; nous y lisons un poids d'au plus 2·b |
| l'énoncé de `Data.name_lastColDatum_mem_raises` | chaque relèvement multiplie les jauges par au plus N^(f·b) |
| sa seule comparaison de tailles | 2·(nombre de places infinies)·n_m² ≤ f·b, où n_m est le rang du dernier étage |
| les exposants que Lean connaît pour ses deux côtés | le petit vaut au plus e^(22·X + L/5 + c + 26) ; le grand, au moins e^(B + 11·X) |

Ici X = log x, B = log b, L = log log b, et c est la constante de la preuve.

Le compte tombe juste. Il y a ϱ + 1 paires, deux emplois du premier lemme par paire, à 2·f·b chacun ; puis m relèvements, à f·b chacun. Comme m = 2·(ϱ + 1), cela fait 3·m·f·b. Les facteurs m et ϱ + 1 sont donc des comptes, d'un bout à l'autre : la réserve de la section précédente tombe.

Mais le prix d'un relèvement est un arrondi, d'un autre genre que les précédents. La preuve du second lemme n'a besoin que du petit côté de la comparaison ; son énoncé écrit f·b, qui le dépasse d'un facteur au moins b^0,99999999999. Le dernier tiers de la perte est donc presque tout entier de la marge. Ce que ces deux lemmes établissent est au plus N^(2·m·f·b), à très peu près, pour 4·m·f·b permis : une marge de 2, et non de 4/3. *Depuis :* plutôt de 4, car le poids 2·b est arrondi lui aussi, du double (« Les poids lus, la borne en sommes de caractères, et de quoi relancer Lean »).

C'est une constante. Elle ne change aucun exposant, et la fenêtre laissée à la chaîne n'en dépend pas. Cet arrondi ne met pas non plus m à la place d'un nombre plus petit : il ne change pas le classement. Il reste un nom à lire, le fait sur les poids qui donne le 2·b. *Depuis :* son énoncé est lu ; sa preuve renvoie à deux autres lemmes.

**Le bilan des six comparaisons.**

| Comparaison | Statut | Ce qui l'appuie |
|---|---|---|
| Formes de comparaison | vraie contrainte | compte accepté par Lean |
| Multiplicateurs de ligne | vraie contrainte | compte accepté par Lean |
| Budgets de ligne | vraie contrainte, avec une réserve ; *depuis :* une définition plus large que nécessaire | compte établi par un lemme lu ; la perte locale est peut-être large ; *depuis :* elle l'est, d'après un lemme récrit que Lean a accepté, et un calcul |
| Pertes permises au niveau N | vraie contrainte | trois énoncés affichés par Lean : des comptes de paires et de relèvements, avec une marge de 2 ; un fait sur des poids n'est pas lu |
| Rapports de valeurs de Hecke | arrondi | comparaison affichée par Lean |
| Taille des colonnes | arrondi | comparaison affichée par Lean |

**Le plan de la suite : tous les corps finis.** L'hypothèse de Riemann d'une courbe se lit sur tous les corps à q = pⁿ éléments (« Pourquoi c'est une hypothèse de Riemann », à la section « Démontre-la, ou réfute-la »). La démonstration en sept pas y vaut encore, à un changement près : quand la multiplicité ℓ dépasse p, la dérivée ordinaire ne voit plus les racines multiples, et on la remplace par la dérivée de Hasse. Le plan tient en quatorze énoncés, le théorème, et sa forme nette.

| Énoncés | Ce qu'ils disent | D'où ils viennent |
|---|---|---|
| H1, H2, H3 | la dérivée de Hasse d'ordre k de f^n·r est f^(n−k) fois un polynôme, de degré connu, qui dépend linéairement de r | neufs : ils remplacent la règle du pas 3 |
| H4, H5, H7 | dériver à un ordre plus petit que q ne touche pas à x^(q·j) ; la valeur des dérivées de F aux points | neufs |
| H6 | si F et ses dérivées de Hasse d'ordre plus petit que ℓ s'annulent en un point, il est racine d'ordre ℓ, sans condition sur ℓ | neuf : c'est ce que les dérivées de Hasse apportent |
| H8 à H14 | les degrés, l'existence d'une solution, F non nul, le décompte des points | les énoncés E6 à E13, écrits pour un corps quelconque |
| le théorème | sur tout corps fini de caractéristique impaire : la même borne, avec q à la place de p | celui de cette section |
| sa forme nette | l'écart entre N et q vaut au plus 5·d·√q | le théorème, avec ℓ = la partie entière de √q |

Un programme les essaie sur des corps à 3, 5, 7, 9, 11, 13, 25, 27, 49, 81, 121 et 125 éléments : 161 758 essais en tout, de 142 à 21 419 par énoncé, sans contre-exemple. La construction entière y est faite 142 fois, et chaque point voulu est bien racine à l'ordre ℓ, vérifié par divisions successives ; dont 30 fois avec ℓ plus grand que p, jusqu'à ℓ = 11 sur le corps à 125 éléments. La forme nette est essayée à part, en entiers exacts, pour 150 900 couples (d, q). Ce n'est pas une démonstration, et aucun de ces énoncés n'a été soumis à Lean. *Depuis :* Lean les a tous acceptés, sans qu'aucun soit retouché.

Si Lean les accepte, le dossier aura démontré ceci : pour tout corps fini de caractéristique impaire, à q éléments, et tout polynôme f de degré impair d, le nombre de points de y² = f(x) s'écarte de q d'au plus 5·d·√q. C'est l'hypothèse de Riemann de ces courbes, sous sa forme de comptage. L'énoncé sur les zéros de leur fonction zêta s'en déduit par une théorie qui n'est pas écrite ici.

**Ce que ça ne montre pas.**

- **Rien sur ζ.** Les entiers n'ont pas de Frobenius.
- **Pas l'hypothèse de Riemann des courbes.** Seulement son premier cas, le corps à p éléments, avec une constante trop grande. *Depuis :* tous les corps finis ; il manque encore la théorie de la fonction zêta.
- **Pas une vérification indépendante.** Une machine, une séance, un rapport. Ce dépôt contrôle le fichier, pas les preuves. *Depuis :* l'empreinte du fichier publié est celle du fichier que Lean a accepté.
- **Rien de neuf en mathématiques.** Et peut-être rien de neuf en Lean : nous ne le savons pas.
- **Le plan pour les corps finis n'est pas vérifié.** Ses énoncés sont essayés sur de petits corps. Lean peut en refuser la forme. *Depuis :* il n'en a refusé aucune.
- **Dans la preuve de novembre** : le fait sur les poids n'est pas lu ; la question de la perte locale reste ouverte ; et nous ne savons toujours pas pourquoi ½.
- **Une lecture.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Proposer à Lean les quatorze énoncés et le théorème sur tout corps fini. En passant : lire le fait sur les poids, et comparer l'empreinte du fichier publié à celle du fichier que Lean a accepté. *Depuis :* c'est fait, le jour même (« Tous les corps finis : la borne en √q, démontrée dans Lean »).

Fichiers : [`verification/stepanov_en_lean_2.md`](verification/stepanov_en_lean_2.md) (le rapport : les deux énoncés de la preuve de novembre, le tableau des treize énoncés, les corrections, le fichier final en entier et la réponse de Lean) ; [`verification/stepanov_en_lean_2_pour_claude_code.md`](verification/stepanov_en_lean_2_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce treizième rapport). Fichiers Lean : [`lean/Stepanov2.lean`](lean/Stepanov2.lean) (le fichier accepté : les sept briques, les treize énoncés, le théorème) et [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md) (ce qu'il démontre, et comment il a été vérifié). Programmes : [`calculs/stepanov_demontre.py`](calculs/stepanov_demontre.py) (le fichier comparé au rapport et à la marche à suivre, les appuis, le prix d'un relèvement, les courbes comptées ; sortie dans [`calculs/stepanov_demontre.txt`](calculs/stepanov_demontre.txt)) ; [`calculs/stepanov_corps_plan.py`](calculs/stepanov_corps_plan.py) (les quatorze énoncés du plan sur les corps finis, essayés un par un ; sortie dans [`calculs/stepanov_corps_plan.txt`](calculs/stepanov_corps_plan.txt)).

## Tous les corps finis : la borne en √q, démontrée dans Lean

**La question.** La section précédente démontrait dans Lean la borne de Stepanov sur le corps à p éléments, et donnait un plan pour tous les corps finis : quatorze énoncés, avec un autre genre de dérivée. Lean les accepte-t-il ? Et que dit le fait sur les poids, dans la preuve de novembre ?

**La réponse courte.**

- **Oui, tous.** D'après le rapport, Lean a accepté les quatorze énoncés, le théorème et ses trois suites, tels que le dossier les avait écrits. Aucun n'a été retouché.
- **Ce que le fichier démontre maintenant.** Sur tout corps fini de caractéristique impaire, à q éléments, la courbe y² = f(x), f de degré impair d, a un nombre de points N qui s'écarte de q d'au plus 5·d·√q.
- **C'est la borne en √q, sur tous les corps à la fois.** On sait depuis longtemps qu'elle entraîne l'hypothèse de Riemann de ces courbes. Ce passage demande la théorie de leur fonction zêta, qui n'est pas écrite ici.
- **C'est un théorème connu**, des années 1970. Sa constante est trop grande, et il ne dit rien de ζ.
- **L'empreinte concorde.** Le fichier publié la fois d'avant est, octet pour octet, celui que Lean avait accepté sur notre machine.
- **Le fait sur les poids est lu**, et il renvoie à deux autres lemmes. Le bilan des six comparaisons ne change pas.

**Ce qui a été fait.** L'après-midi du 21 décembre 2026, Claude Code a suivi une neuvième marche à suivre, dans le dossier vérifié, monté en lecture seule, réseau coupé. Dix secondes de Lean pour l'énoncé sur les poids. Puis le fichier de la fois d'avant, prolongé par trois objets et dix-huit énoncés : Lean les a acceptés comme phrases du premier coup. Les preuves ont été écrites en quatre lots, en treize minutes, lectures comprises. Deux lots sont passés à la première lecture ; les deux autres ont demandé une correction chacun, sur un nom ou un argument de Mathlib. Lean lit le fichier final, 1 680 lignes, en quatorze secondes. Rien n'a été reconstruit, et la copie n'a pas été touchée.

**Le théorème, et sa forme nette.** Soit L un corps fini de caractéristique impaire, à q éléments, f un polynôme de degré impair d à coefficients dans L, et N le nombre de couples (x, y) de L tels que y² = f(x). Pour tout entier ℓ avec 1 ≤ ℓ et ℓ + d < q :

> |N − q| ≤ 2d + (d + 1)·q/ℓ + d·ℓ·q/(q − d − ℓ).

En prenant pour ℓ la partie entière de √q, et sans plus aucune condition :

> |N − q| ≤ 5·d·√q.

Le premier énoncé est celui de la section précédente, avec q à la place de p. Le second ne laisse plus rien à choisir. Lean a aussi accepté que le premier, appliqué au corps à p éléments, redonne le théorème de la section précédente.

**Pourquoi il fallait une autre dérivée.** Sur un corps à q = pⁿ éléments, il faut une multiplicité ℓ voisine de √q, qui dépasse p dès que n ≥ 3. Or la dérivée p-ième de tout polynôme est nulle modulo p : au-delà de l'ordre p, les dérivées ordinaires ne voient plus rien. La dérivée de Hasse d'ordre k envoie x^n sur C(n, k)·x^(n−k), sans le facteur k! qui s'annule. Avec elle, « F et ses dérivées d'ordre plus petit que ℓ s'annulent en a » veut dire « a est racine d'ordre ℓ », pour tout ℓ.

**Les dix-huit énoncés.**

| Énoncé | Ce qu'il dit | Lignes de la preuve | Lot |
|---|---|---|---|
| H1 `RegleDeHasse` | la dérivée de Hasse d'ordre k de f^n·r est f^(n−k) fois un polynôme | 5 | 1 |
| H2 `DegreDeT` | le degré de ce polynôme | 14 | 1 |
| H3 `LineariteDeT` | il dépend linéairement de r | 12 | 1 |
| H4 `PuissancesDeX` | dériver à un ordre plus petit que q ne touche pas à x^(q·j) | 13 | 2 |
| H5 `AuxPointsHasse` | la valeur des dérivées de Hasse de F en un point | 13 | 2 |
| H6 `MultipliciteHasse` | dérivées de Hasse nulles jusqu'à l'ordre ℓ : racine d'ordre ℓ, sans condition sur ℓ | 5 | 2 |
| H7 `RacinesHasse` | si les Q_k sont nuls, ces dérivées s'annulent aux points voulus | 6 | 2 |
| H8 `DegreDeQq` | le degré de Q_k : le nombre d'équations | 23 | 3 |
| H9 `ExistenceHasse` | plus d'inconnues que d'équations : une solution non nulle | 35 | 3 |
| H10 `BlocDominantq` | le degré d'une somme de blocs r_j·x^(q·j) | 47 | 1 |
| H11 `NonNulq` | F n'est pas nul | 66 | 1 |
| H12 `DegreDeFq` | le degré de F | 21 | 1 |
| H13 `UnSigneq` | ℓ fois le nombre de points d'un signe ne dépasse pas le degré de F | 11 | 3 |
| H14 `Comptageq` | le décompte des points de la courbe | 34 | 2 |
| le théorème, `BorneDeStepanovCorps` | la première borne ci-dessus | 42 | 3 |
| la forme nette, `ExposantUnDemi` | la seconde | 47 | 4 |
| `SurLesExtensions` | la forme nette sur les corps à pⁿ éléments que Mathlib construit | 10 | 4 |
| `RedonneLeCasPremier` | le théorème, appliqué au corps à p éléments, est celui de la section précédente | 6 | 4 |

Les dix-huit preuves font 410 lignes, et seize appoints 217 de plus. Les deux erreurs rencontrées venaient de Mathlib : la forme d'une somme, et un argument à rendre explicite. H4 demandait de savoir que p divise C(pⁿ·j, i) pour 0 < i < pⁿ ; la récurrence proposée est passée du premier coup. Pour la forme nette, Claude Code a pris d'autres bornes intermédiaires que celles de la marche à suivre : c'est un choix de preuve, l'énoncé est le même.

Un programme a relevé quelle preuve cite quelle autre. La forme nette s'appuie sur le théorème et sur les quatorze énoncés ; du fichier de la section précédente, elle ne se sert que de deux théorèmes, l'arithmétique et le compte des racines. C'est donc une seconde démonstration, complète, et non un ajout à la première.

**Ce que ce dépôt contrôle, et ce qu'il ne contrôle pas.** Il n'y a toujours pas de Lean ici. Le programme contrôle ceci.

- **Le fichier publié est le texte du rapport**, au caractère près, et son empreinte, recalculée ici, est celle que le rapport a relevée sur la machine.
- **Le fichier de la section précédente** a la même empreinte ici et sur la machine : ce qui est publié est bien ce que Lean avait lu.
- **Les dix-huit énoncés y figurent tels qu'ils avaient été donnés**, au caractère près.
- **Aucun raccourci** : ni preuve laissée en blanc, ni axiome ajouté, ni calcul admis sans preuve.
- **Les appuis sont ceux du plan**, et la réponse de Lean nomme, pour chacun des dix-huit, les trois mêmes axiomes.

**Ce que le théorème dit, en chiffres.** D'abord une même courbe, y² = x³ + x + 1, comptée sur les corps à p, p², p³… éléments.

| p | n | q = pⁿ | N compté | Écart | 2·√q | 5·d·√q |
|---|---|---|---|---|---|---|
| 3 | 1 | 3 | 3 | 0 | 3,5 | 26,0 |
| 3 | 2 | 9 | 15 | 6 | 6,0 | 45,0 |
| 3 | 3 | 27 | 27 | 0 | 10,4 | 77,9 |
| 3 | 4 | 81 | 63 | 18 | 18,0 | 135,0 |
| 3 | 5 | 243 | 243 | 0 | 31,2 | 233,8 |
| 5 | 1 | 5 | 8 | 3 | 4,5 | 33,5 |
| 5 | 2 | 25 | 26 | 1 | 10,0 | 75,0 |
| 5 | 3 | 125 | 107 | 18 | 22,4 | 167,7 |
| 7 | 1 | 7 | 4 | 3 | 5,3 | 39,7 |
| 7 | 2 | 49 | 54 | 5 | 14,0 | 105,0 |
| 7 | 3 | 343 | 379 | 36 | 37,0 | 277,8 |

Chacun de ces comptes est aussi celui qu'on prédit à partir du seul compte sur le corps à p éléments, par une récurrence à deux termes. Cette récurrence vient de la fonction zêta de la courbe : c'est la théorie qui n'est pas écrite dans le fichier Lean. Le fichier borne chaque ligne ; il ne sait pas qu'elles sont liées.

Puis tous les polynômes x³ + a·x² + b·x + c, sur sept corps qui ne sont pas des corps à p éléments : 4 409 813 courbes, comptées une à une.

| q | Courbes | Le plus grand écart compté | 2·√q | La borne démontrée | Pour ℓ | 5·d·√q |
|---|---|---|---|---|---|---|
| 9 | 729 | 6 | 6,0 | 37,5 | 2 | 45,0 |
| 25 | 15 625 | 10 | 10,0 | 47,7 | 4 | 75,0 |
| 27 | 19 683 | 10 | 10,4 | 48,9 | 5 | 77,9 |
| 49 | 117 649 | 14 | 14,0 | 60,4 | 7 | 105,0 |
| 81 | 531 441 | 18 | 18,0 | 73,7 | 9 | 135,0 |
| 121 | 1 771 561 | 22 | 22,0 | 87,3 | 11 | 165,0 |
| 125 | 1 953 125 | 22 | 22,4 | 88,6 | 12 | 167,7 |

Le plus grand écart vaut chaque fois la partie entière de 2·√q : la vraie borne est atteinte. La borne démontrée, avec la meilleure multiplicité, vaut de 4,0 à 6,2 fois cet écart ; sa forme nette, de 7,5 à 7,8 fois. Le bon exposant, une constante trop grande.

**Il faut dire ce que c'est.**

- **Un théorème connu.** Stepanov pour le corps à p éléments (1969) ; il a été étendu dans les années suivantes, par Stepanov lui-même, Schmidt et Bombieri. Nous ne savons toujours pas si d'autres l'avaient écrit en Lean.
- **Une borne sur un nombre de points.** L'hypothèse de Riemann d'une courbe est un énoncé sur les zéros de sa fonction zêta. On sait qu'une borne en √q sur tous les corps l'entraîne ; ce passage n'est pas dans le fichier.
- **Des courbes particulières.** y² = f(x) avec f de degré impair, en caractéristique impaire. Ni le degré pair, ni la caractéristique 2, ni les autres courbes.
- **Une constante trop grande** : 5·d, quand la vraie est d − 1.
- **Des preuves écrites par une machine, en treize minutes.** Le gage est Lean, sur notre machine. Personne d'autre ne l'a encore relancé.
- **Rien sur ζ.** Les entiers n'ont pas de Frobenius.

**Le fait sur les poids, dans la preuve de novembre.** Lean affiche son énoncé : pour tout rang j ≤ 2·m dans la chaîne, et toute place infinie du corps E, le poids w_j vaut au plus 2·b. C'est ce que nous lisions dans son nom. Sa preuve tient en une ligne et renvoie à deux lemmes écrits à la main : le poids vaut au plus un « poids nominal » plus un terme, et cette somme au plus 2·b. Ces deux lemmes ne sont pas lus. Nous ne savons donc pas si le poids approche 2·b, ni si la condition j ≤ 2·m y joue. *Depuis :* ils sont lus. Le poids dépasse à peine b, et la condition y joue, sans peser (« Les poids lus, la borne en sommes de caractères, et de quoi relancer Lean »).

Une correction de méthode, que le rapport signale. La commande qui relève les comparaisons de tailles ne suit pas les lemmes écrits à la main qu'une preuve cite. Son « aucune comparaison », ici et pour le premier lemme de la section précédente, ne dit donc rien de ces lemmes-là.

Le bilan ne change pas : quatre vraies contraintes, dont une avec une réserve, et deux arrondis. Pour les pertes permises, il reste deux lemmes à lire. *Depuis :* ils sont lus.

**Ce que ça ne montre pas.**

- **Rien sur ζ.**
- **Pas l'énoncé sur les zéros** des fonctions zêta de ces courbes : seulement la borne qui l'entraîne.
- **Pas une vérification indépendante.** Une machine, une séance, un rapport. Les empreintes disent que le fichier publié est le bon, pas qu'un autre l'a relu.
- **Rien de neuf en mathématiques.**
- **Dans la preuve de novembre** : deux lemmes sur les poids ne sont pas lus ; la question de la perte locale reste ouverte ; et nous ne savons toujours pas pourquoi ½. *Depuis :* les deux lemmes sont lus, et le ½ a une réponse partielle (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »).
- **Une lecture.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Trois directions, de la plus courte à la plus longue. Lire les deux lemmes sur les poids, et dire la borne avec le caractère quadratique de Mathlib : une séance courte. Publier un fichier de projet, pour que d'autres puissent relancer Lean sur ces fichiers. Écrire la fonction zêta de ces courbes, pour passer de la borne aux zéros : c'est une théorie entière, plusieurs séances, sans garantie. *Depuis :* la première est faite, et le fichier de projet est publié, sans avoir été essayé (« Les poids lus, la borne en sommes de caractères, et de quoi relancer Lean »).

Fichiers : [`verification/stepanov_en_lean_3.md`](verification/stepanov_en_lean_3.md) (le rapport : l'énoncé sur les poids, l'empreinte, le tableau des dix-huit énoncés, les corrections, le fichier final en entier et la réponse de Lean) ; [`verification/stepanov_en_lean_3_pour_claude_code.md`](verification/stepanov_en_lean_3_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce quatorzième rapport). Fichiers Lean : [`lean/Stepanov3.lean`](lean/Stepanov3.lean) (le fichier accepté) et [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md) (ce qu'il démontre, ses empreintes, comment il a été vérifié). Programme : [`calculs/stepanov_corps_demontre.py`](calculs/stepanov_corps_demontre.py) (le fichier comparé au rapport et à la marche à suivre, les empreintes, les appuis, les courbes comptées ; sortie dans [`calculs/stepanov_corps_demontre.txt`](calculs/stepanov_corps_demontre.txt)).

## Les poids lus, la borne en sommes de caractères, et de quoi relancer Lean

**La question.** Il restait trois choses courtes. Dans la preuve de novembre : que disent les deux lemmes d'où vient « un poids vaut au plus 2·b » ? Dans nos fichiers Lean : peut-on dire la borne comme les livres la disent, avec le caractère quadratique ? Et avec quelle version de Lean d'autres pourraient-ils relancer la vérification ?

**La réponse courte.**

- **Les poids valent au plus b, à très peu près, et non 2·b.** Le « 2·b » est un arrondi, du double. Pour les pertes permises, la marge est donc de 4, à cette lecture. C'est une constante : la fenêtre autour de ½ ne change pas.
- **Une septième comparaison où la longueur de la chaîne figure**, très lâche : elle ne céderait que pour une chaîne longue comme x².
- **Lean a accepté quatre énoncés de plus**, tels qu'écrits. Trois redisent la borne de la section précédente ; le quatrième est une pièce isolée du chemin vers les zéros.
- **Un fichier de projet est publié**, avec la version de Lean et le commit de Mathlib relevés sur notre machine. Il n'a été essayé nulle part. *Depuis le 23 décembre :* il l'a été, avec succès, sur une machine de GitHub.
- **Le bilan des six comparaisons ne change pas.** Rien de tout cela ne touche à ζ.

**Ce qui a été fait.** Le 21 décembre 2026, vers 15 heures, Claude Code a suivi une dixième marche à suivre, dans le dossier vérifié, monté en lecture seule, réseau coupé. Quinze secondes de Lean pour les deux lemmes sur les poids. Une lecture de deux fichiers pour la version de Lean. Puis quatre minutes pour les quatre énoncés : Lean les a acceptés comme phrases du premier coup, et toutes les preuves sont passées à la première lecture. Rien n'a été reconstruit, et la copie n'a pas été touchée.

**Les poids.** Le rapport recopie les deux définitions, les deux énoncés, et la comparaison de tailles de chacun.

| Ce que Lean affiche | Ce qu'on y lit |
|---|---|
| la définition du poids au rang j | un poids de départ, b₁ ou b₂ selon la place, plus j pas de hauteur h, plus un demi-pas h₂ |
| la définition du poids nominal | a/x pour une place dite épaisse, a/x₁ pour les autres |
| l'énoncé de `Data.w_le_nominalWeight_add` | tant que j ≤ 2·m, le poids dépasse le poids nominal d'au plus x^42 |
| sa comparaison de tailles | N₀·t + (2·m·h + h₂) ≤ x^42, où N₀ est une constante de la preuve et t le degré d'une tour de corps |
| l'énoncé de `Data.nominalWeight_add_le` | le poids nominal, plus x^42, vaut au plus 2·b |
| sa comparaison de tailles | N₀·t/x + x^42 ≤ b |

Les poids montent donc d'un pas h à chaque rang de la chaîne. Toute la montée, 2·m·h, tient sous x^42. Et x^42 n'est rien devant b : aux tailles de la preuve, c'est au plus b à la puissance 4·10⁻¹¹.

La seconde comparaison dit d'où vient le 2. Nous y lisons que le poids nominal vaut au plus b, plus un reste N₀·t/x ; l'énoncé remplace ce reste, augmenté de x^42, par b. Le poids vaut donc au plus b, à très peu près. Le « 2·b » en est le double.

**Ce que cela change au compte des pertes permises.** Lean énonce une perte d'au plus N^(3·m·f·b), pour 4·m·f·b permis. Les lectures successives donnent :

| Lecture | Ce que les lemmes établissent | Marge |
|---|---|---|
| l'énoncé seul | N^(3·m·f·b) | 4/3 |
| le prix d'un relèvement est un arrondi (deux sections plus haut) | N^(2·m·f·b), à très peu près | 2 |
| le poids 2·b est un arrondi lui aussi | N^(m·f·b), à très peu près | 4 |

Le détail de la dernière ligne : ϱ + 1 paires, deux emplois par paire, un poids d'au plus b sur chacune de f places, soit m·f·b ; plus m relèvements d'un prix négligeable. Ces deux arrondis remplacent b par 2·b, et presque rien par f·b. Aucun ne met m à la place d'un nombre plus petit. Le facteur m reste un compte, et la comparaison reste une vraie contrainte : seule sa constante a du jeu.

**Une septième comparaison.** La première comparaison ci-dessus cite m, et Lean l'y borne comme ailleurs, par e²·√x. Elle n'était pas parmi les six qui cèdent quand on allonge la chaîne, et on voit pourquoi : avec les exposants que Lean connaît, elle demande m·h ≤ x^42 à peu près, et h vaut au plus x^40. Elle ne céderait que pour une chaîne longue comme x². Elle tient aussi à la constante N₀, que nous n'avons pas relevée : il suffit qu'elle soit plus petite que 2·10¹⁷ aux tailles essayées.

**Le bilan des six comparaisons** ne change pas : quatre vraies contraintes, dont une avec une réserve, et deux arrondis. Pour les pertes permises, tous les lemmes nommés sont maintenant lus. *Depuis :* trois vraies contraintes, deux arrondis, et une définition plus large que nécessaire (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).

**Les quatre énoncés acceptés par Lean.** χ est le caractère quadratique de Mathlib : χ(a) vaut 1 si a est un carré non nul, −1 si a n'est pas un carré, 0 si a = 0.

| Énoncé | Ce qu'il dit | Lignes de la preuve |
|---|---|---|
| C1 `PointsEtCaractere` | sur un corps fini de caractéristique impaire : N = q + la somme des χ(f(x)) | 6 |
| C2 `SommeDeCaracteres` | pour f de degré impair d : cette somme vaut au plus 5·d·√q en valeur absolue | 11 |
| C3 `ExposantUnDemiPremier` | sur le corps à p éléments : l'écart entre N et p vaut au plus 5·d·√p | 5 |
| C4 `SommesDePuissances` | si les sommes des puissances n-ièmes de nombres complexes sont bornées par C·R^n, chacun est de module au plus R | 77 |

C2 est la forme sous laquelle les livres citent ce résultat : la borne de Weil pour les sommes de caractères, avec ici une constante 5·d au lieu de d − 1. C1, C2 et C3 ne démontrent rien de plus que la section précédente : ils le redisent.

C4 est d'une autre nature. C'est un lemme classique d'analyse, qui ne parle pas de courbes. Dans les livres, il fait le dernier pas vers les zéros : si les écarts sur les corps à q, q², q³… éléments s'écrivent comme des sommes de puissances de quelques nombres ω, une borne en √q sur chacun force |ω| ≤ √q. Mais il faut d'abord savoir que ces écarts s'écrivent ainsi. C'est la théorie de la fonction zêta de la courbe, et elle n'est pas dans le fichier : C4 y est une pièce isolée.

Pour C4, Claude Code n'a suivi aucune des deux voies proposées. Sa preuve fait la moyenne des carrés : la somme des |t_n|², pour n de 1 à N, est bornée si les t_n décroissent, et vaut au moins N moins une constante si l'un des nombres est de module 1. Elle est passée du premier coup.

**De quoi relancer Lean.** Le rapport relève, dans le dossier vérifié, la version de Lean et le commit de Mathlib ; les deux sont dans la notice. Le dossier publie donc un fichier de projet qui les fixe, avec les quatre fichiers à lire. Avec Lean installé et une connexion, deux commandes devraient suffire : l'une télécharge Mathlib déjà compilé, l'autre relit nos fichiers. Elles sont dans la notice du dossier des fichiers Lean.

Ce fichier de projet n'a été essayé nulle part : pas ici, où il n'y a pas de Lean, et pas sur notre machine, où le réseau est coupé pendant les vérifications. Tant que personne ne l'a lancé, il ne vaut rien de plus qu'une indication. *Depuis le 23 décembre :* il a été lancé sur une machine de GitHub, et il marche.

**Ce que ce dépôt contrôle.** Le fichier Lean publié est reconstitué ici à partir du fichier précédent et de la partie neuve du rapport ; son empreinte est celle que le rapport a relevée sur la machine. Les quatre énoncés y figurent tels qu'ils avaient été donnés, et le fichier ne contient aucun raccourci. Un contrôle par le calcul accompagne C1 et C2, sur douze corps de 3 à 125 éléments ; un autre montre C4 dans son cas d'égalité, sur une courbe dont on connaît les deux nombres ω.

**Ce que ça ne montre pas.**

- **Rien sur ζ.**
- **Pas l'énoncé sur les zéros** des fonctions zêta des courbes. C4 en est le dernier pas, sans ce qui le précède.
- **Pas une vérification indépendante.** Le fichier de projet n'est pas essayé, et personne d'autre que nous n'a relancé Lean. *Depuis le 23 décembre :* un contrôle automatique le fait sur une machine de GitHub, à chaque changement de ces fichiers. Le 23 décembre 2026, son premier lancement a réussi, en trois minutes : une machine de GitHub a relu les quatre fichiers, avec le même Lean et le même Mathlib, et obtenu les réponses attendues. C'est une seconde machine, pas un second regard : même Lean, mêmes énoncés, et aucun mathématicien. Le détail est dans [la notice des fichiers Lean](lean/LISEZ_MOI.md).
- **Sur les poids, une lecture.** « Le poids nominal vaut au plus b, plus un reste » se lit dans une comparaison et dans une ligne de preuve ; ce n'est pas un énoncé que Lean affiche. Et nous n'avons pas relevé N₀.
- **Toujours pas pourquoi ½** dans la preuve de novembre. La question de la perte locale reste ouverte. *Depuis :* le ½ a une réponse partielle (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes ») ; pour la perte locale, Lean a accepté le lemme récrit cas par cas (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).
- **Aucun mathématicien n'a relu ces lectures.**
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Faire relancer Lean ailleurs que sur notre machine : c'est ce qui manque le plus à ces fichiers. Puis, bien plus loin, la fonction zêta de ces courbes. *Depuis le 23 décembre :* le contrôle automatique est en place, et son premier lancement a réussi.

Fichiers : [`verification/poids_et_caracteres.md`](verification/poids_et_caracteres.md) (le rapport : les deux lemmes, leurs sources et leurs comparaisons, les définitions, la version de Lean, la partie neuve du fichier et la réponse de Lean) ; [`verification/poids_et_caracteres_pour_claude_code.md`](verification/poids_et_caracteres_pour_claude_code.md) (la marche à suivre) ; [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md) (la licence des extraits, mise à jour pour ce quinzième rapport). Fichiers Lean : [`lean/Stepanov4.lean`](lean/Stepanov4.lean) (le fichier accepté), [`lean/lakefile.toml`](lean/lakefile.toml) et [`lean/lean-toolchain`](lean/lean-toolchain) (le fichier de projet, non essayé), [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md) (ce que les fichiers démontrent, leurs empreintes, les deux commandes). Programme : [`calculs/poids_et_caracteres.py`](calculs/poids_et_caracteres.py) (le fichier reconstitué et son empreinte, les deux comparaisons sur les poids, le fichier de projet comparé au rapport, les deux contrôles par le calcul ; sortie dans [`calculs/poids_et_caracteres.txt`](calculs/poids_et_caracteres.txt)).

## Pourquoi ½ : un bras de levier, un étau, et le bord des ondes

**La question.** Depuis le 19 décembre, ce dossier suit la longueur m de la chaîne dans la preuve de novembre, et répète qu'il ne sait « toujours pas pourquoi ½ ». Les six comparaisons étudiées disent pourquoi la chaîne ne peut pas dépasser √x. Mais d'où vient le gain que la preuve tire d'une chaîne longue ? Et s'arrête-t-elle à √x par prudence, ou parce qu'il le faut ?

**La réponse courte.**

- **Le gain est un bras de levier.** Chacun des m relèvements apporte la même somme sur les nombres premiers. Le reste de cette somme est donc compté m fois, alors que les erreurs ne sont payées qu'une fois. D'où : reste ≤ erreurs/m. Cela se lit dans trois définitions.
- **L'étau ne perd rien.** Deux bornes sur un même volume donnent m·reste ≤ 24·log b·budget, à très peu près. La preuve arrondit ensuite à (log b)²·budget : un facteur log b/24.
- **x n'est pas choisi à part.** C'est le rapport entre la longueur a d'une ligne et le poids d'un relèvement. Le budget vaut x fois le poids ; un relèvement coûte à peu près m fois le poids, et il y en a m. D'où m² ≤ x.
- **Le reste ne s'éteint pas.** Pour le module 1, nous l'avons calculé de deux façons jusqu'à 10¹² : par les 37 607 912 018 nombres premiers, et par 571 zéros. C'est la même courbe, à 0,0016 près, sans aucun réglage. Multipliée par √x, elle va et vient entre −1,97 et +2,39.
- **Un troisième bord.** Avec une chaîne plus longue que x^(½ + 6,2·ε), la dernière ligne de la preuve affirmerait une chose fausse, si l'erreur du module 18 480 se tient comme nos mesures le montrent. Une comparaison devait donc céder avant. La preuve cède à ½ + 0,9·ε.
- **Le ½ est pris entre un but et une vérité.** En dessous, la preuve ne conclut pas : ½ est l'exposant de l'hypothèse. Au-dessus, elle conclurait trop : les ondes des zéros ont cette taille-là. Ce n'est pas la raison profonde du ½, et rien ici ne démontre l'hypothèse de Riemann.

**Ce qui a été fait.** Le 24 décembre 2026. Cette fois, aucune marche à suivre : tout se lit dans cinq rapports déjà publiés. Un programme vérifie que les 33 lignes de Lean citées y figurent mot pour mot, puis refait chaque déduction sur des nombres. Deux calculs neufs l'accompagnent : un crible de tous les nombres premiers jusqu'à 10¹², et les zéros de deux fonctions.

**Le bras de levier.** La preuve mesure une famille de formes par une « hauteur par ligne ». Lean la définit ainsi : m fois la somme, sur des places appelées « sommets », de la taille d'un jet moins une somme sur les nombres premiers ; plus m·k fois le coût U d'une direction ; moins a·log N par sommet, où N est le niveau. Deux autres définitions suivent. La hauteur principale vaut m·k·U. Le reste est la somme sur les nombres premiers, moins sa valeur attendue. En développant :

> hauteur par ligne = hauteur principale − m·reste + (nombre de sommets)·(m·(taille d'un jet − valeur attendue) − a·log N).

Lean prouve cette identité en deux mots. Le programme la refait en fractions exactes, sur 2 000 tirages. Trois choses s'y lisent.

- **Le m devant le reste vient de la définition.** Il y a m relèvements, et la même somme pour chacun.
- **Le niveau paie l'excès attendu.** La preuve choisit N pour que a·log N annule m fois l'excès attendu d'un relèvement ; son commentaire dit « m a (w + G) cancels ». Ce qui reste à payer ne dépend presque pas de m : sur les 192 points de notre grille, le terme en m y pèse moins que e^(−6·10²⁷) fois le terme en a.
- **Le reste, lui, n'est payé par personne.** C'est lui que l'étau va coincer.

**L'étau.** L'inégalité principale de la preuve dit : m·reste ≤ (log b)²·budget. Sa preuve tient en vingt-cinq lignes, recopiées dans le rapport sur le plan des auteurs. Elle serre deux bornes sur le volume d'une même famille de n formes. On note D la dimension, et L = log b·budget l'unité d'erreur.

| | Ce que Lean énonce | D'où cela vient |
|---|---|---|
| Borne du haut | il existe n formes indépendantes, avec n ≥ (1 − 4/b²)·D, d'indice au plus 5·D·log(1 + b²)·budget, dont le volume, au carré, vaut au plus exp(n·h), où h = principale − m·reste + L | théorèmes A et B, et le choix du niveau |
| Borne du bas | pour une telle famille, D·(principale − 3·L) ≤ n·h + 2·indice | théorème C |

La hauteur principale s'annule entre les deux. Il sort : m·reste ≤ 4·L + 4·x⁹⁹ + 10·log(1 + b²)·budget. Le programme refait cette déduction en fractions exactes sur 20 000 tirages, et construit un cas où elle est une égalité : elle ne perd rien.

| Erreur | D'où elle vient | En unités de log b·budget |
|---|---|---|
| La longueur des formes | théorème A | 1 |
| Le volume | théorème C | 3 |
| L'indice | théorèmes A et B | 20 |
| Les dimensions manquantes | théorème B | négligeable |
| Total | | 24 |

C'est le décompte que les auteurs donnent en commentaire, en tête de leur fichier principal. La preuve conclut par une comparaison de tailles, contre (log b)²·budget. Sur les 192 points, le petit côté vaut 24/log b fois le grand : de 1,6·10⁻³⁹ à 3,7·10⁻²⁷. C'est un arrondi, d'un facteur log b/24 ; en exposant de x, un ε entier, puisque log b = x^ε.

Aucune de ces erreurs ne dépend de m. C'est dans les preuves des théorèmes A, B et C que les coûts qui grandissent avec m doivent tenir dans ce budget : ce sont les six comparaisons des sections précédentes. Divisée par m, puis par a et par le nombre de places épaisses, l'inégalité devient la dernière ligne de la preuve : l'erreur sur les nombres premiers vaut au plus f·(log b)⁵/(m·nombre de places épaisses), plus un terme négligeable. Voilà le 1/m.

**D'où vient x.** D'après sa définition, la somme sur les nombres premiers pèse l'entier ν par max(a/ν − poids, 0). Aux places épaisses, le poids nominal vaut a/x. Là, un entier ν ne compte que si ν ≤ x, et la somme vaut a fois celle des λ(ν)·(1/ν − 1/x) : la somme même de l'erreur que Lean nomme « primeError ». Le programme le vérifie en fractions exactes. Ailleurs, le poids vaut a/x₁, et la coupure est la seconde échelle x₁. Donc x = a/poids : la coupure des nombres premiers est le rapport de deux grandeurs de la preuve. Le compte se fait alors en trois lignes.

- **Le budget** vaut f·a·(log b)³ : f fois x fois le poids, à une puissance de log b près.
- **Chaque relèvement** en reçoit la m-ième part. Il coûte, lui, à peu près m fois f fois le poids : c'est ce que montrent les sections précédentes.
- **Il faut donc** m·f·poids ≤ f·x·poids/m, c'est-à-dire m² ≤ x.

C'est le « x/m + m » que le plan en six étapes annonçait, lu cette fois des deux côtés : le x/m dans une définition et un étau, le m dans six comparaisons.

**Les ondes.** Jusqu'où le reste peut-il descendre ? La dernière ligne majore l'erreur du module 18 480. Pour ce module, le dossier a cinq courbes mesurées jusqu'à 10¹⁵ (« La constante de l'erreur, calculée à part ») : multipliées par √x, elles restent entre −0,20 et +0,25, sans s'éteindre. Mais il faudrait les zéros de 7 680 fonctions L pour dire pourquoi. Pour le module 1, deux fonctions suffisent : ζ, et la fonction L du symbole de Legendre modulo d. Ce reste-là figure aussi dans la preuve : c'est le second terme du reste, que la preuve prend à sa seconde échelle. Nous l'avons calculé de deux façons, pour d = 9 239.

- **Par les nombres premiers.** Un crible pèse chaque nombre premier jusqu'à 10¹² comme le fait la preuve : 37 607 912 018 nombres premiers, dont 18 803 955 074 avec un poids non nul. La constante est calculée à part, par la fonction L : −3,474241815440. Rien n'est réglé.
- **Par les zéros.** 369 zéros de la fonction L jusqu'à la hauteur 200, et 202 zéros de ζ jusqu'à 400, tous sur la droite critique. Un zéro de hauteur γ donne une onde, cos(γ·ln x)/(¼ + γ²). La formule, classique, dit que √x fois le reste est deux fois la somme des ondes de ζ, moins deux fois celle des ondes de L, plus des termes qui s'éteignent.

![En haut, une courbe bleue qui oscille entre −2 et +2,4 de 10³ à 10¹², couverte de petits cercles orange qui la suivent exactement : le reste mesuré sur les nombres premiers, et le même recalculé par les zéros. En bas, un coin dont la pointe est en ½ : en abscisse ε de 0 à 0,01, en ordonnée l'exposant θ ; un trait noir monte jusqu'à 0,562, au-dessus d'une zone rose ; un trait orange monte jusqu'à 0,509 ; un trait bleu descend jusqu'à 0,482 ; la zone grise entre le bleu et l'orange est la fenêtre de la preuve](pourquoi_un_demi.png)

| Décade | √x fois le reste, du plus bas au plus haut | Plus grand écart entre les deux calculs |
|---|---|---|
| 10³ à 10⁴ | de −0,60 à +1,60 | 0,0010 |
| 10⁴ à 10⁵ | de −1,51 à +1,66 | 0,0010 |
| 10⁵ à 10⁶ | de −1,53 à +1,89 | 0,0013 |
| 10⁶ à 10⁷ | de −0,67 à +1,91 | 0,0010 |
| 10⁷ à 10⁸ | de −1,18 à −0,32 | 0,0012 |
| 10⁸ à 10⁹ | de −1,15 à +2,39 | 0,0016 |
| 10⁹ à 10¹⁰ | de −1,97 à +1,92 | 0,0010 |
| 10¹⁰ à 10¹¹ | de −1,24 à +1,08 | 0,0011 |
| 10¹¹ à 10¹² | de −0,52 à +1,25 | 0,0012 |

- **C'est la même courbe.** Le plus grand écart vaut 0,0016, pour une courbe qui parcourt 4,4 de bas en haut. Une erreur d'un cent-millième sur la constante la ferait dériver de 10 en 10¹².
- **Aucun zéro ne manque, à ce contrôle près.** En x = 1, la formule doit redonner la constante. Elle fixe donc le poids total des ondes. Les zéros calculés laissent 0,0041 pour ζ et 0,0216 pour L ; la densité connue des zéros plus hauts prévoit 0,0041 et 0,0216. L'écart entre les deux courbes ne peut pas dépasser ce poids, 0,026.
- **Deux contrôles de plus.** La fonction L redonne deux fois le nombre de classes de ℚ(√−9 239), 139, à douze décimales. Et les zéros de ζ sont ceux de la table du dépôt, à un milliardième près.
- **La bande ne se referme pas.** De 10³ à 10¹², √x est multiplié par 31 623, et la courbe garde sa hauteur. La somme des 571 ondes, suivie jusqu'à ln x = 3 000, dépasse encore +2,3 et descend encore sous −1,9. C'est une somme finie de cosinus : elle repasse indéfiniment près de chacune de ses valeurs.

**Le troisième bord.** Supposons une chaîne de longueur m = x^θ. La dernière ligne donnerait une erreur d'au plus (log b)^6,2/m, à une constante près : x^(6,2·ε − θ). Or cette erreur, multipliée par √x, repasse sans cesse au-dessus d'un niveau positif : les mesures le montrent pour le module 18 480, et les ondes l'expliquent pour le module 1. Si c'est bien le cas, il faut 6,2·ε − θ ≥ −½. Une chaîne plus longue que x^(½ + 6,2·ε) ne peut pas à la fois exister et passer toutes les comparaisons.

| Bord | La chaîne peut aller | Pour ε = 0,01 |
|---|---|---|
| Les ondes : au-delà, la dernière ligne affirmerait une chose fausse | jamais au-delà de θ = ½ + 6,2·ε | 0,562 |
| Le même bord, sans l'arrondi de l'inégalité principale | jamais au-delà de θ = ½ + 5,2·ε | 0,552 |
| Budgets de ligne (*depuis :* au plus juste, ½ + 1,4·ε environ) ; formes de comparaison ; multiplicateurs de ligne | jusqu'à θ = ½ + 0,9·ε | 0,509 |
| Dernière ligne de la preuve | à partir de θ = ½ − 1,8·ε | 0,482 |
| La même, sans l'arrondi de l'inégalité principale | à partir de θ = ½ − 2,8·ε | 0,472 |

La preuve cède à ½ + 0,9·ε : bien avant le bord des ondes. Entre les deux, il y a de la place que les ondes laisseraient et que cette preuve ne prend pas. Les trois bords se rejoignent en ½ quand ε tend vers 0.

Notre lecture, donc. Une preuve de cette forme, avec un gain en 1/m et des pertes en puissances de log b, est coincée. Avec une chaîne plus courte que √x, elle ne conclut pas. Avec une chaîne nettement plus longue, elle conclurait trop. Il fallait qu'un coût grandisse avec m et l'arrête près de √x. Les sections précédentes disent lequel : m relèvements qui coûtent chacun m fois le poids, contre un budget de x fois le poids.

**Ce que ça ne montre pas.**

- **Pas la raison profonde.** Pourquoi un relèvement coûte m fois le poids reste un constat, lu dans des tailles d'espaces. Et rien ne dit qu'une autre preuve aurait cette forme.
- **Le troisième bord est conditionnel.** Il suppose que l'erreur du module 18 480, multipliée par √x, repasse sans cesse au-dessus d'un niveau positif. Pour ce module, nous n'avons que des mesures. Pour le module 1, c'est établi pour la somme des 571 ondes calculées ; au-delà, c'est un raisonnement classique, que personne n'a formalisé ici. Un zéro placé exactement en ½ déplacerait la bande ; pour le module 1, le calcul n'en voit pas.
- **« Exister et passer ».** Le bord ne dit pas laquelle des deux choses manquerait à une chaîne trop longue.
- **Des énoncés, pas leurs preuves.** Nous lisons ce que disent les théorèmes A, B et C, et la déduction qui les serre. Leurs preuves ne sont pas lues.
- **Des calculs en virgule flottante**, sans encadrement démontré. Les zéros sont cherchés par changements de signe ; leur nombre s'accorde avec la formule de comptage, 369 pour 369,10 et 202 pour 201,64.
- **Une lecture d'amateur.** Les mots « bras de levier », « étau » et « bord des ondes » sont de nous. Aucun mathématicien ne les a relus.
- **La réserve sur la perte locale reste ouverte.** *Depuis :* Lean a accepté le lemme récrit cas par cas ; la somme reste un calcul (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Revenir à la perte locale, la seule réserve qui reste sur le bord à ½ + 0,9·ε. Ou faire relire nos fichiers Lean par un second noyau, indépendant du premier. *Depuis :* la perte locale est reprise (« La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture »).

Programmes : [`calculs/pourquoi_un_demi.py`](calculs/pourquoi_un_demi.py) (les citations, les trois déductions, la comparaison des deux calculs, la fenêtre ; sortie dans [`calculs/pourquoi_un_demi.txt`](calculs/pourquoi_un_demi.txt)) ; [`calculs/reste_m1.c`](calculs/reste_m1.c) (le crible, quarante minutes de calcul) et [`calculs/reste_m1_assemble.py`](calculs/reste_m1_assemble.py) ; [`calculs/zeros_L_reel.py`](calculs/zeros_L_reel.py) (les zéros et les constantes, dix minutes). Données : [`calculs/reste_m1_d9239.txt`](calculs/reste_m1_d9239.txt) (les sommes du crible, 200 jalons par décade) ; [`calculs/zeros_L_d9239.txt`](calculs/zeros_L_d9239.txt) (les 571 zéros).

## La perte locale, cas par cas : Lean accepte l'énoncé, et corrige notre lecture

**La question.** La comparaison des budgets de ligne tient la chaîne de la preuve de novembre à ½ + 0,9·ε. Depuis le 20 décembre, le dossier la classe « vraie contrainte, avec une réserve » : la perte locale, définie de la même façon pour tous les nombres premiers, semblait plus large que ce dont la preuve a besoin. Cette réserve reposait sur notre lecture d'une preuve de 64 lignes, sans contrôle. Lean la confirme-t-il ?

**La réponse courte.**

- **Oui, pour le lemme.** Lean a accepté le lemme des auteurs récrit avec une hypothèse plus faible, cas par cas. Le terme qui porte la longueur de la chaîne ne sert que dans un cas sur quatre, et le dernier cas ne demande rien.
- **Avec une correction.** Notre énoncé oubliait un δ dans le deuxième cas. Lean l'a refusé, et une constante doublée a suffi. L'erreur est de notre lecture ; elle ne touche pas la conclusion.
- **Le lemme d'origine s'en déduit.** Lean l'a accepté aussi. L'énoncé récrit dit donc au moins autant que celui des auteurs.
- **La somme reste un calcul.** Additionné sur les nombres premiers, le besoin serait environ 6 000·ln b/ln x fois plus petit que la perte permise. Lean n'a pas démontré cette somme : il en a démontré deux pas. Pour le plus petit cas permis, nous l'avons calculée sur 12,3 milliards de nombres premiers. *Depuis :* Lean a démontré une borne de cette somme (« La somme du troisième cas, démontrée dans Lean »).
- **Le bilan change.** Trois vraies contraintes, deux arrondis, et une définition plus large que nécessaire. La fenêtre laissée à la chaîne ne change pas.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 24 décembre 2026, Claude Code a suivi la marche à suivre [`la_perte_locale_pour_claude_code.md`](verification/la_perte_locale_pour_claude_code.md), dans le dossier vérifié, en lecture seule, réseau coupé. Son rapport est publié sans changement : [`la_perte_locale.md`](verification/la_perte_locale.md). Ce jour-là, chaque lecture par Lean a pris de 7 à 15 minutes, au lieu de quinze secondes : la mémoire de la machine était occupée par d'autres programmes.

**Ce que Lean a accepté.** Tout tient dans un fichier d'appoint de 254 lignes, lu sans rien reconstruire.

| Énoncé | Ce qu'il dit | Résultat |
|---|---|---|
| Le témoin | le lemme des auteurs, recopié tel quel dans le fichier d'appoint | accepté à la première lecture |
| P1 | la même conclusion, dès que la borne couvre le besoin du cas où l'on est | démontré à la troisième lecture, une constante doublée |
| P2 | le lemme des auteurs, déduit de P1 | démontré à la première lecture |
| Deux lemmes d'appoint | au troisième cas, la valuation est la partie entière de 2b/ℓ | démontrés |
| P3 | la somme du troisième cas vaut au plus 100·b·ln h | non démontré, faute de temps ; *depuis :* démontré |

Les cinq énoncés démontrés ne dépendent que des trois axiomes ordinaires. Le programme reconstitue le fichier à partir du rapport et retrouve son empreinte. Il compare aussi le témoin à la source du lemme, recopiée le 20 décembre dans un autre rapport : 64 lignes identiques, au nom près. Lean a donc relu la preuve d'origine avant sa version récrite.

**Les quatre cas.** Le lemme borne une longueur, en une place au-dessus d'un nombre premier ℓ. On note v la valuation en ℓ d'un grand produit, surtout (2b)!, et K la partie entière de 2v/Q. L'ancienne hypothèse demandait la même chose à tous les nombres premiers : une borne d'au moins 10⁵·(rang·K·m + μ·v). Le nombre μ compte les sauts bas permis ; pour la ligne, il vaut rang·m/k, et c'est par lui que la longueur m de la chaîne entre dans la perte locale. La nouvelle hypothèse suit la preuve.

| Cas | Quand | Ce que la borne doit couvrir |
|---|---|---|
| Premier | ℓ ≤ Q | 2·10⁴·rang·K·(log_ℓ(h³) + 1) |
| Deuxième | ℓ > Q, et v ≥ h³ | 4·10⁴·rang·K·(log_ℓ(2b) + 1) |
| Troisième | ℓ > Q, et v entre h/5 et h³ | 11·(μ·(2v + 3) + rang·(W + 1)) |
| Quatrième | ℓ > Q, et v plus petit que h/5 | rien |

De la preuve d'origine, 37 lignes sont gardées telles quelles ; 8 sont remplacées par 23. Le terme μ·v n'est revenu dans aucun des deux premiers cas : c'était le résultat à surveiller.

**La correction.** Notre marche à suivre écrivait 2·10⁴ au deuxième cas, avec log_ℓ(2b). Lean l'a refusé. Dans ce cas, la preuve applique un lemme à la fenêtre b + δ, et son exposant porte log_ℓ(2(b + δ)). Les deux logarithmes diffèrent de 1 dès qu'une puissance de ℓ tombe entre 2b et 2(b + δ) ; le programme en construit 24 exemples. Dans la preuve d'origine, cela ne se voyait pas : les deux sont majorés par m. Claude Code a doublé la constante, comme la marche à suivre le permettait. C'est la deuxième fois que Lean corrige une de nos lectures.

**La somme, par le calcul.** Le troisième cas est celui des nombres premiers compris, à peu près, entre 2b/h³ et 10b/h. Lean a démontré deux pas : pour eux, v est exactement la partie entière de 2b/ℓ. Le reste est un calcul. *Depuis :* la borne de la somme est démontrée aussi (« La somme du troisième cas, démontrée dans Lean »).

- **Pour le plus petit cas permis**, h = 20 et b = 627 264 000 000 : un programme parcourt les 12 333 834 364 nombres premiers jusqu'à 313 632 000 000, en calculant chaque valuation sans simplification. 12 324 865 271 sont du troisième cas. Pour tous, v est bien la partie entière de 2b/ℓ. La somme des (2v + 3)·ln ℓ vaut 10,49·b·ln h ; l'énoncé P3 en permettait 100.
- **À cette taille**, le troisième cas porte 27,8 % de la somme des v·ln ℓ. La perte permise vaut déjà 156 000 fois le besoin, à cause des constantes : 10⁶ d'un côté, 11 de l'autre.
- **Aux tailles de la preuve**, la part du troisième cas tombe à ln(5h²)/ln(2b), et les deux premiers cas pèsent une part de l'ordre de 1/(m·t) du troisième. La perte permise vaut alors environ 6 000·ln b/ln x fois le besoin. C'est une estimation, que Lean n'a pas vue. *Depuis :* Lean a accepté une borne de chaque côté ; leur quotient, plus petit, reste un calcul (« Fermer la comparaison : la perte permise et le besoin entier, bornés dans Lean »).

**Ce que cela changerait.** Si la perte était définie à la hauteur du besoin, la comparaison des budgets de ligne demanderait m² ≤ x·(ln b)³/(28 000·ln x), au lieu de m² ≤ x·(ln b)²/(1,9·10⁸). La chaîne y gagnerait une demi-puissance de ln b : jusqu'à ½ + 1,4·ε environ, dans l'arithmétique d'exposants de Lean, au lieu de ½ + 0,9·ε. Cette comparaison quitterait donc le bord de la fenêtre.

**Le bilan des six comparaisons.**

| Comparaison | Statut | Ce qui l'appuie |
|---|---|---|
| Formes de comparaison | vraie contrainte | compte accepté par Lean |
| Multiplicateurs de ligne | vraie contrainte | compte accepté par Lean |
| Pertes permises au niveau N | vraie contrainte | énoncés lus ; une marge de 4 |
| Budgets de ligne | définition plus large que nécessaire | lemme récrit, accepté par Lean ; somme calculée, non démontrée ; *depuis :* somme du troisième cas bornée dans Lean, puis perte permise minorée et besoin entier majoré, puis leur quotient pour la ligne, puis pour tout le lemme |
| Rapports de valeurs de Hecke | arrondi | comparaison affichée par Lean |
| Taille des colonnes | arrondi | comparaison affichée par Lean |

Le bord haut de la fenêtre reste à ½ + 0,9·ε : les formes de comparaison et les multiplicateurs de ligne le tiennent. Il n'est plus tenu que par deux comparaisons, au lieu de trois.

**Ce que ça ne montre pas.**

- **Un lemme récrit, pas une preuve récrite.** Cinq énoncés ou définitions de la preuve citent la perte locale. Nous ne les avons pas repris avec une perte plus petite : ce serait une autre preuve, que Lean n'a pas lue.
- **La somme n'est pas démontrée.** P3 reste un énoncé. Le calcul est fait pour un seul couple, le plus petit ; aux tailles de la preuve, c'est une estimation. *Depuis :* P3 est démontré (« La somme du troisième cas, démontrée dans Lean »).
- **La chaîne ne pouvait pas être plus longue pour autant.** Deux comparaisons la tiennent au même endroit, et le bord des ondes est plus haut (« Pourquoi ½ : un bras de levier, un étau, et le bord des ondes »).
- **Le relevé des buts de Lean est incomplet.** Le rapport le dit : deux sondes ont échoué. Le fichier final n'est pas concerné.
- **Ce fichier d'appoint n'est pas relu par le contrôle automatique du dépôt.** Il s'appuie sur la preuve de novembre, qui n'est pas ici.
- **Une lecture d'amateur.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Démontrer P3 dans Lean, un jour où la machine est libre : il reste la borne de Tchebychev, découpée en blocs. Ou faire relire nos fichiers Lean par un second noyau. *Depuis :* P3 est démontré (« La somme du troisième cas, démontrée dans Lean »).

Programmes : [`calculs/perte_locale.py`](calculs/perte_locale.py) (le contrôle du rapport, le témoin comparé à la source, les quatre cas, la somme ; sortie dans [`calculs/perte_locale.txt`](calculs/perte_locale.txt)) ; [`calculs/somme_troisieme_cas.c`](calculs/somme_troisieme_cas.c) (la somme sur les nombres premiers, neuf minutes sur deux cœurs ; sortie dans [`calculs/somme_troisieme_cas.txt`](calculs/somme_troisieme_cas.txt)). Rapport : [`verification/la_perte_locale.md`](verification/la_perte_locale.md). Licence des extraits : [`verification/LICENCE_DES_EXTRAITS.md`](verification/LICENCE_DES_EXTRAITS.md).

## La somme du troisième cas, démontrée dans Lean

**La question.** Le 25 décembre, il restait un énoncé sans preuve, P3 : le besoin du troisième cas de la perte locale, additionné sur les nombres premiers, vaut au plus 100·b·ln h. Nous l'avions calculé pour un seul couple, le plus petit. Lean l'accepte-t-il ?

**La réponse courte.**

- **Oui.** P3 est démontré dans Lean, tel qu'il était écrit, sans hypothèse de plus.
- **Dix énoncés d'arithmétique le portent.** Le dossier les a écrits sans Lean et essayés par le calcul ; Lean les a acceptés sans qu'aucun soit retouché. Ils sont publiés dans un fichier qui n'importe que Mathlib, et le contrôle automatique du dépôt le relit désormais.
- **La borne démontrée est large, et elle suffit.** Pour le plus petit couple, elle vaut près de dix fois la somme calculée. Aux tailles de la preuve, elle dit encore que la perte permise vaut au moins 500·ln b/ln x fois le besoin du troisième cas.
- **Ce n'est pas la comparaison entière.** Deux morceaux ne sont pas dans Lean, et la preuve de novembre n'est pas récrite avec une perte plus petite.
- **Le bilan des six comparaisons et la fenêtre ne changent pas.**
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 26 décembre 2026, Claude Code a suivi la marche à suivre [`la_somme_du_troisieme_cas_pour_claude_code.md`](verification/la_somme_du_troisieme_cas_pour_claude_code.md), dans le dossier vérifié, en lecture seule, réseau coupé. Son rapport est publié sans changement : [`la_somme_du_troisieme_cas.md`](verification/la_somme_du_troisieme_cas.md). La machine était d'abord occupée : la lecture d'un fichier vide a pris 701 secondes. Claude Code s'est arrêté et l'a dit, comme la marche à suivre le demandait ; il a continué sur consigne. Les lectures suivantes ont pris de 8 à 24 secondes. Les dix preuves ont été écrites d'un seul tenant, en un quart d'heure.

**Les dix énoncés.** Les sommes portent sur des nombres premiers ; ⌊·⌋ est la partie entière.

| | Ce qu'il dit | Résultat |
|---|---|---|
| K1 | la somme des ln p, pour p au plus égal à n, vaut au plus n·ln 4 | démontré : Mathlib a déjà cette borne de Tchebychev |
| K2 | sur un bloc ]a, 2a], la somme des ln p/p vaut au plus 2·ln 4 | démontré |
| K3 | sur k blocs à la suite, de a à 2^k·a, elle vaut au plus 2·ln 4·k | démontré ; une ligne de la preuve récrite |
| K4 | de même pour un ensemble fini de nombres premiers entre A et C, si C ≤ 2^k·A | démontré |
| K5 | la somme des ln ℓ, pour des nombres premiers au plus égaux à C, vaut au plus C·ln 4 | démontré |
| K6 | un terme : (2·⌊2b/ℓ⌋ + 3)·ln ℓ vaut au plus 4b·ln ℓ/ℓ + 3·ln ℓ | démontré |
| M | la somme de ces termes, entre A et C, vaut au plus 8·ln 4·k·b + 3·ln 4·C | démontré, par K4, K5 et K6 |
| N1 | les deux bornes du troisième cas : ⌊2b/⌊h/5⌋⌋ ≤ 2^(2n+5)·⌊2b/h³⌋, si h < 2^(n+1) | démontré |
| N2 | la borne du haut vaut au plus b/2 | démontré, avec deux axiomes seulement |
| R1 | le compte final : 8·ln 4·(2n + 5)·b + 3·ln 4·C ≤ 100·b·ln h | démontré |

- **Aucun énoncé n'a été retouché**, et aucune constante. Le programme le contrôle : les dix définitions du fichier sont celles de la marche à suivre, au caractère près.
- **Une seule ligne de preuve a changé**, dans K3. Un pas que Lean acceptait avec Mathlib seul ne passait plus dans le second fichier, où la preuve de novembre est chargée. Claude Code l'a rendu explicite, sans en chercher la cause.
- **Les essais par le calcul** avaient précédé : tous les n jusqu'à 2 000 000 pour K1, 39 920 couples pour N1 et N2, des tirages au hasard pour les autres. Cette fois, Lean n'a rien eu à corriger.

**P3.** Un second fichier assemble le tout. Il reprend les deux lemmes d'appoint du 24 décembre : au troisième cas, la valuation v est la partie entière de 2b/ℓ. Les nombres premiers de ce cas sont donc entre A = ⌊2b/h³⌋ et C = ⌊2b/⌊h/5⌋⌋. Par N1, C ≤ 2^k·A avec k = 2n + 5, où 2^n est la plus grande puissance de 2 au plus égale à h. M borne alors la somme, et R1 fait le compte. Lean répond par les trois axiomes ordinaires.

**La borne et la somme.** Pour le plus petit couple permis, h = 20 et b = 627 264 000 000, en unités de b·ln h :

| | Valeur |
|---|---|
| La somme, calculée sur 12 324 865 271 nombres premiers | 10,49 |
| La borne de M, avec k = 13 blocs | 48,8 |
| La borne de P3, que Lean a acceptée | 100 |

La borne démontrée vaut donc près de dix fois la somme. C'est le prix d'une preuve courte : les blocs comptent large. Aux tailles de la preuve, cela ne change pas l'ordre de grandeur. Le troisième cas demande au plus 1 100·(m/k)·b·ln h par unité de rang, et la perte permise vaut au moins 10⁶·(m/k)·22·b·ln b. Leur rapport est d'au moins 500·ln b/ln x avec la borne démontrée, et d'environ 6 000·ln b/ln x avec l'estimation du 25 décembre. Dans les deux cas, il grandit comme ln b/ln x : c'est ce qui compte pour l'exposant.

**Le contrôle automatique.** Le fichier des dix énoncés rejoint les fichiers Lean du dossier : [`lean/SommePremiers.lean`](lean/SommePremiers.lean). Le contrôle du dépôt relit maintenant cinq fichiers, et attend 53 réponses sur les axiomes au lieu de 43. Son script a changé pour cela : il admet une réponse qui ne nomme que deux des trois axiomes. Nous l'avons essayé avec un faux Lean, pas avec le vrai. Son premier vrai essai suivra la publication de cette version : la coche de la page Actions dira si une seconde machine accepte les dix preuves.

**Ce que ça ne montre pas.**

- **Pas la comparaison entière.** Lean borne le besoin du troisième cas. La minoration de la perte permise, par la formule de Stirling, n'est pas dans Lean ; la somme des deux premiers cas non plus. Ce sont des calculs classiques, que nous n'avons pas écrits. *Depuis :* ils sont écrits, et Lean les a acceptés (« Fermer la comparaison : la perte permise et le besoin entier, bornés dans Lean »).
- **Pas une preuve récrite.** Cinq énoncés ou définitions de la preuve de novembre citent la perte locale. Personne ne les a repris avec une perte plus petite.
- **La chaîne ne pouvait pas être plus longue pour autant.** Deux comparaisons tiennent le bord de la fenêtre à ½ + 0,9·ε.
- **Le second fichier n'est pas relu ici.** Il importe la preuve de novembre. Sa partie neuve est dans le rapport ; son empreinte est celle que le rapport donne.
- **Une lecture d'amateur.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Faire relire nos fichiers Lean par un second noyau, indépendant du premier. Ou écrire dans Lean la minoration qui manque, pour fermer la comparaison. *Depuis :* un essai de second noyau est en place (« Un second noyau pour les preuves du dossier : l'essai est en place »), et la minoration est dans Lean (« Fermer la comparaison : la perte permise et le besoin entier, bornés dans Lean »).

Programmes : [`calculs/troisieme_cas_demontre.py`](calculs/troisieme_cas_demontre.py) (le contrôle du rapport et du fichier, les énoncés comparés à la marche à suivre, les essais refaits, la borne et la somme ; sortie dans [`calculs/troisieme_cas_demontre.txt`](calculs/troisieme_cas_demontre.txt)). Fichier Lean : [`lean/SommePremiers.lean`](lean/SommePremiers.lean), avec sa notice [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md). Rapport : [`verification/la_somme_du_troisieme_cas.md`](verification/la_somme_du_troisieme_cas.md).

## Un second noyau pour les preuves du dossier : l'essai est en place

**La question.** Lean a accepté les preuves du dossier sur notre machine, puis sur une machine de GitHub. Mais c'est deux fois le même programme : une erreur de Lean lui-même passerait deux fois. Peut-on les faire relire par un autre ?

**La réponse courte.**

- **Un essai est en place. Ce n'est pas encore un résultat.** Un second contrôle automatique lance, sur une machine de GitHub, la commande de Lean prévue pour cela.
- **D'après la documentation**, avec notre version de Lean, cette commande rejoue les preuves dans cinq vérificateurs livrés avec Lean. Deux sont des noyaux écrits indépendamment du sien, l'un en Lean, l'autre en Rust.
- **Nous ne l'avons pas essayé** : il n'y a pas de Lean ici. La page Actions du dépôt dira s'il démarre, combien de temps il prend, et ce qu'il répond.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 26 décembre 2026. Un fichier de plus, [`noyaux.yml`](../.github/workflows/noyaux.yml), à côté du premier contrôle, qui n'est pas touché. Il installe Lean et Mathlib comme lui, puis lance deux commandes.

| Commande | Ce qu'elle fait, d'après la documentation de Lean |
|---|---|
| `lake check` | construit le projet dans un bac à sable, l'exporte, et rejoue le résultat dans le noyau de Lean ; refuse tout axiome qui n'est pas l'un des trois ordinaires |
| `lake check --paranoid` | de même, avec en plus chaque vérificateur livré avec Lean ; pour la version du dossier : `leanchecker-paranoid`, `con-leche`, `con-ron`, `lean4lean` et `nanoda` |

Nous tenons cela de deux lectures : le manuel de référence de Lean, et la documentation de l'action officielle de Lean pour GitHub. La notice donne les numéros de version.

- **Deux fichiers seulement.** Le contrôle fait relire `Stepanov4.lean`, qui contient les trois autres fichiers du même nom, et `SommePremiers.lean`. Relire les cinq ensemble définirait quatre fois les mêmes noms. *Depuis :* il en relit trois, avec `Minoration.lean`.
- **Un réglage de la machine de GitHub.** La commande enferme ce qu'elle relit dans un bac à sable. Les machines de GitHub ne l'ont pas, et l'empêchent de démarrer : le contrôle l'installe, et lève cette restriction, comme la documentation l'indique. Cette machine est jetable.
- **Les mêmes précautions que le premier contrôle.** Il n'a que le droit de lire le dépôt. Il n'emploie aucun secret. Les outils qu'il prend sont fixés à des versions précises.

**Ce que nous ne savons pas.** Trois choses, que son journal dira : s'il démarre ; combien de temps il prend ; et jusqu'où il remonte dans Mathlib, que le dossier télécharge déjà compilé. *Depuis :* il démarre, et sa première commande réussit ; la seconde n'avait pas fini au bout de trois heures (« Ce que répondent les deux contrôles automatiques »).

**Ce que ça ne montrera pas, même s'il réussit.**

- **Les énoncés ne sont pas relus.** Un noyau dit qu'une preuve établit un énoncé, pas que l'énoncé dit ce qu'on croit.
- **Rien sur la preuve de novembre.** Ce sont nos fichiers : des preuves sur des courbes, et sur des sommes de nombres premiers.
- **Un échec ne dirait rien des preuves.** Il peut venir du réglage.
- **Rien sur ζ.**

La notice des fichiers Lean en dit plus, et porte l'image du dernier résultat : [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md).

## Fermer la comparaison : la perte permise et le besoin entier, bornés dans Lean

**La question.** Depuis le 25 décembre, le dossier dit que la perte locale de la preuve de novembre est définie plus large que nécessaire. Le matin du 26, Lean bornait le besoin d'un seul cas sur quatre, et la perte permise n'était minorée que par un calcul. Les deux côtés peuvent-ils être dans Lean ?

**La réponse courte.**

- **Oui.** Lean a accepté quatorze énoncés, sans qu'aucun soit retouché. Ils donnent une minoration de la perte permise, et une majoration du besoin des quatre cas ensemble.
- **Six sont de l'arithmétique pure.** Ils sont publiés dans un fichier qui n'importe que Mathlib. Les deux contrôles automatiques du dépôt le relisent désormais.
- **Le quotient reste un calcul.** Aux tailles de la preuve, la perte permise vaut au moins 45·ln b/ln x fois le besoin, avec les seules bornes de Lean. Lean n'a pas vu ce quotient : il dépend de tailles que le dossier a lues dans la preuve.
- **Le classement ne change pas.** Les budgets de ligne restent « une définition plus large que nécessaire », mieux appuyée qu'avant. La fenêtre laissée à la chaîne ne change pas.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 26 décembre 2026, au soir, Claude Code a suivi la marche à suivre [`fermer_la_comparaison_pour_claude_code.md`](verification/fermer_la_comparaison_pour_claude_code.md), dans le dossier vérifié, en lecture seule, réseau coupé. Son rapport est publié sans changement : [`fermer_la_comparaison.md`](verification/fermer_la_comparaison.md). La machine était libre : 108 secondes pour lire un fichier qui ne contient que l'import de Mathlib, puis de 5 à 37 secondes par lecture. La séance a tenu en dix minutes.

**Six énoncés d'arithmétique.** Ici N et n sont des entiers, p et ℓ des nombres premiers, et ⌊·⌋ est la partie entière.

| | Ce qu'il dit | Résultat |
|---|---|---|
| S1 | n·ln n − n ≤ ln n! | démontré, à la seconde lecture |
| S2 | ln n! ≤ n·ln n | démontré |
| S3 | la somme des valuations de N, chacune multipliée par ln p, vaut ln N | démontré : Mathlib a presque cet énoncé |
| S4 | sur des nombres premiers, la somme des valuations de N vaut au plus ln N/ln 2 | démontré, par S3 |
| S5 | (logarithme entier de H en base ℓ, plus 1)·ln ℓ ≤ ln H + ln ℓ | démontré |
| S6 | ⌊2b/⌊h/5⌋⌋ vaut au plus 12,5·b/h, dès que h ≥ 20 | démontré |

**Huit énoncés sur la valuation.** On note λ(ℓ) la valuation en ℓ du grand produit : (2b)!, fois une puissance du produit des entiers d'une fenêtre autour de b. C'est la part de la perte locale qui compte pour les nombres premiers qui ne divisent pas g. Les énoncés valent pour h ≥ 20, b ≥ 9 801·h⁶ et Q ≥ 1.

| | Ce qu'il dit | Résultat |
|---|---|---|
| L0 | λ(ℓ) est bien la valuation en ℓ du grand produit | démontré |
| T1 | la somme des λ(ℓ)·ln ℓ est le logarithme du grand produit | démontré, par S3 |
| T2 | ce logarithme vaut au moins 2b·ln(2b) − 2b | démontré, par S1 |
| T3 | et au plus 3b·ln(2b) | démontré, à la seconde lecture |
| B1 | un nombre premier dont la valuation n'est pas nulle vaut au plus 2b | démontré, à la seconde lecture |
| B2 | un terme des deux premiers cas vaut au plus 160 000·(rang/Q)·ln(2b)·λ(ℓ) | démontré, sans marge |
| B3 | un terme quelconque : la borne de B2, plus le besoin du troisième cas | démontré |
| T4 | le besoin entier, additionné sur des nombres premiers, vaut au plus 1 100·μ·b·ln h + 200·rang·(W + 1)·b/h + 700 000·(rang/Q)·b·ln(2b)² | démontré, sans hypothèse |

- **Aucun énoncé n'a été retouché**, et aucune constante. Le programme le contrôle : les seize définitions sont celles de la marche à suivre, au caractère près.
- **Trois preuves ont été corrigées, pour la forme** : un argument que ce Mathlib veut explicite (S1), une réécriture qui portait sur le mauvais produit (T3), un nom ambigu (B1). Trois autres attendaient celles-là.
- **Le besoin est celui du 24 décembre, mot pour mot.** T4 additionne l'hypothèse de l'énoncé récrit cas par cas, telle que Lean l'avait acceptée. Claude Code l'a comparée par programme ; le dossier l'a refait de son côté.
- **T4 emploie la somme du troisième cas comme un théorème.** C'est l'énoncé démontré le matin.
- **Lean n'a corrigé aucun énoncé**, pour la seconde fois de suite. Les essais par le calcul avaient précédé : sur des tirages pour neuf énoncés, sur une somme entière pour les autres.

**Les deux fichiers d'appoint, reconstitués.** Le second fichier importe la preuve de novembre : il n'est pas publié à part, et le contrôle automatique ne peut pas le relire. Mais les rapports en donnent tous les morceaux, sauf une ligne de commentaire, que nous avons retrouvée par essais. Le programme recolle le fichier du matin, 324 lignes, et celui du soir, 812 lignes : leurs empreintes sont celles des rapports. Nous avons donc, au caractère près, les fichiers que Lean a lus. Nous ne pouvons pas les lui faire relire ici.

**Les bornes et la somme entière, sur un cas.** Pour h = 20, b = 627 264 000 000 et Q = 30, un programme parcourt les 46 780 581 080 nombres premiers jusqu'à 2b, et calcule chaque valuation sans simplification. Il a tourné une quarantaine de minutes, avant la séance.

| Borne démontrée | Ce que la somme calculée en vaut |
|---|---|
| T2, la perte permise par en bas | 0,9969 |
| T3, la perte permise par en haut | 0,645 |
| T4, les deux premiers cas | 0,019 |
| T4, le troisième cas, part en μ | 0,105 |
| T4, le troisième cas, part en rang | 0,55 |

La minoration est presque atteinte : c'est la formule de Stirling. Les majorations comptent large, surtout celle des deux premiers cas. Ce triplet essaie les énoncés ; ce n'est pas une taille de la preuve, où h est bien plus grand.

**Aux tailles de la preuve.** Le lemme est employé avec Q = k·t et, pour la ligne, μ au plus égal à rang·m/k. Ses propres conditions donnent celles de T4.

- **Le besoin.** Par unité de rang, T4 le borne par 1 100·(m/k)·b·ln h·(1 + δ). Le δ rassemble les deux premiers cas et la part en rang : il est plus petit que 160·m/t. D'après les tailles lues dans Lean, c'est moins que x⁻⁴ sur toute la grille. Seul compte le terme des sauts bas, celui où figure m.
- **La perte permise.** Elle vaut 10⁶·(m/k)·(b·v(g) + λ) par nombre premier. Sa seconde part, additionnée avec le poids ln ℓ, vaut au moins 10⁶·(m/k)·(2b·ln(2b) − 2b), par T1 et T2.
- **Le quotient.** 2·10⁶·(ln(2b) − 1)/(1 100·ln h), soit environ 45·ln b/ln x, puisque ln h vaut au plus 40·ln x + 25. Sur les 192 points de la grille : de 4,5·10¹³ à 2,3·10²⁰. *Depuis :* le bas de cette fourchette est le vrai minimum ; le haut n'est que celui de la grille (« Ce que répondent les deux contrôles automatiques »).
- **Avec l'autre part.** La première part de la perte, b·ln g, vaut au moins 20·b·ln b d'après la définition de g. Nous n'avons pas d'énoncé dans Lean pour elle. En la comptant : environ 500·ln b/ln x.
- **L'estimation du 25 décembre** disait 6 250. La borne démontrée compte plus large, d'un facteur 12,5. Ce qui compte pour l'exposant est intact : le besoin est en b·ln h, la perte permise en b·ln b.

**Ce que ça change.** Dans le bilan des six comparaisons, les budgets de ligne gardent leur classe : une définition plus large que nécessaire. Ce qui l'appuie a changé. Le 25 décembre, c'était un lemme accepté par Lean et une somme calculée. Ce sont maintenant un lemme, une minoration et une majoration acceptés par Lean, et un quotient calculé sur des tailles. Le bord haut de la fenêtre reste à ½ + 0,9·ε.

**Les contrôles automatiques.** Le fichier des six énoncés rejoint les fichiers Lean du dossier : [`lean/Minoration.lean`](lean/Minoration.lean). Le premier contrôle relit maintenant six fichiers, et attend 59 réponses sur les axiomes. Le second, celui des autres noyaux, en relit trois. Nous ne connaissons pas encore leurs résultats pour la version précédente : la page Actions du dépôt les donne. *Depuis :* le premier a réussi ; le second n'a pas fini (« Ce que répondent les deux contrôles automatiques »).

**Ce que ça ne montre pas.**

- **Lean n'a pas vu le quotient.** Il a accepté deux bornes. Leur comparaison emploie des tailles lues dans la preuve par le dossier : Q = k·t, la taille de t, celle de h. *Depuis :* Lean l'a vu, pour la ligne (« La perte entière : Lean voit le quotient »).
- **Le compte est fait pour la ligne.** Pour les autres réseaux, la perte et le nombre de sauts permis sont tous deux divisés par t. Nous n'avons pas refait ce compte-là. *Depuis :* il est refait, dans Lean (« Les autres réseaux : le même quotient pour tout le lemme »).
- **Pas tous les nombres premiers de la perte.** Le besoin est celui d'un lemme, le défaut cristallin. D'après notre lecture, les nombres premiers qui divisent g relèvent d'un autre cas, que nous n'avons pas repris. *Depuis :* il est repris, et Lean l'accepte (« La perte entière : Lean voit le quotient »).
- **Pas une preuve récrite.** Cinq énoncés ou définitions de la preuve de novembre citent la perte locale. Personne ne les a repris avec une perte plus petite.
- **La chaîne ne pouvait pas être plus longue pour autant.** Deux autres comparaisons tiennent le bord de la fenêtre au même endroit.
- **Les fichiers d'appoint ne sont pas relus ici.** Nous retrouvons leurs empreintes ; seul le fichier d'arithmétique est relu par les contrôles du dépôt.
- **Une lecture d'amateur.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Lire ce que répondent les deux contrôles automatiques, et d'abord le second, jamais essayé. Ou reprendre l'autre cas de la perte locale, celui des nombres premiers qui divisent g.

Programmes : [`calculs/comparaison_fermee.py`](calculs/comparaison_fermee.py) (le contrôle du rapport et du fichier, les énoncés comparés à la marche à suivre, les deux fichiers d'appoint reconstitués, les bornes et la somme, le quotient ; sortie dans [`calculs/comparaison_fermee.txt`](calculs/comparaison_fermee.txt)) ; [`calculs/besoin_total.c`](calculs/besoin_total.c) (le besoin des quatre cas sur tous les nombres premiers jusqu'à 2b ; sortie dans [`calculs/besoin_total.txt`](calculs/besoin_total.txt)) ; [`calculs/essai_minoration.py`](calculs/essai_minoration.py) (les essais faits avant la séance ; sortie dans [`calculs/essai_minoration.txt`](calculs/essai_minoration.txt)). Fichier Lean : [`lean/Minoration.lean`](lean/Minoration.lean), avec sa notice [`lean/LISEZ_MOI.md`](lean/LISEZ_MOI.md). Rapport : [`verification/fermer_la_comparaison.md`](verification/fermer_la_comparaison.md).

## Ce que répondent les deux contrôles automatiques

**La question.** Le dépôt a deux contrôles automatiques, qui tournent sur des machines de GitHub. Le premier fait relire nos fichiers Lean par Lean. Le second, à l'essai depuis le 26 décembre, veut les faire relire par d'autres noyaux. Qu'ont-ils répondu ?

**La réponse courte.**

- **Le premier a réussi trois fois de suite**, pour les trois versions du 26 décembre. Six fichiers sont relus, et Lean donne les 59 réponses attendues sur les axiomes.
- **Le second démarre, et sa première moitié passe.** Le bac à sable fonctionne sur une machine de GitHub, et sa première commande, `lake check`, a accepté les trois fichiers qu'on lui donne.
- **Sa seconde moitié n'a pas fini.** La commande `lake check --paranoid`, celle des autres noyaux, tournait encore au bout de trois heures. C'était la limite fixée : le lancement a été arrêté.
- **Aucun autre noyau n'a donc rendu de verdict.** Ce n'est pas un refus : rien n'a été rejeté. Nous ne savons pas lequel des vérificateurs prend ce temps. *Depuis :* un autre noyau a répondu, et il accepte (« Un second noyau a répondu : lean4lean accepte »).
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été lu.** La page Actions du dépôt, le 27 décembre 2026, sans connexion. Elle donne le résultat et la durée de chaque lancement, et l'état de chaque étape. Les journaux détaillés demandent une connexion à GitHub : nous ne les avons pas lus.

| Contrôle | Version | Résultat | Durée |
|---|---|---|---|
| Relecture des fichiers Lean, n° 3 | v51, cinq fichiers | réussi | 3 min 50 s |
| Relecture des fichiers Lean, n° 4 | v52, cinq fichiers | réussi | 2 min 52 s |
| Relecture des fichiers Lean, n° 5 | v53, six fichiers | réussi | 3 min 54 s |
| Second noyau, n° 1 | v52, deux fichiers | annulé par le lancement suivant | 1 h 6 min |
| Second noyau, n° 2 | v53, trois fichiers | arrêté à la limite de temps | 3 h 0 min |

**Le premier contrôle.** Son script avait changé deux fois le 26 décembre, pour un cinquième puis un sixième fichier, et pour admettre une réponse qui ne nomme que deux des trois axiomes. Nous ne l'avions essayé qu'avec un faux Lean. Les lancements n° 3 et n° 5 sont ses premiers essais avec le vrai : il marche.

**Le second contrôle, étape par étape.** Dans le lancement n° 2, huit étapes ont réussi : l'installation de Lean, le téléchargement de Mathlib, le bac à sable, puis `lake check`. La neuvième, `lake check --paranoid`, a été arrêtée par la limite de temps.

- **La première commande, `lake check`.** D'après la documentation de Lean, elle construit le projet dans un bac à sable, l'exporte, rejoue le résultat dans le noyau, et refuse tout axiome hors des trois ordinaires. C'est encore le noyau de Lean, par un autre chemin. Nous n'avons pas lu sa sortie.
- **La seconde, avec `--paranoid`.** Elle devait apporter les vérificateurs écrits indépendamment de ce noyau. Aucun n'a fini. Nous ne savons pas si le temps passe à rejouer Mathlib entier, ni lequel est lent.

**Ce qui change.** Le fichier du second contrôle est réglé d'après ces deux lancements.

- **À chaque changement du dossier**, il ne lance plus que `lake check`.
- **La commande longue ne part qu'à la main**, depuis l'onglet Actions du dépôt, avec cinq heures vingt devant elle. La limite de GitHub est de six heures.
- **Chaque étape écrit un résumé** sur la page du lancement, lisible sans connexion : l'aide de la commande, les vérificateurs présents, les dernières lignes de chaque sortie. Si la commande longue s'arrête encore, on saura où elle en était. *Depuis :* c'était une erreur ; ces résumés demandent eux aussi une connexion (« La perte entière : Lean voit le quotient »).
- **Un lancement n'annule plus le précédent.**

Ces réglages n'ont pas été essayés non plus : il n'y a pas de Lean ici.

**Deux précisions, apprises en chemin.**

- **La source de la preuve de novembre se lit d'ici.** Son dépôt est public. Nous en avons pris une copie au commit vérifié, en lecture seule. Elle porte bien le texte que notre machine avait recopié : les 375 lignes de trois fichiers données le 19 décembre s'y retrouvent toutes, et les 57 lignes du lemme recopié le 24 aussi. Les prochaines marches à suivre s'écriront en la lisant.
- **Les fourchettes « sur la grille » n'ont pas de vrai maximum.** La grille prend log b et log log b comme deux grandeurs indépendantes, ce que fait aussi la preuve par défaut de Lean. Dans la preuve, l'une est le logarithme de l'autre, et log b est bien plus grand que sur la grille. Le bas de chaque fourchette reste le vrai minimum, atteint quand log b vaut 10¹²·log x. Le haut n'est que celui de la grille.

**Ce que ça ne montre pas.**

- **Pas de second regard encore.** Tout ce qui a réussi emploie le noyau de Lean. *Depuis :* il y en a un (« Un second noyau a répondu : lean4lean accepte »).
- **Les énoncés ne sont pas relus.** Aucun mathématicien ne les a relus.
- **Rien sur ζ.** Ces fichiers parlent de courbes, de sommes de nombres premiers et de factorielles.

**La suite possible.** Lancer le second contrôle à la main, et lire son résumé. Et faire voir à Lean le quotient de la perte permise par le besoin : une marche à suivre est prête pour cela. *Depuis :* c'est fait (« La perte entière : Lean voit le quotient »).

## La perte entière : Lean voit le quotient

**La question.** Le 26 décembre, Lean bornait la perte locale permise par en bas, et le besoin par en haut. Leur quotient restait un calcul du dossier, sur des tailles lues dans la preuve. Et la perte avait une autre part, celle des deux nombres premiers de g, que nous n'avions pas reprise. Lean peut-il voir la comparaison entière ?

**La réponse courte.**

- **Oui, pour la ligne.** Lean accepte ceci : la perte permise, additionnée sur les nombres premiers, vaut au moins 400·log b/log x fois le besoin additionné, cas cristallin et cas modéré ensemble.
- **Ce quotient dépasse 4·10¹⁴**, puisque log b vaut au moins 10¹²·log x dans la preuve.
- **Cinq énoncés, aucun retouché.** Ils parlent directement des données de la preuve de novembre.
- **Le cas des nombres premiers de g est repris aussi.** Le lemme des auteurs y passe avec un besoin qui ne contient ni b ni m.
- **Le classement ne change pas.** Les budgets de ligne restent « une définition plus large que nécessaire ». La preuve n'est pas récrite, et la fenêtre laissée à la chaîne ne change pas.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 27 décembre 2026, Claude Code a suivi la marche à suivre [`la_perte_entiere_pour_claude_code.md`](verification/la_perte_entiere_pour_claude_code.md), dans le dossier vérifié, en lecture seule, réseau coupé. Son rapport est publié sans changement : [`la_perte_entiere.md`](verification/la_perte_entiere.md). La machine était occupée : chaque lecture a pris de 4 min 30 à 6 min 20, presque tout pour charger la preuve et Mathlib.

**Les énoncés.** Ici g est le produit des deux nombres premiers que la preuve choisit, et « grand produit » est celui du 26 décembre.

| | Ce qu'il dit | Résultat |
|---|---|---|
| E1 | sur des nombres premiers qui contiennent ceux de N, les valuations pondérées donnent log N | démontré |
| G1 | la perte locale, additionnée, vaut 10⁶·(m/k)·(b₁·log g + log du grand produit) | démontré |
| G2 | elle vaut au moins 10⁶·(m/k)·b₁·(20·log b + 2·log(2b₁) − 2) | démontré |
| G3 | le besoin de la ligne, additionné : la borne du 26 décembre, aux grandeurs de la preuve | démontré |
| G4 | (besoin cristallin + besoin modéré)·400·log b/log x ≤ perte permise, pour la ligne | démontré, à la troisième lecture |
| M1 | le cas modéré du lemme des auteurs, avec le besoin modéré à la place de la perte | démontré |

- **G1 est une égalité.** C'est la somme que la preuve emploie dans ses budgets de ligne, écrite en clair.
- **G4 a demandé trois lectures, sans toucher à l'énoncé.** D'un seul tenant, sa preuve dépassait la limite de calcul que Lean accorde à une déclaration. Claude Code ne l'a pas relevée : il a découpé la preuve en neuf lemmes.
- **G4 a une hypothèse**, sur la largeur W de la fenêtre des sauts : 99·(W + 1)·k·t ≤ h₂. C'est une partie de la condition du lemme des auteurs. La preuve l'emploie avec W = 4·t.

**Le compte de G4.** Chaque terme du besoin, multiplié par 400, est borné par une constante fois rang·(m/k)·b₁·log x.

| Terme | Constante | D'où elle vient |
|---|---|---|
| les sauts bas : troisième cas, part en μ | 1,77·10⁷ | 400·1 100·(40 + 25/log x), et log x ≥ 110 |
| le troisième cas, part en rang | 10⁵ | l'hypothèse sur W |
| les deux premiers cas | 10⁵ | une comparaison de tailles |
| le cas modéré | 10⁵ | une comparaison de tailles |
| **total** | **1,8·10⁷** | contre 2·10⁷ pour la perte permise |

Les deux comparaisons de tailles sont démontrées par le mécanisme des auteurs : leurs instances donnent un exposant à chaque grandeur, et les conditions d'échelle les ordonnent. À l'échelle de la preuve, seul le premier terme compte. La constante 400 pourrait monter jusqu'à 500 à la limite, pas au-delà.

**Le cas modéré.** Le second fichier recopie le lemme des auteurs qui traite un nombre premier à la fois, sous un autre nom : c'est le témoin. Puis il en garde la branche des nombres premiers de g, et s'arrête avant leur comparaison à la perte.

- **Ce que Lean accepte.** Le rang, fois deux fois l'exposant du lemme des types modérés, est exactement le besoin modéré fois le rang : la preuve finit par une égalité.
- **Sa taille.** Le besoin modéré vaut à peu près 300·h₂², une constante fois x⁸⁰. La perte que la preuve accorde à ces nombres premiers vaut au moins 10⁶·(m/k)·b₁. Leur quotient est de l'ordre de b/x^84,5.
- **Trois surprises de forme**, sans effet sur l'énoncé : un nom ambigu une fois toute la preuve chargée ; les réglages du projet des auteurs, qu'une lecture à part ne reçoit pas ; une inconnue que la branche retirée fixait.

**La source, lue des deux côtés.** La marche à suivre a été écrite en lisant la source de la preuve, prise au dépôt public. Claude Code a relevé l'empreinte de deux fichiers sur notre machine : ce sont celles de notre copie. Le programme compare le témoin et la preuve de M1 à cette source, ligne à ligne. Il recolle aussi le premier fichier de la séance, 1 115 lignes, et retrouve son empreinte.

**Ce que ça change.** Le 26 décembre, la comparaison s'appuyait sur deux bornes acceptées par Lean et sur un quotient calculé par le dossier, environ 45·log b/log x. Elle s'appuie maintenant sur un théorème, avec 400·log b/log x, parce que la part de g est comptée. La classe des budgets de ligne reste la même, et le bord haut de la fenêtre reste à ½ + 0,9·ε.

**Les deux contrôles, depuis la version précédente.** Lus le 27 décembre sur la page Actions du dépôt.

- **Le premier a réussi encore**, en 4 min 2 s : c'est son sixième lancement.
- **Le second a réussi pour la première fois**, en 58 min 55 s. Depuis le réglage du matin, un changement du dossier ne lance que sa première commande, celle qui rejoue les preuves dans le noyau de Lean. Elle prend donc un peu moins d'une heure. La commande des autres noyaux n'a pas été relancée.
- **Une erreur de la section précédente.** Elle disait les résumés des étapes lisibles sans connexion. Ils ne le sont pas : la page ne les montre qu'à qui est connecté à GitHub. Nous ne les avons donc pas lus.

**Ce que ça ne montre pas.**

- **Les autres réseaux.** G4 parle de la ligne. Pour les autres, la perte et le nombre de sauts permis sont tous deux divisés par t, et le compte n'est pas refait. *Depuis :* il est refait, avec le même facteur (« Les autres réseaux : le même quotient pour tout le lemme »).
- **Pas une preuve récrite.** Lean compare deux sommes. Aucun énoncé de la preuve de novembre n'est repris avec une perte plus petite.
- **La chaîne ne pouvait pas être plus longue pour autant.** Deux autres comparaisons tiennent le bord de la fenêtre au même endroit.
- **Les deux fichiers ne sont pas relus ici.** Ils importent la preuve de novembre. Nous retrouvons leurs empreintes.
- **Une lecture d'amateur.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Lancer le second contrôle à la main, pour tenter les autres noyaux : c'est un essai de plus de cinq heures. Ou refaire le compte de la perte pour les autres réseaux. *Depuis :* le second contrôle peut aussi lancer cet essai quand le message d'un commit contient « [autres noyaux] », et il laisse des annotations lisibles sans connexion ; une marche à suivre est prête pour les autres réseaux.

Programmes : [`calculs/perte_entiere.py`](calculs/perte_entiere.py) (le contrôle du rapport, les énoncés comparés à la marche à suivre, les deux fichiers, le compte de G4 ; sortie dans [`calculs/perte_entiere.txt`](calculs/perte_entiere.txt)) ; [`calculs/essai_perte_entiere.py`](calculs/essai_perte_entiere.py) (les essais faits avant la séance ; sortie dans [`calculs/essai_perte_entiere.txt`](calculs/essai_perte_entiere.txt)). Rapport : [`verification/la_perte_entiere.md`](verification/la_perte_entiere.md).

## Les autres réseaux : le même quotient pour tout le lemme

**La question.** Le matin du 27 décembre, Lean acceptait que la perte locale permise dépasse le besoin d'un facteur 400·log b/log x, pour la ligne. Le lemme des auteurs traite aussi d'autres réseaux, pour lesquels la perte et le nombre de sauts permis sont tous deux divisés par t. Le même quotient vaut-il pour eux ?

**La réponse courte.**

- **Oui.** Lean accepte la même inégalité, avec le même facteur, pour les autres réseaux.
- **Un seul énoncé couvre maintenant tout le lemme** : la ligne et les autres réseaux, le cas cristallin et le cas modéré.
- **Trois énoncés, acceptés à la première lecture**, sans qu'aucun soit retouché.
- **Le classement ne change pas.** Les budgets de ligne restent « une définition plus large que nécessaire ». La preuve n'est pas récrite, et la fenêtre laissée à la chaîne ne change pas.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été fait.** Le 27 décembre 2026, au soir, Claude Code a suivi la marche à suivre [`les_autres_reseaux_pour_claude_code.md`](verification/les_autres_reseaux_pour_claude_code.md), dans le dossier vérifié, en lecture seule, réseau coupé. Son rapport est publié sans changement : [`les_autres_reseaux.md`](verification/les_autres_reseaux.md). Les trois énoncés étaient acceptés un quart d'heure après le début de la séance.

| | Ce qu'il dit | Résultat |
|---|---|---|
| G3b | le besoin des autres réseaux, additionné : la borne du 26 décembre, avec un nombre de sauts divisé par t | démontré |
| G5 | (besoin cristallin + besoin modéré)·400·log b/log x ≤ perte permise/t, pour les autres réseaux | démontré |
| G6 | la même inégalité avec x à la place de t, pour x = 1 ou x = t | démontré |

- **G6 est l'énoncé final.** Dans le lemme des auteurs, x vaut 1 pour la ligne et t pour les autres réseaux. G6 réunit l'énoncé du matin et G5.
- **Les constantes sont celles de la ligne** : 1,77·10⁷ et trois fois 10⁵, soit 1,8·10⁷, contre 2·10⁷ pour la perte permise.
- **Une comparaison de tailles est plus serrée que le matin.** Pour les deux premiers cas, il faut 280 000 000·(log b + 3)² ≤ 100 000·m, sans le facteur t qu'avait la ligne. La marche à suivre la donnait comme le point où Lean pouvait résister. Elle est passée du premier coup, par le mécanisme des auteurs : m vaut au moins √x, et log x dépasse cent fois log log b.
- **Aucune preuve n'a dépassé la limite de calcul.** Claude Code a écrit d'emblée la preuve en lemmes, six, et en a réemployé trois de la ligne.

**Le fichier.** C'est le sixième d'une même suite, commencée le 24 décembre : chacun contient le précédent. Il fait 1 321 lignes et importe la preuve de novembre ; il n'est donc pas publié à part. Le programme le recolle à partir des rapports et retrouve son empreinte.

**Ce que la suite a établi, du 24 au 27 décembre.**

| Jour | Ce que Lean a accepté |
|---|---|
| 24 décembre | le lemme de la perte locale, récrit cas par cas : le terme en m ne sert que dans un cas sur quatre |
| 26 décembre, matin | la somme du troisième cas, bornée, par dix énoncés d'arithmétique |
| 26 décembre, soir | la perte permise minorée, et le besoin des quatre cas majoré |
| 27 décembre | le quotient pour la ligne, avec la part des nombres premiers de g ; le cas modéré avec son besoin |
| 27 décembre, soir | le même quotient pour les autres réseaux, puis pour tout le lemme |

Seize énoncés d'arithmétique pure sont publiés dans [`lean/`](lean/), et le premier contrôle automatique les relit. Les autres citent la preuve de novembre et restent dans les rapports.

**Le second contrôle, depuis la version précédente.** Lu le 27 décembre au soir sur la page Actions.

- **Son quatrième lancement a réussi**, en 46 min 13 s : la première commande seule.
- **Le cinquième est le premier lancé par un message de commit.** La première commande y a réussi, et celle des autres noyaux tournait, une heure et dix minutes après le départ. Le déclenchement marche donc. Son résultat n'est pas connu. *Depuis :* il l'est (« Un second noyau a répondu : lean4lean accepte »).
- **Une faute de réglage.** Nous avions donné 320 minutes à la commande longue, et 350 au travail entier, première commande comprise. Si elle ne finit pas, ce lancement peut être arrêté sans laisser d'annotation. La limite est ramenée à 280 minutes pour les suivants.

**Ce que ça ne montre pas.**

- **Pas une preuve récrite.** Lean compare deux sommes. Aucun énoncé de la preuve de novembre n'est repris avec une perte plus petite, et personne n'a vérifié qu'une telle récriture passerait.
- **La chaîne ne pouvait pas être plus longue pour autant.** Deux autres comparaisons tiennent le bord de la fenêtre à ½ + 0,9·ε.
- **Le fichier n'est pas relu ici.** Nous retrouvons son empreinte.
- **Une lecture d'amateur.** Aucun mathématicien ne l'a relue.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**La suite possible.** Lire ce que les autres noyaux auront répondu. Sur la perte locale, il n'y a plus de compte à refaire ; ce qui resterait est d'un autre ordre : récrire les énoncés de la preuve qui citent la perte, avec une perte plus petite.

Programme : [`calculs/autres_reseaux.py`](calculs/autres_reseaux.py) (le contrôle du rapport, les énoncés comparés à la marche à suivre, le fichier recollé, le compte ; sortie dans [`calculs/autres_reseaux.txt`](calculs/autres_reseaux.txt)). Rapport : [`verification/les_autres_reseaux.md`](verification/les_autres_reseaux.md).

## Un second noyau a répondu : lean4lean accepte

**La question.** Depuis le 26 décembre, le dossier essaie de faire relire ses preuves Lean par un autre noyau que celui de Lean. Deux essais s'étaient arrêtés sans verdict. Le troisième en a-t-il donné un ?

**La réponse courte.**

- **Oui, un.** Le vérificateur lean4lean a relu les trois fichiers du dossier et tout ce dont ils dépendent dans Mathlib, soit 712 513 déclarations. Il accepte.
- **Ce n'est pas le noyau de Lean.** C'est une transcription de ce noyau en Lean, écrite par Mario Carneiro, dont des parties importantes sont vérifiées formellement. La documentation de Lean la range parmi les noyaux écrits indépendamment.
- **Le vérificateur suivant n'a pas fini.** `nanoda`, écrit en Rust, a été tué en route. Les deux derniers n'ont pas commencé.
- **Le lancement est marqué en échec**, à cause de cet arrêt. Aucune preuve n'a été refusée.
- **Rien ici ne démontre l'hypothèse de Riemann.** Ces fichiers parlent de courbes, de sommes de nombres premiers et de factorielles.

**Ce qui a été lu.** Le cinquième lancement du contrôle « Second noyau », parti le 27 décembre au soir d'un message de commit. Sa page donne le résultat de chaque étape. La fin du journal de la commande longue demande une connexion à GitHub : elle a été recopiée le 28 décembre, et elle est publiée telle quelle, 63 lignes, dans [`verification/journal_second_noyau.txt`](verification/journal_second_noyau.txt).

| Vérificateur | Ce que c'est, d'après la documentation de Lean | Ce qu'il a répondu |
|---|---|---|
| le noyau de Lean, première commande | le noyau officiel, qui rejoue le projet exporté | accepte ; 53 minutes, construction comprise |
| le noyau de Lean, en mode strict | le même noyau, avec des contrôles en plus | accepte |
| `lean4lean` | une transcription du noyau en Lean, en partie vérifiée formellement | accepte, 712 513 déclarations |
| `nanoda` | un noyau écrit en Rust | tué en route |
| `con-leche` | un noyau écrit en Lean, avec une preuve qu'il n'accepte jamais une contradiction | pas commencé |
| `con-ron` | la transcription du précédent en Rust | pas commencé |

- **Trois fichiers relus** : `Stepanov4.lean`, qui contient les trois autres fichiers sur les courbes, `SommePremiers.lean`, et `Minoration.lean`. Tous leurs théorèmes y passent, dont les seize énoncés d'arithmétique du 26 décembre.
- **Ce que le journal montre de `lean4lean`.** Il signale 53 déclarations de Mathlib qui lui ont pris plus de temps que les autres, puis écrit qu'il a contrôlé 712 513 déclarations et qu'il accepte.
- **L'arrêt de `nanoda`.** Le processus a reçu un signal d'arrêt, deux heures environ après le début de la commande longue. Ce n'était pas la limite de temps. Nous supposons que la machine de GitHub a manqué de mémoire ; nous ne l'avons pas vérifié. *Précision du 28 décembre :* le 19 décembre, sur notre machine, nanoda avait fini avec 10 Go pour la preuve de novembre. L'outil d'alors n'exportait que ce dont les cinq théorèmes dépendent, 204 583 déclarations. Celui-ci exporte tout ce que nos fichiers importent, 712 513 : c'est sans doute ce qui fait la différence.
- **L'étape qui devait noter où en était la commande a été sautée.** Sans le journal recopié, nous n'aurions pas su que lean4lean avait fini.

**Ce que cela vaut.** Avant ce lancement, tout ce qui avait accepté nos preuves employait le même programme : le noyau de Lean, sur notre machine puis sur celles de GitHub. Un second programme les accepte maintenant. Il a ses limites, que la section suivante donne.

**Ce qui change.** Le contrôle est réglé pour le prochain essai.

- **De la mémoire d'échange**, 24 Go, est donnée à la machine avant la commande longue.
- **Chaque vérificateur laisse une annotation** quand il commence et quand il accepte. Un arrêt brutal ne fera plus perdre ce qui précède, et la page se lira sans connexion.

Ces réglages n'ont pas été essayés sur GitHub. L'étape a été essayée ici, avec un faux Lean qui rejoue le journal.

**Ce que ça ne montre pas.**

- **Un seul autre noyau.** `nanoda`, le seul des quatre qui ne doive rien au langage Lean, n'a pas répondu. *Depuis :* il a répondu, pour seize énoncés (« Le défi est relevé : cinq vérificateurs acceptent seize énoncés du dossier »).
- **`lean4lean` est écrit en Lean.** Il est compilé par Lean, et il lit l'export que Lean a produit. Une erreur dans le compilateur ou dans l'export lui échapperait comme au noyau.
- **Les énoncés ne sont pas relus.** Un noyau contrôle qu'une preuve démontre son énoncé, pas que l'énoncé dit ce que nous croyons. Aucun mathématicien ne les a relus.
- **Pas la preuve de novembre.** Ce contrôle ne relit que les fichiers du dossier qui n'importent que Mathlib. Les fichiers d'appoint qui citent la preuve de novembre, et cette preuve elle-même, n'y passent pas. *Précision du 28 décembre :* la preuve de novembre, elle, a déjà été rejouée par ces vérificateurs, tous les cinq, le 19 décembre, sur notre machine, avec l'outil officiel de comparaison (« La démonstration, revérifiée sur notre machine »). Ce contrôle-ci n'y ajoute rien et n'y retire rien.
- **Un fragment de journal.** Nous publions les 63 dernières lignes, recopiées à la main depuis la page de GitHub. Nous n'avons pas lu le reste.
- **Rien sur ζ.**

**La suite possible.** Relancer la commande longue, pour tenter nanoda avec plus de mémoire : il suffit d'un commit dont le message contient « [autres noyaux] ». L'essai prend plusieurs heures. *Depuis :* l'essai a été refait le 28 décembre. lean4lean accepte une seconde fois les 712 513 déclarations. nanoda, lui, a étouffé la machine au bout de cinquante minutes, malgré 26 Go d'échange : GitHub a perdu le contact avec elle. Ces machines n'ont pas la mémoire qu'il lui faut pour un export de cette taille. L'autre voie serait l'outil de comparaison du 19 décembre, qui n'exporte que ce dont des théorèmes nommés dépendent ; elle n'est pas essayée. Un essai est en place (« Un défi pour tous les vérificateurs : l'essai est en place »).

## Un défi pour tous les vérificateurs : l'essai est en place

**La question.** Pour les fichiers Lean du dossier, un seul autre noyau a répondu : lean4lean, deux fois. Le suivant, nanoda, a étouffé deux fois la machine de GitHub. Peut-on lui donner moins à relire ?

**La réponse courte.**

- **C'est ce que fait l'outil du 19 décembre.** Comparator n'exporte que ce dont des théorèmes nommés dépendent. Pour la preuve de novembre, cela faisait 204 583 déclarations, et les cinq vérificateurs avaient fini sur notre machine. Notre contrôle en exportait 712 513.
- **Un essai est en place**, pour les seize énoncés d'arithmétique du dossier. Il n'a pas été essayé : il n'y a pas de Lean ici.
- **Ce n'est pas encore un résultat.** *Depuis :* c'en est un (« Le défi est relevé : cinq vérificateurs acceptent seize énoncés du dossier »).
- **Rien ici ne démontre l'hypothèse de Riemann.** Ces énoncés parlent de sommes de nombres premiers et de factorielles.

**Ce qui est ajouté.**

| Fichier | Ce que c'est |
|---|---|
| [`lean/Defi.lean`](lean/Defi.lean) | le défi : les seize énoncés, mot pour mot, sans leurs preuves ; il n'importe que Mathlib |
| [`lean/Reponse.lean`](lean/Reponse.lean) | la réponse : les mêmes énoncés, chacun démontré par le théorème du dossier qui porte son nom |
| [`lean/comparator.json`](lean/comparator.json) | la liste des seize noms, et les trois axiomes permis |
| [`lean/fabrique_defi.py`](lean/fabrique_defi.py) | le programme qui écrit les trois fichiers à partir des deux fichiers publiés |

- **Ce que l'outil doit faire**, d'après sa notice : comparer chaque énoncé de la réponse à celui du défi ; contrôler que les preuves n'emploient que les axiomes permis ; exporter ce dont ces énoncés dépendent ; le faire relire par le noyau de Lean et par les quatre autres vérificateurs.
- **Ce que cela apporterait de plus.** Le défi tient en une centaine de lignes et n'importe que Mathlib. Qui le lit sait ce qui est affirmé, sans ouvrir une seule preuve.
- **Où il tourne.** Dans un second travail du contrôle « Second noyau », à chaque changement des fichiers Lean, à côté du premier.
- **Les énoncés sur les courbes n'y sont pas.** Ils s'appuient sur des définitions du dossier, qu'il faudrait redonner dans le défi. *Depuis :* c'était trop dire. Dix-sept d'entre eux se disent avec Mathlib seul, et un second défi les présente (« Un second défi, pour les courbes : l'essai est en place »).

**Ce que nous ne savons pas.** Si la commande démarre sur une machine de GitHub ; si Lean accepte le défi et la réponse tels qu'ils sont écrits ; si l'export est assez petit pour nanoda. La page du lancement le dira. *Depuis :* les trois réponses sont oui (« Le défi est relevé : cinq vérificateurs acceptent seize énoncés du dossier »).

**Ce que ça ne montrerait pas, même réussi.** Que ces énoncés disent ce que nous croyons : un vérificateur contrôle les preuves, pas le sens. Et rien sur ζ.

## Le défi est relevé : cinq vérificateurs acceptent seize énoncés du dossier

**La question.** Le dossier avait présenté seize de ses énoncés sous la forme d'un défi, pour donner moins à relire aux vérificateurs. L'essai n'avait jamais tourné. Qu'a-t-il donné ?

**La réponse courte.**

- **Il a réussi du premier coup.** Lean a accepté le défi et la réponse tels qu'ils étaient écrits, sans Lean.
- **Les cinq vérificateurs acceptent**, nanoda compris. C'est le premier verdict, pour des fichiers du dossier, d'un noyau qui ne doit rien au langage Lean.
- **L'export est vingt-six fois plus petit** : 27 166 déclarations, au lieu de 712 513. Le travail a pris moins de cinq minutes.
- **Ce sont seize énoncés d'arithmétique**, sur des sommes de nombres premiers et sur des factorielles. Les énoncés sur les courbes n'y sont pas.
- **Rien ici ne démontre l'hypothèse de Riemann.**

**Ce qui a été lu.** Le neuvième lancement du contrôle « Second noyau », le 28 décembre 2026, sur sa page. La fin de la sortie de la commande est publiée : [`verification/journal_defi.txt`](verification/journal_defi.txt).

| Vérificateur | Ce qu'il a répondu |
|---|---|
| nanoda, un noyau écrit en Rust | accepte, deux fois |
| le noyau de Lean, en mode strict | accepte |
| lean4lean, une transcription du noyau en Lean | accepte, 27 163 déclarations |
| con-leche, un noyau écrit en Lean avec une preuve qu'il n'accepte jamais une contradiction | accepte, 27 166 déclarations |
| con-ron, sa transcription en Rust | accepte, 27 166 déclarations |
| le noyau de Lean, par défaut | accepte |

- **Avant les vérificateurs**, l'outil a construit le défi et la réponse dans son bac à sable, et comparé chaque énoncé de la réponse à celui du défi. Il n'a signalé aucune différence.
- **Les axiomes.** Quinze énoncés emploient les trois axiomes ordinaires ; le seizième, deux seulement.
- **C'est la même commande, et la même dernière ligne**, que pour la preuve de novembre le 19 décembre : « Your solution is okay! ».

**Ce que cela vaut.** Pour ces seize énoncés, la confiance ne repose plus sur un seul programme. Et qui veut savoir ce qui est affirmé n'a qu'un fichier d'une centaine de lignes à lire, [`lean/Defi.lean`](lean/Defi.lean), qui n'importe que Mathlib.

**Ce que ça ne montre pas.**

- **Le sens des énoncés.** Les vérificateurs contrôlent que les preuves démontrent le défi. Que le défi dise ce que nous croyons reste à la charge de qui le lit.
- **Les autres fichiers.** Les énoncés sur les courbes ne sont pas dans le défi. Pour eux, un seul autre noyau a répondu, lean4lean. *Depuis :* dix-sept d'entre eux ont le verdict des cinq vérificateurs (« Le second défi est relevé : cinq vérificateurs acceptent dix-sept énoncés sur les courbes »).
- **Les fichiers d'appoint.** Ceux qui citent la preuve de novembre ne passent par aucun de ces contrôles ; Lean les a acceptés sur notre machine, et nous retrouvons leurs empreintes.
- **Rien sur ζ.**

**La suite possible.** Ajouter au défi les quatre énoncés sur les courbes, en y redonnant leurs définitions. *Depuis :* un second défi est en place, pour dix-sept énoncés, sans définition à redonner (« Un second défi, pour les courbes : l'essai est en place »).

## Un second défi, pour les courbes : l'essai est en place

**La question.** Les cinq vérificateurs ont accepté seize énoncés d'arithmétique du dossier. Les énoncés sur les courbes n'étaient pas dans ce défi. Peut-on les présenter de la même façon ?

**La réponse courte.**

- **Oui, pour dix-sept d'entre eux, et sans rien redéfinir.** Nous avions écrit qu'il faudrait redonner des définitions du dossier. C'était trop dire : dix-sept des trente-six énoncés nommés du fichier se disent avec Mathlib seul.
- **Les résultats y sont tous** : la borne de Stepanov, l'exposant ½ sur tout corps fini de caractéristique impaire, la borne des sommes du caractère quadratique.
- **Les autres énoncés servent dans leurs preuves.** Ils parlent de polynômes auxiliaires définis par le dossier. D'après le texte du fichier, dix-huit des dix-neuf sont appelés par les preuves des dix-sept.
- **Un essai est en place. Ce n'est pas encore un résultat** : il n'y a pas de Lean ici. *Depuis :* c'en est un (« Le second défi est relevé : cinq vérificateurs acceptent dix-sept énoncés sur les courbes »).
- **Rien ici ne démontre l'hypothèse de Riemann.** Ces énoncés parlent de courbes sur des corps finis.

**Les dix-sept énoncés.** Ici f est un polynôme de degré impair d, q est le nombre d'éléments du corps, N est le nombre de points de la courbe y² = f(x), et χ est le caractère quadratique de Mathlib.

| Énoncé | Ce qu'il dit |
|---|---|
| `exposant_un_demi` | sur tout corps fini de caractéristique impaire, N s'écarte de q d'au plus 5·d·√q |
| `sur_les_extensions` | la même borne, sur les corps à pⁿ éléments que Mathlib construit |
| `exposant_un_demi_premier` | la même, modulo un nombre premier impair |
| `somme_de_caracteres` | la somme des χ(f(x)) vaut au plus 5·d·√q, en valeur absolue |
| `points_et_caractere` | N vaut q plus la somme des χ(f(x)) |
| `borne_de_stepanov_corps` | la borne de Stepanov sur tout corps fini de caractéristique impaire, avec une multiplicité à choisir |
| `borne_de_stepanov` | la même, modulo p |
| `comptage`, `comptage_q` | le décompte des points, abscisse par abscisse |
| `un_signe`, `un_signe_q` | le cœur de la méthode : un nombre d'abscisses, borné par un degré |
| `arithmetique` | le choix des deux paramètres de la méthode |
| `bloc_dominant`, `bloc_dominant_q` | le degré d'une somme de blocs |
| `puissances_de_X`, `multiplicite_hasse` | deux faits sur les dérivées de Hasse |
| `sommes_de_puissances` | des nombres complexes dont les sommes de puissances restent sous C·Rⁿ sont de module au plus R |

**Ce qui est ajouté.**

| Fichier | Ce que c'est |
|---|---|
| [`lean/DefiCourbes.lean`](lean/DefiCourbes.lean) | le second défi : les dix-sept énoncés, mot pour mot, sans leurs preuves ; il n'importe que Mathlib |
| [`lean/ReponseCourbes.lean`](lean/ReponseCourbes.lean) | la réponse : les mêmes énoncés, chacun démontré par le théorème du quatrième fichier sur les courbes qui porte son nom |
| [`lean/comparator_courbes.json`](lean/comparator_courbes.json) | la liste des dix-sept noms, et les trois axiomes permis |
| [`calculs/second_defi.py`](calculs/second_defi.py) | le tri des énoncés, le contrôle du défi et de la réponse, et ce que les preuves appellent |

- **Le programme du premier défi écrit maintenant les six fichiers.** Il recopie chaque énoncé, et refuse celui qui nommerait une déclaration du dossier. Les trois fichiers du premier défi n'ont pas changé d'un caractère.
- **Où il tourne.** Dans le même travail du contrôle « Second noyau », après le premier défi, et même si celui-ci échouait. La machine reçoit 12 Go de mémoire d'échange ; la commande a quatre heures.
- **Ce que les preuves appellent.** En suivant les noms cités dans le texte, on atteint 117 des 119 déclarations du fichier, et 42 des 43 théorèmes dont les quatre fichiers demandent les axiomes. Le seul qui manque dit que le théorème général redonne le cas modulo p ; rien ne s'en sert. C'est une lecture de texte : ce que l'outil exportera vraiment, seul le lancement le dira.

**Ce que nous ne savons pas.**

- **Si Lean accepte les deux fichiers.** Deux nouveautés par rapport au premier défi : neuf énoncés valent pour tout univers de types, et quinze demandent une structure, un corps ou un nombre premier.
- **Comment l'option s'écrit.** La notice de l'outil l'écrit de deux façons ; l'étape essaie l'une, puis l'autre.
- **Combien l'outil exportera, et si nanoda y tiendra.** Le premier défi exportait 27 166 déclarations ; les fichiers entiers, 712 513, et nanoda n'y tenait pas. *Depuis :* Lean accepte les deux fichiers, la première écriture de l'option était la bonne, l'outil exporte 32 969 déclarations et nanoda accepte (« Le second défi est relevé : cinq vérificateurs acceptent dix-sept énoncés sur les courbes »).

**Ce que ça ne montrerait pas, même réussi.**

- **Le sens des énoncés.** Un vérificateur contrôle les preuves. Que le défi dise ce que nous croyons reste à la charge de qui le lit.
- **Les dix-neuf autres énoncés, un à un.** Les vérificateurs reliraient leurs preuves, là où les dix-sept s'en servent. Mais leur texte ne serait confronté à aucun défi.
- **Rien sur ζ.** Pour les courbes, l'hypothèse de Riemann est un théorème depuis Weil (1948) ; ces énoncés en redonnent un cas, avec une moins bonne constante. Ce théorème ne dit rien de ζ.

Programme : [`calculs/second_defi.py`](calculs/second_defi.py) (instantané ; sortie dans [`calculs/second_defi.txt`](calculs/second_defi.txt)).

## Le second défi est relevé : cinq vérificateurs acceptent dix-sept énoncés sur les courbes

**La question.** Le dossier avait présenté dix-sept de ses énoncés sur les courbes sous la forme d'un second défi. L'essai n'avait jamais tourné. Qu'a-t-il donné ?

**La réponse courte.**

- **Il a réussi du premier coup.** Lean a accepté le second défi et sa réponse tels qu'ils étaient écrits, sans Lean.
- **Les cinq vérificateurs acceptent**, nanoda compris.
- **L'export compte 32 969 déclarations**, vingt et une fois moins que les fichiers entiers. Ce second défi a pris deux minutes.
- **Ce sont les résultats du dossier sur les courbes** : la borne de Stepanov, l'exposant ½ sur tout corps fini de caractéristique impaire, la borne des sommes du caractère quadratique.
- **Rien ici ne démontre l'hypothèse de Riemann.** Ces énoncés parlent de courbes sur des corps finis.

**Ce qui a été lu.** Le onzième lancement du contrôle « Second noyau », le 28 décembre 2026 au soir, sur sa page. La fin de la sortie de la commande est publiée : [`verification/journal_defi_courbes.txt`](verification/journal_defi_courbes.txt).

| Vérificateur | Ce qu'il a répondu |
|---|---|
| nanoda, un noyau écrit en Rust | accepte, deux fois |
| le noyau de Lean, en mode strict | accepte |
| lean4lean, une transcription du noyau en Lean | accepte, 32 966 déclarations |
| con-leche, un noyau écrit en Lean avec une preuve qu'il n'accepte jamais une contradiction | accepte, 32 969 déclarations |
| con-ron, sa transcription en Rust | accepte, 32 969 déclarations |
| le noyau de Lean, par défaut | accepte |

- **Avant les vérificateurs**, l'outil a construit le défi et la réponse dans son bac à sable, et comparé chaque énoncé de la réponse à celui du défi. Il n'a signalé aucune différence.
- **Les axiomes.** Les dix-sept énoncés emploient les trois axiomes ordinaires, et aucun autre.
- **Les trois inconnues sont levées.** Lean accepte les énoncés qui valent pour tout univers de types et ceux qui demandent une structure. La première écriture de l'option était la bonne. Et nanoda tient sans peine sur cet export.
- **Le premier défi a été accepté de nouveau**, dans le même travail : 27 166 déclarations, les cinq vérificateurs. Le travail entier a pris 6 minutes 17 secondes.

**Ce que cela vaut.** Trente-trois énoncés du dossier, seize d'arithmétique et dix-sept sur les courbes, sont maintenant acceptés par cinq programmes différents. Pour savoir ce qui est affirmé, il suffit de lire deux fichiers qui n'importent que Mathlib : [`lean/Defi.lean`](lean/Defi.lean) et [`lean/DefiCourbes.lean`](lean/DefiCourbes.lean).

**Ce que ça ne montre pas.**

- **Le sens des énoncés.** Les vérificateurs contrôlent que les preuves démontrent le défi. Que le défi dise ce que nous croyons reste à la charge de qui le lit.
- **Les dix-neuf autres énoncés sur les courbes, un à un.** Ils parlent de polynômes auxiliaires définis par le dossier. Les vérificateurs ont relu ce dont les dix-sept dépendent ; le texte de ces dix-neuf énoncés n'a été confronté à aucun défi.
- **Les fichiers d'appoint.** Ceux qui citent la preuve de novembre ne passent par aucun de ces contrôles ; Lean les a acceptés sur notre machine, et nous retrouvons leurs empreintes.
- **Rien sur ζ.** Pour les courbes, l'hypothèse de Riemann est un théorème depuis Weil (1948). Ces énoncés en redonnent un cas, avec une moins bonne constante.

**La suite.** Sur cette voie, nous ne voyons plus rien à faire pour les fichiers publiés : les énoncés qui portent leurs résultats, en arithmétique et sur les courbes, ont maintenant le verdict des cinq vérificateurs.

## L'analogique et l'à-peu-près : à quelle démonstration pourrions-nous aboutir ?

![En haut, la courbe de zêta vue par un disque de trente dents, presque confondue avec la vraie ; au milieu, la moyenne des écarts sur tous les écarts, dont les points tombent sur la courbe de l'écart des nombres premiers ; en bas, le nuage des écarts, deux fois plus étroit que le hasard, avec les jumeaux, les cousins et l'écart 6](analogique_et_a_peu_pres.png)

La question : « Que t'inspirent l'analogique et les mathématiques de l'à-peu-près ? À quelle démonstration pourrions-nous aboutir ? »

**Deux mots, trois idées.** Georges-Théodule Guilbaud a donné des *Leçons d'à-peu-près* (1985). Pour lui, la tâche des mathématiques est de « parler avec rigueur de ce qui est approximatif ». Le mot « analogique », lui, a deux sens, et les deux servent ici : la machine analogique, qui mesure au lieu de compter, et l'analogie, qui regarde le problème voisin. D'où trois idées : une machine, un monde d'à côté, et une démonstration « en moyenne ».

**1. La machine : voir les zéros avec du papier et des ciseaux** (figure, A). En 1947, Balthasar van der Pol découpe sur le bord d'un disque de papier une courbe en dents de scie, dont les dents tombent en ln 2, ln 3, ln 4… Le disque tourne devant une cellule photoélectrique, et le courant est analysé en fréquences. Or la transformée de Fourier de cette courbe est exactement ζ(½ + it)/(½ + it) : là où une fréquence t manque, il y a un zéro. Il repère ainsi les 29 premiers zéros à mieux que 1 % près.

Nous avons refait sa machine par le calcul, avec des disques plus ou moins grands (nous ne connaissons pas les dimensions du sien).

| Dents du disque | 10 | 20 | 30 | 100 | 1 000 |
|---|---|---|---|---|---|
| Zéros retrouvés à 1 % près, sur 29 | 25 | 29 | 29 | 29 | 29 |
| Pire erreur sur un zéro | 1,4 % | 0,95 % | 0,55 % | 0,20 % | 0,04 % |

Vingt dents suffisent. **Essaie toi-même :** la page [`van_der_pol.html`](https://geremiaa.github.io/Riemann_Other_Ways/exploration/van_der_pol.html) refait la machine dans le navigateur ; tu règles le nombre de dents, et tu vois ce que le disque voit.

C'est l'à-peu-près dans toute sa force, et dans sa limite. La machine voit les zéros, vite et avec presque rien. Mais elle ne regarde que la droite critique, et à 1 % près : elle ne peut pas dire qu'il n'y a pas de zéro ailleurs. Nos propres instruments sont de la même famille : les ondes des zéros qui retrouvent 906 millions, la transformée de Fourier sur la puce quantique. Ce sont des mesures, pas des démonstrations.

**2. L'analogie : le monde d'à côté.** Le dossier l'a déjà visité deux fois. Pour les courbes sur les corps finis, l'hypothèse de Riemann est un théorème (section « Dans ce monde-là, l'hypothèse est démontrée »). Pour les polynômes, ces nombres « sans retenue », la conjecture des jumeaux est démontrée quand l'alphabet est assez grand (Sawin et Shusterman, section « Combien font 1 + 1 ? Le monde sans retenue »). L'analogie dit où chercher, et à quoi une démonstration peut ressembler. Elle ne se transporte pas toute seule : c'est tout le travail.

**3. L'à-peu-près démontré.** Personne ne sait démontrer qu'il y a une infinité de jumeaux. Mais quatre énoncés approchés sont des théorèmes, chacun avec son « presque ».

| Le « presque » | Ce qui est démontré | Par qui |
|---|---|---|
| Presque premiers | Il y a une infinité de nombres premiers p tels que p + 2 est premier ou produit de deux nombres premiers | Chen, 1973 |
| À un nombre près | Il y a une infinité de paires de nombres premiers distants d'au plus 246 | Zhang, 2013, puis Maynard et Polymath |
| Presque tous les écarts | La formule de Hardy et Littlewood est juste pour presque tous les écarts pairs, sans qu'on sache dire lesquels | Perelli et Pintz, 1992, après Wolke et Mikawa |
| En moyenne | Les nombres premiers se répartissent dans les progressions aussi bien que sous Riemann, en moyenne sur les modules | Bombieri et Vinogradov, 1965 |

Tous s'arrêtent devant le même mur, la parité : un crible ne sait pas distinguer un nombre qui a un nombre pair de facteurs premiers d'un nombre qui en a un nombre impair. C'est le signe λ(n) de la conjecture de Pólya (section « Peut-on raisonner par récurrence ? »).

**4. La démonstration à notre portée : la phrase, en moyenne** (figure, B et C). On reprend les phrases des sections précédentes, mais pour tous les écarts à la fois. On compte chaque paire avec un poids, comme dans la section « Les jumeaux ont-ils leur propre musique ? » : W_h(x) est la somme des ln p · ln(p + h) sur les paires (p, p + h) jusqu'à x. Ici les puissances de nombres premiers comptent aussi, avec le poids de leur nombre premier : sans elles, l'identité qui suit ne serait pas exacte. Hardy et Littlewood prévoient W_h(x) ≈ S(h)·(x − h), où S(h) est leur constante pour l'écart h : 2C₂ pour 2 et 4, 4C₂ pour 6, et 0 pour un écart impair. L'écart à la prévision est E_h(x) = W_h(x) − S(h)·(x − h). Enfin ψ(x) est la somme des poids de toutes les puissances de nombres premiers jusqu'à x : l'hypothèse de Riemann dit que ψ(x) − x reste de l'ordre de √x, à des logarithmes près.

> **Théorème (la somme des écarts).** Pour tout entier x ≥ 2, la somme des E_h(x) sur tous les écarts pairs h < x vaut exactement x·d + d²/2 + B(x).

Ici d = ψ(x) − x − (poids des puissances de 2) est l'écart des nombres premiers impairs à leur loi. Et B(x) ne contient ni d ni les paires : B(x) = x²/2, moins la moitié de la somme des carrés des poids des nombres impairs, moins la somme des prévisions S(h)·(x − h), plus un terme dû aux puissances de 2, inférieur à ln²x.

*Démonstration.* La somme des poids des nombres impairs jusqu'à x vaut x + d. On l'élève au carré de deux façons. D'un côté, (x + d)² = x² + 2xd + d². De l'autre, le carré d'une somme est la somme des carrés, plus deux fois la somme des produits de deux termes différents ; et ces produits, rangés selon la distance h entre les deux nombres, sont exactement les W_h(x) des écarts pairs. Donc deux fois la somme des W_h vaut x² + 2xd + d², moins la somme des carrés. Il reste à diviser par deux et à retrancher les prévisions. Les paires de puissances de 2, qui ont aussi un écart pair, donnent le dernier terme. ∎

**Ce que vaut B(x).** Montgomery et Soundararajan ont démontré que la somme des S(h)·(x − h) vaut x²/2 − (x/2)·ln x + A·x, à √x près, avec A = (1 − γ − ln 2π)/2. Avec le théorème des nombres premiers pour la somme des carrés, B(x)/x tend vers (γ + ln 2π)/2. Il y a environ x/2 écarts pairs. Donc :

> La moyenne des E_h(x) sur tous les écarts pairs h < x vaut 2d + d²/x + γ + ln 2π, à un terme près qui tend vers 0.

Le nombre γ + ln 2π vaut 2,415. Autrement dit : **la moyenne des écarts de toutes les paires, c'est deux fois l'écart des nombres premiers eux-mêmes.**

**Le calcul le confirme, écart par écart.** Le programme calcule tous les W_h(x) d'un coup, par une transformée de Fourier rapide, sans se servir de l'identité, puis il compare.

| x | Écarts pairs | ψ(x) − x | Moyenne des E_h, calculée | 2d + d²/x + γ + ln 2π | E₂ (les jumeaux) |
|---|---|---|---|---|---|
| 10⁴ | 4 999 | +13,4 | +11,23 | +11,19 | +102 |
| 10⁵ | 49 999 | +51,6 | +83,39 | +83,38 | −507 |
| 10⁶ | 499 999 | −413,4 | −850,54 | −850,55 | −7 477 |
| 10⁷ | 4 999 999 | −1 460,6 | −2 950,44 | −2 950,44 | +68 439 |

Sur 61 valeurs de x entre 1 000 et 10⁷, les deux colonnes ne diffèrent jamais de plus de 0,2, alors que la moyenne va de −2 950 à +1 688. La somme de Montgomery et Soundararajan est contrôlée au passage, jusqu'à 10⁷.

**Deux conséquences.**

- **Des paires vers Riemann.** Si l'on savait borner tous les écarts à la fois, | E_h(x) | ≤ K·x^θ pour tous les h pairs < x, l'identité donnerait | ψ(x) − x | ≤ (K/2)·x^θ, à ln x près : aucun zéro de ζ à droite de la droite Re s = θ. C'est une vieille route, « des paires vers Riemann ». Elle est connue : Chou, Haag, Huryn et Ledoan en démontrent une forme plus fine. Et Riemann a été atteint par un autre chemin.
- **De Riemann vers les paires, en moyenne.** Dans l'autre sens, l'hypothèse de Riemann donne | ψ(x) − x | ≤ √x·ln²x/(8π) dès que x ≥ 74 (Schoenfeld, 1976). Avec l'identité, la moyenne des E_h(x) sur tous les écarts pairs est donc au plus √x·ln²x/(4π), à des termes en ln⁴x près. Or la phrase prudente des sections précédentes, | π_h(x) − HL_h(x) | ≤ √x, se traduit pour les poids par | E_h(x) | ≤ √x·ln²x, à peu près. **En moyenne sur tous les écarts, la phrase prudente est donc vraie, avec une marge de 4π, soit un peu plus de douze.** C'est un théorème si la démonstration formelle de novembre 2026 tient ; nous ne l'avons pas vérifiée nous-mêmes.

**Ce que la moyenne ne dit pas** (figure, C). En x = 10⁷, on regarde les 2 499 999 écarts E_h avec h < x/2, chacun divisé par la taille qu'il aurait si les paires tombaient au hasard avec la densité prévue.

- **Le nuage est deux fois plus étroit que le hasard** : sa largeur est 0,49, au lieu de 1. Les paires sont plus régulières qu'un tirage. Mais le nuage reste très large devant sa moyenne, qui vaut −0,04. La section « Que vaut un tirage au hasard ? », plus haut, suit cette largeur de 10⁶ à 10¹³, sur 500 écarts comptés sans poids : 0,48 en 10⁷, puis une hausse lente, jusqu'à 0,58.
- **Les jumeaux y sont à +1,17**, les cousins à −0,30, l'écart 6 à −0,54 : chacun où il veut.
- **Ce que les écarts ont en commun, c'est la musique des zéros.** La section sur la musique des jumeaux proposait une formule approchée : l'écart d'une paire contient 2S(h) fois l'écart des nombres premiers, plus un bruit propre. Contrôlée ici sur tous les écarts à la fois, elle tient (pente mesurée : 1,01, pour 1 attendu), et le bruit propre est bien plus fort que la musique. L'identité est la somme exacte de cette formule : en moyenne, le bruit s'en va et la musique reste.

Savoir quelque chose de la moyenne ne dit donc rien d'un écart donné, et rien des jumeaux seuls. Et une mise en garde, dans l'esprit de Pólya : avec √x tout court, sans le ln²x, même la moyenne finit par sortir. Littlewood a démontré en 1914 que ψ(x) − x dépasse n'importe quel multiple de √x, une infinité de fois ; aucun calcul ne l'a jamais vu.

**5. Les théorèmes finis.** Une phrase « pour tout x », contrôlée jusqu'à une borne, est jusqu'à cette borne un théorème démontré par le calcul. Le plus propre de ce dossier : pour tout entier x ≤ 10¹³, | π₂(x) − π₄(x) | ≤ √x. Il n'y a là que des entiers. Il vaut ce que valent le programme et la machine ; le faire vérifier par un assistant de preuve serait le même geste que la démonstration de novembre, en tout petit.

**Alors, à quelle démonstration ?** Voici ce qui nous paraît honnête.

- **Pas celle des jumeaux.** Le mur de la parité est toujours là, et on ne sait pas déduire les jumeaux de l'hypothèse de Riemann, même généralisée.
- **Des énoncés « en moyenne »**, comme celui de cette section : de vrais théorèmes, courts, que l'on peut contrôler par le calcul.
- **Des énoncés finis**, vérifiés par un programme, puis par un assistant de preuve.
- **Et une question ouverte à notre taille** : pourquoi le nuage est-il deux fois plus étroit que le hasard ? Chou, Haag, Huryn et Ledoan conjecturent que sa largeur a une limite ; personne ne sait laquelle.

**Ce que ça ne montre pas.** Rien sur les jumeaux, ni sur aucun écart pris seul. L'identité est exacte et élémentaire, mais elle n'est pas nouvelle en substance. La valeur de B(x) repose sur un théorème que nous citons et que nous n'avons contrôlé que par le calcul. La traduction entre la phrase prudente et sa version pondérée est approximative. Et le dernier pas repose sur la démonstration formelle de l'hypothèse de Riemann, que nous n'avons pas vérifiée. La moyenne est prise avec les signes : des écarts opposés s'y compensent.

Programmes : [`calculs/moyenne_des_ecarts.py`](calculs/moyenne_des_ecarts.py) (l'identité contrôlée écart par écart, la série singulière, le nuage ; sortie dans [`calculs/moyenne_des_ecarts.txt`](calculs/moyenne_des_ecarts.txt)) ; [`calculs/van_der_pol.py`](calculs/van_der_pol.py) (la machine refaite par le calcul ; sortie dans [`calculs/van_der_pol.txt`](calculs/van_der_pol.txt)).

## Au final

Ce que toute cette exploration montre, et ce qu'elle ne montre pas.

**Ce dossier ne démontre ni ne contredit l'hypothèse.** Tous nos calculs sont compatibles avec elle, et aucun ne la démontre. Depuis le 20 novembre 2026, une démonstration formelle existe, vérifiée par ordinateur et pas encore relue par les mathématiciens (section « Gödel ») ; elle ne doit rien à ce dossier. Quelques petits résultats, eux, sont démontrés (section précédente). La plupart refont, avec nos propres programmes, des calculs connus ; nous l'avons signalé à chaque fois.

**Ce qu'on a appris, en dix-sept points.**

1. **Le signe ne compte pas, la taille si.** Pólya demandait que L(x) reste négatif : c'est faux dès 906 150 257. L'hypothèse demande seulement que L(x) reste de l'ordre de √x : c'est ce qu'on observe (au plus 1,36·√x jusqu'au milliard).
2. **Les zéros savent où les courbes repassent.** Leurs ondes retrouvent 906 millions, les régions de la course modulo 4 et le renversement de la course modulo 3 à 608 981 813 029. Deux prédictions restent à vérifier par un calcul exact : vers 2,3·10¹⁹ pour Pólya, vers 6,15·10¹² pour la course modulo 3.
3. **La récurrence de Weil a la bonne forme.** « Vrai pour une fenêtre, donc pour une fenêtre un peu plus grande » : c'est l'énoncé P(x) de Weil. Le premier cas est un théorème (Connes et Consani), et la première marche, quand le nombre 2 entre, s'écrit comme une inégalité précise.
4. **Mais son pas ne peut pas être une estimation.** À chaque nouveau nombre premier, la marge fond (3·10⁻⁸ à x = 3, 3·10⁻⁵⁷ à x = 64 avec 20 ondes, 7·10⁻⁷³ avec 28), et chaque poids se verrouille autour de sa vraie valeur. Un raisonnement par inégalités, qui garderait un peu de jeu d'une marche à la suivante, n'a guère de chance : le jeu tend vers zéro.
5. **Le cas qui parle de lui-même est le seul qui résiste.** ζ ressemble à elle-même à des hauteurs proportionnelles : c'est démontré pour tout rapport irrationnel. S'imiter elle-même sans décalage proportionnel, c'est l'hypothèse (Bagchi). Comme chez Russell, toute la difficulté se concentre dans l'autoréférence.
6. **Les zéros parlent aussi des premiers jumeaux.** Des zéros calculés ici, on retrouve le facteur de Hardy–Littlewood des jumeaux (κ = 0,95 ± 0,01) ; en sens inverse, chaque écart h entre premiers rejoue la musique des zéros au volume 2S(h), et celle des fonctions L de Dirichlet avec un signe qui dépend de h ; les triplets de premiers font de même, χ₃ compris. Pour les 40 conducteurs essayés, jusqu'à 105, le volume mesuré vaut 1,01 ± 0,02 fois le volume prédit, signe compris, et la prédiction explique 36 % de la fluctuation des paires ; avec tous les conducteurs jusqu'à ceux de l'ordre de √x, les deux tiers, et pas plus (35 à 40 % pour les triplets avec la règle seule ; les deux tiers aussi quand on leur ajoute l'étage de leurs paires, au niveau ∛x, et de même pour les quadruplets avec leurs trois étages, au niveau ∜x). La carte de cette musique, conducteur par conducteur, donne une raison à ce plafond : elle remplit également une région dont la règle ne lit, au mieux, que les deux tiers ; le cube des triplets, mesuré à son tour, a la même géométrie. Ce sont des fluctuations autour de la conjecture, pas la conjecture : l'infinité des jumeaux reste ouverte.
7. **L'hypothèse tient sur une aiguille.** Dans chacune de ses formes (Möbius, Robin, de Bruijn–Newman, Weil, Liouville), le moindre tour de bouton la rend fausse ou plus faible. Les hypothèses B démontrables existent (Bombieri–Vinogradov, Selberg–Delange, le hasard) et donnent les mêmes résultats pour bien des questions, mais elles se séparent de l'hypothèse exactement au point qui compte.
8. **La formule des nombres premiers existe, et on l'a fait tourner.** La formule explicite de Riemann est un théorème. Nourrie des seuls zéros, elle lit chaque nombre premier jusqu'à 30 000 ; avec une fenêtre de 0,1 %, elle compte π(10¹⁴) exactement. Mais elle ne raccourcit pas le chemin : il lui faut tous les zéros, qui contiennent la même information que les nombres premiers.
9. **Hors des entiers, tout dépend de l'horloge.** Le papillon de Lorenz a ses « nombres premiers », ses orbites périodiques : 1 375 jusqu'à 13 tours, comptées exactement par la formule de Gauss, avec leur théorème des nombres premiers, mais une zêta dont les zéros s'éparpillent. Ses nœuds sont ceux de la surface modulaire (Ghys), dont la zêta a ses zéros sur la droite (Selberg) : on l'a entendu dans 455 058 197 géodésiques, et la moitié des zéros de Riemann avec. L'hypothèse tient à un instrument symétrique, pas aux nombres premiers seuls.
10. **Vrai sur un premier ne suffit pas.** « Vrai sur chaque premier, séparément » est un théorème là où chaque premier est un monde à lui seul (les courbes, la borne de Ramanujan, fausse en version naïve sur 439 non-premiers sous 100 000). Pour ζ, la récurrence de Nicolas perd de la marge à chacune de ses 4 118 054 811 marches suivies ici, et sa vérité au rang k se décide à l'infini ; l'hypothèse est même, pour Robin, une affirmation sur les nombres les plus composés.
11. **Une tentative de démonstration s'arrête au même mur.** Sans les pôles, l'onde la plus basse d'une fenêtre est une bosse positive : c'est un théorème (Perron–Frobenius). Avec les pôles, la positivité de Weil devient une égalité à 4·10⁻⁵⁸ près, et « la plus basse est paire » découle de l'hypothèse elle-même, pas l'inverse. De même, la marge de Nicolas baisse à chaque nombre premier jusqu'à 10¹⁹ (théorème), puis remonte une infinité de fois. Ce qui se démontre est réel, et ce n'est pas l'hypothèse.
12. **Les non-premiers portent la même information, en miroir.** On coupe ζ en trois : 1, les nombres premiers, les non-premiers. Les zéros de ζ sont les puits de la zêta des premiers et les pics de celle des non-premiers ; « aucun accident à droite de la droite ½ » est l'hypothèse elle-même. Chaque famille de non-premiers s'emballe aux mêmes endroits, et c'est leur somme qui s'annule.
13. **La musique est le bruit de la retenue.** Écrits en binaire et multipliés sans retenue, les nombres ont d'autres nombres premiers, qu'on compte exactement (la formule de Gauss, retrouvée jusqu'à 2⁴⁰) : leur zêta n'a aucun zéro. Avec retenue, il y a 1/ln 2 fois plus de nombres premiers, et une erreur de l'ordre de √N : la musique. Les deux mondes sont presque indépendants (2 187 712 867 doubles premiers jusqu'à 2⁴⁰, 0,6 % de plus que le compte idéal), et leurs seules corrélations mesurées sont celles de la preuve par neuf, calculées exactement. Ce qui sépare le monde démontré du nôtre tient dans une règle : 1 + 1 = 0, ou 1 + 1 = X + X².
14. **Fausse, elle aurait une fin.** Un seul zéro hors de la droite suffirait, et il se verrait sur la droite : un creux de |Z| qui ne descend pas jusqu'à zéro, comme celui de la fonction de Davenport–Heilbronn. Pour ζ, 248 008 025 zéros contrôlés jusqu'à la hauteur 10⁸, aucun creux de ce genre. Et le film qui déforme ζ, repassé à l'envers depuis l'instant où tout est démontré, donne à chaque paire de zéros un instant de collision : toujours après ζ, mais à 1,4·10⁻⁷ près pour la plus serrée, et sans aucune marge de sécurité (Rodgers et Tao).
15. **Pour chercher une pièce mauvaise, on cherche du bon côté.** On sait à quoi elle ressemblerait de chaque côté : un creux qui s'arrête, un zéro de la dérivée passé à gauche de la droite (Speiser), une collision trop tôt dans le film, un écart trop grand dans le compte des nombres premiers, un nombre qui a trop de diviseurs. Mais un zéro fautif juste au-dessus de la zone vérifiée se verrait sur la droite à son rang, vers le 12 000 milliardième zéro, et partout ailleurs bien plus tard : vers x ≈ 10⁶⁰ dans les nombres premiers, pour un nombre de 10⁹⁸ chiffres chez Robin. De l'autre côté de la droite, chaque paire de zéros a sa sentinelle, un zéro de la dérivée : à droite pour ζ (aucune à gauche jusqu'à la hauteur 10 000, la plus proche à 2,5·10⁻⁷ de la droite), passée à gauche pour chacune des 84 paires fautives de Davenport–Heilbronn. Ce côté voit les mêmes pièces mauvaises que les zéros (Levinson et Montgomery) : ce n'est pas un raccourci.
16. **La démonstration est un nombre.** Gödel a montré en 1931 que chaque phrase et chaque démonstration est un nombre, et que vérifier est un calcul ; trouver, non (113 037 178 807 textes essayés ici dans un système minuscule : 5 démonstrations). Le 20 novembre 2026, Levent Alpöge a publié, avec Claude, une démonstration formelle de l'hypothèse : 17 millions de lignes, vérifiées par plusieurs programmes indépendants, raccourcies à 113 000 lignes en cinq jours, et que les mathématiciens n'ont pas fini de lire. Son plan tient en une page : un objet très divisible par les nombres premiers ne peut pas être petit (Tchebychev), et une chaîne d'environ √x maillons, d'où sort le ½. Son premier rouage, refait ici sur le sinus lemniscatique : seuls 2 et les nombres premiers 4k + 3 divisent, et dans un déterminant ils font près de 95 % de la taille. Rien dans ce dossier ne la démontre, et elle ne lui doit rien.
17. **Dans le cas d'école, le ½ est un équilibre.** Pour les courbes, la méthode de Stepanov borne le nombre de points avec un polynôme qui s'annule ℓ fois en chacun : le gain vaut p/ℓ, le prix ℓ, et les deux s'équilibrent pour ℓ voisin de √p. La démonstration tient en sept pas, et un programme l'exécute : 526 polynômes construits, tous vérifiés point par point. La preuve de novembre dit descendre de cette méthode ; dans ses comparaisons de tailles, lues une à une, la longueur de sa chaîne est tenue de la même façon, entre x^(½ − 1,8·ε) et x^(½ + 0,9·ε). C'est un parallèle, pas une explication de cette preuve. Depuis, la borne de ce cas d'école est démontrée dans Lean, d'abord pour le corps à p éléments, puis pour tout corps fini de caractéristique impaire : des énoncés écrits par le dossier, un théorème connu depuis les années 1970.

**Ce que cela dit de la preuve à trouver.** Pour l'onde la plus fragile, la positivité de Weil est une égalité presque parfaite entre la partie archimédienne et les nombres premiers, de plus en plus serrée à mesure que la fenêtre s'élargit. Une démonstration devra donc très probablement venir d'une structure exacte, qui rende la positivité automatique : une géométrie pour les courbes (Weil, Deligne), un opérateur autoadjoint pour les surfaces (Selberg), une récurrence algébrique exacte pour les aimants (Lee et Yang). Nos calculs ne disent pas laquelle ; ils expliquent pourquoi il en faut sans doute une. (Novembre 2026 : d'après les premiers exposés, le point d'appui exact de la démonstration formelle n'est pas une positivité, mais le fait le plus simple de tous : un entier non nul vaut au moins 1.)

**La copie la plus avancée.** Parmi les démonstrations voisines, celle de Selberg, recopiée par Connes, Consani et Moscovici, est celle où il reste le moins à faire : deux étapes, que nos calculs voient à l'œuvre (l'onde la plus fragile est paire et seule à son niveau, et elle tend vers la fonction Φ de Riemann). D'après eux, les démontrer suffirait à démontrer l'hypothèse.

**Ce qui est peut-être nouveau.** Trois constats, que nous n'avons pas trouvés écrits sous cette forme : le scénario « libre, nécessaire, verrouillé » pour chaque puissance de premier ; la loi de la marge ; l'ordre « plus tôt entré, plus verrouillé ». Ils découlent assez directement de ce qu'on sait sur l'onde la plus fragile (Connes, Consani, Moscovici) : quand une seule énergie est presque nulle, la moindre retouche se lit sur elle. Un spécialiste les trouverait sans doute attendus. Ce sont des observations numériques sur des familles finies d'ondes, pas des théorèmes, tout comme les deux prédictions ci-dessus. Le grand détour par Fourier ajoute trois mesures du même genre : le facteur des jumeaux retrouvé dans les seuls zéros (κ = 0,95), le volume 2S(h) de la musique des zéros dans chaque écart h (0,98 ± 0,04 avec le filtre adapté), et surtout les notes des fonctions L dans les paires, au volume S(h)·c_χ(h) (pour 40 conducteurs ensemble, 1,01 ± 0,02 fois la prédiction, soit 60 σ, avec le signe de Möbius), puis dans les triplets, χ₃ compris, la part de la fluctuation des paires que cette règle explique (36 % jusqu'au conducteur 105), son plafond (deux tiers, pour des conducteurs de l'ordre de √x, mesuré grâce à une formule qui remplace tous les caractères d'un conducteur par un poids de crible ; 35 à 40 % pour les triplets), et l'étage des paires (la musique d'un triplet contient celle de ses trois paires au volume S(H)/S(h) : 1,00 ± 0,01 fois la prédiction ; avec lui, les triplets retrouvent le plafond des deux tiers, au niveau ∛x, et les quadruplets, avec trois étages, au niveau ∜x), et la carte de cette musique par couples de conducteurs (muette tant que q₁q₂ est petit devant x, uniforme au-delà), avec le calcul d'aires qui en tire les deux tiers, puis l'échelle des triplets et des quadruplets, et le cube des triplets, où cette géométrie se retrouve (avec une règle dont la lecture déborde un peu), et les bords de ces cartes, qui se calculent (celui du haut est en x/(2e^γ) pour les jumeaux, γ étant la constante d'Euler), puis le pont entre ces bords et les mesures (au-delà de la zone de silence, la musique se comporte comme un bruit blanc, à quelques pour cent près, pour les paires comme pour les triplets) ; la part de ζ, en moyenne sur h, est due à Korevaar et te Riele (2010). Dernière mesure du même genre : le compte des « doubles premiers », premiers avec et sans retenue, et le calcul exact des fuites entre les deux mondes ; la suite est répertoriée (OEIS A091206), mais nous n'avons pas trouvé d'étude de sa densité.

**Et l'intuition de départ ?** « Si c'est vrai sur une partie, des harmoniques et une symétrie le rendent vrai partout. » Dans sa forme, l'intuition est juste : c'est ainsi qu'on a démontré l'hypothèse pour les courbes, et c'est la forme du critère de Weil. Ce qui manque pour ζ, c'est l'outil qui transporte une égalité exacte d'une fenêtre à la suivante. Personne ne l'a trouvé : c'est là qu'est toute la difficulté de l'hypothèse de Riemann. (Novembre 2026 : la démonstration formelle passe par un tout autre chemin ; voir la section « Gödel ».)

## Ce qu'il faudrait ajouter

- **Une géométrie** qui écrive l'énergie comme une somme de carrés, comme la surface « courbe × courbe » le fait pour les courbes modulo p. C'est le rêve du « corps à un élément » et le programme d'Alain Connes.
- **Un instrument** : un opérateur dont les fréquences propres seraient exactement les γ, ce qui les mettrait forcément sur la droite (idée de Hilbert et Pólya). Connes, Consani et Moscovici (2025) en construisent des approximations à partir des seuls nombres premiers ≤ x. Avec les premiers jusqu'à 13, ils retrouvent déjà le premier zéro à 10⁻⁵⁵ près. Ils écrivent qu'une preuve rigoureuse que leur construction converge établirait l'hypothèse.
- **Une idée analytique nouvelle.** 2026 rappelle que les murs tombent parfois : si la « quasi-Riemann » est confirmée, une barrière vieille de plus d'un siècle est tombée.
- **Ce qui est arrivé en novembre 2026.** Ni la géométrie attendue, ni l'instrument : des objets très divisibles par les nombres premiers, tirés de courbes à multiplication complexe, rangés dans des déterminants, et une chaîne d'environ √x transformations (section « Gödel »). La démonstration est vérifiée par ordinateur ; il reste à la lire et à la comprendre.

## La carte des pistes

| Piste | L'idée | Où on en est | Ce qui bloque |
|---|---|---|---|
| Compter les zéros sur la droite | Une part toujours plus grande des notes est « accordée » | Plus des 2/3 (2026) | Une proportion, même 100 %, ne suffit pas |
| Rétrécir la bande | Interdire aux zéros de trop s'éloigner | Bande 1/12–11/12 annoncée (2026) ; Guth et Maynard (2024) : les zéros hors de la droite, s'il y en a, sont plus rares qu'on ne savait le montrer | Réduire la bande à la droite elle-même |
| Vérifier par calcul | Contrôler les notes une à une | Tous les zéros jusqu'à la hauteur 3·10¹² sont sur la droite, soit plus de 10 000 milliards | Il en restera toujours une infinité |
| La « chaleur » (de Bruijn–Newman) | On fait diffuser la fonction comme de la chaleur ; ses zéros deviennent réels à partir d'un instant Λ | 0 ≤ Λ ≤ 0,2 ; l'hypothèse revient à Λ = 0 | Faire descendre 0,2 jusqu'à 0 |
| La positivité (Weil) | Une énergie toujours positive | Équivalent exact ; vérifiée ici jusqu'à x = 64 avec 20 à 28 ondes ; chaque poids premier s'y verrouille | Il faut toutes les ondes, x → ∞ ; sans les nombres premiers, elle casse dès x ≈ 2,28 |
| L'instrument caché (Hilbert–Pólya, Connes) | Les zéros comme fréquences propres | Écarts entre zéros semblables aux niveaux d'énergie des noyaux lourds (Montgomery, Odlyzko) | Personne n'a trouvé l'opérateur |
| Les quasi-cristaux (Dyson) | Des zéros ordonnés sans être périodiques, dont la « diffraction » tombe sur les ln p | Programme proposé en 2009 ; « quasi-cristaux de Fourier » étudiés activement | Classer tous les quasi-cristaux à une dimension |
| Les premiers jumeaux (Hardy–Littlewood) | Les paires de premiers et les corrélations des zéros, deux faces d'une même conjecture (Keating–Smith) | Vérifiée ici à 0,003 % près jusqu'à 10¹² (et à 0,015 % près pour 50 sortes de triplets) ; démontré : une infinité de paires à distance au plus 246 | La barrière de la parité |
| Les graphes quantiques (Berry, Kottos–Smilansky, Kurasov–Sarnak) | Un instrument fait de boucles de longueur ln p | La statistique GUE des zéros, reproduite avec un champ magnétique | Les trajets se combinent (ln 6 = ln 2 + ln 3) et le signe est inversé |
| Les hypothèses B (Feynman) | Une forme démontrable qui donne les mêmes résultats | Bombieri–Vinogradov (en moyenne), Selberg–Delange (sauf en z = −1), le hasard (Wintner) | L'hypothèse est au bord, dans toutes ses formes |
| Les courbes modulo p (Hasse, Weil, Deligne) | Le même énoncé dans un autre monde | **Démontré** | Aucun équivalent connu pour les entiers |
| Les autres mondes de premiers (Selberg, Ruelle, Beurling) | Des « nombres premiers » qui ne sont pas des entiers : géodésiques, orbites du papillon, nombres choisis | **Démontré** pour les géodésiques (Selberg) ; faux pour le papillon ; au choix chez Beurling | Il faut un instrument symétrique, et on n'en connaît pas pour les entiers |
| Les non-premiers et la récurrence (Robin, Nicolas) | L'hypothèse comme inégalité sur les plus composés, ou comme marge qui reste positive premier après premier | Robin vérifié jusqu'à 10^(10^13) (Morrill et Platt) ; Nicolas suivi ici jusqu'à 10¹¹ | Chaque marche fait perdre de la marge : la vérité au rang k se décide à l'infini |
| Le monde sans retenue (Artin, Weil ; Connes et Consani ; Scholze) | Les entiers comme polynômes en 0 et 1, plus une règle de retenue | Sans retenue : **démontré**, et le compte est exact ; les deux mondes criblés ensemble jusqu'à 2⁴⁰ | La retenue détruit le Frobenius ; les ponts connus ne valent qu'autour d'un nombre premier à la fois |
| L'autre côté de la droite (Speiser ; Levinson et Montgomery) | La dérivée ζ′ ne doit avoir aucun zéro à gauche de la droite ; chaque paire de zéros a sa sentinelle, un zéro de ζ′ | Aucun à gauche jusqu'à la hauteur 10 000 ici ; la sentinelle la plus proche, pour nos 248 millions de zéros, est à 2,5·10⁻⁷ de la droite | Ce côté voit les mêmes pièces mauvaises que les zéros, à la même hauteur : pas de raccourci |
| Taille contre divisibilité (Tchebychev ; Alpöge et Claude, 2026) | Un objet divisible par beaucoup de nombres premiers ne peut pas être petit | **Démonstration formelle, vérifiée par ordinateur** (novembre 2026), pour ζ et les fonctions L de Dirichlet ; le cas d'école refait ici | La lire, la comprendre, la raccourcir |

## Projets pour continuer

1. **Pousser Weil plus loin** avec le carnet : augmenter la précision, le nombre d'ondes et x, essayer d'autres familles d'ondes.
2. **Le contre-essai de Weil** : les zéros hors de la droite de la fonction de Davenport–Heilbronn sont maintenant calculés (section « Peut-on raisonner par récurrence ? ») ; reste à lui faire passer le test de Weil et à regarder son « énergie » devenir négative.
3. **Faire vérifier les prédictions.** La région 2,3·10¹⁹ pour Pólya et la région 6,15·10¹² pour la course modulo 3 demandent un calcul exact, hors de portée ici, mais à la portée de spécialistes.
4. **Comprendre la bosse.** Pourquoi l'onde la plus fragile est-elle toujours une bosse positive ? Si on le démontrait, l'ordre « plus tôt entré, plus verrouillé » et le fait que « trop » casse toujours en premier deviendraient des théorèmes. Et refaire la cascade avec 60 ou 100 ondes, pour des marges stabilisées.
5. **Là où l'hypothèse a failli tomber** : c'est fait pour la paire de Lehmer et pour tous les zéros jusqu'à la hauteur 10⁸ (section « Et si elle était fausse ? »). Reste à simuler le film pour les paires record, voisins compris, et à comparer aux bornes démontrées de Csordas, Smith et Varga.
6. **Le jeu de Weil dans toutes les directions** : mesurer l'ensemble des poids gagnants dans toutes les directions, pas seulement un poids à la fois, et vérifier qu'il se resserre partout autour des vrais poids.
7. **Démontrer l'étape 2 de la copie de Selberg** : montrer que les ondes propres de l'énergie de Weil alternent pair, impair, pair… comme celles d'une corde vibrante. Pour un problème voisin, Slepian l'a fait avec un opérateur différentiel qui commute (les fonctions « prolates ») ; Connes, Consani et Moscovici relient justement l'énergie de Weil à ces fonctions.
8. **Les fonctions L dans les paires et les triplets.** La prédiction tient pour les 40 conducteurs impairs sans facteur carré jusqu'à 105 (60 σ dans les paires, 37 σ dans les triplets), et sur des données nouvelles jusqu'à 10¹². On sait maintenant jusqu'où : elle tient tant que les conducteurs sont petits devant √x, et plafonne aux deux tiers de la fluctuation pour les paires, entre 35 et 40 % pour les triplets ; avec un deuxième étage (deux membres premiers, le troisième presque premier), les triplets retrouvent les deux tiers, au niveau ∛x. Il reste à la dériver proprement (méthode du cercle, avec les caractères), à démontrer ce que la carte des conducteurs montre (la musique des paires remplit également les couples de conducteurs au-delà de q₁q₂ ≈ x/95, d'où les deux tiers par un calcul d'aires), à mesurer la carte des quadruplets, qui a quatre dimensions (celle des triplets, un cube, est faite : la géométrie prêtée s'y retrouve), à comprendre pourquoi la lecture de la règle déborde plus que le plus petit commun multiple ne le fait attendre, à démontrer que la musique est un bruit blanc au-delà de la zone de silence (c'est tout ce qui manque à la loi du coin, et c'est une conjecture du genre de celle de Chowla), à voir si le plafond des triplets et celui des quadruplets descendent comme ce calcul le prévoit (vers 59 % et 53 %), à pousser les quadruplets plus loin (8,4 millions jusqu'à 10¹², encore trop peu), et à chercher si tout cela est déjà connu.
9. **Une fleur sans combinaisons.** Chercher des conditions au carrefour dont la diffraction n'ait que des creux en ln pᵏ, de profondeur ln p/p^(k/2). Ce serait un pas vers l'instrument de Hilbert et Pólya ; personne ne sait le faire, et c'est peut-être impossible avec un graphe.
10. **D'autres boutons.** Pour chaque forme de l'hypothèse, chercher le bouton dont l'autre côté est démontrable, et mesurer la distance qui reste (comme 0 ≤ Λ ≤ 0,2 pour de Bruijn–Newman).
11. **Lire** : *La Symphonie des nombres premiers* de Marcus du Sautoy, et *Prime Numbers and the Riemann Hypothesis* de Barry Mazur et William Stein (en anglais).
12. **Plus de zéros, plus de nombres premiers.** Avec des zéros jusqu'à la hauteur un million, quelques heures de calcul, la musique seule devrait lire chaque nombre premier jusqu'à quelques centaines de milliers, et la fenêtre de correction serait dix fois plus étroite.
13. **Le papillon plus loin.** Pousser les orbites jusqu'à 20 tours, comme Viswanath, pour des zéros de Ruelle plus nombreux et plus précis ; et, de l'autre côté, calculer la zêta de Selberg directement par l'opérateur de transfert de Mayer, pour voir ses zéros sur la droite sans passer par les formes de Maass.
14. **Nicolas jusqu'à 10¹³.** Le même crible, en parallèle sur plusieurs machines, pour suivre la marge de Nicolas cent fois plus loin et voir la correction en −2/ln p s'effacer ; et chercher si le constat « la marge baisse à chaque marche tant que θ(x) < x » figure déjà dans la littérature.
15. **« La plus basse est paire », sans l'hypothèse.** C'est la conjecture de parité de la note `demontre.pdf`. Une piste, non vérifiée : l'hypothèse est vérifiée jusqu'à la hauteur 3·10¹² ; pour une petite fenêtre, la contribution des zéros plus hauts à l'énergie d'une onde lisse se majore sans hypothèse, et l'argument de la primitive pourrait alors devenir une vraie démonstration, fenêtre par fenêtre. Et faire relire la note par un spécialiste.
16. **La musique des produits de deux premiers.** Compter les nombres à deux facteurs premiers jusqu'à 10¹⁰ et y écouter les zéros, comme on l'a fait pour les jumeaux : leur zêta, (P(s)² + P(2s))/2, prédit le volume de chaque note.
17. **Les doubles premiers plus loin, et d'autres règles de retenue.** Pousser les deux cribles jusqu'à 2⁴⁴ (quelques heures) pour voir les fuites continuer de s'éteindre ; refaire l'expérience en base 3 ; et essayer d'autres règles, comme 1 + 1 = X² + X³, qui donne les entiers de Gauss écrits en base −1 + i.
18. **Aller voir là où ça force.** Chercher, avec l'algorithme LLL, des hauteurs où les ondes des premiers nombres premiers s'alignent, et y calculer ζ directement, comme Odlyzko puis Bober et Hiary : c'est là que |Z| est le plus grand et que les zéros sont le plus bousculés. Vers 10¹⁵, une fenêtre demande quelques minutes.
19. **Les sentinelles plus haut.** Calculer la sentinelle des 30 836 paires serrées relevées jusqu'à 10⁸ (il faut la formule de Riemann–Siegel hors de la droite), et tester sur elles la loi que les matrices aléatoires prévoient pour leurs distances à la droite (Dueñez, Farmer et leurs coauteurs). Et faire passer à la pièce mauvaise les autres contrôles de la liste : d'après sa première paire fautive, ses coefficients de Li devraient devenir négatifs vers n ≈ 300 000 (notre estimation).
20. **Lire la démonstration.** Suivre le cahier d'exercices de Paul Nelson, feuille par feuille, en refaisant chaque cas d'école par le calcul comme on l'a fait pour le sinus lemniscatique : le déterminant des nombres premiers 4k + 1 (un produit de différences d'entiers de Gauss), puis une chaîne de deux ou trois maillons. Et faire vérifier par Lean les énoncés démontrés de la note `demontre.pdf` : ce serait le même geste, en petit. Depuis : le premier chaînon (le critère à sens unique, par le théorème de Landau) est regardé par le calcul, avec des sommes jusqu'à 10¹⁵ ; restent le second déterminant et la chaîne, calculer à part la constante du critère, et la regarder pour d'autres d. La version courte a été revérifiée sur notre machine les 18 et 19 décembre ; les définitions de Mathlib derrière les cinq énoncés ont été lues le 19. Le fond et le neuf ont été mesurés le même jour. L'erreur que la preuve majore a été lue dans Lean : c'est notre R(y). Le plan écrit par les auteurs a été lu et comparé à nos six étapes. Un essai dans une copie a montré où la preuve a besoin que la chaîne ne dépasse pas √x : cinq comparaisons de la forme m² ≤ x. Les grandeurs que ces comparaisons opposent ont été lues dans Lean, et l'essai refait du côté de la borne basse. L'origine de leur facteur m a été cherchée dans les énoncés : un budget partagé entre les m relèvements, et un compte voisin de m pour chacun. Les trois pièces qui manquaient à ce relevé ont été lues : deux comparaisons doivent leur m² à un arrondi, que Lean a affiché ; trois sont de vraies contraintes ; une reste indécise, après une erreur de lecture corrigée. La constante de cette erreur a été calculée à part, et la méthode de Stepanov, dont la preuve dit descendre, exécutée sur des courbes. Les deux énoncés qui manquaient ont été lus : la comparaison indécise est une vraie contrainte, avec une réserve, et Lean a accepté trois phrases du dossier sur les zéros de ζ. Les cinq pièces ont été lues, et sept briques de Stepanov sont démontrées dans Lean. Puis les treize énoncés et le théorème : la borne de Stepanov sur le corps à p éléments est démontrée dans Lean. Puis la même borne sur tout corps fini de caractéristique impaire. Les deux lemmes sur les poids sont lus, et un fichier de projet est publié. Lean a été relancé sur ces fichiers par une machine de GitHub, avec succès. Le ½ de la preuve de novembre a une réponse partielle : un bras de levier, un étau, et un bord que les ondes des zéros imposent. La perte locale est reprise : Lean accepte le lemme récrit cas par cas, et corrige notre lecture sur un point. La somme de son troisième cas est bornée dans Lean, puis la perte permise et le besoin entier, puis leur quotient pour la ligne, puis pour tous les réseaux du lemme. Un essai de second noyau est en place : sa première commande réussit, la seconde n'a pas fini en trois heures. Depuis, un autre noyau, lean4lean, a accepté les preuves du dossier ; un troisième a été tué en route. Puis les cinq vérificateurs, celui-là compris, ont accepté seize énoncés du dossier présentés comme un défi. Restent, de ce côté : comparer les empreintes des exports, et, bien plus loin, écrire la fonction zêta de ces courbes.
21. **La phrase des jumeaux, plus loin.** Le crible `calculs/phrase_jumeaux.c` suit l'écart à chaque paire ; il est allé ici jusqu'à 10¹³ en quelques heures sur deux cœurs, et 10¹⁴ en demanderait dix fois plus. Écrire la même phrase pour les motifs de cinq et six nombres premiers, pousser tous les cribles d'une décade, lire l'article de Wolf sur sa marche au hasard (1998), et chercher la constante de la phrase audacieuse que les ondes des zéros laissent attendre.
22. **L'analogique, pour de vrai.** Construire la machine de van der Pol : un disque de carton à vingt dents, une photodiode, une carte son, et la transformée de Fourier d'un ordinateur à la place de son circuit. La largeur du nuage des écarts (0,49 en 10⁷) est maintenant suivie jusqu'à 10¹³ (section « Que vaut un tirage au hasard ? ») ; il reste à chercher d'où elle vient. Faire vérifier par Lean l'identité de la somme des écarts, puis la course des jumeaux et des cousins jusqu'à une borne.
23. **Les liens entre les écarts, plus loin.** Refaire la mesure à d'autres hauteurs (10⁹, 10¹⁵) pour voir le lien décroître comme 1/ln x. Pousser le calcul jusqu'à la largeur des cases du grand crible. L'écrire pour les triplets et les quadruplets, où il faudrait Hardy et Littlewood pour cinq à huit nombres premiers. Chercher le couple d'écarts le plus lié.
24. **L'unité de hasard, plus loin.** La limite du modèle (1 − 1/k!) et le terme suivant (B / ln x, avec 2γ + ln 4π pour les jumeaux) sont trouvés, mais par un calcul qui n'est pas une démonstration : justifier l'échange des sommes et borner les cas où deux diviseurs sont grands, comme Montgomery et Soundararajan l'ont fait pour les nombres premiers ; chercher si ces constantes sont déjà dans la littérature ; calculer le terme constant de la somme, qui demande des caractères de Dirichlet. Comprendre pourquoi la mesure reste un peu sous le modèle pour les paires, et si c'est le défaut que le modèle montre pour les nombres premiers seuls. Pousser les 500 écarts jusqu'à 10¹⁴. Et chercher si l'écart 6 est agité pour une raison, ou par hasard.

## Sources

- *Quanta Magazine*, 19 octobre 2026 : [l'hypothèse de quasi-Riemann](https://quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019)
- L. Alpöge, R. Furman : [arXiv 2608.13637](https://arxiv.org/pdf/2608.13637) ; Y. Lamzouri : [arXiv 2609.02882](https://arxiv.org/pdf/2609.02882)
- A. Connes, C. Consani : [arXiv 2106.01715](https://arxiv.org/abs/2106.01715) ; A. Connes, C. Consani, H. Moscovici : [arXiv 2511.22755](https://arxiv.org/abs/2511.22755)
- A. Groskin : [arXiv 2605.20224](https://arxiv.org/abs/2605.20224)
- D. Platt, T. Trudgian : [arXiv 2004.09765](https://arxiv.org/abs/2004.09765) ; L. Guth, J. Maynard : [Annals of Mathematics](https://annals.math.princeton.edu/2026/203-2/p06)
- F. Dyson, *Birds and Frogs* (2009) : [les zéros comme quasi-cristal](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/dyson-quasicrystal.htm)
- [Paire de Lehmer](https://en.wikipedia.org/wiki/Lehmer_pair) ; [fonction de Davenport–Heilbronn](https://arxiv.org/pdf/1602.06328) ; E. Saias, A. Weingartner, une infinité de zéros hors de la droite : [arXiv 0807.0783](https://arxiv.org/abs/0807.0783)
- R. Schoof, [la preuve de Stepanov et Bombieri pour les courbes](https://www.mat.uniroma2.it/~schoof/RHcurves.pdf)
- [Conjecture de Pólya](https://en.wikipedia.org/wiki/P%C3%B3lya_conjecture) ; S. Kim, P. Q. Nguyen, conjecture de Mertens : [arXiv 2502.21021](https://arxiv.org/pdf/2502.21021) ; P. Borwein, R. Ferguson, M. Mossinghoff, changements de signe de L(n) : [Mathematics of Computation, 2008](https://www.ams.org/mcom/2008-77-263/S0025-5718-08-02036-X/)
- J. Büthe, π(x) < li(x) jusqu'à 10¹⁹ : [Mathematics of Computation, 2018](https://www.ams.org/journals/mcom/2018-87-312/S0025-5718-2017-03264-6) ; D. Platt, T. Trudgian, premier changement de signe : [arXiv 1407.1914](https://arxiv.org/pdf/1407.1914)
- A. Connes, C. Consani, positivité de Weil à la place archimédienne : [arXiv 2006.13771](https://arxiv.org/abs/2006.13771) ; Polymath15, Λ ≤ 0,22 : [arXiv 1904.12438](https://arxiv.org/abs/1904.12438)
- P. Humphries, [sommes pondérées de la fonction de Liouville](https://discovery.ucl.ac.uk/id/eprint/1569441/1/Humphries_the_distribution_of_weighted_sums_of_the_liouville.pdf) ; M(x) ≪ x^(½ + ε) équivaut à l'hypothèse (Littlewood) : [AIM](https://aimath.org/WWN/rh/articles/html/96a/)
- A. Granville, G. Martin, [Prime Number Races](https://arxiv.org/abs/math/0408319) (2006) ; C. Bays, R. Hudson, zéros de L(s, χ₄) et renversements de la course : [Mathematics of Computation, 2000](https://www.ams.org/journals/mcom/2000-69-230/S0025-5718-99-01105-9/S0025-5718-99-01105-9.pdf)
- M. Griffin, K. Ono, L. Rolen, D. Zagier, polynômes de Jensen : [arXiv 1902.07321](https://arxiv.org/abs/1902.07321) ; A. Marcus, D. Spielman, N. Srivastava, graphes de Ramanujan : [arXiv 1304.4132](https://arxiv.org/abs/1304.4132) ; [théorème de Lee–Yang](https://en.wikipedia.org/wiki/Lee%E2%80%93Yang_theorem), et [une preuve par récurrence](https://www.renyi.hu/~gharcos/lee-yang.pdf) (G. Harcos)
- K. Matsumoto, [universalité de ζ, Voronin, Bagchi et récurrence forte](https://arxiv.org/abs/1407.4216) ; A. Yedidia, S. Aaronson, [une machine de Turing indépendante de ZF](https://arxiv.org/abs/1605.04343) ; [BB(5) démontré](https://arxiv.org/abs/2509.12337) ; [l'hypothèse de Riemann comme énoncé Π⁰₁](https://arxiv.org/abs/2311.09464)
- J. Friedlander, H. Iwaniec, [X² + Y⁴ et le problème de la parité](https://arxiv.org/abs/math/9811185) ; [Sylver coinage](https://en.wikipedia.org/wiki/Sylver_coinage) ; J. Kaplan, vidéo *Russell's Paradox – a simple explanation of a profound problem*
- A. Connes, C. Consani, H. Moscovici, [Zeta Spectral Triples](https://arxiv.org/abs/2511.22755) (2025) ; S. Gonek, [Finite Euler products and the Riemann Hypothesis](https://arxiv.org/abs/0704.3448) ; [les approximations symétriques et le résultat de Gonek et Montgomery](https://arxiv.org/abs/2411.08364)
- E. Bogomolny, J. Keating, corrélations des zéros au-delà de la loi GUE : [Physical Review Letters 77 (1996)](https://research-information.bris.ac.uk/en/publications/gutzwillers-trace-formula-and-spectral-statistics-beyond-the-diag/) ; J. Keating, D. Smith, [premiers jumeaux et corrélation de paires des zéros](https://arxiv.org/abs/1903.07057) (2019)
- H. Montgomery, K. Soundararajan, [premiers dans les petits intervalles](https://arxiv.org/abs/math/0409258) (2004) ; J. Korevaar, H. te Riele, [moyenne des paires de premiers](https://arxiv.org/abs/0902.4352) (2010) ; G. H. Hardy, J. E. Littlewood, [Partitio numerorum III](https://doi.org/10.1007/BF02403921) (1923), la conjecture des k-uplets ; les [triplets de nombres premiers](https://en.wikipedia.org/wiki/Prime_triplet)
- J. Lagarias, A. Odlyzko, *Computing π(x) : an analytic method*, Journal of Algorithms 8 (1987) ; D. Platt, [Computing π(x) analytically](https://www.doi.org/10.1090/S0025-5718-2014-02884-6), Mathematics of Computation (2015) ; J. Büthe, [A practical analytic method for calculating π(x)](https://www.ams.org/journals/mcom/2017-86-308/S0025-5718-2017-03038-6), Mathematics of Computation (2017) ; D. H. J. Polymath, [Deterministic methods to find primes](https://arxiv.org/abs/1009.3956) (2012) ; D. Fridman et coll., *A prime-representing constant*, American Mathematical Monthly (2019)
- E. Lorenz, *Deterministic Nonperiodic Flow*, Journal of the Atmospheric Sciences 20 (1963) ; W. Tucker, [A rigorous ODE solver and Smale's 14th problem](https://doi.org/10.1007/s002080010018), Foundations of Computational Mathematics 2 (2002) ; D. Viswanath, [Symbolic dynamics and periodic orbits of the Lorenz attractor](https://deepblue.lib.umich.edu/items/0f7030e1-5ca3-4438-83dd-105ac23fb720), Nonlinearity 16 (2003)
- D. Ruelle, *Zeta-functions for expanding maps and Anosov flows*, Inventiones Mathematicae 34 (1976) ; P. Cvitanović et coll., [ChaosBook](https://chaosbook.org), les développements en cycles ; W. Parry, M. Pollicott, *An analogue of the prime number theorem for closed orbits of Axiom A flows*, Annals of Mathematics 118 (1983) ; V. Araújo, I. Melbourne, [décroissance exponentielle des corrélations pour l'attracteur de Lorenz](https://arxiv.org/abs/1504.04316), Annales Henri Poincaré (2016)
- É. Ghys, [Knots and dynamics](https://ems.press/books/standalone/20/366), ICM 2006 ; É. Ghys, J. Leys, [Lorenz and modular flows : a visual introduction](https://www.josleys.com/articles/ams_article/Lorenz3.htm) ; J. Birman, [Lorenz knots](https://arxiv.org/abs/1201.0214)
- A. Selberg (1956), et H. Iwaniec, *Spectral Methods of Automorphic Forms* (2002), chapitre 10 ; [formes de Maass de niveau 1](https://www.lmfdb.org/ModularForm/GL2/Q/Maass/?level=1) (LMFDB) ; [fonction zêta de Selberg](https://en.wikipedia.org/wiki/Selberg_zeta_function) ; K. Soundararajan, M. Young, [The prime geodesic theorem](https://arxiv.org/abs/1011.5486) (2013)
- H. Diamond, H. Montgomery, U. Vorhauer, *Beurling primes with large oscillation*, Mathematische Annalen 334 (2006) ; F. Broucke, G. Debruyne, J. Vindas, [Beurling integers with RH and large oscillation](https://arxiv.org/abs/2004.11501) (2020) ; M. Berry, J. Keating, *The Riemann zeros and eigenvalue asymptotics*, SIAM Review 41 (1999)
- G. Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann*, Journal de Mathématiques Pures et Appliquées 63 (1984) ; J.-L. Nicolas, *Petites valeurs de la fonction d'Euler*, Journal of Number Theory 17 (1983) ; [le critère de Nicolas](https://aimath.org/WWN/rh/articles/html/99a) (AIM) ; T. Morrill, D. Platt, [Robin's inequality for 20-free integers](https://arxiv.org/abs/1809.10813), Integers 21 (2021) ; K. Broughan, *Equivalents of the Riemann Hypothesis*, Cambridge (2017)
- P. Deligne, *La conjecture de Weil I*, Publications mathématiques de l'IHÉS 43 (1974) ; D. Niebur, *A formula for Ramanujan's τ-function*, Illinois Journal of Mathematics 19 (1975) ; T. Barnet-Lamb, D. Geraghty, M. Harris, R. Taylor, *A family of Calabi–Yau varieties and potential automorphy II* (2011), la loi de Sato–Tate ; H. Davenport, H. Heilbronn, *On the zeros of certain Dirichlet series*, Journal of the London Mathematical Society 11 (1936)
- Hypothèse de quasi-Riemann : [un exposé des deux preuves, 7/8 et 11/12](https://www.judegomila.com/posts/quasi-riemann-hypothesis) (octobre 2026)
- J. W. L. Glaisher, *On the sums of inverse powers of the prime numbers*, Quarterly Journal of Mathematics 25 (1891) ; E. Landau, A. Walfisz, *Über die Nichtfortsetzbarkeit einiger durch Dirichletsche Reihen definierter Funktionen*, Rendiconti del Circolo Matematico di Palermo 44 (1920) ; [la fonction zêta des nombres premiers](https://en.wikipedia.org/wiki/Prime_zeta_function) (Wikipédia)
- A. Connes, C. Consani, [Riemann–Roch for the ring ℤ](https://arxiv.org/abs/2306.00456), Comptes Rendus Mathématique 362 (2024) ; P. Scholze, *Perfectoid spaces*, Publications mathématiques de l'IHÉS 116 (2012) ; J.-M. Fontaine, J.-P. Wintenberger, *Le « corps des normes » de certaines extensions algébriques de corps locaux* (1979) ; E. Artin, *Quadratische Körper im Gebiete der höheren Kongruenzen* (1924)
- C. Mauduit, J. Rivat, [Sur un problème de Gelfond : la somme des chiffres des nombres premiers](https://annals.math.princeton.edu/2010/171-3/p04), Annals of Mathematics 171 (2010) ; D. J. Newman, [On the number of binary digits in a multiple of three](https://www.ams.org/proc/1969-021-03/S0002-9939-1969-0244149-8/), Proceedings of the AMS 21 (1969) ; W. Sawin, M. Shusterman, [On the Chowla and twin primes conjectures over 𝔽_q[T]](https://annals.math.princeton.edu/2022/196-2/p01), Annals of Mathematics 196 (2022)
- OEIS : [A014580](https://oeis.org/A014580), les premiers sans retenue, et [A091206](https://oeis.org/A091206), les premiers dans les deux mondes ; N. Koblitz, *CM-curves with good cryptographic properties*, Crypto '91 ; [la courbe K-233](https://std.neuromancer.sk/nist/K-233)
- N. G. de Bruijn, *The roots of trigonometric integrals*, Duke Mathematical Journal 17 (1950) ; C. Newman, *Fourier transforms with only real zeros*, Proceedings of the AMS 61 (1976) ; G. Csordas, W. Smith, R. Varga, *Lehmer pairs of zeros, the de Bruijn–Newman constant Λ, and the Riemann hypothesis*, Constructive Approximation 10 (1994) ; D. H. Lehmer, *On the roots of the Riemann zeta-function*, Acta Mathematica 95 (1956)
- A. Turing, *Some calculations of the Riemann zeta-function*, Proceedings of the London Mathematical Society 3 (1953), et [Turing et les zéros de ζ](https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/turing.htm) ; J. Bober, G. Hiary, [New computations of the Riemann zeta function on the critical line](https://arxiv.org/abs/1607.00709) (2018) ; D. Farmer, [Currently there are no reasons to doubt the Riemann Hypothesis](https://arxiv.org/abs/2211.11671) (2022)
- A. Speiser, *Geometrisches zur Riemannschen Zetafunktion*, Mathematische Annalen 110 (1934) ; N. Levinson, H. Montgomery, *Zeros of the derivatives of the Riemann zeta-function*, Acta Mathematica 133 (1974) ; K. Soundararajan, *The horizontal distribution of zeros of ζ′(s)*, Duke Mathematical Journal 91 (1998) ; H. Ki, [The zeros of the derivative of the Riemann zeta function near the critical line](https://arxiv.org/abs/math/0701726) (2007) ; E. Dueñez, D. Farmer, S. Froehlich, C. Hughes, F. Mezzadri, T. Phan, [Roots of the derivative of the Riemann zeta function and of characteristic polynomials](https://arxiv.org/abs/1002.0372) (2010)
- L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Mathematics of Computation 30 (1976) ; E. Carneiro, M. Milinovich, K. Soundararajan, [Fourier optimization and prime gaps](https://arxiv.org/abs/1708.04122), Commentarii Mathematici Helvetici 94 (2019) ; T. Oliveira e Silva, S. Herzog, S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸*, Mathematics of Computation 83 (2014)
- X.-J. Li, *The positivity of a sequence of numbers and the Riemann hypothesis*, Journal of Number Theory 65 (1997) ; F. Johansson, [Rigorous high-precision computation of the Hurwitz zeta function and its derivatives](https://arxiv.org/abs/1309.2877) (2013) ; M. Balazard, E. Saias, M. Yor, *Notes sur la fonction ζ de Riemann, 2*, Advances in Mathematics 143 (1999) ; J. Lagarias, *An elementary problem equivalent to the Riemann hypothesis*, American Mathematical Monthly 109 (2002)
- H. L. Montgomery, K. Soundararajan, [Primes in short intervals](https://arxiv.org/abs/math/0409258), Communications in Mathematical Physics 252 (2004) ; H. Halberstam, H.-E. Richert, *Sieve Methods*, Academic Press (1974), pour la somme du crible de Selberg
- D. A. Goldston, C. Y. Yıldırım, [Higher correlations of divisor sums related to primes I: triple correlations](https://arxiv.org/abs/math/0111212), Integers 3 (2003), A5, pour les sommes de diviseurs tronquées et leurs corrélations avec les nombres premiers
- K. Gödel, *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*, Monatshefte für Mathematik und Physik 38 (1931) ; K. Gödel, *Über die Länge von Beweisen* (1936) ; la lettre de Gödel à von Neumann du 20 mars 1956
- La démonstration de novembre 2026 (pages lues le 28 novembre 2026) : [la note de L. Alpöge](https://alpo.ge/remark.pdf), que nous n'avons pas pu ouvrir d'ici ; le [communiqué de Lean FRO et de la Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) (21 novembre 2026) ; A. Sutherland, [les contrôles de la démonstration d'origine](https://math.mit.edu/~drew/grh/) et [ceux de la version courte et de la borne de Schoenfeld](https://math.mit.edu/~drew/shortgrh/) ; M. Rubinstein, [ses contrôles et le brouillon d'exposition](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) ; L. Sernau et coll., [la version raccourcie](https://github.com/lsernau/grh-lean) ; P. Nelson, [GRH via exercises](https://ultronozm.github.io/grh-workbook/) (l'aperçu pour le plan, les feuilles 5, 7, 8 et 14 pour « taille contre divisibilité », « Stepanov sans multiplicité », la chaîne et le déterminant du cas d'école) ; K. Kakaes, [la chronique de *Quanta Magazine*](https://www.quantamagazine.org/update/169054/) (20 et 24 novembre 2026)
- J. E. Littlewood, *Sur la distribution des nombres premiers*, Comptes rendus de l'Académie des sciences 158 (1914) ; M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV* (1978), § XIII.12 (Perron–Frobenius et critère de Beurling–Deny) ; K. Gröchenig, [Schoenberg's theory of totally positive functions and the Riemann zeta function](https://arxiv.org/abs/2007.12889) (2020) ; E. Bombieri, *Remarks on Weil's quadratic functional in the theory of prime numbers I* (2000)
- T. Kottos, U. Smilansky, [graphes quantiques](https://link.aps.org/doi/10.1103/PhysRevLett.79.4794) (1997) ; P. Kurasov, P. Sarnak, [polynômes stables et quasi-cristaux](https://arxiv.org/abs/2004.05678) (2020) ; L. Alon, A. Cohen, C. Vinzant, [polynômes de Lee–Yang](https://arxiv.org/abs/2303.03201) (2023)
- Y. Atas et al., [rapport de deux écarts successifs](https://arxiv.org/abs/1212.5611) (2013) ; E. Bogomolny et al., [les zéros à hauteur finie](https://arxiv.org/abs/math/0602270) (2006)
- [Le gaz de primons](https://en.wikipedia.org/wiki/Primon_gas) (B. Julia ; D. Spector, *Communications in Mathematical Physics* 127, 1990)
- R. Feynman, *Seeking New Laws* (1964), [transcription](https://jamesclear.com/great-speeches/seeking-new-laws-by-richard-feynman) ; Y. Zhang, [Bounded gaps between primes](https://annals.math.princeton.edu/2014/179-3/p07) (2014) ; [théorème de Bombieri–Vinogradov](https://en.wikipedia.org/wiki/Bombieri%E2%80%93Vinogradov_theorem)
- B. Rodgers, T. Tao, [la constante de de Bruijn–Newman est positive ou nulle](https://arxiv.org/abs/1801.05914) (2018) ; G. Caveney, J.-L. Nicolas, J. Sondow, [le théorème de Robin](https://arxiv.org/abs/1110.5078)
- M. Aymone, V. Sidoravicius, [fonctions multiplicatives au hasard, biaisées](https://arxiv.org/abs/1412.1157) (qui citent le théorème de Wintner, 1944) ; A. Harper, [sommes de fonctions multiplicatives au hasard](https://arxiv.org/abs/1703.06654) ; G. Tenenbaum, *Introduction à la théorie analytique et probabiliste des nombres*, chapitre II.5 (la méthode de Selberg–Delange)
- La phrase des jumeaux : R. P. Brent, [Irregularities in the distribution of primes and twin primes](https://www.ams.org/journals/mcom/1975-29-129/S0025-5718-1975-0369287-1/), Mathematics of Computation 29 (1975) ; la suite [A007508](https://oeis.org/A007508) de l'OEIS (lue le 29 novembre 2026) ; [The error term in counting prime pairs](https://arxiv.org/abs/2308.14888), arXiv:2308.14888 ; Y. Zhang, *Bounded gaps between primes*, Annals of Mathematics 179 (2014) ; J. R. Shoenfield, *The problem of predicativity* (1961) ; P. J. Cohen, *The independence of the continuum hypothesis* (1963)
- Les cousins, l'écart 6 et la course : M. Wolf, [The Skewes number for twin primes: counting sign changes of π₂(x) − C₂Li₂(x)](https://arxiv.org/abs/1107.2809), arXiv:1107.2809, et [An analog of the Skewes number for twin primes](https://arxiv.org/abs/0707.0980), arXiv:0707.0980 ; M. Wolf, *Random walk on the prime numbers*, Physica A 250 (1998), dont nous n'avons lu que le résumé ; D. Schumayer et D. Hutchinson, [Physics of the Riemann hypothesis](https://arxiv.org/abs/1101.3116), arXiv:1101.3116 ; les suites [A080840](https://oeis.org/A080840) et [A080841](https://oeis.org/A080841) de l'OEIS (lues le 30 novembre 2026)
- Les triplets et les quadruplets : les suites [A055737](https://oeis.org/A055737) et [A055738](https://oeis.org/A055738) de l'OEIS (lues le 5 décembre 2026) ; [Prime triplet](https://en.wikipedia.org/wiki/Prime_triplet) et [Prime quadruplet](https://en.wikipedia.org/wiki/Prime_quadruplet), Wikipédia
- L'analogique et l'à-peu-près : G. Th. Guilbaud, *Leçons d'à-peu-près*, Christian Bourgois, 1985, et [Mathématiques et à peu près](https://bibnum.publimath.fr/AAP/AAP76016.pdf) ; B. van der Pol, [An electro-mechanical investigation of the Riemann zeta function in the critical strip](https://www.ams.org/bull/1947-53-10/S0002-9904-1947-08920-5/), Bulletin of the AMS 53 (1947), et le récit de M. Wolf, [Will a physicist prove the Riemann Hypothesis?](https://arxiv.org/abs/1410.1214), arXiv:1410.1214 ; H. Montgomery, K. Soundararajan, [Beyond pair correlation](https://arxiv.org/abs/math/0003234), arXiv:math/0003234 (la somme de la série singulière) ; L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Mathematics of Computation 30 (1976) ; A. Perelli, J. Pintz, [On the exceptional set for the 2k-twin primes problem](https://www.numdam.org/item/CM_1992__82_3_355_0/), Compositio Mathematica 82 (1992) ; J. R. Chen, *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*, Scientia Sinica 16 (1973) ; J. E. Littlewood, *Sur la distribution des nombres premiers*, Comptes rendus 158 (1914)
- Les liens entre les écarts : G. U. Yule, *Why do we sometimes get nonsense-correlations between time-series?*, Journal of the Royal Statistical Society 89 (1926) ; P. Ernst, L. Shepp, A. Wyner, [Yule's « nonsense correlation » solved!](https://arxiv.org/abs/1608.04120), arXiv:1608.04120 (l'écart-type de 0,49) ; P. X. Gallagher, *On the distribution of primes in short intervals*, Mathematika 23 (1976) ; H. Montgomery, K. Soundararajan, [Primes in short intervals](https://arxiv.org/abs/math/0409258), arXiv:math/0409258 ; V. Kuperberg, B. Rodgers, E. Roditty-Gershon, [Sums of singular series and primes in short intervals in algebraic number fields](https://arxiv.org/abs/2001.09513), arXiv:2001.09513.
- La limite de l'unité : H. Montgomery, K. Soundararajan, [Primes in short intervals](https://arxiv.org/abs/math/0409258), arXiv:math/0409258 (la variance H · ln(N/H) et les sommes de séries singulières, pour k = 1) ; V. Kuperberg, [Odd moments in the distribution of primes](https://arxiv.org/abs/2109.03767) (2021), qui rappelle ce résultat.
- Le barreau des nombres premiers seuls : H. Cramér, Ein Mittelwertsatz in der Primzahltheorie, Mathematische Zeitschrift 12 (1922) ; L. Schoenfeld, Sharper bounds for the Chebyshev functions θ(x) and ψ(x), II, Mathematics of Computation 30 (1976).
- La démonstration, état au 17 décembre 2026 (pages lues ce jour-là, par des résumés) : les pages de vérification d'A. Sutherland (MIT, mises à jour du 27 novembre), pour [la démonstration d'origine](https://math.mit.edu/~drew/grh/) et pour [la version courte](https://math.mit.edu/~drew/shortgrh/) ; W. Banks, [The Alpöge–Claude proof of the Riemann hypothesis](https://arxiv.org/abs/2612.09198) (exposé daté du 5 décembre, dont nous n'avons lu que le début) ; O. Holtz, [The Riemann Hypothesis for Humans](https://arxiv.org/abs/2612.03144) (note datée du 30 novembre ; le critère de la section vient de là) ; [L'hypothèse de Riemann expliquée simplement](https://progresser-en-maths.com/hypothese-de-riemann/) (état au 12 décembre) ; [Questions in the Form of Answers](https://www.theringer.com/2026/12/14/tech/ai-riemann-hypothesis-math-anthropic-openai), The Ringer (14 décembre).
- La revérification des 18 et 19 décembre 2026 : commandes, empreintes et comptes de la [page du MIT sur la version courte](https://math.mit.edu/~drew/shortgrh/) (relue le 19 décembre) ; le dépôt [lsernau/grh-lean](https://github.com/lsernau/grh-lean) ; Z. G. Molnár, [From Proof Construction to Independent Checking: Reproducing the Lean Verification of RH and Dirichlet GRH on AArch64](https://arxiv.org/pdf/2611.39024) (une reproduction sur machine ARM, sous des plafonds de 48 et 72 Gio).
- Les définitions de Mathlib (19 décembre 2026) : extraits de [Mathlib](https://github.com/leanprover-community/mathlib4) (licence Apache), recopiés dans notre rapport avec leur version.
- Pourquoi personne seul, et plus court (pages lues les 17 et 19 décembre 2026, par des résumés) : H. Fukui, [The Referee Was Right, and So Was Lean](https://arxiv.org/pdf/2611.38553) (chronologie, tailles ; non relu par des pairs) ; Zhou, Terzopoulos et Wu, [Compressing Lean Proofs into Faithful and Concise Human Mathematical Language](https://arxiv.org/pdf/2612.13303) (le fond et le neuf, les outils, le texte de 164 pages) ; L. Askianakis, [Recombining earlier mathematics in an AI-assisted proof](https://arxiv.org/pdf/2612.00887) (les 58 étapes) ; la [page de M. Rubinstein](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) (guides de 61 et 265 pages) ; le dépôt [rh-lean-roadmap](https://github.com/rh-lean-roadmap/rh-lean-roadmap) (le livre ; copie du 22 novembre) ; A. Hassanat, [The Riemann Proof Atlas](https://arxiv.org/pdf/2612.08225) (la relecture distribuée) ; le récit d'Alpöge, de seconde main, par [Nacionale](https://www.nacionale.com/en/articles/how-does-alpoge-say-claude-helped-riemann-hypothesis-proof-claim-timeline) ; [The Batch](https://www.deeplearning.ai/the-batch/mathematical-hurdle-falls-to-claude/) (4 décembre) et [next.ink](https://next.ink/269118/hypothese-de-riemann-une-preuve-generee-par-ia-est-elle-utile-aux-mathematiciens/) (23 novembre), pour Masullo, Tao et les « 250 000 pages ».
- La méthode de Stepanov (pages trouvées le 20 décembre 2026, lues par des résumés) : S. A. Stepanov, *Sur le nombre de points d'une courbe hyperelliptique sur un corps premier fini*, Izvestia de l'Académie des sciences de l'URSS 33 (1969) ; E. Bombieri, *Counting points on curves over finite fields (d'après S. A. Stepanov)*, Séminaire Bourbaki, exposé 430 (1973) ; W. M. Schmidt, *Equations over Finite Fields: An Elementary Approach* (1976) ; J. S. Milne, [The Riemann Hypothesis over Finite Fields: From Weil to the Present Day](https://arxiv.org/pdf/1509.00797) ; M. van Frankenhuijsen, [The Riemann Hypothesis for Function Fields over a Finite Field](https://arxiv.org/abs/0806.0044). Pour le lien avec la preuve de novembre : la note de L. Alpöge, telle que la citent Zhou, Terzopoulos et Wu dans [Compressing Lean Proofs into Faithful and Concise Human Mathematical Language](https://arxiv.org/pdf/2612.13303).

Réalisé avec l'aide de Claude (Anthropic).
