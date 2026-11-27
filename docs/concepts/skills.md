---
layout: page
title: "Skills"
description: "La connaissance chargée à la demande : types de skills, invocation, nos 12 skills, évaluation, pièges, erreurs fréquentes et exemples."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Contexte</span><span aria-hidden="true">›</span><span>Skills</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/rules')" aria-label="Page précédente : Rules">‹</a><b>6 / 12</b><a class="pg-a" :href="withBase('/concepts/settings')" aria-label="Page suivante : Settings">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Contexte · 15 minutes · la connaissance chargée à la demande</span>
<h1 id="top">Skills<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Des modules de connaissances et des workflows réutilisables, au format <code>SKILL.md</code>, que Claude charge <b>seulement quand ils servent</b>. Cette page dit quel type de skill choisir, comment l'écrire pour qu'elle se déclenche, les erreurs à éviter, et montre les 12 skills réelles du projet de modernisation.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>La <code>description</code> décide du déclenchement</b> : ce que fait la skill et quand l'utiliser, avec des mots-clés précis.</li>
<li><b><code>SKILL.md</code> court, détail dans <code>references/</code></b> : le fichier entier est chargé à chaque invocation, les références seulement à la demande.</li>
<li><b>Une action à effets de bord se protège par <code class="w">disable-model-invocation: true</code></b> : <code class="w">user-invocable: false</code> masque seulement le menu <code>/</code>.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Modules de connaissances et workflows réutilisables au format <code>SKILL.md</code>.</p></div>
<div class="idc-i"><span class="idc-k">Où</span><p><code class="p">.claude/skills/&lt;nom&gt;/SKILL.md</code> (projet) ou <code class="p">~/.claude/skills/</code> (personnel).</p></div>
<div class="idc-i"><span class="idc-k">Taille idéale</span><p>&lt; 500 lignes pour <code>SKILL.md</code>, détail dans <code>references/</code>.</p></div>
<div class="idc-i idc-w"><span class="idc-k">Types</span><p>Contenu de <i>référence</i> (conventions) ou de <i>tâche</i> (workflow <code>/nom</code>). <span class="hm-t">Chez nous</span> appelés <a :href="withBase('/reference/glossary#skill-passive')">Passive</a> / <a :href="withBase('/reference/glossary#skill-launcher')">Launcher</a> dans ce projet.</p></div>
<div class="idc-i"><span class="idc-k">Standard</span><p><a href="https://agentskills.io">Agent Skills</a> : plus de 40 outils compatibles (Cursor, VS Code, Gemini CLI…).</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Une skill est un <b>dossier</b> dont le point d'entrée est <code>SKILL.md</code> : un <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a> (nom, description, réglages d'invocation) puis des instructions, avec des fichiers de support optionnels (<code>references/</code>, <code>scripts/</code>). Claude ne garde en permanence que <b>son nom et sa description</b> ; il charge le <code>SKILL.md</code> complet quand la skill est invoquée (par <code>/nom</code> ou parce que la description correspond à la demande), et les fichiers de <code>references/</code> seulement quand il en a besoin.</p>
<div class="duel duel-3">
<div class="du" style="--fc:#003CBE"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg></span><div><b>Passive</b><small>conventions chargées d'office</small></div></div><p>Claude la charge de lui-même quand le travail en cours le demande.</p><p class="sk-ex">ex. <code>sym-api-conventions</code></p></div>
<div class="du" style="--fc:#C81E5B"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m7 4 13 8-13 8z"></path></svg></span><div><b>Launcher</b><small>workflows lancés par <code>/nom</code></small></div></div><p>Vous décidez quand elle se lance.</p><p class="sk-ex">ex. <code>/deploy</code>, <code>/migrate</code></p></div>
<div class="du" style="--fc:#00287F"><div class="du-h"><span class="ico"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"></path></svg></span><div><b>Standard</b><small>les deux modes : auto + <code>/nom</code></small></div></div><p>Réglages par défaut : Claude ou vous pouvez la lancer.</p><p class="sk-ex">ex. <code>/explain-code</code></p></div>
</div>
<div class="sk-sup"><b>Fichiers de support</b><code>references/</code><code>scripts/</code><code>templates/</code><code>examples/</code><span>communs aux trois types</span></div><pre>---
name: sym-api-conventions
description: Conventions backend Symfony 7.4 du projet. À utiliser pour tout
  travail sur l'API REST backend.
