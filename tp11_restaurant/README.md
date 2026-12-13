# TP11 - Restaurant universitaire

Lancer : `uv run restaurant`

## Question 9 : Boursier hérite d'EtudiantRestaurant
Oui, c'est justifié par la relation « est un » : un boursier est un étudiant, avec un
avantage en plus. On y gagne de ne pas répéter le calcul du tarif étudiant : Boursier
appelle `super().calculer_prix(...)` puis divise par deux. Si le tarif étudiant change
(60 % devient 55 %), le tarif boursier suit tout seul.

## Question 10 : héritage ou composition ?
Entre Commande et Client, c'est une composition (relation « a un ») : une commande a un
client. Une commande n'est pas un client. Entre Commande et Plat, c'est aussi une
composition : une commande a des plats (une liste de plats).

## Question 11 : essais avec la classe abstraite
- `Client("Moussa")` : TypeError : "Can't instantiate abstract class Client without an
  implementation for abstract method 'calculer_prix'".
- Après avoir retiré `calculer_prix` de Visiteur, `Visiteur("Moussa")` provoque la même
  erreur : Visiteur n'a plus implémenté la méthode abstraite, elle devient abstraite
  à son tour et on ne peut plus créer d'objet.
Une classe abstraite oblige chaque classe concrète à fournir la méthode et l'erreur se
produit tout de suite, à la création de l'objet, et non plus tard au milieu du programme.
