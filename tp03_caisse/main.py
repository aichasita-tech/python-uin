# TP3 : caisse avec plusieurs articles, remise et mode de paiement.
SEUIL_REMISE_1 = 50_000
TAUX_REMISE_1 = 10
SEUIL_REMISE_2 = 20_000
TAUX_REMISE_2 = 5
FRAIS_MOBILE = 1  # pourcentage

total = 0
nombre_articles = 0

while True:
    nom = input("Article (vide pour terminer) : ").strip()
    if not nom:
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix et quantité doivent être positifs : article ignoré.")
        continue
    montant = prix * quantite
    total += montant
    nombre_articles += 1
    print(f"{nom.upper():<16}{quantite:>4}{prix:>10}{montant:>10}")

if nombre_articles == 0:
    print("Aucun article saisi.")
else:
    if total >= SEUIL_REMISE_1:
        remise = total * TAUX_REMISE_1 // 100
    elif total >= SEUIL_REMISE_2:
        remise = total * TAUX_REMISE_2 // 100
    else:
        remise = 0
    net = total - remise

    while True:
        mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide : tapez E, M ou C.")

    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = net * FRAIS_MOBILE // 100
        case "C":
            print("Montant inscrit au cahier du client.")

    net += frais
    print("-" * 36)
    print(f"Articles : {nombre_articles}")
    print(f"Montant brut : {total} FCFA")
    print(f"Remise : {remise} FCFA")
    print(f"Frais : {frais} FCFA")
    print(f"NET À PAYER : {net} FCFA")
