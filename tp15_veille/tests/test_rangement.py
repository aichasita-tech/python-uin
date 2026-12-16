"""Tests du rangement des dépôts, de la sauvegarde et du ping."""

import sys
from datetime import datetime
from pathlib import Path

import pytest

from tp15_veille.equipements import commande_ping, repond_au_ping
from tp15_veille.rangement import extraire_matricule, ranger_depots
from tp15_veille.sauvegarde import purger, sauvegarder


@pytest.fixture
def depots(tmp_path: Path) -> Path:
    """Un dossier de dépôts avec deux fichiers bien nommés et deux mal nommés."""
    dossier = tmp_path / "depots"
    dossier.mkdir()
    for nom in [
        "UIN-2024-0137_tp3.zip",
        "UIN-2024-0092_tp3.zip",
        "tp3_final.zip",
        "UIN-24-137_tp3.zip",
    ]:
        (dossier / nom).write_text(f"contenu de {nom}", encoding="utf-8")
    return dossier


@pytest.mark.parametrize(
    ("nom", "attendu"),
    [
        ("UIN-2024-0137_tp3.zip", "UIN-2024-0137"),
        ("UIN-2024-0137_rapport_final.pdf", "UIN-2024-0137"),
        ("tp3_final.zip", None),
        ("UIN-24-137_tp3.zip", None),
        ("UIN-2024-0137.zip", None),
        ("UIN-2024-0137_tp3", None),
        ("", None),
    ],
)
def test_le_matricule_est_extrait_des_noms_bien_formes(
    nom: str, attendu: str | None
) -> None:
    assert extraire_matricule(nom) == attendu


def test_les_fichiers_bien_nommes_sont_ranges_par_matricule(
    depots: Path, tmp_path: Path
) -> None:
    classement = tmp_path / "classement"

    deplaces, refuses = ranger_depots(depots, classement)

    assert deplaces == 2
    assert [fichier.name for fichier in refuses] == [
        "UIN-24-137_tp3.zip",
        "tp3_final.zip",
    ]
    assert (classement / "UIN-2024-0137" / "UIN-2024-0137_tp3.zip").exists()
    assert (classement / "UIN-2024-0092" / "UIN-2024-0092_tp3.zip").exists()
    assert sorted(fichier.name for fichier in depots.iterdir()) == [
        "UIN-24-137_tp3.zip",
        "tp3_final.zip",
    ]


def test_la_simulation_ne_deplace_rien(depots: Path, tmp_path: Path) -> None:
    classement = tmp_path / "classement"

    deplaces, refuses = ranger_depots(depots, classement, simulation=True)

    assert deplaces == 2
    assert len(refuses) == 2
    assert len(list(depots.iterdir())) == 4
    assert not classement.exists()


def test_relancer_le_rangement_ne_cause_aucun_degat(
    depots: Path, tmp_path: Path
) -> None:
    classement = tmp_path / "classement"
    ranger_depots(depots, classement)

    deplaces, refuses = ranger_depots(depots, classement)

    assert deplaces == 0
    assert len(refuses) == 2
    assert len(list(classement.rglob("*.zip"))) == 2


def test_un_travail_deja_classe_n_est_jamais_ecrase(
    depots: Path, tmp_path: Path
) -> None:
    classement = tmp_path / "classement"
    ancien = classement / "UIN-2024-0137" / "UIN-2024-0137_tp3.zip"
    ancien.parent.mkdir(parents=True)
    ancien.write_text("ancienne version", encoding="utf-8")

    deplaces, refuses = ranger_depots(depots, classement)

    assert deplaces == 1
    assert "UIN-2024-0137_tp3.zip" in [fichier.name for fichier in refuses]
    assert ancien.read_text(encoding="utf-8") == "ancienne version"
    assert (depots / "UIN-2024-0137_tp3.zip").exists()


def test_la_sauvegarde_est_datee_et_la_purge_garde_les_plus_recentes(
    tmp_path: Path,
) -> None:
    source = tmp_path / "classement"
    source.mkdir()
    (source / "a.txt").write_text("a", encoding="utf-8")
    destination = tmp_path / "sauvegardes"
    for heure in range(1, 5):
        sauvegarder(source, destination, datetime(2026, 12, 1, heure, 0, 0))
    (destination / "autre.txt").touch()

    supprimees = purger(destination, garder=2)

    assert [archive.name for archive in supprimees] == [
        "veille_20261201_010000.zip",
        "veille_20261201_020000.zip",
    ]
    assert len(list(destination.iterdir())) == 3


def test_la_purge_refuse_de_tout_supprimer(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="au moins 1"):
        purger(tmp_path, garder=0)


def test_l_option_du_ping_depend_du_systeme(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "platform", "linux")
    assert commande_ping("127.0.0.1", 2)[:2] == ["ping", "-c"]

    monkeypatch.setattr(sys, "platform", "win32")
    assert commande_ping("127.0.0.1", 2)[:2] == ["ping", "-n"]


@pytest.mark.parametrize("adresse", ["", "   ", "-f"])
def test_une_adresse_vide_ou_en_forme_d_option_est_refusee(adresse: str) -> None:
    with pytest.raises(ValueError, match="Adresse incorrecte"):
        repond_au_ping(adresse)
