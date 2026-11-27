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