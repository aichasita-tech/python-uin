"""Script d'essai : crée un dossier depots avec une douzaine de fichiers d'étudiants."""

from pathlib import Path

FICHIERS = [
    "UIN-2024-0137_tp1.zip",
    "UIN-2024-0137_tp2.zip",
    "UIN-2024-0137_tp3.zip",
    "UIN-2024-0092_tp1.zip",
    "UIN-2024-0092_tp3.zip",
    "UIN-2024-0021_tp1.zip",
    "UIN-2024-0021_tp2.zip",
    "UIN-2024-0158_tp3.zip",
    "UIN-2023-0210_tp2.zip",
    "UIN-2023-0210_tp3.zip",
    "tp3_final.zip",  # mal formé : pas de matricule
    "UIN-24-137_tp3.zip",  # mal formé : matricule incorrect
]


def main() -> None:
    """Crée le dossier depots et y dépose les fichiers d'essai."""
    depots = Path("depots")
    depots.mkdir(exist_ok=True)
    for nom in FICHIERS:
        (depots / nom).write_text(f"Contenu de {nom}\n", encoding="utf-8")
    print(f"{len(FICHIERS)} fichiers d'essai écrits dans {depots}/")


if __name__ == "__main__":
    main()
