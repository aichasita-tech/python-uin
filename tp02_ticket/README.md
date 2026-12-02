# TP2 - Ticket de caisse

## Question 5
Si on saisit 850,5 pour le prix, int() échoue : ValueError: invalid literal for int() with base 10: '850,5'.
int() n'accepte que des chiffres entiers, pas de virgule ni de point.

## Question 6
Sans int() sur la quantité, input renvoie une chaîne "6". Le programme ne s'arrête pas
à la lecture, mais à la ligne du calcul prix * quantite... (à vérifier sur ta machine et
à décrire avec tes mots).
