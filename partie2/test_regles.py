"""Vérifications rapides des règles : python3 test_regles.py (ne lance aucune simulation complète)"""

from src.regles import majorite_simple, recompense_cumulee, majorite_recente, majorite_seuil

# Majorité simple : couleur la plus vue chez les partenaires, égalité -> on garde la sienne
assert majorite_simple("rouge", [("rouge", "bleu"), ("rouge", "bleu"), ("bleu", "rouge")]) == "bleu"
assert majorite_simple("rouge", [("rouge", "bleu"), ("bleu", "rouge")]) == "rouge"
assert majorite_simple("bleu", []) == "bleu"

# Récompense cumulée : rouge -1 (perdu), bleu 0 (jamais porté) -> bleu
assert recompense_cumulee("rouge", [("rouge", "bleu")]) == "bleu"
# rouge +1 -1 +1 = +1, bleu +1 = +1 -> égalité, on garde
assert recompense_cumulee("bleu", [("rouge", "rouge"), ("rouge", "bleu"), ("rouge", "rouge"), ("bleu", "bleu")]) == "bleu"
assert recompense_cumulee("bleu", [("rouge", "rouge"), ("bleu", "rouge")]) == "rouge"

# Majorité récente : partenaires du plus ancien au plus récent bleu, bleu, bleu, rouge, rouge.
# Majorité simple -> bleu (3 contre 2) ; récente -> rouge (1 + 0,8 = 1,8 contre 0,64 + 0,512 + 0,4096 = 1,56)
memoire = [("rouge", "bleu")] * 3 + [("rouge", "rouge")] * 2
assert majorite_simple("rouge", memoire) == "bleu"
assert majorite_recente("bleu", memoire) == "rouge"
assert majorite_recente("bleu", []) == "bleu"
assert majorite_recente("rouge", [("rouge", "bleu")]) == "bleu"

# Avec le gain +1/-1, les deux règles sont identiques : comparer (a-b) et (d-c) revient à comparer (a+c) et (b+d).
# Test exhaustif sur toutes les mémoires de longueur 0 à 5 et les deux couleurs actuelles
from itertools import product
from src.jeu import COULEURS

tours_possibles = list(product(COULEURS, repeat=2))
for longueur in range(6):
    for memoire in product(tours_possibles, repeat=longueur):
        for couleur in COULEURS:
            assert majorite_simple(couleur, list(memoire)) == recompense_cumulee(couleur, list(memoire)), (couleur, memoire)

# Majorité avec seuil : 60 % -> on garde, 70 % ou plus -> on change
assert majorite_seuil("rouge", [("rouge", "bleu")] * 6 + [("rouge", "rouge")] * 4) == "rouge"
assert majorite_seuil("rouge", [("rouge", "bleu")] * 7 + [("rouge", "rouge")] * 3) == "bleu"
assert majorite_seuil("bleu", [("bleu", "rouge")] * 8 + [("bleu", "bleu")] * 2) == "rouge"
assert majorite_seuil("bleu", []) == "bleu"

# Étape 3, gains asymétriques : -1 si couleurs différentes, 3 pour sa couleur préférée, 2 pour l'autre
from src.etape3 import gain_asymetrique, recompense_preferee, preferences

assert gain_asymetrique("bleu", "bleu", "bleu") == 3
assert gain_asymetrique("rouge", "rouge", "bleu") == 2
assert gain_asymetrique("rouge", "bleu", "bleu") == -1
assert gain_asymetrique("bleu", "rouge", "bleu") == -1

# Agent qui préfère bleu, partenaires : 3 bleus (il portait bleu), 4 rouges (il portait rouge).
# Majorité simple -> rouge (4 contre 3) ; récompense asymétrique -> bleu (3 x 3 = 9 contre 4 x 2 = 8)
memoire = [("bleu", "bleu")] * 3 + [("rouge", "rouge")] * 4
assert majorite_simple("rouge", memoire) == "rouge"
assert recompense_preferee("bleu")("rouge", memoire) == "bleu"
assert recompense_preferee("rouge")("bleu", memoire) == "rouge"

assert preferences(100, 0.6).count("bleu") == 60
assert preferences(10, 0.0) == ["rouge"] * 10

# Étape 3, têtus : ils ne changent jamais
import random
from src.etape3 import garder, nombre_tetus, jouer_parties_tetus, voisins_grille, apparier_voisins

assert garder("bleu", [("bleu", "rouge")] * 10) == "bleu"
assert nombre_tetus(100, 0.05) == 5
# Que des têtus : tous rouges dès le départ, donc unanimes au tour 0
assert jouer_parties_tetus(majorite_simple, 10, 10, 50, 1, 1.0, "rouge") == [(0, "rouge", "rouge")]

# Des têtus de couleurs opposées : unanimité impossible.
assert jouer_parties_tetus(majorite_simple, 10, 10, 50, 1, 1.0) == [(None, None, "bleu")]

# Étape 3, voisinage : grille torique 3 × 3, l'agent 0 (ligne 0, colonne 0) a pour voisins 6 (haut), 3 (bas), 2 (gauche), 1 (droite)
assert voisins_grille(9)[0] == [6, 3, 2, 1]
voisins = voisins_grille(100)
assert all(len(v) == 4 for v in voisins)
assert all(a in voisins[b] for a in range(100) for b in voisins[a])

# Chaque paire relie deux voisins, et aucun agent ne joue deux fois dans le même tour
paires = apparier_voisins(voisins)(random.Random(0))
agents = [agent for paire in paires for agent in paire]
assert all(b in voisins[a] for a, b in paires)
assert len(agents) == len(set(agents))

# Aucun agent laissé seul n'a de voisin encore libre
non_joueurs = set(range(100)) - set(agents)
assert all(not non_joueurs.intersection(voisins[a]) for a in non_joueurs)

# Un agent sans partenaire ne doit ni changer de couleur ni recevoir d'observation
from src.jeu import jouer_partie

def ne_doit_pas_jouer(couleur, memoire):
    raise AssertionError("agent sans partenaire")

assert jouer_partie(ne_doit_pas_jouer, 4, 10, 1, 0, apparier=lambda alea: [],
                    depart=lambda couleurs: ["rouge", "bleu", "rouge", "bleu"]) == (None, None, None)

# Sans têtus, on retrouve le jeu de base
assert jouer_parties_tetus(majorite_simple, 10, 10, 50, 5, 0) == [
    jouer_partie(majorite_simple, 10, 10, 50, graine) for graine in range(5)]

print("OK")
