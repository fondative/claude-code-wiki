---
layout: page
title: "Plugins"
description: "Empaqueter skills, agents, hooks et serveurs MCP pour les partager : quand créer un plugin, l'auditer, le partager, pièges et exemples."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Extension</span><span aria-hidden="true">›</span><span>Plugins</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/mcp')" aria-label="Page précédente : MCP">‹</a><b>11 / 12</b><a class="pg-a" :href="withBase('/concepts/commands')" aria-label="Page suivante : Commands">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Extension · 12 minutes · empaqueter pour partager</span>
<h1 id="top">Plugins<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Un plugin réunit skills, agents, hooks et serveurs MCP dans <b>un seul paquet</b>, installé et mis à jour depuis un marketplace. Cette page dit quand empaqueter plutôt que garder un <code>.claude/</code>, comment concevoir, auditer et partager un plugin, et compare avec l'approche de notre projet de modernisation.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Un plugin sert à partager</b> : tant que l'outillage est propre à un seul projet, un <code>.claude/</code> suffit.</li>
<li><b>Un plugin activé pèse sur chaque session et s'exécute avec vos droits, hors du sandbox</b> : lire ses hooks, son <code>.mcp.json</code> et son <code>bin/</code> avant de l'installer.</li>
<li><b>Tout est préfixé, sauf les hooks</b> (<code>/mon-plugin:deploy</code>) ; seul <code>plugin.json</code> va dans <code>.claude-plugin/</code>.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Packages distribuables contenant <a :href="withBase('/concepts/skills')">skills</a>, <a :href="withBase('/concepts/agents')">agents</a>, <a :href="withBase('/concepts/hooks')">hooks</a>, <a :href="withBase('/concepts/mcp')">serveurs MCP</a>, serveurs <a :href="withBase('/reference/glossary#lsp')">LSP</a> (intelligence de code), <a :href="withBase('/reference/glossary#output-style')">output styles</a>…</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p>Installés depuis un <a :href="withBase('/reference/glossary#marketplace')">marketplace</a> (catalogue de plugins) : <code class="w">/plugin install &lt;nom&gt;@&lt;marketplace&gt;</code> (en session) ou <code class="w">claude plugin install</code> (CLI).</p></div>
<div class="idc-i"><span class="idc-k">Namespace</span><p><code>/plugin-name:skill-name</code> : coexiste avec les skills projet ou utilisateur de même nom.</p></div>
<div class="idc-i"><span class="idc-k"><a :href="withBase('/reference/glossary#manifeste')">Manifeste</a></span><p><code class="p">.claude-plugin/plugin.json</code> (optionnel, seul <code>name</code> est requis ; peut déclarer un <code>userConfig</code>, les réglages demandés à l'utilisateur à l'activation du plugin, comme une URL ou un token) ; tout le reste à la racine du plugin.</p></div>
<div class="idc-i"><span class="idc-k"><a :href="withBase('/reference/glossary#scope')">Scope</a></span><p><code>user</code> (tous vos projets), <code>project</code> (<code class="p">.claude/settings.json</code> versionné), <code>local</code> (vous, ce dépôt).</p></div>
<div class="idc-i"><span class="idc-k">Partage</span><p>Dossier ou <code>.zip</code> (sans marketplace), marketplace privé ou public (dépôt git, URL, chemin local) ; <code>enabledPlugins</code> + <code>extraKnownMarketplaces</code> pour une équipe ou une organisation.</p></div>
<div class="idc-i"><span class="idc-k">Test local</span><p><code class="w">claude --plugin-dir ./mon-plugin</code> (session uniquement, sans installation).</p></div>
<div class="idc-i"><span class="idc-k">Ce que cette page apporte</span><p>Quand empaqueter en plugin plutôt que garder un <code>.claude/</code>, comment auditer un plugin avant de l'installer, et le cas réel de notre projet de modernisation, qui garde un <code>.claude/</code>.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Un plugin est un <b>répertoire de composants</b> (<a :href="withBase('/concepts/skills')">skills</a>, <a :href="withBase('/concepts/agents')">agents</a>, <a :href="withBase('/concepts/hooks')">hooks</a>, <a :href="withBase('/concepts/mcp')">serveurs MCP</a>…) que Claude Code installe et charge <b>comme une seule unité</b>. Il permet de distribuer un ensemble cohérent de capacités à travers des projets et des équipes, avec des mises à jour versionnées depuis un marketplace.</p>
<div class="lvl">
<ol class="lvl-l">
<li><code class="p">mon-plugin/.claude-plugin/plugin.json</code><span>manifeste</span></li>
<li><code class="p">skills/review-pr/SKILL.md</code><span>skill</span></li>
<li><code class="p">skills/deploy/SKILL.md</code><span>skill</span></li>
<li><code class="p">agents/security-auditor.md</code><span>agent</span></li>
<li><code class="p">hooks/hooks.json</code><span>hooks, sans préfixe</span></li>
<li><code class="p">.mcp.json</code><span>serveurs MCP</span></li>
</ol>
<div class="lvl-to" aria-hidden="true">→</div>
<div class="lvl-r"><b>Une seule unité, préfixée par le nom du plugin</b><span><code>/mon-plugin:review-pr</code> · <code>/mon-plugin:deploy</code> · <code>mon-plugin:security-auditor</code></span></div>
</div>
<p>Le manifeste <code class="p">.claude-plugin/plugin.json</code> peut se réduire à quelques champs :</p><pre>{ "name": "mon-plugin", "description": "Review de PR et déploiement", "author": { "name": "Équipe Plateforme" } }</pre><div class="tips">
<p><b>Plugin ou configuration <code>.claude/</code> ?</b></p>
<p>Skills, agents, hooks et serveurs MCP fonctionnent très bien <b>sans plugin</b>. Un plugin se justifie quand on veut <b>empaqueter</b> plusieurs composants pour les partager (équipe, plusieurs projets, versions publiées).</p>
</div>
<p><b>Cinq faits changent la façon de concevoir un plugin :</b></p>
<ol class="fct">
<li><b>Tout est préfixé par le nom du plugin.</b><span><code>/mon-plugin:deploy</code> ne peut pas entrer en conflit avec <code>/deploy</code>, mais l'invocation change. Seuls les hooks n'ont pas de préfixe.</span></li>
<li><b>Un plugin activé pèse sur chaque session.</b><span>Descriptions de ses skills et agents dans le contexte, serveurs MCP lancés, hooks déclenchés.</span></li>
<li><b>Il exécute du code avec vos droits, hors du sandbox.</b><span>Et l'auto-update peut changer ses fichiers après votre audit.</span></li>
<li><b>Seul <code>plugin.json</code> va dans <code>.claude-plugin/</code>.</b><span>Un <code>CLAUDE.md</code> à la racine du plugin n'est pas chargé.</span></li>
<li><b><code>version</code> renseignée fige les utilisateurs sur cette version.</b><span>Sans changement de <code>version</code>, les nouveaux commits ne leur parviennent pas.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (structure, manifeste et <code>userConfig</code>, variables, namespace, commandes CLI et en session, chargement sans installation, hooks et MCP d'un plugin, mods, c'est-à-dire des plugins dont les hooks sont écrits en JavaScript et peuvent aussi afficher des panneaux, distribution et publication) : <a href="https://code.claude.com/docs/en/plugins">documentation officielle, Plugins</a> · <a href="https://code.claude.com/docs/en/plugins-reference">Plugins reference</a>.</p>
</div>
<h2 id="quand-creer-un-plugin">Quand créer un plugin ?<a class="header-anchor" href="#quand-creer-un-plugin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="ask"><span class="ask-k">La question à se poser</span><p>Les extensions sont-elles spécifiques à UN projet ? Sinon, avec qui les partager ?</p></div>
<ol class="ans">
<li><span class="if">Oui, spécifiques à un projet</span><span class="then"><code class="p">.claude/skills/</code> + <code class="p">.claude/agents/</code> (<b>pas de plugin</b>)</span></li>
<li><span class="if">Non, à partager avec quelques personnes</span><span class="then"><b>dossier ou <code>.zip</code></b> transmis directement (<code class="w">claude --plugin-dir</code>), sans marketplace</span></li>
<li><span class="if">Non, à partager avec une équipe ou une organisation</span><span class="then"><b>marketplace privé</b> (dépôt git privé) + <code>enabledPlugins</code> dans le <code class="p">.claude/settings.json</code> du dépôt (managed settings pour l'imposer à toute l'organisation)</span></li>
<li><span class="if">Non, à partager publiquement</span><span class="then"><b>marketplace public</b> (ou annuaire d'Anthropic)</span></li>
</ol>
<p>Les <a :href="withBase('/reference/glossary#managed')">managed settings</a> ne sont pas un canal de distribution : ils <b>enregistrent et imposent</b> un marketplace existant. Source : <a href="https://code.claude.com/docs/en/plugins/create#share-the-plugin">Share your plugin</a>.</p>
<p>Deux critères de plus : un plugin s'impose aussi quand…</p>
<div class="tps">
<div class="tp"><b>Le travail couvre plusieurs dépôts</b><p>Un <code>.claude/</code> appartient à un seul dépôt.</p></div>
<div class="tp"><b>Les dépôts de code ne doivent garder aucune trace de l'outillage</b><p>Un <code>.claude/</code> et son <code>CLAUDE.md</code> laissent leur trace dans le dépôt et dans son historique.</p></div>
</div>
</div>
<h2 id="bien-concevoir-un-plugin">Bien concevoir un plugin<a class="header-anchor" href="#bien-concevoir-un-plugin" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="ce-qu-un-plugin-active-coute">Ce qu'un plugin activé coûte<a class="header-anchor" href="#ce-qu-un-plugin-active-coute" aria-hidden="true">#</a></h3>
<p>Un plugin activé fait partie de <b>chaque session</b>, même quand on ne l'utilise pas :</p>
<div class="idc">
<div class="idc-i"><span class="idc-k">Contexte</span><p>Le nom et la description de chaque skill, agent et command invocable par Claude sont dans le contexte à chaque tour. Le contenu complet ne se charge qu'à l'usage.</p></div>
<div class="idc-i"><span class="idc-k">Processus</span><p>Ses serveurs MCP tournent et ses hooks se déclenchent à leurs événements.</p></div>
<div class="idc-i"><span class="idc-k">Permissions</span><p>Ce qu'il exécute, il l'exécute avec vos droits.</p></div>
</div>
<div class="tips">
<p><b>Mesurer et alléger</b></p>
<ul>
<li><code>/plugin</code> (onglet <b>Installed</b>) regroupe les plugins <b>non utilisés récemment</b> ; <code>/skill-doctor</code> montre le coût de chaque skill.</li>
<li>Désactiver sans désinstaller : <code class="w">claude plugin disable &lt;plugin&gt;</code>.</li>
</ul>
</div>
<h3 id="cycle-de-developpement">Cycle de développement<a class="header-anchor" href="#cycle-de-developpement" aria-hidden="true">#</a></h3>
<p>Créer le squelette, tester sans installer, recharger, valider, puis mesurer le déclenchement des skills :</p><pre># 1. Créer le squelette (dans ~/.claude/skills/&lt;nom&gt;/, chargé comme &lt;nom&gt;@skills-dir)
claude plugin init mon-plugin --with skills hooks
<span></span>
# 2. Tester sans installer, pour une session (répétable, dossier ou .zip)
claude --plugin-dir ./mon-plugin
<span></span>
# 3. Après une modification : /reload-plugins dans la session
<span></span>
# 4. Valider (--strict : les avertissements deviennent des erreurs, utile en CI)
claude plugin validate ./mon-plugin --strict
<span></span>
# 5. Mesurer le déclenchement des skills avec des évals (v2.1.269+)
claude plugin eval ./mon-plugin</pre><p class="src-note" style="border:0;padding:0">Autres modes de chargement sans installation (<code>--plugin-url</code>, <code>CLAUDE_CODE_PLUGIN_DIRS</code>) : <a href="https://code.claude.com/docs/en/cli-reference">documentation officielle, CLI reference</a>.</p>
<div class="tips">
<p><b>Se faire accompagner : <code>plugin-dev</code></b></p>
<p>Le plugin <code>plugin-dev</code> du marketplace officiel ajoute des skills et agents pour écrire skills, hooks et serveurs MCP, puis valider le plugin : <code class="w">/plugin install plugin-dev@claude-plugins-official</code>, puis <code class="w">/plugin-dev:create-plugin &lt;description&gt;</code>.</p>
</div>
<h3 id="plugin-minimal-complet">Plugin minimal complet<a class="header-anchor" href="#plugin-minimal-complet" aria-hidden="true">#</a></h3>
<p>Le plus petit plugin utile : un manifeste et une skill (<a href="https://code.claude.com/docs/en/plugins/create#create-your-first-plugin">Create your first plugin</a>).</p>
<p><b>1. Les dossiers</b></p><pre>mkdir -p hello-plugin/.claude-plugin hello-plugin/skills/hello</pre><p><b>2. Le manifeste</b>, dans <code class="p">hello-plugin/.claude-plugin/plugin.json</code></p><pre>{
  "name": "hello-plugin",
  "description": "Plugin d'exemple : une skill de salutation",
  "author": { "name": "Votre nom" }
}</pre><p><b>3. La skill</b>, dans <code class="p">hello-plugin/skills/hello/SKILL.md</code></p><pre>---
name: hello
description: Salue l'utilisateur et lui demande comment l'aider
disable-model-invocation: true
---
<span></span>
Saluer chaleureusement l'utilisateur et lui demander comment l'aider aujourd'hui.</pre><p>Puis <code class="w">claude plugin validate ./hello-plugin</code> et <code class="w">claude --plugin-dir ./hello-plugin</code> ; la skill s'invoque avec <code>/hello-plugin:hello</code>. Sans <code>version</code>, les utilisateurs d'un marketplace suivront les commits.</p>
<h3 id="convertir-un-claude-en-plugin">Convertir un <code>.claude/</code> en plugin<a class="header-anchor" href="#convertir-un-claude-en-plugin" aria-hidden="true">#</a></h3>
<p>Les skills, agents et hooks existants passent dans un plugin <b>sans réécriture</b> (<a href="https://code.claude.com/docs/en/plugins/create#convert-an-existing-claude-setup">Convert an existing <code>.claude/</code> setup</a>) :</p>
<ol class="fct">
<li><b>Créer le manifeste</b><span><code class="p">mon-plugin/.claude-plugin/plugin.json</code>.</span></li>
<li><b>Copier les composants</b><span><code class="p">.claude/skills</code>, <code class="p">.claude/agents</code>, <code class="p">.claude/commands</code> à la racine du plugin (<code class="w">cp -r .claude/skills mon-plugin/</code>…).</span></li>
<li><b>Déplacer les hooks</b><span>Copier l'objet <code>hooks</code> de <code class="p">.claude/settings.json</code> dans <code class="p">mon-plugin/hooks/hooks.json</code>, enveloppé dans <code>{ "hooks": … }</code>.</span></li>
<li><b>Tester</b><span>Avec <code class="w">claude --plugin-dir ./mon-plugin</code> : <code>/deploy</code> devient <code>/mon-plugin:deploy</code>, l'agent <code>reviewer</code> devient <code>mon-plugin:reviewer</code>.</span></li>
<li><b>Supprimer les originaux</b><span>Une fois validé, <b>supprimer les originaux</b> de <code>.claude/</code> et retirer <code>hooks</code> des settings.</span></li>
</ol>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Piège : hooks exécutés deux fois.</b> Tant que les originaux restent dans <code>.claude/</code>, skills et agents coexistent sans conflit (préfixe <code>mon-plugin:</code>), mais les <b>hooks n'ont pas de préfixe</b> : un hook présent à la fois dans les settings et dans <code class="p">hooks/hooks.json</code> s'exécute <b>deux fois</b> à chaque événement.</p>
</div>
<h3 id="auditer-un-plugin-avant-installation">Auditer un plugin avant installation<a class="header-anchor" href="#auditer-un-plugin-avant-installation" aria-hidden="true">#</a></h3>
<p>Un plugin installé peut exécuter du code arbitraire <b>avec vos droits</b>. Le nom du marketplace dit qui publie le catalogue, pas ce que fait chaque plugin : auditer quelle que soit la source (<a href="https://code.claude.com/docs/en/plugins/security#review-a-plugin-before-you-install">Plugin security and trust</a>).</p>
<div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Étape</span><span>Comment</span></div>
<div class="mtx-r"><span>Source du marketplace</span><span><code class="w">claude plugin marketplace list</code> affiche d'où vient chaque marketplace</span></div>
<div class="mtx-r"><span>Composants annoncés</span><span><code>/plugin</code> → fiche du plugin → section <b>Will install</b> (commands, agents, skills, hooks, serveurs MCP et LSP)</span></div>
<div class="mtx-r"><span>Code réellement exécuté</span><span>Lire <code class="p">hooks/hooks.json</code> (commande de chaque hook), <code>.mcp.json</code> (commande ou URL de chaque serveur) et <b>chaque fichier</b> de <code>bin/</code></span></div>
<div class="mtx-r"><span>Inventaire local</span><span><code class="w">claude --plugin-dir &lt;dossier&gt; plugin details &lt;nom&gt;</code> sur un clone, sans démarrer de session ; après installation, <code class="w">claude plugin details &lt;nom&gt;</code></span></div>
</div>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<div>
<p><b>Hors sandbox et mis à jour en arrière-plan</b></p>
<p>Hooks, monitors (commandes que le plugin lance en arrière-plan pendant la session, par exemple pour surveiller un déploiement), serveurs MCP et LSP d'un plugin tournent <b>hors du <a :href="withBase('/concepts/settings#sandbox')">sandbox</a></b> et hors des règles de permission, qui ne couvrent que les appels d'outils de Claude.</p>
<p>Le dossier <code>bin/</code> est ajouté au <code>PATH</code> de l'outil Bash.</p>
<p>Si l'auto-update est activé pour le marketplace, les fichiers audités peuvent <b>changer sur le disque</b> sans action de votre part : le désactiver par marketplace (<code>/plugin</code> → <b>Marketplaces</b>) pour les sources tierces.</p>
</div>
</div>
<h3 id="partager-avec-l-equipe">Partager avec l'équipe<a class="header-anchor" href="#partager-avec-l-equipe" aria-hidden="true">#</a></h3>
<p>Pour que tous les contributeurs d'un dépôt aient les mêmes plugins, les déclarer dans le <code class="p">.claude/settings.json</code> versionné :</p><pre>{
  "extraKnownMarketplaces": {
    "team-plugins": {
      "source": { "source": "github", "repo": "org/team-plugins" }
    }
  },
  "enabledPlugins": {
    "security-audit@team-plugins": true
  }
}</pre><p>Le marketplace n'est enregistré qu'après acceptation du <a :href="withBase('/reference/glossary#dialogue-de-confiance')">dialogue de confiance</a> du dossier par chaque contributeur. Ensuite, tout dépend de l'emplacement du plugin dans le catalogue (<a href="https://code.claude.com/docs/en/plugins/org#require-plugins-per-repository">Require plugins per repository</a>) :</p>
<ol class="ans">
<li><span class="if">Plugin rangé <b>dans le dépôt du marketplace</b> (chemin relatif)</span><span class="then">il se charge <b>automatiquement</b></span></li>
<li><span class="if">Plugin pointant vers <b>une source externe</b> (son propre dépôt GitHub, par exemple)</span><span class="then">chaque contributeur voit <code class="w">Plugin "&lt;nom&gt;" is enabled in project settings but isn't installed</code> et doit lancer <code class="w">claude plugin install &lt;nom&gt;@&lt;marketplace&gt; --scope project</code></span></li>
</ol>
<p class="src-note" style="border:0;padding:0">Ajouter un marketplace, imposer des plugins à une organisation (managed settings), publier : <a href="https://code.claude.com/docs/en/plugin-marketplaces">documentation officielle, Plugin marketplaces</a>.</p>
<h3 id="bonnes-pratiques">Bonnes pratiques<a class="header-anchor" href="#bonnes-pratiques" aria-hidden="true">#</a></h3>
<div class="cmp">
<div class="cmp-r cmp-hd"><span></span><span>Faire</span><span>Ne pas faire</span></div>
<div class="cmp-r"><span>Périmètre</span><span>Un plugin = un domaine cohérent</span><span>Un plugin fourre-tout «&nbsp;utils&nbsp;»</span></div>
<div class="cmp-r"><span>Nom</span><span>Nom descriptif en kebab-case (<code>security-audit</code>, <code>devops</code>)</span><span>Nom générique (<code>tools</code>, <code>helpers</code>) ou réservé (<code>claude-…</code>, <code>anthropic-…</code>)</span></div>
<div class="cmp-r"><span>Manifeste</span><span><code>description</code> + <code>author</code> renseignés ; <code>version</code> incrémentée à chaque release <b>ou</b> omise</span><span><code>version</code> figée alors que le code change ; manifeste non validé</span></div>
<div class="cmp-r"><span>Documentation</span><span>README à la racine du plugin</span><span>Pas de documentation</span></div>
<div class="cmp-r"><span>Instructions</span><span>Instructions dans des skills</span><span>Instructions dans un <code>CLAUDE.md</code> (ignoré)</span></div>
<div class="cmp-r"><span>État</span><span>État dans <code class="p">${CLAUDE_PLUGIN_DATA}</code></span><span>État dans <code class="p">${CLAUDE_PLUGIN_ROOT}</code> (effacé à la mise à jour)</span></div>
<div class="cmp-r"><span>Hooks</span><span>Hooks rapides, <code>timeout</code> réduit pour un hook qui peut bloquer (défaut 600 s pour un hook <code>command</code>, <a href="https://code.claude.com/docs/en/hooks">hooks</a>)</span><span>Hook lent ou bloquant laissé au délai par défaut</span></div>
</div>
</div>
<h2 id="dans-l-equipe">Notre projet : <code>.claude/</code> ou plugin ?<a class="header-anchor" href="#dans-l-equipe" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · le projet de modernisation</p>
<p>Le projet de modernisation (ce dépôt) <b>n'est pas un plugin</b> : sa configuration vit dans <code>.claude/</code>, et son <code class="p">.claude/settings.json</code> ne déclare aucun plugin (ni <code>enabledPlugins</code>, ni <code>extraKnownMarketplaces</code>). Les faits ci-dessous viennent de <code>.claude/</code> et du <code>CLAUDE.md</code> du projet.</p>
<div class="stt">
<div><b>11</b><span>agents</span></div>
<div><b>12</b><span>skills</span></div>
<div><b>8</b><span>commands</span></div>
<div><b>7</b><span>rules</span></div>
<div><b>0</b><span>plugin déclaré</span></div>
</div>
<dl class="hm-dl">
<dt>Forme</dt><dd><code>.claude/</code> versionné dans le dépôt du projet.</dd>
<dt>Contenu</dt><dd>11 agents, 12 skills, 8 commands, 7 rules.</dd>
<dt>Portée</dt><dd>Un dépôt (legacy, backend et frontend cibles en sous-dossiers).</dd>
<dt>Chemins</dt><dd>Section PATHS du <code>CLAUDE.md</code> (+ chemins réels dans <code>settings.json</code>, le <code>paths:</code> des rules et <code>STACK_DIRS</code> de <code class="p">.claude/scripts/install-stack.sh</code>).</dd>
<dt>Enchaînement</dt><dd>Skill lanceur <code class="p">/mod-migrate-feature</code> : specs → planification → implémentation → conformité.</dd>
<dt>Invocation</dt><dd><code class="w">/mod-migrate-feature &lt;nom&gt;</code>, <code>/dev:commit</code>.</dd>
<dt>Traces</dt><dd><code>.claude/</code> et <code>CLAUDE.md</code> dans le dépôt.</dd>
</dl>
<p><b>Ce qu'il faut y lire</b> : le <code>.claude/</code> convient à un outillage <b>propre à un projet</b> ; un plugin se justifie quand l'outillage sert <b>plusieurs projets et plusieurs dépôts à la fois</b>.</p>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b><code class="p">hooks/hooks.json</code> doit envelopper les événements dans une clé <code>"hooks"</code></b><p>Sinon le fichier ne se charge pas.</p></div>
<div class="pit-i"><b><code>${CLAUDE_PLUGIN_ROOT}</code> change à chaque mise à jour</b><p>L'état va dans <code>${CLAUDE_PLUGIN_DATA}</code>, lui-même supprimé à la désinstallation (sauf <code>--keep-data</code>). En forme shell, mettre <code>"${CLAUDE_PLUGIN_ROOT}"</code> entre guillemets.</p></div>
<div class="pit-i"><b>Une liste blanche <code>strictKnownMarketplaces</code> bloque les plugins placés dans <code>skills/</code></b><p>Ceux créés par <code class="w">claude plugin init</code>, sauf si elle contient <code>{ "source": "skills-dir" }</code>.</p></div>
<div class="pit-i"><b><code>extraKnownMarketplaces</code> d'un projet attend le dialogue de confiance</b><p>Du dossier (voir <a href="#partager-avec-l-equipe">Partager avec l'équipe</a>).</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/plugins-reference">documentation officielle, Plugins reference</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Recopier le même <code>.claude/</code> dans chaque projet<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : choix de conception de l'équipe : un outillage commun à plusieurs projets est empaqueté en plugin, au lieu de copies de <code>.claude/</code> qui divergent d'un projet à l'autre.</p>
<p>Un outillage destiné à plusieurs projets, recopié dans le <code>.claude/</code> de chacun, évolue différemment dans chaque copie.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>projet-a/.claude/skills/analyze-app/   ← corrigé dans ce projet
projet-b/.claude/skills/analyze-app/   ← copie d'origine
projet-c/.claude/skills/analyze-app/   ← modifié localement
→ trois versions divergentes, une trace dans l'historique de chaque dépôt,
  et un outil qui ne peut pas couvrir plusieurs dépôts à la fois</pre><p>Trois versions divergentes, une trace dans l'historique de chaque dépôt, et un outil qui ne peut pas couvrir plusieurs dépôts à la fois.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p><code>mon-plugin/</code>, installé <b>une fois</b> : <code>/mon-plugin:analyze-app</code> identique pour tous les projets, mis à jour à un seul endroit, avec une configuration par workspace stockée hors des dépôts.</p><p>Réserver <code>.claude/</code> à ce qui est propre au projet (conventions, rules, permissions) ; empaqueter en plugin ce qui est commun à plusieurs projets.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Composants rangés dans <code>.claude-plugin/</code> ou au mauvais endroit<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle ; vécu sur ce wiki (erreur trouvée dans cette page : serveurs MCP d'un plugin placés dans <code class="p">mcp/mcp.json</code>).</p>
