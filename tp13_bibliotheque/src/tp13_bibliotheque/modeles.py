"""Les classes de données de la bibliothèque."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Livre:
    """Un livre du catalogue."""

    identifiant: int
    titre: str
    auteur: str


@dataclass(frozen=True)
class Emprunt:
    """L'emprunt d'un livre par un étudiant.

    Les dates sont des textes au format ISO (AAAA-MM-JJ). date_retour vaut None
    tant que le livre n'est pas rendu.
    """

    identifiant_livre: int
    matricule: str
    date_emprunt: str
    date_retour: str | None = None
