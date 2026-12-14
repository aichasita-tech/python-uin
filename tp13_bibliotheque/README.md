# TP13 - Bibliothèque : SQLite puis PostgreSQL

Lancer :
- `uv run bibliotheque sqlite` (base en mémoire)
- `uv run bibliotheque postgres` : l'adresse de connexion est lue dans la variable
  d'environnement `BIBLIOTHEQUE_POSTGRES` (base `uin_python`, schéma `bibliotheque`).
Vérifier : `uv run ruff check`, `uv run mypy src tests`, `uv run pytest`

## Partie C : ce qu'il a fallu changer de SQLite vers PostgreSQL
1. `sqlite3.connect` devient `psycopg.connect`, avec l'adresse lue dans une variable d'environnement.
2. Les marqueurs de paramètres `?` deviennent `%s`.
3. `INTEGER PRIMARY KEY AUTOINCREMENT` devient `INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY`.
4. `curseur.lastrowid` n'existe plus : on écrit `INSERT ... RETURNING id` puis `fetchone()`.
5. `LIKE` devient `ILIKE` : dans PostgreSQL, `LIKE` distingue majuscules et minuscules.
6. Les tables sont dans un schéma : `CREATE SCHEMA IF NOT EXISTS bibliotheque` et le préfixe `bibliotheque.`.
7. `TEXT` devient `VARCHAR(n)` (tailles choisies).
8. Les transactions : `with connexion:` valide avec SQLite ; avec psycopg il fermerait la
   connexion, donc on écrit `with connexion.transaction():`.
9. `PRAGMA foreign_keys = ON` disparaît : PostgreSQL vérifie toujours les clés étrangères.
10. L'exception de la base : `sqlite3.IntegrityError` devient `psycopg.errors.UniqueViolation`.
11. `executescript` n'existe pas : on exécute les instructions du schéma une par une.
12. Les valeurs lues sont converties avec `int()` et `str()` pour que mypy soit satisfait.

Comparaison des deux affichages : ils sont identiques (j'ai comparé les deux sorties avec `diff`).
Une différence apparaît au deuxième lancement : la base SQLite en mémoire repart vide, alors
que PostgreSQL conserve les données ; le scénario ajoute alors les livres une seconde fois.

## Question 9 (Partie D, question 1) : empêcher qu'un livre soit emprunté deux fois
Je l'ai fait par les deux. En Python, `emprunter` regarde d'abord s'il y a un emprunt en
cours : cela donne un message clair (LivreIndisponibleError). Dans la base, un index unique
partiel (`UNIQUE ... WHERE date_retour IS NULL`) interdit deux emprunts en cours pour le
même livre.
Si deux bibliothécaires enregistraient le même emprunt au même instant :
- avec le test Python seul, les deux pourraient lire « pas d'emprunt en cours » puis
  insérer chacun : le livre serait emprunté deux fois ;
- avec la contrainte seule, le second INSERT est refusé par la base : un seul emprunt reste ;
- avec les deux, le cas normal donne le message clair, et le cas simultané est arrêté par
  l'index ; le programme transforme l'erreur de la base en LivreIndisponibleError.

## Question 11 (Partie D, question 2) : où est le mot de passe ?
Nulle part dans le projet : il est dans la variable d'environnement
`BIBLIOTHEQUE_POSTGRES`, que le programme lit avec `os.environ`. J'ai cherché
l'adresse de connexion et le mot de passe dans tous les fichiers du projet : aucune trace.

## Question 12
Voir la liste des modifications de la partie C ci-dessus.
