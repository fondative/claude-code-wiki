---
layout: page
title: "Philosophie & Vision"
description: "Claude Code en 10 minutes : la boucle agentique, les trois familles de briques, le contexte, les modes de permission et où vivent les configurations."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Démarrer</span><span aria-hidden="true">›</span><span>Philosophie &amp; Vision</span></p><span class="pg"><span class="pg-a off" aria-hidden="true">‹</span><b>1 / 12</b><a class="pg-a" :href="withBase('/introduction/architecture')" aria-label="Page suivante : Architecture .claude/">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Introduction · 10 minutes · aucun prérequis</span>
<h1 id="top">Philosophie &amp; Vision<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead"><b>Claude Code est un assistant de développement qui travaille directement dans votre projet</b> : il lit vos fichiers, les modifie, lance des commandes (tests, build, git…) et enchaîne ces actions jusqu'à atteindre l'objectif que vous lui donnez. Il s'utilise dans le terminal, dans VS Code ou JetBrains, dans l'application desktop ou sur le web.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Le modèle décide du « comment »</b>, vous décidez de « ce qui est permis ».</li>
<li><b>Trois familles de briques</b> : le contexte informe, le contrôle contraint, l'extension ajoute.</li>
<li><b>Une consigne n'est pas une protection</b> : pour interdire, il faut un <code>deny</code> ou un hook.</li>
</ol>
</div>
</header>
<h2 id="pourquoi">Pourquoi configurer Claude Code ?<a class="header-anchor" href="#pourquoi" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Sans configuration, Claude Code fonctionne, mais il repart de zéro à chaque session. Trois bénéfices concrets, illustrés par le dossier <code>.claude/</code> de notre projet de modernisation :</p>
<div class="why">
<div class="wy"><span class="wy-n">1</span><b>Ne plus répéter</b><p class="wy-s"><em>Sans</em>À chaque session, vous rappelez la stack et la façon de lancer les commandes.</p><p class="wy-a"><em>Avec</em><code>CLAUDE.md</code> décrit la stack (PHP 8.5, Symfony 7.4, React 19…) et impose : « toutes les commandes backend via Docker Compose ».</p></div>
<div class="wy"><span class="wy-n">2</span><b>Appliquer les règles de l'équipe</b><p class="wy-s"><em>Sans</em>Les conventions s'oublient d'une session à l'autre.</p><p class="wy-a"><em>Avec</em>La rule <code>symfony-api.md</code> se charge dès qu'on touche au backend : TDD obligatoire, clés primaires en UUID, conventions complètes dans les skills.</p></div>
<div class="wy"><span class="wy-n">3</span><b>Rendre l'interdit impossible</b><p class="wy-s"><em>Sans</em>Une consigne peut être ignorée.</p><p class="wy-a"><em>Avec</em><code>settings.json</code> refuse <code>Edit(/php-legacy/**)</code> et <code>Read(.env*)</code> ; le hook <code>block-rm.sh</code> refuse les suppressions récursives.</p></div>
</div>
</div>
<h2 id="boucle">Comment il travaille : la boucle agentique<a class="header-anchor" href="#boucle" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="cyc-w">
<div class="cyc" aria-label="La boucle agentique">
<svg class="cyc-ring" viewBox="0 0 320 320" aria-hidden="true">
<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"></path></marker></defs>
<path d="M188 46 A120 120 0 0 1 274 132" fill="none" stroke="currentColor" stroke-width="2.5" marker-end="url(#ah)"></path>
<path d="M274 188 A120 120 0 0 1 188 274" fill="none" stroke="currentColor" stroke-width="2.5" marker-end="url(#ah)"></path>
<path d="M132 274 A120 120 0 0 1 46 188" fill="none" stroke="currentColor" stroke-width="2.5" marker-end="url(#ah)"></path>
<path d="M46 132 A120 120 0 0 1 132 46" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="5 5" marker-end="url(#ah)"></path>
</svg>
<div class="cyc-c"><b>Jusqu'à l'objectif</b><span>puis il répond</span></div>
<div class="cn cn-t"><span class="n">1</span><b>Lire</b><span>la demande et le contexte</span></div>
<div class="cn cn-r"><span class="n">2</span><b>Choisir</b><span>l'action utile</span></div>
<div class="cn cn-b cn-k"><span class="n">3</span><b>Exécuter</b><span>si elle est autorisée</span><i>Permissions</i></div>
<div class="cn cn-l"><span class="n">4</span><b>Analyser</b><span>le résultat, puis recommencer</span></div>
</div>
<div class="cyc-txt">
<p>Claude Code ne suit pas un script écrit à l'avance. À chaque demande, il répète la même boucle : lire, choisir l'action utile (lire un fichier, chercher, modifier, lancer une commande…), l'exécuter si elle est autorisée, analyser le résultat, puis recommencer, ou répondre quand l'objectif est atteint.</p>
<p class="quote">« Less scaffolding, more model »<span>Moins d'échafaudage, plus de modèle : plutôt que de coder à l'avance chaque étape d'un processus, on laisse le modèle décider de l'enchaînement des actions.</span></p>
<div class="msg warn"><span class="mi"><svg class="ic sm" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"></rect><path d="M8 11V7a4 4 0 0 1 8 0v4"></path></svg></span><div><b class="mt">Vous décidez de « ce qui est permis »</b>Chaque action passe par vos <b>permissions</b> (autorisé, refusé ou soumis à confirmation), puis par le <b>mode de permission</b> actif : selon le mode, Claude Code vous demande votre accord, ou fait vérifier l'action par un classifieur de sécurité qui bloque les actions risquées (mode <code>auto</code>). Ce qui est refusé dans vos permissions reste refusé dans tous les cas. <a :href="withBase('/concepts/which-mechanism')">Quel mode de permission, à quelle étape</a> · <a :href="withBase('/concepts/settings')">Settings</a></div></div>
</div>
</div>
<h3 id="exemple-le-test-de-creation-de-categorie-echoue">Exemple : « le test de création de catégorie échoue »<a class="header-anchor" href="#exemple-le-test-de-creation-de-categorie-echoue" aria-hidden="true">#</a></h3>
<div class="scn">
<div class="sc2"><span class="n">1</span><b>Lire</b><span>La demande, et <code>CLAUDE.md</code> : les commandes backend passent par Docker.</span></div>
<div class="sc2"><span class="n">2</span><b>Choisir</b><span>Lancer le test, via Docker : <code>bin/phpunit</code></span></div>
<div class="sc2 sc2-k"><span class="n">3</span><b>Exécuter</b><span>Autorisé par <code>settings.json</code> (<code>allow</code>) : aucune question posée.</span></div>
<div class="sc2"><span class="n">4</span><b>Analyser, recommencer</b><span>Il lit l'erreur, corrige le code (<code>Edit</code>), relance le test. Vert : il répond.</span></div>
</div>
<p class="src-note">S'il voulait ensuite commiter, <code class="w">git commit</code> est en <code>ask</code> dans <code>settings.json</code> : il vous demanderait d'abord.</p>
<h3 id="les-outils-integres">Les outils intégrés<a class="header-anchor" href="#les-outils-integres" aria-hidden="true">#</a></h3>
<p>Pour agir, Claude utilise des <b>outils</b> fournis d'office, sans configuration. Les principaux :</p>
<div class="tbelt">
<div><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg></span><b>Lire et chercher</b><span><code>Read</code><code>Grep</code><code>Glob</code></span></div>
<div><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20h9"></path><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"></path></svg></span><b>Modifier</b><span><code>Edit</code><code>Write</code></span></div>
<div><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m4 17 6-6-6-6"></path><path d="M12 19h8"></path></svg></span><b>Exécuter</b><span><code>Bash</code></span></div>
<div><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M2 12h20"></path><path d="M12 2a15 15 0 0 1 0 20"></path><path d="M12 2a15 15 0 0 0 0 20"></path></svg></span><b>Consulter le web</b><span><code>WebFetch</code><code>WebSearch</code></span></div>
<div><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg></span><b>Déléguer et s'organiser</b><span><code>Agent</code><code>Skill</code><em>liste de tâches</em></span></div>
</div>
<p class="src-note">La liste complète évolue avec les versions : voir la <a href="https://code.claude.com/docs/en/tools-reference" target="_blank" rel="noopener">référence officielle des outils ↗</a>.</p>
</div>
<h2 id="contexte">Ce que Claude a en tête : le contexte<a class="header-anchor" href="#contexte" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Tout ce que Claude lit occupe son <b>contexte</b>, sa mémoire de travail pour la session. Plus il est chargé, moins il est attentif à chaque consigne : c'est pourquoi les briques ne se chargent pas toutes en même temps.</p>
<div class="ctxs">
<div class="cx cx-1"><span class="cx-h">Toujours chargé</span><div><span class="cx-i">Instructions et outils de Claude Code</span><span class="cx-i">Les fichiers <code>CLAUDE.md</code></span><span class="cx-i">Les rules sans <code>paths</code> <small>chez nous : <code>git.md</code></small></span></div></div>
<div class="cx cx-2"><span class="cx-h">Chargé à la demande</span><div><span class="cx-i">Les rules ciblées, quand Claude touche un fichier qui correspond <small>chez nous : 6 rules</small></span><span class="cx-i">Les skills : d'abord leur nom et leur description, le contenu complet quand elles servent <small>chez nous : 12 skills</small></span></div></div>
<div class="cx cx-3"><span class="cx-h">Dans un contexte à part</span><div><span class="cx-i">Les sous-agents : chacun travaille dans son propre contexte et ne renvoie que son résultat <small>chez nous : 11 agents</small></span></div></div>
</div>
<p class="src-note">Gardez <code>CLAUDE.md</code> court et ciblez les rules : ce qui est chargé en permanence coûte à chaque échange.</p>
</div>
<h2 id="familles">Les briques, en trois familles<a class="header-anchor" href="#familles" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Sans configuration, Claude Code fonctionne déjà. Les briques servent à l'<b>adapter à votre projet</b>. Elles se rangent en trois familles : c'est la distinction la plus importante à retenir.</p>
<div class="fcols">
<div class="fcol" style="--fc:#003CBE">
<div class="fcol-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg></span><div><span class="fam-t">Contexte</span><b>Informe Claude</b><small>Il en tient compte, mais rien ne l'y oblige.</small></div></div>
<a class="bk" :href="withBase('/concepts/claude-md')"><b>CLAUDE.md</b><span>Instructions permanentes du projet : stack, commandes, conventions.</span><em>Chargé au début de chaque session</em><code>CLAUDE.md</code></a>
<a class="bk" :href="withBase('/concepts/rules')"><b>Rules</b><span>Consignes ciblées sur certains fichiers.</span><em>Quand Claude touche un fichier qui correspond au motif <code>paths</code>, ou toujours sans <code>paths</code></em><code>.claude/rules/*.md</code></a>
<a class="bk" :href="withBase('/concepts/skills')"><b>Skills</b><span>Savoir-faire et procédures réutilisables.</span><em>Quand Claude juge la skill utile, ou quand vous tapez <code>/nom-de-la-skill</code></em><code>.claude/skills/&lt;nom&gt;/SKILL.md</code></a>
<a class="bk bk-old" :href="withBase('/concepts/commands')"><b>Commands <i>ancien format</i></b><span>Ancien format des skills déclenchées par <code>/nom</code> : toujours lu, mais on écrit désormais des skills.</span><em>Quand vous tapez <code>/nom</code></em><code>.claude/commands/*.md</code></a>
</div>
<div class="fcol" style="--fc:#C81E5B">
<div class="fcol-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg></span><div><span class="fam-t">Contrôle</span><b>Contraint Claude</b><small>Appliqué par Claude Code, quoi que décide le modèle.</small></div></div>
<a class="bk" :href="withBase('/concepts/settings')"><b>Settings</b><span>Permissions (autoriser, demander, refuser), modèle, réglages.</span><em>En permanence</em><code>.claude/settings.json</code></a>
<a class="bk" :href="withBase('/concepts/hooks')"><b>Hooks</b><span>Scripts exécutés automatiquement à des moments précis (avant un outil, après une modification…) ; peuvent bloquer une action.</span><em>À chaque événement configuré</em><code class="w">section hooks des settings</code></a>
</div>
<div class="fcol" style="--fc:#00287F">
<div class="fcol-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22v-5"></path><path d="M9 8V2"></path><path d="M15 8V2"></path><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8z"></path></svg></span><div><span class="fam-t">Extension</span><b>Ajoute des capacités</b><small>De nouveaux spécialistes, de nouveaux services.</small></div></div>
<a class="bk" :href="withBase('/concepts/agents')"><b>Agents</b><span>Sous-agents spécialisés, chacun avec son propre contexte, ses outils et son modèle.</span><em>Quand Claude, ou une skill, leur délègue une tâche</em><code>.claude/agents/*.md</code></a>
<a class="bk" :href="withBase('/concepts/mcp')"><b>MCP</b><span>Connexion à des services externes : GitHub, base de données, outils internes…</span><em>Quand Claude appelle un outil du serveur</em><code>.mcp.json</code></a>
<a class="bk" :href="withBase('/concepts/plugins')"><b>Plugins</b><span>Paquet installable qui regroupe skills, agents, hooks et serveurs MCP, pour les partager entre projets.</span><em>Une fois installé et activé</em><code>/plugin</code></a>
</div>
</div>
<p class="src-note">Pour choisir entre deux briques : <a :href="withBase('/concepts/which-mechanism')">L'essentiel : quelle brique pour quel besoin ?</a> Pour voir où se rangent ces fichiers : <a :href="withBase('/introduction/architecture')">Architecture .claude/</a>.</p>
</div>
<h2 id="consigne">Une consigne n'est pas une protection<a class="header-anchor" href="#consigne" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="vsx">
<div class="vsx-c vsx-soft">
<span class="vsx-t">Une consigne · contexte · notre rule</span><pre><span class="c"># .claude/rules/legacy-readonly.md</span>
paths: ["php-legacy/**"]
# Code legacy — lecture seule</pre><p><b>Claude la suit presque toujours</b>, mais ce n'est pas garanti.</p>
</div>
<span class="vsx-vs">≠</span>
<div class="vsx-c vsx-hard">
<span class="vsx-t">Un blocage · contrôle · notre settings.json</span><pre><span class="c"># .claude/settings.json</span>
"deny": ["Edit(/php-legacy/**)"]</pre><p><b>L'action est refusée</b>, quoi que décide le modèle. Un hook peut aussi bloquer.</p>
</div>
</div>
<p class="src-note">Pour <b>interdire</b> réellement, il faut une règle <code>deny</code> dans les settings ou un hook. <a :href="withBase('/concepts/which-mechanism')">Consigne ou blocage ?</a></p>
</div>
<h2 id="modes">Les modes de permission en un coup d'œil<a class="header-anchor" href="#modes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Le <b>mode de permission</b> règle ce que Claude peut faire sans vous demander. La question à se poser : <i>à cette étape, Claude doit-il écrire, et où ?</i></p>
<div class="modes">
<div class="md"><code>plan</code><b>Seulement lire et proposer</b><span>Il ne doit rien écrire.</span></div>
<div class="md md-k"><code>default</code><b>Tout demander</b><span>Il n'écrit que dans des dossiers prévus, avec une règle <code>allow</code> sur ces dossiers.</span></div>
<div class="md"><code>acceptEdits</code><b>Accepter les modifications de fichiers</b><span>Il modifie beaucoup de code que vous relirez ensuite.</span></div>
<div class="md"><code>auto</code><b>Un classifieur juge</b><span>Les actions risquées sont bloquées par un classifieur de sécurité.</span></div>
<div class="md"><code>dontAsk</code><b>Refuser ce qui n'est pas autorisé</b><span>Personne n'est là pour répondre (CI, tâche planifiée), avec une liste <code>allow</code> précise.</span></div>
<div class="md md-x"><code>bypassPermissions</code><b>Saute toutes les demandes</b><span>À éviter : plus aucune confirmation.</span></div>
</div>
<p class="src-note">Les règles <code>deny</code> restent valables quel que soit le mode. Le détail : <a :href="withBase('/concepts/which-mechanism')">Quel mode de permission, à quelle étape</a> · <a href="https://code.claude.com/docs/en/permission-modes" target="_blank" rel="noopener">documentation officielle ↗</a>.</p>
</div>
<h2 id="niveaux">Où vivent les configurations<a class="header-anchor" href="#niveaux" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Chaque brique peut exister à plusieurs <b>niveaux</b>, du plus large au plus personnel :</p>
<div class="ladder">
<div class="ld"><span class="ld-n">Organisation</span><span class="ld-w">Déployé par l'administrateur (<i>managed</i>)</span><span class="ld-s">Tous les utilisateurs de l'organisation</span><span class="bdg">imposé</span></div>
<div class="ld"><span class="ld-n">Personnel</span><span class="ld-w"><code>~/.claude/</code></span><span class="ld-s">Vous, dans tous vos projets</span><span class="bdg bdg-o">non versionné</span></div>
<div class="ld"><span class="ld-n">Projet</span><span class="ld-w"><code>.claude/</code> du dépôt</span><span class="ld-s">Toute l'équipe, dans ce projet</span><span class="bdg bdg-v">versionné</span></div>
<div class="ld"><span class="ld-n">Local</span><span class="ld-w"><code>.claude/settings.local.json</code>, <code>CLAUDE.local.md</code></span><span class="ld-s">Vous, dans ce projet</span><span class="bdg bdg-o">non versionné</span></div>
<div class="ld"><span class="ld-n">Plugin</span><span class="ld-w">Plugin installé</span><span class="ld-s">Là où le plugin est activé</span><span class="bdg bdg-o">installé</span></div>
</div>
<h3 id="qui-l-emporte-il-n-existe-pas-un-ordre-de-priorite-unique">Qui l'emporte ? Il n'existe pas un ordre de priorité unique<a class="header-anchor" href="#qui-l-emporte-il-n-existe-pas-un-ordre-de-priorite-unique" aria-hidden="true">#</a></h3>
<div class="wins">
<div class="win win-w"><b>Settings</b><div class="chain"><span>organisation</span><i>›</i><span>ligne de commande <code>--settings</code></span><i>›</i><span>local</span><i>›</i><span>projet</span><i>›</i><span>personnel</span></div><small>Pour une même clé. Les règles de permission de tous les niveaux se cumulent, et un <code>deny</code> l'emporte toujours sur un <code>allow</code>.</small></div>
<div class="win"><b>CLAUDE.md et Rules</b><small>Rien n'est remplacé : <b>tous les fichiers sont chargés et s'additionnent</b>.</small></div>
<div class="win"><b>Skills de même nom</b><div class="chain"><span>organisation</span><i>›</i><span>personnel</span><i>›</i><span>projet</span></div></div>
<div class="win"><b>Plugins</b><small>Pas de conflit : leurs skills sont préfixées par le nom du plugin (<code>/mon-plugin:review</code>).</small></div>
</div>
<p class="src-note">Le détail est donné sur la page de chaque brique.</p>
</div>
<h2 id="exemple">Notre exemple : le dossier <code>.claude/</code> du projet<a class="header-anchor" href="#exemple" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Le projet de modernisation utilise les trois familles ensemble. Voici son dossier, brique par brique :</p>
<div class="ex2"><pre>projet/
├── CLAUDE.md                 <span class="t t-c">contexte</span>  stack, commandes, table des chemins
└── .claude/
    ├── rules/                <span class="t t-c">contexte</span>  7 rules : 1 globale (git) + 6 ciblées
    ├── skills/               <span class="t t-c">contexte</span>  12 skills : conventions et workflows
    ├── commands/             <span class="t t-o">ancien</span>    8 commands : dev/ (6) et review/ (2)
    ├── settings.json         <span class="t t-k">contrôle</span>  43 allow · 8 ask · 4 deny
    ├── hooks/block-rm.sh     <span class="t t-k">contrôle</span>  refuse les suppressions récursives
    └── agents/               <span class="t t-e">extension</span> 11 sous-agents : analyse, planification, implémentation, conformité</pre><div class="ex2-r">
<b>Une même règle, trois protections</b>
<p>« Le code legacy est intouchable » :</p>
<ol>
<li><span class="t t-c">contexte</span> la rule <code>legacy-readonly.md</code> le rappelle dès que Claude touche <code>php-legacy/</code> ;</li>
<li><span class="t t-k">contrôle</span> <code class="w">deny Edit(/php-legacy/**)</code> refuse toute modification ;</li>
<li><span class="t t-k">contrôle</span> le hook <code>block-rm.sh</code> refuse les suppressions récursives, partout.</li>
</ol>
</div>
</div>
</div>
<h2 id="principes">Les principes de ce wiki<a class="header-anchor" href="#principes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Ces principes guident la façon dont le projet de modernisation est configuré. Ce sont <b>des choix de ce projet</b>, pas des obligations de Claude Code :</p>
<div class="prs">
<div class="pr2"><span class="n">1</span><b>Une seule source de vérité</b><span>Chaque information (un chemin, une convention) est écrite à un seul endroit. Exemple : les chemins du projet sont définis uniquement dans le <code>CLAUDE.md</code> racine ; les agents et skills les y lisent.</span></div>
<div class="pr2"><span class="n">2</span><b>Les conventions vivent dans les skills</b><span>Les règles de code backend et frontend sont dans des skills (<code>sym-api-conventions</code>, <code>front-app-conventions</code>…) que les agents chargent, plutôt que dans un dossier de documentation séparé.</span></div>
<div class="pr2"><span class="n">3</span><b>Le bon contexte au bon moment</b><span>Les rules ne se chargent que lorsque Claude touche les fichiers concernés, pour ne pas encombrer son contexte.</span></div>
<div class="pr2"><span class="n">4</span><b>Un agent = une responsabilité</b><span>Chaque sous-agent fait une seule chose (analyser, planifier, implémenter, contrôler) dans son propre contexte.</span></div>
<div class="pr2"><span class="n">5</span><b>L'humain valide chaque étape</b><span>Claude produit, l'architecte relit et décide ; tout écart par rapport à la spécification est consigné dans un rapport de conformité.</span></div>
<div class="pr2"><span class="n">6</span><b>Interdire par la configuration, pas par la consigne</b><span>Tout ce qui doit être impossible (modifier le legacy, lire les secrets) est bloqué dans les settings.</span></div>
</div>
</div>
<h2 id="commencer">Par où commencer ?<a class="header-anchor" href="#commencer" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="profs">
<div class="prof"><div class="prof-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m4 17 6-6-6-6"></path><path d="M12 19h8"></path></svg></span><b>Nouveau sur Claude Code</b></div><a :href="withBase('/guide/getting-started')">Démarrage rapide</a><a :href="withBase('/concepts/which-mechanism')">L'essentiel : quelle brique pour quel besoin ?</a><a :href="withBase('/concepts/claude-md')">CLAUDE.md</a><a href="https://code.claude.com/docs/en/permission-modes" target="_blank" rel="noopener">Modes de permission ↗</a></div>
<div class="prof"><div class="prof-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m16 18 6-6-6-6"></path><path d="m8 6-6 6 6 6"></path></svg></span><b>Développeur qui configure un projet</b></div><a :href="withBase('/concepts/which-mechanism')">L'essentiel : quelle brique pour quel besoin ?</a><a :href="withBase('/introduction/architecture')">Architecture .claude/</a><a :href="withBase('/guide/best-practices')">Bonnes pratiques</a><a :href="withBase('/concepts/skills')">Skills</a><a :href="withBase('/concepts/agents')">Agents</a></div>
<div class="prof"><div class="prof-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><path d="m9 12 2 2 4-4"></path></svg></span><b>Responsable sécurité ou tech lead</b></div><a :href="withBase('/concepts/settings')">Settings</a><a :href="withBase('/concepts/hooks')">Hooks</a><a :href="withBase('/guide/warns')">Catalogue des pièges</a></div>
</div>
<p class="src-note">Un terme vous échappe ? Le <a :href="withBase('/reference/glossary')">Glossaire</a> les définit tous. Les commandes et raccourcis sont dans la <a :href="withBase('/reference/cheatsheet')">Cheatsheet</a>. Ressources : <a href="https://code.claude.com/docs/en/overview" target="_blank" rel="noopener">documentation officielle de Claude Code ↗</a> · <a href="https://agentskills.io" target="_blank" rel="noopener">standard ouvert Agent Skills ↗</a></p>
</div>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
<nav class="pn" aria-label="Pages Concepts">
<a class="nx" :href="withBase('/introduction/architecture')"><span>Suivant →</span><b>Architecture .claude/</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#pourquoi">Pourquoi configurer Claude Code ?</a>
<a href="#boucle">Comment il travaille : la boucle agentique</a>
<a href="#contexte">Ce que Claude a en tête : le contexte</a>
<a href="#familles">Les briques, en trois familles</a>
<a href="#consigne">Une consigne n'est pas une protection</a>
<a href="#modes">Les modes de permission en un coup d'œil</a>
<a href="#niveaux">Où vivent les configurations</a>
<a href="#exemple">Notre exemple : le dossier .claude/ du projet</a>
<a href="#principes">Les principes de ce wiki</a>
<a href="#commencer">Par où commencer ?</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
