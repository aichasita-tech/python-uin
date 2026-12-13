"""Programme principal : la même commande pour trois types de clients."""

from tp11_restaurant.erreurs import CommandeError
from tp11_restaurant.modeles import (
    Boursier,
    Categorie,
    Client,
    Commande,
    EtudiantRestaurant,
    Plat,
    Visiteur,
)


def creer_menu() -> list[Plat]:
    """Renvoie le menu du restaurant : six plats."""
    return [
        Plat("Salade composée", Categorie.ENTREE, 500),
        Plat("Soupe de légumes", Categorie.ENTREE, 400),
        Plat("Riz sauce arachide", Categorie.PLAT, 1500),
        Plat("Poulet et frites", Categorie.PLAT, 2500),
        Plat("Gâteau", Categorie.DESSERT, 600),
        Plat("Jus de bissap", Categorie.BOISSON, 300),
    ]


def afficher_commande(commande: Commande) -> None:
    """Affiche le détail et le total d'une commande."""
    print(commande.client.decrire())
    for plat in commande.plats:
        paye = commande.client.calculer_prix(plat.prix)
        print(f"  {plat.nom:<20}{plat.prix:>6} -> {paye:>6} FCFA")
    print(f"  {'TOTAL':<20}{'':>6}    {commande.calculer_total():>6} FCFA")


def main() -> None:
    """Passe la même commande pour un visiteur, un étudiant et un boursier."""
    menu = creer_menu()
    clients: list[Client] = [
        Visiteur("Moussa"),
        EtudiantRestaurant("Fatima"),
        Boursier("Issa"),
    ]
    choix = [menu[0], menu[2], menu[4], menu[5]]

    for client in clients:
        commande = Commande(client)
        for plat in choix:
            commande.ajouter(plat)
        afficher_commande(commande)
        details = ", ".join(
            f"{categorie} : {nombre}"
            for categorie, nombre in commande.compter_par_categorie().items()
        )
        print(f"  Par catégorie : {details}")
        print()

    print("Essai d'un deuxième plat :")
    commande = Commande(clients[0])
    try:
        commande.ajouter(menu[2])
        commande.ajouter(menu[3])
    except CommandeError as erreur:
        print(f"  Commande refusée : {erreur}")


if __name__ == "__main__":
    main()
