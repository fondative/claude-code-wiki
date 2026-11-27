---
layout: page
title: "Règles d'or"
description: "Les règles d'or de la configuration de Claude Code, chacune en une ligne avec sa section de référence, puis la checklist complète de mise en service de chaque brique."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/guide/getting-started')">Bonnes pratiques</a><span aria-hidden="true">›</span><span>Règles d&#x27;or</span></p><span class="pg"><a class="pg-a" :href="withBase('/guide/getting-started')" aria-label="Page précédente : Démarrage rapide">‹</a><b>2 / 3</b><a class="pg-a" :href="withBase('/guide/warns')" aria-label="Page suivante : Catalogue des pièges">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Bonnes pratiques · 12 minutes · 24 règles et la checklist de chaque brique</span>
<h1 id="top">Règles d'or<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Les règles d'or du wiki réunies en une page : <b>chacune tient en une ligne</b> et renvoie à la section qui l'explique, avec, quand c'est utile, ce que fait le projet de modernisation (« Chez nous »). Suit la <a href="#la-checklist-complete">checklist complète</a> de mise en service de chaque brique. Les erreurs à éviter sont rassemblées dans le <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Une information, un seul endroit</b> : un <code>CLAUDE.md</code> court, le détail dans les skills et les rules à <code>paths</code>.</li>
<li><b>Ce qui doit être impossible se configure</b> : un <code>deny</code>, un hook ou le sandbox, pas une consigne.</li>
<li><b>Vérifier chaque étape, commiter chaque état qui fonctionne</b> : seul git annule tout.</li>
</ol>
</div>
</header>
<h2 id="les-regles-d-or">Les règles d'or<a class="header-anchor" href="#les-regles-d-or" aria-hidden="true">#</a></h2>
<div class="blk">
<p>24 règles en quatre familles. Chaque carte donne la règle, la section qui l'explique et, avec le badge <span class="hm-t">Chez nous</span>, son application dans le projet de modernisation.</p>
<div class="dlm">
<a class="dl" href="#contexte-claude-md-rules-skills" style="--fc:#003CBE"><span class="dl-n">6</span><b>Contexte</b><span>CLAUDE.md, rules, skills · règles 1 à 6</span></a>
<a class="dl" href="#controle-settings-hooks" style="--fc:#C81E5B"><span class="dl-n">7</span><b>Contrôle</b><span>Settings, hooks · règles 7 à 13</span></a>
<a class="dl" href="#agents-et-pipeline" style="--fc:#00287F"><span class="dl-n">8</span><b>Agents et pipeline</b><span>Délégation, enchaînement, relecture · règles 14 à 21</span></a>
<a class="dl" href="#maintenance" style="--fc:#475569"><span class="dl-n">3</span><b>Maintenance</b><span>Commandes, renommages, outils tiers · règles 22 à 24</span></a>
</div>
<section class="go-fam" style="--fc:#003CBE">
<div class="go-fh"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg></span><div><span class="fam-t">Famille 1 · règles 1 à 6</span><h3 id="contexte-claude-md-rules-skills">Contexte : CLAUDE.md, rules, skills<a class="header-anchor" href="#contexte-claude-md-rules-skills" aria-hidden="true">#</a></h3><small>Ce que Claude lit : où ranger chaque information.</small></div></div>
<ol class="go-rl">
<li class="go-r"><span class="go-n">1</span><div class="go-b">
<p class="go-t">Garder <code>CLAUDE.md</code> sous 200 lignes ; le reste en <a :href="withBase('/reference/glossary#rule')">rules</a> à <code>paths</code> ou en <a :href="withBase('/reference/glossary#skill')">skills</a>.</p>
<p class="go-x">Les imports <code>@</code> n'allègent rien.</p>
<p class="go-to"><a :href="withBase('/concepts/claude-md#warn-001')">CLAUDE.md · WARN-001</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>82 lignes, conventions dans les skills <code>sym-*</code> et <code>front-*</code>.</p></div></li>
<li class="go-r"><span class="go-n">2</span><div class="go-b">
<p class="go-t">Écrire des consignes courtes, concrètes et vérifiables ; couper toute ligne dont l'absence ne ferait pas faire d'erreur.</p>
<p class="go-to"><a :href="withBase('/concepts/claude-md#bien-ecrire-ses-instructions')">Bien écrire ses instructions</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>une ligne suffit pour Docker : « Toutes les commandes backend via Docker Compose : <code class="p">cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;commande&gt; 2&gt;&amp;1</code> (sans <code class="w">| cat</code>, pour garder le code de sortie) ».</p></div></li>
<li class="go-r"><span class="go-n">3</span><div class="go-b">
<p class="go-t">Centraliser les chemins dans <code>CLAUDE.md</code>, ne jamais les écrire en dur dans les <a :href="withBase('/reference/glossary#agent')">agents</a>.</p>
<p class="go-to"><a :href="withBase('/concepts/claude-md#warn-002')">CLAUDE.md · WARN-002</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>table PATHS de 11 alias marquée « SOURCE UNIQUE DE VERITE ».</p></div></li>
<li class="go-r"><span class="go-n">4</span><div class="go-b">
<p class="go-t">Une information à un seul endroit : la convention dans une skill, la rule se contente d'y renvoyer.</p>
<p class="go-to"><a :href="withBase('/concepts/skills#warn-004')">Skills · WARN-004</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>la rule <code>symfony-api</code> charge <code>sym-api-conventions</code> (et <code>sym-testing-conventions</code>) et ne garde que 4 rappels.</p></div></li>
<li class="go-r"><span class="go-n">5</span><div class="go-b">
<p class="go-t">Une rule par sujet, courte et liée à une zone du code par <code>paths</code>.</p>
<p class="go-to"><a :href="withBase('/concepts/rules#warn-003')">Rules · WARN-003</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>repère « moins de 30 lignes » recommandé par ce wiki (pas une limite de Claude Code) ; 7 rules, la plus longue fait 15 lignes.</p></div></li>
<li class="go-r"><span class="go-n">6</span><div class="go-b">
<p class="go-t">Une description de skill dit quoi <b>et</b> quand.</p>
<p class="go-x">Sans le « quand », la skill ne se déclenche pas seule.</p>
<p class="go-to"><a :href="withBase('/concepts/skills#warn-002')">Skills · WARN-002</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>sym-api-conventions</code> : « Conventions de developpement backend Symfony 7.4. […] Charger pour tout travail sur l'API REST backend. »</p></div></li>
</ol>
</section>
<section class="go-fam" style="--fc:#C81E5B">
<div class="go-fh"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg></span><div><span class="fam-t">Famille 2 · règles 7 à 13</span><h3 id="controle-settings-hooks">Contrôle : settings, hooks<a class="header-anchor" href="#controle-settings-hooks" aria-hidden="true">#</a></h3><small>Ce que Claude Code applique, quoi que décide le modèle.</small></div></div>
<ol class="go-rl">
<li class="go-r"><span class="go-n">7</span><div class="go-b">
<p class="go-t">Interdire par la configuration, pas par la consigne.</p>
<p class="go-x">Une rule explique, seul un <a :href="withBase('/reference/glossary#regles-de-permission')"><code>deny</code></a> ou un <a :href="withBase('/reference/glossary#hook')">hook</a> empêche.</p>
<p class="go-to"><a :href="withBase('/concepts/which-mechanism#consigne-ou-blocage')">Consigne ou blocage ?</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>rule <code>legacy-readonly</code> doublée de <code class="w">deny Edit(/php-legacy/**)</code>.</p></div></li>
<li class="go-r"><span class="go-n">8</span><div class="go-b">
<p class="go-t">Écrire les règles de chemin en <code>Edit(…)</code> et <code>Read(…)</code> avec <code>**</code>, jamais en <code>Write(…)</code>, qui est ignorée.</p>
<p class="go-to"><a :href="withBase('/concepts/settings#warn-006')">Settings · WARN-006</a></p></div></li>
<li class="go-r"><span class="go-n">9</span><div class="go-b">
<p class="go-t"><code>allow</code> précis, <code>ask</code> pour les actions à impact, <code>deny</code> pour les secrets et ce qui ne doit jamais changer.</p>
<p class="go-to"><a :href="withBase('/concepts/settings#quoi-mettre-dans-allow-vs-ask-vs-deny')">Quoi mettre dans allow vs ask vs deny</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code class="w">git commit</code> et <code class="w">git push</code> en <code>ask</code>, <code>.env*</code> en <code>deny</code> lecture et écriture.</p></div></li>
<li class="go-r"><span class="go-n">10</span><div class="go-b">
<p class="go-t">Ne pas prendre un <code>deny</code> Bash pour une frontière : contre les commandes destructrices, ajouter un hook ou le <a :href="withBase('/reference/glossary#sandbox')">sandbox</a>.</p>
<p class="go-to"><a :href="withBase('/concepts/hooks#couches-de-securite')">Hooks · couches de sécurité</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code class="w">deny Bash(rm -rf *)</code> ne bloque que cette forme exacte ; le hook <code>block-rm.sh</code> refuse les autres (<code class="w">rm -r</code>, <code class="w">git rm -r</code> sans <code>--cached</code>, <code class="w">find -delete</code>).</p></div></li>
<li class="go-r"><span class="go-n">11</span><div class="go-b">
<p class="go-t">Ne pas sortir <code class="w">docker compose *</code> du sandbox : limiter <code>excludedCommands</code> à la forme exacte utilisée.</p>
<p class="go-x">Une commande exclue tourne avec tous vos droits, et Claude peut modifier le fichier compose avant de le lancer.</p>
<p class="go-to"><a :href="withBase('/concepts/settings#warn-008')">Settings · WARN-008</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>sandbox non activé ; s'il l'est, n'exclure que <code class="w">docker compose exec -T app *</code>.</p></div></li>
<li class="go-r"><span class="go-n">12</span><div class="go-b">
<p class="go-t">Tester un hook sur des cas qui doivent passer, pas seulement sur ceux qu'il doit bloquer.</p>
<p class="go-to"><a :href="withBase('/concepts/hooks#warn-006')">Hooks · WARN-006</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>un hook publié dans ce wiki bloquait <code class="w">docker compose exec -T app sh -c …</code>, la forme même des commandes backend.</p></div></li>
<li class="go-r"><span class="go-n">13</span><div class="go-b">
<p class="go-t">En CI, choisir explicitement entre <a :href="withBase('/reference/glossary#bare')"><code>--bare</code></a> et la configuration du dépôt.</p>
<p class="go-x"><code>--bare</code> ne charge ni <code>CLAUDE.md</code>, ni agents, ni skills ; sans lui, hooks et serveurs <a :href="withBase('/reference/glossary#mcp')">MCP</a> du dépôt s'exécutent sans <a :href="withBase('/reference/glossary#dialogue-de-confiance')">dialogue de confiance</a>.</p>
<p class="go-to"><a :href="withBase('/concepts/hooks#warn-008')">Hooks · WARN-008</a></p></div></li>
</ol>
</section>
<section class="go-fam" style="--fc:#00287F">
<div class="go-fh"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="18" height="12" rx="2"></rect><path d="M12 8V4"></path><circle cx="12" cy="3" r="1"></circle><path d="M9 13v2M15 13v2"></path></svg></span><div><span class="fam-t">Famille 3 · règles 14 à 21</span><h3 id="agents-et-pipeline">Agents et pipeline<a class="header-anchor" href="#agents-et-pipeline" aria-hidden="true">#</a></h3><small>Déléguer, enchaîner les étapes, faire relire, pouvoir revenir en arrière.</small></div></div>
<ol class="go-rl">
<li class="go-r"><span class="go-n">14</span><div class="go-b">
<p class="go-t">Une responsabilité par agent, et seulement les outils dont il a besoin.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#warn-001')">Agents · WARN-001</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>legacy-technical-analyzer</code> et <code>legacy-functional-analyzer</code> n'ont pas <code>Edit</code>, seulement <code>Write</code> pour leur sortie.</p></div></li>
<li class="go-r"><span class="go-n">15</span><div class="go-b">
<p class="go-t">Choisir le modèle selon la tâche (Sonnet par défaut, Opus pour l'analyse profonde, Haiku pour le diagnostic) et baisser l'<code>effort</code> avant de changer de modèle.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#quel-modele-choisir')">Quel modèle choisir ?</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>7 agents Sonnet, 2 Opus, 2 Haiku.</p></div></li>
<li class="go-r"><span class="go-n">16</span><div class="go-b">
<p class="go-t">Écrire un plan validé dans la spec ou dans le message de délégation : un agent ne voit pas la conversation.</p>
<p class="go-x">Ce qui a été décidé en discutant est perdu s'il n'est pas transmis.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#pieges-a-connaitre')">Agents · pièges à connaître</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>les planners lisent la spec de <code class="p">output/features/</code>, les <a :href="withBase('/reference/glossary#executor')">executors</a> les tâches planifiées (<code class="p">output/analysis/</code>) et la spec OpenAPI, pas l'échange qui les a produites.</p></div></li>
<li class="go-r"><span class="go-n">17</span><div class="go-b">
<p class="go-t">Vérifier la sortie d'une étape avant de lancer la suivante.</p>
<p class="go-x">Sinon l'agent suivant tourne à vide.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#warn-004')">Agents · WARN-004</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>/mod-analyze-legacy</code> place un checkpoint après chaque étape.</p></div></li>
<li class="go-r"><span class="go-n">18</span><div class="go-b">
<p class="go-t">Un seul écrivain par fichier quand des agents tournent en parallèle ; l'<a :href="withBase('/reference/glossary#orchestrateur')">orchestrateur</a> met à jour les fichiers partagés.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#warn-005')">Agents parallèles qui écrivent le même fichier</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>les <code>legacy-feature-analyzer</code> tournent en MODE BATCH, <code>0-index.md</code> est mis à jour une seule fois, à la fin.</p></div></li>
<li class="go-r"><span class="go-n">19</span><div class="go-b">
<p class="go-t">Dimensionner <code>maxTurns</code> (fichiers à lire + fichiers à écrire + 10) et le vérifier sur un vrai lancement.</p>
<p class="go-x">Une sortie coupée n'affiche pas d'erreur : le résultat est seulement marqué partiel, à reprendre par SendMessage.</p>
<p class="go-to"><a :href="withBase('/concepts/agents#warn-006')">Agents · WARN-006</a></p></div></li>
<li class="go-r"><span class="go-n">20</span><div class="go-b">
<p class="go-t">Faire relire dans un contexte neuf, contre la spec et avec les tests exécutés, plutôt que demander « ce qui manque ».</p>
<p class="go-to"><a :href="withBase('/concepts/agents#llm-as-judge-relecture-en-contexte-neuf')">Agents · relecture en contexte neuf</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>conformity-reporter</code> valide à partir de 80/100 et crée un rapport V2, V3… au lieu d'écraser le précédent.</p></div></li>
<li class="go-r"><span class="go-n">21</span><div class="go-b">
<p class="go-t">Commiter chaque état qui fonctionne.</p>
<p class="go-x"><code>/rewind</code> (<kbd>Esc</kbd> <kbd>Esc</kbd>) n'annule ni les commandes (<code class="w">docker compose exec</code>, npm, générateurs) ni le travail des agents ; seul git le fait.</p>
<p class="go-to"><a :href="withBase('/concepts/which-mechanism#annuler-une-erreur-rewind-ou-git')"><code>/rewind</code> ou git ?</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span>le code de la migration est écrit par les executors et par des générateurs lancés via Docker.</p></div></li>
</ol>
</section>
<section class="go-fam" style="--fc:#475569">
<div class="go-fh"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"></path></svg></span><div><span class="fam-t">Famille 4 · règles 22 à 24</span><h3 id="maintenance">Maintenance<a class="header-anchor" href="#maintenance" aria-hidden="true">#</a></h3><small>Garder la configuration juste dans le temps.</small></div></div>
<ol class="go-rl">
<li class="go-r"><span class="go-n">22</span><div class="go-b">
<p class="go-t">Écrire les commandes sous leur forme d'invocation réelle (<code>/dev:commit</code>, pas <code>/dev/commit</code>).</p>
<p class="go-to"><a :href="withBase('/concepts/commands#warn-008')">Commands · WARN-008</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>CLAUDE.md</code> et la rule <code>git</code> écrivent <code>/dev:commit</code>.</p></div></li>
<li class="go-r"><span class="go-n">23</span><div class="go-b">
<p class="go-t">Après un renommage de dossier, chercher l'ancien chemin dans <code>settings.json</code>, les rules et les skills.</p>
<p class="go-to"><a :href="withBase('/concepts/rules#warn-005')">Rules · WARN-005</a></p>
<p class="go-hm"><span class="hm-t">Chez nous</span><code>CLAUDE.md</code> rappelle de mettre à jour la table PATHS <b>puis</b> de chercher l'ancien chemin dans <code class="p">.claude/</code> (dont <code>settings.json</code>) et <code>install-stack.sh</code>, et enfin de lancer l'agent <code>health-check</code>.</p></div></li>
<li class="go-r"><span class="go-n">24</span><div class="go-b">
<p class="go-t">Lire en entier une skill, un plugin ou un serveur MCP tiers avant de l'installer : il s'exécute avec vos droits.</p>
<p class="go-to"><a :href="withBase('/concepts/plugins#auditer-un-plugin-avant-installation')">Auditer un plugin avant installation</a></p></div></li>
</ol>
</section>
</div>
<h2 id="la-checklist-complete">La checklist complète<a class="header-anchor" href="#la-checklist-complete" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Générée depuis les pages Concepts : pour la modifier, modifier la checklist de la page concernée (section « Avant de mettre en service »).</p>
<!-- checklist:start -->
<nav class="go-ckn" aria-label="Briques de la checklist"><span class="go-ckt"><b>169</b> points · 9 briques</span>
<a href="#chk-claude-md" style="--fc:#003CBE">CLAUDE.md<i>21</i></a>
<a href="#chk-settings" style="--fc:#C81E5B">Settings<i>24</i></a>
<a href="#chk-rules" style="--fc:#003CBE">Rules<i>16</i></a>
<a href="#chk-skills" style="--fc:#003CBE">Skills<i>21</i></a>
<a href="#chk-agents" style="--fc:#00287F">Agents<i>18</i></a>
<a href="#chk-hooks" style="--fc:#C81E5B">Hooks<i>20</i></a>
<a href="#chk-mcp" style="--fc:#00287F">MCP<i>12</i></a>
<a href="#chk-plugins" style="--fc:#00287F">Plugins<i>20</i></a>
<a href="#chk-commands" style="--fc:#64748B">Commands<i>17</i></a>
</nav>
<div class="go-cks">
<div class="go-ck" style="--fc:#003CBE">
<div class="go-ck-h"><h3 id="chk-claude-md"><a :href="withBase('/concepts/claude-md')">CLAUDE.md</a><a class="header-anchor" href="#chk-claude-md" aria-hidden="true">#</a></h3><span class="go-ck-n">21 points</span><a class="go-ck-s" :href="withBase('/concepts/claude-md#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Commandes que Claude ne peut pas deviner documentées</li>
<li><span class="hm-t">Chez nous</span>Chemins centralisés dans une table d'alias, note « SOURCE UNIQUE DE VERITE » visible</li>
<li>Stack technique en 1 ligne</li>
<li>Agents et skills lisent les chemins via les alias de <code>CLAUDE.md</code>, aucun chemin écrit en dur (<a :href="withBase('/concepts/claude-md#warn-002')">WARN-002</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li><code>CLAUDE.md</code> court (&lt; 200 lignes), détail dans skills ou rules à <code>paths</code> (les imports <code>@chemin</code> ne réduisent pas le contexte)</li>
<li>Chaque ligne passe le test « la supprimer ferait-elle faire une erreur ? »</li>
<li>Pas de conventions détaillées (dans les skills)</li>
<li>Pas d'instructions temporaires (fichier de plan ou conversation, pas MEMORY.md)</li>
<li>Ce qu'un réglage garantit (<code>language</code>, <code>attribution</code>, permissions, règles de sécurité en <code>deny</code>) est dans <code>settings.json</code>, pas dans <code>CLAUDE.md</code></li>
<li>Chaque chemin de la table PATHS recherché dans <code>settings.json</code>, <code class="p">.claude/rules/</code> et les skills avant un renommage</li>
<li>Commandes écrites sous leur forme d'invocation réelle (<code>/dev:commit</code>, pas <code>/dev/commit</code>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Découverte</p><ul>
<li><code>CLAUDE.md</code> à la racine (<code class="p">./</code> ou <code class="p">./.claude/</code>)</li>
<li><code>claudeMdExcludes</code> (globs sur chemins absolus) pour les <code>CLAUDE.md</code> à ignorer ; <code>CLAUDE.md</code> managed pour les standards d'organisation (non excluable)</li>
<li>Consignes propres à un sous-dossier dans son <code>CLAUDE.md</code> ou une rule à <code>paths</code> (chargés à la demande, pas au lancement)</li>
<li>Imports <code>@chemin</code> avec profondeur max 4 sauts</li>
<li><code>CLAUDE.local.md</code> présent dans <code>.gitignore</code></li>
</ul></div>
<div class="chk-g"><p class="chk-h">Vérification</p><ul>
<li><code>/init</code> pour générer un <code>CLAUDE.md</code> initial</li>
<li><code>/context</code> (section <i>Memory files</i>) pour vérifier le chargement</li>
<li><code>/memory</code> pour vérifier la mémoire auto</li>
<li>Consignes durables dans le <code>CLAUDE.md</code> racine (relu après <code>/compact</code>, contrairement aux <code>CLAUDE.md</code> de sous-dossiers et aux rules à <code>paths</code>) : tester</li>
<li><code class="w">/doctor prompt-audit</code> passé régulièrement (consignes obsolètes ou contradictoires)</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#C81E5B">
<div class="go-ck-h"><h3 id="chk-settings"><a :href="withBase('/concepts/settings')">Settings</a><a class="header-anchor" href="#chk-settings" aria-hidden="true">#</a></h3><span class="go-ck-n">24 points</span><a class="go-ck-s" :href="withBase('/concepts/settings#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Permissions</p><ul>
<li>Pas de <code>"Read"</code> nu en <code>allow</code> (les lectures dans le projet sont déjà libres)</li>
<li><code>allow</code> : commandes fréquentes, précises (<code class="w">npm run test *</code> plutôt que <code class="w">npm *</code>), <code>*</code> après un espace</li>
<li><code>ask</code> : actions avec impact (git push, deploy)</li>
<li><code>deny</code> : secrets (<code>Read(.env*)</code> + <code>Edit(.env*)</code>, nom nu : toute profondeur), legacy (<code>Edit(...)</code>)</li>
<li>Commandes destructrices (rm -rf, push forcé) : hook <code>PreToolUse</code> et/ou sandbox, pas seulement un <code>deny</code> Bash</li>
<li>Settings user : <code>deny</code> sur <code class="p">~/.ssh</code>, <code class="p">~/.aws</code>, <code class="p">~/.config/gh</code></li>
<li>« Don't ask again » relus et élagués (<code>/permissions</code>)</li>
<li>Aucune règle de chemin <code>Write(...)</code> (ignorée) : utiliser <code>Edit(...)</code></li>
<li>Globs avec <code>**</code> (récursif)</li>
<li>MCP avec permissions granulaires (<code>mcp__serveur__outil</code>)</li>
<li>Chemins relatifs choisis en connaissance de cause : <code>/chemin</code> (racine du projet) ou <code>chemin</code> (répertoire courant)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Fichiers</p><ul>
<li><code class="p">.claude/settings.json</code> pour l'équipe (git) : ses <code>allow</code> n'agissent qu'après le dialogue de confiance</li>
<li><code class="p">.claude/settings.local.json</code> pour les préférences perso (gitignore)</li>
<li><code>$schema</code> pour l'autocomplétion IDE</li>
<li><span class="hm-t">Chez nous</span>Chemins du <code>settings.json</code> alignés sur la table PATHS du <code>CLAUDE.md</code></li>
</ul></div>
<div class="chk-g"><p class="chk-h">Sandbox</p><ul>
<li>Sandbox activé si Claude lance sur l'hôte des commandes hors Docker (npm, scripts, réseau) : macOS, Linux, WSL2</li>
<li><code>denyRead</code> du sandbox ou deny <code>Read(…)</code> des settings user pour les credentials (<code class="p">~/.aws</code>, <code class="p">~/.ssh</code>) : les deux sont fusionnés</li>
<li><code>allowedDomains</code> pour le réseau</li>
<li><code>excludedCommands</code> limité à la forme utilisée (<code class="w">docker compose exec -T app *</code>), jamais <code class="w">docker compose *</code> (<a :href="withBase('/concepts/settings#warn-008')">WARN-008</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Vérification</p><ul>
<li><code>/status</code> (fichiers chargés), <code>/permissions</code> (règles et fichier source), <code class="w">claude doctor</code> (entrées rejetées)</li>
<li>Aucun avertissement de règle ignorée au démarrage</li>
<li>Tester les deny : Claude doit être bloqué</li>
<li>Tester les allow : pas de confirmation inutile</li>
<li>Hook de sécurité testé aussi sur les commandes autorisées (pas de faux positif)</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#003CBE">
<div class="go-ck-h"><h3 id="chk-rules"><a :href="withBase('/concepts/rules')">Rules</a><a class="header-anchor" href="#chk-rules" aria-hidden="true">#</a></h3><span class="go-ck-n">16 points</span><a class="go-ck-s" :href="withBase('/concepts/rules#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Un sujet par fichier, liée à une zone du code (sinon CLAUDE.md ou skill)</li>
<li>Pas de répétition de ce qu'un <code>deny</code> ou un hook garantit déjà</li>
<li>Pas de duplication entre rule et skill</li>
<li>Rule courte ; le détail des conventions délégué à une skill (<a :href="withBase('/concepts/rules#warn-003')">WARN-003</a>)</li>
<li>Instructions spécifiques et vérifiables (pas « bien formater le code »)</li>
<li>Commandes citées sous leur forme d'invocation réelle (<code>/dev:commit</code>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Globs</p><ul>
<li>Globs précis et testés (<code>**</code> récursif, <code>*</code> un niveau)</li>
<li>Accolades pour plusieurs extensions (<code>*.{ts,tsx}</code>), sans multiplier les groupes</li>
<li>Pas de <code class="w">paths: ["**"]</code> (équivaut à une rule sans <code>paths</code>) (<a :href="withBase('/concepts/rules#warn-004')">WARN-004</a>)</li>
<li><code>/context</code> pour les rules sans <code>paths</code> ; hook <code>InstructionsLoaded</code> pour les rules à <code>paths</code> (chargées à la demande)</li>
<li>Frontmatter YAML valide (<code class="w">claude --debug</code>), sinon la rule devient globale</li>
<li><code>paths</code> alignés sur les dossiers actuels : après un renommage, chercher l'ancien nom dans CLAUDE.md, <code>settings.json</code>, <code class="p">.claude/rules/</code> et les skills</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Protection</p><ul>
<li>Rule "lecture seule" doublée d'un <code>deny</code> dans <a :href="withBase('/concepts/settings')"><code>settings.json</code></a></li>
</ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>Fichier nommé d'après son sujet ; sous-dossiers possibles (découverte récursive)</li>
<li>Rules utilisateur dans <code class="p">~/.claude/rules/</code> pour les préférences personnelles</li>
<li>Symlinks si rules partagées entre projets (approbation requise si cible hors projet ; seules les rules sans <code>paths</code> s'y chargent alors)</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#003CBE">
<div class="go-ck-h"><h3 id="chk-skills"><a :href="withBase('/concepts/skills')">Skills</a><a class="header-anchor" href="#chk-skills" aria-hidden="true">#</a></h3><span class="go-ck-n">21 points</span><a class="go-ck-s" :href="withBase('/concepts/skills#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu &amp; type</p><ul>
<li>Description : ce que fait la skill <b>et</b> quand l'utiliser, à la 3e personne, mots-clés naturels</li>
<li>Type correct (<a :href="withBase('/concepts/skills#passive-vs-launcher')">arbre de décision</a>)</li>
<li><code class="w">disable-model-invocation: true</code> pour les actions à risque</li>
<li>Skill appelée par le pipeline ou préchargée par un agent (<code>skills:</code>) : sans <code>disable-model-invocation</code></li>
<li><code>SKILL.md</code> &lt; 500 lignes, détail dans <code class="p">references/</code></li>
<li>Rien que Claude sait déjà (standards du langage, explications génériques)</li>
<li>Fichiers de référence liés <b>directement</b> depuis <code>SKILL.md</code> (un seul niveau de profondeur)</li>
<li>Table des matières en tête des fichiers de référence de plus de 100 lignes</li>
<li>Pas d'information datée (« avant août 2025… ») ou alors dans une section « anciens patterns »</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Cohérence projet</p><ul>
<li>Pas de duplication avec une <a :href="withBase('/concepts/rules')">rule</a> existante (voir <a :href="withBase('/concepts/skills#warn-004')">WARN-004</a>)</li>
<li>Préfixe cohérent (<span class="hm-t">Chez nous</span><code>sym-</code>, <code>front-</code>, <code>mod-</code>)</li>
<li>Skills listées dans les agents qui en ont besoin (<code>skills:</code>)</li>
<li>Conventions dans une skill préchargée, pas recopiées dans le prompt des agents (<a :href="withBase('/concepts/skills#warn-006')">WARN-006</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Sécurité &amp; visibilité</p><ul>
<li><code>allowed-tools</code> limité au strict nécessaire</li>
<li><code class="w">context: fork</code> si la skill doit tourner en isolation</li>
<li><a :href="withBase('/concepts/settings')">Permissions</a> deny configurées si besoin (<code class="w">Skill(name *)</code>)</li>
<li>Skill tierce (dépôt public, collègue) <b>lue en entier</b> avant usage : <code>SKILL.md</code>, scripts et injections <code>!`…`</code> s'exécutent avec vos droits</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Validation</p><ul>
<li>Testée par <code>/nom</code> (launcher, standard) et en déclenchement automatique par un message libre qui correspond à la description (passive, standard)</li>
<li>Au moins trois scénarios comparés avec / sans la skill (<a :href="withBase('/concepts/skills#evaluer-une-skill')">Évaluer une skill</a>)</li>
<li>Testée avec chaque modèle visé</li>
<li>Budget vérifié (<code>/context</code>, <code>/doctor</code> ; avertissement dans <code class="w">claude --debug</code>)</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#00287F">
<div class="go-ck-h"><h3 id="chk-agents"><a :href="withBase('/concepts/agents')">Agents</a><a class="header-anchor" href="#chk-agents" aria-hidden="true">#</a></h3><span class="go-ck-n">18 points</span><a class="go-ck-s" :href="withBase('/concepts/agents#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Conception</p><ul>
<li>Une seule responsabilité par agent</li>
<li>Modèle adapté (<a :href="withBase('/concepts/agents#quel-modele-choisir')">Sonnet par défaut, Opus complexe, Haiku simple</a>)</li>
<li>Outils limités au strict nécessaire</li>
<li><code>disallowedTools</code> si besoin d'exclure des outils spécifiques</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Description &amp; délégation</p><ul>
<li>Description courte et spécifique : Claude l'utilise pour décider quand déléguer (voir <a :href="withBase('/concepts/agents#ecrire-une-bonne-description')">Écrire une bonne description</a>)</li>
<li>Format de retour demandé : résumé court et structuré</li>
<li><code class="w">"Use proactively"</code> dans la description si délégation automatique souhaitée</li>
<li>Skills listées explicitement (pas d'héritage depuis la conversation parente)</li>
<li>Consignes clés et plan validé écrits dans le message de délégation ou la spec (l'agent ne voit pas la conversation)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Exécution</p><ul>
<li>Checkpoints entre étapes séquentielles</li>
<li>Relecture du résultat par un subagent en contexte neuf, limitée à la justesse et aux exigences</li>
<li><code>maxTurns</code> ≥ fichiers à lire + fichiers à écrire + 10, vérifié sur un vrai lancement ; à la limite, la sortie est marquée partielle (reprenable)</li>
<li><code>permissionMode</code> adapté (<code>plan</code> pour lecture seule, <code>dontAsk</code> pour CI, <code>auto</code> si le mode auto est disponible)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Maintenance</p><ul>
<li>Fichier versionné dans <code class="p">.claude/agents/</code> (partagé équipe)</li>
<li>Noms explicites ; <span class="hm-t">Chez nous</span>préfixe de domaine + rôle (<code>legacy-…</code>, <code>backend-tasks-…</code>, <code>frontend-tasks-…</code>)</li>
<li>Fichiers de sortie documentés dans le prompt</li>
<li><code class="w">memory: project</code> (ou <code>user</code>) si apprentissage entre sessions souhaité</li>
<li>Agents lancés en parallèle : un seul écrivain par fichier ; fichiers partagés mis à jour par l'orchestrateur</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#C81E5B">
<div class="go-ck-h"><h3 id="chk-hooks"><a :href="withBase('/concepts/hooks')">Hooks</a><a class="header-anchor" href="#chk-hooks" aria-hidden="true">#</a></h3><span class="go-ck-n">20 points</span><a class="go-ck-s" :href="withBase('/concepts/hooks#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Sécurité</p><ul>
<li><code>PreToolUse</code> sur <code>Bash</code> : commandes dangereuses</li>
<li><code>PreToolUse</code> sur <code>Write|Edit</code> : secrets</li>
<li>Coupler avec <a :href="withBase('/concepts/settings')"><code>settings.json</code> deny</a> pour les blocages statiques</li>
<li>Détection d'injection de prompt en <code>PostToolUse</code> sur <code>Read|WebFetch</code>, pas en <code>PreToolUse</code> (<a :href="withBase('/concepts/hooks#warn-007')">WARN-007</a>)</li>
<li>Job CI avec <code class="w">claude -p</code> : choix <code>--bare</code> / sans <code>--bare</code> fait en connaissance de cause (<a :href="withBase('/concepts/hooks#warn-008')">WARN-008</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Scripts</p><ul>
<li><code class="w">chmod +x</code> sur tous les scripts</li>
<li>TOUJOURS <code class="w">exit 0</code> explicite en fin de script (et <code class="w">exit 2</code>, pas <code class="w">exit 1</code>, pour bloquer)</li>
<li><code>PreToolUse</code> rapides et locaux (utiliser <code class="w">async: true</code> ou <code class="w">asyncRewake: true</code> si long)</li>
<li>Tester sur des cas positifs <b>et</b> négatifs (négatifs = les commandes courantes du projet, ex. <code class="w">docker compose exec -T app sh -c …</code>) : <code class="p">echo '{"tool_input":{"command":"rm -rf /"}}' | ./hook.sh; echo $?</code> ; <code>|</code> échappé dans les motifs <code class="w">grep -E</code></li>
<li>Scripts appelés via <code class="p">"$CLAUDE_PROJECT_DIR"/…</code>, ou <code class="p">${CLAUDE_PROJECT_DIR}/…</code> en forme exec (pas de chemin relatif)</li>
<li>Hook <code>Stop</code> : tester <code>stop_hook_active</code> pour éviter la boucle</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Configuration</p><ul>
<li>Matchers précis (nom exact ou regex ancrée, pas <code>*</code>) + <code>if</code> pour filtrer les arguments</li>
<li>Choisir exit code OU JSON, pas les deux</li>
<li><code>timeout</code> court et explicite (un <code>PreToolUse</code> expiré laisse passer l'appel)</li>
<li>Hook déclaré dans une skill : actif pour le reste de la session</li>
<li>Ne pas compter sur un <code>allow</code> de hook pour lever un <code>deny</code> ou un <code>ask</code></li>
</ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>Scripts dans <code class="p">.claude/hooks/</code> (versionnés)</li>
<li>Hooks projet dans <code class="p">.claude/settings.json</code> (équipe)</li>
<li>Hooks personnels dans <code class="p">~/.claude/settings.json</code></li>
<li>Hooks personnels à ce dépôt, non partagés : <code class="p">.claude/settings.local.json</code></li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#00287F">
<div class="go-ck-h"><h3 id="chk-mcp"><a :href="withBase('/concepts/mcp')">MCP</a><a class="header-anchor" href="#chk-mcp" aria-hidden="true">#</a></h3><span class="go-ck-n">12 points</span><a class="go-ck-s" :href="withBase('/concepts/mcp#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Installation</p><ul>
<li>Choisir le bon transport (<code>http</code> pour distant, <code>stdio</code> pour local, <code>ws</code> si le serveur pousse des événements) ; <code>type</code> renseigné dès qu'il y a une <code>url</code></li>
<li>Choisir le bon scope (<code>project</code>, soit <code>.mcp.json</code> dans git, si partage équipe ; <code>local</code> sinon)</li>
<li>Tester la connexion : <code>/mcp</code> dans Claude Code</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Sécurité</p><ul>
<li>OAuth, puis <code>headersHelper</code>, sinon <code>${VARIABLE}</code> (jamais de token en clair)</li>
<li><code>allow</code> limité aux outils de lecture ; écritures en <code>ask</code>, actions irréversibles en <code>deny</code></li>
<li>Serveurs de confiance, de sources vérifiées (serveurs HTTP officiels, serveurs de référence maintenus, pas de packages archivés ; risque d'injection de prompt) ; <code>.mcp.json</code> d'un dépôt cloné relu avant approbation</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>CLI d'abord (<code>gh</code>, <code>psql</code>, <code>kubectl</code>) ; MCP quand il apporte quelque chose</li>
<li><code>/context</code> pour mesurer le coût ; serveurs inutilisés désactivés dans <code>/mcp</code></li>
<li><code>--strict-mcp-config</code> en CI</li>
<li><code>MAX_MCP_OUTPUT_TOKENS</code> si gros résultats attendus ; <code>timeout</code> par serveur pour les outils longs</li>
<li>Serveurs lourds réservés à un subagent via <code>mcpServers</code> plutôt que dans <code>.mcp.json</code></li>
<li>Subagent avec <code>tools:</code> : outils MCP voulus listés, ou <code>disallowedTools</code> à la place</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#00287F">
<div class="go-ck-h"><h3 id="chk-plugins"><a :href="withBase('/concepts/plugins')">Plugins</a><a class="header-anchor" href="#chk-plugins" aria-hidden="true">#</a></h3><span class="go-ck-n">20 points</span><a class="go-ck-s" :href="withBase('/concepts/plugins#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Structure</p><ul>
<li><code class="p">.claude-plugin/</code> ne contient que <code>plugin.json</code>, tout le reste à la racine</li>
<li>Chaque skill dans <code class="p">skills/&lt;nom&gt;/SKILL.md</code></li>
<li>Chaque agent dans <code class="p">agents/&lt;nom&gt;.md</code></li>
<li>Hooks dans <code class="p">hooks/hooks.json</code>, enveloppés dans <code>"hooks": { … }</code></li>
<li>MCP dans <code>.mcp.json</code> à la racine</li>
<li>Pas d'instructions dans un <code>CLAUDE.md</code> (non chargé)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Qualité</p><ul>
<li>Chaque <code>description</code> dit quoi faire et quand</li>
<li><code>"${CLAUDE_PLUGIN_ROOT}"</code> (entre guillemets) pour les chemins du plugin, <code>${CLAUDE_PLUGIN_DATA}</code> pour l'état</li>
<li>Secrets déclarés en <code>userConfig</code> avec <code class="w">sensitive: true</code></li>
<li>Hooks rapides, <code>timeout</code> adapté pour ceux qui peuvent bloquer</li>
<li>README à la racine</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Distribution</p><ul>
<li>Plugin réservé à un outillage commun à plusieurs projets ; ce qui est propre au projet reste dans <code class="p">.claude/</code></li>
<li>Testé localement avec <code class="p">claude --plugin-dir ./mon-plugin</code></li>
<li><code class="w">claude plugin validate --strict</code> en CI ; renseigner <code>version</code> ou accepter l'avertissement qu'entraîne son absence</li>
<li><code>version</code> incrémentée à chaque release, ou omise (suivi des commits)</li>
<li>Hooks retirés de <code class="p">.claude/settings.json</code> après conversion (<a :href="withBase('/concepts/plugins#convertir-un-claude-en-plugin')">pourquoi</a>)</li>
<li>Nom clair, descriptif et non réservé</li>
<li>Partage par le dépôt : <code>extraKnownMarketplaces</code> pris en compte après le dialogue de confiance ; plugin à source externe à installer par chaque contributeur (<a :href="withBase('/concepts/plugins#partager-avec-l-equipe')">détail</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Installation d'un plugin tiers</p><ul>
<li>Section <b>Will install</b> lue, puis <code class="p">hooks/hooks.json</code>, <code>.mcp.json</code> et <code class="p">bin/</code></li>
<li>Auto-update désactivé pour les marketplaces tiers non audités</li>
</ul></div>
</div>
</div>
<div class="go-ck" style="--fc:#64748B">
<div class="go-ck-h"><h3 id="chk-commands"><a :href="withBase('/concepts/commands')">Commands</a><a class="header-anchor" href="#chk-commands" aria-hidden="true">#</a></h3><span class="go-ck-n">17 points</span><a class="go-ck-s" :href="withBase('/concepts/commands#avant-de-mettre-en-service')">Avant de mettre en service</a></div>
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Un fichier = une action (extraire la logique complexe en skill)</li>
<li><code>description</code> claire et <code>argument-hint</code> si arguments</li>
<li>Prérequis déclarés (<code>compatibility</code>) et <b>vérifiés dans le corps</b>, pas dans la description</li>
<li>Contexte utile injecté (<code class="w">!`git status`</code>…) et commandes nécessaires dans <code>allowed-tools</code></li>
<li>Pas de champ <code>name:</code> (ignoré dans un command)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Invocation</p><ul>
<li><code class="w">disable-model-invocation: true</code> pour les commandes à effet de bord (commit, deploy), pas pour les vérifications (tests, lint)</li>
<li>Reviews en <code class="w">context: fork</code></li>
<li>Pas de conflit de nom avec un skill existant (ni avec une skill intégrée, sauf remplacement voulu)</li>
<li>Invocation documentée avec la notation réelle (<code>/dossier:command</code>) dans CLAUDE.md, les rules et les autres commands</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>Sous-dossiers sémantiques (<code class="p">dev/</code>, <code class="p">review/</code>, <code class="p">deploy/</code>) → namespaces <code>dev:</code>, <code>review:</code>…</li>
<li>Commands personnels dans <code class="p">~/.claude/commands/</code> si multi-projets</li>
<li>Nommage : <code>{action}.md</code> (kebab-case)</li>
<li>Nouveaux workflows créés directement en skills (<a :href="withBase('/concepts/commands#quand-migrer-vers-skill')">quand migrer</a>)</li>
</ul></div>
<div class="chk-g"><p class="chk-h">Docker (convention de ce projet)</p><ul>
<li>Flag <code>-T</code> pour éviter l'allocation d'un TTY</li>
<li><code>2&gt;&amp;1</code> pour que les erreurs apparaissent dans la sortie</li>
<li>Pas de <code class="w">| cat</code> : le code de sortie de <code>cat</code> (0) masquerait l'échec</li>
<li><span class="hm-t">Chez nous</span>Commande lancée via <code class="p">cd &lt;BACKEND_TARGET&gt; &amp;&amp; docker compose exec -T app &lt;binaire&gt; 2&gt;&amp;1</code> (ex. <code class="p">php bin/phpunit</code>)</li>
</ul></div>
</div>
</div>
</div>
<!-- checklist:end -->
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/guide/warns')"><b>Catalogue des pièges</b><span>Toutes les erreurs fréquentes, classées par gravité.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/which-mechanism')"><b>L'essentiel : quelle brique pour quel besoin ?</b><span>Les huit hésitations les plus courantes.</span></a>
<a class="rf rf-in" :href="withBase('/guide/getting-started')"><b>Démarrage rapide</b><span>Mettre en place une première configuration.</span></a>
</div>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages de la rubrique">
<a :href="withBase('/guide/getting-started')"><span>← Précédent</span><b>Démarrage rapide</b></a>
<a class="nx" :href="withBase('/guide/warns')"><span>Suivant →</span><b>Catalogue des pièges</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#les-regles-d-or">Les règles d'or</a>
<a href="#la-checklist-complete">La checklist complète</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
