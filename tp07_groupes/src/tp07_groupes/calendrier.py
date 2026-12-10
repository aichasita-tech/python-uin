"""Dates des jalons du projet intégrateur."""

from datetime import date, timedelta

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def dates_des_jalons(lancement: date) -> dict[str, date]:
    """Renvoie les dates du lancement, des trois jalons et de la soutenance."""
    return {
        "Lancement": lancement,
        "Jalon 1": lancement + timedelta(weeks=2),
        "Jalon 2": lancement + timedelta(weeks=4),
        "Jalon 3": lancement + timedelta(weeks=6),
        "Soutenance": lancement + timedelta(weeks=7),
    }


def jours_restants(echeance: date, aujourdhui: date) -> int:
    """Renvoie le nombre de jours entre aujourd'hui et l'échéance (négatif si passée)."""
    return (echeance - aujourdhui).days


def jour_de_la_semaine(jour: date) -> str:
    """Renvoie le nom du jour de la semaine en français."""
    return JOURS[jour.weekday()]
