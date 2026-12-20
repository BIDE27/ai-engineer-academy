# --- 1. Entrées (Catalogue des modèles IA) ---
# Liste de dictionnaires : chaque dictionnaire représente un modèle et ses informations
modeles = [
    {"nom": "Gemini Helium", "fournisseur": "Google", "offre": "Gratuite"},
    {"nom": "Claude Opus 5.5", "fournisseur": "Anthropic", "offre": "Payante"},
    {"nom": "GPT-6 Astra", "fournisseur": "OpenAI", "offre": "Payante"}
]

# --- 2. Affichage du catalogue ---
# On parcourt chaque modèle de la liste pour afficher ses caractéristiques
for modele in modeles:
    print("Nom :", modele["nom"], "| Fournisseur :", modele["fournisseur"], "| Offre :", modele["offre"])
