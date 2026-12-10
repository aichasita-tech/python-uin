"""Opérations sur le solde d'un compte mobile."""

from tp08_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)

PLAFOND = 2_000_000
TAUX_FRAIS = 0.01
LONGUEUR_NUMERO = 8


def verifier_montant(montant: int) -> None:
    """Lève MontantInvalideError si le montant n'est pas strictement positif."""
    if montant <= 0:
        raise MontantInvalideError(
            f"Le montant doit être strictement positif (reçu : {montant})."
        )


def deposer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un dépôt.

    Lève MontantInvalideError ou PlafondDepasseError.
    """
    verifier_montant(montant)
    if solde + montant > PLAFOND:
        raise PlafondDepasseError(
            f"Le dépôt ferait dépasser le plafond de {PLAFOND} FCFA."
        )
    return solde + montant


def retirer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un retrait, frais de 1 % compris.

    Lève MontantInvalideError ou SoldeInsuffisantError.
    """
    verifier_montant(montant)
    frais = round(montant * TAUX_FRAIS)
    total = montant + frais
    if total > solde:
        raise SoldeInsuffisantError(
            f"Solde disponible : {solde} FCFA ; "
            f"montant nécessaire, frais compris : {total} FCFA."
        )
    return solde - total


def transferer(solde: int, montant: int, numero: str) -> int:
    """Renvoie le nouveau solde après un transfert vers le numéro donné.

    Vérifie d'abord le numéro (huit chiffres), puis applique les règles du retrait.
    """
    if not (numero.isdigit() and len(numero) == LONGUEUR_NUMERO):
        raise NumeroInvalideError(
            f"Le numéro doit comporter {LONGUEUR_NUMERO} chiffres (reçu : « {numero} »)."
        )
    return retirer(solde, montant)
