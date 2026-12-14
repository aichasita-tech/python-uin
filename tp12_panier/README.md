# TP12 - Panier : trois fautes trouvées par les tests

Lancer les tests : `uv run pytest`
Vérifier : `uv run ruff check`, `uv run ruff format --check`, `uv run mypy src tests`

Avant correction, 4 tests échouaient (et 25 réussissaient). Ils désignent trois fautes.

## Faute 1 : le seuil de la grande remise n'est pas inclus
- Test qui échoue : `test_le_taux_de_remise_depend_du_montant_et_les_seuils_sont_inclus[50000-0.1]`
  - valeur attendue : `0.1` ; valeur obtenue : `0.05` (pour `calculer_taux_remise(50000)`)
- Le même défaut fait échouer `test_le_net_deduit_la_remise_aux_seuils_et_au_dela[25000-45000]`
  - attendu : `45000` ; obtenu : `47500`
- Correction : dans `calculer_taux_remise`, `montant > SEUIL_GRANDE_REMISE` devient
  `montant >= SEUIL_GRANDE_REMISE`. La docstring dit que les seuils sont inclus.

## Faute 2 : ajouter un article déjà présent remplace la quantité au lieu de l'ajouter
- Test qui échoue : `test_ajouter_un_article_deja_present_additionne_les_quantites`
  - valeur attendue : `panier.quantite("riz") == 8` (5 déjà présents + 3) ; valeur obtenue : `3`
- Correction : dans `ajouter`, on lit la quantité déjà présente (0 si l'article est nouveau)
  et on enregistre `presente + quantite`.

## Faute 3 : un article retiré en entier reste dans le panier
- Test qui échoue : `test_retirer_toute_la_quantite_fait_disparaitre_l_article`
  - valeur attendue : `len(panier) == 1` ; valeur obtenue : `2`
  (la ligne du sucre reste avec une quantité de 0)
- Correction : dans `retirer`, si la quantité retirée est égale à la quantité présente,
  on supprime la ligne (`del self._lignes[nom]`).

## Après correction
29 tests réussissent ; Ruff et mypy ne signalent rien.
