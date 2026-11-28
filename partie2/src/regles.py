"""
Règles de mise à jour : regle(couleur_actuelle, memoire) -> nouvelle couleur.
memoire contient les derniers tours de l'agent, sous la forme (sa couleur, couleur du partenaire).
"""

from src.jeu import COULEURS, gain, plus_frequente


def majorite_simple(couleur, memoire):
    """
    Prend la couleur vue le plus souvent chez ses partenaires. En cas d'égalité, garde la sienne
    """
    return plus_frequente([partenaire for _, partenaire in memoire], couleur)


def recompense_cumulee(couleur, memoire):
    """
    Prend la couleur qui a le plus rapporté (somme des gains quand l'agent la portait).
    En cas d'égalité, garde la sienne
    """
    totaux = {c: 0 for c in COULEURS}
    for ma_couleur, partenaire in memoire:
        totaux[ma_couleur] += gain(ma_couleur, partenaire)

    if totaux["rouge"] == totaux["bleu"]:
        return couleur
    return max(totaux, key=lambda c: totaux[c])


OUBLI = 0.8


def majorite_recente(couleur, memoire):
    """
    Comme la majorité simple, mais un partenaire vu il y a k tours compte OUBLI ** k
    (le dernier compte 1). En cas d'égalité, garde la sienne
    """
    poids = {c: 0.0 for c in COULEURS}
    for age, (_, partenaire) in enumerate(reversed(memoire)):
        poids[partenaire] += OUBLI ** age

    if poids["rouge"] == poids["bleu"]:
        return couleur
    return max(poids, key=lambda couleur: poids[couleur])

SEUIL = 0.7

def majorite_seuil(couleur, memoire):
    """
    Change de couleur si au moins SEUIL des partenaires observés portent l'autre couleur.
    Sinon, garde la sienne
    """
    if len(memoire) == 0:
        return couleur

    partenaires = [partenaire for _, partenaire in memoire]
    autre_couleur = "bleu" if couleur == "rouge" else "rouge"

    if partenaires.count(autre_couleur) / len(partenaires) >= SEUIL:
        return autre_couleur
    return couleur


REGLES = {
    "majorite": majorite_simple,
    "recompense": recompense_cumulee,
    "recente": majorite_recente,
    "seuil": majorite_seuil
}
