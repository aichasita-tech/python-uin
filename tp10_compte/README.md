# TP10 - Compte mobile avec des classes

Lancer : `uv run compte`

## Question 5 (Partie B, historique) : pourquoi renvoyer une copie ?
Si la propriété renvoyait la vraie liste, n'importe quel code extérieur pourrait faire
`compte.historique.append(...)` ou `.clear()` et fausser l'historique sans passer par
les opérations. Avec une copie, on peut la trier ou la filtrer sans rien dérégler.

## Question 9 (Partie D) : fonction retirer(solde, montant) ou méthode retirer(self, montant)
La fonction du chapitre 8 renvoie le nouveau solde : l'appelant peut oublier d'écrire
`solde = retirer(solde, montant)`, et le retrait est alors perdu sans erreur.
Avec la méthode, le solde est modifié dans l'objet lui-même : il n'y a rien à oublier.

## Question 10 : modifier le solde depuis l'extérieur
`compte.solde = 1000000` provoque une AttributeError : la propriété n'a pas de setter.
`compte._solde = 1000000` fonctionne pourtant. En Python, le tiret bas devant le nom est
une convention qui dit "interne, n'y touchez pas" ; Python ne l'interdit pas.
La protection est donc une règle entre programmeurs, pas une barrière technique.

## Question 11 : la classe contient-elle print ou input ?
Non, et elle ne devrait pas : la classe Compte s'occupe seulement des règles du compte.
L'affichage et la saisie sont dans main.py. Ainsi la classe peut être testée et réutilisée
avec une autre interface (graphique, web) sans rien changer.
