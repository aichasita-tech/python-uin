# TP7 - Groupes du projet intégrateur

Lancer : `uv run groupes` ou `uv run groupes 4` (taille des groupes en argument).

## Question 1 : random et la graine
Les groupes changent à chaque lancement, car Python choisit une graine différente à
chaque fois. Avec `random.seed(42)` on obtient toujours les mêmes groupes. On fixe la
graine pour tester ou reproduire un résultat (un test automatique, une démonstration).
On ne la fixe surtout pas pour le vrai tirage : le résultat serait prévisible et
chacun pourrait refaire le tirage jusqu'à tomber dans le groupe voulu.

## Question 2 : pourquoi jours_restants reçoit la date du jour
Pour que le résultat ne dépende que des arguments : avec les mêmes dates, la fonction
donne toujours la même réponse. On peut donc la tester avec des dates fixes (le résultat
attendu ne change pas d'un jour à l'autre). Si elle appelait `date.today()`, son
résultat changerait chaque jour et on ne pourrait pas écrire de test fiable.

## Question 3 : Ruff
Après `uv add --dev ruff`, `uv run ruff check` affiche "All checks passed!" sur cette
version. À relancer sur ta machine après toute modification.
