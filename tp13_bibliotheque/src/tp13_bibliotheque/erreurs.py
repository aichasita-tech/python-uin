"""Exceptions propres à la bibliothèque."""


class BibliothequeError(Exception):
    """Erreur de la bibliothèque ; ancêtre de toutes les autres."""


class LivreInconnuError(BibliothequeError):
    """Aucun livre ne porte cet identifiant."""


class LivreIndisponibleError(BibliothequeError):
    """Le livre est déjà emprunté et n'a pas été rendu."""


class EmpruntInconnuError(BibliothequeError):
    """Aucun emprunt en cours pour ce livre."""
