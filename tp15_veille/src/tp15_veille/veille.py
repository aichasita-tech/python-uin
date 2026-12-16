"""Outil de veille : range les dépôts, sauvegarde le classement et vérifie les équipements."""

import argparse
import logging
from datetime import datetime
from pathlib import Path

from tp15_veille.equipements import lire_equipements, repond_au_ping
from tp15_veille.rangement import extraire_matricule, ranger_depots
from tp15_veille.sauvegarde import purger, sauvegarder

journal = logging.getLogger(__name__)

FORMAT_JOURNAL = "%(asctime)s %(levelname)-8s %(message)s"


def dossier(texte: str) -> Path:
    """Convertit une option en chemin ; refuse une valeur vide, qui désignerait le dossier courant."""
    if not texte.strip():
        raise argparse.ArgumentTypeError("le chemin ne doit pas être vide")
    return Path(texte)


def entier_positif(texte: str) -> int:
    """Convertit une option en entier au moins égal à 1."""
    try:
        valeur = int(texte)
    except ValueError as erreur:
        raise argparse.ArgumentTypeError(f"« {texte} » n'est pas un entier") from erreur
    if valeur < 1:
        raise argparse.ArgumentTypeError("la valeur doit être au moins 1")
    return valeur


def lire_options(arguments: list[str] | None = None) -> argparse.Namespace:
    """Analyse la ligne de commande."""
    analyseur = argparse.ArgumentParser(
        prog="veille",
        description="Veille d'une salle informatique : dépôts, sauvegardes, équipements.",
    )
    analyseur.add_argument(
        "--depots", type=dossier, default=Path("depots"), help="dossier des dépôts"
    )
    analyseur.add_argument(
        "--classement",
        type=dossier,
        default=Path("classement"),
        help="dossier où ranger les travaux par matricule",
    )
    analyseur.add_argument(
        "--sauvegardes",
        type=dossier,
        default=Path("sauvegardes"),
        help="dossier des archives",
    )
    analyseur.add_argument(
        "--garder",
        type=entier_positif,
        default=7,
        metavar="N",
        help="nombre d'archives à conserver (7)",
    )
    analyseur.add_argument(
        "--journal",
        type=dossier,
        default=Path("journaux/veille.log"),
        help="fichier journal",
    )
    analyseur.add_argument(
        "--equipements",
        type=dossier,
        metavar="FICHIER",
        help="fichier CSV des équipements à tester avec ping",
    )
    analyseur.add_argument(
        "--simulation",
        action="store_true",
        help="montre ce qui serait fait, sans rien déplacer ni écrire",
    )
    return analyseur.parse_args(arguments)


def configurer_journal(chemin: Path) -> None:
    """Dirige le journal vers un fichier et vers l'écran."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format=FORMAT_JOURNAL,
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler(chemin, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


def verifier_equipements(fichier: Path) -> None:
    """Teste chaque machine du fichier et consigne le résultat."""
    try:
        equipements = lire_equipements(fichier)
    except FileNotFoundError:
        journal.error("Fichier des équipements introuvable : %s", fichier)
        return
    for nom, adresse in equipements:
        try:
            if repond_au_ping(adresse):
                journal.info("Équipement en ligne : %s (%s)", nom, adresse)
            else:
                journal.warning("Équipement injoignable : %s (%s)", nom, adresse)
        except ValueError as erreur:
            journal.warning("Équipement ignoré : %s : %s", nom, erreur)
        except RuntimeError as erreur:
            journal.error("Vérification des équipements impossible : %s", erreur)
            return


def main(arguments: list[str] | None = None) -> int:
    """Lance la veille et renvoie 0 si tout s'est bien passé, 1 si les dépôts sont introuvables."""
    options = lire_options(arguments)
    configurer_journal(options.journal)
    simulation: bool = options.simulation
    journal.info("Début de la veille%s", " (simulation)" if simulation else "")

    if not options.depots.is_dir():
        journal.error("Dossier des dépôts introuvable : %s", options.depots)
        return 1

    deplaces, refuses = ranger_depots(options.depots, options.classement, simulation)
    verbe = "seraient déplacés" if simulation else "déplacés"
    journal.info("%d fichier(s) %s vers %s", deplaces, verbe, options.classement)
    for fichier in refuses:
        raison = (
            "nom mal formé"
            if extraire_matricule(fichier.name) is None
            else "déjà classé"
        )
        journal.warning("Fichier refusé (%s) : %s", raison, fichier.name)

    if simulation:
        journal.info("Simulation : aucune sauvegarde n'est écrite")
    elif options.classement.is_dir():
        archive = sauvegarder(options.classement, options.sauvegardes, datetime.now())
        journal.info(
            "Sauvegarde écrite : %s (%d octets)", archive, archive.stat().st_size
        )
        for ancienne in purger(options.sauvegardes, options.garder):
            journal.info("Ancienne archive supprimée : %s", ancienne.name)
    else:
        journal.info("Rien à sauvegarder : %s n'existe pas encore", options.classement)

    if options.equipements is not None:
        verifier_equipements(options.equipements)

    journal.info(
        "Fin de la veille : %d déplacé(s), %d refusé(s)", deplaces, len(refuses)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
