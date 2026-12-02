"""TP6 : analyse des ventes de la semaine d'une boutique."""

SEUIL_GROSSE_VENTE = 3000

type Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix_unitaire)


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        totaux[article] = totaux.get(article, 0) + quantite * prix
    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    totaux: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        totaux[client] = totaux.get(client, 0) + quantite * prix
    return totaux


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon de ses articles."""
    groupes: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        if client not in groupes:
            groupes[client] = set()
        groupes[client].add(article)
    return {client: sorted(articles) for client, articles in groupes.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for j, client, _, _, _ in ventes if j == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles &= clients_du_jour(ventes, jour)
    return fideles


def ventes_importantes(ventes: list[Vente], seuil: int) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse le seuil."""
    return [vente for vente in ventes if vente[3] * vente[4] > seuil]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {vente[2] for vente in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le prix unitaire de chaque article."""
    return {vente[2]: vente[4] for vente in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    depenses = chiffre_par_client(ventes)
    return max(depenses, key=lambda client: depenses[client])


def main() -> None:
    """Affiche le bilan de la semaine."""
    ventes = creer_ventes()

    print("Chiffre d'affaires par article")
    par_article = chiffre_par_article(ventes)
    for article in sorted(par_article, key=lambda a: par_article[a], reverse=True):
        print(f"  {article:<10}{par_article[article]:>8} FCFA")

    client = meilleur_client(ventes)
    print()
    print(f"Meilleur client : {client} ({chiffre_par_client(ventes)[client]} FCFA)")

    print()
    print("Articles achetés par client")
    for nom, articles in articles_par_client(ventes).items():
        print(f"  {nom:<10}{', '.join(articles)}")

    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print()
    print("Clients venus lundi, mardi et mercredi :", ", ".join(sorted(fideles)))


if __name__ == "__main__":
    main()
