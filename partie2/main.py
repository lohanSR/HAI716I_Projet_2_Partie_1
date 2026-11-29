import argparse
from math import isqrt
from statistics import mean, median

from src.jeu import jouer_partie
from src.regles import REGLES
from src.etape3 import (LONGUEURS_MEMOIRE, PART_BLEU, PARTS_TETUS, jouer_parties, jouer_parties_gains,
                        preferences, nombre_tetus, jouer_parties_tetus, jouer_parties_voisinage)

NB_AGENTS = 100
LONGUEUR_MEMOIRE = 10
TOURS_MAX = 1000
NB_GRAINES = 100

# Règles comparées à chaque étape
ETAPES = {
    "etape1": ["majorite", "recompense"],
    "etape2": ["majorite", "recompense", "recente", "seuil"],
}

# Modifications du jeu (étape 3) : toutes les règles de REGLES sont testées
SOUS_COMMANDES_ETAPE3 = ["etape3_memoire", "etape3_gains", "etape3_tetus", "etape3_voisinage"]


def afficher_mesures(nom, parties):

    tours = [t for t, _, _ in parties if t is not None]
    gagnants = [g for _, g, _ in parties if g is not None]
    # Parties unanimes avec une couleur majoritaire au départ (départs à égalité exclus)
    avec_majorite = [(g, m) for _, g, m in parties if g is not None and m is not None]
    egalites_exclues = len(gagnants) - len(avec_majorite)
    majorite_gagne = sum(1 for g, m in avec_majorite if g == m)

    print(f"Règle : {nom}")
    print(f"Parties unanimes : {len(tours)} / {len(parties)}")
    if tours:
        print(f"Tours pour l'unanimité : moyenne {mean(tours):.1f}, médiane {median(tours)}, "
              f"min {min(tours)}, max {max(tours)}")
    print(f"Couleur gagnante : rouge {gagnants.count('rouge')}, bleu {gagnants.count('bleu')}")
    print(f"La couleur majoritaire au départ gagne : {majorite_gagne} / {len(avec_majorite)} "
          f"(départs à égalité exclus : {egalites_exclues})")
    print()


def etape3_memoire(arguments):

    longueurs = ", ".join(str(longueur) for longueur in arguments.longueurs)
    print(f"Étape : etape3_memoire, agents : {arguments.agents}, longueurs de mémoire : {longueurs}, "
          f"tours max : {arguments.tours_max}, graines : 0 à {arguments.graines - 1}")
    print()

    for nom in REGLES:
        for longueur in arguments.longueurs:
            parties = jouer_parties(REGLES[nom], arguments.agents, longueur, arguments.tours_max, arguments.graines)
            afficher_mesures(f"{nom}, mémoire {longueur}", parties)


def etape3_gains(arguments):

    types = preferences(arguments.agents, arguments.part_bleu)
    nb_bleu, nb_rouge = types.count("bleu"), types.count("rouge")
    if nb_bleu == nb_rouge:
        types_texte = f"autant de chaque type ({nb_bleu} agents)"
    else:
        majorite, minorite = ("bleu", "rouge") if nb_bleu > nb_rouge else ("rouge", "bleu")
        types_texte = (f"préférée par la majorité : {majorite} ({max(nb_bleu, nb_rouge)} agents), "
                       f"par la minorité : {minorite} ({min(nb_bleu, nb_rouge)} agents)")

    print(f"Étape : etape3_gains, agents : {arguments.agents}, mémoire : {arguments.memoire}, "
          f"tours max : {arguments.tours_max}, graines : 0 à {arguments.graines - 1}")
    print("Gain : -1 si couleurs différentes, sinon 3 pour sa couleur préférée et 2 pour l'autre")
    print(f"Couleur {types_texte}")
    print()

    for nom in REGLES:
        parties = jouer_parties_gains(REGLES[nom], arguments.agents, arguments.memoire, arguments.tours_max,
                                      arguments.graines, arguments.part_bleu)
        afficher_mesures(nom, parties)


def etape3_tetus(arguments):

    parts = ", ".join(f"{100 * part:g} %" for part in arguments.parts_tetus)
    print(f"Étape : etape3_tetus, agents : {arguments.agents}, mémoire : {arguments.memoire}, "
          f"tours max : {arguments.tours_max}, graines : 0 à {arguments.graines - 1}")
    couleur = arguments.couleur_tetus or "leur couleur tirée au hasard"
    print(f"Têtus : {parts} des agents, gardent {couleur} pendant toute la partie")
    print()

    for nom in REGLES:
        for part in arguments.parts_tetus:
            parties = jouer_parties_tetus(REGLES[nom], arguments.agents, arguments.memoire, arguments.tours_max,
                                          arguments.graines, part, arguments.couleur_tetus)
            afficher_mesures(f"{nom}, têtus {100 * part:g} % ({nombre_tetus(arguments.agents, part)} agents)", parties)


