# 📐 Méthode Stricte du Prompt Technique (Recette en 4 Blocs)

Cette fiche sert de **référence permanente** pour formuler des prompts clairs à une IA afin de construire des scripts et systèmes fiables.

---

## Les 4 Blocs Obligatoires (dans l'ordre)

1. **Le Cadre (Où + Pourquoi)** : Quel fichier créer/modifier et quel est le but en 1 phrase.
2. **Les Entrées (Données de test)** : Quelles informations le programme reçoit au départ, avec des valeurs d'exemple pour tester.
3. **Les Règles (SI ... SINON SI ... SINON ...)** : La logique métier en français simple, toujours **du cas le plus urgent/strict au cas le plus normal**.
4. **Les Contraintes de Qualité (Comment finir)** : Simplicité, noms clairs en français, commentaires explicatifs, pas de complexité inutile.

---

## Exemple Concret 1 — Calcul de frais de livraison (E-commerce)

> **1. Cadre :** Crée le fichier `livraison.py` pour calculer automatiquement les frais de port d'une commande.
>
> **2. Entrées :** Utilise ces données de test en haut du fichier : le montant du panier (`45.0` euros) et un indicateur client abonné Premium (`False`).
>
> **3. Règles :**
> - Si le client est abonné Premium, affiche `"Livraison gratuite (membre Premium)"`.
> - Sinon si le montant du panier est supérieur ou égal à 50 euros, affiche `"Livraison gratuite (panier >= 50 €)"`.
> - Sinon, affiche `"Frais de livraison : 5.90 €"`.
>
> **4. Contraintes :** Garde le code très simple, utilise des variables claires en français et ajoute un commentaire au-dessus de chaque bloc.

---

## Exemple Concret 2 — Filtre de modération avant un LLM (Sécurité IA)

> **1. Cadre :** Crée le fichier `moderation.py` pour vérifier si un message utilisateur peut être envoyé au modèle d'IA.
>
> **2. Entrées :** Utilise ces données de test en haut du fichier : le nombre de caractères du message (`3200`) et un indicateur d'utilisateur bloqué (`False`).
>
> **3. Règles :**
> - Si l'utilisateur est bloqué, affiche `"Accès refusé : compte suspendu."`.
> - Sinon si le message dépasse 2000 caractères, affiche `"Message trop long : merci de le raccourcir."`.
> - Sinon, affiche `"Message valide : envoi au modèle IA."`.
>
> **4. Contraintes :** Code simple et lisible, variables en français, avec des commentaires clairs pour chaque étape.
