# Source

- Depot : https://github.com/riekelt/technical-writer (licence MIT, voir LICENSE ; copyright (c) 2026 riekelt)
- Commit epingle : d6c17be81adad54ee9b0fc90af54e3817846011d
- Chemin d'origine : plugins/technical-writer/skills/technical-writing
- Lu en entier le 2026-12-05 avant import : SKILL.md, references/truth.md et references/style.md (les deux annexes, seulement balayees par motifs lors de la recherche, ont ete lues en entier ici). Verifie : aucun script, aucun hook, aucune telemetrie, aucun appel reseau, aucun Unicode invisible (fichiers en ASCII pur). Texte proche d'une injection : aucun ; la seule consigne qui ecrit hors du document cible etait l'ajout d'une ligne au CLAUDE.md du projet, retiree.
- Modifications :
  - description reecrite avec une clause "Use when" (l'originale commencait par "Load for any technical writing" et pouvait sur-declencher) ; elle exclut maintenant les corps de PR (skill `pr`) et les instructions pour agents (skills, AGENTS.md, CLAUDE.md : skill `writing-for-agents`). Originale : "Load for any technical writing, editing, or review: READMEs, guides, specs, design docs, decision records, runbooks, postmortems, changelogs, tickets, API references, diagrams. When a narrower skill also matches, load both: it builds on this one's rules. Not for code, commit messages, chat replies, or marketing copy."
  - ligne `tags: general, knowledge` ajoutee au frontmatter.
  - section "When to invoke" : retires la phrase "then the matching document-type skill on top. These are routing hints; each skill's own body is the authority.", la consigne d'ecrire une ligne dans le CLAUDE.md du projet ("record the invocation in project memory") et la table de routage vers 10 skills du meme depot (writing-design-docs, recording-decisions, writing-changelogs, writing-runbooks, writing-issues, writing-postmortems, documenting-legacy-codebases, diagramming-processes, documenting-contracts, reviewing-technical-prose). Remplaces par une phrase qui garde le seul renvoi utile, vers `reviewing-technical-prose` (importe avec ce skill).
  - LICENSE de la racine du depot ajoute. references/ identique a la source ; tout le reste est identique (controle par diff -r).
- Avertissements :
  - Depot jeune d'un seul auteur : 50 etoiles, cree le 2026-08-19, dernier commit le 2026-12-01. Surveiller la maintenance ; le compteur d'installations (33 K) est gonfle par l'installation en lot.
  - Restes de l'ecosysteme d'origine laisses tels quels : "Rule precedence" cite encore "the active document-type skill" (point 2 et paragraphe suivant), sans skill de ce type dans la bibliotheque ; la regle reste lisible (aucune exception ne s'applique).
  - Regles de style fortes et personnelles : pas de tiret cadratin ni demi-cadratin, titres en casse de phrase, longue liste de tournures bannies. A appliquer aux documents du projet seulement si elles ne contredisent pas ses conventions (la section "Rule precedence" le prevoit).
  - Recoupements partiels : `adr` fixe le format des decisions d'architecture (ce skill n'en donne que les regles d'ecriture) ; `writing-for-agents` couvre les documents lus par des agents, exclus de la description ; `conventions` impose deja zero emoji.
- Poids : SKILL.md 8 641 caracteres (au-dela du seuil d'avertissement de 8 000) ; references/style.md 9 627 et references/truth.md 6 400 caracteres, charges a la demande.
