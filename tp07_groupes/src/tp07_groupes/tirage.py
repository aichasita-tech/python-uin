"""Tirage au sort et répartition des étudiants en groupes."""

import random


def former_groupes(noms: list[str], taille: int) -> list[list[str]]:
    """Mélange les noms (sans modifier la liste reçue) et les répartit en groupes.

    Le dernier groupe peut être incomplet.
    """
    melanges = noms.copy()
    random.shuffle(melanges)
    return [melanges[debut : debut + taille] for debut in range(0, len(melanges), taille)]


def equilibrer(groupes: list[list[str]]) -> list[list[str]]:
    """Renvoie les groupes ; un dernier groupe d'un seul membre rejoint le précédent."""
    resultat = [list(groupe) for groupe in groupes]
    if len(resultat) >= 2 and len(resultat[-1]) == 1:
        seul = resultat.pop()
        resultat[-1].extend(seul)
    return resultat
