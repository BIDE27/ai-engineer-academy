# 📚 RAG ET BASES VECTORIELLES
## Module 06 - Connecter l'IA à ses Propres Documents et Données

Version : 2.0 (Moderne & Haut Niveau d'Abstraction)

---

# 🎯 Mission

Les LLM ne connaissent pas les documents privés d'une entreprise, ni les informations récentes après leur date d'entraînement. Le **RAG (Retrieval-Augmented Generation)** est l'architecture la plus demandée en entreprise aujourd'hui.

Ta mission : maîtriser toute la chaîne d'un système RAG moderne — de l'ingestion des documents jusqu'à la réponse sourcée — en utilisant des outils modernes (Chroma, Qdrant, pgvector, etc.).

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Expliquer le fonctionnement complet d'un pipeline RAG (Indexation + Recherche + Génération)
✔ Choisir une stratégie de **Chunking** (découpage) adaptée au type de document (PDF, Markdown, tableaux)
✔ Utiliser une **Base de Données Vectorielle** (locale ou cloud)
✔ Améliorer un RAG naïf avec la **Recherche Hybride** (mots-clés BM25 + vecteurs) et le **Reranking**
✔ Évaluer la fidélité des réponses (éviter les hallucinations, vérifier les citations)

---

# 📖 Programme Moderne (5 Chapitres Essentiels)

## CHAPITRE 1 : Pourquoi le RAG et comment ça marche ?
- Limites du copier-coller dans le prompt (coût, taille de contexte, perte d'attention au milieu)
- Les 2 phases du RAG : **Offline (Ingestion)** et **Online (Requête)**
- **Atelier IA** : Schématiser et faire tourner un mini-RAG sur 3 fichiers texte en local.

## CHAPITRE 2 : Ingestion & Chunking (Le Nerf de la Guerre)
- Extraire du texte propre depuis des PDF complexes, Word, pages web
- Stratégies de découpage : taille fixe, chevauchement (*overlap*), découpage sémantique / par titres
- L'importance des **Métadonnées** (source, page, date, auteur) pour filtrer avant de chercher
- **Atelier IA** : Comparer deux stratégies de chunking sur un vrai document PDF et observer l'impact sur les réponses.

## CHAPITRE 3 : Bases Vectorielles, Recherche et Droits d'Accès (RBAC)
- ChromaDB / FAISS (local rapide) vs Qdrant / Pinecone / Supabase pgvector (production)
- Top-K, seuil de similarité et filtrage par métadonnées
- **Sécurité Entreprise (RBAC)** : filtrer la recherche vectorielle selon le rôle de l'utilisateur (ex : un stagiaire ne doit jamais recevoir des extraits de documents RH/Direction)
- **Atelier IA** : Indexer un dossier de documents multi-niveaux (public vs confidentiel) et prouver que le RAG bloque l'accès aux documents non autorisés.

## CHAPITRE 4 : RAG Avancé (Passer du Prototype à la Production)
- Pourquoi la recherche vectorielle seule rate parfois des noms propres ou des codes produits
- **Recherche Hybride** (Vecteurs + Mots-clés) et **Reranking** (reclasser les meilleurs passages)
- **Query Rewriting** : reformuler la question de l'utilisateur avant de chercher
- **Atelier IA** : Améliorer un RAG basique avec du reranking ou de la recherche hybride et mesurer la différence.

## CHAPITRE 5 : Projet Final du Module
- **Mini-Projet** : Créer un **Assistant Documentaire Sourcé** complet sur un corpus réel (ex : mes propres cours, des contrats, une documentation technique) capable de répondre en français en citant exactement le fichier et le passage utilisé, et de refuser de répondre si l'information n'est pas dans les documents.

---

# 🏆 Validation du Module
1. Savoir diagnostiquer si une mauvaise réponse RAG vient du **Retrieval** (mauvais passages trouvés) ou de la **Generation** (le LLM a mal lu le passage).
2. Avoir un système RAG fonctionnel avec citations vérifiables.

Prochaine étape : **Module 07 : Agents IA et Workflows Automatisés**.
