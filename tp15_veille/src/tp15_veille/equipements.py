"""Vérification des équipements de la salle avec la commande ping."""

import csv
import subprocess
import sys
from pathlib import Path


def lire_equipements(chemin: Path) -> list[tuple[str, str]]:
    """Lit le fichier des équipements et renvoie des couples (nom, adresse)."""
    with chemin.open(encoding="utf-8", newline="") as fichier:
        return [
            (ligne["nom"], ligne["adresse"])
            for ligne in csv.DictReader(fichier, delimiter=";")
        ]


def commande_ping(adresse: str, delai: int) -> list[str]:
    """Construit la commande ping : un seul paquet, avec un délai en secondes."""
    if sys.platform == "win32":
        return ["ping", "-n", "1", "-w", str(delai * 1000), adresse]
    return ["ping", "-c", "1", "-W", str(delai), adresse]


def repond_au_ping(adresse: str, delai: int = 2) -> bool:
    """Indique si la machine répond à un paquet ping.

    Lève ValueError si l'adresse est vide ou commence par un tiret (elle serait lue
    comme une option de ping), et RuntimeError si la commande ping est introuvable.
    """
    if not adresse.strip() or adresse.startswith("-"):
        raise ValueError(f"Adresse incorrecte : « {adresse} ».")
    try:
        resultat = subprocess.run(
            commande_ping(adresse, delai),
            capture_output=True,
            timeout=delai + 3,
            check=False,
        )
    except FileNotFoundError as erreur:
        raise RuntimeError("La commande ping est introuvable.") from erreur
    except subprocess.TimeoutExpired:
        return False
    return resultat.returncode == 0
