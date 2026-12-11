# ⚡ INGÉNIERIE DES LLM ET PROMPTING AVANCÉ
## Module 05 - Piloter les Grands Modèles de Langage avec Précision

Version : 2.0 (Moderne & Haut Niveau d'Abstraction)

---

# 🎯 Mission

Savoir discuter avec ChatGPT ne fait pas de quelqu'un un Ingénieur IA.
L'Ingénierie des LLM consiste à transformer un modèle probabiliste parfois imprévisible en une **brique logicielle fiable, structurée, mesurable et rentable**.

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Maîtriser les paramètres d'un LLM (`temperature`, `max_tokens`, `system prompt`, `context window`, `reasoning effort`)
✔ Concevoir des **Prompts Système** robustes (rôle, contraintes, Few-Shot, Chain-of-Thought)
✔ Obtenir des **Sorties Structurées (Structured Outputs / JSON Schema)** garanties à 100%
✔ Utiliser le **Tool Calling (Function Calling)** pour permettre au LLM d'appeler du code ou des APIs
✔ **Évaluer (Evals)** systématiquement la qualité d'un prompt ou d'un modèle plutôt que de juger "au feeling"

---

# 📖 Programme Moderne (5 Chapitres Essentiels)

## CHAPITRE 1 : Anatomie d'un Appel LLM Moderne
- System / Developer / User / Assistant messages
- Context Window (mémoire à court terme), coût par million de tokens (Input vs Output), latence (TTFT)
- Choisir le bon modèle : modèles rapides/pas chers vs modèles de raisonnement (o-series, Thinking, etc.)
- **Atelier IA** : Construire un comparateur de modèles qui mesure coût, temps de réponse et qualité sur la même tâche.

## CHAPITRE 2 : Prompt Engineering d'Ingénieur
- Clarté, délimiteurs, exemples (*Few-Shot Prompting*), décomposition d'étapes (*Chain-of-Thought*)
- Gérer les hallucinations : forcer le modèle à citer ses sources ou à dire "Je ne sais pas"
- **Atelier IA** : Transformer un prompt vague en un prompt système de niveau production.

## CHAPITRE 3 : Sorties Structurées (JSON / Pydantic)
- Pourquoi le texte libre casse les applications, et comment forcer un LLM à répondre dans un format JSON strict
- Validation automatique avec Pydantic (piloté avec l'IA)
- **Atelier IA** : Extraire automatiquement des données structurées (nom, montant, date, urgence) depuis des emails en vrac.

## CHAPITRE 4 : Tool Calling (Donner des Mains au LLM)
- Comment un LLM décide d'appeler une fonction (météo, base de données, calculatrice, API interne)
- Le cycle complet : Utilisateur → LLM demande un outil → Code exécute l'outil → Résultat renvoyé au LLM → Réponse finale
- **Atelier IA** : Créer un assistant capable d'interroger une vraie base de données ou une API locale via Tool Calling.

## CHAPITRE 5 : Évaluations (Evals) & Projet Final
- Le secret des pros : créer un jeu de test (20-50 cas) et mesurer automatiquement le taux de réussite avant et après modification d'un prompt
- **Mini-Projet** : Construire un extracteur/classificateur intelligent multi-étapes (avec sorties JSON garanties, Tool Calling et un script d'évaluation automatique).

---

# 🏆 Validation du Module
1. Savoir expliquer le cycle exact du Tool Calling.
2. Prouver l'amélioration d'un prompt grâce à un score d'évaluation chiffré (et non au hasard).

Prochaine étape : **Module 06 : RAG et Bases Vectorielles**.
