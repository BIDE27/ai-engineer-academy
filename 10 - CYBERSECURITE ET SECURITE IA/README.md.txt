# 🛡️ CYBERSÉCURITÉ APPLIQUÉE & SÉCURITÉ DES SYSTÈMES IA
## Module 10 - Protéger les Données, les APIs, le Code IA et les Modèles

Version : 2.0 (Moderne & 100 % Pratique Gratuite)

---

# 🎯 Mission

Une entreprise sérieuse n'embauche jamais quelqu'un qui déploie des systèmes vulnérables. Quand on construit à 90 % avec l'IA, **le risque numéro 1 est d'introduire des failles de sécurité sans s'en rendre compte** (clés exposées, injections SQL, failles d'authentification, fuite de données via LLM).

Ta mission : me former à la **Cybersécurité défensive appliquée au Cloud, aux APIs et à l'IA**, pour être capable d'auditer n'importe quel système, de détecter les failles générées par l'IA et de les corriger.

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Comprendre les bases réseau et web indispensables (HTTPS/TLS, DNS, Pare-feu, Auth, JWT, OAuth, IAM / Moindre privilège)
✔ Identifier et bloquer les failles classiques du **OWASP Top 10** (Injections SQL, XSS, contrôle d'accès cassé, secrets exposés)
✔ Identifier et bloquer les failles spécifiques à l'IA (**OWASP Top 10 for LLM** : Prompt Injection, Data Poisoning, fuite de données, exécution de code non sécurisée)
✔ Utiliser des outils professionnels gratuits d'audit de sécurité (`bandit`, `pip-audit`, `trivy`, scanners de secrets)
✔ Piloter l'IA pour corriger des vulnérabilités tout en sachant vérifier manuellement que la faille est vraiment fermée

---

# 📖 Programme Moderne (5 Chapitres Essentiels — 0 €)

## CHAPITRE 1 : Fondations Cyber & Principe du Moindre Privilège
- Surface d'attaque : comment un attaquant pense (chaîne d'attaque)
- HTTPS/TLS, hachage vs chiffrement (pourquoi on ne stocke jamais un mot de passe en clair)
- Authentification vs Autorisation (**IAM**, principe du moindre privilège : ne donner que les droits strictement nécessaires)
- **Atelier IA** : Auditer la configuration d'un projet et repérer les permissions trop larges ou secrets exposés.

## CHAPITRE 2 : Sécurité Web & API (OWASP Top 10)
- **Injection SQL** & validation des entrées (pourquoi ne jamais faire confiance à ce qu'envoie l'utilisateur)
- **Broken Access Control** (IDOR : modifier un ID dans l'URL pour voir les données d'un autre client)
- CORS, Rate Limiting, gestion sécurisée des sessions et tokens JWT
- **Atelier IA** : Analyser une mini-API volontairement vulnérable, exploiter la faille en local de manière éthique, puis guider l'IA pour la corriger.

## CHAPITRE 3 : Sécurité Spécifique à l'IA (OWASP Top 10 for LLM)
- **Prompt Injection directe & indirecte** (piéger un agent via un document PDF ou une page web qu'il lit)
- **Excessive Agency** : pourquoi un agent IA ne doit jamais avoir accès en écriture/suppression sans validation humaine
- Fuite de données sensibles (PII), empoisonnement de base RAG et vol de modèle
- **Atelier IA** : Tester des attaques de Prompt Injection sur son propre assistant en local et mettre en place des défenses multicouches.

## CHAPITRE 4 : Audit de Code Généré par l'IA & Outils Gratuits (DevSecOps)
- Pourquoi les LLM génèrent parfois du code vulnérable (vieux patterns, dépendances compromises)
- Lancer des scanners gratuits en local : `bandit` (audit sécurité Python), `pip-audit` (failles dans les bibliothèques), détection de secrets avant `git push`
- **Atelier IA** : Passer tout son portfolio au scanner de sécurité et corriger 100 % des alertes critiques.

## CHAPITRE 5 : Projet Final du Module (Audit Complet)
- **Mini-Projet** : Prendre un système complet (API + Base de données + RAG/Agent), réaliser un **rapport d'audit cybersécurité professionnel**, corriger toutes les failles critiques, et re-tester pour prouver la sécurisation.

---

# 🏆 Validation du Module
1. Savoir repérer une faille d'Injection SQL, un secret exposé ou un défaut de contrôle d'accès dans un code généré par l'IA.
2. Savoir expliquer les risques majeurs de l'OWASP LLM Top 10 et comment s'en protéger.
3. Avoir un portfolio propre, audité avec `bandit` et `pip-audit`, avec zéro faille critique.

---

# 🎓 Fin du Parcours Complet
Félicitations ! Tu maîtrises désormais les 4 piliers complémentaires : **IA + Data Science + Big Data + Cybersécurité**, avec un portfolio complet et audité, prêt pour travailler en solo comme dans les plus grandes entreprises.
