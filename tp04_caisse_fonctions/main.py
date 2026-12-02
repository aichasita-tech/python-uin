"""TP4 : la caisse du TP3, réorganisée en fonctions."""

SEUIL_REMISE_1 = 50_000
TAUX_REMISE_1 = 0.10
SEUIL_REMISE_2 = 20_000
TAUX_REMISE_2 = 0.05
FRAIS_MOBILE = 0.01
LARGEUR = 36


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise (0.10, 0.05 ou 0) selon le montant brut."""
    if montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1
    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs entiers pour un montant brut."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais : 1 % du net pour le paiement mobile, sinon 0."""
    if mode == "M":
        return round(net * FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande tant que l'entier saisi n'est pas strictement positif."""
    while True:
        valeur = int(input(f"{message} : "))
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C"."""
    while True:
        mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide : tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"{article.upper():<16}{quantite:>4}{prix_unitaire:>10}{montant:>10}")


def afficher_recapitulatif(
    nombre_articles: int, brut: int, remise: int, frais: int, net: int
) -> None:
    """Affiche le bas du ticket."""
    print("-" * LARGEUR)
    print(f"Articles : {nombre_articles}")
    print(f"Montant brut : {formater_montant(brut)}")
    print(f"Remise : {formater_montant(remise)}")
    print(f"Frais : {formater_montant(frais)}")
    print(f"NET À PAYER : {formater_montant(net)}")


def main() -> None:
    """Enchaîne la saisie des articles, le calcul et l'affichage."""
    total = 0
    nombre_articles = 0

    while True:
        nom = input("Article (vide pour terminer) : ").strip()
        if not nom:
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA)")
        quantite = saisir_entier_positif("Quantité")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    frais = calculer_frais(net, mode)
    afficher_recapitulatif(nombre_articles, total, remise, frais, net + frais)


if __name__ == "__main__":
    main()
