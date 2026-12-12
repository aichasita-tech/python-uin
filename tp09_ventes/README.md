# TP9 - Analyse des ventes (fichiers)

Lancer (depuis ce dossier) : `uv run ventes`. Les résultats sont écrits dans `sorties/`.

## Question 1 : chiffre_par_jour.csv dans un tableur
Les colonnes sont séparées par des points-virgules, ce qui est le séparateur attendu
par un tableur réglé en français. Avec la virgule comme séparateur, sur une machine
en français, le tableur ne reconnaîtrait pas les colonnes : toute la ligne se
retrouverait dans une seule cellule (la virgule sert déjà de séparateur décimal).

## Question 2 : lancer le programme depuis le dossier src
Le programme affiche "Fichier des ventes introuvable : donnees/ventes.csv" et se
termine avec le code de retour 1. Le chemin `donnees/ventes.csv` est relatif au dossier
depuis lequel on lance le programme, et non à l'emplacement du fichier Python : depuis
`src`, le dossier `donnees` n'existe pas.

## Question 3 : lancer le programme deux fois
Non, le rapport n'est pas en double. J'ai ouvert rapport.txt en mode "w" : le contenu
est remplacé à chaque exécution. Le mode "a" aurait ajouté un deuxième rapport à la
suite du premier. Ici le rapport est refait en entier à chaque fois, donc "w".
