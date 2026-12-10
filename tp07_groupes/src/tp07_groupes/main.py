"""Programme principal : groupes du projet intégrateur et calendrier des jalons."""

import sys
from datetime import date

from tp07_groupes.calendrier import dates_des_jalons, jour_de_la_semaine, jours_restants
from tp07_groupes.tirage import equilibrer, former_groupes

TAILLE_PAR_DEFAUT = 3
LANCEMENT = date(2026, 12, 14)

ETUDIANTS = [
    "Adam Moussa Salima",
    "Issoufou Mamane Falmata",
    "Mahamadou Bizo Hassana",
    "Moctar Saley Maïchatou",
    "Moussa Daouda Chamsiya",
    "Zakara Karidio Roukayatou",
    "Abdou Issakou Mohamed",
    "Amadou Bouzou Laminou",
    "Midou Hima Moustapha",
    "Oumarou Ali Aboubakr",
    "Zakou Mounkaïla Khaled",
    "Djibril Tegama Mohamed",
    "Abarchi Salifou Ousmane",
    "Mourtala Agali Abdoulaye",
]


def lire_taille() -> int:
    """Lit la taille des groupes dans la ligne de commande (3 par défaut)."""
    if len(sys.argv) < 2:
        return TAILLE_PAR_DEFAUT
    try:
        taille = int(sys.argv[1])
    except ValueError:
        taille = 0
    if taille < 1:
        print(f"Taille invalide, on garde {TAILLE_PAR_DEFAUT}.")
        return TAILLE_PAR_DEFAUT
    return taille


def main() -> None:
    """Forme les groupes, puis affiche le calendrier des jalons."""
    groupes = equilibrer(former_groupes(ETUDIANTS, lire_taille()))

    print("Groupes du projet intégrateur")
    for numero, groupe in enumerate(groupes, start=1):
        print(f"  Groupe {numero} : {', '.join(groupe)}")

    aujourdhui = date.today()
    print()
    print("Calendrier des jalons")
    for nom, jour in dates_des_jalons(LANCEMENT).items():
        restants = jours_restants(jour, aujourdhui)
        print(
            f"  {nom:<11}{jour_de_la_semaine(jour):<10}{jour:%d/%m/%Y}"
            f"  (dans {restants} jours)"
        )


if __name__ == "__main__":
    main()
