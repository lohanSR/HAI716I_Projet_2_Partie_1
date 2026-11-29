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


def paires_au_hasard(alea, nb_agents):
    """
    Paires au hasard : on mélange puis on prend les agents deux par deux
    """
    ordre = list(range(nb_agents))
    alea.shuffle(ordre)
    return list(zip(ordre[0::2], ordre[1::2]))


def jouer_partie(regle, nb_agents, longueur_memoire, tours_max, graine, regles_agents=None, depart=None, apparier=None, nb_tetus=0):
    """
    Joue une partie du jeu du tee-shirt où tous les agents suivent la même règle.
    Options de l'étape 3 :
    - regles_agents : une règle par agent, à la place de regle (gain propre à chaque agent, têtus) ;
    - depart : fonction qui modifie les couleurs de départ tirées au hasard (têtus) ;
    - apparier : fonction alea -> liste de paires, à la place des paires au hasard (voisinage).
    - nb_tetus : nombre des premiers agents qui ne changent jamais de couleur.
    Chaque agent mémorise ses longueur_memoire derniers tours sous la forme (sa couleur, couleur du partenaire).
    Renvoie (nombre de tours, couleur gagnante, couleur majoritaire au départ).
    Nombre de tours et couleur gagnante valent None si la population n'est pas unanime après tours_max tours.
    """
    regles_agents = regles_agents or [regle] * nb_agents
    alea = random.Random(graine)

    couleurs = [alea.choice(COULEURS) for _ in range(nb_agents)]
    if depart:
        couleurs = depart(couleurs)
    memoires = [deque(maxlen=longueur_memoire) for _ in range(nb_agents)]
    majorite_initiale = plus_frequente(couleurs)

    # Des têtus de couleurs opposées rendent l'unanimité impossible.
    if len(set(couleurs[:nb_tetus])) > 1:
        return None, None, majorite_initiale

    tour = 0
    while len(set(couleurs)) > 1:
        if tour == tours_max:
            return None, None, majorite_initiale

        paires = apparier(alea) if apparier else paires_au_hasard(alea, nb_agents)
        for a, b in paires:
            memoires[a].append((couleurs[a], couleurs[b]))
            memoires[b].append((couleurs[b], couleurs[a]))

        # Les agents qui ont joué changent de couleur en même temps, après le tour ; les autres gardent la leur
        joueurs = {agent for paire in paires for agent in paire}
        couleurs = [regles_agents[i](couleurs[i], memoires[i]) if i in joueurs else couleurs[i]
                    for i in range(nb_agents)]
        tour += 1

    return tour, couleurs[0], majorite_initiale
