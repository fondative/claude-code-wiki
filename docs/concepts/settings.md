---
layout: page
title: "Settings"
description: "Ce que Claude a le droit de faire : règles allow, ask et deny, ordre d'évaluation, sandbox, notre settings.json réel, pièges et erreurs fréquentes."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Contrôle</span><span aria-hidden="true">›</span><span>Settings</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/skills')" aria-label="Page précédente : Skills">‹</a><b>7 / 12</b><a class="pg-a" :href="withBase('/concepts/hooks')" aria-label="Page suivante : Hooks">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Contrôle · 15 minutes · ce que Claude a le droit de faire</span>
<h1 id="top">Settings<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">La configuration que <b>Claude Code applique lui-même</b>, et non le modèle : permissions, sandbox, modèle, hooks. Cette page dit quoi mettre en <code>allow</code>, <code>ask</code> ou <code>deny</code>, montre le <code>settings.json</code> réel de notre projet de modernisation et les règles qui semblent protéger sans rien protéger.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b><code>deny</code> l'emporte toujours</b> : il passe avant <code>ask</code> et <code>allow</code>, et reste appliqué même en <code>bypassPermissions</code>.</li>
<li><b>Pour les fichiers, seules <code>Read(…)</code> et <code>Edit(…)</code> comptent</b> : une règle <code>Write(…)</code> n'est jamais consultée.</li>
<li><b>Une règle <code>Bash(…)</code> compare du texte</b> : pour une vraie garantie, un hook ou le sandbox.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Configuration des permissions, <a :href="withBase('/reference/glossary#sandbox')">sandbox</a>, modèle, hooks et comportement de Claude Code.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p>5 niveaux : <a :href="withBase('/reference/glossary#managed')">managed</a> (imposé par l'organisation, non modifiable par l'utilisateur) &gt; CLI (<code>--settings</code>) &gt; local &gt; project &gt; user.</p></div>
<div class="idc-i"><span class="idc-k">Permissions</span><p><a :href="withBase('/reference/glossary#regles-de-permission')"><code>allow</code> (auto), <code>deny</code> (bloqué), <code>ask</code> (confirmation)</a> : deny prioritaire.</p></div>
<div class="idc-i"><span class="idc-k">Modes</span><p>6 <a :href="withBase('/reference/glossary#modes-de-permission')">modes de permission</a> (<code>default</code>/Manual, <code>acceptEdits</code>, <code>plan</code>, <code>auto</code>, <code>dontAsk</code>, <code>bypassPermissions</code>) : cycle avec <kbd>Shift+Tab</kbd>.</p></div>
<div class="idc-i"><span class="idc-k">Fichiers</span><p>Seules les règles <code>Read(…)</code> et <code>Edit(…)</code> sont consultées ; <code>Edit</code> couvre tous les outils d'écriture.</p></div>
<div class="idc-i"><span class="idc-k">Sandbox</span><p>Isolation filesystem + réseau (macOS, Linux, WSL2).</p></div>
<div class="idc-i"><span class="idc-k">Vérification</span><p><code>/status</code> pour les settings actifs, <code>/permissions</code> pour les règles et leur fichier source.</p></div>
<div class="idc-i"><span class="idc-k">Ce que cette page apporte</span><p>Quoi mettre en <code>allow</code> / <code>ask</code> / <code>deny</code>, le <code>settings.json</code> réel du projet et les règles qui semblent protéger sans rien protéger.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p><code>settings.json</code> est la <b>configuration</b> de Claude Code, appliquée par le programme lui-même et non par le modèle : permissions, sandbox, modèle, <a :href="withBase('/concepts/hooks')">hooks</a>, variables d'environnement. C'est là, et non dans <code>CLAUDE.md</code>, que se décide ce que Claude <b>peut</b> faire. Le fichier <code class="p">.claude/settings.json</code> se versionne et vaut pour toute l'équipe.</p>
<div class="chain"><span>hook <code>PreToolUse</code></span><i>›</i><span><code>deny</code></span><i>›</i><span><code>ask</code></span><i>›</i><span><code>allow</code></span><i>›</i><span>mode de permission</span></div>
<div class="cmp">
<div class="cmp-r cmp-hd"><span>Claude veut</span><span>Règles consultées, dans l'ordre</span><span>Résultat</span></div>
<div class="cmp-r"><span><code class="p">Edit("php-legacy/file.php")</code></span><span>1. deny ? <code class="w">deny: Edit(/php-legacy/**)</code></span><span><span class="ko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>Bloqué</span>ask et allow ne sont pas consultés</span></div>
<div class="cmp-r"><span><code class="p">Bash("git push origin main")</code></span><span>1. deny ? aucune règle<br>2. ask ? <code class="w">ask: Bash(git push *)</code></span><span><span class="ok" style="color:#B45309"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>Confirmation demandée</span></span></div>
<div class="cmp-r"><span><code class="p">Bash("docker compose exec -T app php -v")</code></span><span>1. deny ? aucune règle<br>2. ask ? aucune règle<br>3. allow ? <code class="w">allow: Bash(docker compose exec -T app *)</code></span><span><span class="ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Autorisé</span>sans confirmation</span></div>
<div class="cmp-r"><span>Aucune règle ne correspond</span><span>deny, ask, allow : rien</span><span>Le mode de permission décide</span></div>
</div><pre>{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": ["Bash(npm run test *)", "Bash(npm run lint *)"],
    "ask": ["Bash(git push *)", "Edit(config/**)"],
    "deny": ["Edit(/php-legacy/**)", "Read(.env*)", "Bash(rm -rf *)"]
  }
}</pre><p><b>Cinq faits changent la façon d'écrire ses settings :</b></p>
<ol class="fct">
<li><b><code>deny</code> l'emporte toujours.</b><span>Un hook <code>PreToolUse</code> passe d'abord, puis <code>deny</code> → <code>ask</code> → <code>allow</code> → le mode courant. Un <code>deny</code> reste appliqué même en <code>bypassPermissions</code>.</span></li>
<li><b>Pour les fichiers, seules <code>Read(…)</code> et <code>Edit(…)</code> comptent.</b><span>Une règle <code>Write(…)</code> est acceptée mais jamais consultée ; <code>Edit(…)</code> couvre tous les outils d'écriture.</span></li>
<li><b>Les lectures dans le projet sont déjà libres.</b><span>Un <code>"Read"</code> nu en <code>allow</code> n'ajoute rien dans le projet, mais autorise la lecture partout ailleurs (<code>~/.ssh</code>, <code>~/.aws</code>).</span></li>
<li><b>Une règle <code>Bash(…)</code> compare du texte, pas un programme.</b><span><code class="w">Bash(rm -rf *)</code> ne bloque pas <code class="w">/bin/rm -rf</code>. Pour une garantie : un hook ou le sandbox.</span></li>
<li><b>Les <code>allow</code> d'un settings projet n'agissent qu'après le <a :href="withBase('/reference/glossary#dialogue-de-confiance')">dialogue de confiance</a> du dossier.</b><span>Ce dialogue les liste (de même que <code>additionalDirectories</code>) ; les <code>deny</code> et <code>ask</code> s'appliquent toujours (<a href="https://code.claude.com/docs/en/permissions#project-allow-rules-and-workspace-trust">source</a>). Relire ce dialogue sur un dépôt cloné.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (niveaux et fusion, résolution, règles de fichiers et Bash, patterns, modes, sandbox, variables, managed) : <a href="https://code.claude.com/docs/en/permissions">documentation officielle, Permissions</a> · <a href="https://code.claude.com/docs/en/settings">Settings</a> · <a href="https://code.claude.com/docs/en/sandboxing">Sandboxing</a>.</p>
</div>
<h2 id="bien-configurer-ses-settings">Bien configurer ses settings<a class="header-anchor" href="#bien-configurer-ses-settings" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="quoi-mettre-dans-allow-vs-ask-vs-deny">Quoi mettre dans <code>allow</code> vs <code>ask</code> vs <code>deny</code><a class="header-anchor" href="#quoi-mettre-dans-allow-vs-ask-vs-deny" aria-hidden="true">#</a></h3>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Que risque-t-on si Claude lance cette action sans demander ?</p></div>
<ol class="ans">
<li><span class="if">Lecture dans le projet ou commande en lecture seule (<code>ls</code>, <code>cd</code>, <code class="w">git status</code>)</span><span class="then"><b>rien à faire</b> (déjà sans confirmation)</span></li>
<li><span class="if">Sinon : action <b>toujours</b> sans risque et fréquente</span><span class="then"><b><code>allow</code></b>, au plus près de la commande (<code class="w">npm run test *</code>)</span></li>
<li><span class="if">Sinon : action <b>jamais</b> autorisée</span><span class="then"><b><code>deny</code></b> (lire/écrire <code>.env</code>) + <b>hook/sandbox</b> (<code class="w">rm -rf</code>, push forcé)</span></li>
<li><span class="if">Sinon</span><span class="then"><b><code>ask</code></b> (<code class="w">git push</code>, déploiement, modification de config)</span></li>
</ol>
<div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Pattern · où</span><span>Pourquoi</span></div>
<div class="mtx-r"><span>Lectures, <code>ls</code>, <code>cd</code>, <code class="w">git status/diff/log</code> <i class="w-mm">aucune règle</i></span><span>Déjà sans confirmation (lecture seule intégrée)</span></div>
<div class="mtx-r"><span><code class="w">Bash(npm run test *)</code> <code class="stg-m stg-ro">allow</code></span><span>Précis ; <code class="w">Bash(npm *)</code> couvrirait <code class="w">npm publish</code></span></div>
<div class="mtx-r"><span><code class="w">Bash(docker compose exec -T app *)</code> <code class="stg-m stg-ro">allow</code></span><span><span class="hm-t">Chez nous</span>tout s'exécute dans le conteneur, avec des règles ciblées (<code class="w">Bash(docker compose exec -T app php bin/phpunit *)</code>…). Attention, ce motif large lance n'importe quelle commande interne</span></div>
<div class="mtx-r"><span><code class="w">Bash(git push *)</code> <code class="stg-m">ask</code></span><span>Vérification avant push</span></div>
<div class="mtx-r"><span><code>Edit(/php-legacy/**)</code> <code class="stg-m stg-hot">deny</code></span><span>Protéger le code source (toutes écritures)</span></div>
<div class="mtx-r"><span><code class="w">Bash(rm -rf *)</code> <code class="stg-m stg-hot">deny</code></span><span>Destructeur (contournable via <code class="w">sh -c</code> : coupler au sandbox)</span></div>
<div class="mtx-r"><span><code>Read(.env*)</code> + <code>Edit(.env*)</code> <code class="stg-m stg-hot">deny</code></span><span>Fichiers secrets (lecture et écriture), à toute profondeur ; <code>./.env*</code> ne couvrirait que le répertoire courant</span></div>
</div>
<div class="tps">
<div class="tp"><b>Protéger ses secrets dans les settings <i>user</i></b><p>Dans <code class="p">~/.claude/settings.json</code>, valable pour tous les projets (pratique reprise de <a href="https://github.com/trailofbits/claude-code-config">Trail of Bits</a>) :</p><pre>{
  "permissions": {
    "deny": ["Read(~/.ssh/**)", "Read(~/.aws/**)", "Read(~/.config/gh/**)"]
  }
}</pre><p>Ces <code>deny</code> ont les limites de tout <code>deny</code> <code>Read(…)</code> (voir <a href="#pieges-a-connaitre">Pièges à connaître</a>).</p></div>
<div class="tp"><b>Élaguer les « don't ask again »</b><p>Pour une commande Bash ou un domaine WebFetch, « Yes, and don't ask again » enregistre une règle dans <code class="p">.claude/settings.local.json</code> (à la racine du dépôt git) ; pour une modification de fichier, l'accord ne vaut que jusqu'à la fin de la session et n'est pas enregistré (<a href="https://code.claude.com/docs/en/permissions#permission-system">source</a>).</p><p>Relire régulièrement ces règles avec <code>/permissions</code> et retirer celles qui sont trop larges ou obsolètes.</p></div>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">Notre <code>settings.json</code><a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · le settings.json du projet de modernisation</p>
<div class="stt">
<div><b>43</b><span>règles <code>allow</code></span></div>
<div><b>8</b><span>règles <code>ask</code></span></div>
<div><b>4</b><span>règles <code>deny</code></span></div>
<div><b>1</b><span>hook <code>PreToolUse</code></span></div>
<div><b>0</b><span>serveur MCP</span></div>
</div>
<p>Fichier complet dans l'<a href="#exemple-1-projet-de-modernisation">exemple 1</a>.</p>
<div class="cmp">
<div class="cmp-r cmp-hd"><span>Bloc</span><span>Règles</span><span>Lecture</span></div>
<div class="cmp-r"><span><code class="stg-m stg-ro">allow</code> (43)</span><span>24 <code class="w">Bash(docker compose exec -T app php …)</code> ciblées (<code>bin/phpunit</code>, 21 sous-commandes <code>bin/console</code> en liste blanche, <code>vendor/bin/phpcs</code>, <code>vendor/bin/phpcbf</code>), <code class="w">docker compose ps *</code>, <code class="w">docker compose up -d *</code>, <code class="w">git add *</code>, <code class="w">mkdir *</code>, <code class="w">jq empty *</code>, 12 commandes <code>npm</code> ciblées (<code class="w">npm ci</code>, <code class="w">npm test</code>, <code class="w">npm run lint</code> / <code>typecheck</code> / <code>format</code> / <code>format:check</code> / <code>test</code> / <code>test:unit</code> / <code>test:integration</code> / <code>test:coverage</code> / <code>build</code> / <code>docs:build</code>), <code>Edit(/output/**)</code>, <code>Edit(/legacy-wiki/**)</code></span><span>Tests, lint et build dans le conteneur ou sur l'hôte, et dossiers de sortie, sans confirmation ; toute autre commande demande confirmation</span></div>
<div class="cmp-r"><span><code class="stg-m">ask</code> (8)</span><span><code class="w">Bash(git commit *)</code>, <code class="w">Bash(git push *)</code>, 6 commandes destructrices (<code>doctrine:database:drop</code>, <code>doctrine:schema:drop</code>, <code>doctrine:schema:update</code>, <code>doctrine:fixtures:load</code>, <code>doctrine:query:sql</code>, <code>dbal:run-sql</code>)</span><span>Chaque commit, chaque push et chaque opération destructrice sur la base passent par l'utilisateur</span></div>
<div class="cmp-r"><span><code class="stg-m stg-hot">deny</code> (4)</span><span><code>Edit(/php-legacy/**)</code>, <code>Edit(.env*)</code>, <code>Read(.env*)</code>, <code class="w">Bash(rm -rf *)</code></span><span>Legacy en lecture seule, secrets ni lus ni écrits</span></div>
<div class="cmp-r"><span>Autres</span><span><code>hooks</code> : un <code>PreToolUse</code> sur <code>Bash</code> (<code class="p">.claude/hooks/block-rm.sh</code>, testé par <code>block-rm.test.sh</code>) ; <code>env</code> : <code class="p">CLAUDE_BASH_MAINTAIN_PROJECT_WORKING_DIR=1</code> ; <code class="w">includeGitInstructions: false</code></span><span>Le hook refuse les suppressions récursives (<code class="w">rm -r</code> sous toutes ses formes, <code class="w">git rm -r</code> sans <code>--cached</code>, <code class="w">find -delete</code>)</span></div>
<div class="cmp-r"><span>Absent</span><span>Pas de <code>sandbox</code>, pas de <code>defaultMode</code>, aucun serveur MCP</span><span><code>settings.local.json</code> existe mais reste personnel (ignoré par git)</span></div>
</div>
</div>
<p><b>Ce qu'il faut y lire</b> : <code>settings.json</code> contient les <b>chemins réels</b>, pas les alias PATHS du <code>CLAUDE.md</code> ; un renommage de <code>php-legacy</code> doit donc aussi être reporté ici (le <code>CLAUDE.md</code> le rappelle). <code>Edit(/output/**)</code> et <code>Edit(/legacy-wiki/**)</code> ont un <code>/</code> initial : ils partent de la <b>racine du projet</b>, pas du répertoire courant. <code class="w">Bash(rm -rf *)</code> ne bloque que cette forme exacte : les autres formes sont couvertes par le hook <code>block-rm.sh</code>.</p>
<div class="tips">
<p><b><span class="hm-t">Chez nous</span>Éviter une règle morte</b></p>
<p>Une règle comme <code>Edit(*-wiki/**)</code> ne correspondrait à <b>aucun dossier</b> du projet (le wiki de ce site s'appelle <code>fonda-ai-coding/</code>, qui ne se termine pas par <code>-wiki</code>) et n'autoriserait rien. La règle du projet vise le chemin réel de <code>WIKI_TARGET</code> (table PATHS) : <code>Edit(/legacy-wiki/**)</code>.</p>
</div>
</div>
<h2 id="sandbox">Sandbox avec un projet qui passe tout par Docker ?<a class="header-anchor" href="#sandbox" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Le sandbox ne s'applique qu'aux commandes shell (Bash, PowerShell, Monitor et leurs processus enfants). La documentation officielle est explicite : « <code>docker</code> is incompatible with the sandbox » ; il faut sortir les commandes Docker avec <code>sandbox.excludedCommands</code>, et une commande exclue tourne <b>avec tous vos droits</b> (<a href="https://code.claude.com/docs/en/sandboxing#run-commands-outside-the-sandbox-with-excludedcommands">sandboxing</a>). Autoriser le socket <code class="p">/var/run/docker.sock</code> revient à donner accès à l'hôte.</p>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Quelles commandes, hors Docker, Claude lance-t-il sur l'hôte ?</p></div>
<ol class="ans">
<li><span class="if">Presque aucune</span><span class="then">le sandbox apporte peu ; misez sur <code>deny</code>/<code>ask</code> et la relecture des diffs</span></li>
<li><span class="if">Des installations de paquets, des scripts, des appels réseau</span><span class="then">le sandbox vaut le coût, avec un <code>excludedCommands</code> <b>étroit</b></span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Toutes les commandes backend passent par <code class="w">cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app … 2&gt;&amp;1</code> : elles sortiraient du sandbox. Il protégerait surtout les commandes <code>npm</code> (frontend, sur l'hôte) et les commandes de lecture (<code>find</code>, <code>ls</code>, <code>git</code>). Le projet ne l'a <b>pas</b> activé. Si l'équipe l'active : exclure <code class="w">docker compose exec -T app *</code> plutôt que <code class="w">docker compose *</code> (<a href="#warn-008">WARN-008</a>).</p>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b>Cinq niveaux, deux règles de fusion</b><p>managed &gt; <code>--settings</code> &gt; local &gt; projet &gt; user ; les tableaux (<code>allow</code>, <code>deny</code>…) se concatènent, les valeurs simples (<code>model</code>, <code>defaultMode</code>) viennent du niveau le plus haut.</p></div>
<div class="pit-i"><b><code>/</code> n'a pas le même sens partout</b><p>Dans <code>Read(…)</code>/<code>Edit(…)</code>, <code>/chemin</code> part de la racine du projet (ou de <code>~/.claude</code> dans les settings user), <code>//chemin</code> est absolu, sans préfixe c'est le répertoire courant. Dans le sandbox, <code>/chemin</code> est absolu.</p></div>
<div class="pit-i"><b>Placer le <code>*</code> après un espace</b><p><code>Bash(ls*)</code> matche aussi <code>lsof</code>, et <code class="w">Bash(npm *)</code> couvre <code class="w">npm publish</code>.</p></div>
<div class="pit-i"><b><code>MCP(github)</code> n'est pas une syntaxe valide</b><p>Écrire <code>mcp__github__*</code> ou <code>mcp__github__&lt;outil&gt;</code>.</p></div>
<div class="pit-i"><b><code>bypassPermissions</code> garde les <code>deny</code> et <code>ask</code> explicites</b><p>Mais il n'offre aucune protection contre l'<a :href="withBase('/reference/glossary#injection-de-prompt')">injection de prompt</a> (des instructions malveillantes cachées dans un fichier ou une page que Claude lit) : conteneurs ou VM isolés uniquement.</p></div>
<div class="pit-i"><b>Un <code>deny</code> <code>Read(…)</code> n'arrête pas tout</b><p>Il bloque les outils de fichiers, les commandes Bash qui nomment le chemin (<code class="w">cat ~/.ssh/id_rsa</code>) et les redirections, mais pas un <code class="w">grep -r</code> lancé sur le dossier ni un script qui ouvre le fichier lui-même. Seul le sandbox ferme ce trou : une fois activé, il ajoute les chemins <code>Read</code> refusés à ce qu'aucune commande sandboxée ne peut lire.</p></div>
<div class="pit-i"><b>Pour le réseau, préférer <code>WebFetch(domain:…)</code> à <code class="w">Bash(curl …)</code></b><p>Une règle <code class="w">Bash(curl *)</code> ne voit ni <code>/usr/bin/curl</code> ni <code class="w">sh -c 'curl …'</code>.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/permissions">documentation officielle, Permissions</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Permissions trop larges<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (règles au plus près de la commande).</p>
<p>Autoriser <code>Bash(*)</code> revient à désactiver toute protection sur les commandes shell.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Désactive toute sécurité
{ "permissions": { "allow": ["Bash(*)"] } }</pre><p>Claude peut exécuter n'importe quelle commande sans restriction ni confirmation.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — Commandes spécifiques
{ "permissions": { "allow": ["Bash(npm test *)", "Bash(docker compose exec -T app *)"] } }</pre><p>Autoriser uniquement les commandes nécessaires au workflow du projet. (En mode <code>auto</code>, Claude Code ignore d'ailleurs les allow trop larges comme <code>Bash(*)</code> tant que le mode est actif.)</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Oubli du deny en écriture<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : règle du projet (le legacy est en lecture seule) ; vécu sur ce projet : le legacy a d'abord été protégé par une rule seule, sans <code>settings.json</code>.</p>
<p>Sans règle <code>deny</code> explicite, Claude peut écrire dans des répertoires sensibles. Voir aussi <a :href="withBase('/concepts/claude-md#warn-005')"><code>CLAUDE.md</code> WARN-005</a> sur la différence contexte vs permissions.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Le legacy n'est pas protégé
{ "permissions": { "allow": ["Read", "Edit"] } }</pre><p><code>Edit</code> sans restriction autorise l'écriture partout (Edit, Write, NotebookEdit), y compris dans le code source en lecture seule.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — Protection explicite
{ "permissions": { "deny": ["Edit(/php-legacy/**)"] } }</pre><p>Définir explicitement les répertoires protégés en écriture via <code>deny</code> sur <code>Edit(…)</code>. Une règle <code>Write(/php-legacy/**)</code> serait ignorée.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Glob <code>*</code> vs <code>**</code><a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale (syntaxe gitignore des règles de fichiers).</p>
<p>Un <a :href="withBase('/reference/glossary#glob')">glob</a> avec <code>*</code> simple ne protège que le premier niveau de répertoire, laissant les sous-dossiers exposés.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Premier niveau seulement
{ "permissions": { "deny": ["Edit(/php-legacy/*)"] } }</pre><p>Les fichiers dans <code class="p">php-legacy/src/Controller/</code> ne sont pas couverts par ce pattern.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — Récursif
{ "permissions": { "deny": ["Edit(/php-legacy/**)"] } }</pre><p>Utiliser <code>**</code> pour une protection récursive sur tous les niveaux de sous-dossiers.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>MCP sans permissions<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle ; ce projet ne déclare aucun serveur MCP.</p>
<p>Un serveur <a :href="withBase('/concepts/mcp')">MCP</a> déclaré sans règles <code>allow</code>/<code>deny</code> expose tous ses outils au flux de permissions par défaut, sans granularité.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — .mcp.json : serveur déclaré, aucune règle dans settings.json
{ "mcpServers": { "github": { "type": "http", "url": "https://api.githubcopilot.com/mcp/" } } }</pre><p>Les serveurs se déclarent dans <code>.mcp.json</code> (projet) ou <code>~/.claude.json</code> (user), pas dans <code>settings.json</code>. Sans règle, le choix se fait au cas par cas (ou en bloc avec un allow <code>mcp__github</code> trop large), y compris pour les opérations destructives.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — settings.json : permissions granulaires
{
  "permissions": {
    "allow": ["mcp__github__get_*"],
    "deny": ["mcp__github__delete_*"]
  }
}</pre><p>Lister explicitement les outils MCP autorisés et bloquer les outils dangereux. <code>mcp__server</code> ou <code>mcp__server__*</code> cible tous les outils d'un serveur, <code>mcp__server__tool</code> un outil précis (les noms exacts dépendent du serveur : vérifiez-les avec <code>/mcp</code>).</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Settings projet pour des préférences personnelles<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (<a :href="withBase('/reference/glossary#scope')">portée</a> de chaque fichier de settings).</p>
<p>Mettre des préférences personnelles dans <code class="p">.claude/settings.json</code> les impose à toute l'équipe via git.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Dans .claude/settings.json (git) : préférences perso
{ "model": "claude-opus-5-5", "language": "french" }</pre><p>Ces préférences personnelles sont committées et s'appliquent à tous les membres de l'équipe.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — Dans .claude/settings.local.json (gitignore)
{ "model": "claude-opus-5-5", "language": "french" }</pre><p>Utiliser <code>settings.local.json</code> (dans <code>.gitignore</code>) pour les préférences individuelles.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-006"><span class="wrn-id">WARN-006</span>Règles de chemin <code>Write(…)</code> : une protection fantôme<a class="header-anchor" href="#warn-006" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet : le <code>settings.json</code> a compté jusqu'à 4 règles <code>Write(…)</code>, toutes ignorées, et ne refusait pas la lecture des <code>.env</code> ; forme corrigée : uniquement <code>Read(...)</code>/<code>Edit(...)</code>, <code>.env*</code> refusés.</p>
<p>Une règle <code>Write(chemin)</code> est acceptée sans erreur bloquante, mais Claude Code ne la consulte jamais : la protection n'existe que sur le papier.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Ancien deny du projet (extrait)
"deny": [
  "Write(/php-legacy/**)", "Edit(/php-legacy/**)",
  "Write(.env*)", "Edit(.env*)",
  "Bash(rm -rf *)"
]</pre><p>Les deux <code>Write(…)</code> n'ajoutaient rien (<code>Edit(…)</code> protégeait déjà l'écriture), et rien n'empêchait de <b>lire</b> les fichiers <code>.env</code>.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — deny actuel du projet
"deny": ["Edit(/php-legacy/**)", "Edit(.env*)", "Read(.env*)", "Bash(rm -rf *)"]</pre><p><code>Edit(…)</code> pour toute écriture, <code>Read(…)</code> pour toute lecture. Après chaque modification, vérifier l'absence d'avertissement « règle ignorée » au démarrage et relire <code>/permissions</code>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-007"><span class="wrn-id">WARN-007</span><code>"Read"</code> nu en <code>allow</code><a class="header-anchor" href="#warn-007" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet : présent dans une ancienne version du <code>settings.json</code>, retiré.</p>
<p>Autoriser l'outil <code>Read</code> sans chemin ne fait gagner aucune confirmation dans le projet, mais en supprime partout ailleurs.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Ancien allow du projet (extrait)
"allow": ["Read", "Glob", "Grep", "Bash(docker compose exec -T app *)"]</pre><p>Les lectures dans le répertoire de travail sont déjà libres ; ce <code>"Read"</code> autorisait en plus, sans confirmation, la lecture de <code>~/.ssh</code>, <code>~/.aws</code> ou de tout autre dossier de la machine.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>// ✅ — allow actuel du projet (extrait) : pas de Read nu
"allow": ["Bash(docker compose exec -T app php bin/phpunit *)", "Bash(git add *)", "Bash(npm run lint *)"]</pre><p>Pour un dossier externe réellement utile, l'ajouter explicitement (<code>permissions.additionalDirectories</code> ou <code>Read(~/chemin/precis/**)</code>), et protéger les secrets user par des <code>deny</code> (voir <a href="#quoi-mettre-dans-allow-vs-ask-vs-deny">plus haut</a>).</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-008"><span class="wrn-id">WARN-008</span>Sortir <code class="w">docker compose *</code> du sandbox<a class="header-anchor" href="#warn-008" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (<a href="https://code.claude.com/docs/en/sandboxing#run-commands-outside-the-sandbox-with-excludedcommands">sandboxing, excludedCommands</a>).</p>
<p>Exclure une commande du sandbox la fait tourner avec tous vos droits : un motif trop large rouvre ce que le sandbox fermait.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>{ "sandbox": { "enabled": true, "excludedCommands": ["docker compose *"] } }</pre><p>Toute commande <code class="w">docker compose</code> tourne hors sandbox avec vos droits. Claude peut en outre <b>modifier le fichier compose</b> (un volume, une commande) puis le lancer hors sandbox.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Exclure la seule forme utilisée par le projet, <code class="w">docker compose exec -T app *</code>, garder <code class="w">docker compose up</code>/<code>down</code> en confirmation, et ajouter les fichiers compose en <code class="w">deny Edit(…)</code> si le sandbox doit vraiment tenir.</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm" id="exemple-1-projet-de-modernisation">
<div class="exm-h"><span class="exm-n">1</span><div><b>Projet de modernisation</b><small><span class="hm-t">Chez nous</span>le <code>.claude/settings.json</code> réel de ce projet, complet</small></div></div>
<details class="exm-d"><summary>Voir la configuration complète</summary><pre>{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "includeGitInstructions": false,
  "env": {
    "CLAUDE_BASH_MAINTAIN_PROJECT_WORKING_DIR": "1"
  },
  "permissions": {
    "allow": [
      "Bash(docker compose exec -T app php bin/phpunit *)",
      "Bash(docker compose exec -T app php bin/console about *)",
      "Bash(docker compose exec -T app php bin/console cache:clear *)",
      "Bash(docker compose exec -T app php bin/console cache:warmup *)",
      "Bash(docker compose exec -T app php bin/console debug:router *)",
      "Bash(docker compose exec -T app php bin/console debug:container *)",
      "Bash(docker compose exec -T app php bin/console debug:autowiring *)",
      "Bash(docker compose exec -T app php bin/console debug:config *)",
      "Bash(docker compose exec -T app php bin/console debug:event-dispatcher *)",
      "Bash(docker compose exec -T app php bin/console router:match *)",
      "Bash(docker compose exec -T app php bin/console lint:container *)",
      "Bash(docker compose exec -T app php bin/console lint:yaml *)",
      "Bash(docker compose exec -T app php bin/console make:entity *)",
      "Bash(docker compose exec -T app php bin/console make:migration *)",
      "Bash(docker compose exec -T app php bin/console make:fixtures *)",
      "Bash(docker compose exec -T app php bin/console doctrine:database:create *)",
      "Bash(docker compose exec -T app php bin/console doctrine:migrations:diff *)",
      "Bash(docker compose exec -T app php bin/console doctrine:migrations:migrate *)",
      "Bash(docker compose exec -T app php bin/console doctrine:migrations:status *)",
      "Bash(docker compose exec -T app php bin/console doctrine:migrations:generate *)",
      "Bash(docker compose exec -T app php bin/console doctrine:schema:validate *)",
      "Bash(docker compose exec -T app php bin/console doctrine:mapping:info *)",
      "Bash(docker compose ps *)",
      "Bash(docker compose exec -T app php vendor/bin/phpcs *)",
      "Bash(docker compose exec -T app php vendor/bin/phpcbf *)",
      "Bash(git add *)",
      "Bash(mkdir *)",
      "Bash(jq empty *)",
      "Bash(npm run lint *)",
      "Bash(npm run typecheck *)",
      "Bash(npm run format *)",
      "Bash(npm run format:check *)",
      "Bash(npm run test *)",
      "Bash(npm run test:unit *)",
      "Bash(npm run test:integration *)",
      "Bash(npm run test:coverage *)",
      "Bash(npm run build *)",
      "Bash(npm test *)",
      "Bash(npm ci *)",
      "Bash(npm run docs:build *)",
      "Bash(docker compose up -d *)",
      "Edit(/output/**)",
      "Edit(/legacy-wiki/**)"
    ],
    "ask": [
      "Bash(git commit *)",
      "Bash(git push *)",
      "Bash(docker compose exec -T app php bin/console doctrine:database:drop *)",
      "Bash(docker compose exec -T app php bin/console doctrine:schema:drop *)",
      "Bash(docker compose exec -T app php bin/console doctrine:fixtures:load *)",
      "Bash(docker compose exec -T app php bin/console doctrine:query:sql *)",
      "Bash(docker compose exec -T app php bin/console dbal:run-sql *)",
      "Bash(docker compose exec -T app php bin/console doctrine:schema:update *)"
    ],
    "deny": [
      "Edit(/php-legacy/**)",
      "Edit(.env*)",
      "Read(.env*)",
      "Bash(rm -rf *)"
    ]
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-rm.sh",
            "timeout": 10
          }
        ]
      }
    ]
  }
}</pre></details>
<p class="wrn-hm"><b>Convention de ce projet</b> : les règles <code class="w">Bash(docker compose exec -T app …)</code> reflètent la règle du projet « toutes les commandes backend dans le conteneur », limitées à <code>phpunit</code>, <code>phpcs</code>/<code>phpcbf</code> et à une liste blanche de sous-commandes <code>bin/console</code> ; les sous-commandes destructrices de Doctrine passent en <code>ask</code>. Les commandes <code>npm</code> sont ciblées (<code class="w">npm run lint *</code>… plutôt que <code class="w">npm *</code>). <code class="w">Bash(rm -rf *)</code> ne bloque que cette forme exacte (voir <a href="https://code.claude.com/docs/en/permissions#bash-rule-limits">limites des règles Bash</a>) : le hook <code>block-rm.sh</code> refuse les autres formes de suppression récursive.</p>
</div>
<div class="trees">
<div class="exm" id="exemple-2-settings-personnel-local" style="min-width:0">
<div class="exm-h"><span class="exm-n">2</span><div><b>Settings personnel (local)</b><small><code class="p">.claude/settings.local.json</code></small></div></div><pre>{
  "model": "claude-opus-5-5",
  "language": "french",
  "env": {
    "NODE_ENV": "development"
  },
  "permissions": {
    "defaultMode": "acceptEdits"
  }
}</pre></div>
<div class="exm" id="exemple-3-sandbox-strict" style="min-width:0">
<div class="exm-h"><span class="exm-n">3</span><div><b>Sandbox strict</b><small>écriture, lecture et réseau limités</small></div></div><pre>{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": true,
    "filesystem": {
      "allowWrite": ["/tmp/build"],
      "denyRead": ["~/.aws/credentials", "~/.ssh/id_rsa"]
    },
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org", "registry.yarnpkg.com"]
    }
  }
}</pre></div>
</div>
<div class="exm" id="exemple-4-template-de-demarrage">
<div class="exm-h"><span class="exm-n">4</span><div><b>Template de démarrage</b><small>pour un nouveau projet</small></div></div><pre>{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm test *)",
      "Bash(npm run lint *)"
    ],
    "ask": [
      "Bash(git push *)"
    ],
    "deny": [
      "Read(.env*)",
      "Edit(./.env*)"
    ]
  }
}</pre><p>Les lectures et <code class="w">git status/diff/log</code> n'ont pas besoin d'<code>allow</code>. Pour bloquer <code class="w">rm -rf</code> sous toutes ses formes (<code class="w">rm -fr</code>, <code class="w">rm -r -f</code>, <code class="w">/bin/rm -rf</code>…), un <code>deny</code> Bash ne suffit pas : voir le hook de l'exemple suivant, et le sandbox pour une vraie garantie.</p>
</div>
<div class="exm" id="exemple-5-fichier-d-equipe-officiel">
<div class="exm-h"><span class="exm-n">5</span><div><b>Fichier d'équipe officiel</b><small>un <code>ask</code>, des <code>deny</code> de lecture, un hook et le sandbox</small></div></div>
<p>Extrait du <a href="https://code.claude.com/docs/en/settings-example#a-teams-shared-settings">fichier d'équipe de la doc officielle</a> (<a :href="withBase('/reference/glossary#marketplace')">marketplace</a> de plugins omise) : un <code>ask</code>, des <code>deny</code> de lecture, un hook qui inspecte <b>chaque</b> commande Bash et le sandbox.</p><pre>{
  "permissions": {
    "allow": ["Bash(npm run *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(.env*)", "Read(./secrets/**)"]
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh" }
        ]
      }
    ]
  },
  "sandbox": {
    "enabled": true,
    "filesystem": { "allowWrite": ["/tmp/build"] },
    "network": { "allowedDomains": ["registry.npmjs.org", "*.example.com"] }
  }
}</pre><p><code class="p">.claude/hooks/block-rm.sh</code> (<a href="https://code.claude.com/docs/en/hooks">doc hooks</a>, <code class="w">chmod +x</code>) : il voit le texte complet de la commande et refuse tout <code>rm</code> récursif, quel que soit l'ordre des options (<code class="w">rm -rf</code>, <code class="w">rm -fr</code>, <code class="w">rm -r -f</code>, <code class="w">rm -R</code>, <code class="w">rm --recursive</code>, <code class="w">/bin/rm -rf</code>, <code class="w">sh -c "rm -rf …"</code>) :</p><pre>#!/bin/bash
COMMAND=$(jq -r '.tool_input.command')
<span></span>
# rm suivi d'options dont l'une contient r/R, ou --recursive
if echo "$COMMAND" | grep -Eq '(^|[^[:alnum:]_-])rm[[:space:]]+(-[[:alnum:]]+[[:space:]]+)*(-[[:alpha:]]*[rR]|--recursive)'; then
  jq -n '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: "Destructive command blocked by hook"
    }
  }'
else
  exit 0  # pas de décision : flux de permissions normal
fi</pre><p>Ce filtre reste textuel : il bloque aussi <code class="w">git rm -r</code> (faux positif à confirmer à la main) et laisse passer une suppression écrite autrement (<code class="w">find … -delete</code>, script Python). Les <code>deny</code> <code>Read(…)</code> de ce fichier ont les limites décrites dans <a href="#pieges-a-connaitre">Pièges à connaître</a>, que le sandbox comble.</p>
</div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Permissions</p><ul>
<li>Pas de <code>"Read"</code> nu en <code>allow</code> (les lectures dans le projet sont déjà libres)</li>
<li><code>allow</code> : commandes fréquentes, précises (<code class="w">npm run test *</code> plutôt que <code class="w">npm *</code>), <code>*</code> après un espace</li>
<li><code>ask</code> : actions avec impact (git push, deploy)</li>
<li><code>deny</code> : secrets (<code>Read(.env*)</code> + <code>Edit(.env*)</code>, nom nu : toute profondeur), legacy (<code>Edit(...)</code>)</li>
<li>Commandes destructrices (rm -rf, push forcé) : hook <code>PreToolUse</code> et/ou sandbox, pas seulement un <code>deny</code> Bash</li>
<li>Settings user : <code>deny</code> sur <code>~/.ssh</code>, <code>~/.aws</code>, <code>~/.config/gh</code></li>
<li>« Don't ask again » relus et élagués (<code>/permissions</code>)</li>
<li>Aucune règle de chemin <code>Write(...)</code> (ignorée) : utiliser <code>Edit(...)</code></li>
<li>Globs avec <code>**</code> (récursif)</li>
<li>MCP avec permissions granulaires (<code>mcp__serveur__outil</code>)</li>
<li>Chemins relatifs choisis en connaissance de cause : <code>/chemin</code> (racine du projet) ou <code>chemin</code> (répertoire courant)</li></ul></div>
<div class="chk-g"><p class="chk-h">Fichiers</p><ul>
<li><code class="p">.claude/settings.json</code> pour l'équipe (git) : ses <code>allow</code> n'agissent qu'après le dialogue de confiance</li>
<li><code class="p">.claude/settings.local.json</code> pour les préférences perso (gitignore)</li>
<li><code>$schema</code> pour l'autocomplétion IDE</li>
<li><span class="hm-t">Chez nous</span>Chemins du <code>settings.json</code> alignés sur la table PATHS du <code>CLAUDE.md</code></li></ul></div>
<div class="chk-g"><p class="chk-h">Sandbox</p><ul>
<li>Sandbox activé si Claude lance sur l'hôte des commandes hors Docker (npm, scripts, réseau) : macOS, Linux, WSL2</li>
<li><code>denyRead</code> du sandbox ou deny <code>Read(…)</code> des settings user pour les credentials (<code>~/.aws</code>, <code>~/.ssh</code>) : les deux sont fusionnés</li>
<li><code>allowedDomains</code> pour le réseau</li>
<li><code>excludedCommands</code> limité à la forme utilisée (<code class="w">docker compose exec -T app *</code>), jamais <code class="w">docker compose *</code> (<a href="#warn-008">WARN-008</a>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Vérification</p><ul>
<li><code>/status</code> (fichiers chargés), <code>/permissions</code> (règles et fichier source), <code class="w">claude doctor</code> (entrées rejetées)</li>
<li>Aucun avertissement de règle ignorée au démarrage</li>
<li>Tester les deny : Claude doit être bloqué</li>
<li>Tester les allow : pas de confirmation inutile</li>
<li>Hook de sécurité testé aussi sur les commandes autorisées (pas de faux positif)</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/hooks')"><b>Hooks</b><span>La garantie que les règles Bash ne donnent pas.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/which-mechanism#consigne-ou-blocage')"><b>Consigne ou blocage ?</b><span>Quand une rule suffit, quand il faut un <code>deny</code> ou un hook.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/claude-md')"><b>CLAUDE.md</b><span>Le contexte, à ne pas confondre avec les permissions.</span></a>
<a class="rf" href="https://code.claude.com/docs/en/permission-modes"><b>Modes de permission</b><span>Chaque mode, le classifieur et les chemins protégés.</span></a>
<a class="rf" href="https://json.schemastore.org/claude-code-settings.json"><b>JSON Schema</b><span>Le schéma de <code>settings.json</code>, à déclarer dans <code>$schema</code> pour l'autocomplétion.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/settings">Settings</a> · <a href="https://code.claude.com/docs/en/permissions">Permissions</a> · <a href="https://code.claude.com/docs/en/permission-modes">Permission modes</a> · <a href="https://code.claude.com/docs/en/settings-example">Example settings files</a> · <a href="https://code.claude.com/docs/en/settings-reference">Settings reference</a>. Vérifié avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026. Une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/skills')"><span>← Précédent</span><b>Skills</b></a>
<a class="nx" :href="withBase('/concepts/hooks')"><span>Suivant →</span><b>Hooks</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#bien-configurer-ses-settings">Bien configurer ses settings</a>
<a href="#la-configuration-reelle-du-projet">Notre settings.json</a>
<a href="#sandbox">Sandbox avec un projet qui passe tout par Docker ?</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter</a>
<a href="#exemples-prets-a-l-emploi">Exemples prêts à l'emploi</a>
<a href="#avant-de-mettre-en-service">Avant de mettre en service</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
