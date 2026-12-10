"""Exceptions propres au compte mobile."""


class CompteError(Exception):
    """Erreur du compte mobile ; ancêtre de toutes les autres."""


class MontantInvalideError(CompteError):
    """Le montant n'est pas un entier strictement positif."""


class SoldeInsuffisantError(CompteError):
    """Le solde ne couvre pas le montant demandé, frais compris."""


class PlafondDepasseError(CompteError):
    """Le dépôt ferait dépasser le plafond du compte."""


class NumeroInvalideError(CompteError):
    """Le numéro du bénéficiaire n'est pas valide."""
