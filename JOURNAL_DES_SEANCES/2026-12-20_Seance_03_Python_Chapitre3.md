# 📅 Séance 03 — Module 01, Chapitre 3 : Listes & Dictionnaires (Le Langage de l'IA)

**Date :** 20 décembre 2026  
**Module :** 01 — Apprendre Python  
**Chapitre :** Chapitre 3 — Collections (Listes & Dictionnaires) (**VALIDÉ ✅**)  
**Note Interrogation Flash :** **19.5/20**

---

## 📖 1. Résumé du Cours (Pour révision)

### Les Listes `[...]`
- Collection ordonnée d'éléments séparés par des virgules.
- **Piège classique :** Python commence à compter à **`0`** (`modeles[0]` = premier élément, `modeles[1]` = deuxième).
- *En IA :* historiques de chat, listes de documents RAG, résultats de recherche.

### Les Dictionnaires `{clé: valeur}`
- Collection d'informations étiquetées par des **clés uniques** (une même clé ne peut pas apparaître plusieurs fois dans le même dictionnaire).
- *En IA :* format **JSON** utilisé par toutes les APIs de LLM (configurations, réponses structurées).

### Le secret des APIs LLM : la Liste de Dictionnaires
- Un historique de conversation LLM est une liste de dictionnaires : `[{"role": "user", "contenu": "..."}, ...]`.
- **Rappel d'opérateur :** `=` range une valeur dans une variable ; `==` **compare** si deux valeurs sont égales.
- **Erreur classique :** appeler une clé qui n'existe pas dans un dictionnaire provoque une **`KeyError`**.

---

## 🛠️ 2. Exercices & Variations réalisés (Mode Ermite)

1. **Variation 1 (Construire)** : `01 - APPRENDRE PYTHON/catalogue_modeles.py` — Catalogue de 3 modèles IA (`modeles`) en liste de dictionnaires + boucle `for` d'affichage.
2. **Variation 2 (Auditer / Déboguer)** : Détection **100 % autonome** d'une **`KeyError: 'poste'`** (la clé réelle dans `utilisateur` était `"role"`).
3. **Variation 3 (Transposer)** : `01 - APPRENDRE PYTHON/historique_prompts.py` — Filtrage d'une liste de dictionnaires pour n'afficher que les requêtes en échec (`reussite == "Non"`).

### 🔍 Parcours honnête (Points améliorés pendant la séance)
- Dans `catalogue_modeles.py`, petite convention de nommage : mettre la liste au pluriel (`modeles` au lieu de `modele`) pour rendre la boucle `for modele in modeles:` plus lisible.
- Dans `historique_prompts.py`, précision sur le fait qu'un **seul** dictionnaire ne peut pas contenir 3 fois la clé `"text"` : on utilise bien 3 dictionnaires séparés dans une liste.
- Ajout d'une nouvelle règle permanente dans le Guide Général : toujours fournir la **version complète corrigée** dès qu'il y a une petite imperfection ou une astuce.

---

## 📝 3. Interrogation Flash — Réponses exactes de l'étudiant & Corrigé (19.5/20)

1. **Dans `outils = ["RAG", "Agents", "MCP", "SQL"]`, quel est l'index de `"MCP"` ?**  
   - *Réponse d'Augustin :* « Le numéro de position (index) de `"MCP"` est `2`. »  
   - *Évaluation :* ✅ Exact.

2. **Pourquoi utilise-t-on une liste de dictionnaires plutôt qu'un seul dictionnaire pour stocker 3 requêtes différentes ?**  
   - *Réponse d'Augustin :* « Parce que dans un dictionnaire on ne peut pas attribuer un même nom de clé plus d'une fois, car la nouvelle écraserait l'ancienne. Donc on utilise une liste pour séparer les dictionnaires avec des mêmes noms de clé. »  
   - *Évaluation :* ✅ Exact.

3. **Que va faire Python si on exécute `modele = {"nom": "Gemini", "version": 2.0}` puis `print(modele["cout"])` ?**  
   - *Réponse d'Augustin :* « Si on exécute ça va afficher une erreur de type car la clé `"cout"` n'est pas dans le dictionnaire. »  
   - *Évaluation & Corrigé (-0.5 pt) :* Diagnostic exact, mais le nom de l'erreur est **`KeyError`** (erreur de clé) et non une *erreur de type* (`TypeError` = mélanger `str` et `int`).  
   - *Réponse complète corrigée :* « Python va planter avec une **`KeyError: 'cout'`** car la clé `"cout"` n'existe pas dans le dictionnaire `modele`. »

4. **Quel format de données très utilisé par les APIs de LLM ressemble exactement aux dictionnaires et listes Python ?**  
   - *Réponse d'Augustin :* « Le JSON »  
   - *Évaluation :* ✅ Exact. Note finale : **19.5/20**.

---

## ⏳ 4. Prochaine étape
Démarrer le **Chapitre 4 : Fonctions, Modules et Bibliothèques**.
