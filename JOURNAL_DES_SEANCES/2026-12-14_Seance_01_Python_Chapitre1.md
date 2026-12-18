# 📅 Séance 01 — Module 01, Chapitre 1 : Découverte, Audit & Pilotage Python

**Date :** 14 décembre 2026  
**Module :** 01 — Apprendre Python  
**Chapitre :** Chapitre 1 — Comprendre l'écosystème et exécuter du code (**VALIDÉ ✅**)  
**Note Interrogation Flash :** **20/20**

---

## 🎯 Règle pédagogique ajoutée en début de séance
- **Mode Ermite Séquentiel** : une seule variation à la fois (jamais mélangées), minimum 3 variations par notion, et **boucle de maîtrise** (récidive obligatoire sur le même niveau en cas d'erreur jusqu'à réussite autonome).

---

## 📖 Notions maîtrisées

- **Rôle de Python en IA** : langage d'orchestration qui relie fichiers, APIs et modèles d'IA.
- **Exécution séquentielle** : Python lit de haut en bas et s'arrête à la première erreur (`NameError`, `SyntaxError`).
- **Commentaires (`#`)** : ignorés par Python, essentiels pour documenter le code.
- **Affichage (`print(...)` & f-strings `f"..."`)** : afficher du texte et injecter des variables.
- **Méthode de prompt technique (OÙ / QUOI / COMMENT)** : formuler un prompt clair en français pour générer un script.
- **4 réflexes d'audit visuel** :
  1. Variable définie au-dessus avant utilisation ?
  2. Parenthèse ouvrante `(` fermée par `)` ?
  3. Guillemet ouvrant `"` fermé par `"` ?
  4. Virgule `,` entre plusieurs éléments dans `print(...)` ?

---

## 🛠️ Pratiques réalisées (Mode Ermite)

1. **Variation 1 (Construire)** : Rédaction du prompt et création de `01 - APPRENDRE PYTHON/bienvenue_ia.py` (assistant `Fumi` pour `Augustin`), exécuté avec succès.
2. **Variation 2 / 2-bis / 2-ter (Auditer / Déboguer)** :
   - Repérage d'une virgule manquante dans `print(...)` (`SyntaxError`).
   - Repérage d'une parenthèse fermante manquante.
   - Repérage autonome (100 % sans indice) d'un guillemet fermant manquant.
3. **Variation 3 (Transposer)** : Rédaction autonome d'un prompt (OÙ / QUOI / COMMENT) pour créer `01 - APPRENDRE PYTHON/fiche_systeme.py` affichant un tableau de bord encadré (`modele`, `version`, `statut`), exécuté avec succès.

---

## 📝 Interrogation Flash — Réponses exactes de l'étudiant & Corrigé (20/20)

1. **Pourquoi utiliser `separateur = "--------------------"` dans une variable plutôt que de copier-coller ?**  
   - *Réponse d'Augustin :* « Car ça vient plus d'une fois sur la même forme. Quand on a du texte qui peut être utilisé plus d'une fois à l'identique, le mettre dans une variable évite de le remettre à chaque fois et évite le risque d'oublier le bon nombre de traits. »  
   - *Évaluation :* ✅ Exact.

2. **Si j'écris `print(Modèle)` sans guillemets (sans variable définie), que fait Python ?**  
   - *Réponse d'Augustin :* « Python va directement s'arrêter et afficher un message d'erreur. »  
   - *Évaluation :* ✅ Exact (`NameError`).

3. **Vrai ou Faux : un commentaire `# ...` peut provoquer une `SyntaxError` s'il contient une faute ?**  
   - *Réponse d'Augustin :* « Faux, car Python ne compile pas les commentaires `# ...`. »  
   - *Évaluation :* ✅ Exact. Note finale : **20/20**.

---

## 🔍 Parcours honnête (Erreurs initiales surmontées en Séance 01)
- Sur l'audit Variation 2, confusion initiale en pensant que `nom_assistant` n'était pas déclarée (alors qu'il manquait une virgule dans `print(...)`).
- Sur Variation 2-bis, confusion initiale sur `print("Statut : OK")` en pensant qu'il manquait une virgule (alors qu'il n'y a qu'un seul élément, et qu'il manquait une parenthèse fermante à la ligne précédente).
- **Résultat :** grâce à la boucle de maîtrise, repérage **100 % autonome sans indice** sur Variation 2-ter.

---

## ⏳ Prochaine étape
Démarrer le **Chapitre 2 : Données, Variables et Logique de base (`if/elif/else`, boucles)**.
