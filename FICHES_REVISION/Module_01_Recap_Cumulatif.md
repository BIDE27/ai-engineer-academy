# 🧠 Fiche Maîtresse — Module 01 : Python (Chapitres 1 à 6 — VALIDÉ ✅)

> **Statut :** Module 01 **VALIDÉ** (`6/6`) 🏆  
> **Moyenne Générale du Module 01 :** **`19.75 / 20`** (`20` | `19.5` | `19.5` | `19.5` | `20` | `20`)  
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

### Variations, Tests & Corrigés exacts
- **Var. 1 (`bienvenue_ia.py`)** : Prompt OÙ / QUOI / COMMENT pour définir `prenom_utilisateur = "Augustin"` et `nom_assistant = "Fumi"` et afficher le message de bienvenue.
- **Var. 2 (Audit)** — *Question :* Où est l'erreur dans `print("Assistant :" nom_assistant)` ?  
  - *Corrigé exact :* Il manque la **virgule `,`** entre `"Assistant :"` et `nom_assistant` → **`SyntaxError`**. Version corrigée : `print("Assistant :", nom_assistant)`.
- **Var. 2-bis (Audit)** — *Question :* Où est l'erreur dans `print("Modèle actif :", modele` ?  
  - *Corrigé exact :* Il manque la **parenthèse fermante `)`** à la fin → **`SyntaxError`**. Version corrigée : `print("Modèle actif :", modele)`.
- **Var. 2-ter (Audit)** — *Question :* Où est l'erreur dans `print("Statut : Prêt)` ?  
  - *Corrigé exact :* Il manque le **guillemet fermant `"`** avant la parenthèse → **`SyntaxError`**. Version corrigée : `print("Statut : Prêt")`.
- **Var. 3 (`fiche_systeme.py`)** : Tableau de bord encadré affichant `modele`, `version`, `statut` avec `separateur = "--------------------"`.

### Interro Flash Ch. 1 (`20 / 20`) — Questions & Corrigés exacts
1. **Question :** *Dans `fiche_systeme.py`, pourquoi est-ce une bonne pratique d'avoir mis `separateur = "--------------------"` dans une variable au lieu de copier-coller `"--------------------"` deux fois dans les `print` ?*  
   - **Corrigé :** Parce que ce texte revient à l'identique plusieurs fois : le mettre dans une variable évite la duplication, garantit exactement le même nombre de tirets partout et permet de le modifier à un seul endroit.
2. **Question :** *Si j'écris `print(Modèle)` sans guillemets (et que `Modèle` n'a pas été défini comme variable), que va faire Python ?*  
   - **Corrigé :** Python va s'arrêter immédiatement et afficher une erreur **`NameError: name 'Modèle' is not defined`**.
3. **Question :** *Vrai ou Faux : « Un commentaire `# ...` peut faire planter le programme avec une `SyntaxError` s'il contient une faute d'orthographe. »*  
   - **Corrigé :** **Faux**, car Python ignore totalement les commentaires `# ...` (ils ne sont ni compilés ni exécutés).

---

## Chapitre 2 — Types, Conditions (`if/elif/else`) & Boucles (`for/while`)
### Cours essentiel
- **Les 4 types** : `str` (`"texte"`), `int` (`5`), `float` (`0.7`), `bool` (`True`/`False`).
- **Piège `TypeError`** : `"500"` (`str`) ne se compare pas à `1000` (`int`).
- **`if / elif / else`** : Python s'arrête **au premier bloc vrai**. Attention au **code mort** (un `elif` trop large qui empêche d'atteindre le `else`).
- **Boucles** : `for` (nombre connu, `range(1, 6)` donne `1..5`) vs `while` (« tant que… », cœur des **Agents IA**, toujours avancer vers la sortie `+1`/`-1` + limite pour éviter la **boucle infinie**).

