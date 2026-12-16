"""Tests de l'analyse des mesures."""

import pandas as pd
import pytest

from analyse import nettoyer, taux_degrades


@pytest.fixture
def mesures() -> pd.DataFrame:
    """Cinq mesures : deux de l'opérateur A, trois de l'opérateur B."""
    return pd.DataFrame(
        {
            "operateur": ["A", "A", "B", "B", "B"],
            "debit": [1.0, 3.0, 1.5, 2.0, 4.0],
        }
    )


def test_le_taux_de_mesures_degradees_est_un_pourcentage_par_operateur(
    mesures: pd.DataFrame,
) -> None:
    taux = taux_degrades(mesures)

    assert taux["A"] == pytest.approx(50.0)
    assert taux["B"] == pytest.approx(33.3)


def test_un_debit_de_exactement_deux_mbits_n_est_pas_degrade(
    mesures: pd.DataFrame,
) -> None:
    seulement_deux = mesures[mesures["debit"] == 2.0]

    assert taux_degrades(seulement_deux)["B"] == 0.0


def test_le_nettoyage_retire_les_doublons_et_les_lignes_sans_debit() -> None:
    brutes = pd.DataFrame(
        {
            "operateur": ["A", "A", "B", "C"],
            "debit": [1.0, 1.0, None, 5.0],
            "latence": [None, None, 80.0, None],
        }
    )

    propres = nettoyer(brutes)

    assert len(propres) == 2
    assert propres["latence"].isna().sum() == 2
