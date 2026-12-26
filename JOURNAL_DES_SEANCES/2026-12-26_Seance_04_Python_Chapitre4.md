# 📅 Séance 04 — Module 01, Chapitre 4 : Fonctions, Modules et Bibliothèques

**Date :** 26 décembre 2026  
**Module :** 01 — Apprendre Python  
**Chapitre :** Chapitre 4 — Fonctions, Modules et Bibliothèques (**VALIDÉ ✅**)  
**Note Interrogation Flash :** **19.5/20**

---

## 📖 1. Résumé du Cours (Pour révision)

### Les Fonctions (`def`)
- Une fonction est une boîte noire réutilisable qui prend des **paramètres** en entrée et renvoie un résultat avec **`return`**.
- **Différence clé :** `print()` affiche à l'écran (pour l'humain) ; `return` renvoie la valeur (pour le programme). Sans `return`, une fonction renvoie **`None`** (rien).
- *En IA :* chaque outil donné à un Agent IA via **Tool Calling** est une fonction Python.

### Modules & Bibliothèques (`import`)
- `import json`, `import datetime`, `import os` permettent de réutiliser du code déjà écrit et testé sans réinventer la roue.
- Oublier `import datetime` provoque une **`NameError`** dès qu'on l'appelle.

### Bonnes pratiques d'Architecte
- Pas d'accents dans les noms de fonctions/variables (`evaluer_qualite` et non `qualité`).
- Nommer les paramètres selon ce qu'ils reçoivent (`montant_usd` plutôt que `euro`).
- Utiliser `round(..., 2)` pour les calculs financiers.

---

## 🛠️ 2. Exercices & Variations réalisés (Mode Ermite)

1. **Variation 1 (Construire)** : `01 - APPRENDRE PYTHON/outils_ia.py` — Fonction `evaluer_qualite(note)` avec `datetime` et test sur `[85, 45, 15]`.
2. **Variation 2 (Auditer / Déboguer)** : Détection autonome d'un bug `print` vs `return` dans `doubler_budget()` (`total` vaut `None`, crash à `if total > 800:`).
3. **Variation 3 (Transposer)** : `01 - APPRENDRE PYTHON/convertisseur_cout.py` — Fonction `convertir_en_euros(montant_usd, taux_change)` appliquée à `[20, 30, 40]` USD avec calcul du total en euros.

### 🔍 Parcours honnête (Points améliorés pendant la séance)
- Dans `outils_ia.py`, inversion logique initiale des seuils (`<= 20` *À vérifier* alors que `21-59` *Rejetée*) et test sur une seule note au lieu de plusieurs — corrigés avec le prompt complet corrigé.
- Dans Variation 2, exactitude du diagnostic (`return` manquant) avec petite précision : Python plante à `if total > 800:` (et non au `print`).
- Dans `convertisseur_cout.py`, amélioration du nom de paramètre (`montant_usd` + `taux_change`) et ajout de `round(..., 2)`.

---

## 📝 3. Interrogation Flash — Réponses exactes de l'étudiant & Corrigé (19.5/20)

1. **Que reçoit `resultat = ma_fonction()` si `ma_fonction` utilise uniquement `print(...)` sans `return` ?**  
   - *Réponse d'Augustin :* « Elle reçoit une donnée non réutilisable qui s'affiche à l'écran. »  
   - *Évaluation & Corrigé (-0.5 pt) :* L'idée est juste (non réutilisable), mais la précision importante est que la variable reçoit la valeur **`None`** (rien du tout — le texte s'affiche à l'écran mais n'est pas stocké dans `resultat`).  
   - *Réponse complète corrigée :* « Elle reçoit **`None`** (rien). Le texte s'affiche bien à l'écran, mais il n'est pas renvoyé à la variable `resultat`. »

2. **Quand on donne un outil (*Tool Calling*) à un Agent IA, à quelle brique Python correspond-il ?**  
   - *Réponse d'Augustin :* « Une fonction »  
   - *Évaluation :* ✅ Exact.

3. **Pourquoi utilise-t-on `import json` ou `import datetime` plutôt que de tout recoder soi-même ?**  
   - *Réponse d'Augustin :* « Pour ne pas réinventer les choses car c'est toute une grande bibliothèque de code réutilisable à l'infini dans le fichier. »  
   - *Évaluation :* ✅ Exact.

4. **Audit de `aujourdhui = datetime.date.today()` sans import :**  
   - *Réponse d'Augustin :* « Python va planter car on n'a pas importé la date et l'heure du jour (`import datetime`). »  
   - *Évaluation :* ✅ Exact (`NameError: name 'datetime' is not defined`). Note finale : **19.5/20**.

---

## ⏳ 4. Prochaine étape
Démarrer le **Chapitre 5 : Fichiers, JSON et Gestion des Erreurs (`try/except`, Traceback)**.
