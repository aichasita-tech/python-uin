"""Tests du panier d'achats."""

import pytest

from tp12_panier.panier import ArticleAbsentError, Panier, QuantiteInvalideError


@pytest.fixture
def panier() -> Panier:
    """Un panier contenant 5 sacs de riz à 600 FCFA et 2 sacs de sucre à 850 FCFA."""
    panier = Panier()
    panier.ajouter("riz", 600, 5)
    panier.ajouter("sucre", 850, 2)
    return panier


def test_ajouter_un_article_nouveau_l_ajoute_au_panier(panier: Panier) -> None:
    panier.ajouter("lait", 500, 3)

    assert len(panier) == 3
    assert panier.quantite("lait") == 3


def test_ajouter_un_article_deja_present_additionne_les_quantites(
    panier: Panier,
) -> None:
    panier.ajouter("riz", 600, 3)

    assert panier.quantite("riz") == 8
    assert len(panier) == 2


@pytest.mark.parametrize(("prix", "quantite"), [(0, 1), (-600, 1), (600, 0), (600, -2)])
def test_un_prix_ou_une_quantite_incorrects_sont_refuses(
    panier: Panier, prix: int, quantite: int
) -> None:
    with pytest.raises(QuantiteInvalideError):
        panier.ajouter("riz", prix, quantite)

    assert panier.quantite("riz") == 5
    assert len(panier) == 2


def test_retirer_une_partie_de_la_quantite_la_diminue(panier: Panier) -> None:
    panier.retirer("riz", 2)

    assert panier.quantite("riz") == 3
    assert len(panier) == 2


def test_retirer_toute_la_quantite_fait_disparaitre_l_article(panier: Panier) -> None:
    panier.retirer("sucre", 2)

    assert panier.quantite("sucre") == 0
    assert len(panier) == 1


def test_retirer_un_article_absent_est_refuse_et_ne_change_rien(
    panier: Panier,
) -> None:
    with pytest.raises(ArticleAbsentError, match="lait"):
        panier.retirer("lait")

    assert len(panier) == 2
    assert panier.calculer_total() == 4_700


def test_retirer_plus_que_la_quantite_presente_est_refuse_et_ne_change_rien(
    panier: Panier,
) -> None:
    with pytest.raises(QuantiteInvalideError):
        panier.retirer("riz", 6)

    assert panier.quantite("riz") == 5
    assert panier.calculer_total() == 4_700


def test_le_total_additionne_prix_fois_quantite(panier: Panier) -> None:
    assert panier.calculer_total() == 5 * 600 + 2 * 850


def test_sous_le_premier_seuil_le_net_est_egal_au_total(panier: Panier) -> None:
    assert panier.calculer_net() == 4_700


@pytest.mark.parametrize(
    ("prix", "net"), [(10_000, 19_000), (25_000, 45_000), (50_000, 90_000)]
)
def test_le_net_deduit_la_remise_aux_seuils_et_au_dela(prix: int, net: int) -> None:
    panier = Panier()
    panier.ajouter("article", prix, 2)

    assert panier.calculer_net() == net


def test_un_panier_vide_est_vide_et_son_total_est_nul() -> None:
    panier = Panier()

    assert len(panier) == 0
    assert panier.calculer_total() == 0
    assert panier.calculer_net() == 0
