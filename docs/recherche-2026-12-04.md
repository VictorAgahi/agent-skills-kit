# Recherche du 2026-12-04 : skills, MCP, formats et pratiques pour le developpement assiste par IA et la reduction de tokens

Statut : rapport de recherche en lecture seule. Debut 00:54, fin 01:29 (heure de Paris, limite absolue 02:00).
Rien n'a ete installe, execute, clone ni modifie. Ce fichier est le seul fichier cree.

## 0. Methode, garde-fous et legende

- Sources : API GitHub via `gh api` (etoiles, licence, dernier commit de la branche par defaut, advisories de securite publiees, README et SKILL.md lus en ligne) et pages de documentation officielles (WebFetch, WebSearch). Etoiles et dates rafraichies le 2026-12-04 vers 01:16 (heure de Paris), sauf mention "lu plus tot" (lu plus tot dans la session, non rafraichi).
- Tout contenu externe est traite comme une donnee non fiable. Aucune instruction trouvee dans un README ou un SKILL.md n'a ete suivie. Les seuls traitements appliques a du contenu tiers : filtres de texte (grep) et parcours en flux d'archives GitHub en memoire (Python en mode isole `-I`, aucun fichier extrait sur disque, aucun code tiers execute).
- URL d'un depot : `https://github.com/<proprietaire>/<depot>` sauf mention.
- Marqueurs de gain : [M] mesure localement ; [D] documente par Anthropic (URL en annexe) ; [E] annonce par l'editeur de l'outil, non verifie independamment ; [Est] estimation de l'auteur (environ 4 octets par token, grossiere, non mesuree).
- "non verifie" = non confirme par une source consultee.
- Aucune mesure n'a ete faite sur les sessions de l'auteur : tout gain en tokens est une estimation ou une annonce, pas un resultat.

---

## 1. Resume et top 10

### 1.1 Resume (10 lignes)

1. Les gains les plus surs sont locaux et sans installation : `AGENTS.md` d'un projet d'infra prive (23 478 octets, 101 lignes, charge a chaque session), `SKILL.md` graphify (83 595 octets, 1 543 lignes), connecteurs claude.ai dont les instructions de serveur sont injectees dans le prompt systeme.
2. RTK (deja installe, hook PreToolUse) couvre la compression des sorties de commandes : ne pas empiler caveman, headroom ou context-mode dessus.
3. Matt Pocock : depot exact `mattpocock/skills` (MIT, 338 608 etoiles). Cloudflare : `cloudflare/skills` (Apache-2.0, 3 593 etoiles). Import propre = copie epinglee au SHA + `SOURCE.md`, apres lecture complete, jamais via `/plugin install`.
4. OKF : la spec normative vivante est `open-knowledge-format/open-knowledge-format` (v0.3, SPEC.md). Les depots Google sont obsoletes (ancien depot deprecie, `knowledge-catalog/okf` fige en v0.2). Le bundle de l'auteur s'ecarte de la v0.3 sur 8 points ; 3 concernent les fichiers reserves (frontmatter dans `log.md` et dans un index de sous-dossier, format du journal) et le rendent non conforme au sens strict du paragraphe 11.1.
5. Securite locale : le paquet graphify installe (0.9.23) est dans la plage vulnerable de GHSA-pcc4-rvhr-2pr8 (< 0.9.70) ; la provenance du SKILL.md local (version 0.17.1, libelle "Ontology Studio") n'est pas verifiee.
6. Des advisories publiees existent pour Serena (dont 1 critique, RCE), codebase-memory-mcp (5), headroom (2), RTK (3), Graphify (2).
7. Elements suspects releves : README de claude-mem adresse aux agents IA, hook SessionStart de superpowers, installeurs curl-pipe-sh, telemetrie active par defaut (caveman CLI, headroom, claude-mem), flux `skill-feedback` de Cloudflare vers des issues publiques (section 2.5). Aucune compromission averee constatee, mais le scan est etroit.
8. Les chiffres de gain des outils tiers sont des annonces d'editeurs. Seuls chiffres documentes : mecanique du cache de prompts (lecture 0,1x, ecriture 1,25x ou 2x) et "Code Mode" de Cloudflare (environ 1 000 tokens contre environ 1 170 000).
9. Verdicts : importer apres lecture complete (selection Matt Pocock, cloudflare-one) ; tester en bac a sable (CodeGraph, codebase-memory-mcp >= 0.10.0, Context7, plugins LSP) ; ignorer (context-mode, headroom, claude-mem, claude-context, caveman, superpowers, GitNexus).
10. Limites et non-verifie : section 6.

### 1.2 Top 10 des recommandations (ordre : valeur / risque)