### Variations, Tests & Corrigés exacts
- **Bloc A — Var. 1 (`filtre_cout.py`)** : Contrôleur de coût API (`if/elif/else` sur `cout_requete = 0.03` en `float`). *Note :* en Python, on écrit `elif` (et non `elseif`).
- **Bloc A — Var. 2 (Audit)** — *Question :* Où est le problème dans `tokens_utilisateur = "500"` comparé à `limite_gratuite = 1000` ?  
  - *Corrigé exact :* **`TypeError`** : impossible de comparer un `str` (`"500"`) avec un `int` (`1000`). Il faut écrire `tokens_utilisateur = 500`.
- **Bloc A — Var. 3 (`tri_support.py`)** — *Audit logique :* Avec `elif (not client_vip) or niveau_urgence < 10:`, personne n'atteint jamais le `else` (*code mort*).  
  - *Corrigé exact :* Utiliser `elif niveau_urgence >= 5:` pour créer 3 vrais paniers (Humain / IA prioritaire 5–9 / File normale 0–4).
- **Bloc B — Var. 1 (`simul_agent.py`)** : Boucle `for numero in range(1, nombre_messages + 1):` simulant 5 messages clients + message final `"Traitement terminé."`.
- **Bloc B — Var. 2 (Audit)** — *Question :* Quel est le bug critique dans `essais_restants = 3; while essais_restants > 0: essais_restants = essais_restants + 1` ?  
  - *Corrigé exact :* **Boucle infinie** ! Il faut écrire `essais_restants = essais_restants - 1` pour descendre vers `0` (et ne pas confondre sens du compteur et *indentation*).
- **Bloc B — Var. 3 (`budget_api.py`)** : Boucle `while budget >= cout_appel:` comparée à la variable `cout_appel` (et non `2` en dur) et déduisant `budget = budget - cout_appel` à chaque tour.

### Interro Flash Ch. 2 (`19.5 / 20`) — Questions & Corrigés exacts
1. **Question :** *Quelle est la différence entre `prix = 5` et `prix = "5"` ?*  
   - **Corrigé :** `prix = 5` est un entier (`int`) sur lequel on peut calculer/comparer ; `prix = "5"` est une chaîne de caractères (`str`).
2. **Question :** *Dans un bloc `if / elif / else`, si la condition du `if` est vraie **et** celle du `elif` est aussi vraie, Python exécute-t-il les deux blocs ou un seul ?*  
   - **Corrigé :** Python exécute **uniquement le `if`**, car c'est le premier bloc vrai qu'il rencontre.
3. **Question :** *Pourquoi le cœur d'un Agent IA utilise-t-il une boucle `while` plutôt qu'une boucle `for` ?*  
   - **Corrigé :** Parce qu'on ne connaît pas à l'avance le nombre d'étapes ou de requêtes nécessaires pour atteindre le résultat.
4. **Question :** *Quel est le bug dans `temperature = "0.7"` suivi de `if temperature > 0.5:` ?*  
   - **Corrigé :** `TypeError` : on compare un `str` (`"0.7"`) et un `float` (`0.5`). Version corrigée : `temperature = 0.7` (type **`float`**, car nombre décimal, et non `int`).

---

## Chapitre 3 — Collections (Listes & Dictionnaires) & JSON
### Cours essentiel
- **Liste `[...]`** : ordonnée, Python commence à **`0`**.
- **Dictionnaire `{clé: valeur}`** : clés **uniques**.
- **Liste de dictionnaires** = format **JSON** des APIs LLM.
- **`=` vs `==`** : `=` assigne, `==` compare.
- **Piège `KeyError`** : clé absente d'un dictionnaire.

### Variations, Tests & Corrigés exacts
- **Var. 1 (`catalogue_modeles.py`)** : Liste `modeles` (au pluriel) de 3 dictionnaires (`nom`, `fournisseur`, `offre`) parcourue avec `for modele in modeles:`.
- **Var. 2 (Audit)** — *Question :* Où se trouve le bug dans `utilisateur["poste"]` alors que le dictionnaire a `nom`, `role`, `budget_restant` ?  
  - *Corrigé exact :* **`KeyError: 'poste'`** : la clé `"poste"` n'existe pas dans le dictionnaire (la bonne clé est `"role"`).
