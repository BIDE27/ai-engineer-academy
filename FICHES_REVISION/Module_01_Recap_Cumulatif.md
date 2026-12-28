# 🧠 Récapitulatif Cumulatif — Module 01 : Python (Chapitres 1 à 4)

> **Dernière mise à jour :** Chapitre 4 validé (`4/6`)  
> **Moyenne des Interros Flash :** `19.63 / 20` (`20` | `19.5` | `19.5` | `19.5`)  
> **Mode mobile interactif (QCM) :** Ouvre [Module_01_Revision_Mobile.html](Module_01_Revision_Mobile.html) sur ton téléphone pour réviser avec le **QCM interactif répétable à l'infini**.

---

## Chapitre 1 — Découverte, `print()`, Commentaires & Audit
### Cours essentiel
- **Rôle de Python en IA** : langage « chef d'orchestre » qui relie fichiers, APIs et modèles d'IA.
- **Exécution** : Python lit **de haut en bas** et s'arrête à la première erreur.
- **Commentaires `#`** : ignorés par Python, servent à documenter le code.
- **Affichage `print()` & f-strings** : `print(f"Bonjour {nom}")` injecte une variable dans du texte.
- **Méthode du prompt technique (4 blocs)** : **Cadre → Entrées → Règles → Contraintes**.
- **Les 4 réflexes visuels d'audit** : variable définie (`NameError`) ? `()` fermées (`SyntaxError`) ? `""` fermés (`SyntaxError`) ? `,` entre plusieurs éléments dans `print()` (`SyntaxError`) ?

### Variations, Tests & Corrigés
- **Var. 1 (Construire)** : `bienvenue_ia.py` — message de bienvenue `Fumi` / `Augustin`.
- **Var. 2 / 2-bis / 2-ter (Audits)** :
  - `print("Assistant :" nom_assistant)` → **Corrigé :** virgule `,` manquante (`SyntaxError`).
  - `print("Modèle actif :", modele` → **Corrigé :** parenthèse `)` manquante (`SyntaxError`).
  - `print("Statut : Prêt)` → **Corrigé :** guillemet `"` manquant (`SyntaxError`).
- **Var. 3 (Transposer)** : `fiche_systeme.py` — tableau de bord encadré (`modele`, `version`, `statut`).

### Interro Flash Ch. 1 (`20 / 20`) — Corrigé express
1. Pourquoi `separateur = "--------------------"` ? → Éviter la duplication et garder le même format partout.
2. `print(Modèle)` sans guillemets ni variable ? → `NameError` (Python s'arrête).
3. Faute d'orthographe dans `# commentaire` = `SyntaxError` ? → **Faux**, Python ignore les `#`.

---

## Chapitre 2 — Types, Conditions (`if/elif/else`) & Boucles (`for/while`)
### Cours essentiel
- **Les 4 types** : `str` (`"texte"`), `int` (`5`), `float` (`0.7`), `bool` (`True`/`False`).
- **Piège `TypeError`** : `"500"` (`str`) ne se compare pas à `1000` (`int`).
- **`if / elif / else`** : Python s'arrête **au premier bloc vrai**. Attention au **code mort** (un `elif` trop large qui empêche d'atteindre le `else`).
- **Boucles** : `for` (nombre connu, `range(1, 6)` donne `1..5`) vs `while` (« tant que… », cœur des **Agents IA**, toujours aller vers la sortie `+1`/`-1` + limite pour éviter la **boucle infinie**).

### Variations, Tests & Corrigés
- **Bloc A — Var. 1** : `filtre_cout.py` (`if/elif/else` sur `cout_requete` en `float`).
- **Bloc A — Var. 2 (Audit)** : `tokens_utilisateur = "500"` vs `1000` → **Corrigé :** `TypeError`, enlever les guillemets (`int`).
- **Bloc A — Var. 3** : `tri_support.py` — tri tickets support + **Corrigé code mort :** `elif niveau_urgence >= 5:` au lieu de `not client_vip or urgence < 10`.
- **Bloc B — Var. 1** : `simul_agent.py` — boucle `for` de 1 à 5 messages.
- **Bloc B — Var. 2 (Audit)** : `essais_restants = essais_restants + 1` avec `while essais_restants > 0:` → **Corrigé :** boucle infinie, utiliser `- 1`.
- **Bloc B — Var. 3** : `budget_api.py` — boucle `while budget >= cout_appel:` avec déduction du coût à chaque tour.

