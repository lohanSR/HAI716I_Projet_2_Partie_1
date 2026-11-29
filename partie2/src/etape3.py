"""
Étape 3 : longueur de la mémoire, gains asymétriques comme dans le jeu cinéma / concert du cours 4,
têtus et voisinage sur une grille.
"""

from math import isqrt

from src.jeu import COULEURS, jouer_partie
from src.regles import recompense_cumulee

LONGUEURS_MEMOIRE = [1, 2, 3, 5, 10, 15]
PART_BLEU = 0.6
PARTS_TETUS = [0.02, 0.05, 0.1, 0.2]


def jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines, **options):
    """
    Joue une partie par graine (0 à nb_graines - 1), comme main.py aux étapes 1 et 2.
    options : regles_agents, depart, apparier, nb_tetus (voir jouer_partie)
    """
    return [jouer_partie(regle, nb_agents, longueur_memoire, tours_max, graine, **options)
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
    return jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines, regles_agents=regles_agents)


def garder(couleur, memoire):
    """
    Règle des têtus : ne change jamais de couleur
    """
    return couleur


def nombre_tetus(nb_agents, part_tetus):
    return round(part_tetus * nb_agents)


def jouer_parties_tetus(regle, nb_agents, longueur_memoire, tours_max, nb_graines, part_tetus, couleur_tetus=None):
    """
    Parties avec têtus : les premiers agents gardent leur couleur de départ.
    Si couleur_tetus est donnée, tous les têtus commencent avec cette couleur.
    Les autres suivent regle.
    """
    nb_tetus = nombre_tetus(nb_agents, part_tetus)
    regles_agents = [garder] * nb_tetus + [regle] * (nb_agents - nb_tetus)

    def depart(couleurs):
        return [couleur_tetus] * nb_tetus + couleurs[nb_tetus:]

    return jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines,
                         regles_agents=regles_agents, depart=depart if couleur_tetus else None, nb_tetus=nb_tetus)


def voisins_grille(nb_agents):
    """
    Voisins de chaque agent sur une grille torique côté × côté (haut, bas, gauche, droite, les bords se rejoignent).
    L'agent i est à la ligne i // côté, colonne i % côté
    """
    cote = isqrt(nb_agents)
    if cote * cote != nb_agents:
        raise ValueError("le nombre d'agents doit être un carré (100 = grille 10 × 10)")

    voisins = []
    for i in range(nb_agents):
        ligne, colonne = divmod(i, cote)
        autour = [((ligne - 1) % cote) * cote + colonne, ((ligne + 1) % cote) * cote + colonne,
                  ligne * cote + (colonne - 1) % cote, ligne * cote + (colonne + 1) % cote] 
        voisins.append([j for j in dict.fromkeys(autour) if j != i]) # Supprime les doublons et l'agent lui-même
    return voisins


def apparier_voisins(voisins):
    """
    Appariement sur la grille : les agents sont pris dans un ordre au hasard ; chacun, s'il est encore libre,
    est apparié à un de ses voisins libres tiré au hasard. Un agent sans voisin libre ne joue pas ce tour
    """
    def apparier(alea):
        ordre = list(range(len(voisins)))
        alea.shuffle(ordre)
        libres = [True] * len(voisins)
        paires = []
        for a in ordre:
            if not libres[a]:
                continue
            candidats = [b for b in voisins[a] if libres[b]]
            if candidats:
                b = alea.choice(candidats)
                libres[a] = libres[b] = False
                paires.append((a, b))
        return paires

    return apparier


def jouer_parties_voisinage(regle, nb_agents, longueur_memoire, tours_max, nb_graines):
    """
    Parties sur une grille torique : chaque agent ne peut jouer qu'avec un de ses 4 voisins
    """
    apparier = apparier_voisins(voisins_grille(nb_agents))
    return jouer_parties(regle, nb_agents, longueur_memoire, tours_max, nb_graines, apparier=apparier)
