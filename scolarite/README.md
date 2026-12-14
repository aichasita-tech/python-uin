# Fil rouge - scolarite (étape 13 : SQLite et PostgreSQL)

Trois réalisations du même contrat `Stockage` : `StockageCSV`, `StockageSQLite`,
`StockagePostgres`. Le choix se fait avec la variable `SCOLARITE_STOCKAGE`
(`csv` par défaut, `sqlite` ou `postgres`).

Lancer (depuis ce dossier) :
- `uv run scolarite`
- `uv run scolarite-importer csv sqlite` puis `SCOLARITE_STOCKAGE=sqlite uv run scolarite`
- PostgreSQL : définir `SCOLARITE_POSTGRES` (adresse de connexion, avec le mot de passe,
  jamais écrite dans un fichier du projet), puis `uv run scolarite-importer csv postgres`

Vérifier : `uv run ruff format`, `uv run ruff check`, `uv run mypy src tests`, `uv run pytest`
