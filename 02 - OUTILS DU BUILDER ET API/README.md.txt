# 🛠️ OUTILS DU BUILDER ET API
## Module 02 - Maîtriser l'Environnement, les Outils et les Connexions

Version : 2.0 (Moderne & Haut Niveau d'Abstraction)

---

# 🎯 Mission

Un Ingénieur IA moderne passe moins de temps à écrire des algorithmes qu'à **connecter des systèmes entre eux** et à **gérer proprement ses projets**.
Ce module me donne la maîtrise des outils essentiels qui permettent de construire vite, proprement et sans bloquer sur des problèmes techniques.

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Utiliser le terminal sans peur pour lancer des projets et installer des outils
✔ Isoler mes projets avec des environnements virtuels (`uv` ou `venv`)
✔ Sauvegarder et versionner mon travail avec Git et GitHub (et revenir en arrière si l'IA casse quelque chose)
✔ Protéger mes clés secrètes avec des fichiers `.env` (ne jamais les publier par erreur !)
✔ Comprendre comment fonctionne une **API REST** (Requête, Réponse, JSON, Codes d'erreur 200/401/404/429/500)
✔ Appeler mon premier modèle d'IA via une API en utilisant l'IA pour écrire l'intégration

---

# 📖 Programme Moderne (5 Chapitres Essentiels)

## CHAPITRE 1 : Le Terminal et les Environnements Virtuels
- Comprendre le terminal (navigation, lancement de scripts)
- Pourquoi isoler chaque projet (`uv` / `venv` / `requirements.txt` ou `pyproject.toml`)
- **Atelier IA** : Créer un projet propre de zéro et installer un package via le terminal.

## CHAPITRE 2 : Git & GitHub — Le filet de sécurité du Builder
- Comprendre `init`, `status`, `add`, `commit`, `push` (et les branches)
- Pourquoi Git est indispensable quand on code avec l'IA (revenir en arrière en 1 clic si une génération casse le projet)
- Le fichier `.gitignore` : ce qu'on ne doit jamais envoyer sur GitHub
- **Atelier IA** : Initialiser un dépôt, faire des commits propres et annuler une modification cassée.

## CHAPITRE 3 : Sécurité et Variables d'Environnement (`.env`)
- Qu'est-ce qu'une clé API et pourquoi c'est comme une carte bancaire
- Utiliser `.env` et `os.getenv()` pour garder ses secrets hors du code
- **Atelier IA** : Configurer un projet sécurisé avec un `.env` et un `.env.example`.

## CHAPITRE 4 : Comprendre les APIs et le format JSON
- Analogie du restaurant : Client → Serveur (API) → Cuisine (Modèle/Base de données)
- Méthodes `GET` et `POST`, Headers (authentification), Body (JSON)
- Comprendre les codes HTTP (`200` OK, `400` Mauvaise requête, `401/403` Clé invalide, `429` Trop de requêtes, `500` Erreur serveur)
- **Atelier IA** : Faire écrire par l'IA un script qui interroge une API publique gratuite (météo, actualités ou autre) et affiche un résultat propre.

## CHAPITRE 5 : Projet Final du Module
- **Mini-Projet** : Connecter un script Python à une vraie API de LLM (OpenAI, Gemini, Anthropic ou OpenRouter) avec gestion sécurisée de la clé `.env`, gestion des erreurs et sauvegarde sur GitHub.

---

# 🏆 Validation du Module
1. Savoir expliquer la différence entre un code local et un appel API.
2. Savoir diagnostiquer une erreur `401` ou `429`.
3. Avoir un mini-projet fonctionnel sur GitHub sans aucune clé API exposée.

Prochaine étape : **Module 03 : Données et Machine Learning Moderne**.