<p>Claude Code ne cherche les composants qu'à leur emplacement standard : un dossier mal placé n'est pas chargé.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>mon-plugin/
├── .claude-plugin/
│   ├── plugin.json
│   └── skills/          ← ❌ ignoré : seul plugin.json va ici
├── mcp/
│   └── mcp.json         ← ❌ ignoré : les serveurs MCP vont dans .mcp.json à la racine
└── CLAUDE.md            ← ❌ jamais chargé en contexte</pre><p>Skills dans <code>.claude-plugin/</code>, serveurs MCP dans <code class="p">mcp/mcp.json</code>, <code>CLAUDE.md</code> à la racine : rien de tout cela n'est chargé.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>mon-plugin/
├── .claude-plugin/
│   └── plugin.json      ← SEUL fichier de ce dossier
├── skills/&lt;nom&gt;/SKILL.md
├── agents/
├── hooks/hooks.json     ← enveloppé dans { "hooks": … }
└── .mcp.json            ← à la racine</pre><p>Les instructions passent par une skill. <code class="w">claude plugin validate</code> signale un <code>CLAUDE.md</code> à la racine ; tester ensuite avec <code class="w">claude --plugin-dir</code> que chaque composant apparaît bien (<code>/plugin</code>, onglet <b>Errors</b> en cas de problème).</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="plugins-de-reference">Plugins de référence<a class="header-anchor" href="#plugins-de-reference" aria-hidden="true">#</a></h3>
<p>Plutôt que de partir de zéro, lire ou installer des plugins maintenus par Anthropic (dépôt <a href="https://github.com/anthropics/claude-code/tree/main/plugins"><code>anthropics/claude-code/plugins</code></a> et marketplace <code>claude-plugins-official</code>) :</p>
<div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Plugin</span><span>Intérêt</span></div>
<div class="mtx-r"><span><code>feature-dev</code></span><span>Développement de feature en 7 phases, agents <code>code-explorer</code>, <code>code-architect</code>, <code>code-reviewer</code></span></div>
<div class="mtx-r"><span><code>code-review</code></span><span>Review de PR par plusieurs agents spécialisés, avec score de confiance pour filtrer les faux positifs</span></div>
<div class="mtx-r"><span><code>commit-commands</code></span><span>Commandes git (<code>commit</code>, <code>commit-push-pr</code>…) avec injection du contexte et <code>allowed-tools</code> minimaux</span></div>
<div class="mtx-r"><span><code>hookify</code></span><span>Créer des hooks qui empêchent des comportements indésirables, à partir de la conversation ou d'instructions</span></div>
<div class="mtx-r"><span><code>security-guidance</code></span><span>Hook <code>PreToolUse</code> qui avertit des failles potentielles (injection de commande, XSS, <code>eval</code>…) pendant l'édition</span></div>
<div class="mtx-r"><span><code>plugin-dev</code>, <code>skill-creator</code></span><span>Écrire et valider plugins et skills</span></div>
<div class="mtx-r"><span><code>php-lsp</code>, <code>typescript-lsp</code></span><span><b>Intelligence de code</b> (LSP) : diagnostics après chaque édition et navigation par symbole. Binaire requis : <code>intelephense</code> (PHP), <code>typescript-language-server</code> (TS), voir <a href="https://code.claude.com/docs/en/plugins/code-intelligence">Code intelligence</a></span></div>
</div>
<p>Par exemple, l'intelligence de code TypeScript pour le frontend React de ce projet :</p><pre># Ex. pour le frontend React/TS de ce projet
npm install -g typescript-language-server typescript
# puis, en session :
/plugin install typescript-lsp@claude-plugins-official</pre><div class="exm" id="exemple-1-plugin-de-securite">
<div class="exm-h"><span class="exm-n">1</span><div><b>Plugin de sécurité</b><small>skill d'audit, agent de scan, hook de détection de secrets</small></div></div><pre>security-plugin/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── security-audit/
│       ├── SKILL.md
│       └── references/
│           └── owasp-top-10.md
├── agents/
│   └── vulnerability-scanner.md
├── hooks/
│   └── hooks.json          # PreToolUse : détection de secrets
└── scripts/
    └── detect-secrets.sh</pre></div>
