"""Tests des fonctions de calcul de la caisse : remises et frais de paiement."""

import pytest

from tp12_panier.panier import calculer_frais, calculer_taux_remise


@pytest.mark.parametrize(
    ("montant", "attendu"),
    [
        (0, 0.0),
        (19_999, 0.0),
        (20_000, 0.05),
        (20_001, 0.05),
        (49_999, 0.05),
        (50_000, 0.10),
        (50_001, 0.10),
    ],
)
def test_le_taux_de_remise_depend_du_montant_et_les_seuils_sont_inclus(
    montant: int, attendu: float
) -> None:
    assert calculer_taux_remise(montant) == attendu


@pytest.mark.parametrize(
    ("montant", "mode", "attendu"),
    [
        (1_250, "E", 0),
        (1_250, "e", 0),
        (1_250, "M", 12),
        (1_250, "m", 12),
        (99, "M", 0),
    ],
)
def test_les_frais_sont_nuls_en_especes_et_de_un_pour_cent_en_mobile(
    montant: int, mode: str, attendu: int
) -> None:
    assert calculer_frais(montant, mode) == attendu


def test_un_mode_de_paiement_inconnu_leve_une_erreur_qui_donne_le_mode() -> None:
    with pytest.raises(ValueError, match="X"):
        calculer_frais(1_000, "X")