def etape3_voisinage(arguments):

    cote = isqrt(arguments.agents)
    print(f"Étape : etape3_voisinage, agents : {arguments.agents}, mémoire : {arguments.memoire}, "
          f"tours max : {arguments.tours_max}, graines : 0 à {arguments.graines - 1}")
    print(f"Grille torique {cote} × {cote}, 4 voisins (haut, bas, gauche, droite) ; "
          f"un agent sans voisin libre ne joue pas le tour")
    print()

    for nom in REGLES:
        parties = jouer_parties_voisinage(REGLES[nom], arguments.agents, arguments.memoire, arguments.tours_max,
                                          arguments.graines)
        afficher_mesures(nom, parties)


def main():

    parser = argparse.ArgumentParser(description="Jeu du tee-shirt")
    parser.add_argument("etape", choices=list(ETAPES) + SOUS_COMMANDES_ETAPE3,
                        help="règles à comparer (etape1, etape2) ou modification de l'étape 3")
    parser.add_argument("--agents", type=int, default=NB_AGENTS, help=f"taille de la population (défaut : {NB_AGENTS})")
    parser.add_argument("--memoire", type=int, default=LONGUEUR_MEMOIRE, help=f"nombre de tours mémorisés (défaut : {LONGUEUR_MEMOIRE})")
    parser.add_argument("--tours-max", type=int, default=TOURS_MAX, help=f"tours avant d'abandonner une partie (défaut : {TOURS_MAX})")
    parser.add_argument("--graines", type=int, default=NB_GRAINES, help=f"nombre de parties, graines 0 à n-1 (défaut : {NB_GRAINES})")
    parser.add_argument("--longueurs", type=int, nargs="+", default=LONGUEURS_MEMOIRE,
                        help=f"etape3_memoire : longueurs de mémoire testées (défaut : {' '.join(map(str, LONGUEURS_MEMOIRE))})")
    parser.add_argument("--part-bleu", type=float, default=PART_BLEU,
                        help=f"etape3_gains : part des agents qui préfèrent bleu (défaut : {PART_BLEU})")
    parser.add_argument("--parts-tetus", type=float, nargs="+", default=PARTS_TETUS,
                        help=f"etape3_tetus : parts de têtus testées (défaut : {' '.join(map(str, PARTS_TETUS))})")
    parser.add_argument("--couleur-tetus", choices=["rouge", "bleu"],
                        help="etape3_tetus : impose une même couleur aux têtus (défaut : couleur aléatoire)")
    arguments = parser.parse_args()

    if arguments.agents < 2 or arguments.agents % 2 != 0:
        parser.error("--agents doit être un entier pair supérieur ou égal à 2")
    if arguments.memoire < 1 or arguments.graines < 1 or arguments.tours_max < 0:
        parser.error("mémoire et graines doivent être positives, tours-max positif ou nul")
    if not all(longueur >= 1 for longueur in arguments.longueurs):
        parser.error("--longueurs : chaque longueur doit être positive")
    if not 0 <= arguments.part_bleu <= 1:
        parser.error("--part-bleu doit être compris entre 0 et 1")
    if not all(0 <= part <= 1 for part in arguments.parts_tetus):
        parser.error("--parts-tetus : chaque part doit être comprise entre 0 et 1")
    if arguments.etape == "etape3_voisinage" and isqrt(arguments.agents) ** 2 != arguments.agents:
        parser.error("etape3_voisinage : --agents doit être un carré (100 = grille 10 × 10)")

    if arguments.etape == "etape3_memoire":
        etape3_memoire(arguments)
        return
    if arguments.etape == "etape3_gains":
        etape3_gains(arguments)
        return
    if arguments.etape == "etape3_tetus":
        etape3_tetus(arguments)
        return
    if arguments.etape == "etape3_voisinage":
        etape3_voisinage(arguments)
        return

    print(f"Étape : {arguments.etape}, agents : {arguments.agents}, mémoire : {arguments.memoire}, "
          f"tours max : {arguments.tours_max}, graines : 0 à {arguments.graines - 1}")
    print()

    # Les mêmes graines pour chaque règle : toutes partent des mêmes couleurs initiales
    for nom in ETAPES[arguments.etape]:
        parties = [jouer_partie(REGLES[nom], arguments.agents, arguments.memoire, arguments.tours_max, graine)
                   for graine in range(arguments.graines)]
        afficher_mesures(nom, parties)


if __name__ == "__main__":
    main()