<div class="exm" id="exemple-2-plugin-devops">
<div class="exm-h"><span class="exm-n">2</span><div><b>Plugin DevOps</b><small>déploiement, rollback, serveur MCP de monitoring configuré par <code>userConfig</code></small></div></div><pre>devops-plugin/
├── .claude-plugin/
│   └── plugin.json         # userConfig : URL et token du monitoring
├── skills/
│   ├── deploy/
│   │   └── SKILL.md
│   └── rollback/
│       └── SKILL.md
├── agents/
│   └── infra-reviewer.md
└── .mcp.json               # Serveur MCP pour le monitoring</pre></div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Structure</p><ul>
<li><code>.claude-plugin/</code> ne contient que <code>plugin.json</code>, tout le reste à la racine</li>
<li>Chaque skill dans <code class="p">skills/&lt;nom&gt;/SKILL.md</code></li>
<li>Chaque agent dans <code class="p">agents/&lt;nom&gt;.md</code></li>
<li>Hooks dans <code class="p">hooks/hooks.json</code>, enveloppés dans <code>"hooks": { … }</code></li>
<li>MCP dans <code>.mcp.json</code> à la racine</li>
<li>Pas d'instructions dans un <code>CLAUDE.md</code> (non chargé)</li></ul></div>
<div class="chk-g"><p class="chk-h">Qualité</p><ul>
<li>Chaque <code>description</code> dit quoi faire et quand</li>
<li><code>"${CLAUDE_PLUGIN_ROOT}"</code> (entre guillemets) pour les chemins du plugin, <code>${CLAUDE_PLUGIN_DATA}</code> pour l'état</li>
<li>Secrets déclarés en <code>userConfig</code> avec <code class="w">sensitive: true</code></li>
<li>Hooks rapides, <code>timeout</code> adapté pour ceux qui peuvent bloquer</li>
<li>README à la racine</li></ul></div>
<div class="chk-g"><p class="chk-h">Distribution</p><ul>
<li>Plugin réservé à un outillage commun à plusieurs projets ; ce qui est propre au projet reste dans <code>.claude/</code></li>
<li>Testé localement avec <code class="w">claude --plugin-dir ./mon-plugin</code></li>
<li><code class="w">claude plugin validate --strict</code> en CI ; renseigner <code>version</code> ou accepter l'avertissement qu'entraîne son absence</li>
<li><code>version</code> incrémentée à chaque release, ou omise (suivi des commits)</li>
<li>Hooks retirés de <code class="p">.claude/settings.json</code> après conversion (<a href="#convertir-un-claude-en-plugin">pourquoi</a>)</li>
<li>Nom clair, descriptif et non réservé</li>
<li>Partage par le dépôt : <code>extraKnownMarketplaces</code> pris en compte après le dialogue de confiance ; plugin à source externe à installer par chaque contributeur (<a href="#partager-avec-l-equipe">détail</a>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Installation d'un plugin tiers</p><ul>
<li>Section <b>Will install</b> lue, puis <code class="p">hooks/hooks.json</code>, <code>.mcp.json</code> et <code>bin/</code></li>
<li>Auto-update désactivé pour les marketplaces tiers non audités</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/skills')"><b>Skills</b><span>Le composant principal d'un plugin.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/hooks')"><b>Hooks</b><span>À auditer avant d'installer un plugin tiers.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/mcp')"><b>MCP</b><span>À auditer avant d'installer un plugin tiers.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/plugins">Plugins</a> · <a href="https://code.claude.com/docs/en/plugins-reference">Manifeste (plugins reference)</a> · <a href="https://code.claude.com/docs/en/plugins/cli-reference">Commandes <code class="w">claude plugin</code></a> · <a href="https://code.claude.com/docs/en/plugins/org">Gérer les plugins pour une organisation</a> · <a href="https://code.claude.com/docs/en/plugins/create">Créer un plugin</a> · <a href="https://code.claude.com/docs/en/plugins/security">Sécurité des plugins</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 9 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/mcp')"><span>← Précédent</span><b>MCP</b></a>
<a class="nx" :href="withBase('/concepts/commands')"><span>Suivant →</span><b>Commands</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#quand-creer-un-plugin">Quand créer un plugin ?</a>
<a href="#bien-concevoir-un-plugin">Bien concevoir un plugin</a>
<a href="#dans-l-equipe">Notre projet : .claude/ ou plugin ?</a>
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
