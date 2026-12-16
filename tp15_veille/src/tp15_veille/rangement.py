"""Rangement des travaux déposés par les étudiants, par matricule."""

import shutil
from pathlib import Path


def matricule_valide(texte: str) -> bool:
    """Indique si le texte a la forme d'un matricule de l'UIN : UIN-2024-0137."""
    return (
        len(texte) == 13
        and texte.startswith("UIN-")
        and texte[8] == "-"
        and texte[4:8].isdigit()
        and texte[9:].isdigit()
    )


def extraire_matricule(nom: str) -> str | None:
    """Renvoie le matricule d'un nom de fichier de la forme UIN-2024-0137_tp3.zip.

    Renvoie None si le nom est mal formé.
    """
    matricule, separateur, reste = nom.partition("_")
    radical, point, extension = reste.rpartition(".")
    if separateur and point and radical and extension and matricule_valide(matricule):
        return matricule
    return None


def ranger_depots(
    depots: Path, classement: Path, simulation: bool = False
) -> tuple[int, list[Path]]:
    """Déplace chaque fichier bien nommé dans classement/<matricule>/.

    Les fichiers mal nommés restent sur place. Un fichier dont le nom existe déjà dans
    le dossier du matricule reste aussi sur place : on n'écrase jamais un travail déjà
    classé. En mode simulation, rien n'est déplacé.

    Renvoie le nombre de fichiers déplacés (ou qui le seraient) et la liste des
    fichiers refusés.
    """
    deplaces = 0
    refuses: list[Path] = []
    for fichier in sorted(depots.iterdir()):
        if not fichier.is_file():
            continue
        matricule = extraire_matricule(fichier.name)
        if matricule is None:
            refuses.append(fichier)
            continue
        cible = classement / matricule / fichier.name
        if cible.exists():
            refuses.append(fichier)
            continue
        if not simulation:
            cible.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(fichier, cible)
        deplaces += 1
    return deplaces, refuses
