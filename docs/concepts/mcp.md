---
layout: page
title: "MCP"
description: "Connecter Claude à des services externes : MCP ou ligne de commande, sécurité, permissions, pièges, erreurs fréquentes et exemples."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Extension</span><span aria-hidden="true">›</span><span>MCP</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/agents')" aria-label="Page précédente : Agents">‹</a><b>10 / 12</b><a class="pg-a" :href="withBase('/concepts/plugins')" aria-label="Page suivante : Plugins">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Extension · 12 minutes · des outils externes pour Claude</span>
<h1 id="top">MCP : Model Context Protocol<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Le protocole qui branche Claude sur des <b>outils et données externes</b> (GitHub, Slack, une base de données…). Cette page dit quand préférer une CLI à un serveur MCP, comment connecter un serveur sans exposer de secret ni d'action destructrice, et pourquoi notre projet de modernisation s'en passe.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>La CLI d'abord</b> : <code>gh</code>, <code>psql</code>, <code>kubectl</code> n'ajoutent aucune liste d'outils. MCP quand il n'y a pas de CLI, pour une auth OAuth ou pour équiper un seul agent.</li>
<li><b>Un serveur est du code de confiance</b> : il tourne avec vos droits, hors du sandbox, et un serveur qui lit du contenu externe peut injecter des instructions.</li>
<li><b>Ni secret en clair, ni <code>allow</code> large</b> : OAuth ou <code>headersHelper</code> pour le token ; lecture en <code>allow</code>, écriture en <code>ask</code>, irréversible en <code>deny</code>.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Protocole standardisé pour connecter Claude à des outils et données externes.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p><code>.mcp.json</code> (projet), <code class="p">~/.claude.json</code> (utilisateur / local), CLI <code class="w">claude mcp add</code>. Les permissions des outils MCP restent dans <a :href="withBase('/concepts/settings')"><code>settings.json</code></a>.</p></div>
<div class="idc-i"><span class="idc-k">Transports</span><p><code>http</code> (recommandé), <a :href="withBase('/reference/glossary#stdio')"><code>stdio</code></a> (processus local lancé par Claude Code), <code>ws</code> (WebSocket), <code>sse</code> (déprécié).</p></div>
<div class="idc-i"><span class="idc-k"><a :href="withBase('/reference/glossary#scope')">Scopes</a></span><p><code>local</code> (défaut), <code>project</code> (<code>.mcp.json</code>, git), <code>user</code> (tous vos projets), plus les serveurs de plugins, les connecteurs claude.ai et les serveurs <a :href="withBase('/reference/glossary#managed')">managed</a>.</p></div>
<div class="idc-i"><span class="idc-k">Sécurité</span><p>Serveurs de confiance uniquement (risque d'<a :href="withBase('/reference/glossary#injection-de-prompt')">injection de prompt</a>), <a :href="withBase('/concepts/settings')">permissions</a> par outil, <a :href="withBase('/reference/glossary#oauth')">OAuth</a> plutôt que tokens.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Le Model Context Protocol est un <b>protocole standardisé open source</b> pour connecter Claude à des services externes via des serveurs. Chaque serveur expose des outils (<code>mcp__&lt;serveur&gt;__&lt;outil&gt;</code>) que Claude découvre et utilise comme s'ils étaient natifs.</p>
<div class="mc-arch">
<div class="mc-cc">
<p class="mc-h">Claude Code</p>
<div class="mc-tl">
<div class="mc-g"><span class="mc-k">Outils natifs</span><div class="mc-ch"><code>Read</code><code>Write</code><code>Edit</code><code>Bash</code><code>Glob</code><code>Grep</code><code>Agent</code></div></div>
<div class="mc-g mc-g-m"><span class="mc-k">Outils MCP, découverts dynamiquement</span><div class="mc-ch"><code>mcp__github__list_prs</code><code>mcp__slack__send_message</code><code>mcp__db__query</code></div></div>
</div>
<div class="mc-sv">
<div><span>serveur</span><b>GitHub</b></div>
<div><span>serveur</span><b>Slack</b></div>
<div><span>serveur</span><b>DBHub</b></div>
</div>
</div>
<div class="mc-ex">
<div><span>GitHub API</span></div>
<div><span>Slack API</span></div>
<div><span>PostgreSQL</span></div>
</div>
</div>
<p>Ajouter un serveur distant, partagé avec l'équipe :</p><pre># Serveur distant, partagé avec l'équipe via .mcp.json ; authentification ensuite dans /mcp
claude mcp add --transport http --scope project notion https://mcp.notion.com/mcp</pre><p><b>Cinq faits changent la façon de choisir et configurer un serveur :</b></p>
<ol class="fct mc-f5">
<li><b>La CLI d'abord.</b><span>La doc officielle recommande <code>gh</code>, <code>aws</code>, <code>psql</code>… quand ils existent : aucune liste d'outils à charger, rien à maintenir.</span></li>
<li><b>Un serveur est du code de confiance.</b><span>Un serveur stdio tourne avec vos droits, hors du <a :href="withBase('/reference/glossary#sandbox')">sandbox</a> et des règles de permission ; un serveur qui lit du contenu externe peut injecter des instructions.</span></li>
<li><b>Le scope par défaut est <code>local</code>.</b><span>Sans <code class="w">--scope project</code>, le serveur n'est ni dans <code>.mcp.json</code> ni partagé.</span></li>
<li><b><a :href="withBase('/reference/glossary#tool-search')">Tool Search</a> est actif par défaut.</b><span>Seuls les noms d'outils sont chargés au démarrage ; Claude charge la définition complète d'un outil quand il en a besoin.</span></li>
<li><b>Les permissions se règlent par outil (<code>mcp__serveur__outil</code>).</b><span>Lecture en <code>allow</code>, écriture en <code>ask</code>, irréversible en <code>deny</code> (<a :href="withBase('/reference/glossary#regles-de-permission')">règles de permission</a>).</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (transports, commandes <code class="w">claude mcp</code>, champs d'un serveur, expansion de variables, scopes et priorité, Tool Search, syntaxe des permissions, OAuth, resources et prompts, limites, managed MCP) : <a href="https://code.claude.com/docs/en/mcp">documentation officielle, MCP</a>.</p>
</div>
<h2 id="mcp-ou-cli">MCP ou CLI ?<a class="header-anchor" href="#mcp-ou-cli" aria-hidden="true">#</a></h2>
<div class="blk">
<p>La documentation officielle recommande <b>la CLI d'abord</b> : <code>gh</code>, <code>aws</code>, <code>gcloud</code>, <code>sentry-cli</code>… sont la façon la plus économe en contexte d'interagir avec un service externe, car elles n'ajoutent aucune liste d'outils (<a href="https://code.claude.com/docs/en/best-practices#use-cli-tools">best practices, Use CLI tools</a> ; <a href="https://code.claude.com/docs/en/costs#reduce-token-usage">costs</a>).</p>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Besoin</span><span>Recommandation</span><span>Pourquoi</span></div>
<div class="mtx-r"><span>PRs, issues GitHub</span><span><i class="w-mm"><code>gh</code></i></span><span>CLI connue de Claude, authentifiée</span></div>
<div class="mtx-r"><span>Requête SQL ponctuelle</span><span><i class="w-mm"><code>psql</code> avec un utilisateur lecture seule</i></span><span>Pas de serveur à maintenir</span></div>
<div class="mtx-r"><span>Cluster Kubernetes</span><span><i class="w-mm"><code>kubectl</code></i></span><span>Idem</span></div>
<div class="mtx-r"><span>Build / tests</span><span><i class="w-mm">Bash</i></span><span>Toujours</span></div>
<div class="mtx-r"><span>Service sans CLI (Notion, Slack…) ou authentifié par OAuth</span><span><i class="w-cm">MCP</i></span><span>Intégration et auth gérées par le serveur</span></div>
<div class="mtx-r"><span>Outils réservés à un seul agent</span><span><a class="w-ctx" :href="withBase('/concepts/agents')">MCP via <code>mcpServers</code> du subagent</a></span><span>Outils absents du contexte principal</span></div>
</div>
<div class="ask"><span class="ask-k">Règle pratique</span><p>Une CLI existe-t-elle, et Claude sait-il s'en servir ?</p></div>
<ol class="ans">
<li><span class="if">Oui</span><span class="then">la <b>CLI</b></span></li>
<li><span class="if">Pas de CLI, auth OAuth nécessaire, ou un jeu d'outils précis à donner à un agent</span><span class="then"><b>MCP</b></span></li>
</ol>
<div class="tips">
<p><b>Peu d'outils, bien ciblés</b></p>
<p>Les jeux d'outils trop larges rendent le choix ambigu (<a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Anthropic Engineering</a>).</p>
</div>
</div>
<h2 id="bien-configurer-ses-serveurs-mcp">Bien configurer ses serveurs MCP<a class="header-anchor" href="#bien-configurer-ses-serveurs-mcp" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="securite-ce-qu-il-faut-savoir-avant-de-connecter-un-serveur">Sécurité : ce qu'il faut savoir avant de connecter un serveur<a class="header-anchor" href="#securite-ce-qu-il-faut-savoir-avant-de-connecter-un-serveur" aria-hidden="true">#</a></h3>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Injection de prompt</b> : un serveur qui récupère du contenu externe (pages web, issues, tickets, e-mails) peut renvoyer des instructions malveillantes que Claude lira comme du contenu de travail. La doc officielle demande de <b>vérifier qu'on fait confiance à chaque serveur avant de le connecter</b> (<a href="https://code.claude.com/docs/en/mcp">MCP</a>, <a href="https://code.claude.com/docs/en/security#protect-against-prompt-injection">prompt injection</a>). Garder les outils d'écriture en <code>ask</code> ou <code>deny</code>.</p>
</div>
<div class="tps">
<div class="tp"><b>Source</b><p>Préférer les connecteurs revus de l'<a href="https://claude.ai/directory">Anthropic Directory</a> (ajoutables avec <code class="w">claude mcp add</code>) et les serveurs officiels des éditeurs.</p></div>
<div class="tp"><b>Dépôt cloné</b><p>Relire son <code>.mcp.json</code> avant d'approuver ses serveurs : un serveur stdio lance une commande avec vos droits. En session interactive, Claude Code demande d'approuver les serveurs projet (après le <a :href="withBase('/reference/glossary#dialogue-de-confiance')">dialogue de confiance</a> du dossier) ; avec <code class="w">claude -p</code>, l'Agent SDK ou une session cloud, ils sont chargés <b>sans confirmation</b>.</p></div>
<div class="tp"><b>CI / scripts</b><p><code class="w">claude -p --strict-mcp-config --mcp-config ci-mcp.json</code> n'utilise que les serveurs passés explicitement ; <code>disabledMcpjsonServers</code> bloque un serveur projet dans tous les modes.</p></div>
<div class="tp"><b>Contexte</b><p><code>/context</code> montre ce qui occupe le contexte ; désactiver dans <code>/mcp</code> les serveurs inutilisés.</p></div>
</div>
<h3 id="serveurs-populaires">Serveurs populaires<a class="header-anchor" href="#serveurs-populaires" aria-hidden="true">#</a></h3>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Serveurs tiers</b> : Anthropic n'a pas vérifié la sécurité de tous les serveurs communautaires. Vérifier la source avant d'installer. Parmi les serveurs de référence <code>@modelcontextprotocol/</code>, seuls certains sont encore maintenus (<code>everything</code>, <code>fetch</code>, <code>filesystem</code>, <code>git</code>, <code>memory</code>, <code>sequentialthinking</code>, <code>time</code>) : <code>server-github</code> et <code>server-postgres</code> sont <b>archivés</b> (plus de correctifs). Préférer le serveur GitHub distant officiel et un serveur base de données maintenu.</p>
</div>
<p>Commandes d'installation (détail dans les <a href="#exemples-prets-a-l-emploi">exemples</a>) :</p>
<div class="mtx mtx-2">
<div class="mtx-r mtx-hd"><span>Serveur</span><span>Où trouver la commande</span></div>
<div class="mtx-r"><span>GitHub</span><span><a href="#exemple-1-github">Exemple 1</a></span></div>
<div class="mtx-r"><span>PostgreSQL</span><span><a href="#exemple-2-postgresql-dbhub">Exemple 2</a></span></div>
<div class="mtx-r"><span>Notion</span><span><a href="#l-essentiel-en-2-minutes">L'essentiel</a></span></div>
<div class="mtx-r"><span>Sentry</span><span>De la même façon : <code class="w">claude mcp add --transport http sentry https://mcp.sentry.dev/mcp</code></span></div>
</div>
<p class="src-note">Voir aussi le <a href="https://github.com/modelcontextprotocol/servers">dépôt des serveurs de référence</a> et ses liens vers les registres de serveurs.</p>
</div>
<h2 id="dans-le-projet-de-modernisation">Dans le projet de modernisation<a class="header-anchor" href="#dans-le-projet-de-modernisation" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · aucun serveur MCP</p>
<div class="stt">
<div><b>0</b><span>serveur MCP</span></div>
<div><b>0</b><span>fichier <code>.mcp.json</code></span></div>
<div><b>0</b><span>règle <code>mcp__…</code> dans <code>settings.json</code></span></div>
<div><b>0 / 11</b><span>agents avec <code>mcpServers</code></span></div>
<div><b>3</b><span>accès externes, tous par CLI</span></div>
</div>
<p>Le projet de modernisation <b>n'utilise aucun serveur MCP</b> : pas de <code>.mcp.json</code>, aucune règle <code>mcp__…</code> dans <code class="p">.claude/settings.json</code>, aucun <code>mcpServers</code> dans ses 11 agents. Ses accès externes passent par des CLI pré-autorisées :</p>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Besoin</span><span>Ce que fait le projet</span><span>Alternative MCP possible</span></div>
<div class="mtx-r"><span>Commandes backend (PHP, Composer, tests, base PostgreSQL du conteneur)</span><span><code>allow</code> ciblé sur <code class="w">docker compose exec -T app</code> (<code class="w">php bin/phpunit</code>, <code>phpcs</code>/<code>phpcbf</code>, une liste de <code class="w">php bin/console</code>) ; les requêtes SQL directes (<code>doctrine:query:sql</code>, <code>dbal:run-sql</code>) restent en <code>ask</code></span><span>Serveur base de données réservé à un agent (<a href="#exemple-5-base-de-donnees-reservee-a-un-subagent">exemple 5</a>)</span></div>
<div class="mtx-r"><span>Git</span><span><code class="w">allow: Bash(git add *)</code> ; <code>ask</code> sur <code>commit</code> et <code>push</code> ; <code class="w">git status</code>, <code class="w">git diff</code>, <code class="w">git log</code> pré-approuvés par l'<code>allowed-tools</code> de la command <code>/dev:commit</code></span><span>Serveur GitHub distant (<a href="#exemple-1-github">exemple 1</a>)</span></div>
<div class="mtx-r"><span>Frontend</span><span><code class="w">allow: Bash(npm ci *)</code>, <code class="w">npm test *</code>, <code class="w">npm run</code> limité à <code>lint</code>, <code>typecheck</code>, <code>format</code>, <code>format:check</code>, <code>test*</code>, <code>build</code>, <code>docs:build</code></span><span>(aucune)</span></div>
</div>
<p>C'est l'application directe de la règle « CLI d'abord » : tout ce dont le pipeline a besoin a une CLI, déjà encadrée par les permissions Bash.</p>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b><code>type</code> est obligatoire dès qu'il y a une <code>url</code></b><p>Sans lui, l'entrée est lue comme stdio et ignorée.</p></div>
<div class="pit-i"><b>Les credentials de Claude Code (<code>ANTHROPIC_API_KEY</code>…) sont lus comme vides</b><p>Dans <code>url</code>/<code>headers</code> d'un serveur distant, même via <code>${VAR}</code>.</p></div>
<div class="pit-i"><b><code>mcp__*</code> en <code>allow</code> est ignoré</b><p>Avec un avertissement ; il ne fonctionne qu'en <code>deny</code>/<code>ask</code>. La forme <code>MCP(...)</code> n'existe pas.</p></div>
<div class="pit-i"><b>Un même serveur défini à plusieurs scopes n'est pas fusionné</b><p>L'entrée gagnante (local &gt; project &gt; user &gt; plugin &gt; connecteurs) est utilisée entière.</p></div>
<div class="pit-i"><b>Un gros résultat d'outil est sauvé dans un fichier</b><p>Claude ne reçoit que son chemin, dans deux cas : au-delà de 25 000 tokens (seuil relevable avec <code>MAX_MCP_OUTPUT_TOKENS</code>), et dès qu'un résultat texte dépasse 50 000 caractères, quel que soit son nombre de tokens (seuil que <code>MAX_MCP_OUTPUT_TOKENS</code> ne change pas ; seul le serveur peut le relever pour un outil).</p></div>
<div class="pit-i"><b><code>tools:</code> dans un subagent est une liste d'autorisation</b><p>Un agent limité à <code class="w">tools: Read</code> n'a accès à aucun outil MCP. Soit y lister les outils MCP voulus (<code>mcp__db__search_objects</code>…), soit utiliser <code>disallowedTools</code> pour ne retirer que les outils interdits (<a href="https://code.claude.com/docs/en/sub-agents">sub-agents</a>).</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/mcp">documentation officielle, MCP</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Token hardcodé<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale ; ordre OAuth → <code>headersHelper</code> → variables tiré de la documentation officielle.</p>
<p>Inscrire un token en clair dans un fichier de configuration expose les credentials dans l'historique git.</p>
<div class="wrn-ps mc-1">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>// ❌ — Token en clair dans le fichier
{ "headers": { "Authorization": "Bearer ghp_abc123..." } }</pre><p>Le token est visible dans le dépôt git et dans tous ses clones.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution, par ordre de préférence</span>
<p><b>1. OAuth</b> si le serveur le supporte : aucun token à stocker (<code>/mcp</code> ou <code class="w">claude mcp login &lt;nom&gt;</code>).</p>
<p><b>2. <a :href="withBase('/reference/glossary#headershelper')"><code>headersHelper</code></a></b> : une commande lit le token dans un gestionnaire de secrets à chaque connexion (<a href="https://code.claude.com/docs/en/mcp#use-dynamic-headers-for-custom-authentication">dynamic headers</a>).</p><pre>{ "type": "http", "url": "https://mcp.example.com/mcp", "headersHelper": "/opt/bin/mcp-headers.sh" }</pre><pre>#!/bin/bash
# /opt/bin/mcp-headers.sh — imprime les headers en JSON (exemple avec pass)
jq -nc --arg t "$(pass show mcp/example)" '{Authorization: ("Bearer " + $t)}'</pre><p><b>3. À défaut, <code>${VAR}</code></b> dans <code>.mcp.json</code>, la variable étant injectée par un gestionnaire de secrets, pas écrite en clair dans <code>.bashrc</code>.</p>
</div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Pas de deny pour les actions destructrices<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale, appuyée sur la syntaxe officielle des permissions MCP.</p>
<p>Un <code>allow</code> qui couvre tous les outils d'un serveur (<code>mcp__github__*</code>) auto-approuve aussi ses écritures et ses actions irréversibles (merge, suppression).</p>
<div class="wrn-ps mc-1">
<div class="wrn-s"><span class="wrn-k">Solution</span><p><code>allow</code> limité à des outils de lecture précis, écritures en <code>ask</code>, actions irréversibles en <code>deny</code> (voir l'<a href="#exemple-3-permissions-granulaires">exemple 3</a>). Problème et solution détaillés : <a :href="withBase('/concepts/settings#warn-004')">Settings, WARN-004</a>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Serveur de source inconnue<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (vérifier la confiance accordée à chaque serveur).</p>
<p>Un serveur stdio s'exécute avec vos droits utilisateur ; un serveur distant voit tout ce que Claude lui envoie.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><p><b>Ne jamais</b> installer un serveur non vérifié.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p>Privilégier les serveurs HTTP officiels des éditeurs et les serveurs de référence encore maintenus (pas les packages archivés).</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Token expiré<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale (diagnostic avec les commandes officielles).</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Symptôme</span><p>Erreur vague ou résultat vide.</p></div>
<div class="wrn-s"><span class="wrn-k">Diagnostic</span>
<p><b>1.</b> <code class="w">claude mcp list</code> / <code class="w">claude mcp get &lt;nom&gt;</code> : statut et détail de l'échec (code HTTP, ex. 401).</p>
<p><b>2.</b> Variable <code>${VAR}</code> définie ? (une variable manquante est signalée dans <code class="w">claude mcp list</code>)</p>
<p><b>3.</b> <code>/mcp</code> → <b>Re-authenticate</b> pour un serveur OAuth, ou <code class="w">claude mcp login &lt;nom&gt;</code>.</p>
<p><b>4.</b> Régénérer le token si nécessaire (et le mettre à jour là où le lit le <code>headersHelper</code>).</p>
</div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Oublier --scope pour le partage équipe<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (le scope par défaut est <code>local</code>).</p>
<p>Sans le flag <code class="w">--scope project</code>, le serveur MCP reste local et invisible pour les autres membres de l'équipe.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Scope local par défaut, invisible pour l'équipe
claude mcp add --transport http api https://mcp.example.com</pre><p>Le serveur est enregistré dans <code class="p">~/.claude.json</code> et n'est pas partagé via git.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Scope project, .mcp.json dans git
claude mcp add --transport http --scope project api https://mcp.example.com</pre><p>Le serveur est écrit dans <code>.mcp.json</code> à la racine du projet, versionné avec le code.</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm" id="exemple-1-github">
<div class="exm-h"><span class="exm-n">1</span><div><b>GitHub</b><small>serveur distant officiel, token lu à chaque connexion</small></div></div>
<p>Serveur distant officiel de GitHub, authentifié par un token d'accès personnel (fine-grained) envoyé en header.</p>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b><code class="w">--header "Authorization: Bearer $GITHUB_PAT"</code> écrit le token en clair</b>. C'est la forme montrée par la doc officielle, mais le shell remplace <code>$GITHUB_PAT</code> <b>avant</b> que Claude Code ne voie la commande : le token est enregistré en clair dans <code class="p">~/.claude.json</code>, exactement ce que <a href="#warn-001">WARN-001</a> cherche à éviter. Préférer OAuth (<code>/mcp</code>) quand le serveur le propose, sinon un <code>headersHelper</code> qui lit le token à chaque connexion :</p>
</div><pre>claude mcp add-json github '{"type":"http","url":"https://api.githubcopilot.com/mcp/","headersHelper":"$HOME/bin/github-mcp-headers.sh"}'</pre><pre>#!/bin/bash
# ~/bin/github-mcp-headers.sh — lit le token dans le gestionnaire de secrets (ici pass)
jq -nc --arg t "$(pass show github/mcp-pat)" '{Authorization: ("Bearer " + $t)}'</pre><p>Les guillemets simples empêchent le shell de remplacer <code>$HOME</code> à l'ajout ; Claude Code lance le <code>headersHelper</code> dans un shell à chaque connexion. Vérifier avec <code>/mcp</code> que le serveur est <code>connected</code> (un mauvais token apparaît en <code>failed</code> avec le code HTTP, ex. 401).</p><pre>Utilisateur : « Quelles PR sont ouvertes ? »
Claude → ToolSearch("github")
Claude → mcp__github__&lt;outil de listing des PR&gt;({ state: "open" })
Claude : « 3 PR ouvertes : #42, #43, #44 »</pre></div>
<div class="exm" id="exemple-2-postgresql-dbhub">
<div class="exm-h"><span class="exm-n">2</span><div><b>PostgreSQL (DBHub)</b><small>serveur stdio local, utilisateur en lecture seule</small></div></div>
<p><a href="https://github.com/bytebase/dbhub">DBHub</a> (<code>@bytebase/dbhub</code>) connecte Claude à une base relationnelle via une chaîne de connexion. Utiliser un utilisateur <b>en lecture seule</b> :</p><pre>claude mcp add --transport stdio db -- npx -y @bytebase/dbhub \
  --dsn "postgresql://readonly:pass@prod.db.com:5432/analytics"</pre><p>Comme le token de l'exemple 1, la chaîne de connexion, mot de passe compris, est enregistrée telle quelle dans <code class="p">~/.claude.json</code> : pour l'en sortir, la passer par la variable <code>DSN</code> (<a href="#exemple-5-base-de-donnees-reservee-a-un-subagent">exemple 5</a>).</p><pre>Utilisateur : « Quel est le chiffre d'affaires ce mois ? »
Claude → mcp__db__query({ sql: "SELECT SUM(amount)..." })</pre></div>
<div class="exm" id="exemple-3-permissions-granulaires">
<div class="exm-h"><span class="exm-n">3</span><div><b>Permissions granulaires</b><small>lecture en <code>allow</code>, écriture en <code>ask</code>, irréversible en <code>deny</code></small></div></div><pre>{
  "permissions": {
    "allow": [
      "mcp__github__get_issue",
      "mcp__db__search_objects"
    ],
    "ask": [
      "mcp__db__execute_sql"
    ],
    "deny": [
      "mcp__github__merge_pull_request"
    ]
  }
}</pre><p><code>search_objects</code> et <code>execute_sql</code> sont les deux outils exposés par DBHub ; vérifier les noms réels dans <code>/mcp</code>.</p>
</div>
<div class="exm" id="exemple-4-serveur-projet-partage-mcp-json">
<div class="exm-h"><span class="exm-n">4</span><div><b>Serveur projet partagé (<code>.mcp.json</code>)</b><small>versionné avec le code, URL et clé en variables</small></div></div><pre>{
  "mcpServers": {
    "api-server": {
      "type": "http",
      "url": "${API_BASE_URL:-https://api.example.com}/mcp",
      "headers": {
        "Authorization": "Bearer ${API_KEY}"
      }
    }
  }
}</pre></div>
<div class="exm" id="exemple-5-base-de-donnees-reservee-a-un-subagent">
<div class="exm-h"><span class="exm-n">5</span><div><b>Base de données réservée à un subagent</b><small>outils absents du contexte principal</small></div></div>
<div class="tps">
<div class="tp"><b>Serveur défini dans l'agent</b><p><code>mcpServers</code> inline : il se connecte au démarrage du subagent, se déconnecte à la fin, et ses outils n'occupent pas le contexte principal (<a href="https://code.claude.com/docs/en/sub-agents#scope-mcp-servers-to-a-subagent">sub-agents, Scope MCP servers</a>).</p></div>
<div class="tp"><b>Chaîne de connexion</b><p>DBHub la lit dans la variable d'environnement <code>DSN</code> (<a href="https://dbhub.ai/config/command-line">doc DBHub</a>). La définir dans l'environnement du shell qui lance Claude Code (le serveur stdio en hérite), de préférence injectée par un gestionnaire de secrets plutôt qu'écrite dans <code>.bashrc</code> ou dans le fichier de l'agent.</p></div>
<div class="tp"><b>Lecture seule</b><p><code>DSN</code> doit pointer vers un utilisateur PostgreSQL <b>en lecture seule</b> : c'est la base qui garantit l'absence d'écriture.</p></div>
<div class="tp"><b><code>disallowedTools</code> plutôt que <code>tools</code></b><p>Voir <a href="#pieges-a-connaitre">Pièges à connaître</a>.</p></div>
</div><pre>---
name: db-analyst
description: Répond aux questions sur les données via des requêtes SELECT en lecture seule.
disallowedTools: Write, Edit, Bash
mcpServers:
  - db:
      type: stdio
      command: npx
      args: ["-y", "@bytebase/dbhub"]
---
<span></span>
Explore le schéma avec search_objects avant d'écrire une requête.
Retourne la requête utilisée et un résumé du résultat, pas les lignes brutes.</pre></div>
</div>
<h2 id="architecture-de-securite">Architecture de sécurité<a class="header-anchor" href="#architecture-de-securite" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Cinq couches de protection, chacune avec son mécanisme :</p>
<div class="ladder">
<div class="ld"><span class="ld-n">Choix des serveurs</span><span class="ld-w">Sources de confiance</span><span class="ld-s">contre l'injection de prompt</span><span class="bdg">couche 1</span></div>
<div class="ld"><span class="ld-n">Secrets hors des fichiers</span><span class="ld-w">OAuth, <code>headersHelper</code>, variables</span><span class="ld-s"></span><span class="bdg">couche 2</span></div>
<div class="ld"><span class="ld-n">Permissions</span><span class="ld-w"><code>allow</code> / <code>ask</code> / <code>deny</code> : contrôle d'accès par outil</span><span class="ld-s"></span><span class="bdg">couche 3</span></div>
<div class="ld"><span class="ld-n">Approbation</span><span class="ld-w">Dialogue de confiance sur les serveurs de <code>.mcp.json</code></span><span class="ld-s">absent en <code>-p</code> et avec le SDK</span><span class="bdg">couche 4</span></div>
<div class="ld"><span class="ld-n">Managed MCP</span><span class="ld-w">Contrôle organisationnel</span><span class="ld-s">enterprise</span><span class="bdg">couche 5</span></div>
</div>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p>Le fait que chaque serveur tourne dans son propre processus n'est <b>pas</b> une barrière de sécurité : un serveur stdio s'exécute avec vos droits utilisateur, hors du sandbox et des règles de permission (qui ne portent que sur les appels d'outils de Claude).</p>
</div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Installation</p><ul>
<li>Choisir le bon transport (<code>http</code> pour distant, <code>stdio</code> pour local, <code>ws</code> si le serveur pousse des événements) ; <code>type</code> renseigné dès qu'il y a une <code>url</code></li>
<li>Choisir le bon scope (<code>project</code>, soit <code>.mcp.json</code> dans git, si partage équipe ; <code>local</code> sinon)</li>
<li>Tester la connexion : <code>/mcp</code> dans Claude Code</li></ul></div>
<div class="chk-g"><p class="chk-h">Sécurité</p><ul>
<li>OAuth, puis <code>headersHelper</code>, sinon <code>${VARIABLE}</code> (jamais de token en clair)</li>
<li><code>allow</code> limité aux outils de lecture ; écritures en <code>ask</code>, actions irréversibles en <code>deny</code></li>
<li>Serveurs de confiance, de sources vérifiées (serveurs HTTP officiels, serveurs de référence maintenus, pas de packages archivés ; risque d'injection de prompt) ; <code>.mcp.json</code> d'un dépôt cloné relu avant approbation</li></ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>CLI d'abord (<code>gh</code>, <code>psql</code>, <code>kubectl</code>) ; MCP quand il apporte quelque chose</li>
<li><code>/context</code> pour mesurer le coût ; serveurs inutilisés désactivés dans <code>/mcp</code></li>
<li><code>--strict-mcp-config</code> en CI</li>
<li><code>MAX_MCP_OUTPUT_TOKENS</code> si gros résultats attendus ; <code>timeout</code> par serveur pour les outils longs</li>
<li>Serveurs lourds réservés à un subagent via <code>mcpServers</code> plutôt que dans <code>.mcp.json</code></li>
<li>Subagent avec <code>tools:</code> : outils MCP voulus listés, ou <code>disallowedTools</code> à la place</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/agents')"><b>Agents</b><span>Réserver un serveur à un subagent avec <code>mcpServers</code>.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/hooks')"><b>Hooks</b><span>Contrôler les appels d'outils MCP avec un matcher <code>mcp__&lt;serveur&gt;__.*</code>.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/settings')"><b>Settings</b><span>Où vivent les permissions <code>mcp__…</code>.</span></a>
<a class="rf" href="https://modelcontextprotocol.io"><b>Model Context Protocol</b><span>Le site du protocole.</span></a>
<a class="rf" href="https://github.com/modelcontextprotocol/servers"><b>Serveurs MCP, GitHub</b><span>Serveurs de référence et liens vers les registres.</span></a>
<a class="rf" href="https://modelcontextprotocol.io/quickstart/server"><b>MCP SDK, Build your own</b><span>Écrire son propre serveur.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/mcp">MCP</a> · <a href="https://code.claude.com/docs/en/hooks">référence des hooks</a> (type de hook <code>mcp_tool</code> et événements <code>Elicitation</code>). Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/agents')"><span>← Précédent</span><b>Agents</b></a>
<a class="nx" :href="withBase('/concepts/plugins')"><span>Suivant →</span><b>Plugins</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#mcp-ou-cli">MCP ou CLI ?</a>
<a href="#bien-configurer-ses-serveurs-mcp">Bien configurer ses serveurs MCP</a>
<a href="#dans-le-projet-de-modernisation">Dans le projet de modernisation</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter</a>
<a href="#exemples-prets-a-l-emploi">Exemples prêts à l'emploi</a>
<a href="#architecture-de-securite">Architecture de sécurité</a>
<a href="#avant-de-mettre-en-service">Avant de mettre en service</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
