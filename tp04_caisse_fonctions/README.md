# TP4 - Caisse en fonctions

## Question 11 (Partie D : essai dans le mode interactif)
Avec `uv run python` puis `from main import calculer_remise` :
- calculer_remise(10000) donne 0 (sous le premier seuil)
- calculer_remise(30000) donne 1500 (5 %)
- calculer_remise(60000) donne 6000 (10 %)

Ce sont les résultats attendus. Avec la version du TP3 c'était impossible : tout le code
était au niveau du fichier, sans fonction. Importer le fichier l'aurait exécuté en entier
(donc posé les questions input) et il n'y avait aucune fonction à appeler seule.
Ici le test `if __name__ == "__main__"` empêche le programme de démarrer à l'import.
