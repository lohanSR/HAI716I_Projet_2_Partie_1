# Journal de bord : jeu du tee-shirt (partie 2, sujet B)

## Vendredi 27/11/2026 : mise en place

**Langage :** Python, comme pour la partie 1.

**Organisation :** même dépôt Git, branche `partie2`, dossier `partie2/`.
- `src/jeu.py` : gestion du jeu et des rencontres.
- `src/regles.py` : implémentation des règles.
- `main.py` : lancement des simulations.
- `resultats/` : résultats et captures d'écran.

**Protocole :**

| Paramètre | Valeur | Pourquoi ? |
|---|---|---|
| Population | 100 agents | Nombre pair, tous les agents peuvent jouer. |
| Mémoire | 10 tours | Garder les observations récentes. |
| Gains | +1 si même couleur, -1 sinon | Permettre aux agents de changer de couleur. |
| Tours maximum | 1000 | Limiter les parties qui ne convergent pas. |
| Graines | 0 à 99 | Comparer les règles sur 100 parties reproductibles. |

Chaque agent commence avec une couleur aléatoire (rouge ou bleu). À chaque tour, les agents sont mélangés et jouent deux par deux. Chacun ne connaît que sa couleur et celle de son partenaire. Les changements de couleur se font en même temps, après les rencontres.

On mesure le nombre de parties unanimes, le nombre de tours et la couleur gagnante.

## Étape 1 : Jeu de base

### 1. Les règles

Les deux règles choisies dans le cours 5 (Shoham et Tennenholtz, 1992) :

- **Majorité simple** : l'agent prend la couleur qu'il a le plus souvent rencontrée. Elle devrait bien fonctionner si une couleur domine déjà, mais moins bien si les deux couleurs sont proches de 50/50.
- **Plus forte récompense cumulée** : l'agent choisit la couleur qui lui a rapporté le plus de points. Elle devrait être efficace lorsqu'une couleur rapporte nettement plus que l'autre.

En cas d'égalité, l'agent garde sa couleur.

### 2. Prédictions

On s'attendait à une centaine de tours pour atteindre l'unanimité. Je pense que la couleur majoritaire au départ devrait souvent gagner, sans avantage particulier pour le rouge ou le bleu.

### 3. Résultats

**Commande (depuis `partie2/`) :** `python3 main.py etape1 | tee resultats/etape1.txt`

| Règle | Unanimité | Tours (moy. / méd. / min / max) | Rouge / Bleu | Majorité initiale gagne |
|---|---:|---|---|---|
| Majorité simple | 100/100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82/90 |
| Récompense cumulée | 100/100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82/90 |

Capture d'écran : ![Résultats étape 1](resultats/etape1.png)

### 4. Comparaison avec les prédictions

Les agents se mettent d'accord beaucoup plus vite que prévu : 22,7 tours en moyenne. Une petite majorité au départ suffit souvent à entraîner les autres agents (effet boule de neige).

Le rouge gagne 59 fois et le bleu 41 fois. Les règles restent symétriques, donc aucune couleur n'est favorisée. La majorité de départ gagne 82 fois sur 90, en excluant les 10 départs à égalité.

### 5. Difficultés rencontrées

- **Gains 1/0 :** aucune partie ne convergeait avec la récompense cumulée. Un agent qui perd ne change pas de couleur. On a donc remplacé le 0 par -1.
- **Résultats identiques :** avec +1/-1, les deux règles sont équivalentes. Si `a`, `b`, `c`, `d` représentent les rencontres rouge/rouge, rouge/bleu, bleu/rouge et bleu/bleu, comparer `a - b` et `d - c` revient à comparer `a + c` et `b + d`.

Les tests (`python3 test_regles.py`) vérifient notamment cette équivalence.

## Étape 2 : Nouvelles règles

### 1. Les règles ajoutées

Deux variantes de la majorité simple, absentes du cours :

- **Majorité récente (`recente`)** : mon binôme donne plus de poids aux dernières observations (0,8 à la puissance de leur âge). Les agents devraient s'adapter plus vite, mais peuvent être influencés par le hasard des dernières rencontres.
- **Majorité avec seuil (`seuil`)** : j'ai choisi de faire changer un agent de couleur seulement si au moins 70 % de ses partenaires observés portent l'autre couleur. Par exemple, un agent rouge passe au bleu s'il a rencontré 7 bleus sur 10, mais pas s'il en a rencontré 6. Le but est d'éviter les changements trop rapides, au risque de ralentir la convergence.

### 2. Prédictions

- La majorité récente devrait être la plus rapide, car elle réagit mieux aux changements.
- La majorité avec seuil devrait être plus lente, car les agents hésitent davantage à changer de couleur.
- Les quatre règles devraient converger dans la plupart des parties.

### 3. Résultats

**Protocole :** mêmes paramètres qu'à l'étape 1.

**Commande :** `python3 main.py etape2 | tee resultats/etape2_seuil.txt`

| Règle | Unanimité | Tours (moy. / méd. / min / max) | Rouge / Bleu | Majorité initiale gagne |
|---|---:|---|---|---|
| Majorité simple | 100/100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82/90 |
| Récompense cumulée | 100/100 | 22,7 / 21 / 9 / 44 | 59 / 41 | 82/90 |
| Majorité récente | 100/100 | 16 / 15 / 8 / 32 | 53 / 47 | 84/90 |
| Majorité avec seuil | 100/100 | 28,1 / 26 / 16 / 53 | 58 / 42 | 82/90 |

Capture commune des trois premières règles : ![Résultats étape 2](resultats/etape2_recente.png)

### 4. Comparaison avec les prédictions

Comme prévu, la majorité récente est la plus rapide (16 tours en moyenne) et la majorité avec seuil la plus lente (28,1 tours).

Je pensais que le seuil pourrait empêcher certaines parties de converger, mais les 100 parties atteignent l'unanimité. Les agents prennent simplement plus de temps à se mettre d'accord.

**Bilan :** les quatre règles sont aussi fiables sur les parties testées. C'est surtout la vitesse de convergence qui change selon la règle utilisée.
