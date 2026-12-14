"""Programme principal : le même scénario sur SQLite ou sur PostgreSQL.

Usage : uv run bibliotheque sqlite
        uv run bibliotheque postgres   (adresse dans la variable BIBLIOTHEQUE_POSTGRES)
"""

import os
import sqlite3
import sys
from typing import Protocol

import psycopg

from tp13_bibliotheque.erreurs import BibliothequeError
from tp13_bibliotheque.modeles import Emprunt, Livre
from tp13_bibliotheque.stockage_postgres import Catalogue as CataloguePostgres
from tp13_bibliotheque.stockage_sqlite import Catalogue as CatalogueSQLite

VARIABLE_ADRESSE = "BIBLIOTHEQUE_POSTGRES"


class CatalogueType(Protocol):
    """Ce que le programme principal attend d'un catalogue, quel que soit le stockage."""

    def creer_tables(self) -> None: ...
    def ajouter_livre(self, titre: str, auteur: str) -> Livre: ...
    def chercher_livres(self, texte: str) -> list[Livre]: ...
    def emprunter(self, identifiant: int, matricule: str, jour: str) -> None: ...
    def rendre(self, identifiant: int, jour: str) -> None: ...
    def livres_empruntes(self) -> list[tuple[Livre, Emprunt]]: ...
    def compter_emprunts_par_auteur(self) -> dict[str, int]: ...


def scenario(catalogue: CatalogueType) -> None:
    """Joue une petite histoire d'emprunts et affiche ce qui se passe."""
    catalogue.creer_tables()
    cle = catalogue.ajouter_livre("Les Soleils des indépendances", "Ahmadou Kourouma")
    petit = catalogue.ajouter_livre("Le Petit Prince", "Antoine de Saint-Exupéry")
    catalogue.ajouter_livre("Allah n'est pas obligé", "Ahmadou Kourouma")
    print(
        "Livres de Kourouma :",
        [livre.titre for livre in catalogue.chercher_livres("kourouma")],
    )

    catalogue.emprunter(cle.identifiant, "UIN-2024-0137", "2026-12-01")
    catalogue.emprunter(petit.identifiant, "UIN-2024-0092", "2026-12-02")
    try:
        catalogue.emprunter(cle.identifiant, "UIN-2024-0021", "2026-12-03")
    except BibliothequeError as erreur:
        print("Emprunt refusé :", erreur)

    for livre, emprunt in catalogue.livres_empruntes():
        print(
            f"En cours : {livre.titre} -> {emprunt.matricule} depuis {emprunt.date_emprunt}"
        )

    catalogue.rendre(cle.identifiant, "2026-12-10")
    catalogue.emprunter(cle.identifiant, "UIN-2024-0021", "2026-12-11")
    print("Emprunts par auteur :", catalogue.compter_emprunts_par_auteur())


def main() -> None:
    """Choisit le stockage d'après l'argument de la ligne de commande."""
    choix = sys.argv[1] if len(sys.argv) > 1 else "sqlite"
    try:
        if choix == "sqlite":
            with sqlite3.connect(":memory:") as connexion:
                scenario(CatalogueSQLite(connexion))
        elif choix == "postgres":
            adresse = os.environ.get(VARIABLE_ADRESSE)
            if adresse is None:
                print(
                    f"La variable d'environnement {VARIABLE_ADRESSE} n'est pas définie."
                )
                sys.exit(1)
            with psycopg.connect(adresse) as connexion:
                scenario(CataloguePostgres(connexion))
        else:
            print("Usage : uv run bibliotheque [sqlite|postgres]")
            sys.exit(2)
    except psycopg.OperationalError as erreur:
        print(f"Connexion à PostgreSQL impossible : {erreur}")
        sys.exit(1)


if __name__ == "__main__":
    main()
