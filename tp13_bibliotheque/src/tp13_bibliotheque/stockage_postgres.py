"""Le catalogue de la bibliothèque dans une base PostgreSQL (schéma bibliotheque)."""

import psycopg
from psycopg import errors

from tp13_bibliotheque.erreurs import (
    BibliothequeError,
    EmpruntInconnuError,
    LivreInconnuError,
    LivreIndisponibleError,
)
from tp13_bibliotheque.modeles import Emprunt, Livre

SCHEMA = [
    "CREATE SCHEMA IF NOT EXISTS bibliotheque",
    """
    CREATE TABLE IF NOT EXISTS bibliotheque.livre (
        id     INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        titre  VARCHAR(200) NOT NULL,
        auteur VARCHAR(120) NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS bibliotheque.emprunt (
        id           INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        id_livre     INTEGER NOT NULL REFERENCES bibliotheque.livre (id),
        matricule    VARCHAR(13) NOT NULL,
        date_emprunt VARCHAR(10) NOT NULL,
        date_retour  VARCHAR(10),
        CHECK (date_retour IS NULL OR date_retour >= date_emprunt)
    )
    """,
    """
    CREATE UNIQUE INDEX IF NOT EXISTS un_seul_emprunt_en_cours_par_livre
        ON bibliotheque.emprunt (id_livre) WHERE date_retour IS NULL
    """,
]


class Catalogue:
    """Les livres et les emprunts d'une bibliothèque, conservés dans PostgreSQL."""

    def __init__(self, connexion: psycopg.Connection) -> None:
        self.connexion = connexion

    def creer_tables(self) -> None:
        """Crée le schéma et les tables s'ils n'existent pas."""
        with self.connexion.transaction():
            for instruction in SCHEMA:
                self.connexion.execute(instruction)

    def ajouter_livre(self, titre: str, auteur: str) -> Livre:
        """Insère un livre et renvoie l'objet créé, avec l'identifiant donné par la base."""
        with self.connexion.transaction():
            ligne = self.connexion.execute(
                "INSERT INTO bibliotheque.livre (titre, auteur) VALUES (%s, %s) RETURNING id",
                (titre, auteur),
            ).fetchone()
        if ligne is None:
            raise BibliothequeError("La base n'a pas fourni d'identifiant.")
        return Livre(int(ligne[0]), titre, auteur)

    def chercher_livres(self, texte: str) -> list[Livre]:
        """Renvoie les livres dont le titre ou l'auteur contient le texte."""
        motif = f"%{texte}%"
        lignes = self.connexion.execute(
            "SELECT id, titre, auteur FROM bibliotheque.livre "
            "WHERE titre ILIKE %s OR auteur ILIKE %s ORDER BY id",
            (motif, motif),
        ).fetchall()
        return [Livre(int(i), str(t), str(a)) for i, t, a in lignes]

    def emprunter(self, identifiant: int, matricule: str, jour: str) -> None:
        """Enregistre un emprunt.

        Lève LivreInconnuError si le livre n'existe pas, LivreIndisponibleError
        s'il est déjà emprunté et n'a pas été rendu.
        """
        try:
            with self.connexion.transaction():
                existe = self.connexion.execute(
                    "SELECT 1 FROM bibliotheque.livre WHERE id = %s", (identifiant,)
                ).fetchone()
                if existe is None:
                    raise LivreInconnuError(
                        f"Aucun livre ne porte l'identifiant {identifiant}."
                    )
                en_cours = self.connexion.execute(
                    "SELECT 1 FROM bibliotheque.emprunt WHERE id_livre = %s AND date_retour IS NULL",
                    (identifiant,),
                ).fetchone()
                if en_cours is not None:
                    raise LivreIndisponibleError(
                        f"Le livre {identifiant} est déjà emprunté."
                    )
                self.connexion.execute(
                    "INSERT INTO bibliotheque.emprunt (id_livre, matricule, date_emprunt) "
                    "VALUES (%s, %s, %s)",
                    (identifiant, matricule, jour),
                )
        except errors.UniqueViolation as erreur:
            # Filet de sécurité : l'index unique de la base refuse un second emprunt en cours.
            raise LivreIndisponibleError(
                f"Le livre {identifiant} est déjà emprunté."
            ) from erreur

    def rendre(self, identifiant: int, jour: str) -> None:
        """Enregistre le retour d'un livre emprunté."""
        with self.connexion.transaction():
            curseur = self.connexion.execute(
                "UPDATE bibliotheque.emprunt SET date_retour = %s "
                "WHERE id_livre = %s AND date_retour IS NULL",
                (jour, identifiant),
            )
        if curseur.rowcount == 0:
            raise EmpruntInconnuError(
                f"Le livre {identifiant} n'est pas en cours d'emprunt."
            )

    def livres_empruntes(self) -> list[tuple[Livre, Emprunt]]:
        """Renvoie, par une jointure, les livres actuellement empruntés."""
        lignes = self.connexion.execute(
            "SELECT l.id, l.titre, l.auteur, e.matricule, e.date_emprunt "
            "FROM bibliotheque.livre l JOIN bibliotheque.emprunt e ON e.id_livre = l.id "
            "WHERE e.date_retour IS NULL ORDER BY l.id"
        ).fetchall()
        return [
            (
                Livre(int(identifiant), str(titre), str(auteur)),
                Emprunt(int(identifiant), str(matricule), str(date_emprunt)),
            )
            for identifiant, titre, auteur, matricule, date_emprunt in lignes
        ]

    def compter_emprunts_par_auteur(self) -> dict[str, int]:
        """Renvoie le nombre d'emprunts (rendus ou non) de chaque auteur."""
        lignes = self.connexion.execute(
            "SELECT l.auteur, COUNT(*) FROM bibliotheque.emprunt e "
            "JOIN bibliotheque.livre l ON e.id_livre = l.id "
            "GROUP BY l.auteur ORDER BY l.auteur"
        ).fetchall()
        return {str(auteur): int(nombre) for auteur, nombre in lignes}
