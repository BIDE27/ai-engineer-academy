# 🤖 AGENTS IA ET WORKFLOWS AUTOMATISÉS
## Module 07 - Concevoir des Systèmes Autonomes et Fiables

Version : 2.0 (Moderne & Haut Niveau d'Abstraction)

---

# 🎯 Mission

Un simple chatbot répond à une question. Un **Agent IA** planifie, utilise des outils, observe le résultat, corrige ses erreurs et agit jusqu'à atteindre un objectif.
C'est ici que l'approche "haut niveau d'abstraction" brille le plus : savoir **orchestrer** des agents, des outils et des automatisations.

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Distinguer un **Workflow déterministe** d'un **Agent autonome** (et savoir quand éviter les agents trop complexes)
✔ Comprendre la boucle d'agent (**ReAct** : Réfléchir → Agir → Observer → Itérer)
✔ Connecter des agents à des outils standards via **MCP (Model Context Protocol)**
✔ Gérer la **Mémoire** (court terme / long terme) et les **Garde-fous (Guardrails)** (validation humaine, limites de budget/boucles)
✔ Maîtriser les outils visuels d'automatisation (n8n / Make) ET les frameworks de code (LangGraph, CrewAI, PydanticAI, SDKs agents) pilotés par IA

---

# 📖 Programme Moderne (5 Chapitres Essentiels)

## CHAPITRE 1 : Workflows vs Agents — La Règle d'Or de l'Architecture
- Pourquoi il faut toujours commencer par le système le plus simple possible (Chaîne de prompts → Routeur → Parallélisation → Agent complet)
- Les 5 patterns d'Anthropic/OpenAI pour construire des systèmes agentiques fiables
- **Atelier IA** : Analyser 4 cas d'usage et choisir entre un simple script, un workflow n8n, ou un agent autonome.

## CHAPITRE 2 : Anatomie d'un Agent (Boucle, Outils, Mémoire)
- Le pattern ReAct (Reasoning + Acting)
- Donner des outils fiables à un agent (recherche web, lecture de fichiers, base de données, envoi d'email)
- Éviter les boucles infinies et les coûts explosifs (`max_iterations`, gestion d'erreurs)
- **Atelier IA** : Faire générer par l'IA un agent simple avec 2 outils et tracer étape par étape sa réflexion.

## CHAPITRE 3 : MCP (Model Context Protocol) — L'USB-C de l'IA
- Pourquoi MCP a révolutionné la connexion entre LLM et outils (GitHub, Drive, Postgres, Slack, navigateur...)
- Architecture Client MCP / Serveur MCP
- **Atelier IA** : Connecter un serveur MCP existant à un environnement IA et observer comment l'agent découvre et utilise les outils.

## CHAPITRE 4 : Systèmes Multi-Agents & Automatisations (n8n / Workflows)
- Découper un gros problème en agents spécialisés (Chercheur → Rédacteur → Critique)
- Quand utiliser du Low-Code (n8n) vs du code Python piloté par IA
- **Human-in-the-Loop** : demander l'accord d'un humain avant toute action critique (paiement, envoi d'email, suppression)
- **Atelier IA** : Concevoir un workflow automatisé qui veille sur une source d'info, résume, structure et notifie.

## CHAPITRE 5 : Projet Final du Module
- **Mini-Projet** : Construire un **Agent Assistant Spécialisé** complet (ex : Agent de veille & recherche, Agent d'analyse de candidatures, ou Agent support client connecté à une base RAG + outils) avec traces d'exécution et garde-fous.

---

# 🏆 Validation du Module
1. Savoir expliquer quand NE PAS utiliser d'agent autonome.
2. Savoir implémenter une validation humaine (Human-in-the-Loop) sur une action sensible.
3. Avoir un agent fonctionnel et observable de bout en bout.

Prochaine étape : **Module 08 : Déploiement, Produit et Veille IA**.
