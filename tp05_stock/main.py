"""TP5 : suivi du stock d'une boutique avec des listes et des tuples."""

SEUIL_COMMANDE = 5

type Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)


def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ (deux articles ont moins de 5 unités)."""
    return [
        ("Riz 25 kg", 12500, 14),
        ("Sucre 1 kg", 850, 40),
        ("Huile 1 L", 1500, 3),
        ("Lait en poudre", 500, 25),
        ("Pâtes 500 g", 400, 2),
        ("Savon", 250, 60),
    ]


def extraire_valeur(article: Article) -> int:
    """Renvoie la valeur d'un article : prix unitaire multiplié par quantité."""
    _, prix, quantite = article
    return prix * quantite


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += extraire_valeur(article)
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    return [nom for nom, _, quantite in stock if quantite < seuil]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée par valeur décroissante (stock inchangé)."""
    return sorted(stock, key=extraire_valeur, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (sans casse), ou None."""
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.lower() == nom.strip().lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article et renvoie True.

    Renvoie False si l'article est inconnu ou si la quantité est insuffisante.
    Modifie la liste reçue : le tuple est remplacé par un nouveau tuple.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, en_stock = stock[position]
    if quantite <= 0 or quantite > en_stock:
        return False
    stock[position] = (nom_article, prix, en_stock - quantite)
    return True


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print()
    print(f"{'N°':<4}{'Article':<18}{'Prix':>8}{'Qté':>6}{'Valeur':>10}")
    print("-" * 46)
    for numero, article in enumerate(stock, start=1):
        nom, prix, quantite = article
        print(f"{numero:<4}{nom:<18}{prix:>8}{quantite:>6}{extraire_valeur(article):>10}")
    print("-" * 46)
    print(f"{'Valeur totale du stock':<36}{valeur_totale(stock):>10}")


def saisir_entier(message: str, minimum: int) -> int:
    """Redemande tant que l'entier saisi est inférieur au minimum."""
    while True:
        valeur = int(input(f"{message} : "))
        if valeur >= minimum:
            return valeur
        print(f"La valeur doit être au moins {minimum}.")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()

    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                noms = articles_a_commander(stock, SEUIL_COMMANDE)
                print("À commander :", ", ".join(noms) if noms else "rien")
            case "4":
                nom = input("Article vendu : ").strip()
                quantite = saisir_entier("Quantité", 1)
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix = saisir_entier("Prix unitaire", 1)
                quantite = saisir_entier("Quantité", 0)
                if chercher(stock, nom) is None:
                    ajouter_article(stock, (nom, prix, quantite))
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà.")
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez un chiffre de 0 à 5.")


if __name__ == "__main__":
    main()
