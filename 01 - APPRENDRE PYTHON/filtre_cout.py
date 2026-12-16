# --- 1. Définition du coût de la requête ---
# On utilise un float (nombre décimal) pour représenter un coût en euros/dollars
cout_requete = 0.03

# --- 2. Contrôle du coût avec des conditions ---
# On vérifie du cas le plus cher au cas le moins cher
if cout_requete > 0.10:
    print("Requête bloquée : coût trop élevé.")
elif cout_requete > 0.02:
    print("Requête acceptée (coût modéré).")
else:
    print("Requête acceptée (coût très faible).")
