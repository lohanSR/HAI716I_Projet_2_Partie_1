import random
from collections import deque

COULEURS = ("rouge", "bleu")


def gain(ma_couleur, couleur_partenaire):
    """
    +1 si les deux portent la même couleur, -1 sinon
    """
    return 1 if ma_couleur == couleur_partenaire else -1


def plus_frequente(couleurs, defaut=None):
    """
    Renvoie la couleur la plus fréquente de la liste, ou defaut en cas d'égalité
    """
    rouges = couleurs.count("rouge")
    bleus = couleurs.count("bleu")

    if rouges > bleus:
        return "rouge"
    if bleus > rouges:
        return "bleu"
    return defaut


def jouer_partie(regle, nb_agents, longueur_memoire, tours_max, graine, regles_agents=None):
    """
    Joue une partie du jeu du tee-shirt où tous les agents suivent la même règle.
    regles_agents (étape 3) : une règle par agent, à la place de regle, pour un gain propre à chaque agent.
    Chaque agent mémorise ses longueur_memoire derniers tours sous la forme (sa couleur, couleur du partenaire).
    Renvoie (nombre de tours, couleur gagnante, couleur majoritaire au départ).
    Nombre de tours et couleur gagnante valent None si la population n'est pas unanime après tours_max tours.
    """
    regles_agents = regles_agents or [regle] * nb_agents
    alea = random.Random(graine)

    couleurs = [alea.choice(COULEURS) for _ in range(nb_agents)]
    memoires = [deque(maxlen=longueur_memoire) for _ in range(nb_agents)]
    majorite_initiale = plus_frequente(couleurs)

    tour = 0
    while len(set(couleurs)) > 1:
        if tour == tours_max:
            return None, None, majorite_initiale

        # Paires au hasard : on mélange puis on prend les agents deux par deux
        ordre = list(range(nb_agents))
        alea.shuffle(ordre)
        for a, b in zip(ordre[0::2], ordre[1::2]):
            memoires[a].append((couleurs[a], couleurs[b]))
            memoires[b].append((couleurs[b], couleurs[a]))

        # Tous les agents changent de couleur en même temps, après le tour
        couleurs = [regles_agents[i](couleurs[i], memoires[i]) for i in range(nb_agents)]
        tour += 1

    return tour, couleurs[0], majorite_initiale
