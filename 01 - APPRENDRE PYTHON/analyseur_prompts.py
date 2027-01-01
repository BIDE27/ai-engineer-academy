import json

# --- 1. Entrées (Liste des requêtes IA) ---
# Le coût est un float (nombre décimal) pour pouvoir l'additionner sans erreur
liste_prompts = [
    {"texte": "C'est quoi un ordinateur", "cout": 0.5, "statut": "reussite"},
    {"texte": "Qui a créé l'ordinateur", "cout": 0.8, "statut": "reussite"},
    {"texte": "Comment fonctionne l'ordinateur", "cout": 1.0, "statut": "echec"},
    {"texte": "Explique-moi le RAG", "cout": 0.7, "statut": "reussite"}
]

chemin_rapport = "01 - APPRENDRE PYTHON/rapport_analyse.json"

# --- 2. Fonction réutilisable de calcul du coût total ---
def calculer_cout_total(requetes):
    total = 0.0
    for requete in requetes:
        total = total + requete["cout"]
    return round(total, 2)

# --- 3. Parcours des requêtes pour produire le bilan ---
nb_reussites = 0
nb_echecs = 0

for requete in liste_prompts:
    if requete["statut"] == "reussite":
        nb_reussites = nb_reussites + 1
    else:
        nb_echecs = nb_echecs + 1

bilan = {
    "total_requetes": len(liste_prompts),
    "reussites": nb_reussites,
    "echecs": nb_echecs,
    "cout_total_usd": calculer_cout_total(liste_prompts)
}

# --- 4. Sauvegarde du bilan dans le fichier JSON ---
with open(chemin_rapport, "w", encoding="utf-8") as fichier:
    json.dump(bilan, fichier, ensure_ascii=False, indent=2)
print("Rapport sauvegardé dans :", chemin_rapport)

# --- 5. Relecture sécurisée et affichage du bilan ---
try:
    with open(chemin_rapport, "r", encoding="utf-8") as fichier:
        rapport_relu = json.load(fichier)

    print("----- BILAN D'AUDIT IA -----")
    print("Total des requêtes :", rapport_relu["total_requetes"])
    print("Réussites          :", rapport_relu["reussites"])
    print("Échecs             :", rapport_relu["echecs"])
    print("Coût total (USD)   :", rapport_relu["cout_total_usd"])
    print("----------------------------")
except FileNotFoundError:
    print(f"Erreur : le fichier {chemin_rapport} est introuvable.")
except KeyError as erreur:
    print(f"KeyError : la clé {erreur} est absente du rapport JSON.")
