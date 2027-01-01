import json

# --- 1. Entrées (Configuration de l'assistant IA) ---
config_assistant = {
    "nom": "Gemini",
    "modele": "Gemini Helium",
    "temperature": 0.5
}

chemin_fichier = "01 - APPRENDRE PYTHON/assistant_config.json"

# --- 2. Sauvegarde dans le fichier JSON ---
# "w" écrit le fichier ; indent=2 le rend lisible ; ensure_ascii=False garde les accents
with open(chemin_fichier, "w", encoding="utf-8") as fichier:
    json.dump(config_assistant, fichier, ensure_ascii=False, indent=2)
print("Configuration sauvegardée dans :", chemin_fichier)

# --- 3. Relecture du fichier JSON ---
# "r" lit le fichier ; try/except protège contre un fichier introuvable
try:
    with open(chemin_fichier, "r", encoding="utf-8") as fichier:
        config_relue = json.load(fichier)
    print("Configuration relue :", config_relue)
except FileNotFoundError:
    print("Erreur : fichier introuvable.")
