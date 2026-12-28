# 🧠 Récapitulatif Cumulatif — Module 01 : Python (Chapitres 1 à 4)

> **Dernière mise à jour :** Chapitre 4 validé (`4/6`)  
> **Moyenne des Interros Flash :** `19.63 / 20` (`20` | `19.5` | `19.5` | `19.5`)  
> **Mode mobile interactif :** Ouvre [Module_01_Revision_Mobile.html](Module_01_Revision_Mobile.html) sur ton téléphone pour réviser avec le **Quiz interactif répétable à l'infini**.

---

## Chapitre 1 — Découverte, `print()`, Commentaires & Audit
- **Rôle de Python en IA** : langage « chef d'orchestre » qui relie fichiers, APIs et modèles d'IA.
- **Exécution** : Python lit **de haut en bas** et s'arrête à la première erreur.
- **Commentaires `#`** : ignorés par Python, servent à documenter le code.
- **Affichage `print()` & f-strings** : `print(f"Bonjour {nom}")` injecte une variable dans du texte.
- **Méthode du prompt technique (4 blocs)** : **Cadre → Entrées → Règles → Contraintes**.
- **Les 4 réflexes visuels d'audit** :
  1. Variable définie avant d'être utilisée ? *(sinon `NameError`)*
  2. Parenthèse ouvrante `(` fermée par `)` ? *(sinon `SyntaxError`)*
  3. Guillemet ouvrant `"` fermé par `"` ? *(sinon `SyntaxError`)*
  4. Virgule `,` entre plusieurs éléments dans `print(...)` ? *(sinon `SyntaxError`)*

---

## Chapitre 2 — Types, Conditions (`if/elif/else`) & Boucles (`for/while`)
- **Les 4 types essentiels** :
  - `str` : texte entre guillemets (`"Gemini"`, `"0.7"`)
  - `int` : nombre entier (`5`, `1000`)
  - `float` : nombre décimal avec un point (`0.7`, `0.02`)
  - `bool` : `True` ou `False`
- **Piège `TypeError`** : `"500"` (`str`) ne se compare pas à `1000` (`int`).
- **Conditions `if / elif / else`** :
  - Python s'arrête **au premier bloc vrai** (`if` puis `elif` puis `else`).
  - Attention au **code mort** (une condition `elif` trop large qui empêche d'atteindre le `else`).
  - **Indentation** : les 4 espaces obligatoires qui indiquent ce qui est *dans* le bloc.
- **Boucles** :
  - `for` : nombre d'éléments **connu** (`range(1, 6)` donne `1, 2, 3, 4, 5`).
  - `while` : **« tant que… »**, cœur des **Agents IA**. Toujours avancer vers la sortie (`+1` ou `-1`) et mettre une limite pour éviter la **boucle infinie** (danger pour les factures API !).

---

## Chapitre 3 — Collections (Listes & Dictionnaires) & JSON
- **Liste `[...]`** : suite ordonnée. **Python commence toujours à `0`** (`modeles[1]` = 2ᵉ élément).
- **Dictionnaire `{clé: valeur}`** : fiche d'identité à **clés uniques** (une même clé ne peut pas exister 2 fois dans le même dictionnaire).
- **Format roi de l'IA** : la **Liste de Dictionnaires** = exactement le **JSON** utilisé par toutes les APIs de LLM (`[{"role": "user", "contenu": "..."}, ...]`).
- **Opérateurs** : `=` range une valeur ; `==` **compare** deux valeurs.
- **Piège `KeyError`** : demander une clé absente d'un dictionnaire (`modele["cout"]`).

---

## Chapitre 4 — Fonctions (`def`), `return` & Modules (`import`)
- **Fonction `def nom(parametre):`** : boîte noire réutilisable.
  - En IA (**Tool Calling**), chaque outil donné à un Agent est une **fonction Python**.
- **`print()` vs `return`** :
  - `print()` affiche à l'écran pour l'humain.
  - `return` renvoie la valeur au programme pour être réutilisée.
  - Sans `return`, une fonction renvoie **`None`** (rien).
- **Modules `import`** : `import datetime`, `import json`, `import os` → ne jamais réinventer la roue. *(Sans `import`, `NameError`!)*
- **Bonnes pratiques** : noms sans accents (`evaluer_qualite`), paramètres explicites (`montant_usd`), `round(..., 2)` pour les montants.
