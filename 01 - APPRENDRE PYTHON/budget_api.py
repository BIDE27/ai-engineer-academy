# --- 1. Entrées (Données de test) ---
# Budget de départ pour la journée et coût d'un appel IA (en euros)
budget = 10
cout_appel = 2

# --- 2. Simulation des appels tant que le budget suffit ---
# On compare toujours à la variable cout_appel (et non à un chiffre fixe)
while budget >= cout_appel:
    print("Vous pouvez encore lancer un appel.")
    # On déduit le coût de l'appel pour éviter une boucle infinie
    budget = budget - cout_appel
    print("Budget restant :", budget, "euros")

# --- 3. Alerte quand le budget est épuisé ---
print("Alerte ! Pas assez d'argent pour lancer un nouvel appel.")
