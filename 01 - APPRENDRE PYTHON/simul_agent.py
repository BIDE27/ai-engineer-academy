# --- 1. Entrées (Données de test) ---
# Nombre total de messages clients à traiter
nombre_messages = 5

# --- 2. Traitement en boucle ---
# On parcourt chaque message de 1 jusqu'à nombre_messages inclus
for numero in range(1, nombre_messages + 1):
    print(f"Traitement en cours. Message numéro {numero}")

# --- 3. Message final ---
# Affiché une seule fois lorsque la boucle est complètement terminée
print("Traitement terminé.")
