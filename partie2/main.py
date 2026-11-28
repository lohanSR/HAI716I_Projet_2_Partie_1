import argparse
from statistics import mean, median

from src.jeu import jouer_partie
from src.regles import REGLES
from src.etape3 import LONGUEURS_MEMOIRE, PART_BLEU, jouer_parties, jouer_parties_gains, preferences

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
SOUS_COMMANDES_ETAPE3 = ["etape3_memoire", "etape3_gains"]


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
    arguments = parser.parse_args()

    if not 0 <= arguments.part_bleu <= 1:
        parser.error("--part-bleu doit être compris entre 0 et 1")

    if arguments.etape == "etape3_memoire":
        etape3_memoire(arguments)
        return
    if arguments.etape == "etape3_gains":
        etape3_gains(arguments)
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
