import json

# --- 1. Entrées (Chemin du fichier à lire) ---
chemin_fichier = "01 - APPRENDRE PYTHON/assistant_config.json"

# --- 2. Lecture sécurisée du fichier JSON ---
# On essaie d'ouvrir et lire le fichier sans faire planter le programme en cas d'erreur
try:
    with open(chemin_fichier, "r", encoding="utf-8") as fichier:
        config = json.load(fichier)

    # Affichage du nom et du modèle
    print("Nom de l'assistant :", config["nom"])
    print("Modèle utilisé :", config["modele"])

except FileNotFoundError:
    print(f"Erreur : le fichier {chemin_fichier} est introuvable.")

except KeyError as erreur:
    # 'erreur' contient le nom exact de la clé manquante
    print(f"KeyError : la clé {erreur} est absente du fichier JSON.")
