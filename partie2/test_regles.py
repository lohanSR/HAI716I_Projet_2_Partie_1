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

print("OK")
