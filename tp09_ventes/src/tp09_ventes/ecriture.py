"""Écriture des résultats : rapport texte, résumé JSON et fichier CSV."""

import csv
import json
from datetime import date
from pathlib import Path


def ecrire_rapport(
    chemin: Path, par_article: dict[str, int], total: int, anomalies: list[str]
) -> None:
    """Écrit le rapport texte (mode "w" : il est refait à chaque exécution)."""
    with chemin.open("w", encoding="utf-8") as fichier:
        fichier.write("Chiffre d'affaires par article\n")
        fichier.write("-" * 32 + "\n")
        for article in sorted(par_article, key=lambda a: par_article[a], reverse=True):
            fichier.write(f"{article:<20}{par_article[article]:>8} FCFA\n")
        fichier.write("-" * 32 + "\n")
        fichier.write(f"{'TOTAL':<20}{total:>8} FCFA\n")
        fichier.write("\n")
        fichier.write(f"Anomalies ({len(anomalies)})\n")
        for anomalie in anomalies:
            fichier.write(f"  {anomalie}\n")


def ecrire_resume(
    chemin: Path,
    nombre_ventes: int,
    total: int,
    par_article: dict[str, int],
    par_client: dict[str, int],
    par_jour: dict[str, int],
) -> None:
    """Écrit le résumé de l'analyse au format JSON."""
    resume: dict[str, object] = {
        "date": date.today().isoformat(),
        "nombre_ventes_valides": nombre_ventes,
        "total_general": total,
        "par_article": par_article,
        "par_client": par_client,
        "par_jour": par_jour,
    }
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(resume, fichier, ensure_ascii=False, indent=2)


def ecrire_chiffre_par_jour(chemin: Path, par_jour: dict[str, int]) -> None:
    """Écrit le chiffre d'affaires par jour dans un CSV séparé par des points-virgules."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=";")
        redacteur.writerow(["jour", "chiffre_affaires"])
        for jour, montant in par_jour.items():
            redacteur.writerow([jour, montant])
