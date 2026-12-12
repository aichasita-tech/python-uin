"""Calculs sur les ventes."""

from tp09_ventes.lecture import Vente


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


def chiffre_par_jour(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le chiffre d'affaires de chaque jour, dans l'ordre d'apparition."""
    totaux: dict[str, int] = {}
    for jour, _, _, quantite, prix in ventes:
        totaux[jour] = totaux.get(jour, 0) + quantite * prix
    return totaux


def total_general(ventes: list[Vente]) -> int:
    """Renvoie le chiffre d'affaires total."""
    return sum(quantite * prix for _, _, _, quantite, prix in ventes)
