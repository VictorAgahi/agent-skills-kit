---
name: adr
description: Rediger un Architecture Decision Record - contexte, options, decision, consequences - dans docs/adr/ ou le bundle OKF. Utiliser quand un choix d'architecture structurant est fait ou doit etre tranche (base de donnees, decoupage, outil, protocole).
tags: architecture, backend
---

# ADR

Un fichier par decision : `docs/adr/NNNN-titre-court.md` (numero croissant, jamais reutilise).

Sections :
1. **Contexte** : la contrainte et ce qui force un choix maintenant.
2. **Options** : 2 a 4 solutions reelles, avec avantages et couts.
3. **Decision** : l'option retenue, en une phrase, et pourquoi elle l'emporte.
4. **Consequences** : ce qui devient facile, difficile, a surveiller ; comment revenir en arriere.
5. **Statut** : propose / accepte / remplace par NNNN.

Regles : ecrire apres avoir demande a l'utilisateur de trancher (l'agent propose, ne decide pas) ; une decision remplacee n'est pas supprimee, son statut change ; pas de secret.
