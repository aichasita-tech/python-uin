# Fil rouge - scolarite (UIN)

Application en ligne de commande de gestion des inscriptions et des résultats,
organisée en paquet (étapes 7 et 8).

- `donnees` : types, coefficients, données d'exemple
- `calculs` : calculs et contrôles, sans saisie ni affichage
- `affichage` : tout ce qui s'écrit à l'écran
- `erreurs`, `registre`, `saisie` : exceptions, recherche/enregistrement, saisie contrôlée (étape 8)
- `main` : le menu

Lancer : `uv run scolarite`
Vérifier : `uv run ruff check` puis `uv run mypy src`
