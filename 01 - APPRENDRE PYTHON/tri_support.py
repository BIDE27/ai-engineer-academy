# --- 1. Entrées (Données de test) ---
# On teste avec un client non VIP et une urgence faible (1)
client_vip = False
niveau_urgence = 1

# --- 2. Règles de tri de la demande ---
# Cas 1 : Client VIP ou urgence critique (>= 10)
if client_vip or niveau_urgence >= 10:
    print("Transfert immédiat vers un humain.")
# Cas 2 : Urgence moyenne (entre 5 et 9)
elif niveau_urgence >= 5:
    print("Traitement prioritaire par l'IA.")
# Cas 3 : Tous les autres cas (urgence < 5)
else:
    print("Mise en file d'attente normale.")
