"""Les classes du compte mobile : Operation et Compte."""

from datetime import datetime

from tp10_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)


class Operation:
    """Une opération effectuée sur un compte : dépôt, retrait ou transfert."""

    def __init__(self, nature: str, montant: int, frais: int, instant: datetime) -> None:
        self.nature = nature
        self.montant = montant
        self.frais = frais
        self.instant = instant

    def __str__(self) -> str:
        return (
            f"{self.instant:%d/%m/%Y %H:%M}  {self.nature:<10}"
            f"{self.montant:>10} FCFA (frais : {self.frais})"
        )

    def __repr__(self) -> str:
        return (
            f"Operation({self.nature!r}, {self.montant}, {self.frais}, {self.instant!r})"
        )


class Compte:
    """Un compte de paiement mobile : solde, historique et opérations."""

    PLAFOND = 2_000_000
    TAUX_FRAIS_RETRAIT = 0.01
    TAUX_FRAIS_TRANSFERT = 0.01
    LONGUEUR_NUMERO = 8

    def __init__(self, titulaire: str, numero: str) -> None:
        if not Compte.numero_est_valide(numero):
            raise NumeroInvalideError(
                f"Le numéro doit comporter {Compte.LONGUEUR_NUMERO} chiffres "
                f"(reçu : « {numero} »)."
            )
        self.titulaire = titulaire
        self._numero = numero
        self._solde = 0
        self._historique: list[Operation] = []

    @property
    def numero(self) -> str:
        """Le numéro du compte, fixé à la création et non modifiable."""
        return self._numero

    @property
    def solde(self) -> int:
        """Le solde, en lecture seule : il ne change que par les opérations."""
        return self._solde

    @property
    def historique(self) -> list[Operation]:
        """Une copie de l'historique : la modifier ne change pas le compte."""
        return list(self._historique)

    @staticmethod
    def numero_est_valide(numero: str) -> bool:
        """Indique si le texte est un numéro valide : huit chiffres."""
        return numero.isdigit() and len(numero) == Compte.LONGUEUR_NUMERO

    @staticmethod
    def _verifier_montant(montant: int) -> None:
        if montant <= 0:
            raise MontantInvalideError(
                f"Le montant doit être strictement positif (reçu : {montant})."
            )

    def deposer(self, montant: int) -> None:
        """Dépose de l'argent sur le compte.

        Lève MontantInvalideError ou PlafondDepasseError.
        """
        self._verifier_montant(montant)
        if self._solde + montant > self.PLAFOND:
            raise PlafondDepasseError(
                f"Le dépôt ferait dépasser le plafond de {self.PLAFOND} FCFA."
            )
        self._solde += montant
        self._historique.append(Operation("dépôt", montant, 0, datetime.now()))

    def _debiter(self, nature: str, montant: int, taux: float) -> None:
        """Retire le montant et les frais du solde et note l'opération."""
        self._verifier_montant(montant)
        frais = round(montant * taux)
        total = montant + frais
        if total > self._solde:
            raise SoldeInsuffisantError(
                f"Solde disponible : {self._solde} FCFA ; "
                f"montant nécessaire, frais compris : {total} FCFA."
            )
        self._solde -= total
        self._historique.append(Operation(nature, montant, frais, datetime.now()))

    def retirer(self, montant: int) -> None:
        """Retire de l'argent, frais compris.

        Lève MontantInvalideError ou SoldeInsuffisantError.
        """
        self._debiter("retrait", montant, self.TAUX_FRAIS_RETRAIT)

    def transferer(self, montant: int, numero_destinataire: str) -> None:
        """Transfère de l'argent vers un autre numéro, frais compris.

        Lève NumeroInvalideError, MontantInvalideError ou SoldeInsuffisantError.
        """
        if not Compte.numero_est_valide(numero_destinataire):
            raise NumeroInvalideError(
                f"Le numéro doit comporter {Compte.LONGUEUR_NUMERO} chiffres "
                f"(reçu : « {numero_destinataire} »)."
            )
        self._debiter("transfert", montant, self.TAUX_FRAIS_TRANSFERT)

    def __str__(self) -> str:
        return f"Compte de {self.titulaire} ({self.numero}) : {self._solde} FCFA"

    def __repr__(self) -> str:
        return f"Compte({self.titulaire!r}, {self.numero!r})"

    def __eq__(self, autre: object) -> bool:
        if not isinstance(autre, Compte):
            return NotImplemented
        return self.numero == autre.numero

    def __hash__(self) -> int:
        return hash(self.numero)
