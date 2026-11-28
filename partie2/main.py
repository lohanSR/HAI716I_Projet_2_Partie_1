import argparse
from statistics import mean, median

from src.jeu import jouer_partie
from src.regles import REGLES

NB_AGENTS = 100
LONGUEUR_MEMOIRE = 10
TOURS_MAX = 1000
NB_GRAINES = 100

# Règles comparées à chaque étape
ETAPES = {
    "etape1": ["majorite", "recompense"],
    "etape2": ["majorite", "recompense", "recente", "seuil"],
}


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


def main():

    parser = argparse.ArgumentParser(description="Jeu du tee-shirt")
    parser.add_argument("etape", choices=ETAPES.keys(), help="règles à comparer")
    parser.add_argument("--agents", type=int, default=NB_AGENTS, help=f"taille de la population (défaut : {NB_AGENTS})")
    parser.add_argument("--memoire", type=int, default=LONGUEUR_MEMOIRE, help=f"nombre de tours mémorisés (défaut : {LONGUEUR_MEMOIRE})")
    parser.add_argument("--tours-max", type=int, default=TOURS_MAX, help=f"tours avant d'abandonner une partie (défaut : {TOURS_MAX})")
    parser.add_argument("--graines", type=int, default=NB_GRAINES, help=f"nombre de parties, graines 0 à n-1 (défaut : {NB_GRAINES})")
    arguments = parser.parse_args()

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
