# HAI716I Projet 2 (partie 2) : sujet B, le jeu du tee-shirt

Une population d'agents doit se mettre d'accord sur une couleur de tee-shirt (rouge ou bleu), sans chef ni vue d'ensemble. À chaque tour, les agents sont appariés au hasard, chacun voit la couleur de son partenaire (+1 si même couleur, -1 sinon), puis change ou garde sa couleur selon sa règle de mise à jour. On mesure le nombre de tours avant que tous portent la même couleur.

## Prérequis

Python 3.9 ou plus récent, sans dépendance externe.

## Relancer chaque simulation

Toutes les commandes se lancent depuis le dossier `partie2/`.

| Simulation | Commande |
|---|---|
| Étape 1 : majorité simple et plus forte récompense cumulée | `python3 main.py etape1` |
| Étape 2 : règles de l'étape 1 + majorité pondérée par la récence + majorité à seuil | `python3 main.py etape2` |
| Étape 3 : longueur de la mémoire (1, 2, 3, 5, 10, 15), toutes les règles | `python3 main.py etape3_memoire` |
| Étape 3 : gains asymétriques (60 % préfèrent bleu, 40 % rouge), toutes les règles | `python3 main.py etape3_gains` |
| Étape 3 : têtus (2, 5, 10, 20 % des agents, couleur initiale conservée), toutes les règles | `python3 main.py etape3_tetus` |
| Étape 3 : voisinage (grille torique 10 × 10, 4 voisins), toutes les règles | `python3 main.py etape3_voisinage` |

Paramètres par défaut : 100 agents, mémoire des 10 dernières rencontres, 1000 tours max, graines 0 à 99. Chacun se change en ligne de commande, par exemple `python3 main.py etape1 --agents 50 --memoire 5 --tours-max 500 --graines 200`.

Options de l'étape 3 :
- `etape3_memoire` : `--longueurs 1 2 3 5 10 15` (longueurs de mémoire testées ; `--memoire` n'y sert pas).
- `etape3_gains` : `--part-bleu 0.6` (part des agents qui préfèrent bleu). Gain : -1 si les couleurs diffèrent, sinon 3 pour sa couleur préférée et 2 pour l'autre. Seule la récompense cumulée utilise le gain ; les autres règles ne regardent que les couleurs des partenaires.
- `etape3_tetus` : `--parts-tetus 0.02 0.05 0.1 0.2` (parts de têtus testées). Les têtus gardent leur couleur initiale aléatoire. Si les deux couleurs sont présentes chez les têtus, la partie est directement comptée sans unanimité (impossible). `--couleur-tetus rouge` permet de tester des têtus tous rouges.
- `etape3_voisinage` : `--agents` doit être un carré (100 = grille 10 × 10). Les bords se rejoignent. À chaque tour, les agents sont pris dans un ordre au hasard et chacun est apparié à un voisin libre tiré au hasard ; un agent sans voisin libre ne joue pas et garde sa couleur.

Pour enregistrer la sortie en même temps, ajouter par exemple `| tee resultats/etape1.txt`.

`python3 test_regles.py` vérifie les règles sur quelques mémoires écrites à la main.

## Structure

- `main.py` : lancement des simulations et affichage des mesures
- `src/jeu.py` : couleurs, gain, déroulement d'une partie
- `src/regles.py` : les règles de mise à jour
- `src/etape3.py` : modifications de l'étape 3 (longueurs de mémoire, gains asymétriques, têtus, voisinage)
- `resultats/` : sorties et captures d'écran
- `JOURNAL_MAHDI.md`, `JOURNAL_SERRE.md` : journaux de bord de la partie 2
