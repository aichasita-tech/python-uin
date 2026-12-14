# Fil rouge - scolarite (étape 12 : tests et qualité)

Le code de l'application est celui de l'étape 11 : aucune ligne n'a changé.
On a ajouté la série de 61 tests (dossier `tests/`) et la configuration de qualité
(pytest, Ruff, mypy en mode strict) dans `pyproject.toml`.

Vérifier : `uv run ruff format`, `uv run ruff check`, `uv run mypy src tests`, `uv run pytest`
Couverture : `uv run pytest --cov=scolarite --cov-report=term-missing`
La suite du fil rouge (SQLite et PostgreSQL) est dans `scolarite` (étape 13).
