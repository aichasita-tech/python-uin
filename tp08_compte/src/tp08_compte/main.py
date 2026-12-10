"""Programme principal du compte mobile : menu et historique."""

from tp08_compte.erreurs import CompteError
from tp08_compte.operations import deposer, retirer, transferer
from tp08_compte.saisie import saisir_montant

TITULAIRE = "Titulaire exemple"
SOLDE_INITIAL = 50_000


def main() -> None:
    """Affiche le menu, exécute les opérations et tient l'historique."""
    solde = SOLDE_INITIAL
    historique: list[str] = []
    print(f"Compte mobile de {TITULAIRE}")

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
                    print(f"Solde : {solde} FCFA")
                case "2":
                    montant = saisir_montant("Montant à déposer : ")
                    solde = deposer(solde, montant)
                    historique.append(f"Dépôt de {montant} FCFA")
                case "3":
                    montant = saisir_montant("Montant à retirer : ")
                    solde = retirer(solde, montant)
                    historique.append(f"Retrait de {montant} FCFA")
                case "4":
                    numero = input("Numéro du bénéficiaire : ").strip()
                    montant = saisir_montant("Montant à transférer : ")
                    solde = transferer(solde, montant, numero)
                    historique.append(f"Transfert de {montant} FCFA vers {numero}")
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
    print("Historique des opérations réussies :")
    if historique:
        for ligne in historique:
            print(f"  {ligne}")
    else:
        print("  aucune")
    print(f"Solde final : {solde} FCFA. Jazakoumoullahou Khayran !")


if __name__ == "__main__":
    main()
