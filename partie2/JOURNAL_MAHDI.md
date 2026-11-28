# Journal de bord : jeu du tee-shirt (partie 2, sujet B)

## Vendredi 27/11/2026 : mise en place

- Langage : **Python**, comme la partie 1.
- Même dépôt, branche `partie2`, dossier `partie2/`.
- Fichiers : `src/jeu.py` (partie), `src/regles.py` (règles), `main.py` (simulations et mesures), `resultats/` (sorties, captures).

## Protocole (étape 1)

| Paramètre | Valeur | Pourquoi |
|---|---|---|
| Population | 100 agents | Nombre pair (tous jouent chaque tour), assez grand pour que la convergence ne soit pas immédiate, assez petit pour être rapide. |
| Mémoire | 10 derniers tours | L'agent oublie ses vieux tours et peut suivre un changement. Elle variera à l'étape 3. |
| Information et mémoire | Chaque agent voit seulement la couleur de son partenaire. Sa mémoire contient ses propres tours (sa couleur, celle du partenaire), rien de commun. | Le sujet demande un jeu « sans chef ni vue d'ensemble » : aucun agent ne connaît la proportion de rouge et de bleu. |
| Gain | +1 si même couleur, -1 sinon | Avec 1 / 0, un agent qui perd a 0 pour les deux couleurs : égalité, donc il ne change pas de couleur. Le -1 corrige ça. |
| Tours max | 1000 | Au-delà, la partie est « sans unanimité » (tous ne portent pas la même couleur). |
| Graines | 0 à 99 (100 parties) | Une graine fixe le hasard : même graine, même partie, résultats refaisables. 100 graines pour ne pas conclure sur un seul tirage. Mêmes graines pour chaque règle : mêmes départs, comparaison juste. |
| Départ | rouge ou bleu, une chance sur deux par agent | Comme dans le cours. |
| Appariement | on mélange puis on prend les agents deux par deux | Paires au hasard, chacun joue une fois par tour. |
| Mise à jour | tous en même temps, après le tour | Chacun décide avec ce qu'il a vu. |
| Mesures | premier tour où tous ont la même couleur ; parties unanimes ; tours (moyenne, médiane, min, max) ; couleur gagnante ; la majorité de départ gagne-t-elle | Répondre à « quelle couleur l'emporte ? ». |

## Règles de l'étape 1 (`src/regles.py`)

Une règle reçoit la couleur actuelle de l'agent et sa mémoire, et renvoie sa nouvelle couleur.

### Majorité simple (`majorite`)

- Fonctionnement : l'agent prend la couleur vue le plus souvent chez ses partenaires (dans sa mémoire). Égalité : il garde la sienne.
- Origine : cours 5, Shoham et Tennenholtz (1992).
- Bien quand : le départ est nettement déséquilibré. La majorité se renforce à chaque tour (effet boule de neige), et suivre la tendance est bon dans un jeu de coordination.
- Mal quand : le départ est proche de 50 / 50 ou la mémoire très courte. La tendance est bruitée, le hasard décide, la convergence est plus lente.

### Plus forte récompense cumulée (`recompense`)

- Fonctionnement : pour chaque couleur, l'agent additionne ses gains quand il la portait (dans sa mémoire) et prend la plus rentable. Égalité : il garde la sienne.
- Origine : cours 5, Shoham et Tennenholtz (1992) : « converge presque sûrement, reste stable, et ne fait perdre personne ».
- Bien quand : une couleur gagne nettement plus que l'autre. Une fois la population presque unanime, la couleur commune accumule des +1 et personne ne la quitte.
- Mal quand : les gains des deux couleurs sont proches (départ moitié-moitié) : l'agent change au gré du hasard.
- Remarque : avec le gain +1/-1, elle devrait être identique à la majorité simple. Avec a = (rouge, vu rouge), b = (rouge, vu bleu), c = (bleu, vu rouge), d = (bleu, vu bleu) : a - b > d - c ⇔ a + c > b + d.

## Reproduire l'étape 1

