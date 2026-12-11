# 🧠 DEEP LEARNING ET TRANSFORMERS
## Module 04 - Comprendre le Cœur des IA Modernes

Version : 2.0 (Moderne & Haut Niveau d'Abstraction)

---

# 🎯 Mission

Tu n'as pas besoin de dériver des matrices à la main pour être Ingénieur IA. Mais tu dois comprendre **comment pensent et fonctionnent les modèles modernes** (réseaux de neurones, embeddings, Transformers) pour savoir les utiliser, les choisir, et diagnostiquer leurs limites.

---

# 🎓 Objectif Final

À la fin de ce module, je dois être capable de :
✔ Expliquer simplement ce qu'est un neurone artificiel, une couche, des poids et la rétropropagation
✔ Comprendre ce qu'est un **Embedding** (représenter le sens des mots/images en vecteurs)
✔ Comprendre l'architecture **Transformer** et le mécanisme d'**Attention** au niveau conceptuel
✔ Savoir naviguer sur **Hugging Face** et utiliser un modèle open-source (texte, audio ou vision) via Python/API
✔ Savoir quand faire du **Prompting**, du **RAG**, ou du **Fine-Tuning** (LoRA/QLoRA)

---

# 📖 Programme Moderne (4 Chapitres Essentiels)

## CHAPITRE 1 : Les Réseaux de Neurones sans Maths Lourdes
- Neurones, poids, biais, fonction d'activation, fonction de perte (Loss) et descente de gradient (analogie de la descente de montagne dans le brouillard)
- Vision (CNN/ViT) vs Séquences : pourquoi le Deep Learning excelle sur les images, l'audio et le texte
- **Atelier IA** : Visualiser l'entraînement d'un petit réseau (ex : classification d'images simples) avec un script généré par l'IA.

## CHAPITRE 2 : Embeddings & Espace Sémantique (Concept Clé !)
- Comment une machine transforme un mot, une phrase ou une image en liste de nombres (vecteur)
- Similarité cosinus : comment l'IA sait que "Roi - Homme + Femme ≈ Reine" ou que deux phrases veulent dire la même chose
- **Atelier IA** : Générer des embeddings sur des phrases en français et mesurer leur proximité sémantique.

## CHAPITRE 3 : La Révolution Transformer & Hugging Face
- Comment fonctionne un LLM sous le capot : Tokenisation → Embeddings → Self-Attention → Prédiction du prochain token
- Différence entre modèles **Propriétaires** (API fermées) et **Open-Weight / Open-Source** (Llama, Mistral, Qwen, Gemma...)
- Explorer Hugging Face : cartes de modèles, licences, tailles (7B, 70B), quantification (GGUF/4-bit)
- **Atelier IA** : Charger et exécuter un modèle spécialisé depuis Hugging Face (ex : analyse de sentiment, transcription audio Whisper ou classification).

## CHAPITRE 4 : Fine-Tuning Pratique (LoRA) vs Prompting vs RAG
- Matrice de décision de l'ingénieur :
  - *Prompting* : changer le comportement immédiatement
  - *RAG* : donner de la connaissance fraîche/privée
  - *Fine-Tuning* : apprendre un style, un format, un jargon métier ou réduire les coûts sur un petit modèle spécialisé
- Comment préparer un **Dataset de Fine-Tuning** propre (format JSONL, qualité > quantité, éviter la fuite de données)
- Comprendre **LoRA / QLoRA** (adapter un modèle sans tout réentraîner à coût abordable)
- **Atelier IA** : Préparer un petit jeu de données JSONL avec l'IA, lancer un fine-tuning (via API managée ou notebook cloud) et comparer objectivement le modèle fine-tuné face au modèle de base.
- **Mini-Projet** : Comparer un modèle généraliste via API avec un modèle spécialisé (Hugging Face ou fine-tuné) sur une tâche métier précise (ex : classification de tickets clients ou extraction structurée) avec mesures de coût, vitesse et précision.

---

# 🏆 Validation du Module
1. Savoir expliquer avec des mots simples ce que sont un Token, un Embedding et l'Attention.
2. Savoir justifier le choix entre Prompting, RAG et Fine-Tuning sur 3 cas réels.

Prochaine étape : **Module 05 : Ingénierie des LLM et Prompting Avancé**.
