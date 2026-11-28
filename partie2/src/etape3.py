"""
Étape 3 : longueur de la mémoire, et gains asymétriques comme dans le jeu cinéma / concert du cours 4.
"""

from src.jeu import COULEURS, jouer_partie
from src.regles import recompense_cumulee

LONGUEURS_MEMOIRE = [1, 2, 3, 5, 10, 15]
PART_BLEU = 0.6


def jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines, regles_agents=None):
    """
    Joue une partie par graine (0 à nb_graines - 1), comme main.py aux étapes 1 et 2
    """
    return [jouer_partie(regle, nb_agents, longueur_memoire, tours_max, graine, regles_agents)
            for graine in range(nb_graines)]


def gain_asymetrique(ma_couleur, couleur_partenaire, preferee):
    """
    -1 si les couleurs diffèrent ; si elles sont égales, 3 pour sa couleur préférée, 2 pour l'autre
    """
    if ma_couleur != couleur_partenaire:
        return -1
    return 3 if ma_couleur == preferee else 2


def recompense_preferee(preferee):
    """
    Plus forte récompense cumulée d'un agent qui préfère la couleur preferee (gain asymétrique)
    """
    # shortcut: copie de recompense_cumulee avec un autre gain, pour ne pas toucher src/regles.py modifié en parallèle ;
    # à fusionner en ajoutant un paramètre de gain à recompense_cumulee une fois le travail sur regles.py terminé
    def regle(couleur, memoire):
        totaux = {c: 0 for c in COULEURS}
        for ma_couleur, partenaire in memoire:
            totaux[ma_couleur] += gain_asymetrique(ma_couleur, partenaire, preferee)

        if totaux["rouge"] == totaux["bleu"]:
            return couleur
        return max(totaux, key=lambda c: totaux[c])

    return regle


def preferences(nb_agents, part_bleu):
    """
    Couleur préférée de chaque agent : les round(part_bleu * nb_agents) premiers préfèrent bleu, les autres rouge.
    Le type est fixé pour la partie et indépendant de la couleur de départ, tirée au hasard pour chaque agent
    """
    nb_bleu = round(part_bleu * nb_agents)
    return ["bleu"] * nb_bleu + ["rouge"] * (nb_agents - nb_bleu)


def jouer_parties_gains(regle, nb_agents, longueur_memoire, tours_max, nb_graines, part_bleu):
    """
    Parties avec gains asymétriques. Seule la récompense cumulée utilise le gain :
    les autres règles ne regardent que les couleurs des partenaires et jouent comme avant
    """
    regles_agents = None
    if regle is recompense_cumulee:
        regles_agents = [recompense_preferee(p) for p in preferences(nb_agents, part_bleu)]
    return jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines, regles_agents)
