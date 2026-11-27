---
layout: page
title: "Agents"
description: "Déléguer à un contexte neuf : quand utiliser un sous-agent, choix du modèle, nos 11 agents, patterns d'orchestration, pièges et exemples."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Extension</span><span aria-hidden="true">›</span><span>Agents</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/hooks')" aria-label="Page précédente : Hooks">‹</a><b>9 / 12</b><a class="pg-a" :href="withBase('/concepts/mcp')" aria-label="Page suivante : MCP">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Extension · 15 minutes · déléguer à un contexte neuf</span>
<h1 id="top">Agents<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Un sous-agent est une instance de Claude qui travaille <b>à part</b>, avec son propre contexte, ses outils, son modèle et ses instructions. Cette page dit quand déléguer, comment concevoir un agent, les erreurs à éviter, et donne des exemples tirés d'un pipeline réel de 11 agents.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>L'agent ne voit pas la conversation</b> : consignes clés et plan validé vont dans le message de délégation ou la spec, et seul son résumé revient.</li>
<li><b>Une responsabilité, le strict nécessaire en outils</b>, et le modèle le moins cher qui suffit : Sonnet par défaut, Opus pour comprendre du code non documenté, Haiku sur template.</li>
<li><b>Vérifier chaque sortie</b> : checkpoint entre étapes, <code>maxTurns</code> dimensionné (sinon sortie partielle), relecture en contexte neuf limitée à la justesse.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Un sous-agent : une instance de Claude avec son propre contexte, ses outils, son modèle et ses instructions.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p><code class="p">.claude/agents/&lt;nom&gt;.md</code> (projet) ou <code class="p">~/.claude/agents/</code> (personnel).</p></div>
<div class="idc-i"><span class="idc-k">Pourquoi</span><p>Isoler une tâche (le bruit reste hors de la conversation), restreindre les outils, choisir un modèle moins cher.</p></div>
<div class="idc-i idc-w"><span class="idc-k">Ce que cette page apporte</span><p>Quand déléguer, comment concevoir un agent, les erreurs à éviter et des exemples tirés d'un pipeline réel de 11 agents.</p></div>
<div class="idc-i idc-w"><span class="idc-k">Relation</span><p>Une <a :href="withBase('/concepts/skills')">skill</a> agit dans la conversation, un agent à part ; un agent peut précharger des skills (champ <code>skills:</code>).</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Un agent est un <b>fichier Markdown</b> : un <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a> (nom, description, outils, modèle) puis des instructions. Quand Claude lui délègue une tâche, l'agent démarre dans un <b>contexte neuf</b>, travaille avec ses propres outils, et ne renvoie qu'un <b>résumé</b> à la conversation principale. Exemple complet : <a href="#exemple-de-reference-relecteur-en-lecture-seule">relecteur en lecture seule</a>.</p>
<div class="ag-fl" role="img" aria-label="La session principale délègue via l'outil Agent à trois agents, chacun avec son modèle et ses outils, qui renvoient chacun un résultat">
<p class="ag-fl-k">Session principale</p>
<div class="ag-fl-cv"><b>Utilisateur</b><span aria-hidden="true">⇄</span><b>Claude</b><small>conversation</small></div>
<span class="ag-fl-ln" aria-hidden="true"></span>
<span class="ag-fl-tool">outil Agent</span>
<div class="ag-fl-g">
<div class="ag-fl-c" style="--fc:#C81E5B"><b>Agent A</b><span class="ag-fl-m">Opus ou Fable</span><span class="ag-fl-o">Read, Grep</span><span class="ag-fl-r">Analyse</span><span class="ag-fl-out">Résultat</span></div>
<div class="ag-fl-c" style="--fc:#003CBE"><b>Agent B</b><span class="ag-fl-m">Sonnet</span><span class="ag-fl-o">Read, Write, Edit, Bash</span><span class="ag-fl-r">Implémentation</span><span class="ag-fl-out">Résultat</span></div>
<div class="ag-fl-c" style="--fc:#15803D"><b>Agent C</b><span class="ag-fl-m">Haiku</span><span class="ag-fl-o">Read, Grep</span><span class="ag-fl-r">Audit</span><span class="ag-fl-out">Résultat</span></div>
</div>
</div>
<p><b>Quatre faits changent la façon de concevoir un agent :</b></p>
<ol class="fct">
<li><b>Il ne voit pas la conversation.</b><span>Il reçoit le message de délégation, les CLAUDE.md et les skills listées dans <code>skills:</code>. Une consigne importante doit être répétée dans la délégation.</span></li>
<li><b>Seul son résumé revient.</b><span>Demander un format de retour court ; plusieurs agents bavards saturent vite le contexte principal.</span></li>
<li><b>Il tourne en arrière-plan par défaut.</b><span>Ses demandes de permission remontent dans la session principale.</span></li>
<li><b>Sa <code>description</code> décide de la délégation.</b><span>C'est elle que Claude lit pour choisir l'agent.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (lancement, imbrication, reprise, forks, scopes, agents intégrés, <a :href="withBase('/reference/glossary#modes-de-permission')">modes de permission</a>, mémoire) : <a href="https://code.claude.com/docs/en/sub-agents">documentation officielle, Sub-agents</a> · tous les champs : <a href="https://code.claude.com/docs/en/sub-agents#supported-frontmatter-fields">Sub-agents, frontmatter</a>.</p>
</div>
<h2 id="quand-utiliser-un-subagent">Quand utiliser un subagent ?<a class="header-anchor" href="#quand-utiliser-un-subagent" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Situation</span><span>Recommandation</span><span>Pourquoi</span></div>
<div class="mtx-r"><span>Sortie volumineuse (tests, logs, docs)</span><span><i class="w-cm">Subagent</i></span><span>Isole le bruit hors du contexte principal</span></div>
<div class="mtx-r"><span>Restrictions d'outils / permissions spécifiques</span><span><i class="w-cm">Subagent</i></span><span>Outils limités au strict nécessaire</span></div>
<div class="mtx-r"><span>Tâche autonome avec résultat résumable</span><span><i class="w-cm">Subagent</i></span><span>Retourne un résumé concis (souvent 1 000 à 2 000 tokens d'après <a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Anthropic Engineering</a>)</span></div>
<div class="mtx-r"><span>Échanges itératifs, allers-retours fréquents</span><span><i class="w-mm">Conversation principale</i></span><span>Conserve le contexte partagé</span></div>
<div class="mtx-r"><span>Phases liées (plan → implem → test)</span><span><i class="w-mm">Conversation principale</i></span><span>Évite la perte de contexte</span></div>
<div class="mtx-r"><span>Changement rapide et ciblé</span><span><i class="w-mm">Conversation principale</i></span><span>Pas de latence de démarrage</span></div>
<div class="mtx-r"><span>Workflow réutilisable dans le contexte principal</span><span><a class="w-ctx" :href="withBase('/concepts/skills')">Skill</a></span><span>Pas d'isolation, même contexte</span></div>
<div class="mtx-r"><span>Parallélisme soutenu entre sessions</span><span><a class="w-ctx" href="https://code.claude.com/docs/en/agent-teams">Agent Teams</a></span><span>Chaque worker a son propre contexte indépendant</span></div>
</div>
</div>
<h2 id="bien-concevoir-ses-agents">Bien concevoir ses agents<a class="header-anchor" href="#bien-concevoir-ses-agents" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="quel-modele-choisir">Quel modèle choisir ?<a class="header-anchor" href="#quel-modele-choisir" aria-hidden="true">#</a></h3>
<p>Guidance officielle (<a href="https://code.claude.com/docs/en/costs#choose-the-right-model">costs, Choose the right model</a>) : Sonnet traite bien la plupart des tâches de code et coûte moins cher qu'Opus ; Opus est à réserver aux décisions d'architecture complexes et au raisonnement multi-étapes ; pour les subagents aux tâches simples, préciser <code class="w">model: haiku</code>.</p>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Modèle</span><span>Quand</span><span>Exemples</span></div>
<div class="mtx-r"><span><code>sonnet</code></span><span><b>Par défaut</b> : la plupart des tâches de code</span><span>Implémentation, planification, review</span></div>
<div class="mtx-r"><span><code>opus</code></span><span>Architecture complexe, raisonnement multi-étapes</span><span>Reverse engineering de code non documenté</span></div>
<div class="mtx-r"><span><code>fable</code></span><span>Tâches les plus difficiles et les plus longues, en autonomie (<a href="https://code.claude.com/docs/en/model-config">Fable</a>) ; jamais choisi par défaut, à demander explicitement</span><span>Analyse ou migration de grande ampleur</span></div>
<div class="mtx-r"><span><code>haiku</code></span><span>Tâches simples, bien cadrées</span><span>Recherche de fichiers, diagnostics sur template</span></div>
<div class="mtx-r"><span><code>inherit</code> / omis</span><span>Suivre le modèle de la session (voir <a href="https://code.claude.com/docs/en/sub-agents#choose-a-model">ordre de résolution</a>)</span><span>Agents génériques</span></div>
</div>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p>Passer la session en Opus le propage aux subagents qui héritent du modèle : fixer <code>model</code> explicitement pour les agents dont le coût doit rester maîtrisé.</p>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · heuristique de ce projet</p>
<p>Le projet de modernisation choisit le modèle selon la nature de la tâche, en se posant trois questions dans l'ordre :</p>
<ol class="ans">
<li><span class="if">La tâche nécessite de <b>comprendre</b> du code non documenté ?</span><span class="then"><b>Opus</b> (reverse engineering, déduction d'architecture)</span></li>
<li><span class="if">Sinon : la tâche <b>produit</b> du code ou des spécifications ?</span><span class="then"><b>Sonnet</b> (implémentation, planification, review)</span></li>
<li><span class="if">Sinon : la tâche suit un <b>template</b> clair ?</span><span class="then"><b>Haiku</b> (audit, diagnostics)</span></li>
<li><span class="if">Aucun des trois</span><span class="then"><b>Sonnet</b> (par défaut)</span></li>
</ol>
<p>Valider ensuite sur quelques exécutions réelles : monter d'un cran si la qualité ne suffit pas.</p>
</div>
<h3 id="ecrire-une-bonne-description">Écrire une bonne description<a class="header-anchor" href="#ecrire-une-bonne-description" aria-hidden="true">#</a></h3>
<p>Claude décide de déléguer en fonction de la description de votre requête et du champ <code>description</code> de l'agent.</p>
<div class="tps">
<div class="tp"><b>Délégation proactive</b><p>Inclure <b>« use proactively »</b> dans la description d'un agent encourage Claude à l'utiliser automatiquement sans attendre une demande explicite.</p><pre>description: Expert code reviewer. Use proactively after code changes.</pre></div>
<div class="tp"><b>Courte et discriminante</b><p>Les descriptions sont toujours chargées dans le contexte : les garder courtes et discriminantes, et mettre le détail dans le corps du fichier (chargé seulement quand l'agent tourne).</p></div>
<div class="tp"><b>Un plafond de 15 000 tokens</b><p>Au-delà de <b>15 000 tokens</b> de descriptions cumulées (hors agents intégrés), Claude Code affiche un avertissement au démarrage (<a href="https://code.claude.com/docs/en/sub-agents#understand-automatic-delegation">sub-agents</a>).</p></div>
<div class="tp"><b>Mesurer la délégation</b><p>Pour un agent distribué en <a :href="withBase('/concepts/plugins')">plugin</a>, <code class="w">claude plugin eval</code> mesure la fiabilité de la délégation sur des prompts réalistes (<a href="https://code.claude.com/docs/en/plugin-evals">plugin evals</a>).</p></div>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">Nos 11 agents<a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · la configuration réelle du projet de modernisation</p>
<div class="stt">
<div><b>11</b><span>agents</span></div>
<div><b>2</b><span>en Opus</span></div>
<div><b>7</b><span>en Sonnet</span></div>
<div><b>2</b><span>en Haiku</span></div>
<div><b>2</b><span>en <code>acceptEdits</code></span></div>
</div>
<p>Les 11 agents du projet de modernisation, tels qu'ils sont configurés dans <code class="p">.claude/agents/</code> :</p>
<div class="ag-tb">
<div class="ag-tb-r ag-tb-hd"><span>Agent</span><span>Modèle</span><span><code>maxTurns</code></span><span><code>permissionMode</code></span><span>Écrit du code ?</span></div>
<div class="ag-tb-r"><span><code>legacy-technical-analyzer</code></span><span data-k="Modèle"><i class="ag-m ag-o">opus</i></span><span data-k="maxTurns">100</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (rapports)</span></div>
<div class="ag-tb-r"><span><code>legacy-feature-analyzer</code></span><span data-k="Modèle"><i class="ag-m ag-o">opus</i></span><span data-k="maxTurns">50</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (spec)</span></div>
<div class="ag-tb-r"><span><code>legacy-functional-analyzer</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">50</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (inventaire)</span></div>
<div class="ag-tb-r"><span><code>legacy-feature-analyzer-refiner</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">35</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (spec)</span></div>
<div class="ag-tb-r"><span><code>legacy-functional-analyzer-auditor</code></span><span data-k="Modèle"><i class="ag-m ag-h">haiku</i></span><span data-k="maxTurns">35</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (audit)</span></div>
<div class="ag-tb-r"><span><code>backend-tasks-planner</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">35</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (plan)</span></div>
<div class="ag-tb-r"><span><code>frontend-tasks-planner</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">35</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (plan)</span></div>
<div class="ag-tb-r ag-tb-w"><span><code>backend-tasks-executor</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">60</span><span data-k="permissionMode"><b>acceptEdits</b></span><span data-k="Écrit du code ?"><b>Oui</b></span></div>
<div class="ag-tb-r ag-tb-w"><span><code>frontend-tasks-executor</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">60</span><span data-k="permissionMode"><b>acceptEdits</b></span><span data-k="Écrit du code ?"><b>Oui</b></span></div>
<div class="ag-tb-r"><span><code>conformity-reporter</code></span><span data-k="Modèle"><i class="ag-m ag-s">sonnet</i></span><span data-k="maxTurns">45</span><span data-k="permissionMode">default</span><span data-k="Écrit du code ?">Non (rapport)</span></div>
<div class="ag-tb-r"><span><code>health-check</code></span><span data-k="Modèle"><i class="ag-m ag-h">haiku</i></span><span data-k="maxTurns">50</span><span data-k="permissionMode">plan</span><span data-k="Écrit du code ?">Non (lecture seule)</span></div>
</div>
</div>
<p><b>Ce qu'il faut y lire</b> : <b>Opus seulement là où il faut comprendre du code non documenté</b>, <code>acceptEdits</code> seulement pour les deux agents qui écrivent du code, <code>plan</code> pour l'agent de diagnostic, et un <code>maxTurns</code> dimensionné selon le volume de fichiers (le calcul est noté en commentaire à côté de chaque valeur). Cinq agents préchargent des skills de conventions (<code>skills:</code>) : les deux planners, les deux executors et <code>conformity-reporter</code>.</p>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b>Un champ mal orthographié est ignoré sans erreur</b><p>Par exemple <code>maxturns</code> au lieu de <code>maxTurns</code>. Un fichier sans <code>name</code> ou <code>description</code> est sauté. Vérifier avec <code class="w">claude --debug</code>.</p></div>
<div class="pit-i"><b><code>skills:</code> précharge, il ne restreint pas</b><p>Sans ce champ, l'agent peut quand même invoquer les skills via l'outil <code>Skill</code>.</p></div>
<div class="pit-i"><b>Explore et Plan ne chargent pas les CLAUDE.md</b><p>Ils ne sont pas non plus reprenables : pour une tâche qui doit respecter vos conventions, utiliser un agent custom.</p></div>
<div class="pit-i"><b>Aucun subagent n'a <code>AskUserQuestion</code></b><p>Au premier plan comme en arrière-plan : un agent qui doit poser une question à l'utilisateur s'arrête et rend la main avec sa question.</p></div>
<div class="pit-i"><b><code>permissionMode</code> est ignoré</b><p>Dès que la session principale est en <code>bypassPermissions</code>, <code>acceptEdits</code> ou <code>auto</code>.</p></div>
<div class="pit-i"><b>Un plan validé en <a :href="withBase('/reference/glossary#plan-mode')">plan mode</a> n'est pas transmis aux agents</b><p>Il reste dans la conversation, que l'agent ne voit pas (fait n°1). L'écrire dans la spec ou dans le message de délégation.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/sub-agents">documentation officielle, Sub-agents</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Agent fourre-tout<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : principe de la documentation officielle (une responsabilité par agent), appliqué aux 11 agents du projet.</p>
<p>Un agent qui fait tout perd le focus et coûte plus cher en tokens.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ MAUVAIS — Analyse + implémentation + documentation
---
name: do-everything
description: Fait tout
model: opus
---</pre><p>Trop de responsabilités dans un seul agent.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ BON — Une seule responsabilité
---
name: backend-tasks-executor
description: Implémentation backend Test First
model: sonnet
---</pre><p>Chaque agent a une seule responsabilité claire.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Trop d'outils<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : règle du projet (le legacy est en lecture seule), alignée sur la documentation officielle.</p>
<p>Donner trop d'outils à un agent augmente le risque d'actions inattendues ou destructives.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Agent d'analyse avec Edit (peut modifier le legacy)
tools: Read, Glob, Grep, Write, Edit, Bash</pre><p>Un agent d'analyse ne doit jamais modifier la source analysée (<code>SOURCE_PROJECT</code>) : <code>Edit</code> est inutile.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Legacy en lecture seule, Write pour sa sortie
tools: Read, Glob, Grep, Write</pre><p>Limiter les outils empêche les actions inattendues. <code>Write</code> reste légitime pour produire les livrables dans le dossier de sortie (ex. <code>SOURCE_TECHNICAL_DIR</code>), jamais dans le legacy.</p></div>
</div>
<p class="wrn-hm"><span class="hm-t">Chez nous</span>L'agent réel <code>legacy-technical-analyzer</code> (<a href="#exemple-1-agent-d-analyse-opus-legacy-en-lecture-seule-ecrit-sa-sortie">exemple 1</a>) applique ce WARN : <code class="w">tools: Read, Glob, Grep, Write</code>, sans <code>Edit</code> ni <code>Bash</code>. Le legacy est en plus protégé par la <a :href="withBase('/reference/glossary#regles-de-permission')">règle <code>deny</code></a> <code>Edit(/php-legacy/**)</code> du <code>settings.json</code>, qui couvre aussi les écritures Bash que Claude Code reconnaît (redirections <code>&gt;</code>, <code>tee</code>, <code class="w">sed -i</code>…) mais pas <code>cp</code>, <code>mv</code> ou un script qui ouvre lui-même les fichiers.</p>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Opus partout<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (<code>legacy-functional-analyzer</code> repassé d'Opus à Sonnet, commit <code>9aaa37d</code>).</p>
<p>Utiliser Opus pour toutes les tâches multiplie les coûts sans gain de qualité sur les tâches structurées.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ COÛTEUX — Opus pour un audit ou un diagnostic sur template
model: opus</pre><p>Opus est nettement plus cher que Sonnet et Haiku, alors que les tâches structurées n'exigent pas de raisonnement poussé (voir les <a href="https://code.claude.com/docs/en/costs">tarifs et coûts officiels</a> et <a href="#quel-modele-choisir">Quel modèle choisir</a>).</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ ÉCONOMIQUE — Sonnet par défaut, Haiku pour les tâches sur template
model: haiku</pre><p>Haiku est beaucoup moins cher et plus rapide pour les tâches simples ; vérifier la qualité sur quelques exécutions avant de généraliser. <span class="hm-t">Chez nous</span><code>legacy-functional-analyzer-auditor</code> et <code>health-check</code> tournent en Haiku.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Pas de checkpoint<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : conception du pipeline de ce projet (chaque étape vérifie la sortie de la précédente).</p>
<p>Sans vérification entre étapes, un échec en amont fait tourner les agents suivants à vide.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — L'executor tourne à vide si l'analyse a échoué
Étape 1 : analyzer → Étape 2 : executor</pre><p>Sans checkpoint, un échec se propage silencieusement.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Vérification avant de continuer
Étape 1 : analyzer
Checkpoint : output/analysis.md existe ?
Étape 2 : executor</pre><p>Le pipeline s'arrête proprement si une étape échoue.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Agents parallèles qui écrivent le même fichier<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (lancement en parallèle de 13 <code>legacy-feature-analyzer</code>).</p>
<p>Lancés en parallèle, des agents qui mettent tous à jour un fichier partagé (un index, un fichier de statut) s'écrasent mutuellement et gaspillent leurs tours à recommencer.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>13 × legacy-feature-analyzer en parallèle
→ chacun modifie 0-index.md et 0-features-tree.json
→ « The file keeps being modified externally »
→ 11 statuts sur 13 non mis à jour</pre></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>MODE BATCH dans le prompt de chaque agent :
→ chaque agent écrit UNIQUEMENT son propre fichier (sa spec)
→ l'orchestrateur met à jour l'index UNE fois, après la fin de tous les agents</pre><p>Règle : <b>un fichier = un seul écrivain</b>. Les fichiers partagés appartiennent à l'<a :href="withBase('/reference/glossary#orchestrateur')">orchestrateur</a>. Voir la skill projet <code>claude-code-parallel-agents</code>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-006"><span class="wrn-id">WARN-006</span><code>maxTurns</code> sous-dimensionné<a class="header-anchor" href="#warn-006" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (specs produites par <code>legacy-feature-analyzer</code>, dont le <code>maxTurns</code> est passé de 30 à 50 au commit <code>2fff764</code>).</p>
<p>Un agent coupé par <code>maxTurns</code> ne plante pas : il rend une sortie <b>partielle</b>. Claude Code la marque comme partielle (v2.1.246 et suivantes), mais sans vérification elle passe facilement pour un résultat complet.</p>
<div class="wrn-ps ag-wrap">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>maxTurns: 30   # pour un agent qui doit lire ~15 fichiers et produire une spec de 14 sections</pre><p>Résultat observé : des specs <b>30 à 50 % plus courtes</b> que la référence, sans message d'erreur.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>maxTurns: 50   # règle du projet : fichiers à lire + fichiers à écrire + 10 de marge</pre><p>Après un lancement, vérifier si le résultat est marqué partiel : <code>maxTurns</code> compte des tours (aller-retour), pas des appels d'outils, et un agent qui l'atteint rend une sortie tronquée, à reprendre par <code>SendMessage</code> plutôt qu'à relancer.</p></div>
</div>
</div>
</div>
<h2 id="patterns-d-orchestration">Patterns d'orchestration<a class="header-anchor" href="#patterns-d-orchestration" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="ask"><span class="ask-k">Quel pattern choisir ?</span><p>Une seule question décide : comment les tâches dépendent-elles les unes des autres ?</p></div>
<ol class="ans">
<li><span class="if">La tâche suivante lit la sortie de la précédente</span><span class="then"><b>Séquentiel</b></span></li>
<li><span class="if">Tâches indépendantes, chacune écrit son propre fichier</span><span class="then"><b>Parallèle</b></span></li>
<li><span class="if">Une tâche se décompose en sous-domaines</span><span class="then"><b>Hiérarchique</b> (orchestré depuis le <a :href="withBase('/reference/glossary#skill-launcher')">skill launcher</a>)</span></li>
<li><span class="if">Le résultat doit être vérifié avant de continuer</span><span class="then"><b><a :href="withBase('/reference/glossary#llm-as-judge')">LLM-as-Judge</a></b></span></li>
<li><span class="if">Des dizaines d'éléments, ou une orchestration à rejouer à l'identique</span><span class="then"><b><a :href="withBase('/concepts/which-mechanism#agent-ou-workflow')">Workflow</a></b> (script)</span></li>
</ol>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>Le pipeline les combine tous : analyse séquentielle, specs en parallèle (MODE BATCH), migration séquentielle par feature, puis LLM-as-Judge.</p>
</div>
<p><b>Pièges d'orchestration</b></p>
<div class="pit ag-3">
<div class="pit-i"><b>Paralléliser des tâches dépendantes</b><p>Le planner frontend lancé en même temps que le backend lit un <code>openapi.yaml</code> incomplet.</p></div>
<div class="pit-i"><b>Orchestrateur qui exécute aussi</b><p>Il mélange contexte de pilotage et contexte de travail ; le launcher ne fait que lancer, vérifier les checkpoints et enchaîner.</p></div>
<div class="pit-i"><b>Boucle LLM-as-Judge sans condition d'arrêt</b><p>Toujours un nombre maximal d'itérations (<span class="hm-t">Chez nous</span>une seule passe de correction, puis un rapport V2).</p></div>
</div>
<div class="trees ag-pt">
<div class="tr-c">
<h3 id="sequentiel">Séquentiel<a class="header-anchor" href="#sequentiel" aria-hidden="true">#</a></h3><pre>Analyzer ──► spec.md ──► Planner ──► analysis.md ──► Executor</pre><p>Usage : pipeline de migration (chaque étape dépend de la précédente).</p>
</div>
<div class="tr-c">
<h3 id="parallele">Parallèle<a class="header-anchor" href="#parallele" aria-hidden="true">#</a></h3><pre>            ┌── Feature Analyzer (feature A) ──┐
Inventaire ─┤                                  ├──► specs/*.md
            └── Feature Analyzer (feature B) ──┘</pre><p>Usage : <code>legacy-feature-analyzer</code> en MODE BATCH (étape 4 de <code>/mod-analyze-legacy</code>). Les planners backend et frontend restent séquentiels : le frontend s'appuie sur l'<code>OPENAPI_SPEC</code> produite par le backend.</p>
</div>
</div>
<h3 id="hierarchique">Hiérarchique<a class="header-anchor" href="#hierarchique" aria-hidden="true">#</a></h3>
<div class="trees">
<div class="tr-c"><pre>Skill Launcher (orchestrateur, conversation principale)
├── Agent Analyse (Opus)
├── Agent Implémentation (Sonnet)
│   ├── Sous-tâche backend
│   └── Sous-tâche frontend
└── Agent Conformité (Sonnet)</pre></div>
<div class="tr-c">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous</p>
<p>C'est le <b>skill launcher</b> (conversation principale) qui lance chaque agent : les sous-tâches backend/frontend sont des étapes séquentielles du même agent. L'<a href="https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents">imbrication</a> est possible (3 niveaux par défaut), mais garder l'orchestration au niveau du launcher rend le pipeline plus lisible, plus facile à reprendre et évite de multiplier les contextes.</p>
</div>
</div>
</div>
<h3 id="llm-as-judge-relecture-en-contexte-neuf">LLM-as-Judge (relecture en contexte neuf)<a class="header-anchor" href="#llm-as-judge-relecture-en-contexte-neuf" aria-hidden="true">#</a></h3><pre>Executor ──► sortie ──► Juge (subagent, contexte neuf) ──► écarts
                          │
                          └── écart bloquant → correction → nouvelle relecture</pre><p>Un relecteur en <b>contexte neuf</b> ne voit que le diff et les critères fournis, pas le raisonnement qui a produit le changement : il juge le résultat sur pièces (<a href="https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step">best practices, adversarial review</a>). Pour un contrôle de justesse du diff courant, la skill intégrée <code>/code-review</code> le fait déjà.</p>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Éviter la sur-correction</b> : un relecteur à qui l'on demande de trouver des manques en trouvera presque toujours, même quand le travail est correct ; tout corriger mène à la sur-ingénierie (abstractions, code défensif, tests de cas impossibles). Lui demander de <b>ne signaler que ce qui touche la justesse ou les exigences énoncées</b>, et traiter le reste comme optionnel.</p>
</div>
<p>Préciser aussi le <b>format de retour</b> : liste d'écarts avec fichier/ligne, exigence concernée, gravité (bloquant / optionnel). Exemple de prompt officiel :</p><pre>Use a subagent to review the rate limiter diff against PLAN.md. Check that
every requirement is implemented, the listed edge cases have tests, and
nothing outside the task's scope changed. Report gaps, not style preferences.</pre><div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · convention de ce projet</p>
<p><code>conformity-reporter</code> note la conformité d'une feature ; en dessous de <b>80/100</b>, une seule passe de correction est faite, puis un rapport V2 ; si le V2 reste sous 80/100, le pipeline s'arrête (intervention humaine). Ce seuil est un choix du projet, pas une recommandation officielle.</p>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm" id="exemple-de-reference-relecteur-en-lecture-seule">
<div class="exm-h"><span class="exm-n">R</span><div><b>Exemple de référence : relecteur en lecture seule</b><small>relecture sans droit d'écriture</small></div></div>
<p>Inspiré de l'exemple officiel <code>code-reviewer</code> (<a href="https://code.claude.com/docs/en/sub-agents">sub-agents</a>) : pas de <code>Write</code>/<code>Edit</code>, une consigne de périmètre et un format de sortie.</p><pre>---
name: code-reviewer
description: Expert code review specialist. Use immediately after writing or modifying code.
tools: Read, Grep, Glob, Bash
model: inherit
---
<span></span>
Lance git diff, concentre-toi sur les fichiers modifiés.
Ne signale que ce qui touche la justesse, la sécurité ou les exigences.
Sortie : liste priorisée (bloquant / à corriger / suggestion), avec fichier:ligne et correctif proposé.</pre><p>Variante officielle <code>db-reader</code> : un agent qui n'a que <code>Bash</code>, plus un <a :href="withBase('/reference/glossary#hook')">hook</a> <code>PreToolUse</code> dans son frontmatter qui refuse toute requête d'écriture (<a href="https://code.claude.com/docs/en/sub-agents#conditional-rules-with-hooks">sub-agents, conditional rules with hooks</a>) :</p><pre>---
name: db-reader
description: Execute read-only database queries
tools: Bash
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: '"$CLAUDE_PROJECT_DIR"/.claude/hooks/validate-readonly-query.sh'
---</pre><pre>#!/bin/bash
# .claude/hooks/validate-readonly-query.sh
COMMAND=$(jq -r '.tool_input.command // empty')
if grep -qiE '\b(INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|TRUNCATE)\b' &lt;&lt;&lt; "$COMMAND"; then
  echo "Blocked: Only SELECT queries are allowed" &gt;&amp;2
  exit 2
fi
exit 0</pre></div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · convention de ce projet</p>
<p>Les exemples 1 à 3 sont des agents du projet de modernisation : ils lisent leurs chemins (<code>SOURCE_PROJECT</code>, <code>SOURCE_TECHNICAL_DIR</code>…) dans la section PATHS du CLAUDE.md du projet, ce qui n'est pas un mécanisme de Claude Code. Ce sont des versions abrégées : les fichiers réels ajoutent notamment <code>maxTurns</code> et <code>permissionMode</code> (voir <a href="#la-configuration-reelle-du-projet">Nos 11 agents</a>).</p>
</div>
<div class="exm" id="exemple-1-agent-d-analyse-opus-legacy-en-lecture-seule-ecrit-sa-sortie">
<div class="exm-h"><span class="exm-n">1</span><div><b>Exemple 1 : Agent d'analyse</b><small>Opus, legacy en lecture seule, écrit sa sortie</small></div></div><pre>---
name: legacy-technical-analyzer
description: Reverse engineering complet du legacy (architecture,
  data flow, base de données, dépendances, déploiement)
tools: Read, Glob, Grep, Write
model: opus
---
<span></span>
# Analyse technique
<span></span>
Lire les chemins depuis CLAUDE.md.
<span></span>
## Étapes
1. Scanner la structure du projet SOURCE_PROJECT
2. Analyser le flux : routes → controllers → models → DB
3. Documenter le schéma de base de données
4. Identifier les dépendances externes
5. Produire un audit de dette technique
<span></span>
## Sortie
7 fichiers dans SOURCE_TECHNICAL_DIR :
00-index, 01-overview, 02-data-flow, 03-database,
04-dependencies, 05-deployment, 06-audit</pre><div class="tp"><b>Pourquoi Opus ?</b><p>Comprendre un codebase entier sans documentation, déduire l'architecture implicite. Sonnet ne produit pas la même profondeur.</p></div>
<p>L'agent réel n'a ni <code>Edit</code> ni <code>Bash</code> : voir l'encadré de <a href="#warn-002">WARN-002</a>.</p>
</div>
<div class="ag-2">
<div class="exm" id="exemple-2-agent-d-implementation-sonnet-tdd">
<div class="exm-h"><span class="exm-n">2</span><div><b>Exemple 2 : Agent d'implémentation</b><small>Sonnet, TDD</small></div></div><pre>---
name: backend-tasks-executor
description: Implémentation backend Test First via Docker
tools: Read, Glob, Grep, Write, Edit, Bash
model: sonnet
skills:
  - sym-api-conventions
  - sym-testing-conventions
---
<span></span>
# Implémentation TDD
<span></span>
Avant chaque tâche, lire la référence de la skill :
- create-entity.md, create-dto.md, create-controller.md
<span></span>
## Processus par tâche
1. Écrire le test → Red
2. Implémenter → Green
3. Refactorer
4. `docker compose exec -T app php bin/phpunit 2&gt;&amp;1`
5. Marquer "Processed" avec date et nb tests</pre></div>
<div class="exm" id="exemple-3-agent-de-diagnostic-haiku-rapide">
<div class="exm-h"><span class="exm-n">3</span><div><b>Exemple 3 : Agent de diagnostic</b><small>Haiku, rapide</small></div></div><pre>---
name: health-check
description: Vérification de cohérence du projet
tools: Read, Glob, Grep, Bash
model: haiku
---
<span></span>
Vérifier :
- [ ] Chemins CLAUDE.md existent
- [ ] Rules ciblent des globs valides
- [ ] Agents réfèrent des skills existantes
- [ ] Docker répond
- [ ] Spec OpenAPI valide (YAML)
<span></span>
Rapport : erreurs / avertissements / OK</pre></div>
</div>
<div class="exm" id="exemple-4-redacteur-de-tests-sonnet-generique">
<div class="exm-h"><span class="exm-n">4</span><div><b>Exemple 4 : Rédacteur de tests</b><small>Sonnet, générique</small></div></div>
<p>Agent qui <b>écrit</b> dans le code (d'où <code>Write</code> et <code>Edit</code>) mais sans <code>Bash</code> : il ne lance pas les tests, la conversation principale le fait après.</p><pre>---
name: test-writer
description: Écrit les tests manquants pour du code existant.
  À utiliser après l'ajout ou la modification d'une classe non couverte.
tools: Read, Glob, Grep, Write, Edit
model: sonnet
---
<span></span>
Pour chaque classe cible, et chaque méthode publique :
- un cas nominal, les cas limites, les cas d'erreur
- avec le framework et le nommage des tests déjà présents dans le projet
Ne pas modifier le code testé ; signaler tout bug trouvé au lieu de le corriger.</pre></div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Conception</p><ul>
<li>Une seule responsabilité par agent</li>
<li>Modèle adapté (<a href="#quel-modele-choisir">Sonnet par défaut, Opus complexe, Haiku simple</a>)</li>
<li>Outils limités au strict nécessaire</li>
<li><code>disallowedTools</code> si besoin d'exclure des outils spécifiques</li></ul></div>
<div class="chk-g"><p class="chk-h">Description &amp; délégation</p><ul>
<li>Description courte et spécifique : Claude l'utilise pour décider quand déléguer (voir <a href="#ecrire-une-bonne-description">Écrire une bonne description</a>)</li>
<li>Format de retour demandé : résumé court et structuré</li>
<li><code class="w">"Use proactively"</code> dans la description si délégation automatique souhaitée</li>
<li>Skills listées explicitement (pas d'héritage depuis la conversation parente)</li>
<li>Consignes clés et plan validé écrits dans le message de délégation ou la spec (l'agent ne voit pas la conversation)</li></ul></div>
<div class="chk-g"><p class="chk-h">Exécution</p><ul>
<li>Checkpoints entre étapes séquentielles</li>
<li>Relecture du résultat par un subagent en contexte neuf, limitée à la justesse et aux exigences</li>
<li><code>maxTurns</code> ≥ fichiers à lire + fichiers à écrire + 10, vérifié sur un vrai lancement ; à la limite, la sortie est marquée partielle (reprenable)</li>
<li><code>permissionMode</code> adapté (<code>plan</code> pour lecture seule, <code>dontAsk</code> pour CI, <code>auto</code> si le mode auto est disponible)</li></ul></div>
<div class="chk-g"><p class="chk-h">Maintenance</p><ul>
<li>Fichier versionné dans <code class="p">.claude/agents/</code> (partagé équipe)</li>
<li>Noms explicites ; <span class="hm-t">Chez nous</span>préfixe de domaine + rôle (<code>legacy-…</code>, <code>backend-tasks-…</code>, <code>frontend-tasks-…</code>)</li>
<li>Fichiers de sortie documentés dans le prompt</li>
<li><code class="w">memory: project</code> (ou <code>user</code>) si apprentissage entre sessions souhaité</li>
<li>Agents lancés en parallèle : un seul écrivain par fichier ; fichiers partagés mis à jour par l'orchestrateur</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/which-mechanism#agent-ou-workflow')"><b>Workflows</b><span>Orchestrer des dizaines d'agents avec un script déterministe.</span></a>
<a class="rf" href="https://code.claude.com/docs/en/model-config"><b>Model configuration</b><span>Choisir modèle et effort (doc officielle).</span></a>
<a class="rf" href="https://code.claude.com/docs/en/sub-agents"><b>Documentation officielle, Sub-agents</b><span>Lancement, imbrication, reprise, forks, scopes, agents intégrés, mémoire.</span></a>
</div>
<p><span class="hm-t">Chez nous</span>Skill <code>claude-code-parallel-agents</code> : la méthode complète pour lancer des agents en parallèle.</p>
<p class="src-note">Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/hooks')"><span>← Précédent</span><b>Hooks</b></a>
<a class="nx" :href="withBase('/concepts/mcp')"><span>Suivant →</span><b>MCP</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#quand-utiliser-un-subagent">Quand utiliser un subagent ?</a>
<a href="#bien-concevoir-ses-agents">Bien concevoir ses agents</a>
<a href="#la-configuration-reelle-du-projet">Nos 11 agents</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter</a>
<a href="#patterns-d-orchestration">Patterns d'orchestration</a>
<a href="#exemples-prets-a-l-emploi">Exemples prêts à l'emploi</a>
<a href="#avant-de-mettre-en-service">Avant de mettre en service</a>
<a href="#pour-aller-plus-loin">Pour aller plus loin</a>
</nav>
</aside>
</div>
</div>
<FondaSpy />
</div>