### Interro Flash Ch. 2 (`19.5 / 20`) — Corrigé express
1. `prix = 5` vs `prix = "5"` → `int` vs `str`.
2. `if` ET `elif` vrais → Python exécute **uniquement le `if`**.
3. Agent IA = `while` plutôt que `for` → Nombre d'étapes inconnu à l'avance.
4. `temperature = "0.7"` comparé à `0.5` → `TypeError` ; corriger en `temperature = 0.7` (type **`float`**, et non `int`).

---

## Chapitre 3 — Collections (Listes & Dictionnaires) & JSON
### Cours essentiel
- **Liste `[...]`** : ordonnée, Python commence à **`0`**.
- **Dictionnaire `{clé: valeur}`** : clés **uniques**.
- **Liste de dictionnaires** = format **JSON** des APIs LLM.
- **`=` vs `==`** : `=` assigne, `==` compare.
- **Piège `KeyError`** : clé absente d'un dictionnaire.

### Variations, Tests & Corrigés
- **Var. 1** : `catalogue_modeles.py` — liste de 3 dictionnaires (`modeles`) + boucle `for`. *(Astuce : mettre le nom de la liste au pluriel.)*
- **Var. 2 (Audit)** : `utilisateur["poste"]` alors que la clé est `"role"` → **Corrigé :** `KeyError: 'poste'`.
- **Var. 3** : `historique_prompts.py` — filtrer les requêtes où `requete["reussite"] == "Non"`. *(Corrigé : 3 dictionnaires séparés dans une liste.)*

### Interro Flash Ch. 3 (`19.5 / 20`) — Corrigé express
1. Index de `"MCP"` dans `["RAG", "Agents", "MCP", "SQL"]` → **`2`**.
2. Liste de dictionnaires vs 1 dictionnaire → Un dictionnaire ne peut pas avoir plusieurs fois la même clé.
3. `modele["cout"]` absent → **`KeyError: 'cout'`** *(et non `TypeError`)*.
4. Format API LLM équivalent → **JSON**.

---

## Chapitre 4 — Fonctions (`def`), `return` & Modules (`import`)
### Cours essentiel
- **Fonction `def`** : boîte noire réutilisable ; en IA (**Tool Calling**), chaque outil d'un Agent est une fonction Python.
- **`print()` vs `return`** : `print()` affiche ; `return` renvoie pour réutiliser. Sans `return` → **`None`**.
- **`import`** : réutiliser des bibliothèques existantes (`datetime`, `json`, `os`). Sans `import` → `NameError`.
- **Bonnes pratiques** : pas d'accent dans les noms (`evaluer_qualite`), paramètres explicites (`montant_usd`), `round(..., 2)`.

### Variations, Tests & Corrigés
- **Var. 1** : `outils_ia.py` — fonction `evaluer_qualite(note)` avec `datetime` sur `[85, 45, 15]`. *(Corrigé : ordre logique des seuils `>= 60` Validée, `>= 30` À vérifier, sinon Rejetée.)*
- **Var. 2 (Audit)** : `doubler_budget()` avec `print()` sans `return` → **Corrigé :** `total` vaut `None`, crash à `if total > 800:` (`TypeError`).
- **Var. 3** : `convertisseur_cout.py` — fonction `convertir_en_euros(montant_usd, taux_change)` sur `[20, 30, 40]` USD + total en EUR.

### Interro Flash Ch. 4 (`19.5 / 20`) — Corrigé express
1. `resultat = ma_func()` sans `return` → reçoit **`None`**.
2. Tool Calling = quelle brique Python ? → **Une fonction**.
3. Pourquoi `import` ? → Ne pas réinventer la roue.
4. `datetime.date.today()` sans import → **`NameError`**.
