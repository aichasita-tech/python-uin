"""Tests du catalogue de la bibliothèque (SQLite, base en mémoire)."""

import sqlite3
from collections.abc import Iterator

import pytest

from tp13_bibliotheque.erreurs import (
    EmpruntInconnuError,
    LivreInconnuError,
    LivreIndisponibleError,
)
from tp13_bibliotheque.stockage_sqlite import Catalogue


@pytest.fixture
def catalogue() -> Iterator[Catalogue]:
    """Un catalogue sur une base en mémoire, contenant trois livres."""
    connexion = sqlite3.connect(":memory:")
    catalogue = Catalogue(connexion)
    catalogue.creer_tables()
    catalogue.ajouter_livre("Les Soleils des indépendances", "Ahmadou Kourouma")
    catalogue.ajouter_livre("Le Petit Prince", "Antoine de Saint-Exupéry")
    catalogue.ajouter_livre("Allah n'est pas obligé", "Ahmadou Kourouma")
    yield catalogue
    connexion.close()


def test_ajouter_un_livre_renvoie_l_identifiant_attribue_par_la_base(
    catalogue: Catalogue,
) -> None:
    livre = catalogue.ajouter_livre("Sous l'orage", "Seydou Badian")

    assert livre.identifiant == 4
    assert catalogue.chercher_livres("orage") == [livre]


def test_chercher_par_titre_ou_par_auteur(catalogue: Catalogue) -> None:
    par_auteur = catalogue.chercher_livres("kourouma")
    par_titre = catalogue.chercher_livres("prince")

    assert [livre.identifiant for livre in par_auteur] == [1, 3]
    assert [livre.titre for livre in par_titre] == ["Le Petit Prince"]
    assert catalogue.chercher_livres("introuvable") == []


def test_un_livre_emprunte_ne_peut_pas_l_etre_une_seconde_fois(
    catalogue: Catalogue,
) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-12-01")

    with pytest.raises(LivreIndisponibleError, match="déjà emprunté"):
        catalogue.emprunter(1, "UIN-2024-0021", "2026-12-02")


def test_un_emprunt_refuse_ne_laisse_aucune_trace(catalogue: Catalogue) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-12-01")

    with pytest.raises(LivreIndisponibleError):
        catalogue.emprunter(1, "UIN-2024-0021", "2026-12-02")

    empruntes = catalogue.livres_empruntes()
    assert len(empruntes) == 1
    assert empruntes[0][1].matricule == "UIN-2024-0137"


def test_un_livre_inconnu_ne_peut_pas_etre_emprunte(catalogue: Catalogue) -> None:
    with pytest.raises(LivreInconnuError):
        catalogue.emprunter(99, "UIN-2024-0137", "2026-12-01")

    assert catalogue.livres_empruntes() == []


def test_un_livre_rendu_peut_etre_emprunte_de_nouveau(catalogue: Catalogue) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-12-01")
    catalogue.rendre(1, "2026-12-05")

    catalogue.emprunter(1, "UIN-2024-0021", "2026-12-06")

    empruntes = catalogue.livres_empruntes()
    assert [(e.matricule, e.date_retour) for _, e in empruntes] == [
        ("UIN-2024-0021", None)
    ]


def test_rendre_un_livre_non_emprunte_est_refuse(catalogue: Catalogue) -> None:
    with pytest.raises(EmpruntInconnuError):
        catalogue.rendre(2, "2026-12-05")


def test_les_emprunts_sont_comptes_par_auteur(catalogue: Catalogue) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-12-01")
    catalogue.rendre(1, "2026-12-02")
    catalogue.emprunter(3, "UIN-2024-0021", "2026-12-03")
    catalogue.emprunter(2, "UIN-2024-0092", "2026-12-04")

    assert catalogue.compter_emprunts_par_auteur() == {
        "Ahmadou Kourouma": 2,
        "Antoine de Saint-Exupéry": 1,
    }


def test_la_base_refuse_un_emprunt_pour_un_livre_qui_n_existe_pas(
    catalogue: Catalogue,
) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        catalogue.connexion.execute(
            "INSERT INTO emprunt (id_livre, matricule, date_emprunt) VALUES (99, 'X', '2026-12-01')"
        )


def test_la_base_refuse_deux_emprunts_en_cours_pour_le_meme_livre(
    catalogue: Catalogue,
) -> None:
    catalogue.emprunter(1, "UIN-2024-0137", "2026-12-01")

    with pytest.raises(sqlite3.IntegrityError):
        catalogue.connexion.execute(
            "INSERT INTO emprunt (id_livre, matricule, date_emprunt) VALUES (1, 'Y', '2026-12-02')"
        )
