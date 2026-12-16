"""Sauvegarde datée du dossier classement, avec rotation des archives."""

import shutil
from datetime import datetime
from pathlib import Path

PREFIXE = "veille_"


def sauvegarder(source: Path, destination: Path, instant: datetime) -> Path:
    """Archive le dossier source dans un fichier zip daté et renvoie son chemin."""
    destination.mkdir(parents=True, exist_ok=True)
    base = destination / f"{PREFIXE}{instant:%Y%m%d_%H%M%S}"
    shutil.make_archive(str(base), "zip", root_dir=source)
    return base.with_suffix(".zip")


def purger(destination: Path, garder: int) -> list[Path]:
    """Supprime les archives les plus anciennes, en gardant les `garder` plus récentes.

    Ne touche qu'aux fichiers veille_*.zip. Refuse un nombre à garder inférieur à 1 :
    ce serait supprimer toutes les sauvegardes.
    """
    if garder < 1:
        raise ValueError(
            f"Le nombre d'archives à garder doit être au moins 1 : {garder}."
        )
    archives = sorted(destination.glob(f"{PREFIXE}*.zip"))
    anciennes = archives[:-garder]
    for archive in anciennes:
        archive.unlink()
    return anciennes
