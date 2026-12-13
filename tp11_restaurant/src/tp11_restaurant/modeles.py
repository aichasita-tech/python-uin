"""Les classes du restaurant : Categorie, Plat, les clients et la Commande."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import StrEnum

from tp11_restaurant.erreurs import PlatPrincipalDejaPresentError


class Categorie(StrEnum):
    """La catégorie d'un plat du menu."""

    ENTREE = "entrée"
    PLAT = "plat"
    DESSERT = "dessert"
    BOISSON = "boisson"


@dataclass(frozen=True)
class Plat:
    """Un plat du menu : son nom, sa catégorie et son prix public en FCFA."""

    nom: str
    categorie: Categorie
    prix: int

    def __post_init__(self) -> None:
        if self.prix <= 0:
            raise ValueError(f"Le prix doit être strictement positif : {self.prix}.")


class Client(ABC):
    """Un client du restaurant ; chaque catégorie de client a son tarif."""

    def __init__(self, nom: str) -> None:
        self.nom = nom

    @abstractmethod
    def calculer_prix(self, prix_public: int) -> int:
        """Renvoie le prix payé par ce client pour un plat au prix public donné."""

    def decrire(self) -> str:
        """Renvoie le nom du client suivi de sa catégorie."""
        return f"{self.nom} ({type(self).__name__})"


class Visiteur(Client):
    """Un visiteur : il paie le prix public."""

    def calculer_prix(self, prix_public: int) -> int:
        return prix_public


class EtudiantRestaurant(Client):
    """Un étudiant : il paie 60 % du prix public."""

    TAUX_PAYE = 60

    def calculer_prix(self, prix_public: int) -> int:
        return prix_public * self.TAUX_PAYE // 100


class Boursier(EtudiantRestaurant):
    """Un boursier : il paie la moitié de ce que paie un étudiant."""

    def calculer_prix(self, prix_public: int) -> int:
        return super().calculer_prix(prix_public) // 2


class Commande:
    """La commande d'un client : une liste de plats."""

    def __init__(self, client: Client) -> None:
        self.client = client
        self._plats: list[Plat] = []

    @property
    def plats(self) -> list[Plat]:
        """Une copie de la liste des plats commandés."""
        return list(self._plats)

    def ajouter(self, plat: Plat) -> None:
        """Ajoute un plat ; un seul plat de la catégorie « plat » est permis.

        Lève PlatPrincipalDejaPresentError si la commande en contient déjà un.
        """
        if plat.categorie is Categorie.PLAT and any(
            p.categorie is Categorie.PLAT for p in self._plats
        ):
            raise PlatPrincipalDejaPresentError(
                f"La commande de {self.client.nom} contient déjà un plat."
            )
        self._plats.append(plat)

    def calculer_total(self) -> int:
        """Renvoie le total, en appliquant à chaque plat le tarif du client."""
        return sum(self.client.calculer_prix(plat.prix) for plat in self._plats)

    def compter_par_categorie(self) -> dict[Categorie, int]:
        """Renvoie le nombre de plats commandés dans chaque catégorie présente."""
        compte: dict[Categorie, int] = {}
        for plat in self._plats:
            compte[plat.categorie] = compte.get(plat.categorie, 0) + 1
        return compte

    def __len__(self) -> int:
        return len(self._plats)
