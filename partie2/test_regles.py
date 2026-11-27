"""Vérifications rapides des règles : python3 test_regles.py (ne lance aucune simulation complète)"""

from src.regles import majorite_simple, recompense_cumulee

# Majorité simple : couleur la plus vue chez les partenaires, égalité -> on garde la sienne
assert majorite_simple("rouge", [("rouge", "bleu"), ("rouge", "bleu"), ("bleu", "rouge")]) == "bleu"
assert majorite_simple("rouge", [("rouge", "bleu"), ("bleu", "rouge")]) == "rouge"
assert majorite_simple("bleu", []) == "bleu"

# Récompense cumulée : rouge -1 (perdu), bleu 0 (jamais porté) -> bleu
assert recompense_cumulee("rouge", [("rouge", "bleu")]) == "bleu"
# rouge +1 -1 +1 = +1, bleu +1 = +1 -> égalité, on garde
assert recompense_cumulee("bleu", [("rouge", "rouge"), ("rouge", "bleu"), ("rouge", "rouge"), ("bleu", "bleu")]) == "bleu"
assert recompense_cumulee("bleu", [("rouge", "rouge"), ("bleu", "rouge")]) == "rouge"

# Avec le gain +1/-1, les deux règles sont identiques : comparer (a-b) et (d-c) revient à comparer (a+c) et (b+d).
# Test exhaustif sur toutes les mémoires de longueur 0 à 5 et les deux couleurs actuelles
from itertools import product
from src.jeu import COULEURS

tours_possibles = list(product(COULEURS, repeat=2))
for longueur in range(6):
    for memoire in product(tours_possibles, repeat=longueur):
        for couleur in COULEURS:
            assert majorite_simple(couleur, list(memoire)) == recompense_cumulee(couleur, list(memoire)), (couleur, memoire)

print("OK")