- **Var. 3 (`historique_prompts.py`)** : Liste `requetes` de **3 dictionnaires séparés** (`text`, `reussite`), filtrée avec `if requete["reussite"] == "Non":` *(double égal `==`)*.

### Interro Flash Ch. 3 (`19.5 / 20`) — Questions & Corrigés exacts
1. **Question :** *Dans `outils = ["RAG", "Agents", "MCP", "SQL"]`, quel est le numéro de position (index) de `"MCP"` ?*  
   - **Corrigé :** **`2`** (car `0`=`"RAG"`, `1`=`"Agents"`, `2`=`"MCP"`, `3`=`"SQL"`).
2. **Question :** *Pourquoi utilise-t-on une liste de dictionnaires plutôt qu'un seul dictionnaire pour stocker 3 requêtes différentes ayant toutes les clés `"text"` et `"reussite"` ?*  
   - **Corrigé :** Parce que dans un seul dictionnaire, chaque clé doit être unique (sinon la nouvelle écraserait l'ancienne). On crée donc une liste contenant un dictionnaire séparé par requête.
3. **Question :** *Que va faire Python si on exécute `modele = {"nom": "Gemini", "version": 2.0}` puis `print(modele["cout"])` ?*  
   - **Corrigé :** Python va planter avec une **`KeyError: 'cout'`** (erreur de clé, car `"cout"` n'existe pas dans le dictionnaire — et non une `TypeError`).
4. **Question :** *Quel format de données très utilisé par les APIs de LLM ressemble exactement aux dictionnaires et listes Python ?*  
   - **Corrigé :** Le format **JSON**.

---

## Chapitre 4 — Fonctions (`def`), `return` & Modules (`import`)
### Cours essentiel
- **Fonction `def`** : boîte noire réutilisable ; en IA (**Tool Calling**), chaque outil d'un Agent est une fonction Python.
- **`print()` vs `return`** : `print()` affiche ; `return` renvoie pour réutiliser. Sans `return` → **`None`**.
- **`import`** : réutiliser des bibliothèques existantes (`datetime`, `json`, `os`). Sans `import` → `NameError`.
- **Bonnes pratiques** : pas d'accent dans les noms (`evaluer_qualite`), paramètres explicites (`montant_usd`), `round(..., 2)`.

### Variations, Tests & Corrigés exacts
- **Var. 1 (`outils_ia.py`)** : Fonction `evaluer_qualite(note)` (sans accent) avec `datetime`, testée sur `[85, 45, 15]`.  
  - *Corrigé logique :* `>= 60` Validée, `>= 30` À vérifier, `else` Rejetée (éviter d'inverser les seuils `<= 20` vs `21–59`).
- **Var. 2 (Audit)** — *Question :* Pourquoi `total = doubler_budget(500)` suivi de `if total > 800:` plante-t-il alors que `doubler_budget` fait `print(...)` ?  
  - *Corrigé exact :* Il manque `return nouveau`. Sans `return`, `total` vaut **`None`** et Python plante à la ligne **`if total > 800:`** (`TypeError: '>' not supported between instances of 'NoneType' and 'int'`).
- **Var. 3 (`convertisseur_cout.py`)** : Fonction `convertir_en_euros(montant_usd, taux_change)` retournant `round(montant_usd * taux_change, 2)`, appliquée à `[20, 30, 40]` USD avec calcul du total en EUR (`81.0 EUR`).

### Interro Flash Ch. 4 (`19.5 / 20`) — Questions & Corrigés exacts
1. **Question :** *Que reçoit une variable `resultat = ma_fonction()` si `ma_fonction` utilise uniquement `print(...)` sans `return` ?*  
   - **Corrigé :** Elle reçoit **`None`** (rien). Le texte s'affiche bien à l'écran, mais il n'est pas renvoyé à la variable `resultat`.
2. **Question :** *Quand on donne un « outil » (*Tool Calling*) à un Agent IA, à quelle brique Python cet outil correspond-il ?*  
   - **Corrigé :** **Une fonction Python** (`def ...: return ...`).
3. **Question :** *Pourquoi utilise-t-on `import json` ou `import datetime` plutôt que de tout recoder soi-même ?*  
   - **Corrigé :** Pour ne pas réinventer la roue : ce sont des bibliothèques déjà écrites, testées et réutilisables.
4. **Question :** *Que va faire Python sur `aujourdhui = datetime.date.today()` puis `print(aujourdhui)` sans import ?*  
   - **Corrigé :** Python va planter avec une **`NameError: name 'datetime' is not defined`** car il manque `import datetime` en haut du fichier.

---

## Chapitre 5 — Fichiers, JSON et Gestion des Erreurs (`try/except`, Traceback)
### Cours essentiel
- **Modes d'ouverture (`with open(...)`)** : `"r"` (*read* = lire) vs `"w"` (*write* = écrire, écrase l'ancien contenu). `with` referme automatiquement le fichier.
- **JSON (`import json`)** : `json.load(fichier)` (lire) vs `json.dump(donnees, fichier, ensure_ascii=False, indent=2)` (sauvegarder).
- **`indent=2`** : met le JSON en forme sur plusieurs lignes (**uniquement en écriture**). **`encoding="utf-8"`** : protège les accents français sur Windows.
- **`try / except`** : empêche le programme de planter en cas d'erreur (`FileNotFoundError`, `KeyError`).
- **Traceback** : toujours lire **en partant de la dernière ligne** (type d'erreur exact), puis juste au-dessus le numéro de ligne.

### Variations, Tests & Corrigés exacts
- **Var. 1 (`sauvegarde_notes.py`)** : Sauvegarder `config_assistant` dans `assistant_config.json` puis relire et afficher.
- **Var. 2 (Audit)** : `open("rapport.json", "r", ...)` avec `json.dump(...)` → remplacer `"r"` par **`"w"`**.
- **Var. 2-bis (Audit)** : `json.load(...)` sans `import json` → **`NameError`**, ajouter `import json` tout en haut.
- **Var. 2-ter (Traceback)** : `KeyError: 'budget'` à la **ligne 7** de `assistant.py`.
- **Var. 3 (`lecteur_securise.py`)** : Lecture sécurisée de `assistant_config.json` avec `try / except FileNotFoundError` et `except KeyError as erreur`.

### Interro Flash Ch. 5 (`20 / 20`) — Questions & Corrigés exacts
1. **Question :** *Quelle différence entre `"r"` et `"w"` ?*  
   - **Corrigé :** `"r"` sert à **lire** ; `"w"` sert à **écrire** (et écrase l'ancien contenu).
2. **Question :** *`json.load` vs `json.dump` : laquelle sauvegarde et laquelle lit ?*  
   - **Corrigé :** `json.load` **lit** ; `json.dump` **sauvegarde**.
3. **Question :** *Pourquoi utiliser `try / except` en production IA ?*  
   - **Corrigé :** Pour ne pas faire planter le programme en cas d'erreur.
4. **Question :** *Quelle ligne lis-tu en premier dans une Traceback ?*  
   - **Corrigé :** La **dernière ligne**, qui donne le type exact de l'erreur.

---

## Chapitre 6 — Mini-Projet Final & Validation du Module 01 (`20 / 20`)
- **Mini-Projet :** `01 - APPRENDRE PYTHON/analyseur_prompts.py` → génère `rapport_analyse.json` et le relit en sécurité (`try / except FileNotFoundError` & `KeyError`).
- **Pièges évités :** coûts en **`float`** (`0.5`, jamais `"0.5$"` en `str`), boucle **`for`** (pas `json.load`) pour parcourir une liste, `indent=2` uniquement dans `json.dump`, `len(liste_prompts)` pour compter les éléments.
- **Validation Finale (`20 / 20`) :**
  1. `couts = [1.5, "2.0", 0.5]` + `total + cout` → **`TypeError`** (enlever les guillemets autour de `"2.0"`).
  2. `open(chemin, "w", ...)` + `json.load(...)` → Remplacer `"w"` par **`"r"`** (sinon écrasement du fichier !).
  3. Réflexe n°1 face à une Traceback → Lire la **dernière ligne**.
