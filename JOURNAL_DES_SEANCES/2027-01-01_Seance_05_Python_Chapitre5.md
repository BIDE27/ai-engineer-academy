# 📅 Séance 05 — Module 01, Chapitre 5 : Fichiers, JSON et Gestion des Erreurs

**Date :** 1ᵉʳ janvier 2027  
**Module :** 01 — Apprendre Python  
**Chapitre :** Chapitre 5 — Fichiers, JSON et Gestion des Erreurs (`try/except`, Traceback) (**VALIDÉ ✅**)  
**Note Interrogation Flash :** **20/20**

---

## 📖 1. Résumé du Cours (Pour révision)

### Fichiers & JSON (`with open` + `import json`)
- `"r"` (*read*) : **lire** le fichier.
- `"w"` (*write*) : **écrire** dans le fichier (attention : écrase l'ancien contenu !).
- `with` : referme automatiquement le fichier à la fin.
- `json.load(fichier)` : **lire** un JSON → liste/dictionnaire Python.
- `json.dump(donnees, fichier, ensure_ascii=False, indent=2)` : **sauvegarder** un dictionnaire/liste → fichier `.json` propre.
- `indent=2` : mise en forme sur plusieurs lignes (uniquement en **écriture**, pas en lecture).
- `encoding="utf-8"` : évite les bugs d'accents français sur Windows.

### `try / except` & Lecture d'une Traceback
- **`try:`** essaie d'exécuter un code risqué ; **`except ...:`** attrape l'erreur pour éviter que le programme ne plante.
- **Lire une Traceback** : toujours commencer par la **dernière ligne** (type exact d'erreur) puis regarder juste au-dessus le numéro de ligne.

---

## 🛠️ 2. Exercices & Variations réalisés (Mode Ermite)

1. **Variation 1 (Construire)** : `01 - APPRENDRE PYTHON/sauvegarde_notes.py` — sauvegarde de `config_assistant` dans `01 - APPRENDRE PYTHON/assistant_config.json`, puis relecture et affichage.
2. **Variation 2 / 2-bis / 2-ter (Auditer / Déboguer)** :
   - Var. 2 : `open("rapport.json", "r", ...)` avec `json.dump(...)` → remplacer `"r"` par **`"w"`**.
   - Var. 2-bis : `json.load(...)` sans **`import json`** → `NameError`.
   - Var. 2-ter : Lecture autonome (100 % sans indice) d'une vraie Traceback (`KeyError: 'budget'`, **ligne 7** de `assistant.py`).
3. **Variation 3 (Transposer)** : `01 - APPRENDRE PYTHON/lecteur_securise.py` — lecture sécurisée de `assistant_config.json` avec `try / except FileNotFoundError` et `except KeyError as erreur`.

### 🔍 Parcours honnête (Points améliorés pendant la séance)
- Explication visuelle de `indent=2` et `encoding="utf-8"`.
- Sur Var. 2, confusion initiale entre `as fichier` (le surnom du fichier ouvert) et le mode `"r"` — débloquée avec un indice ciblé.
- Sur Var. 2-bis, recherche de la clé `"temperature"` dans le code au lieu de voir l'absence de `import json` — puis **réussite 100 % autonome** sur Var. 2-ter (lecture de Traceback).
- Sur Var. 3, précision que `indent=2` sert uniquement à `json.dump` (écriture), et mise en variable de `chemin_fichier` dans le bloc Entrées.

---

## 📝 3. Interrogation Flash — Réponses exactes de l'étudiant & Corrigé (20/20)

1. **Quelle différence entre ouvrir un fichier en mode `"r"` et en mode `"w"` ?**  
   - *Réponse d'Augustin :* « La différence est de lire (`"r"`) ou d'écrire (`"w"`) le fichier. »  
   - *Évaluation :* ✅ Exact.

2. **`json.load` vs `json.dump` : laquelle sauvegarde et laquelle lit ?**  
   - *Réponse d'Augustin :* « `json.load` sert à lire et `json.dump` sert à sauvegarder. »  
   - *Évaluation :* ✅ Exact.

3. **Pourquoi utilise-t-on `try / except` dans une vraie application IA en production ?**  
   - *Réponse d'Augustin :* « Pour ne pas faire planter le programme en cas d'erreur. »  
   - *Évaluation :* ✅ Exact.

4. **Quand Python affiche une Traceback, quelle ligne lis-tu en premier et pourquoi ?**  
   - *Réponse d'Augustin :* « Quand Python affiche une Traceback je lis d'abord la dernière ligne car c'est sur la dernière ligne que Python affiche le genre d'erreur. »  
   - *Évaluation :* ✅ Exact. Note finale : **20/20**.

---

## ⏳ 4. Prochaine étape
Réaliser le **Chapitre 6 : Mini-Projet Final & Validation du Module 01** (combiner toutes les briques Python + audit + GitHub).