- Commande (depuis `partie2/`) : `python3 main.py etape1 | tee resultats/etape1.txt`
- Paramètres par défaut : 100 agents, mémoire 10, 1000 tours max, graines 0 à 99. Python 3.9+, sans dépendance.
- Tests : `python3 test_regles.py`

## Prédiction de l'étape 1

- Nombre de tours environ pour l'unanimité : une centaine, car au départ la population est proche de 50/50 et il faut que le hasard des paires crée un déséquilibre avant que l'effet boule de neige s'enclenche.
- Couleur gagnante : Impossible à prédire pour une partie (jeu symétrique), sur 100 graines, environ moitié-moitié.

## Étape 1 : résultats

- Commande : `python3 main.py etape1 | tee resultats/etape1.txt` (sortie dans `resultats/etape1.txt`).
- Relancée une seconde fois : sortie identique (graines fixées). `python3 test_regles.py` : OK.

| Règle | Parties unanimes | Tours (moyenne / médiane / min / max) | Gagnante (rouge / bleu) | Majorité de départ gagne |
|---|---|---|---|---|
| `majorite` | 100 / 100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82 / 90 |
| `recompense` | 100 / 100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82 / 90 |

![Capture de la sortie de l'étape 1](resultats/etape1.png)

### Comparaison avec la prédiction

- Prédit : une centaine de tours. Observé : 22,7 en moyenne (max 44), environ 4 fois moins. Toutes les parties convergent, la limite de 1000 tours ne sert jamais.
- Explication : j'ai surestimé la lenteur du départ.
  - Un départ de 100 agents tirés au hasard n'est presque jamais exactement 50 / 50 : écart typique d'environ 5 agents (10 départs exactement à égalité sur 100, contre environ 8 attendus).
  - L'effet boule de neige amplifie vite cet écart : en prenant la majorité de ses 10 dernières observations, un agent suit plus souvent la couleur dominante qu'elle ne l'est réellement. L'écart grandit à chaque tour.
  - Hypothèse à tester à l'étape 3 avec une mémoire variable.

### Quelle couleur l'emporte ?

- Rouge 59, bleu 41 : compatible avec un 50 / 50. Le jeu est symétrique, donc aucune couleur n'est favorisée : conforme à la prédiction.
- La couleur majoritaire au départ gagne 82 fois sur 90 (91 %) : c'est l'effet boule de neige. Elle ne gagne pas à coup sûr : la minorité l'emporte 8 fois.
- Les deux règles donnent exactement les mêmes résultats (voir Impasses).

## Impasses

### Majorité simple et récompense cumulée : mêmes résultats

- Constat : les deux règles donnent les mêmes résultats sur les 100 graines.
- Explication : voir la remarque de la règle `recompense` (a - b > d - c ⇔ a + c > b + d). `test_regles.py` le vérifie sur toutes les mémoires de longueur 0 à 5.
- Gain 1 / 0 écarté : la récompense ne converge alors jamais (0 / 100 parties unanimes). Un agent qui perd a 0 pour les deux couleurs, donc égalité, donc il ne change jamais.
- Conséquence : on garde +1 / -1. La différence entre règles se verra à l'étape 2 avec de nouvelles règles.

## Étape 2 : nouvelles règles

- Commande : `python3 main.py etape2 | tee resultats/etape2.txt` (sortie dans `resultats/etape2.txt`)
- Paramètres : identiques à l'étape 1, sauf ceux de chaque règle (ci-dessous).

### Majorité pondérée par la récence (`recente`)

- Fonctionnement : comme la majorité simple, mais chaque partenaire compte un poids de 0,8 puissance son âge (les plus récents comptent le plus).
- Origine : variante maison de la majorité simple, avec un oubli exponentiel (idée classique en apprentissage par renforcement). Absente du cours.
- Paramètre : poids 0,8 par tour d'âge, pour que les 3 ou 4 derniers tours dominent sans effacer les autres.
- Bien quand : la population change vite : l'agent suit les derniers tours.
- Mal quand : les derniers partenaires sont dus au hasard : l'agent se laisse emporter par du bruit.

### Majorité à seuil (`seuil`)

- Fonctionnement : l'agent ne change de couleur que si l'autre couleur représente au moins 70 % des partenaires de sa mémoire. Sinon il garde la sienne. Pendant les premiers tours, la mémoire est courte : avec 1 tour, un seul partenaire de l'autre couleur fait 100 % ; avec 2 tours, il faut que les deux portent l'autre couleur. Le seuil ne retient vraiment l'agent qu'à partir de 3 ou 4 tours en mémoire.
- Origine : variante de la majorité simple, inspirée des modèles de l'électeur à seuil (Liggett, 1994, où le seuil est un nombre de voisins) et des modèles à seuil de Granovetter (1978, seuil en proportion). Absente du cours.
- Paramètre : seuil = 0,7, assez haut pour différer de la majorité simple (50 %), assez bas pour ne pas bloquer le jeu.
- Bien quand : une couleur domine nettement : le changement est stable, personne ne bascule sur un faible écart.
- Mal quand : le départ est proche de 50 / 50 : peu d'agents atteignent le seuil, donc beaucoup restent inertes et la convergence peut être plus lente.

## Prédiction de l'étape 2 (avant de lancer `main.py etape2`)

- Règle la plus rapide : `recente`, parce que les agents réagissent vite aux derniers tours, ce qui renforce l'effet boule de neige.
- Règle la plus sûre : égalité attendue, les deux règles devraient terminer toutes les parties (100 / 100).
- Par rapport à `majorite` : `recente` devrait être plus rapide, avec des durées assez proches.

### Prédiction pour `seuil` (écrite après les résultats de `recente`, avant de lancer `seuil`)

- `seuil` par rapport à `majorite` : je pense que ça va être plus lente, parce que le départ est proche de 50 / 50 ce qui va ajouter du temps nécessaire pour que les agents changent de couleur.

## Étape 2 : résultats

- Commande : `python3 main.py etape2 | tee resultats/etape2.txt` (sortie des quatre règles dans `resultats/etape2.txt`). Une première sortie, lancée avant l'ajout de `seuil`, donnait exactement les mêmes chiffres pour les trois premières règles (graines fixées) : elle a été remplacée par celle-ci.

| Règle | Parties unanimes | Tours (moyenne / médiane / min / max) | Gagnante (rouge / bleu) | Majorité de départ gagne |
|---|---|---|---|---|
| `majorite` | 100 / 100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82 / 90 |
| `recompense` | 100 / 100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82 / 90 |
| `recente` | 100 / 100 | 16,0 / 15 / 8 / 32 | 53 / 47 | 84 / 90 |
| `seuil` | 100 / 100 | 28,1 / 26 / 16 / 53 | 58 / 42 | 82 / 90 |

![Capture de la sortie de l'étape 2](resultats/etape2.png)

### Comparaison avec la prédiction

- `recente` : prédit plus rapide, durées assez proches, 100 / 100. Observé : 16,0 tours en moyenne contre 22,7 (environ 30 % de moins), 100 / 100. Vitesse et égalité sur les parties unanimes : confirmées. « Durées assez proches » : à nuancer, l'écart moyen est net, et l'écart entre min et max est même plus étroit pour `recente` (24 contre 35).
- `seuil` : prédit plus lente que `majorite`. Observé : 28,1 tours en moyenne contre 22,7 (environ 24 % de plus), et toute la distribution est décalée (min 16 contre 9, max 53 contre 44). Confirmé.
- Explication pour `recente` : elle donne moins de poids aux vieilles observations, donc l'agent est moins freiné par sa mémoire et suit plus vite la tendance du moment, ce qui accélère l'effet boule de neige. Le bruit des derniers partenaires n'a pas ralenti l'unanimité.
- Explication pour `seuil` : un agent ne change que s'il voit au moins 70 % de l'autre couleur. Quand la population est proche de 50 / 50, peu d'agents atteignent ce seuil, donc beaucoup restent inertes et l'écart met plus de temps à se former. C'est une hypothèse : nous n'avons pas fait varier le seuil.

### Laquelle converge le plus vite, laquelle le plus sûrement ?

- Plus rapide : `recente` (16,0), puis `majorite` et `recompense` (22,7), puis `seuil` (28,1). Dans nos mesures, plus une règle réagit aux derniers tours, plus l'unanimité est rapide ; plus elle exige un fort écart pour changer, plus elle est lente.
- Plus sûre : égalité, 100 / 100 pour les quatre règles. Sur la régularité (écart entre min et max) : `recente` 24, `majorite` 35, `seuil` 37.
- Couleur : rouge 53 à 59 et bleu 41 à 47 selon la règle, compatibles avec un 50 / 50. La majorité de départ gagne 82 à 84 fois sur 90 pour toutes les règles.

## Étape 3 : modifications du jeu

- Code : `src/etape3.py` (fichier à part, pour ne pas toucher `src/regles.py`) et deux commandes dans `main.py`. Les étapes 1 et 2 redonnent exactement la même sortie (vérifié).
- Paramètres : ceux de l'étape 1, mêmes graines (donc mêmes couleurs de départ qu'à l'étape 2), les quatre règles de l'étape 2.

### Mémoire (`etape3_memoire`)

- Principe : tous les agents ont la même longueur de mémoire, testée à 1, 2, 3, 5, 10 et 15 tours.
- Pourquoi : de 1 (seulement le dernier partenaire) à 15, autour de la référence 10. Une seule longueur par partie pour isoler son effet (ni remise à zéro, ni longueurs différentes selon les agents).
- Commande : `python3 main.py etape3_memoire | tee resultats/etape3_memoire.txt`. La ligne « mémoire 10 » doit redonner l'étape 2.

### Gains asymétriques (`etape3_gains`)

- Principe : comme cinéma / concert (cours 4). 60 agents préfèrent bleu, 40 rouge, fixé pour la partie et indépendant de la couleur de départ. Gain : -1 si les couleurs diffèrent, sinon 3 pour sa couleur préférée et 2 pour l'autre.
- Pourquoi : 3 / 2 comme dans le cours ; -1 plutôt que 0 pour la même raison qu'à l'étape 1 (voir « Impasses ») ; 60 / 40 pour une majorité nette sans être écrasante.
- Règles concernées : seule `recompense` utilise le gain, elle n'est donc plus équivalente à `majorite`. Les trois autres jouent comme à l'étape 2 (témoins).
- Commande : `python3 main.py etape3_gains | tee resultats/etape3_gains.txt` (`--part-bleu` pour changer la part).

## Prédiction de l'étape 3 (avant de lancer `etape3_memoire` et `etape3_gains`)

### Mémoire

- Comment évoluent les tours quand la mémoire s'allonge, pour chaque règle ? Plus la mémoire est longue, plus les parties devraient être rapides, pour toutes les règles. Avec une mémoire de 1, toutes les règles donneront exactement les mêmes résultats ; et `majorite` et `recompense` donneront les mêmes résultats pour toutes les longueurs. Pour `recente`, l'effet de la règle sera plus net avec une grande mémoire ; avec une mémoire courte, ses résultats seront proches de ceux des autres règles. Pour `seuil`, il sera plus difficile de converger, surtout avec les mémoires courtes : pour 1, 2 et 3 tours, le seul pourcentage au moins égal à 70 % est 100 %, et pour 5 tours il faut au moins 4 partenaires sur 5. `seuil` sera donc la règle avec laquelle on change de couleur le plus difficilement.
- Des parties sans unanimité ? Pour quelles longueurs et quelles règles ? Plus la mémoire est courte, plus le risque de ne pas converger est grand, surtout avec une mémoire de 1, et cela pour toutes les règles. En revanche, je pense que la limite de 1000 tours ne sera pas atteinte.
- Quelle règle est la plus sensible à la longueur ? Je pense que `recente` montrera les plus grands changements.

### Gains

- Avec `recompense`, quelle couleur gagne le plus souvent, et sur combien de parties ? Le bleu est préféré par 60 % de la population, et les couleurs de départ restent tirées à 50 / 50. Je pense donc que les bleus ramèneront la coupe à la maison plus souvent que les rouges.
- `recompense` plus rapide ou plus lente qu'à l'étape 2 (22,7 tours) ? Cette fois, les parties devraient se terminer plus rapidement.

## Étape 3 : résultats

- Sorties : `resultats/etape3_memoire.txt` et `resultats/etape3_gains.txt` .
- Avec une mémoire de 10 et le jeu de base, on retrouve exactement les chiffres de l'étape 2.

### Mémoire (tours moyens ; « 0 / 100 » : aucune partie unanime en 1000 tours)

- Pas de capture d'écran : la sortie (4 règles × 6 longueurs, 24 blocs) est trop longue pour tenir sur une capture. Elle est en entier dans `resultats/etape3_memoire.txt`.

| Règle | 1 | 2 | 3 | 5 | 10 | 15 |
|---|---|---|---|---|---|---|
| `majorite` = `recompense` | 0 / 100 | 19,4 | 18,9 | 18,5 | 22,7 | 22,3 |
| `recente` | 0 / 100 | 0 / 100 | 19,0 | 16,8 | 16,0 | 15,9 |
| `seuil` | 0 / 100 | 19,4 | 20,9 | 21,0 | 28,1 | 41,3 |

**Comparaison avec la prédiction**
- Confirmé : avec une mémoire de 1, les quatre règles donnent le même résultat (0 / 100). `majorite` et `recompense` sont identiques à toutes les longueurs. `recente` ressemble aux autres avec une mémoire courte (19,0 contre 18,9 à 3 tours) et s'accélère avec une grande mémoire (19,0 à 15,9).
- Infirmé :
  - « Plus de mémoire, plus de vitesse » est faux pour `majorite` (optimum à 5 tours, 18,5, puis 22,7 à 10) et pour `seuil` (de 19,4 à 41,3, donc plus lent).
  - `seuil` n'est pas plus difficile avec les mémoires courtes : c'est l'inverse.
  - La limite de 1000 tours est atteinte : à 1 tour pour toutes les règles, et à 2 tours pour `recente`.
  - La règle la plus sensible à la longueur est `seuil` (de 19,4 à 41,3 de moyenne), pas `recente` (de 19,0 à 15,9).

**Explication**
- Avec 1 tour de mémoire, chaque agent copie son dernier partenaire. Les deux joueurs d'une paire échangent donc leurs couleurs, le nombre de rouges ne change jamais et l'unanimité est impossible. C'est aussi le cas de `recente` à 2 tours : le dernier partenaire pèse 1 contre 0,8 pour l'avant-dernier, donc il l'emporte toujours.
- `seuil` : avec 2 ou 3 observations, 70 % veut dire « tous pareils », ce qui arrive vite. Avec 15 observations, il en faut 11 sur 15, donc une vraie majorité, et l'agent devient inerte. *(hypothèse)*
- `majorite` : une longue mémoire garde de vieilles observations qui retardent le changement. `recente` y échappe car le poids 0,8 puissance l'âge rend les vieux tours négligeables, d'où le plateau après 10 tours (16,0 contre 15,9). *(hypothèse)*

### Gains asymétriques

- `majorite`, `recente` et `seuil` ne regardent pas les gains : leurs résultats sont inchangés (22,7 ; 16,0 ; 28,1). Seule `recompense` change.
- `recompense` : 31,5 tours en moyenne (min 15, max 57) contre 22,7, soit environ 39 % de plus. 100 / 100 unanimes.
- Couleur : bleu 53, rouge 47, contre bleu 41, rouge 59 avec `majorite`. Le bleu gagne 12 parties de plus, mais l'avantage reste modeste.

![Capture de la sortie de l'étape 3 (gains asymétriques)](resultats/etape3_gains.png)

**Comparaison avec la prédiction**
- Confirmé : le bleu (préféré par 60 % des agents) gagne plus souvent.
- Infirmé : `recompense` n'est pas plus rapide, elle est plus lente.

**Explication** *(hypothèse)* : un agent qui préfère le rouge gagne 3 sur le rouge contre 2 sur le bleu, donc sa récompense cumulée le retient sur le rouge plus longtemps, même quand la population penche vers le bleu. Ces 40 % d'agents résistent et retardent l'unanimité.