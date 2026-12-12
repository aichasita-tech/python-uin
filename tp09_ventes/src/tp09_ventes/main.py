"""Programme principal : lecture, calculs et écriture des résultats."""

import sys
from pathlib import Path

from tp09_ventes.calculs import (
    chiffre_par_article,
    chiffre_par_client,
    chiffre_par_jour,
    total_general,
)
from tp09_ventes.ecriture import (
    ecrire_chiffre_par_jour,
    ecrire_rapport,
    ecrire_resume,
)
from tp09_ventes.lecture import lire_ventes

FICHIER_VENTES = Path("donnees") / "ventes.csv"
DOSSIER_SORTIES = Path("sorties")


def main() -> None:
    """Lit les ventes, calcule les chiffres et écrit les fichiers de résultats."""
    try:
        ventes, anomalies = lire_ventes(FICHIER_VENTES)
    except FileNotFoundError:
        print(f"Fichier des ventes introuvable : {FICHIER_VENTES}")
        print("Lancez le programme depuis le dossier du projet.")
        sys.exit(1)

    par_article = chiffre_par_article(ventes)
    par_client = chiffre_par_client(ventes)
    par_jour = chiffre_par_jour(ventes)
    total = total_general(ventes)

    DOSSIER_SORTIES.mkdir(parents=True, exist_ok=True)
    ecrire_rapport(DOSSIER_SORTIES / "rapport.txt", par_article, total, anomalies)
    ecrire_resume(
        DOSSIER_SORTIES / "resume.json",
        len(ventes),
        total,
        par_article,
        par_client,
        par_jour,
    )
    ecrire_chiffre_par_jour(DOSSIER_SORTIES / "chiffre_par_jour.csv", par_jour)

    print(f"{len(ventes)} vente(s) lue(s), {len(anomalies)} anomalie(s).")
    print(f"Fichiers écrits dans le dossier {DOSSIER_SORTIES}/ :")
    print("  rapport.txt, resume.json, chiffre_par_jour.csv")


if __name__ == "__main__":
    main()
