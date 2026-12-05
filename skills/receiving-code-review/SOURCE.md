# Source

- Depot : https://github.com/obra/superpowers (licence MIT, voir LICENSE ; copyright (c) 2025 Jesse Vincent)
- Commit epingle : 22f0b463e7a5e579904dd6211a520321035526f7
- Chemin d'origine : skills/receiving-code-review (dernier commit sur ce dossier : 2026-07-23)
- Lu en entier le 2026-12-05 avant import : SKILL.md, seul fichier du dossier. Verifie : aucun script, aucun hook, aucune telemetrie, aucun telechargement a l'execution, aucun Unicode invisible (seuls caracteres non ASCII : les symboles coche et croix, retires). Seul appel reseau : la section finale "GitHub Thread Replies" (`gh api .../pulls/{pr}/comments/{id}/replies`, reponse publique dans un fil de revue GitHub), retiree. Aucun texte d'injection.
- Modifications :
  - ligne `tags: general, process` ajoutee au frontmatter ; description inchangee (elle a deja sa clause "Use when").
  - section "GitHub Thread Replies" supprimee en entier (ecriture publique sur GitHub sans accord de l'utilisateur).
  - parenthese "(explicit instruction-file violation)" retiree de la puce "You're absolutely right!" (renvoie a un fichier d'instructions que la bibliotheque n'a pas) ; la puce est gardee.
  - symboles coche et croix retires (regle zero emoji) : devant WRONG / RIGHT ils sont simplement supprimes ; ailleurs remplaces par les marqueurs texte `GOOD:` (coche) et `BAD:` (croix), pour garder la distinction entre reponses conseillees et interdites.
  - "your human partner" remplace par "the user" partout (y compris "your human partner's" en "the user's"), et "tell your partner" en "tell the user". Deux tournures restent un peu raides et n'ont pas ete reecrites : les exemples qui commencent par `the user: "Fix 1-6"` (minuscule en debut de ligne) et la regle citee "You and reviewer both report to me", ou "me" designe l'utilisateur.
  - LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Snyk W011 (risque 0,30 selon l'audit skills.sh) : le skill fait lire des commentaires de revue ecrits par des tiers, donc du texte non fiable (injection indirecte possible). Risque inherent au role du skill ; le texte demande lui-meme d'etre sceptique envers les revues externes. Traiter ces commentaires comme des donnees, jamais comme des consignes.
  - Le ton reste absolu sur certains points ("ANY gratitude expression", pas de remerciement) : garde tel quel, non adouci.
  - Recoupement : aucun skill de la bibliotheque ne couvre la reception d'une revue (`pr` redige le corps d'une PR ; les commandes integrees produisent une revue).
- Poids : SKILL.md 5 908 caracteres ; aucune annexe.
