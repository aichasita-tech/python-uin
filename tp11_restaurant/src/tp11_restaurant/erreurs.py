"""Exceptions propres à la caisse du restaurant."""


class CommandeError(Exception):
    """Erreur de commande ; ancêtre de toutes les autres."""


class PlatPrincipalDejaPresentError(CommandeError):
    """La commande contient déjà un plat de la catégorie « plat »."""
