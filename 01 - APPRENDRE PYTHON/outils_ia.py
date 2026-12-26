import datetime

# --- 1. Définition de la fonction réutilisable ---
# Pas d'accent dans les noms de fonctions Python (qualite au lieu de qualité)
def evaluer_qualite(note):
    # Récupère la date et l'heure actuelles au format lisible
    horodatage = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    # Règles logiques du score le plus élevé au plus faible
    if note >= 60:
        return f"[{horodatage}] Note {note}% -> Verdict : Validée"
    elif note >= 30:
        return f"[{horodatage}] Note {note}% -> Verdict : À vérifier"
    else:
        return f"[{horodatage}] Note {note}% -> Verdict : Rejetée"

# --- 2. Entrées (Notes de test) ---
notes_a_tester = [85, 45, 15]

# --- 3. Exécution de la fonction sur chaque note ---
for note in notes_a_tester:
    verdict = evaluer_qualite(note)
    print(verdict)