user-invocable: false
---
Controller → Service → Repository → Entity. UUID pour toutes les clés primaires.
Créer une entité → [create-entity.md](references/create-entity.md)</pre><div class="tips">
<p><b>Convention de ce projet : Passive / Launcher</b></p>
<p>La documentation officielle distingue deux types de contenu : le contenu de <b>référence</b> (<i>reference content</i> : conventions, patterns, connaissances métier appliqués au travail en cours) et le contenu de <b>tâche</b> (<i>task content</i> : instructions pas à pas pour une action, souvent invoquée par <code>/nom</code> avec <code class="w">disable-model-invocation: true</code>). « Passive » et « Launcher » sont les noms que <b>ce projet</b> donne à ces deux types ; « Standard » désigne une skill laissée avec les réglages par défaut. Source : <a href="https://code.claude.com/docs/en/skills">Skills, Types of skill content</a>.</p>
</div>
<p><b>Quatre faits changent la façon de concevoir une skill :</b></p>
<ol class="fct">
<li><b>Sa <code>description</code> décide du déclenchement automatique.</b><span>C'est le seul texte que Claude voit avant de charger la skill : sans mots-clés précis, une skill passive ne se déclenche jamais.</span></li>
<li><b>Le <code>SKILL.md</code> entier est chargé à chaque invocation</b><span>Les <code>references/</code> seulement à la demande : le détail va dans <code>references/</code>, pas dans <code>SKILL.md</code>.</span></li>
<li><b>Après une <a :href="withBase('/reference/glossary#compaction')">compaction</a>, seuls les 5 000 premiers tokens de chaque skill sont ré-attachés</b><span>Les consignes importantes vont en haut du fichier.</span></li>
<li><b><code>allowed-tools</code> pré-approuve, il ne restreint pas</b><span>Les autres outils restent utilisables selon vos permissions. Pour retirer un outil, c'est <code>disallowed-tools</code> ou une <a :href="withBase('/reference/glossary#regles-de-permission')">règle <code>deny</code></a>.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (cycle de vie, structure, scopes, budget de la liste, skills intégrées, contrôle d'accès, dépannage) : <a href="https://code.claude.com/docs/en/skills">documentation officielle, Skills</a> · tous les champs et variables : <a href="https://code.claude.com/docs/en/skills#frontmatter-reference">Skills, frontmatter</a>.</p>
</div>
<h2 id="quel-type-choisir">Quel type choisir ?<a class="header-anchor" href="#quel-type-choisir" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="skill-vs-rule-vs-agent">Skill vs Rule vs Agent<a class="header-anchor" href="#skill-vs-rule-vs-agent" aria-hidden="true">#</a></h3>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Besoin</span><span>Composant</span><span>Pourquoi</span></div>
<div class="mtx-r"><span>Conventions de code (style, archi, nommage)</span><span><i class="w-cm">Skill passive</i></span><span>Chargée automatiquement, supporte les références</span></div>
<div class="mtx-r"><span>Rappel contextuel court (&lt; 30 lignes, repère recommandé)</span><span><a class="w-ctx" :href="withBase('/concepts/rules')">Rule</a></span><span>Plus léger, injection par <a :href="withBase('/reference/glossary#glob')">glob</a></span></div>
<div class="mtx-r"><span>Workflow multi-étapes (migration, déploiement)</span><span><i class="w-cm">Skill launcher</i></span><span>Orchestre des <a :href="withBase('/concepts/agents')">agents</a>, invocable par <code>/nom</code></span></div>
<div class="mtx-r"><span>Exécution d'une tâche atomique</span><span><a class="w-ctx" :href="withBase('/concepts/agents')">Agent</a></span><span>Contexte isolé, modèle dédié</span></div>
<div class="mtx-r"><span>Action ponctuelle (commit, test)</span><span><a class="w-ctx" :href="withBase('/concepts/commands')">Command</a> <i class="w-mm">ou skill launcher</i></span><span>Commands marchent toujours, skills recommandées</span></div>
</div>
<h3 id="passive-vs-launcher">Passive vs Launcher<a class="header-anchor" href="#passive-vs-launcher" aria-hidden="true">#</a></h3>
<div class="ask"><span class="ask-k">La question à se poser</span><p>La skill contient-elle des instructions d'exécution ?</p></div>
<ol class="ans">
<li><span class="if"><b>Oui</b> (déployer, migrer, commiter…)</span><span class="then"><b>Launcher</b> (<code class="w">disable-model-invocation: true</code>). Raison : on veut contrôler <b>quand</b> ça se lance.</span></li>
<li><span class="if"><b>Non</b> (conventions, patterns, contexte métier…)</span><span class="then"><b>Passive</b> (<code class="w">user-invocable: false</code>). Raison : Claude doit connaître ça <b>automatiquement</b>.</span></li>
</ol>
<h3 id="matrice-de-visibilite">Matrice de visibilité<a class="header-anchor" href="#matrice-de-visibilite" aria-hidden="true">#</a></h3>
<div class="mtx sk-m4">
<div class="mtx-r mtx-hd"><span>Configuration</span><span>Utilisateur voit <code>/nom</code></span><span>Claude charge auto</span><span>Cas d'usage</span></div>
<div class="mtx-r"><span>(défaut)</span><span data-l="/nom visible"><span class="sk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Oui</span></span><span data-l="Chargement auto"><span class="sk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Oui</span></span><span>Skill polyvalente</span></div>
<div class="mtx-r"><span><code class="w">disable-model-invocation: true</code></span><span data-l="/nom visible"><span class="sk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Oui</span></span><span data-l="Chargement auto"><span class="sk-ko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>Non</span></span><span>Déploiement, commit, actions à risque</span></div>
<div class="mtx-r"><span><code class="w">user-invocable: false</code></span><span data-l="/nom visible"><span class="sk-ko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg>Non</span></span><span data-l="Chargement auto"><span class="sk-ok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Oui</span></span><span>Conventions, contexte métier</span></div>
</div>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b>Skill appelée par un pipeline</b> : une skill lancée par une autre skill ne doit <b>pas</b> avoir <code class="w">disable-model-invocation: true</code>, Claude ne pourrait plus l'invoquer depuis le pipeline. <span class="hm-t">Chez nous</span><code>mod-generate-visualization</code> est appelée par <code>mod-analyze-legacy</code>, <code>mod-generate-docs</code> par <code>mod-migrate-feature</code>.</p>
</div>
<h3 id="skill-dans-un-subagent-ou-subagent-avec-skills">Skill dans un subagent ou subagent avec skills ?<a class="header-anchor" href="#skill-dans-un-subagent-ou-subagent-avec-skills" aria-hidden="true">#</a></h3>
<p>Deux directions pour combiner skills et agents :</p>
<div class="cmp">
<div class="cmp-r cmp-hd"><span>Approche</span><span>Skill avec <code class="w">context: fork</code></span><span><a :href="withBase('/concepts/agents')">Subagent</a> avec <code>skills:</code></span></div>
<div class="cmp-r"><span>System prompt</span><span>Depuis le type d'agent (<code>Explore</code>, <code>Plan</code>…)</span><span>Corps markdown du subagent</span></div>
<div class="cmp-r"><span>Tâche</span><span>Contenu du <code>SKILL.md</code></span><span>Message de délégation de Claude</span></div>
<div class="cmp-r"><span>Charge aussi</span><span><code>CLAUDE.md</code>, sauf avec <code>Explore</code> et <code>Plan</code> qui ne le chargent pas</span><span>Skills préchargées + <code>CLAUDE.md</code></span></div>
</div>
<p>Avec <code class="w">context: fork</code>, <b>vous</b> écrivez la tâche dans la skill et choisissez un agent pour l'exécuter. Avec un subagent qui déclare <code>skills:</code>, <b>l'agent</b> contrôle le prompt et utilise les skills comme contexte de référence : il reçoit leur contenu <b>complet</b> au démarrage, pas seulement la description.</p>
</div>
<h2 id="bien-concevoir-ses-skills">Bien concevoir ses skills<a class="header-anchor" href="#bien-concevoir-ses-skills" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="tps">
<div class="tp"><b id="organisation-par-prefixe">Organisation par préfixe</b><p>Claude Code ne découvre les skills qu'au premier niveau (<code class="p">.claude/skills/&lt;nom&gt;/SKILL.md</code>) : les sous-dossiers de namespace ne sont pas chargés. Le regroupement se fait donc par <b>préfixe</b> dans le nom du dossier. <span class="hm-t">Chez nous</span>les préfixes <code>sym-</code>, <code>front-</code>, <code>mod-</code>, <code>claude-code-</code> sont une convention du projet, pas une règle de Claude Code.</p></div>
<div class="tp"><b id="pattern-de-sortie-visuelle">Pattern de sortie visuelle</b><p>Une skill peut embarquer des scripts qui génèrent des fichiers HTML interactifs (arbres, graphes, dashboards). Le script est dans <code>scripts/</code>, la skill l'invoque via Bash, et le résultat est un fichier HTML autonome ouvrable dans le navigateur.</p></div>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">Nos 12 skills<a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg><span>Chez nous · les 12 skills du projet de modernisation, telles qu'elles sont configurées dans <code>.claude/skills/</code></span></p>
<div class="stt">
<div><b>12</b><span>skills</span></div>
<div><b>6</b><span>passives</span></div>
<div><b>2</b><span>launchers</span></div>
<div><b>4</b><span>standard</span></div>
<div><b>52</b><span>fichiers <code>references/</code></span></div>
</div>
<div class="sk-ros">
<div class="sk-g" style="--fc:#003CBE">
<p class="sk-gh"><b>Passive</b><span>conventions, préchargées par les agents</span></p>
<div class="sk-cs">
<div class="sk-c"><code class="p">sym-api-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>133</b>lignes de <code>SKILL.md</code></span><span><b>15</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:133"><i></i></span><p class="sk-pre">Préchargée par <code>backend-tasks-*</code>, <code>conformity-reporter</code></p></div>
<div class="sk-c"><code class="p">sym-testing-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>133</b>lignes de <code>SKILL.md</code></span><span><b>3</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:133"><i></i></span><p class="sk-pre">Préchargée par <code>backend-tasks-*</code>, <code>conformity-reporter</code></p></div>
<div class="sk-c"><code class="p">front-app-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>169</b>lignes de <code>SKILL.md</code></span><span><b>9</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:169"><i></i></span><p class="sk-pre">Préchargée par <code>frontend-tasks-*</code>, <code>conformity-reporter</code></p></div>
<div class="sk-c"><code class="p">front-testing-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>204</b>lignes de <code>SKILL.md</code></span><span><b>3</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:204"><i></i></span><p class="sk-pre">Préchargée par <code>frontend-tasks-*</code>, <code>conformity-reporter</code></p></div>
<div class="sk-c"><code class="p">front-design-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>95</b>lignes de <code>SKILL.md</code></span><span><b>0</b>fichier <code>references/</code></span></div><span class="sk-bar" style="--v:95"><i></i></span><p class="sk-pre">Préchargée par <code>frontend-tasks-*</code></p></div>
<div class="sk-c"><code class="p">mod-conformity-conventions</code><p class="sk-set"><code class="w">user-invocable: false</code></p><div class="sk-mt"><span><b>143</b>lignes de <code>SKILL.md</code></span><span><b>4</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:143"><i></i></span><p class="sk-pre">Préchargée par <code>conformity-reporter</code></p></div>
</div>
</div>
<div class="sk-g" style="--fc:#C81E5B">
<p class="sk-gh"><b>Launcher</b><span>pipelines lancés par l'utilisateur</span></p>
<div class="sk-cs">
<div class="sk-c"><code class="p">mod-analyze-legacy</code><p class="sk-set"><code class="w">disable-model-invocation: true</code> + <code>argument-hint</code></p><div class="sk-mt"><span><b>117</b>lignes de <code>SKILL.md</code></span><span><b>0</b>fichier <code>references/</code></span></div><span class="sk-bar" style="--v:117"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
<div class="sk-c"><code class="p">mod-migrate-feature</code><p class="sk-set"><code class="w">disable-model-invocation: true</code> + <code>argument-hint</code></p><div class="sk-mt"><span><b>249</b>lignes de <code>SKILL.md</code></span><span><b>0</b>fichier <code>references/</code></span></div><span class="sk-bar" style="--v:249"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
</div>
</div>
<div class="sk-g" style="--fc:#00287F">
<p class="sk-gh"><b>Standard</b><span>réglage par défaut : Claude ou l'utilisateur peut les lancer</span></p>
<div class="sk-cs">
<div class="sk-c"><code class="p">claude-code-skill-command-model</code><p class="sk-set">(défaut) + <code>argument-hint</code></p><div class="sk-mt"><span><b>127</b>lignes de <code>SKILL.md</code></span><span><b>3</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:127"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
<div class="sk-c"><code class="p">mod-generate-visualization</code><p class="sk-set">(défaut) + <code>argument-hint</code></p><div class="sk-mt"><span><b>121</b>lignes de <code>SKILL.md</code></span><span><b>1</b>fichier <code>references/</code></span></div><span class="sk-bar" style="--v:121"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
<div class="sk-c"><code class="p">mod-generate-docs</code><p class="sk-set">(défaut) + <code>argument-hint</code></p><div class="sk-mt"><span><b>200</b>lignes de <code>SKILL.md</code></span><span><b>14</b>fichiers <code>references/</code></span></div><span class="sk-bar" style="--v:200"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
<div class="sk-c"><code class="p">claude-code-parallel-agents</code><p class="sk-set">(défaut)</p><div class="sk-mt"><span><b>164</b>lignes de <code>SKILL.md</code></span><span><b>0</b>fichier <code>references/</code></span></div><span class="sk-bar" style="--v:164"><i></i></span><p class="sk-pre">Préchargée par aucun agent</p></div>
</div>
</div>
<p class="sk-leg">La barre rapporte la longueur du <code>SKILL.md</code> au plafond recommandé de 500 lignes.</p>
</div>
<p><b>Ce qu'il faut y lire</b> : <b>aucun <code>SKILL.md</code> ne dépasse 250 lignes</b>, le volume est dans les 52 fichiers de <code>references/</code> ; les conventions sont <b>préchargées</b> dans les agents par <code>skills:</code> plutôt qu'écrites dans leur prompt (voir <a href="#warn-006">WARN-006</a>) ; les deux skills appelées par un pipeline (<code>mod-generate-visualization</code>, <code>mod-generate-docs</code>) restent en réglage par défaut pour que Claude puisse les invoquer.</p>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b><code>allowed-tools</code> n'est pas une restriction</b><p>Voir le fait n°4 de <a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>.</p></div>
<div class="pit-i"><b><code class="w">user-invocable: false</code> masque seulement le menu <code>/</code></b><p>Claude peut toujours invoquer la skill. Seul <code class="w">disable-model-invocation: true</code> l'en empêche, et ce réglage empêche aussi de la <b>précharger dans un subagent</b> et de l'exécuter depuis une <b>tâche planifiée</b>.</p></div>
<div class="pit-i"><b>Un sous-dossier de regroupement n'est pas découvert</b><p>Par exemple <code class="p">.claude/skills/backend/api/SKILL.md</code> : regrouper par préfixe.</p></div>
<div class="pit-i"><b>Un YAML mal formé est silencieux</b><p>La skill se charge sans métadonnées, <code>/nom</code> marche encore mais le déclenchement automatique ne marche plus. Vérifier avec <code class="w">claude --debug</code>.</p></div>
<div class="pit-i"><b>Trop de skills = descriptions retirées sans message</b><p>Voir <a href="#warn-005">WARN-005</a>.</p></div>
<div class="pit-i"><b>Une skill qui porte le nom d'une skill intégrée la remplace</b><p>Mais pas son alias (<code>code-review</code> remplace <code>/code-review</code>, pas <code>/review</code>).</p></div>
<div class="pit-i"><b><code>name</code> et <code>description</code> sont requis par le <a href="https://agentskills.io/specification">standard Agent Skills</a></b><p>Mais optionnels dans Claude Code (déduits du dossier et de la première ligne) : les renseigner toujours pour qu'une skill reste portable vers d'autres outils.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/skills">documentation officielle, Skills</a>.</p>
</div>
<h2 id="evaluer-une-skill">Évaluer une skill<a class="header-anchor" href="#evaluer-une-skill" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Une skill se teste comme du code : on vérifie qu'elle <b>change</b> le comportement de Claude, et dans le bon sens. Démarche recommandée par Anthropic (<a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#evaluation-and-iteration">Evaluation and iteration</a>) :</p>
<ol class="stg">
<li><span class="stg-s">1 · Scénarios d'abord</span><span class="stg-w">Faire tourner Claude sans la skill sur des tâches représentatives, noter les échecs, en tirer au moins <b>trois scénarios</b> de test.</span></li>
<li><span class="stg-s">2 · Baseline sans la skill</span><span class="stg-w">Lancer chaque prompt dans une <b>session neuve</b> avec la skill, puis avec la skill coupée (<code>"off"</code> dans <code>skillOverrides</code>), et comparer. Une session neuve évite que le contexte de rédaction masque les trous des instructions (<a href="https://code.claude.com/docs/en/skills">Skills</a>).</span></li>
<li><span class="stg-s">3 · Instructions minimales</span><span class="stg-w">Écrire juste ce qu'il faut pour passer les scénarios, puis itérer.</span></li>
<li><span class="stg-s">4 · Plusieurs modèles</span><span class="stg-w">Tester avec chaque modèle visé (Haiku : assez guidé ? Opus : pas trop expliqué ?).</span></li>
</ol>
<div class="tips">
<p><b>Automatiser avec le plugin <code>skill-creator</code></b></p>
<p><code class="w">/plugin install skill-creator@claude-plugins-official</code> ajoute des cas de test (<code>evals/evals.json</code>), des exécutions isolées par subagent, une notation, un benchmark <b>avec / sans la skill</b>, une comparaison A/B de deux versions et un réglage de la <code>description</code> (prompts qui doivent / ne doivent pas déclencher). Pour une skill de plugin, la baseline se fait avec <code class="w">claude plugin eval</code>.</p>
</div>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Skill trop longue<a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (règle des 500 lignes), appliquée aux 12 skills du projet.</p>
<p>Au-delà de 500 lignes, <code>SKILL.md</code> sature le contexte à chaque invocation, même pour les parties non pertinentes.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>&lt;!-- ❌ MAUVAIS — 2000 lignes dans SKILL.md --&gt;
---
name: sym-api-conventions
---
## Architecture (200 lignes...)
## Entités (300 lignes...)
## DTOs (400 lignes...)</pre><p>2000 lignes chargées en entier à chaque fois, même quand seule l'architecture est nécessaire.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>&lt;!-- ✅ BON — SKILL.md court + references --&gt;
---
name: sym-api-conventions
---
## Architecture
Controller → Service → Repository → Entity
## Voir les détails
- [create-entity.md](references/create-entity.md)
- [create-dto.md](references/create-dto.md)</pre><p>Claude charge les fichiers de référence à la demande, uniquement quand le contexte l'exige.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Description vague ou manquante<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle (Skill authoring best practices).</p>
<p>Claude utilise la <code>description</code> pour décider automatiquement quand charger une skill passive : sans description précise, la skill n'est jamais déclenchée.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ MAUVAIS — Claude ne sait pas quand charger
---
name: helper
---</pre><p>Sans description, Claude ne peut pas associer la skill à un contexte d'utilisation.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ BON — Ce que fait la skill + quand l'utiliser, à la 3e personne
---
name: sym-api-conventions
description: Fournit les conventions backend Symfony (architecture REST,
  DTOs, repositories avec filtrage, gestion d'exceptions). À utiliser pour
  toute création ou modification de code dans l'API REST backend.
---</pre><p>La description est injectée dans le prompt système : Anthropic recommande d'y dire <b>ce que fait</b> la skill <b>et quand</b> l'utiliser (« Use when… »), avec des mots-clés précis, <b>à la 3e personne</b> (« Génère… », pas « Je peux… » ni « Vous pouvez… »). Source : <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#writing-effective-descriptions">Skill authoring best practices, Writing effective descriptions</a>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Launcher sans protection<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle ; règle du projet (<code>mod-analyze-legacy</code> et <code>mod-migrate-feature</code> sont en <code class="w">disable-model-invocation: true</code>).</p>
<p>Sans <code class="w">disable-model-invocation: true</code>, Claude peut déclencher une skill launcher de manière autonome, y compris des actions à effets de bord.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ DANGEREUX — Claude peut déployer seul
---
name: deploy
description: Déploie l'application en production
---</pre><p>Claude peut décider de déployer parce que « le code a l'air prêt », sans action humaine.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ SÉCURISÉ — Contrôle humain obligatoire
---
name: deploy
description: Déploie l'application en production
disable-model-invocation: true
---</pre><p>Avec <code class="w">disable-model-invocation: true</code>, la skill ne peut être invoquée que par l'utilisateur explicitement.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Duplication skill / rule<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : règle du projet (les rules <code>symfony-api</code> et <code>frontend</code> renvoient aux skills au lieu de recopier les conventions).</p>
<p>Maintenir le même contenu dans une <a :href="withBase('/concepts/rules')">rule</a> et une skill crée deux sources de vérité qui divergent lors des mises à jour.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ MAUVAIS — Même contenu à 2 endroits
rules/backend.md                   → UUID, commandes Docker...
skills/sym-api-conventions/SKILL.md → UUID, commandes Docker...</pre><p>Une mise à jour dans l'un n'est pas répercutée dans l'autre : désynchronisation garantie.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ BON — La rule délègue, la skill détaille
rules/backend.md                   → "Charger la skill sym-api-conventions. Rappels : Docker, TDD."
skills/sym-api-conventions/SKILL.md → (détail complet)</pre><p>La rule pointe vers la skill. Un seul endroit à maintenir pour le contenu détaillé.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Budget de contexte dépassé<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : documentation officielle.</p>
<p>Claude Code charge la liste des noms et descriptions de skills dans un budget d'environ 1 % de la fenêtre de contexte. Quand la liste déborde, il retire les descriptions des skills les moins utilisées : leurs noms restent listés, mais sans les mots-clés qui permettent à Claude de les déclencher automatiquement.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><p>Une skill passive ne se déclenche plus, et aucun message n'apparaît dans la session : l'avertissement n'est écrit que dans le log de debug (<code class="w">claude --debug</code>).</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><p><code>/doctor</code> estime le coût de la liste et ses plus gros contributeurs ; <code>/skill-doctor</code> identifie les skills à désactiver. Ensuite : raccourcir les descriptions (cas d'usage principal en premier), passer les skills peu prioritaires en <code>"name-only"</code> dans <code>skillOverrides</code>, ou relever le budget avec <code>skillListingBudgetFraction</code>. Voir <a href="https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short">Skill descriptions are cut short</a>.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-006"><span class="wrn-id">WARN-006</span>Conventions écrites dans le prompt d'un agent<a class="header-anchor" href="#warn-006" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet.</p>
<p>Des conventions recopiées dans le corps d'un agent sont mal suivies, et doivent être maintenues dans chaque agent qui en a besoin.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre>&lt;!-- ❌ — Conventions noyées dans le prompt de l'agent --&gt;
---
name: backend-tasks-executor
---
Utiliser des UUID, des DTOs, PSR-12, le pattern Controller → Service...
(+ 200 lignes de conventions, recopiées aussi dans le planner)</pre><p>Constat du projet : ces conventions étaient ignorées par les agents.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre>&lt;!-- ✅ — Conventions dans une skill, préchargée par les agents --&gt;
---
name: backend-tasks-executor
skills:
  - sym-api-conventions      # SKILL.md court + 15 references/
  - sym-testing-conventions
---
Avant chaque tâche, lire la référence de la skill correspondante.</pre><p>Une seule source pour les conventions, partagée par tous les agents qui la déclarent dans <code>skills:</code>.</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm" id="exemple-1-skill-passive-conventions-api">
<div class="exm-h"><span class="exm-n">1</span><div><b>Skill passive : conventions API</b><small><span class="hm-t">Chez nous</span>version simplifiée de la skill réelle <code>sym-api-conventions</code></small></div></div><pre>---
name: sym-api-conventions
description: Fournit les conventions backend Symfony 7.4 du projet
  (architecture, patterns, standards). À utiliser pour tout travail sur
  l'API REST backend.
user-invocable: false
---
<span></span>
# Conventions API Symfony
<span></span>
## Architecture
Controller → Service → Repository → Entity
<span></span>
## Spécificités du projet
- UUID pour toutes les clés primaires
- Toutes les commandes via Docker :
  `docker compose exec -T app [cmd] 2&gt;&amp;1`
<span></span>
## Références détaillées
- Créer une entité → [create-entity.md](references/create-entity.md)
- Créer un DTO → [create-dto.md](references/create-dto.md)
- Créer un controller → [create-controller.md](references/create-controller.md)</pre><p><b>15 fichiers de référence</b> couvrent chaque pattern en détail.</p>
<div class="tps">
<div class="tp"><b>N'écrire que ce que Claude ne sait pas</b><p>PSR-12 ou « camelCase pour les méthodes » sont des conventions standard que Claude connaît déjà : les répéter coûte des tokens à chaque invocation sans rien changer. Gardez ce qui est propre au projet (UUID, Docker). Source : <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices#concise-is-key">Concise is key</a>, « Only add context Claude doesn't already have ».</p></div>
<div class="tp"><b>Pourquoi passive ?</b><p>Les conventions ne sont pas une action. Claude doit les connaître quand il travaille sur le backend, pas sur demande de l'utilisateur : avec <code class="w">user-invocable: false</code>, <code>sym-api-conventions</code> n'apparaît pas dans le menu <code>/</code>.</p></div>
</div>
</div>
<div class="exm" id="exemple-2-skill-launcher-migration-e2e">
<div class="exm-h"><span class="exm-n">2</span><div><b>Skill launcher : migration E2E</b><small><span class="hm-t">Chez nous</span>version simplifiée de la skill réelle <code>mod-migrate-feature</code></small></div></div>
<details class="exm-d"><summary>Voir le <code>SKILL.md</code> complet</summary><pre>---
name: mod-migrate-feature
description: Migre une feature legacy de bout en bout vers la stack moderne
  (specs, planification, implémentation TDD, conformité).
disable-model-invocation: true
argument-hint: "[nom-feature]"
---
<span></span>
# Migration de $ARGUMENTS
<span></span>
## Étape 0 : Prérequis
Vérifier que BACKEND_TARGET et FRONTEND_TARGET existent.
Sinon : STOP, proposer `/dev:install-stack backend|frontend`.
<span></span>
## Étape 1 : Spécification détaillée
Lancer l'agent `legacy-feature-analyzer` sur la feature $ARGUMENTS.
**Checkpoint** : vérifier que `FEATURE_SPECS_DIR/$ARGUMENTS_spec.md` existe.
<span></span>
## Étape 2 : Planification (SÉQUENTIELLE)
1. `backend-tasks-planner` (tâches + spec OpenAPI)
2. `frontend-tasks-planner` (basé sur OPENAPI_SPEC)
**Checkpoint** : les fichiers _analysis.md existent.
<span></span>
## Étape 3 : Implémentation TDD
1. `backend-tasks-executor` (tests avant code)
2. `frontend-tasks-executor` (appels HTTP directs)
**Checkpoint** : tous les tests passent.
<span></span>
## Étape 4 : Conformité
Lancer `conformity-reporter`. Ne JAMAIS écraser — créer V2, V3...
<span></span>
## Étape 5 : Boucle qualité (1 seule passe de correction puis rapport V2)
Si score &lt; 80/100 : relancer l'executor + conformity-reporter (V2).
Si V2 &lt; 80/100 : STOP — intervention humaine requise.
<span></span>
## Étape 6 : Sync wiki (si le dossier wiki existe)
Lancer `/mod-generate-docs $ARGUMENTS`.</pre></details>
<p>Reprise après échec : la skill ne prend qu'un argument, le nom de la feature (aucun argument pour choisir l'étape de départ). En cas d'échec, elle indique de relancer <code class="w">/mod-migrate-feature &lt;feature&gt;</code>, qui reprend depuis l'étape échouée.</p>
<div class="warnx">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"></path><path d="M12 9v4M12 17h.01"></path></svg>
<p><b><code class="w">disable-model-invocation: true</code></b> : TOUJOURS mettre <code>true</code> pour les workflows avec effets de bord. On ne veut pas que Claude lance une migration parce qu'il « pense que c'est pertinent ».</p>
</div>
</div>
<div class="exm" id="exemple-3-skill-avec-injection-dynamique">
<div class="exm-h"><span class="exm-n">3</span><div><b>Skill avec injection dynamique</b><small>du contexte live injecté avant l'envoi au modèle</small></div></div><pre>---
name: pr-summary
description: Résume les changements d'une pull request et signale les risques.
  À utiliser quand l'utilisateur demande un résumé ou une revue rapide de PR.
context: fork
agent: Explore
allowed-tools: Bash(gh *)
---
<span></span>
## Contexte de la PR
- Diff : !`gh pr diff`
- Commentaires : !`gh pr view --comments`
- Fichiers modifiés : !`gh pr diff --name-only`
<span></span>
## Tâche
Résumer cette PR en 3-5 points. Identifier les risques.</pre><div class="tips">
<p><b>Injection dynamique</b></p>
<p>La syntaxe <code>!`commande`</code> exécute la commande AVANT l'envoi au modèle. Claude reçoit le résultat, pas la commande. Idéal pour du contexte live (diff de PR, git log, état d'une API).</p>
</div>
</div>
<div class="exm" id="exemple-4-skill-avec-script-integre">
<div class="exm-h"><span class="exm-n">4</span><div><b>Skill avec script intégré</b><small>le pattern de sortie visuelle</small></div></div><pre>---
name: codebase-visualizer
description: Génère une visualisation interactive de la structure du projet
allowed-tools: Bash(python *)
disable-model-invocation: true
---
<span></span>
# Visualisation du codebase
<span></span>
Exécuter le script :
`python ${CLAUDE_SKILL_DIR}/scripts/visualize.py .`
<span></span>
Le script génère `codebase-map.html` et l'ouvre dans le navigateur.</pre></div>
<div class="exm" id="exemple-5-skill-launcher-arguments-positionnels">
<div class="exm-h"><span class="exm-n">5</span><div><b>Skill launcher : arguments positionnels</b><small><code>$0</code>, <code>$1</code>…</small></div></div>
<p><code class="w">/toggle-feature new-checkout off</code> → <code>$0</code> = <code>new-checkout</code>, <code>$1</code> = <code>off</code> (voir <a href="https://code.claude.com/docs/en/skills#available-string-substitutions">variables de substitution</a>).</p><pre>---
name: toggle-feature
description: Active ou désactive un feature flag
disable-model-invocation: true
argument-hint: "[flag-name] [on|off]"
---
<span></span>
1. Vérifier que le flag `$0` existe dans la config
2. Passer sa valeur à `$1`
3. Lancer les tests de smoke ; si KO, annuler le changement et s'arrêter
4. Proposer à l'utilisateur de lancer `/dev:commit`</pre><p>L'étape 4 ne lance pas <code>/dev:commit</code> elle-même : ce command est en <code class="w">disable-model-invocation: true</code>, Claude ne peut donc pas l'invoquer.</p>
</div>
<h3 id="exemples-de-reference">Exemples de référence<a class="header-anchor" href="#exemples-de-reference" aria-hidden="true">#</a></h3>
<p>Plutôt que de recopier de longs exemples, partir de skills publiées et maintenues par Anthropic :</p>
<div class="rfs">
<a class="rf" href="https://code.claude.com/docs/en/best-practices#create-skills"><b><code>fix-issue</code> (best practices Claude Code)</b><span>Skill de tâche minimale : <code class="w">disable-model-invocation: true</code>, <code>$ARGUMENTS</code>, étapes numérotées jusqu'à la vérification (tests, lint).</span></a>
<a class="rf" href="https://github.com/anthropics/skills/tree/main/skills/pdf"><b><code>anthropics/skills</code> → <code>pdf</code></b><span><code>SKILL.md</code> court qui renvoie vers des fichiers de référence et des scripts (divulgation progressive).</span></a>
<a class="rf" href="https://github.com/anthropics/skills/tree/main/skills/skill-creator"><b><code>anthropics/skills</code> → <code>skill-creator</code></b><span>Skill qui aide à écrire, tester et améliorer d'autres skills.</span></a>
</div><pre>&lt;!-- .claude/skills/fix-issue/SKILL.md (extrait des best practices) --&gt;
---
name: fix-issue
description: Fix a GitHub issue
disable-model-invocation: true
---
Analyze and fix the GitHub issue: $ARGUMENTS.
1. Use `gh issue view` to get the issue details
...
5. Write and run tests to verify the fix</pre></div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu &amp; type</p><ul>
<li>Description : ce que fait la skill <b>et</b> quand l'utiliser, à la 3e personne, mots-clés naturels</li>
<li>Type correct (<a href="#passive-vs-launcher">arbre de décision</a>)</li>
<li><code class="w">disable-model-invocation: true</code> pour les actions à risque</li>
<li>Skill appelée par le pipeline ou préchargée par un agent (<code>skills:</code>) : sans <code>disable-model-invocation</code></li>
<li><code>SKILL.md</code> &lt; 500 lignes, détail dans <code>references/</code></li>
<li>Rien que Claude sait déjà (standards du langage, explications génériques)</li>
<li>Fichiers de référence liés <b>directement</b> depuis <code>SKILL.md</code> (un seul niveau de profondeur)</li>
<li>Table des matières en tête des fichiers de référence de plus de 100 lignes</li>
<li>Pas d'information datée (« avant août 2025… ») ou alors dans une section « anciens patterns »</li></ul></div>
<div class="chk-g"><p class="chk-h">Cohérence projet</p><ul>
<li>Pas de duplication avec une <a :href="withBase('/concepts/rules')">rule</a> existante (voir <a href="#warn-004">WARN-004</a>)</li>
<li>Préfixe cohérent (<span class="hm-t">Chez nous</span><code>sym-</code>, <code>front-</code>, <code>mod-</code>)</li>
<li>Skills listées dans les agents qui en ont besoin (<code>skills:</code>)</li>
<li>Conventions dans une skill préchargée, pas recopiées dans le prompt des agents (<a href="#warn-006">WARN-006</a>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Sécurité &amp; visibilité</p><ul>
<li><code>allowed-tools</code> limité au strict nécessaire</li>
<li><code class="w">context: fork</code> si la skill doit tourner en isolation</li>
<li><a :href="withBase('/concepts/settings')">Permissions</a> deny configurées si besoin (<code class="w">Skill(name *)</code>)</li>
<li>Skill tierce (dépôt public, collègue) <b>lue en entier</b> avant usage : <code>SKILL.md</code>, scripts et injections <code>!`…`</code> s'exécutent avec vos droits</li></ul></div>
<div class="chk-g"><p class="chk-h">Validation</p><ul>
<li>Testée par <code>/nom</code> (launcher, standard) et en déclenchement automatique par un message libre qui correspond à la description (passive, standard)</li>
<li>Au moins trois scénarios comparés avec / sans la skill (<a href="#evaluer-une-skill">Évaluer une skill</a>)</li>
<li>Testée avec chaque modèle visé</li>
<li>Budget vérifié (<code>/context</code>, <code>/doctor</code> ; avertissement dans <code class="w">claude --debug</code>)</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/commands')"><b>Commands</b><span>Le format historique et comment en sortir.</span></a>
<a class="rf" href="https://code.claude.com/docs/en/skills"><b>Documentation officielle, Skills</b><span>Cycle de vie, structure, scopes, budget, skills intégrées, frontmatter.</span></a>
<a class="rf" href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"><b>Skill authoring best practices</b><span>Descriptions, concision, divulgation progressive, évaluation.</span></a>
</div>
<p><span class="hm-t">Chez nous</span>la skill <code>claude-code-skill-command-model</code> classe un nouveau workflow en skill ou en command et audite <code>.claude/</code>.</p>
<p class="src-note"><a href="https://agentskills.io">Standard Agent Skills</a> · <a href="https://agentskills.io/specification">Spécification du format</a> · <a href="https://github.com/anthropics/skills">Exemples de skills Anthropic</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/rules')"><span>← Précédent</span><b>Rules</b></a>
<a class="nx" :href="withBase('/concepts/settings')"><span>Suivant →</span><b>Settings</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#quel-type-choisir">Quel type choisir ?</a>
<a href="#bien-concevoir-ses-skills">Bien concevoir ses skills</a>
<a href="#la-configuration-reelle-du-projet">Nos 12 skills</a>
<a href="#pieges-a-connaitre">Pièges à connaître</a>
<a href="#evaluer-une-skill">Évaluer une skill</a>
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
