# TP2 : ticket de caisse pour un article.
BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5  # en pourcentage
LARGEUR = 36

client = input("Nom du client : ").strip().title()
article = input("Nom de l'article : ").strip().upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

brut = prix * quantite
# On utilise // pour garder un nombre entier de francs (quotient entier).
remise = brut * TAUX_REMISE // 100
net = brut - remise

prix_txt = f"{prix:_}".replace("_", " ")
brut_txt = f"{brut:_}".replace("_", " ")
remise_txt = f"{remise:_}".replace("_", " ")
net_txt = f"{net:_}".replace("_", " ")

print("=" * LARGEUR)
print(f"{BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"Article : {article}")
print(f"{'Prix unitaire :':<16}{prix_txt:>15} FCFA")
print(f"{'Quantité :':<16}{quantite:>15}")
print(f"{'Montant brut :':<16}{brut_txt:>15} FCFA")
print(f"{f'Remise ({TAUX_REMISE} %) :':<16}{remise_txt:>15} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER :':<16}{net_txt:>15} FCFA")
print("=" * LARGEUR)
print(f"{'Jazakoumoullahou Khayran !':^{LARGEUR}}")
