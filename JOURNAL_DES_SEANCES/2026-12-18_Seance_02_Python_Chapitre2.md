# 📅 Séance 02 — Module 01, Chapitre 2 : Types, Conditions et Boucles

**Date :** 18 décembre 2026  
**Module :** 01 — Apprendre Python  
**Chapitre :** Chapitre 2 — Données, Variables et Logique de base (**VALIDÉ ✅**)  
**Note Interrogation Flash :** **19.5/20**

---

## 📖 Résumé du Cours (Pour révision)

### 1. Les 4 Types de Données Essentiels
- **`str`** : Texte entre guillemets (`"Gemini"`, `"0.7"`). *(Prompts et réponses LLM).*
- **`int`** : Nombre entier (`5`, `1000`). *(Tokens, compteurs).*
- **`float`** : Nombre à virgule avec un point (`0.7`, `0.02`). *(Température LLM, scores de confiance).*
- **`bool`** : `True` ou `False`. *(Interrupteurs de configuration).*
- ⚠️ **Piège :** `"500"` est un `str`, pas un nombre. Comparer `"500" > 1000` provoque une **`TypeError`**.

### 2. Les Conditions (`if / elif / else`)
- **`if`** : Si vrai, exécute ce bloc (attention à l'**indentation** de 4 espaces).
- **`elif`** : Sinon si... (testé uniquement si le `if` au-dessus était faux).
- **`else`** : Sinon (cas par défaut).
- 💡 **Astuce d'Architecte :** Toujours vérifier qu'aucune condition large ne bloque l'accès au `else` (*code mort*), et comparer aux variables plutôt qu'à des chiffres écrits en dur.

### 3. Les Boucles (`for` et `while`)
- **`for`** : Quand le nombre d'éléments est connu (`for numero in range(1, 6):`). *Note : `range(1, 6)` s'arrête juste avant `6` (donne 1, 2, 3, 4, 5).*
- **`while`** : « Tant que… » — utilisé au cœur des **Agents IA** quand on ne connaît pas le nombre d'étapes à l'avance.
- ⚠️ **Règle de survie :** Dans un `while`, toujours avancer vers la sortie (`+ 1` pour monter vers un max, `- 1` pour descendre vers 0) et prévoir une limite, sinon **boucle infinie** (et explosion de facture API).

### 4. Méthode du Prompt Technique
- Fiche dédiée créée : [00 - GUIDE GENERAL/METHODE_PROMPT_TECHNIQUE.md](../00%20-%20GUIDE%20GENERAL/METHODE_PROMPT_TECHNIQUE.md) (**Cadre → Entrées → Règles → Contraintes**).

---

## 🛠️ Exercices & Variations réalisés

### Bloc A — Types & Conditions
1. **Variation 1 (Construire)** : `01 - APPRENDRE PYTHON/filtre_cout.py` — Contrôleur de coût API (`if/elif/else` sur `float`).
2. **Variation 2 (Auditer)** : Détection autonome d'une **`TypeError`** (`tokens_utilisateur = "500"` comparé à `1000`).
3. **Variation 3 (Transposer)** : `01 - APPRENDRE PYTHON/tri_support.py` — Tri de tickets support client (`client_vip`, `niveau_urgence`), puis correction d'un cas de code mort sur `elif`.

### Bloc B — Boucles
1. **Variation 1 (Construire)** : `01 - APPRENDRE PYTHON/simul_agent.py` — Boucle `for` simulant le traitement de 5 messages clients.
2. **Variation 2 (Auditer)** : Détection autonome d'une **boucle infinie** (`essais_restants = essais_restants + 1` au lieu de `- 1`).
3. **Variation 3 (Transposer)** : `01 - APPRENDRE PYTHON/budget_api.py` — Boucle `while budget >= cout_appel:` déduisant le coût à chaque appel jusqu'à épuisement du budget.

---

## 📝 Interrogation Flash — Réponses exactes de l'étudiant & Corrigé (19.5/20)

1. **Différence entre `prix = 5` et `prix = "5"` ?**  
   - *Réponse d'Augustin :* « `prix = 5` est un entier (`int`) et `prix = "5"` est une chaîne de caractères (`str`). »  
   - *Évaluation :* ✅ Exact.

2. **Dans `if / elif / else`, si `if` et `elif` sont tous les deux vrais, que fait Python ?**  
   - *Réponse d'Augustin :* « Python exécutera uniquement la condition du `if`, car c'est celle qui vient en premier et elle est vraie. »  
   - *Évaluation :* ✅ Exact.

3. **Pourquoi un Agent IA utilise-t-il `while` plutôt que `for` ?**  
   - *Réponse d'Augustin :* « Parce qu'en IA rien n'est acquis ni déterminé, donc on cherche un résultat dont on ne connaît pas le nombre de requêtes. »  
   - *Évaluation :* ✅ Exact.

4. **Audit de `temperature = "0.7"` comparé à `0.5` :**  
   - *Réponse d'Augustin :* « Le bug est au niveau de la variable, car on ne fait pas une opération entre deux types différents. La variable devrait être déclarée en `int` et non en `str` : `temperature = 0.7`. »  
   - *Évaluation & Corrigé (-0.5 pt) :* La correction `temperature = 0.7` et le diagnostic sont parfaits, mais `0.7` est un **`float`** (nombre décimal) et non un `int` (entier). Note finale : **19.5/20**.

---

## 🔍 Parcours honnête (Points de blocage surmontés pendant la séance)
- Confusion initiale sur `>=` et `>` dans les conditions (corrigée via l'analogie du budget en euros).
- Difficulté initiale à séparer *Entrées* et *Décisions* lors de la rédaction autonome du prompt `tri_support.py` (débloquée avec la fiche en 4 blocs).
- Erreur de logique (`code mort` sur le `else` de `tri_support.py`) comprise et corrigée.
- Distinction assimilée entre sens du compteur (`+1` vs `-1`) et *indentation*.

---

## ⏳ Prochaine étape
Démarrer le **Chapitre 3 : Collections (Listes & Dictionnaires — le langage de l'IA)**.
