# TP8 - Compte mobile (exceptions)

Lancer : `uv run compte`

## Partie E, question 1 : qui lève, qui capture ?

| Cas | Fonction qui lève l'exception | Fonction qui la capture |
|---|---|---|
| Montant en lettres | `int()` lève ValueError | `saisir_montant` (elle redemande) |
| Montant négatif | `verifier_montant`, appelée par `deposer`/`retirer` : MontantInvalideError | `main` (`except CompteError`) |
| Retrait supérieur au solde | `retirer` : SoldeInsuffisantError | `main` |
| Numéro de sept chiffres | `transferer` : NumeroInvalideError | `main` |
| Ctrl+C | `input` (Python lève KeyboardInterrupt) | `main` (`except KeyboardInterrupt`) |

## Partie E, question 2 : except CompteError ou except Exception ?

Avec `except Exception`, une faute de frappe dans un nom de variable (NameError) est
capturée aussi : l'utilisateur voit "Opération refusée : name 'sold' is not defined",
un message qui ressemble à un refus normal alors que c'est un bug du programme.
Avant, le programme s'arrêtait avec un traceback qui indiquait la ligne fautive.
Conclusion : on ne capture que les exceptions qu'on sait traiter (ici celles de
l'application, via CompteError). Les vrais bugs doivent rester visibles.
