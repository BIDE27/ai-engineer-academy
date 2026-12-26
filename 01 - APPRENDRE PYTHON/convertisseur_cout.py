# --- 1. Entrées (Données de test) ---
# Taux de change USD -> EUR et liste des factures en dollars
taux = 0.9
factures_usd = [20, 30, 40]

# --- 2. Fonction réutilisable de conversion ---
# On nomme clairement le paramètre (montant_usd) et on passe aussi le taux
def convertir_en_euros(montant_usd, taux_change):
    return round(montant_usd * taux_change, 2)

# --- 3. Conversion et calcul du total ---
total_euros = 0

for facture in factures_usd:
    montant_euros = convertir_en_euros(facture, taux)
    print(f"{facture} USD -> {montant_euros} EUR")
    # On ajoute chaque facture convertie au total
    total_euros = total_euros + montant_euros

# --- 4. Affichage du total final ---
print("Total en euros :", round(total_euros, 2), "EUR")
