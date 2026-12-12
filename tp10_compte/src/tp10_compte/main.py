"""Programme principal du compte mobile : menu et historique."""

from tp10_compte.erreurs import CompteError
from tp10_compte.modeles import Compte
from tp10_compte.saisie import saisir_montant

DEPOT_INITIAL = 50_000


def afficher_historique(compte: Compte) -> None:
    """Affiche les opérations réussies, de la plus ancienne à la plus récente."""
    print("Historique des opérations réussies :")
    operations = compte.historique
    if operations:
        for operation in operations:
            print(f"  {operation}")
    else:
        print("  aucune")


def main() -> None:
    """Affiche le menu, exécute les opérations et affiche l'historique à la sortie."""
    compte = Compte("Titulaire exemple", "12345678")
    compte.deposer(DEPOT_INITIAL)
    print(compte)

    while True:
        print()
        print("1. Consulter le solde")
        print("2. Déposer")
        print("3. Retirer")
        print("4. Transférer")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    print(compte)
                case "2":
                    compte.deposer(saisir_montant("Montant à déposer : "))
                case "3":
                    compte.retirer(saisir_montant("Montant à retirer : "))
                case "4":
                    numero = input("Numéro du bénéficiaire : ").strip()
                    compte.transferer(saisir_montant("Montant à transférer : "), numero)
                case "0":
                    break
                case _:
                    print("Choix invalide : tapez 1, 2, 3, 4 ou 0.")
        except CompteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print()
            print("Programme interrompu au clavier.")
            break

    print()
    afficher_historique(compte)
    print(f"Solde final : {compte.solde} FCFA. Jazakoumoullahou Khayran !")


if __name__ == "__main__":
    main()
