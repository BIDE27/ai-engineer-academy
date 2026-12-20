# --- 1. Entrées (Historique des requêtes IA) ---
# Liste de 3 dictionnaires : chaque dictionnaire a les mêmes clés ("text" et "reussite")
requetes = [
    {"text": "Je veux un livre A", "reussite": "Oui"},
    {"text": "Je veux un livre B", "reussite": "Non"},
    {"text": "Je veux un livre C", "reussite": "Non"}
]

# --- 2. Filtrage et affichage des requêtes en échec ---
# On parcourt chaque requête une par une
for requete in requetes:
    # On vérifie si la requête a échoué
    if requete["reussite"] == "Non":
        print("L'ingénieur analyse la requête :", requete["text"])
