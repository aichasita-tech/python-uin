"""Le catalogue de la bibliothèque dans une base SQLite."""

import sqlite3

from tp13_bibliotheque.erreurs import (
    BibliothequeError,
    EmpruntInconnuError,
    LivreInconnuError,
    LivreIndisponibleError,
)
from tp13_bibliotheque.modeles import Emprunt, Livre

SCHEMA = """
CREATE TABLE IF NOT EXISTS livre (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    titre  TEXT NOT NULL,
    auteur TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS emprunt (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    id_livre     INTEGER NOT NULL REFERENCES livre (id),
    matricule    TEXT NOT NULL,
    date_emprunt TEXT NOT NULL,
    date_retour  TEXT,
    CHECK (date_retour IS NULL OR date_retour >= date_emprunt)
);
CREATE UNIQUE INDEX IF NOT EXISTS un_seul_emprunt_en_cours_par_livre
    ON emprunt (id_livre) WHERE date_retour IS NULL;
"""


class Catalogue:
    """Les livres et les emprunts d'une bibliothèque, conservés dans SQLite."""

    def __init__(self, connexion: sqlite3.Connection) -> None:
        self.connexion = connexion
        self.connexion.execute("PRAGMA foreign_keys = ON")

    def creer_tables(self) -> None:
        """Crée les tables livre et emprunt si elles n'existent pas."""
        self.connexion.execute("PRAGMA foreign_keys = ON")
        with self.connexion:
            self.connexion.executescript(SCHEMA)

    def ajouter_livre(self, titre: str, auteur: str) -> Livre:
        """Insère un livre et renvoie l'objet créé, avec l'identifiant donné par la base."""
        with self.connexion:
            curseur = self.connexion.execute(
                "INSERT INTO livre (titre, auteur) VALUES (?, ?)", (titre, auteur)
            )
        identifiant = curseur.lastrowid
        if identifiant is None:
            raise BibliothequeError("La base n'a pas fourni d'identifiant.")
        return Livre(identifiant, titre, auteur)

    def chercher_livres(self, texte: str) -> list[Livre]:
        """Renvoie les livres dont le titre ou l'auteur contient le texte."""
        motif = f"%{texte}%"
        lignes = self.connexion.execute(
            "SELECT id, titre, auteur FROM livre "
            "WHERE titre LIKE ? OR auteur LIKE ? ORDER BY id",
            (motif, motif),
        ).fetchall()
        return [Livre(*ligne) for ligne in lignes]

    def emprunter(self, identifiant: int, matricule: str, jour: str) -> None:
        """Enregistre un emprunt.

        Lève LivreInconnuError si le livre n'existe pas, LivreIndisponibleError
        s'il est déjà emprunté et n'a pas été rendu.
        """
        try:
            with self.connexion:
                existe = self.connexion.execute(
                    "SELECT 1 FROM livre WHERE id = ?", (identifiant,)
                ).fetchone()
                if existe is None:
                    raise LivreInconnuError(
                        f"Aucun livre ne porte l'identifiant {identifiant}."
                    )
                en_cours = self.connexion.execute(
                    "SELECT 1 FROM emprunt WHERE id_livre = ? AND date_retour IS NULL",
                    (identifiant,),
                ).fetchone()
                if en_cours is not None:
                    raise LivreIndisponibleError(
                        f"Le livre {identifiant} est déjà emprunté."
                    )
                self.connexion.execute(
                    "INSERT INTO emprunt (id_livre, matricule, date_emprunt) VALUES (?, ?, ?)",
                    (identifiant, matricule, jour),
                )
        except sqlite3.IntegrityError as erreur:
            # Filet de sécurité : l'index unique de la base refuse un second emprunt en cours.
            raise LivreIndisponibleError(
                f"Le livre {identifiant} est déjà emprunté."
            ) from erreur

    def rendre(self, identifiant: int, jour: str) -> None:
        """Enregistre le retour d'un livre emprunté."""
        with self.connexion:
            curseur = self.connexion.execute(
                "UPDATE emprunt SET date_retour = ? WHERE id_livre = ? AND date_retour IS NULL",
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
            "FROM livre l JOIN emprunt e ON e.id_livre = l.id "
            "WHERE e.date_retour IS NULL ORDER BY l.id"
        ).fetchall()
        return [
            (
                Livre(identifiant, titre, auteur),
                Emprunt(identifiant, matricule, date_emprunt),
            )
            for identifiant, titre, auteur, matricule, date_emprunt in lignes
        ]

    def compter_emprunts_par_auteur(self) -> dict[str, int]:
        """Renvoie le nombre d'emprunts (rendus ou non) de chaque auteur."""
        lignes = self.connexion.execute(
            "SELECT l.auteur, COUNT(*) FROM emprunt e JOIN livre l ON e.id_livre = l.id "
            "GROUP BY l.auteur ORDER BY l.auteur"
        ).fetchall()
        return {auteur: nombre for auteur, nombre in lignes}
