# TP14 - Qualité de l'internet mobile à Niamey

Préparer le fichier (une seule fois) : `uv run python fabriquer_mesures.py`
Lancer l'analyse : `uv run python analyse.py` (écrit `debit_par_operateur.png` et `debit_par_heure.png`)
Vérifier : `uv run ruff check`, `uv run mypy analyse.py test_analyse.py`, `uv run pytest`

À rendre : `analyse.py`, `test_analyse.py` et les deux graphiques. `mesures.csv` n'est pas modifié.

## Partie A, question 3 : les lignes sans latence
Je les conserve. Une ligne sans latence a un débit valable ; les moyennes et les médianes de
pandas ignorent les valeurs manquantes. Les supprimer ferait perdre des mesures de débit
sans rien gagner.

## Partie B, question 3 : le plus grand écart entre opérateurs
Le programme affiche le quartier et l'écart : c'est Plateau (environ 4,57 Mbit/s entre
SahelTel et Kaoura Mobile).

## Partie B, question 5 : les heures les plus chargées
Le réseau est le plus chargé de 19 h à 22 h : c'est là que le débit moyen est le plus bas.

## Partie D : le test
`test_analyse.py` teste `taux_degrades` (la fonction de la question 7) sur cinq lignes
construites dans le test, et vérifie qu'un débit de 2 Mbit/s exactement n'est pas dégradé.