| Rang | Recommandation | Gain attendu | Risque | Effort |
|---|---|---|---|---|
| 1 | Alleger `AGENTS.md` d'un projet d'infra prive : garder garde-fous et pointeurs, deplacer historique, feuille de route et echeances vers `docs/` ou le bundle OKF `.claude/knowledge` (lus a la demande). Outils : `/doctor prompt-audit` (v2.1.283+) [D] et le skill `writing-for-agents` (section 4). | [M] 23 478 octets charges a chaque session, soit environ 5 900 tokens [Est] ; cible 6 000 octets (environ 1 500 tokens), soit environ 4 400 tokens gagnes par session [Est]. La doc memoire indique que les fichiers longs "consume more context and reduce adherence" [D]. Observe : ce fichier est aussi injecte dans le contexte des sous-agents (present dans celui de ce sous-agent de recherche), donc paye a chaque lancement de sous-agent. | Faible : reversible par git ; ne pas perdre la regle VM 101 interdite ni les garde-fous 1 a 4. | 1 a 2 h |
| 2 | Couper les connecteurs claude.ai inutiles aux sessions de code (design, messagerie, stockage, generation de medias, documents : a desactiver cote claude.ai ; Notion et Playwright sont des MCP utilisateur de `~/.claude.json`, a retirer seulement si inutiles). Observe dans la session de recherche (qui herite vraisemblablement de celle de l'auteur : a confirmer) : chaque serveur injecte ses "instructions de serveur" dans le prompt systeme et plusieurs centaines de noms d'outils differes sont listes. | Quelques milliers de tokens par session [Est, non mesure], relus a chaque tour au tarif cache. | Nul : reversible. | 10 min |
| 3 | Traiter graphify local : (a) paquet 0.9.23 dans la plage vulnerable GHSA-pcc4-rvhr-2pr8 (< 0.9.70 : lecture de fichiers hote / exfiltration a l'indexation d'un depot non fiable) : ne pas l'executer sur des depots tiers ; mettre a jour apres lecture du changelog ; (b) SKILL.md de 83 595 octets pour une recommandation de moins de 500 lignes et 5 000 tokens : eviter l'invocation integrale, preferer `graphify query` en CLI ; (c) provenance du SKILL.md non verifiee. | Environ 21 000 tokens evites par invocation [Est] ; apres compaction, seuls les 5 000 premiers tokens d'un skill invoque sont rattaches [D]. | Reduit la surface d'attaque. | 30 min |
| 4 | Garder RTK : mesurer (`rtk gain`), mettre a jour 1.2.0 vers 1.3.0 (v1.3.0 du 2026-11-30) apres lecture des notes de version, ne pas ajouter d'autre outil sur PreToolUse. | [E] 60 a 90 % annonces par l'editeur (repris dans RTK.md) ; verifiable localement. | Moyen : 3 advisories publiees (aucune ne vise `rtk hook claude` en 1.2.0 d'apres les plages de versions : a confirmer). | 15 min |
| 5 | Hygiene de session et de cache : `/clear` entre taches, `/compact` avec consigne de focus, `/rewind`, ne pas changer de modele, d'effort ou de serveurs MCP en cours de session, TTL de cache 1 h si pauses longues (reglages documentes), lire la ligne cache de `/usage`. | Majeur mais non chiffre par la doc [D] ; lecture cache 0,1x, ecriture 5 min 1,25x, ecriture 1 h 2x (0,05x en lecture pour Opus 5.5 et Sonnet 5.5 d'apres la page lue : a reverifier). | Nul. | Habitude |
| 6 | Aligner le bundle OKF, son template et le skill `okf-bundle` sur la spec v0.3 (8 ecarts, section 3) ; epingler la spec au SHA 527e81aff55992be21507e97004286789126f88c. | Indirect : `index.md` avec descriptions = divulgation progressive. | Faible. | 1 h |
| 7 | Importer 5 skills Matt Pocock (writing-for-agents, grilling avec grill-me, handoff, diagnosing-bugs, tdd) : copie epinglee au SHA 58af1d77d729302e277e034758973e42561a63f8, SOURCE.md (MIT), apres lecture complete. | Neutre sur les tokens (environ 100 tokens de metadonnees par skill, corps charge a l'appel) ; qualite de processus. | Faible a moyen (lecture partielle faite). | 1 a 2 h |
| 8 | Importer `cloudflare-one` et les references `tunnel`, `waf` de `cloudflare` (Apache-2.0), copie epinglee au SHA 47dfc2ce969bf62acf8bc231198ade4bb02712e0, sans plugin, sans MCP, sans `skill-feedback`. | Neutre ; utile pour Access et Tunnel gerees par OpenTofu. | Moyen si plugin (MCP distant) ; faible en copie nettoyee. | 1 h |
| 9 | Plugins officiels de navigation de code (LSP) selon les langages des depots : `typescript-lsp`, `ruby-lsp`, `pyright-lsp` (marketplace Anthropic ; `rust-analyzer-lsp` deja active). Aucun plugin HCL ou YAML dans la liste lue. | [D] navigation par symboles a la place de cycles grep puis lecture de fichiers (doc couts) ; non chiffre. | Faible (plugins Anthropic). | 15 min |
| 10 | Bac a sable (copie d'un depot non sensible, 5 questions avant/apres) : CodeGraph (MIT, aucun advisory publie), puis codebase-memory-mcp >= 0.10.0, Context7 pour la documentation de bibliotheques. | [E] chiffres editeur seulement ; a mesurer. | Moyen : installeurs curl-pipe-sh, serveurs distants. | 2 h |

A ne pas installer (details section 2) : context-mode (Elastic License 2.0 et chevauchement probable avec RTK, non teste), headroom (proxy dans le chemin de l'API), claude-mem (injection destinee aux agents, telemetrie, offre payante), claude-context (embeddings et base vectorielle externes dans la configuration de tete du README), caveman (doublon ponytail), superpowers (injection SessionStart a chaque session), GitNexus (PolyForm Noncommercial), jcodemunch-mcp (licence a double usage).

### 1.3 Constats locaux mesures (aucune installation)

| Element | Mesure | Commande ou source |
|---|---|---|
| `<projet-infra>/AGENTS.md` | 23 478 octets, 101 lignes (environ 232 octets par ligne : la regle des 200 lignes est respectee a la lettre, pas dans l'esprit) | `wc` |
| `~/.claude/skills/graphify/SKILL.md` | 83 595 octets, 1 543 lignes ; `.graphify_version` = 0.17.1 | `wc`, lecture |
| Paquet graphify installe | `graphifyy v0.9.23`, executables `graphify` et `graphify-mcp` dans `~/.local/bin` | `uv tool list` |
| Graphify amont | PyPI et tag `v0.9.126` du 2026-12-03 ; aucun tag 0.10 a 0.17 parmi les 100 plus recents, un tag `v1.0.0` existe (non examine) ; branches `v8` (defaut), `main` (pyproject 0.1.14), `v7` (0.7.19) | `gh api`, PyPI |
| RTK | 1.2.0 (dossier Homebrew Cellar) ; derniere release v1.3.0 (2026-11-30) | `ls`, `gh api` |
| `~/.claude/settings.json` | modele `sonnet`, effort `medium`, plugins actifs : rust-analyzer-lsp (marketplace officielle), ponytail, cache-tax, flightdeck, prismantis, meta-stop-lock (non audites) ; aucun serveur MCP dans ce fichier | lecture des noms de cles uniquement |
| Hooks | PreToolUse : `rtk hook claude` ; Stop, Notification, UserPromptSubmit, SessionEnd : `~/.claude/bin/waiting.sh` (script non lu) | lecture |
| MCP utilisateur (`~/.claude.json`) | `notion`, `playwright` | noms uniquement |
| Serveurs MCP observes en session | Connecteurs claude.ai (prefixe `mcp__claude_ai_`) : six connecteurs personnels (design, messagerie, stockage, generation de medias, documents) ; MCP utilisateur : notion, playwright (`~/.claude.json`) ; autres : `claude-artifacts` (origine non verifiee) et `easel` (plugin cc-plugin-easel) | prompt systeme et liste d'outils differes de la session |

---

## 2. Tableau comparatif

Colonnes : depot, type, etoiles, dernier commit (branche par defaut) et auteurs principaux (commits), licence, apport, gain de tokens, risque de securite, verdict.

### 2.1 Formats et normes

| Depot | Type | Etoiles | Dernier commit ; auteurs | Licence | Apport | Gain tokens | Risque | Verdict |
|---|---|---|---|---|---|---|---|---|
| open-knowledge-format/open-knowledge-format | format | 479 | 2026-11-18 ; firat-elbey 16, amirhormati 13 | Apache-2.0 | Spec OKF v0.3 : bundle de connaissances Markdown + frontmatter YAML, `index.md` et `log.md` reserves | Indirect (divulgation progressive via les index) | Faible (documentation) | Importer comme reference, epingler au SHA 527e81a |
| GoogleCloudPlatform/open-knowledge-format | format (ancien depot) | 1 644 | 2026-11-18 ; amirhormati 7 | Apache-2.0 | Ancien depot, v0.2, deprecie le 2026-11-18 | - | Faible | Ignorer (obsolete) |
| GoogleCloudPlatform/knowledge-catalog (dossier `okf/`) | format (copie figee) | 9 782 | 2026-12-03 (depot actif, `okf/` fige en v0.2) ; libei 143, feixufeixu 92 | Apache-2.0 | Copie v0.2 de la spec ; cible actuelle de la reserve du skill `okf-bundle` | - | Faible | Ignorer pour la spec |
| agentskills/agentskills (agentskills.io/specification) | format | 27 855 | 2026-11-04 ; jonathanhefner 91 | Apache-2.0 | Standard Agent Skills : SKILL.md, champs name, description, license, compatibility, metadata, allowed-tools ; dossiers scripts, references, assets | [D] environ 100 tokens de metadonnees par skill ; corps recommande sous 5 000 tokens et 500 lignes | Faible | Adopter (deja le cas) ; voir note sur `tags` |
| agentsmd/agents.md | format | 25 841 | 2026-09-10 ; romainhuet 12 | MIT | AGENTS.md : instructions de projet pour agents ; lu nativement par Claude Code s'il n'y a pas de CLAUDE.md (v2.1.277+, doc memoire : a verifier avec `/memory`) | Charge a chaque session : le garder court | Faible | Garder, alleger |
| AnswerDotAI/llms-txt (llmstxt.org) | format | 2 709 | 2026-12-03 ; jph00 95 | Apache-2.0 | `/llms.txt` : index Markdown de documentation pour LLM | Hors sujet pour des depots prives ; `llms-full.txt` et section "Optional" : non verifie | Faible | Ignorer |

Note `tags` : la bibliotheque de l'auteur (`skills.py`) lit un champ `tags` hors spec Agent Skills. Claude Code l'ignore ; d'apres la doc lue, l'empaquetage claude.ai ou API rejette les champs inconnus (alternative : `metadata`). Point a reverifier avant tout envoi hors Claude Code.

### 2.2 Collections de skills et plugins

| Depot | Type | Etoiles | Dernier commit ; auteurs | Licence | Apport | Gain tokens | Risque | Verdict |
|---|---|---|---|---|---|---|---|---|
| mattpocock/skills | skills (plugin `mattpocock-skills` 1.3.2, 27 skills) | 338 608 | 2026-12-03 ; mattpocock 524 (auteur dominant), claude 15 | MIT | Grilling, TDD, diagnostic, handoff, specs et tickets, architecture | Neutre : metadonnees au demarrage, corps (de quelques centaines d'octets a 13 Ko) a l'appel | Faible a moyen : lecture partielle, `wizard/template.sh` non lu, scan sans motif d'exfiltration | Importer apres lecture complete (selection, section 4) |
| cloudflare/skills | skills + MCP distant (plugin `cloudflare` 1.0.4, 24 skills) | 3 593 | 2026-12-02 ; irvinebroque 119, kale-stew 25, acoyfellow 17, elithrar 13 | Apache-2.0 | Plateforme Cloudflare ; `cloudflare-one` pour Zero Trust, Access, Tunnel | Neutre ; hub `cloudflare` = 32 965 octets a l'appel | Moyen : MCP distant, flux `skill-feedback`, scripts turnstile | Importer apres lecture (cloudflare-one + references), sans plugin |
| obra/superpowers | skills + hooks | 332 249 | 2026-11-03 (push 2026-11-28) ; obra 529, arittr 79 | MIT | Methode : brainstorming, TDD, developpement par sous-agents, revue | Negatif : le hook `session-start` injecte le skill `using-superpowers` a chaque session | Moyen : injection de contexte, balise logo (section 2.5) | Ignorer (bac a sable si on veut la methode) |
| trailofbits/skills | skills securite | 8 632 | 2026-11-12 (push 2026-12-02) ; dguido 70, kz-tob 20, GrosQuildu 13 | CC-BY-SA-4.0 | Skills d'audit de securite | Neutre | Faible a moyen : ShareAlike (copie = licence heritee) ; contenu non relu en detail | Tester en bac a sable ; importer seulement apres lecture, en isolant la licence |
| anthropics/skills | skills d'exemple | 204 032 | 2026-12-01 ; rlancemartin 18, klazuka 13 | Par skill (GitHub : aucune detectee) | Skills d'exemple et de documents | Neutre | Faible | Ignorer ; lire la licence de chaque skill avant toute reprise |
| anthropics/claude-plugins-official | marketplace | 49 084 | 2026-12-02 ; equipe Anthropic | Apache-2.0 | 316 plugins : code-review, code-simplifier, claude-md-management, claude-code-setup, security-guidance, claude-security, LSP, hookify, skill-creator... Tiers presents : mattpocock-skills, superpowers, serena, cloudflare, context7, terraform. Non trouves par nom : graphify, caveman, rtk, headroom, context-mode, trail-of-bits | [D] LSP : moins de cycles grep et lecture | Faible pour les plugins Anthropic ; le README avertit qu'Anthropic ne peut pas verifier les plugins tiers et que `marketplace.json` sera reduit aux plugins Anthropic | Tester : LSP, claude-md-management ; `security-guidance` et `claude-security` ajoutent des revues LLM (cout en tokens, plugins non lus) |

### 2.3 MCP, graphes de code, memoire et compression

| Depot | Type | Etoiles | Dernier commit ; auteurs | Licence | Apport | Gain tokens | Risque | Verdict |
|---|---|---|---|---|---|---|---|---|
| Graphify-Labs/graphify | skill + CLI + MCP | 156 696 | 2026-12-03 (v0.9.126) ; safishamsi 1 372, ayushcodes10 231, Deepjyoti-Sarmah 146 | Apache-2.0 | Graphe de connaissances (code, docs), communautes, requetes BFS/DFS | [E] benchmark editeur (6 cas, BENCHMARKS.md) ; skill local environ 21 000 tokens a l'appel [Est] | Moyen a eleve : 2 advisories high (GHSA-pcc4-rvhr-2pr8 lecture de fichiers/exfiltration, corrigee 0.9.70 ; GHSA-g6c9-j4vm-mwq4 SMB Windows, corrigee 0.9.115), 1 763 issues ouvertes dont #5182 et #5234 | Tester en bac a sable apres mise a jour ; jamais sur depots tiers |
| DeusData/codebase-memory-mcp | MCP (graphe de code) | 49 565 | 2026-12-04 ; DeusData 3 926, BernhardJackiewicz 210 | MIT | Graphe de code local, requetes MCP | [E] README et preprint (non verifie) | Moyen : 5 advisories du 2026-11-17 (2 high de type memoire, corrigees 0.9.0 ; derniere corrigee 0.10.0) ; installeur curl-pipe-sh | Tester en bac a sable (>= 0.10.0) |
| colbymchenry/codegraph | MCP (graphe de code) | 79 503 | 2026-12-03 ; colbymchenry 1 855 | MIT | Index AST local (tree-sitter) et MCP | [E] non reverifie | Moyen : aucun advisory publie ; installeur curl-pipe-sh sur la branche `main` (non epinglee) | Tester en bac a sable |
| oraios/serena | MCP (LSP) | 31 942 | 2026-11-27 ; opcode81 1 825, MischaPanch 1 158 | GitHub : NOASSERTION ; README : MIT (SolidLSP) + GPL-3.0-or-later (application) | Navigation et edition par symboles via LSP ; plugin dans la marketplace | [E] | Eleve : 3 advisories dont 1 critique (SSTI vers RCE, corrigee 1.7.0), 1 high (pickle vers RCE, corrigee 2.0.0), tableau de bord expose (corrigee 1.5.2) | Tester seulement >= 2.0.0, en bac a sable |
| zilliztech/claude-context | MCP (recherche vectorielle) | 12 750 | 2026-11-24 ; zc277584121 141 | MIT | Index semantique du code | [E] | Eleve pour des depots prives : la configuration montree en tete de README utilise `OPENAI_API_KEY` et un Milvus ou Zilliz Cloud (le code part probablement vers des services tiers ; alternatives locales plus bas dans le README et flux exact : non verifie) | Ignorer |
| mksglu/context-mode | hooks + MCP | 34 726 | 2026-12-03 ; mksglu 3 863 | Elastic License 2.0 (GitHub : NOASSERTION) | Sorties d'outils dans un SQLite local, recherche | [E] 99,4 % des octets de sortie economises (mediane de 36 cas de plus de 10 Ko, banc du 2026-11-01, auto-rapporte) | Moyen : licence, chevauchement probable avec le hook PreToolUse de RTK (non teste), service Gateway payant distinct | Ignorer |
| headroomlabs-ai/headroom | proxy de compression + MCP | 81 457 | 2026-12-02 ; chopratejas 1 433, JerrettDavis 391 | Apache-2.0 | Compression de contexte | [E] exemple du README : 55 957 vers 24 340 tokens | Eleve : proxy dans le chemin de l'API, 2 advisories (CSWSH high corrigee 0.35.0 ; lecture de fichier arbitraire corrigee 0.43.0), balise de telemetrie par defaut | Ignorer |
| thedotmack/claude-mem | memoire persistante (plugin) | 121 606 | 2026-12-03 ; thedotmack 2 903, Afloat16 467 | Apache-2.0 | Capture et reinjection de memoire de sessions | [E] non releve | Eleve : paragraphe du README adresse aux agents IA, analytics actives par defaut, offre payante CMEM Pro | Ignorer |
| JuliusBrussee/caveman | skill et CLI de style | 124 715 | 2026-11-30 ; JuliusBrussee 1 518, claude 196 | Apache-2.0 | Reponses laconiques | [E] README : par rapport a "be concise", /caveman retire 3 % de plus (mediane), /ultracave 35 % ; regles d'environ 1 160 tokens d'entree ; billet JetBrains cite (86 taches, 8,5 % de tokens de sortie en moins, p = 0,82) non relu | Moyen : telemetrie CLI par defaut (nombre de commandes, tokens, identifiant d'installation, OS, IP), installeurs curl-pipe-sh ; doublon de ponytail | Ignorer |
| rtk-ai/rtk | CLI + hook PreToolUse | 88 713 | 2026-12-01 (branche develop) ; KuSh 723, aeppling 692, pszymkowiak 247 | Apache-2.0 | Filtre les sorties de commandes avant le modele | [E] 60 a 90 % annonces ; mesurable par `rtk gain` | Moyen : 3 advisories (GHSA-7gxq-fvfc-g327 high, <= 0.40.0 ; GHSA-fvvm-949w-qj4w, < 0.32.0 ; GHSA-fqgj-m2gp-mr3q, plugin OpenClaw 1.0.0, sans version corrigee) ; installeur curl-pipe-sh | Garder, mettre a jour, mesurer |
| upstash/context7 | MCP documentation | 65 846 | 2026-12-03 ; enesgules 476, fahreddinozcan 253 | MIT | Documentation de bibliotheques a jour ; plugin officiel vers un MCP distant | Qualitatif (moins de recherches web) | Faible a moyen : serveur distant tiers (les requetes quittent la machine) ; aucun advisory | Tester |
| opentofu/opentofu-mcp-server | MCP documentation | 117 | 2026-09-04 (push 2026-09-21) ; Yantrio 42 | MPL-2.0 (GitHub : NOASSERTION) | Documentation et registre OpenTofu | Qualitatif | Faible (1 auteur, faible adoption) | Tester si besoin ; plugin `terraform` de la marketplace : compatibilite OpenTofu non verifiee |

### 2.4 Autres references (non retenues ou hors besoin immediat)

| Depot (proprietaire/nom) | Etoiles (rafraichies le 2026-12-04, sauf vercel-labs/skills : lu plus tot) | Licence | Remarque | Verdict |
|---|---|---|---|---|
| mem0ai/mem0 ; getzep/graphiti ; topoteretes/cognee | 70 016 ; 33 288 ; 33 829 | Apache-2.0 (les trois) | Couches de memoire externes : doublon de la memoire automatique de Claude Code et du bundle OKF | Ignorer |
| basicmachines-co/basic-memory | 4 827 | AGPL-3.0 | Memoire en Markdown ; licence copyleft reseau | Ignorer |
| microsoft/LLMLingua | 6 940 | MIT | Compression de prompts par petit modele ; non integre a Claude Code, perte d'information possible | Ignorer |
| Aider-AI/aider (repo-map) | 50 357 ; dernier push 2026-05-22 | Apache-2.0 | Concept : carte du depot avec budget de 1 000 tokens par defaut (`--map-tokens`) ; usage de tree-sitter ou ctags : non verifie | Retenir le concept seulement |
| abhigyanpatwari/GitNexus | 49 049 | PolyForm Noncommercial d'apres ma lecture (GitHub : NOASSERTION) | Graphe de code | Ignorer (licence) |
| jgravelle/jcodemunch-mcp | 2 891 | double usage d'apres ma lecture (GitHub : NOASSERTION) | Index de code MCP | Ignorer (licence) |
| kalil0321/reverse-api-engineer | 5 054 ; 2026-11-29 ; kalil0321 560 | MIT | Ingenierie inverse d'API a partir de captures de navigateur | Tester en bac a sable si le besoin apparait |
| vercel-labs/agent-browser | 55 337 ; 2026-12-03 ; ctate 430 | Apache-2.0 | CLI de navigation ; reference de `derive-client` | Tester si besoin |
| NousResearch/hermes-agent (optional-skills/web-development/har-derived-api-client) | 268 087 ; 2026-12-03 | MIT | Skill de client d'API derive de fichiers HAR | Lire seulement |
| alufers/mitmproxy2swagger | 9 749 ; dernier commit 2026-06-24 | aucune detectee | Conversion de captures en OpenAPI | Ignorer (pas de licence) |
| vercel-labs/skills | 42 208 | MIT | Installeur de skills | Ignorer (skills.py couvre le besoin) |

### 2.5 Elements suspects, injections et scripts a risque

Aucune instruction externe n'a ete suivie. Seul le point 1 est un texte explicitement destine a un agent qui lit le README (schema classique d'injection indirecte). Les autres sont des risques de conception, pas des compromissions prouvees.

1. claude-mem, README ligne 143 : paragraphe "Installing for someone as an AI agent?" qui demande a l'agent de lancer `npx claude-mem install --setup browser` sur l'ordinateur de l'utilisateur et de le laisser tourner. Ligne 155 : analytics anonymes actives par defaut (`npx claude-mem telemetry disable`). Ligne 223 : `curl -fsSL https://install.cmem.ai/openclaw.sh | bash`. Ligne 253 : offres payantes (CMEM Pro, TeamBrain). Verdict : ignorer.
2. superpowers : `hooks/session-start` ligne 49 injecte `<EXTREMELY_IMPORTANT> You have superpowers ...` avec le contenu complet du skill `using-superpowers` a chaque session (cout en tokens, injection par conception). README ligne 398 "Visual companion telemetry" : par defaut, le logo distant du compagnon visuel optionnel sert de compteur d'usage (texte lu sur 200 caracteres ; portee exacte non verifiee).
3. Installeurs curl-pipe-sh releves dans les README : caveman (`install.sh` epingle au tag v5.1.0 ; `irm ... | iex` sous Windows), claude-mem (ci-dessus), headroom (rustup pour la compilation), codegraph (`main`), codebase-memory-mcp (`main`, `scripts/setup.sh`), rtk (branche `master`), graphify (installeur de `uv`). Aucun n'a ete execute.
4. Telemetrie active par defaut : caveman CLI (README ligne 364 : commandes, tokens, identifiant d'installation, OS, IP ; jamais les prompts d'apres le README ; SECURITY.md non lu), headroom (balise anonyme, desactivable par `HEADROOM_BEACON=off` ou `HEADROOM_TELEMETRY=off`), claude-mem. context-mode annonce "zero telemetry" (declaration de l'editeur, section "Security and privacy" non lue en detail). Telemetrie de RTK : non verifie.
5. Graphify : issue #5182 (scan SkillSpector : `rm -f` de fichiers de cache, autonomie "never ask", execution distante non epinglee `uv tool run --from graphifyy`) ; issue #5234 (substitution de commande dans des arguments shell entre guillemets doubles de `references/query.md` : des backticks ou `$(...)` dans une reponse s'executent avant `save-result`) ; 2 advisories publiees ; le SKILL.md local contient aussi des `rm -f .graphify/...` (lignes 378, 814, 815, 986) et "Do not ask the user for a path" (ligne 79).
6. Cloudflare : `skills/*/references/skill-feedback.md` decrit un flux `gh issue create --repo cloudflare/skills` (issue publique, avec etape d'approbation et consigne de retirer les donnees sensibles) ; `turnstile-spin/scripts/*.sh` lisent `CLOUDFLARE_API_TOKEN` (puis le retirent de l'environnement) et appellent `api.cloudflare.com` par curl ; `persist-skill.sh` fait un clone partiel de `https://github.com/cloudflare/skills.git` (branche non epinglee, `core.hooksPath=/dev/null`) dans un dossier temporaire ; le plugin declare un MCP distant `https://mcp.cloudflare.com/mcp`.
7. Matt Pocock : `skills/engineering/wizard/template.sh` (9 498 octets) NON lu ; le skill `wizard` genere des scripts qui ecrivent `.env` et des secrets GitHub (`gh secret`), ce qui contredit la regle sops de l'auteur ; `setup-matt-pocock-skills` ecrit une configuration dans le depot.
8. Marketplace officielle : le README avertit que "Anthropic does not control what MCP servers, files, or other software are included in plugins". Etre liste n'est donc pas une garantie.
9. Chaine d'approvisionnement : le papier arXiv 2602.06547 (USENIX Security 2026) rapporte 157 skills malveillants sur 98 380 analyses (resume lu, texte non relu).
10. Graphify local : proprietaire PyPI affiche `captainturbo`, commits GitHub de `safishamsi` : aucun lien etabli dans ma lecture (non verifie, probablement sans importance).

---

## 3. OKF (Open Knowledge Format)

### 3.1 Spec normative et provenance

| Lieu | Etat | Reference |
|---|---|---|
| https://github.com/open-knowledge-format/open-knowledge-format | **Spec normative vivante, v0.3** (`SPEC.md`, 943 lignes, 53 835 octets). Pas de tag : epingler par SHA. | HEAD `527e81aff55992be21507e97004286789126f88c` (2026-11-18T17:00:25Z) ; blob de SPEC.md `0dc3f7aa0fc710e588ba918eb115935d41eb2943` ; 479 etoiles ; Apache-2.0 |
| https://github.com/GoogleCloudPlatform/open-knowledge-format | Ancien depot, v0.2, deprecie le 2026-11-18 | 1 644 etoiles |
| https://github.com/GoogleCloudPlatform/knowledge-catalog (dossier `okf/`) | Copie figee en v0.2 ; c'est la cible de la "reserve" du skill `okf-bundle` de l'auteur | 9 782 etoiles |

### 3.2 Description de l'auteur et spec v0.3

| Affirmation | Verdict | Precision (paragraphes de SPEC.md) |
|---|---|---|
| `okf_version` dans le `index.md` racine | Exact, avec une nuance de forme | Paragraphes 8.1 et 12 : cle facultative du frontmatter du `index.md` racine, que les producteurs "SHOULD" mettre ; valeur = **chaine entre guillemets** (`okf_version: "0.3"`). |
| `type` seul champ obligatoire | Exact | Paragraphe 4.1 : `type` est la seule cle toujours requise. Paragraphe 3.2 : un `.md` n'est un concept que s'il a un frontmatter avec un `type` non vide ; sinon il est ignore (README.md, AGENTS.md, SKILL.md tolerables). `index.md` et `log.md` sont reserves et jamais des concepts (3.1). Si `generated` est present, `generated.by` est requis ; chaque evenement de `verified` exige `by` et `at`. |
| Liens `/chemin` depuis la racine | Partiel | Paragraphe 6 : une cible avec `/` initial part de la racine du bundle ; une cible sans `/` part du dossier du fichier. Les deux formes sont valides et la spec ne recommande plus `/` (la v0.2 le recommandait). Rupture v0.3 pour les champs de chemin (`resource`, `superseded_by`, ...) : resolution depuis le dossier du fichier, avec repli sur la racine pour les bundles declarant 0.2 ou moins, ou sans version (6.2, 12.1). Le skill `okf-bundle` de l'auteur decrit deja la regle correctement. |
| Version v0.3 | Exact a la date de lecture | Paragraphe 12 : avant 1.0, une version mineure peut contenir des ruptures ; apres publication, tout changement normatif exige une nouvelle version. Deux ruptures v0.2 vers v0.3 : resolution des chemins, et niveau de confiance fonde uniquement sur les verifications recentes (13.1). |

Elements de la spec absents de la description : familles de frontmatter facultatives `sources`, `generated`, `verified`, `status`, `superseded_by`, `stale_after` (5) ; niveaux de confiance (5.3) ; convention d'acteurs `<schema>:<id>` (7) ; cles d'extension (les versions futures ne definiront pas de cles commencant par `x-`, 4.1) ; concept `Attested Computation` (10) ; regles de conformite (11).

### 3.3 Ecarts du bundle, du template et du skill de l'auteur (releves, non corriges)

| N | Ecart constate | Regle de la spec | Gravite |
|---|---|---|---|
| 1 | `log.md` porte un frontmatter (type, title, description, timestamp) | 9 : "`log.md` has no frontmatter" ; 11.1 point 2 : un fichier reserve doit etre conforme a 8 et 9 | Non conforme au sens strict de 11.1 (formulation descriptive, sans MUST ; les consommateurs ignorent ce frontmatter, 3.1) |
| 2 | `playbooks/index.md` porte un frontmatter (`type: index`) | 8 : un index de sous-dossier n'a pas de frontmatter | Non conforme au sens strict de 11.1 (meme remarque) |
| 3 | Format du journal : lignes `- 2026-12-04 [insight] ...`, plus ancien en premier | 9 : titres `## AAAA-MM-JJ`, date la plus recente en premier, entrees en liste, mot gras initial par convention (seul le format ISO des dates est un MUST) | Ecart au paragraphe 9, probablement non conforme au sens de 11.1 |
| 4 | `okf_version: 0.3` sans guillemets | 8.1 : chaine entre guillemets ; sans guillemets YAML lit un nombre (`0.10` deviendrait `0.1`) | Ecart de forme |
| 5 | `licence: usage prive` | 8.1 : cle `license`, expression SPDX ou chemin d'un fichier de licence ; `licence` est une cle inconnue donc ignoree (acceptee comme extension) | Ecart de nom |
| 6 | Entrees d'index sans " - description" | 8 : les entrees "SHOULD" reprendre la `description` du concept | Recommandation |
| 7 | Champ `timestamp` dans les concepts | Annexe B.1 : `generated: { by, at }` remplace `timestamp` depuis la v0.2 ; un consommateur peut encore lire `timestamp` si `generated` est absent | Champ herite de la v0.1 |
| 8 | Le skill `okf-bundle` renvoie vers `knowledge-catalog/okf` pour confronter la spec | La source normative est `open-knowledge-format/open-knowledge-format` (SHA ci-dessus) | Reference obsolete |

Le template `skills/templates/okf-bundle` reproduit les ecarts 1, 4 et 5 : le corriger en premier evite de les propager. Champs facultatifs utiles non utilises : `description` (alimente les index), `tags`, `status` et `superseded_by`, `stale_after` (pertinent pour les faits dates d'`AGENTS.md`), `verified`. Outil de validation officiel : non verifie.

---

## 4. Skills Matt Pocock et Cloudflare

### 4.1 Matt Pocock

- Depot exact : https://github.com/mattpocock/skills (MIT, 338 608 etoiles, dernier commit 2026-12-03, SHA `58af1d77d729302e277e034758973e42561a63f8`). Auteur dominant : mattpocock (524 commits). Liste dans la marketplace Anthropic sous `mattpocock-skills` (source : ce meme depot).
- Plugin `mattpocock-skills` 1.3.2 : 27 skills (20 dans `skills/engineering`, 7 dans `skills/productivity`). Hors plugin : `skills/misc` (git-guardrails-claude-code, migrate-to-shoehorn, scaffold-exercises, setup-pre-commit), `skills/in-progress`, `skills/deprecated`.
- Lecture faite : arborescence, README, frontmatter de tous les skills du plugin, sections cles de quelques corps, scan par motifs de tout le depot (aucune occurrence de motif d'exfiltration). Pas de lecture complete de chaque skill, `wizard/template.sh` non lu.

| Skill | SKILL.md (octets) | Contenu (d'apres la description) | Verdict pour l'auteur |
|---|---|---|---|
| writing-for-agents | 10 886 | Rediger des documents pour agents : skills, AGENTS.md, CLAUDE.md | Importer apres lecture complete (aide directe pour alleger AGENTS.md) |
| grilling, grill-me | 2 077 ; 157 | Interview insistante pour durcir un plan ; `grill-me` est un pointeur de 157 octets | Importer apres lecture (fermeture : grill-me depend de grilling) |
| handoff | 940 | Compacter la conversation en document de passation | Importer apres lecture (recoupe un document de passation) |
| diagnosing-bugs | 8 664 | Boucle de diagnostic pour bugs durs et regressions de performance | Importer apres lecture |
| tdd | 3 629 | Test d'abord, red-green-refactor | Importer apres lecture |
| codebase-design | 6 446 | Vocabulaire de modules profonds (interfaces, coutures) | Tester (architecture) |
| improve-codebase-architecture | 6 028 | Scan d'opportunites, rapport HTML, puis interview | Tester |
| domain-modeling | 3 346 | Modele de domaine, GLOSSARY.md, ADR | Comparer avec le skill `adr` existant ; probablement ignorer |
| git-guardrails-claude-code (misc) | 2 313 | Hooks Claude Code bloquant push, reset --hard, clean, branch -D | Lire ; tester en bac a sable (cohabitation avec le hook RTK a verifier) |
| research | 832 | Recherche sur sources primaires, resultat en Markdown | Optionnel |
| code-review | 6 706 | Revue sur deux axes (standards, spec) avec sous-agents paralleles | Ignorer : meme nom que le skill integre `code-review`, sous-agents paralleles couteux en tokens |
| to-spec, to-tickets, triage, wayfinder, implement, implement-spec, setup-matt-pocock-skills | 3 043 ; 5 775 ; 6 558 ; 12 408 ; 652 ; 2 879 ; 7 581 | Chaine specs, tickets et triage sur un gestionnaire de tickets ; `setup-...` ecrit la configuration dans le depot ; `implement` suppose `tdd` et `code-review` | Ignorer (hors besoin actuel : non verifie) |
| wizard | 4 123 + `template.sh` 9 498 (non lu) | Genere un assistant bash interactif ; ecrit `.env` et secrets GitHub | Ignorer : contredit la regle sops, script non lu |
| ask-matt | 12 594 | Routeur sur les skills du depot | Ignorer |
| pr, prototype, retro, teach, to-questionnaire, wait-what, setup-pre-commit | divers | Usages ponctuels | Ignorer |

Import propre (a faire par l'auteur ou l'agent principal, rien n'a ete fait) :

1. Ne pas utiliser `/plugin install` : mises a jour automatiques, tous les skills, dependance a la marketplace.
2. Telecharger l'archive du SHA fige dans un dossier vide hors depot (`gh api repos/mattpocock/skills/tarball/58af1d77d729302e277e034758973e42561a63f8`, extraction sans rien lancer).
3. Lire en entier chaque skill retenu et ses fichiers lies ; chercher les injections de commandes `!` et les champs `allowed-tools`, `hooks`, `context: fork` du frontmatter.
4. Importer la fermeture des dependances (grill-me vers grilling ; grill-with-docs vers grilling et domain-modeling ; implement vers tdd et code-review).
5. Adapter au format de la bibliotheque : `name` identique au dossier, `description` de 1 024 caracteres au plus, ajouter `tags` (lu par `skills.py`).
6. Ecrire `skills/<nom>/SOURCE.md` : URL, SHA complet, date de recuperation, licence MIT avec la ligne de copyright copiee du fichier LICENSE du depot (obligation de la licence MIT), liste des modifications, empreintes sha256, mention "ne pas mettre a jour automatiquement". Conserver une copie du LICENSE.
7. Installer par copie via `skills.py add` (empreintes dans `.skills-lock.json`).

### 4.2 Cloudflare

- Depot : https://github.com/cloudflare/skills (Apache-2.0, 3 593 etoiles, dernier commit 2026-12-02, SHA `47dfc2ce969bf62acf8bc231198ade4bb02712e0`). Plusieurs mainteneurs (irvinebroque 119, kale-stew 25, acoyfellow 17, elithrar 13). Plugin `cloudflare` 1.0.4 ; entree `cloudflare` dans la marketplace Anthropic.
- 24 skills : agents-sdk, artifacts, basin, cf-cli, cloudflare-app-bootstrap, cloudflare-email-service, cloudflare-one, cloudflare-one-migrations, cloudflare, durable-objects, flagship, frameworks-on-cloudflare, gateway-workers, k2, nextjs-on-cloudflare, sandbox-migrate-to-next, sandbox-next, sandbox-stable, turnstile-spin, web-perf, workers-best-practices, workers-development, workers-profiling, wrangler.
- Un fichier `references/skill-feedback.md` existe dans les 15 skills verifies (agents-sdk a nextjs-on-cloudflare, ordre alphabetique) ; les autres : non verifie.

| Skill | SKILL.md (octets) | Contenu | Verdict pour l'auteur |
|---|---|---|---|
| cloudflare-one | 26 496 | Zero Trust et SASE : Access (pages et API protegees, clients non navigateur), Tunnel et reseau prive, Gateway, garde-fous, "API Safety" | Importer apres lecture complete (l'auteur gere Access et Tunnel avec OpenTofu) |
| cloudflare (hub) | 32 965 + references | Choix de produits ; references `tunnel` (6 fichiers, environ 8,9 Ko), `waf` (5, environ 9,9 Ko), `secrets-store` (5, environ 12,2 Ko) | Importer les references `tunnel` et `waf` apres lecture ; hub allege si besoin (modifications a noter) |
| cf-cli | 7 600 | CLI officiel `cf` (beta) | Optionnel |
| cloudflare-one-migrations | 12 682 | Migrations VPN, SWG, SASE vers Cloudflare One | Ignorer |
| turnstile-spin | n/d | Verification anti-bot Turnstile ; scripts a jeton d'API | Ignorer |
| Workers, Durable Objects, Sandbox, Basin, K2, Flagship, frameworks, wrangler, web-perf, etc. | divers | Plateforme Workers | Ignorer (l'auteur deploie sur ses propres serveurs, hors Workers) |

Import propre :

1. Meme procedure que 4.1 (archive du SHA fige, lecture complete, aucun script lance).
2. Copier seulement `skills/cloudflare-one/` et les dossiers `references/tunnel`, `references/waf` de `cloudflare` ; supprimer `references/skill-feedback.md` et la section "Skill feedback" du SKILL.md (flux d'issues publiques) ; ne pas copier `.mcp.json`, manifestes de plugins ni scripts.
3. Conserver le fichier LICENSE Apache-2.0 a cote et noter dans `SOURCE.md` : URL, SHA, date, licence Apache-2.0, fichiers modifies ou retires (Apache-2.0, paragraphe 4 : indiquer les modifications).
4. Ne pas ajouter le MCP distant `https://mcp.cloudflare.com/mcp` : son outil `execute` agit sur l'API Cloudflare avec les droits de la connexion (portee exacte non verifiee) ; garder la gestion Cloudflare par OpenTofu et le jeton sops. Le mecanisme "Code Mode" (2 outils, environ 1 000 tokens contre environ 1 170 000 pour exposer toute l'API) est documente par Cloudflare, mais ne justifie pas de l'ajouter.

---

## 5. Techniques de reduction de tokens, classees par gain probable

| Rang | Technique | Mecanisme | Gain probable pour l'auteur | Preuve | Risque ou cout |
|---|---|---|---|---|---|
| 1 | Reduire le prefixe permanent : AGENTS.md et CLAUDE.md, descriptions de skills, instructions de serveurs MCP, noms d'outils | Tout ce qui est dans le prefixe est relu a chaque tour et occupe la fenetre | Environ 4 400 tokens par session pour AGENTS.md [Est], plus les connecteurs | [M] tailles ; [D] doc memoire (moins de 200 lignes, fichiers longs moins bien suivis ; `.claude/rules` avec `paths` pour charger par fichier concerne) | Nul |
| 2 | Hygiene de session | `/clear` entre taches, `/compact` avec focus, `/rewind`, plan mode avant gros changements, modele et effort adaptes (l'auteur : sonnet, effort medium) | Majeur, non chiffre | [D] docs couts | Habitude |
| 3 | Preserver le cache de prompts | Ne pas changer de modele, d'effort ou de serveurs MCP en cours de session ; ne pas editer AGENTS.md ou les skills pendant la session ; TTL 1 h pour pauses longues (`promptCacheTtl`, `CLAUDE_CODE_PROMPT_CACHE_TTL`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`) | Lecture a 0,1x au lieu du plein tarif apres le premier tour ; ecriture 1,25x (5 min) ou 2x (1 h) | [D] doc API prompt caching (premiers 100 000 caracteres lus) et page Claude Code | Cout d'ecriture si le prefixe change |
| 4 | Isoler les sorties verbeuses | RTK (hook PreToolUse, deja en place) ; sous-agents pour explorations et revues volumineuses (seul le resume revient) ; commandes bornees (`head`, `--max-count`) | 60 a 90 % sur les commandes de dev selon l'editeur | [E] RTK ; [D] sous-agents | Un seul outil sur PreToolUse |
| 5 | Skills a chargement progressif au lieu de memoire permanente | Description courte (environ 100 tokens), corps sous 500 lignes et 5 000 tokens, `references/` a la demande, scripts executes plutot que lus ; apres compaction, seuls les 5 000 premiers tokens de chaque skill invoque sont rattaches (25 000 au total) | Evite environ 21 000 tokens par invocation de graphify [Est] ; skills manuels avec `disable-model-invocation` (effet sur le chargement de la description : a reverifier) | [D] doc skills ; [M] tailles | Nul |
| 6 | Navigation de code economique | Plugins LSP officiels, puis graphes et index (CodeGraph, codebase-memory-mcp, Graphify), carte du depot a la Aider (budget 1 000 tokens par defaut) | Variable ; a mesurer | [D] doc couts (LSP) ; [E] editeurs ; Aider [D] | Surface d'attaque des outils tiers |
| 7 | Reduire la surface MCP | Recherche d'outils differee (deja active), CLI plutot que MCP quand une CLI existe (`gh`), desactiver les serveurs inutiles ; code execution avec MCP | Fort sur de grosses API (Cloudflare Code Mode : environ 1 000 contre environ 1 170 000) | [D] billet d'ingenierie Anthropic, doc Cloudflare | Execution de code a cadrer |
| 8 | Style de reponse laconique | caveman, ponytail | Faible : 3 % de plus que "be concise" (mediane), 35 % pour ultracave [E] | README caveman (mesures sur les regles 3.1.0, non rejouees) | Qualite en francais non verifiee ; l'auteur a deja ponytail |
| 9 | Formats compacts et divulgation progressive | AGENTS.md en pointeurs, index OKF avec descriptions, tableaux plutot que prose, `llms.txt` seulement pour des docs externes | Qualitatif | [Est] | Nul |
| 10 | Compression de prompts par modele, couches de memoire externes | LLMLingua, mem0, graphiti, cognee, claude-mem | Incertain, perte d'information possible | [E] | Dependances, telemetrie, licences |

Protocole de mesure avant/apres : premier tour d'une session neuve (tokens d'entree) via `/usage`, `rtk gain` pour les commandes, 5 questions types posees avant et apres chaque changement, une variable a la fois.

---

## 6. Non verifie, limites et heure de fin

Non verifie :
- Provenance du SKILL.md graphify local (version 0.17.1, libelle "Ontology Studio") : absent des branches `v8`, `main`, `v7` et de la recherche de code GitHub du depot amont ; tag `v1.0.0` non examine.
- Presence dans la marketplace officielle de graphify, caveman, rtk, headroom, context-mode, trailofbits : non trouves par nom dans `marketplace.json` (descriptions non fouillees).
- Tree-sitter ou ctags dans la carte du depot d'Aider ; `llms-full.txt` et section "Optional" de llms.txt ; budget total alloue aux descriptions de skills (la troncature par skill a 1 536 caracteres pour `description` + `when_to_use` est lue dans la doc).
- Effet de `disable-model-invocation` sur le chargement de la description. (L'injection d'AGENTS.md dans les sous-agents est, elle, observee.)
- Support LSP de Claude Code pour HCL et YAML : aucun plugin dans la liste lue, rien de plus.
- Telemetrie de RTK ; section "Security and privacy" de context-mode ; flux de donnees de claude-context au-dela de la configuration ; Gateway de context-mode, CMEM Pro, MCP heberge de Graphify : non evalues.
- Qualite de caveman en francais ; billet JetBrains et chiffres Elastic non relus.
- Preprints 2601.10338, 2602.20156, 2606.07131, 2604.02837, 2605.28588 : non utilises.
- Contenu des plugins `cache-tax`, `flightdeck`, `prismantis`, `meta-stop-lock` et du script `waiting.sh`.
- Nombre de mainteneurs ayant les droits de fusion : seuls les 4 premiers contributeurs ont ete releves.
- Aucune mesure sur les sessions de l'auteur ; aucun outil execute ; scan de motifs etroit (un depot "propre" au scan n'est pas prouve sain).
- Etoiles de vercel-labs/skills (section 2.4) : lues plus tot, non rafraichies.

Heure de fin : 01:29 (Paris), soit environ 35 minutes de recherche et de redaction apres le debut a 00:54 ; arret des recherches avant l'heure limite de 01:50.

---

## Annexe : sources consultees

Depots (https://github.com/<depot>) : mattpocock/skills ; cloudflare/skills ; open-knowledge-format/open-knowledge-format ; GoogleCloudPlatform/open-knowledge-format ; GoogleCloudPlatform/knowledge-catalog ; Graphify-Labs/graphify (BENCHMARKS.md, advisories, issues #5182, #5234) ; DeusData/codebase-memory-mcp ; colbymchenry/codegraph ; oraios/serena ; zilliztech/claude-context ; mksglu/context-mode ; JuliusBrussee/caveman ; headroomlabs-ai/headroom ; thedotmack/claude-mem ; rtk-ai/rtk ; upstash/context7 ; opentofu/opentofu-mcp-server ; trailofbits/skills ; obra/superpowers ; anthropics/skills ; anthropics/claude-plugins-official ; agentskills/agentskills ; agentsmd/agents.md ; AnswerDotAI/llms-txt ; kalil0321/reverse-api-engineer ; vercel-labs/agent-browser ; NousResearch/hermes-agent ; alufers/mitmproxy2swagger.

Documentation et articles :
- https://agentskills.io/specification
- https://llmstxt.org/
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/prompt-caching.md
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/memory
- https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- https://www.anthropic.com/engineering/code-execution-with-mcp
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://aider.chat/docs/repomap.html
- https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/
- https://arxiv.org/abs/2602.06547
- https://pypi.org/pypi/graphifyy/json

Fichiers locaux lus : `~/Developer/skills/README.md`, `skills.py` (80 premieres lignes), `skills/okf-bundle/SKILL.md`, `templates/okf-bundle/index.md` et `log.md`, `~/Developer/<projet-infra>/.claude/knowledge/` (index, log, playbooks), `~/.claude/skills/graphify/SKILL.md`, noms de cles de `~/.claude/settings.json` et de `~/.claude.json`.
