# 📅 Séance 00 — Initialisation du Plan Moderne & Démarrage du Module 01

**Date :** 11 décembre 2026  
**Module :** 00 (Guide Général) → 01 (Apprendre Python - Chapitre 1)

---

## 🎯 Ce qui a été fait dans cette séance

1. **Refonte complète du plan de cours en Version 2.0 (Approche AI-Native)** :
   - Passage d'une méthode traditionnelle (apprendre la syntaxe par cœur) à une approche moderne au plus haut niveau d'abstraction : **comprendre les systèmes, lire/auditer le code, maîtriser les outils et procédés essentiels, et construire avec l'IA en français**.
   - Création des 8 modules complets (`01` à `08`).

2. **Ajout de la « Règle des 10% » (Protocole d'Audit du Code IA)** :
   - L'IA génère le code, mais l'ingénieur reste responsable.
   - Checklist systématique avant d'accepter un code : Logique & Flux, Gestion des erreurs, Sécurité & Secrets, Coûts & Boucles.

3. **Enrichissement pour l'employabilité (Solo & Grandes Entreprises)** :
   - Ajout d'un atelier pratique de **Fine-Tuning (LoRA)** dans le Module 04.
   - Ajout du **Contrôle d'accès (RBAC)** sur RAG dans le Module 06.
   - Ajout d'un chapitre **Gouvernance, Conformité & Administration IA (RGPD, AI Act, AI Gateway)** et d'un chapitre **Portfolio GitHub & Préparation Entretiens** dans le Module 08.

4. **Mise en place du système de sauvegarde portable (Git + Checklists + Journal)** :
   - Création de `README.md`, `.gitignore`, `PROGRESSION.md` et `JOURNAL_DES_SEANCES/`.

---

## 📖 Cours vu aujourd'hui : Module 01 — Chapitre 1 (Début)

- **Pourquoi Python en IA** : c'est le langage « passe-plat / chef d'orchestre » qui relie fichiers, APIs et modèles d'IA.
- **Flux d'exécution** : un fichier `.py` est lu de haut en bas, ligne par ligne, et s'arrête à la première erreur (*Traceback*).
- **Code d'audit proposé** :
  ```python
  # Configuration de l'assistant
  nom_assistant = "Jarvis"
  limite_messages = 5

  print("Initialisation de", nom_assistant)

  # Simulation d'un message
  question = "Explique-moi le RAG en une phrase"
  print("Question envoyée :", question)

  print(nom_utilisateur)
  ```

---

## ⏳ À faire au début de la prochaine séance

Répondre aux **3 questions de vérification/audit** sur le script ci-dessus :
1. À quoi servent les lignes qui commencent par `#` et que fait `print(...)` ?
2. Où se trouve le bug caché dans le script et pourquoi va-t-il planter ?
3. Python est-il déjà installé sur le PC, ou doit-on le vérifier/installer ensemble ?
