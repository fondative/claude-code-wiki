---
layout: page
title: "CLAUDE.md"
description: "Le fichier d'instructions chargé à chaque session : quoi y mettre et ne pas y mettre, notre CLAUDE.md réel, les pièges et les erreurs fréquentes, des exemples prêts à l'emploi."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Contexte</span><span aria-hidden="true">›</span><span>CLAUDE.md</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/which-mechanism')" aria-label="Page précédente : L&#x27;essentiel : quelle brique ?">‹</a><b>4 / 12</b><a class="pg-a" :href="withBase('/concepts/rules')" aria-label="Page suivante : Rules">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Contexte · 15 minutes · la brique toujours chargée</span>
<h1 id="top"><code>CLAUDE.md</code><a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Le fichier d'instructions que Claude Code charge <b>en entier à chaque session</b>. Cette page dit quoi y mettre (et ne pas y mettre), montre le fichier réel de notre projet de modernisation et les pièges qu'il illustre.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Chaque ligne est payée à chaque requête</b> : visez moins de 200 lignes, le détail va dans les skills et les rules à <code>paths</code>.</li>
<li><b>Du contexte, pas une barrière</b> : ce qui doit arriver à coup sûr passe par un <code>deny</code> ou un hook.</li>
<li><b>Une ligne ne reste que si la supprimer ferait faire une erreur à Claude.</b></li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Fichier d'instructions persistantes chargé intégralement à chaque session.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p><code>./CLAUDE.md</code> ou <code>./.claude/CLAUDE.md</code> (projet), <code>./CLAUDE.local.md</code> (perso, non versionné), <code>~/.claude/CLAUDE.md</code> (personnel).</p></div>
<div class="idc-i"><span class="idc-k">Chargement</span><p>Intégral (jusqu'à 4 Mio), concaténé avec les autres niveaux, survit à <code>/compact</code>.</p></div>
<div class="idc-i idc-w"><span class="idc-k">Rôle</span><p>Ce que Claude ne peut pas deviner : commandes, conventions propres au projet, chemins, pièges. <span class="hm-t">Chez nous</span> il sert aussi de « source unique de vérité » des chemins (convention maison).</p></div>
<div class="idc-i idc-w"><span class="idc-k">Relation</span><p>Socle toujours chargé ; les <a :href="withBase('/concepts/rules')">rules</a> et les <a :href="withBase('/concepts/skills')">skills</a> ajoutent le détail seulement quand il sert.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p><code>CLAUDE.md</code> est un fichier Markdown que Claude Code charge <b>en entier au démarrage de chaque session</b>. Il porte ce que Claude ne peut pas deviner en lisant le code : commandes, conventions propres au projet, chemins, pièges. Les <code>CLAUDE.md</code> des différents niveaux <b>se cumulent</b> au lieu de se remplacer.</p>
<div class="lvl">
<ol class="lvl-l">
<li><code class="p">~/.claude/CLAUDE.md</code><span>personnel, tous projets</span></li>
<li><code class="p">./CLAUDE.md</code><span>projet, versionné (git)</span></li>
<li><code class="p">./CLAUDE.local.md</code><span>personnel, non versionné</span></li>
<li class="lvl-od"><code class="p">./src/CLAUDE.md</code><span>chargé quand Claude touche <code>src/</code></span></li>
</ol>
<div class="lvl-to" aria-hidden="true">→</div>
<div class="lvl-r"><b>Contexte de la session</b><span>tout s'additionne ; la racine est relue après <code>/compact</code></span></div>
</div>
<p>Exemple minimal, tiré des <a href="https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md">best practices officielles</a> :</p><pre># Code style
- Use ES modules (import/export) syntax, not CommonJS (require)
- Destructure imports when possible (eg. import { foo } from 'bar')
<span></span>
# Workflow
- Be sure to typecheck when you're done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance</pre><p><b>Quatre faits changent la façon de concevoir un <code>CLAUDE.md</code> :</b></p>
<ol class="fct">
<li><b>C'est du contexte, pas une barrière.</b><span>Claude suit les consignes au mieux ; pour bloquer une action, utiliser une règle <a :href="withBase('/reference/glossary#regles-de-permission')"><code>deny</code></a> dans <a :href="withBase('/concepts/settings')">settings.json</a>, un <a :href="withBase('/concepts/hooks')">hook</a> <code>PreToolUse</code> ou le <a :href="withBase('/reference/glossary#sandbox')">sandbox</a>.</span></li>
<li><b>Chaque ligne est payée à chaque requête.</b><span>Le fichier est chargé en entier : viser moins de 200 lignes et sortir le détail dans des <a :href="withBase('/concepts/skills')">skills</a> ou des <a :href="withBase('/concepts/rules')">rules à <code>paths</code></a>. Les imports <code>@chemin</code> n'allègent rien, ils sont chargés au lancement.</span></li>
<li><b>Les fichiers se cumulent, aucun ne « gagne ».</b><span>Deux consignes contradictoires (entre fichiers ou niveaux) : Claude peut suivre l'une ou l'autre arbitrairement (<a href="https://code.claude.com/docs/en/memory#audit-your-instruction-files">memory</a>) ; <code class="w">/doctor prompt-audit</code> les repère (voir <a href="#maintenance">Maintenance</a>).</span></li>
<li><b>Après <code>/compact</code>, c'est le fichier qui est relu, pas la conversation.</b><span>Une consigne donnée dans le chat peut disparaître ; une consigne écrite dans le <code>CLAUDE.md</code> racine revient.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (emplacements, ordre de chargement, imports, <a :href="withBase('/reference/glossary#auto-memory')">auto memory</a>, exclusions, <a :href="withBase('/reference/glossary#compaction')">compaction</a>) : <a href="https://code.claude.com/docs/en/memory">documentation officielle, Memory</a>.</p>
</div>
<h2 id="bien-concevoir-son-claude-md">Bien concevoir son <code>CLAUDE.md</code><a class="header-anchor" href="#bien-concevoir-son-claude-md" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="bien-ecrire-ses-instructions">Bien écrire ses instructions<a class="header-anchor" href="#bien-ecrire-ses-instructions" aria-hidden="true">#</a></h3>
<div class="ask"><span class="ask-k">Pour chaque ligne</span><p>La supprimer ferait-elle faire une erreur à Claude ? Si non, la couper.</p></div>
<p class="src-note" style="border:0;padding:0">Source : <a href="https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md">best practices</a>.</p>
<div class="inex">
<div class="inex-c inex-in"><p class="inex-h"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>À inclure</p>
<ul><li>Commandes Bash que Claude ne peut pas deviner</li><li>Règles de style qui diffèrent des défauts</li><li>Instructions de test et runners préférés</li><li>Étiquette du dépôt (branches, PR)</li><li>Décisions d'architecture propres au projet</li><li>Particularités de l'environnement (variables requises)</li><li>Pièges non évidents</li></ul></div>
<div class="inex-c inex-out"><p class="inex-h"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>À exclure</p>
<ul><li>Ce que Claude déduit en lisant le code</li><li>Conventions standard du langage</li><li>Documentation d'API détaillée (mettre un lien)</li><li>Informations qui changent souvent</li><li>Longues explications, tutoriels</li><li>Description fichier par fichier du code</li><li>Évidences (« écrire du code propre »)</li></ul></div>
</div>
<div class="tps">
<div class="tp"><b>Concret et vérifiable</b><p>« Indentation de 2 espaces » plutôt que « Bien formater le code » ; « Lancer <code class="w">npm test</code> avant de commiter » plutôt que « Tester ses changements ».</p></div>
<div class="tp"><b>Quand ajouter une ligne</b><p>Quand Claude se trompe sur un point qu'il ne pouvait pas déduire du code. S'il pose une question dont la réponse est déjà dans <code>CLAUDE.md</code>, la formulation est ambiguë : la reformuler plutôt qu'ajouter.</p></div>
<div class="tp"><b>Emphase rare</b><p>Si Claude ignore une consigne précise, ajouter « IMPORTANT » à <b>cette seule ligne</b>. Tout souligner revient à ne rien souligner.</p></div>
<div class="tp"><b>Garantie ≠ consigne</b><p>Ce qui doit arriver à coup sûr (bloquer, formater, lancer un test) relève d'un <a :href="withBase('/concepts/hooks')">hook</a> ou d'une <a :href="withBase('/concepts/settings')">permission</a>, pas d'une phrase.</p></div>
</div>
<h3 id="matrice-d-usage-quoi-mettre-ou">Matrice d'usage : quoi mettre où ?<a class="header-anchor" href="#matrice-d-usage-quoi-mettre-ou" aria-hidden="true">#</a></h3>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Information</span><span>Où la mettre</span><span>Pourquoi</span></div>
<div class="mtx-r"><span>Chemins du projet</span><span><i class="w-cm">CLAUDE.md</i></span><span>Source unique de vérité</span></div>
<div class="mtx-r"><span>Commandes disponibles</span><span><i class="w-cm">CLAUDE.md</i></span><span>Vue d'ensemble du workflow</span></div>
<div class="mtx-r"><span>Stack technique (1 ligne)</span><span><i class="w-cm">CLAUDE.md</i></span><span>Contexte global</span></div>
<div class="mtx-r"><span>Conventions détaillées</span><span><a class="w-ctx" :href="withBase('/concepts/skills')">Skill passive</a></span><span>Trop long pour <code>CLAUDE.md</code></span></div>
<div class="mtx-r"><span>Rappel contextuel court</span><span><a class="w-ctx" :href="withBase('/concepts/rules')">Rule</a></span><span>Injecté selon les fichiers</span></div>
<div class="mtx-r"><span>Préférences personnelles</span><span><i class="w-cm"><code class="p">~/.claude/CLAUDE.md</code></i></span><span>Pas dans le repo</span></div>
<div class="mtx-r"><span>Apprentissages de Claude</span><span><i class="w-mm">MEMORY.md (auto memory)</i></span><span>Écrit et élagué par Claude</span></div>
<div class="mtx-r"><span>Tâches en cours, TODO</span><span><i class="w-mm">Fichier de plan (<code>PLAN.md</code>…) ou conversation</i></span><span>Temporaire, piloté par vous</span></div>
<div class="mtx-r"><span>Sécurité (deny / allow)</span><span><a class="w-ctl" :href="withBase('/concepts/settings')">settings.json</a></span><span>Blocage réel (pas seulement du contexte)</span></div>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">Notre <code>CLAUDE.md</code><a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · le <code>CLAUDE.md</code> racine du projet de modernisation</p>
<div class="stt">
<div><b>1</b><span>seul fichier</span></div>
<div><b>82</b><span>lignes, 5,4 Ko</span></div>
<div><b>11</b><span>alias de chemins</span></div>
<div><b>2</b><span>sections</span></div>
<div><b>0</b><span>import <code>@</code></span></div>
</div>
<dl class="hm-dl">
<dt>Fichiers</dt><dd>Un seul : <code>./CLAUDE.md</code>. Ni <code>.claude/CLAUDE.md</code>, ni <code>CLAUDE.local.md</code>, ni <code>CLAUDE.md</code> de sous-dossier, aucun import <code>@</code>.</dd>
<dt>Taille</dt><dd><b>82 lignes</b>, 5,4 Ko : sous le seuil de 200 lignes recommandé.</dd>
<dt>Structure</dt><dd>2 sections : <i>Configuration du Projet</i> (stack, PATHS, commandes, conventions) et <i>Workflow de Modernisation</i> (skills lanceurs, commandes techniques, agents / skills / rules, ordre du workflow).</dd>
<dt>Table PATHS</dt><dd><b>11 alias</b> (<code>SOURCE_PROJECT</code> → <code class="p">./php-legacy</code>, <code>BACKEND_TARGET</code>, <code>OPENAPI_SPEC</code>, <code>REPORTS_DIR</code>, <code>WIKI_TARGET</code>…) ; les 11 agents renvoient à <code>CLAUDE.md</code> pour leurs chemins.</dd>
<dt>Conventions</dt><dd>Aucune règle de code détaillée : des <b>pointeurs</b> vers les skills <code>sym-*</code> et <code>front-*</code>.</dd>
<dt>Inventaires</dt><dd>Liste des 4 skills lanceurs et des 8 commandes techniques ; pour les agents, skills et rules, un simple renvoi à leur dossier <code>.claude/</code>.</dd>
</dl>
</div>
<div class="tips">
<p><b>Convention de ce projet : la table d'alias PATHS</b></p>
<p>Les agents et skills lisent <code>SOURCE_PROJECT</code>, <code>BACKEND_TARGET</code>… dans la table au lieu de coder les chemins en dur. C'est une <b>convention maison</b>, utile quand de nombreux agents partagent les mêmes chemins, pas une fonctionnalité de Claude Code.</p>
</div>
<p><b>Ce qu'il faut y lire</b> : la table PATHS n'est pas la seule copie des chemins. <code>php-legacy</code> figure aussi dans le <code>deny</code> de <code>settings.json</code> et dans le glob de la rule <code>legacy-readonly</code>. La note du <code>CLAUDE.md</code> énumère ces copies (<code>settings.json</code>, <code>paths:</code> des rules, <code>STACK_DIRS</code> de <code class="p">.claude/scripts/install-stack.sh</code>) et demande, après un renommage, un <code>grep</code> sur <code>.claude/</code> puis l'agent <code>health-check</code>. Les commandes techniques y sont écrites sous leur forme d'invocation réelle, <code>/dev:commit</code> (le sous-dossier devient un espace de noms séparé par <code>:</code>).</p>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b>Les <code>CLAUDE.md</code> de sous-dossiers ne se chargent qu'à la demande</b><p>Quand Claude lit ou modifie un fichier du dossier (y compris un <code>cat</code> via Bash). Au lancement, seuls ceux du répertoire courant et de ses parents sont chargés.</p></div>
<div class="pit-i"><b>Les imports <code>@chemin</code> sont chargés au lancement</b><p>Avec le fichier qui les contient (profondeur max : 4 sauts). Un import qui pointe hors du projet déclenche un dialogue d'approbation.</p></div>
<div class="pit-i"><b>L'auto memory n'est pas <code>CLAUDE.md</code></b><p>Ce sont des notes que Claude écrit lui-même (corrections, préférences) dans <code class="p">~/.claude/projects/&lt;projet&gt;/memory/</code>, avec un index <code>MEMORY.md</code>. La limite « 200 lignes ou 25 Ko » concerne cet index ; <code>CLAUDE.md</code>, lui, est chargé en entier jusqu'à 4 Mio (au-delà, il est ignoré). <code>/memory</code> permet de la consulter ou de la désactiver.</p></div>
<div class="pit-i"><b>Un <code>CLAUDE.md</code> <a :href="withBase('/reference/glossary#managed')">managed</a> ne peut pas être exclu</b><p>Déployé par l'organisation dans un emplacement système (ex. <code class="p">/etc/claude-code/CLAUDE.md</code> sous Linux), il s'ajoute à tous les autres. Les autres <code>CLAUDE.md</code> (ex. ceux d'autres équipes dans un monorepo) peuvent être ignorés avec le réglage <a :href="withBase('/reference/glossary#claudemdexcludes')"><code>claudeMdExcludes</code></a> : une liste de <a :href="withBase('/reference/glossary#glob')">globs</a> comparés aux chemins absolus.</p></div>
<div class="pit-i"><b>Les commentaires HTML de bloc sont retirés</b><p>Avant l'injection : ils ne coûtent rien et conviennent aux notes de mainteneur.</p></div>
<div class="pit-i"><b><code>CLAUDE.local.md</code> doit figurer dans <code>.gitignore</code></b><p>Et il n'existe que dans le worktree où il a été créé.</p></div>
<div class="pit-i"><b>Une consigne disparaît après <code>/compact</code> ?</b><p>Elle était dans la conversation, ou dans un <code>CLAUDE.md</code> de sous-dossier (ou une rule à <code>paths</code>) pas encore rechargé.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/memory">documentation officielle, Memory</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Fichier trop long ou monolithique<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (viser moins de 200 lignes par fichier).</p>
<p>Un <code>CLAUDE.md</code> de 200+ lignes noie les informations essentielles et réduit l'adhérence de Claude.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>## Architecture (100 lignes)
## Patterns (100 lignes)
## DTOs (100 lignes)</pre><p>Tout dans un seul fichier : impossible à scanner, Claude ne distingue plus l'essentiel.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>## Stack
Symfony 7.4, PostgreSQL, Docker
<span></span>
## Conventions
Voir skill `sym-api-conventions` pour le détail.</pre><p>Garder <code>CLAUDE.md</code> <b>court et factuel</b> (&lt; 200 lignes). Déléguer le détail aux skills (chargées à la demande) et aux rules à <code>paths</code>. Découper en imports <code>@chemin</code> organise le fichier mais <b>ne réduit pas</b> le contexte.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Chemins écrits en dur dans les agents<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : règle du projet (section PATHS) ; vécu sur ce projet : des chemins écrits en dur ont dû être retirés de l'agent <code>documentation-generator</code> (commit <code>847ccc2</code>).</p>
<p>Si un dossier est renommé, il faut modifier chaque agent un par un. <span class="hm-t">Chez nous</span> les agents lisent les alias de chemins de <code>CLAUDE.md</code>.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>Lire les fichiers dans ./php-classified-ads-legacy/</pre><p>Chemin en dur dans l'agent : fragile et source de bugs silencieux.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>Lire SOURCE_PROJECT (défini dans CLAUDE.md)</pre><p>L'agent lit le chemin depuis <code>CLAUDE.md</code>. Si le dossier est renommé, <b>un seul endroit à modifier</b>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Conventions dupliquées<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet : la commande Docker, écrite à la fois dans <code>CLAUDE.md</code> et dans la rule <code>symfony-api</code>, a divergé : le flag <code>-T</code> a longtemps manqué dans <code>CLAUDE.md</code> (commits <code>e0b87b5</code>, <code>dfb52db</code>).</p>
<p>Les mêmes conventions écrites à deux endroits divergent inévitablement.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>&lt;!-- CLAUDE.md --&gt;
- Toutes les commandes backend via Docker Compose : `docker compose exec -T app [commande] 2&gt;&amp;1 | cat`
<span></span>
&lt;!-- .claude/rules/symfony-api.md --&gt;
- Commandes via `docker compose exec -T app [cmd] 2&gt;&amp;1 | cat`</pre><p>La même consigne à deux endroits : quand l'une change (ajout de <code>-T</code>), l'autre reste en arrière. Laquelle fait foi ?</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Écrire la consigne <b>à un seul endroit</b>. Une commande valable pour tout le projet reste dans <code>CLAUDE.md</code> (toujours chargé) ; la rule <code>symfony-api</code> ne garde que ce qui est propre au backend (TDD, PSR-12) ou <b>renvoie</b> à <code>CLAUDE.md</code>. Même principe pour les conventions détaillées : <code>CLAUDE.md</code> pointe vers la skill (<code class="w">Voir skill sym-api-conventions</code>) sans les recopier.</p></div>
</div>
<p class="wrn-hm"><span class="hm-t">Chez nous</span>Le doublon est <b>résolu</b> : la commande Docker n'est écrite que dans <code>CLAUDE.md</code>, et la rule <code>symfony-api</code> y renvoie (« voir CLAUDE.md, section Commandes »).</p>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Instructions temporaires<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (exclure les informations qui changent souvent).</p>
<p><code>CLAUDE.md</code> est chargé à <b>chaque session</b>. Les tâches en cours n'ont pas leur place ici.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>## TODO
- Finir la migration Search_Engine
- Corriger le bug #42</pre><p>Ces notes polluent le fichier permanent et deviennent obsolètes.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Suivre les tâches en cours dans un <b>fichier de plan</b> du dépôt (ex. <code>PLAN.md</code>, lu à la demande) ou simplement dans la <b>conversation</b>. Ne pas les envoyer dans <b>MEMORY.md</b> : c'est la mémoire que <b>Claude</b> écrit et élague lui-même, chargée à chaque session ; des TODO y deviendraient obsolètes sans que vous le voyiez. <code>CLAUDE.md</code> reste réservé aux instructions <b>permanentes</b>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Confondre <code>CLAUDE.md</code> et permissions<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (<code>CLAUDE.md</code> n'est pas contraignant) ; le projet double ses consignes d'un <code>deny</code>.</p>
<p><code>CLAUDE.md</code> est du <b>contexte</b>, pas un mécanisme de blocage.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>## Règles
Ne JAMAIS modifier les fichiers dans php-legacy/</pre><p>Claude fera de son mieux, mais rien ne l'empêche <b>techniquement</b> de modifier ces fichiers.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Utiliser <code>deny</code> dans <a :href="withBase('/concepts/settings')">settings.json</a> pour un blocage réel (<code>Edit(...)</code> couvre tous les outils d'écriture) :</p><pre>{
  "permissions": {
    "deny": ["Edit(/php-legacy/**)"]
  }
}</pre><p><code>CLAUDE.md</code> fournit le <b>pourquoi</b>, <code>settings.json</code> applique le <b>blocage</b>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-006"><span class="wrn-id">WARN-006</span>Croire qu'un import <code>@</code> allège le contexte<a class="header-anchor" href="#warn-006" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce wiki : il présentait à tort les imports <code>@</code> comme un moyen de réduire le contexte.</p>
<p>Découper <code>CLAUDE.md</code> en fichiers importés le rend plus lisible, pas plus léger.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># CLAUDE.md « allégé » : 10 lignes visibles
## Conventions
- @docs/conventions-backend.md    &lt;!-- 400 lignes --&gt;
- @docs/conventions-frontend.md   &lt;!-- 300 lignes --&gt;</pre><p>Les 700 lignes importées sont expansées et chargées au lancement, à chaque session, comme si elles étaient écrites dans <code>CLAUDE.md</code>.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>## Conventions
- Backend : skill `sym-api-conventions`
- Frontend : skill `front-app-conventions`</pre><p>Le détail va dans des skills (contenu chargé quand la tâche le demande) ou des rules à <code>paths</code> (chargées quand Claude touche les fichiers concernés). <code>/context</code> (section <i>Memory files</i>) montre ce qui est réellement chargé.</p></div>
</div>
</div>
</div>
<h2 id="maintenance">Maintenance<a class="header-anchor" href="#maintenance" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Traiter <code>CLAUDE.md</code> comme du code : le relire quand quelque chose tourne mal, l'élaguer régulièrement et vérifier qu'une modification change réellement le comportement (<a href="https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md">best practices</a>).</p>
<div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Besoin</span><span>Outil ou pratique</span></div>
<div class="mtx-r"><span>Couper ce que Claude peut déduire du code</span><span><code>/doctor</code> propose des coupes pour un <code>CLAUDE.md</code> versionné</span></div>
<div class="mtx-r"><span>Trouver les consignes obsolètes ou <b>contradictoires</b> entre <code>CLAUDE.md</code>, <code>CLAUDE.md</code> imbriqués, rules, skills, agents</span><span><code class="w">/doctor prompt-audit</code> (rapport et propositions, rien n'est modifié sans accord)</span></div>
<div class="mtx-r"><span>Vérifier ce qui est chargé</span><span><code>/context</code> (section <i>Memory files</i>), avertissement de taille au démarrage et dans <code>/status</code></span></div>
<div class="mtx-r"><span>Préserver l'essentiel lors d'une compaction</span><span>Ajouter une consigne du type « Lors d'une compaction, toujours conserver la liste des fichiers modifiés et les commandes de test »</span></div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm">
<div class="exm-h"><span class="exm-n">1</span><div><b>Projet de modernisation</b><small><span class="hm-t">Chez nous</span>extrait du <code>CLAUDE.md</code> réel de ce projet (sections intermédiaires omises)</small></div></div>
<p>La table d'alias et la liste des skills sont des <b>conventions de ce projet</b> (voir plus haut).</p>
<details class="exm-d"><summary>Voir l'extrait du <code>CLAUDE.md</code></summary><pre># Projet de Modernisation Legacy
<span></span>
## Configuration du Projet
<span></span>
&gt; **Stack** : PHP 8.5 + Symfony 7.4 + PostgreSQL + Docker (backend) | React 19 + TypeScript + Vite + Tailwind CSS 4 (frontend)
<span></span>
&gt; **SOURCE UNIQUE DE VERITE** : subagents et skills lisent leurs chemins dans cette table, par alias, jamais en dur.
&gt; Seuls `.claude/settings.json` (regles `Edit(...)`, dont `Edit(/output/**)` et `Edit(/legacy-wiki/**)` pour `WIKI_TARGET`) et le `paths:` des `.claude/rules/*.md` contiennent des chemins reels (globs obligatoires), ainsi que `STACK_DIRS` de `.claude/scripts/install-stack.sh` (chemins reels, a mettre a jour lors d'un renommage).
&gt; Apres un renommage : mettre a jour la table, puis `grep -rn "&lt;ancien-chemin&gt;" .claude/` (script `.claude/scripts/install-stack.sh` compris) et corriger chaque resultat ; enfin lancer l'agent `health-check` (section « Chemins en dur ») pour verifier l'alignement.
<span></span>
### Chemins (PATHS)
<span></span>
| Alias | Chemin | Description |
|-------|--------|-------------|
| `SOURCE_PROJECT` | `./php-legacy` | Projet legacy (LECTURE SEULE) |
| `SOURCE_TECHNICAL_DIR` | `./output/technique/` | Documentation technique generee |
| `FEATURE_SPECS_DIR` | `./output/features/` | Specifications fonctionnelles |
| `BACKEND_TARGET` | `./api-rest-symfony-target/` | Projet backend cible |
| `FRONTEND_TARGET` | `./app-react-target/` | Projet frontend cible |
| `OPENAPI_SPEC` | `./api-rest-symfony-target/docs/openapi.yaml` | Specification OpenAPI |
| `BACKEND_ANALYSIS_DIR` | `./output/analysis/backend/` | Analyses backend |
| `FRONTEND_ANALYSIS_DIR` | `./output/analysis/frontend/` | Analyses frontend |
| `REPORTS_DIR` | `./output/reports/` | Rapports de conformite |
| `DESIGN_DIR` | `./output/design/` | Fichiers design Figma |
| `WIKI_TARGET` | `./legacy-wiki/` | Wiki VitePress genere (mod-analyze-legacy, mod-generate-docs) |
<span></span>
### Commandes
<span></span>
- Toutes les commandes backend via Docker Compose : `cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;commande&gt; 2&gt;&amp;1` (sans `| cat`, pour garder le code de sortie)
- Ne jamais executer de commandes PHP ou Composer directement sur l'hote
...
<span></span>
## Workflow de Modernisation
<span></span>
### Skills lanceurs (slash commands)
<span></span>
- `/mod-analyze-legacy` : Pipeline d'analyse en 6 etapes (technique → inventaire → audit → specs detaillees (optionnel) → visualisations → synchro wiki si `WIKI_TARGET` existe)
- `/mod-generate-visualization` : Visualisations interactives (arbre + graphe de dependances)
- `/mod-migrate-feature &lt;nom&gt;` : Migration E2E d'une feature (specs → arbitrage des ecarts → synchro wiki spec → planif → synchro wiki planif → implementation (synchro wiki a chaque lot) → conformite (synchro wiki) → boucle qualite → synchro wiki)
- `/mod-generate-docs` : Generation documentation VitePress
<span></span>
...
<span></span>
### Ordre du workflow
<span></span>
```
1. /mod-analyze-legacy
   └── Analyse technique → Inventaire → Audit → Specs detaillees (optionnel)
       → Visualisations (/mod-generate-visualization, etape 5) → Synchro wiki (si WIKI_TARGET existe)
   (/mod-generate-visualization peut aussi etre relance seul apres un enrichissement de l'inventaire)
<span></span>
2. /mod-migrate-feature &lt;nom&gt;  (pour chaque feature)
   └── Specs → Arbitrage ecarts → Synchro wiki spec → Planif Backend → Planif Frontend → Synchro wiki planif → Implem Backend → Implem Frontend → Conformite
       → Boucle qualite → Synchro wiki (si WIKI_TARGET existe)
<span></span>
3. /mod-generate-docs
   └── Documentation VitePress complete
```</pre></details>
</div>
<div class="exm">
<div class="exm-h"><span class="exm-n">2</span><div><b>Projet avec imports <code>@chemin</code></b><small>organiser sans alléger</small></div></div><pre># API Platform
<span></span>
## Stack
Node.js 22, TypeScript, PostgreSQL, Docker
<span></span>
## Conventions
- Standards de code : @docs/coding-standards.md
- Design d'API : @docs/api-design.md
<span></span>
## Commandes
- `npm test` : Tests
- `npm run build` : Build</pre><p>Les deux fichiers importés sont chargés <b>à chaque session</b>. S'ils ne concernent qu'une partie du code (ex. <code>src/api/</code>), une rule à <code>paths</code> est plus économe.</p>
</div>
<div class="exm">
<div class="exm-h"><span class="exm-n">3</span><div><b><code>CLAUDE.md</code> personnel</b><small>ce qu'un réglage garantit sort du fichier</small></div></div>
<p>Ce qui peut être <b>garanti par un réglage</b> sort du <code>CLAUDE.md</code> : langue, attribution des commits, confirmation avant <code class="w">git push</code>. Dans <code class="p">~/.claude/settings.json</code> (<a href="https://code.claude.com/docs/en/settings"><code>language</code>, <code>attribution</code></a>, <a href="https://code.claude.com/docs/en/permissions">règles <code>ask</code></a>) :</p><pre>{
  "language": "french",
  "attribution": { "commit": "", "pr": "" },
  "permissions": {
    "ask": ["Bash(git push *)"]
  }
}</pre><p>Il ne reste dans <code class="p">~/.claude/CLAUDE.md</code> que les préférences qu'aucun réglage n'exprime :</p><pre># Préférences personnelles
- Conventional Commits (`type(scope): description`), commits atomiques
- Pas de commentaires qui répètent le code</pre></div>
<div class="exm">
<div class="exm-h"><span class="exm-n">4</span><div><b>Squelette de démarrage</b><small>pour un nouveau projet</small></div></div>
<p>Remplacer les crochets, puis supprimer toute ligne que Claude devinerait seul (voir <a href="#warn-001">WARN-001</a>).</p><pre># [Nom du projet]
<span></span>
## Stack
[Runtime + version], [framework], [base de données], [framework de test]
<span></span>
## Commandes
- `[commande de test]` : Tests
- `[commande de lint]` : Lint
- `[commande de build]` : Build
<span></span>
## Conventions
- [Seulement ce qui diffère des standards du langage]
<span></span>
## Workflow
1. Explorer en mode plan avant de modifier
2. Tests d'abord, puis implémentation
3. Commiter avec `/&lt;namespace&gt;:&lt;commande&gt;` (Conventional Commits)</pre></div>
<h3 id="exemples-de-reference">Exemples de référence<a class="header-anchor" href="#exemples-de-reference" aria-hidden="true">#</a></h3>
<div class="rfs">
<a class="rf" href="https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md"><b>Best practices Anthropic</b><span>Fichier court, tableau à inclure / exclure, test « supprimer cette ligne ? »</span></a>
<a class="rf" href="https://github.com/trailofbits/claude-code-config"><b>Trail of Bits, claude-code-config</b><span><b>Deux couches</b> : un <code class="p">~/.claude/CLAUDE.md</code> d'environ 100 lignes toujours chargé, et des <code class="p">~/.claude/rules/</code> par langage chargées via <code>paths</code>.</span></a>
<a class="rf" href="https://www.humanlayer.dev/blog/writing-a-good-claude-md"><b>HumanLayer, Writing a good CLAUDE.md</b><span>Structure <b>WHAT</b> (stack, structure) / <b>WHY</b> (but du projet) / <b>HOW</b> (comment travailler) ; « ne jamais confier à un LLM le travail d'un linter ».</span></a>
</div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Commandes que Claude ne peut pas deviner documentées</li>
<li><span class="hm-t">Chez nous</span>Chemins centralisés dans une table d'alias, note « SOURCE UNIQUE DE VERITE » visible</li>
<li>Stack technique en 1 ligne</li>
<li>Agents et skills lisent les chemins via les alias de <code>CLAUDE.md</code>, aucun chemin écrit en dur (<a href="#warn-002">WARN-002</a>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li><code>CLAUDE.md</code> court (&lt; 200 lignes), détail dans skills ou rules à <code>paths</code> (les imports <code>@chemin</code> ne réduisent pas le contexte)</li>
<li>Chaque ligne passe le test « la supprimer ferait-elle faire une erreur ? »</li>
<li>Pas de conventions détaillées (dans les skills)</li>
<li>Pas d'instructions temporaires (fichier de plan ou conversation, pas MEMORY.md)</li>
<li>Ce qu'un réglage garantit (<code>language</code>, <code>attribution</code>, permissions, règles de sécurité en <code>deny</code>) est dans <code>settings.json</code>, pas dans <code>CLAUDE.md</code></li>
<li>Chaque chemin de la table PATHS recherché dans <code>settings.json</code>, <code class="p">.claude/rules/</code> et les skills avant un renommage</li>
<li>Commandes écrites sous leur forme d'invocation réelle (<code>/dev:commit</code>, pas <code>/dev/commit</code>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Découverte</p><ul>
<li><code>CLAUDE.md</code> à la racine (<code class="p">./</code> ou <code class="p">./.claude/</code>)</li>
<li><code>claudeMdExcludes</code> (globs sur chemins absolus) pour les <code>CLAUDE.md</code> à ignorer ; <code>CLAUDE.md</code> managed pour les standards d'organisation (non excluable)</li>
<li>Consignes propres à un sous-dossier dans son <code>CLAUDE.md</code> ou une rule à <code>paths</code> (chargés à la demande, pas au lancement)</li>
<li>Imports <code>@chemin</code> avec profondeur max 4 sauts</li>
<li><code>CLAUDE.local.md</code> présent dans <code>.gitignore</code></li></ul></div>
<div class="chk-g"><p class="chk-h">Vérification</p><ul>
<li><code>/init</code> pour générer un <code>CLAUDE.md</code> initial</li>
<li><code>/context</code> (section <i>Memory files</i>) pour vérifier le chargement</li>
<li><code>/memory</code> pour vérifier la mémoire auto</li>
<li>Consignes durables dans le <code>CLAUDE.md</code> racine (relu après <code>/compact</code>, contrairement aux <code>CLAUDE.md</code> de sous-dossiers et aux rules à <code>paths</code>) : tester</li>
<li><code class="w">/doctor prompt-audit</code> passé régulièrement (consignes obsolètes ou contradictoires)</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/rules')"><b>Rules</b><span>Le détail lié à une zone du code, chargé seulement quand il sert.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/skills')"><b>Skills</b><span>Où placer les conventions détaillées.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/settings')"><b>Settings</b><span>Ce qui doit être garanti plutôt que demandé.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/memory">Memory</a> · <a href="https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md">Best practices, Write an effective CLAUDE.md</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/which-mechanism')"><span>← Précédent</span><b>L&#x27;essentiel : quelle brique ?</b></a>
<a class="nx" :href="withBase('/concepts/rules')"><span>Suivant →</span><b>Rules</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#bien-concevoir-son-claude-md">Bien concevoir son CLAUDE.md</a>
<a href="#la-configuration-reelle-du-projet">Notre CLAUDE.md</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter</a>
<a href="#maintenance">Maintenance</a>
<a href="#exemples-prets-a-l-emploi">Exemples prêts à l'emploi</a>
<a href="#avant-de-mettre-en-service">Avant de mettre en service</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
