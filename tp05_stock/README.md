# TP5 - Stock

## Question 8 (Partie C : mettre à jour un tuple)
Un tuple est immuable : on ne peut pas changer sa quantité. On crée donc un nouveau
tuple (nom, prix, quantite - vendue) et on le range à la même position dans la liste :
`stock[position] = (nom, prix, nouvelle_quantite)`.

## Question 10 (Partie E : sort ou sorted)
J'ai utilisé `sorted` : il renvoie une nouvelle liste et laisse le stock dans son ordre.
Avec `sort`, la liste reçue aurait été modifiée sur place (et la fonction aurait renvoyé None).

## Question 11 (Partie E : vendre modifie-t-elle la liste ?)
Oui, `vendre` modifie la liste reçue (elle remplace un tuple par un autre). La docstring
l'indique : "Modifie la liste reçue".
