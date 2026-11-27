---
layout: page
title: "Rules"
description: "Des consignes ciblées, chargées quand Claude touche certains fichiers : quand les utiliser, nos 7 rules, pièges, erreurs fréquentes et exemples."
---

<script setup>
import { withBase } from 'vitepress'
</script>

<!-- Page générée depuis la planche validée (artifact « Planches menu Fonda-Code ») ; le texte reste ici, donc cherchable. -->
<div class="fcx">
<div class="fc th-light">
<div class="body doc cx3">
<main class="ct">
<div class="crow"><p class="crumb"><a :href="withBase('/introduction/')">Concepts</a><span aria-hidden="true">›</span><span>Contexte</span><span aria-hidden="true">›</span><span>Rules</span></p><span class="pg"><a class="pg-a" :href="withBase('/concepts/claude-md')" aria-label="Page précédente : CLAUDE.md">‹</a><b>5 / 12</b><a class="pg-a" :href="withBase('/concepts/skills')" aria-label="Page suivante : Skills">›</a></span></div>
<header class="dh">
<span class="chip"><i aria-hidden="true"></i>Contexte · 12 minutes · la consigne qui suit les fichiers</span>
<h1 id="top">Rules<a class="header-anchor" href="#top" aria-hidden="true">#</a></h1>
<p class="lead">Les fichiers de <code class="p">.claude/rules/</code> que Claude Code <b>injecte automatiquement</b> dans le contexte, à chaque session ou seulement quand Claude touche certains fichiers. Cette page dit quand choisir une rule plutôt que CLAUDE.md ou une skill, montre les 7 rules réelles du projet et leurs globs, puis les pièges qu'elles illustrent.</p>
<div class="retain">
<p class="retain-h">À retenir</p>
<ol>
<li><b>Une rule à <code>paths</code> se charge au premier contact</b> avec un fichier correspondant, puis reste jusqu'à la prochaine compaction ; sans <code>paths</code>, elle coûte comme une ligne de <code>CLAUDE.md</code>.</li>
<li><b>Du contexte, pas une barrière</b> : une rule « lecture seule » ne bloque rien sans un <code>deny</code> dans <code>settings.json</code>.</li>
<li><b>Courte, un sujet par fichier</b> : la rule rappelle, la skill détaille. Un glob faux ne produit aucune erreur.</li>
</ol>
</div>
</header>
<h2 id="en-bref">En bref<a class="header-anchor" href="#en-bref" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="idc">
<div class="idc-i"><span class="idc-k">Quoi</span><p>Instructions injectées automatiquement dans le contexte de Claude.</p></div>
<div class="idc-i"><span class="idc-k">Déclenchement</span><p>Par motif <a :href="withBase('/reference/glossary#glob')">glob</a> (<code>paths:</code>) ou global (sans <code>paths</code>).</p></div>
<div class="idc-i"><span class="idc-k">Taille</span><p>Courte, un sujet par fichier : déléguer les procédures aux skills.</p></div>
<div class="idc-i idc-w"><span class="idc-k">Où</span><p><code class="p">.claude/rules/&lt;nom&gt;.md</code> (projet) ou <code class="p">~/.claude/rules/</code> (utilisateur).</p></div>
<div class="idc-i idc-w"><span class="idc-k">Relation</span><p>Les rules rappellent, les <a :href="withBase('/concepts/skills')">skills</a> détaillent.</p></div>
</div>
</div>
<h2 id="l-essentiel-en-2-minutes">L'essentiel en 2 minutes<a class="header-anchor" href="#l-essentiel-en-2-minutes" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Une rule est un fichier Markdown de <code class="p">.claude/rules/</code> dont le contenu est <b>injecté automatiquement</b> dans le contexte : au démarrage si elle n'a pas de <code>paths</code>, ou dès que Claude touche un fichier qui correspond à son glob. Pas d'invocation, pas de commande.</p>
<div class="lvl">
<ol class="lvl-l">
<li><code class="p">rules/git.md</code><span>pas de <code>paths</code> : toujours, dès le démarrage</span></li>
<li class="lvl-od"><code class="p">rules/symfony-api.md</code><span>injectée dès que Claude édite <code class="p">api-rest-symfony-target/src/Entity.php</code></span></li>
</ol>
<div class="lvl-to" aria-hidden="true">→</div>
<div class="lvl-r"><b>Injection contextuelle</b><span>Le glob <code class="p">api-rest-symfony-target/**</code> correspond : « Docker, TDD, Controller → Service » rejoint le contexte, en plus de <code>git.md</code></span></div>
</div>
<p>Une rule ciblée, telle qu'on l'écrit :</p><pre>---
paths:
  - "api-rest-symfony-target/**"
---
<span></span>
# Conventions Backend
<span></span>
- Commandes via `docker compose exec -T app [cmd]`
- Architecture : Controller → Service → Repository
- TDD : écrire le test avant le code</pre><p><b>Quatre faits changent la façon de concevoir une rule :</b></p>
<ol class="fct">
<li><b>Une rule à <code>paths</code> se charge au premier contact</b><span>Read, Write, Edit, ou <code>cat</code>/<code>head</code> via Bash sur un fichier correspondant, puis elle <b>reste dans le contexte</b> jusqu'à la prochaine <a :href="withBase('/reference/glossary#compaction')">compaction</a>.</span></li>
<li><b>Sans <code>paths</code>, elle coûte comme une ligne de CLAUDE.md</b><span>À chaque session. Et un <a :href="withBase('/reference/glossary#frontmatter')">frontmatter</a> YAML invalide la rend globale, sans message d'erreur.</span></li>
<li><b>C'est du contexte, pas une barrière</b><span>Une rule « lecture seule » ne bloque rien sans une règle <a :href="withBase('/reference/glossary#regles-de-permission')"><code>deny</code></a> dans <a :href="withBase('/concepts/settings')">settings.json</a>.</span></li>
<li><b>Un glob qui ne matche rien ne produit aucune erreur</b><span>La rule est simplement inactive.</span></li>
</ol>
<p class="src-note">Tout le fonctionnement (format, <a :href="withBase('/reference/glossary#scope')">portées</a> projet et utilisateur, découverte récursive, globs, symlinks, exclusions, débogage) : <a href="https://code.claude.com/docs/en/memory#path-specific-rules">documentation officielle, Memory (rules)</a>.</p>
</div>
<h2 id="bien-concevoir-ses-rules">Bien concevoir ses rules<a class="header-anchor" href="#bien-concevoir-ses-rules" aria-hidden="true">#</a></h2>
<div class="blk">
<h3 id="quand-utiliser-une-rule">Quand utiliser une rule ?<a class="header-anchor" href="#quand-utiliser-une-rule" aria-hidden="true">#</a></h3>
<p>Le critère est la <b>portée</b>, pas la longueur : une rule est attachée à une <b>zone du code</b>, une skill à une <b>procédure</b>.</p>
<div class="ask"><span class="ask-k">La question à se poser</span><p>Doit-elle être garantie ? Sinon, à quoi l'information est-elle liée ?</p></div>
<ol class="ans">
<li><span class="if">Elle doit être garantie (bloquer, formater, tester)</span><span class="then"><b><code>settings.json</code> (<code>deny</code>) ou hook</b> : pas du texte</span></li>
<li><span class="if">Une zone du code (dossier, type de fichier)</span><span class="then"><b>rule avec <code>paths</code></b></span></li>
<li><span class="if">Tout le projet, à chaque session</span><span class="then"><b>CLAUDE.md</b> (ou rule globale)</span></li>
<li><span class="if">Une tâche / procédure ponctuelle</span><span class="then"><b>skill</b> (chargée à la demande)</span></li>
</ol>
<div class="mtx">
<div class="mtx-r mtx-hd"><span>Information</span><span>Composant</span><span>Raison</span></div>
<div class="mtx-r"><span>« Pas d'adaptateurs HTTP dans <code class="p">app-react-target/</code> »</span><span><i class="w-cm">Rule ciblée</i></span><span>Liée à une zone du code</span></div>
<div class="mtx-r"><span>Formatage PSR-12</span><span><a class="w-ctl" :href="withBase('/concepts/hooks')">Hook</a> <code>PostToolUse</code> (ex. <code>php-cs-fixer</code>) ou <code>/dev:php-lint</code></span><span>Un formateur garantit, une phrase non (<a href="https://code.claude.com/docs/en/hooks-guide#auto-format-code-after-edits">exemple officiel</a>)</span></div>
<div class="mtx-r"><span>Guide de migration d'une feature</span><span><a class="w-ctx" :href="withBase('/concepts/skills')">Skill</a></span><span>Procédure ponctuelle</span></div>
<div class="mtx-r"><span>« Toujours utiliser <code>/dev:commit</code> »</span><span><i class="w-cm">Rule globale ou CLAUDE.md</i></span><span>S'applique partout</span></div>
<div class="mtx-r"><span>Chemins du projet</span><span><a class="w-cm" :href="withBase('/concepts/claude-md')">CLAUDE.md</a></span><span>Toujours chargé ; <span class="hm-t">Chez nous</span>« source unique de vérité » des chemins</span></div>
</div>
<div class="tips">
<p><b>Un sujet par fichier</b></p>
<p>Une rule = un sujet (<code>git.md</code>, <code>frontend.md</code>…), nommée d'après ce sujet : elle reste facile à cibler, à relire et à supprimer.</p>
</div>
</div>
<h2 id="la-configuration-reelle-du-projet">Nos rules<a class="header-anchor" href="#la-configuration-reelle-du-projet" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous · les 7 rules du projet de modernisation</p>
<p>Toutes rangées dans <code class="p">.claude/rules/</code>, sans sous-dossier.</p>
<div class="stt">
<div><b>7</b><span>rules</span></div>
<div><b>6</b><span>ciblées par <code>paths</code></span></div>
<div><b>1</b><span>globale (<code>git</code>)</span></div>
<div><b>15</b><span>lignes au plus</span></div>
<div><b>2</b><span>recouvrements de globs</span></div>
</div>
<div class="els">
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>legacy-readonly</code> · 10 lignes</b><span>Le legacy est en lecture seule (doublé par <code class="w">deny: Edit(/php-legacy/**)</code> dans <code>settings.json</code>)</span><em>quand Claude touche <code class="p">php-legacy/**</code></em></div>
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>symfony-api</code> · 14 lignes</b><span>Renvoie aux skills <code>sym-*</code> + 4 rappels (Docker, TDD, UUID, OpenAPI)</span><em>quand Claude touche <code class="p">api-rest-symfony-target/**</code></em></div>
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>docs</code> · 9 lignes</b><span><code>OPENAPI_SPEC</code> (<code>openapi.yaml</code>) est la source de vérité des contrats d'API</span><em>quand Claude touche <code class="p">api-rest-symfony-target/docs/**</code></em></div>
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>frontend</code> · 15 lignes</b><span>Renvoie aux skills <code>front-*</code> + 3 rappels</span><em>quand Claude touche <code class="p">app-react-target/**</code></em></div>
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>output-format</code> · 15 lignes</b><span>Langue et format des livrables</span><em>quand Claude touche <code class="p">output/**</code></em></div>
<div class="el" style="--fc:#003CBE"><b class="el-t"><code>design</code> · 8 lignes</b><span>Fichiers design Figma JSON</span><em>quand Claude touche <code class="p">output/design/**</code></em></div>
<div class="el" style="--fc:#00287F;grid-column:1/-1"><b class="el-t"><code>git</code> · 5 lignes</b><span>Seule rule globale : commits proposés via <code>/dev:commit</code></span><em>à chaque session ; <code>paths</code> : aucun (pas de frontmatter)</em></div>
</div>
</div>
<div class="tips">
<p><b>Ce qu'il faut y lire</b></p>
<ul>
<li><b>6 rules sur 7 sont ciblées</b>, aucune ne dépasse 15 lignes, et les rules liées au code <b>délèguent</b> le détail aux skills.</li>
<li><b>Les globs se recouvrent volontairement</b> : un fichier de <code class="p">api-rest-symfony-target/docs/</code> charge <code>symfony-api</code> <b>et</b> <code>docs</code>, un fichier de <code class="p">output/design/</code> charge <code>output-format</code> <b>et</b> <code>design</code>.</li>
<li><b>Les dossiers ciblés n'existent pas dans le dépôt de la stack</b> : <code class="p">api-rest-symfony-target/</code> et <code class="p">app-react-target/</code> sont créés par <code>install-stack.sh</code>, <code class="p">php-legacy/</code> est déposé par l'équipe et <code class="p">output/</code> est produit par le pipeline. Avant cela, les rules ciblées ne se déclenchent jamais, sans erreur.</li>
</ul>
</div>
</div>
<h2 id="pieges-a-connaitre">Pièges à connaître<a class="header-anchor" href="#pieges-a-connaitre" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="pit">
<div class="pit-i"><b><code>paths</code> est le seul champ lu</b><p>Dans le frontmatter d'une rule : <code>description</code> ou tout autre champ est ignoré sans erreur.</p></div>
<div class="pit-i"><b>YAML invalide = rule globale</b><p>Si le frontmatter ne se parse pas, la rule est chargée comme si elle n'avait pas de <code>paths</code>. <code class="w">claude --debug</code> affiche l'erreur.</p></div>
<div class="pit-i"><b>Après <code>/compact</code></b><p>Les rules sans <code>paths</code> reviennent avec CLAUDE.md ; celles à <code>paths</code> seulement quand Claude retouche un fichier correspondant.</p></div>
<div class="pit-i"><b>Rules user et projet se cumulent</b><p>Une rule projet apparaît après une rule user mais ne l'annule pas. Deux consignes contraires : Claude peut suivre l'une ou l'autre.</p></div>
<div class="pit-i"><b><code>*</code> couvre un niveau, <code>**</code> tous les niveaux.</b><p>Les accolades (<code>*.{ts,tsx}</code>) multiplient les motifs, dans un budget de 1 000 motifs par rule.</p></div>
<div class="pit-i"><b>Un symlink vers une cible hors projet</b><p>Il est traité comme un import externe : approbation requise, et seules les rules <b>sans</b> <code>paths</code> sont alors chargées.</p></div>
</div>
<p class="src-note">Détails et sources : <a href="https://code.claude.com/docs/en/memory#path-specific-rules">documentation officielle, Memory (rules)</a>.</p>
</div>
<h2 id="erreurs-frequentes-a-eviter">Erreurs fréquentes à éviter<a class="header-anchor" href="#erreurs-frequentes-a-eviter" aria-hidden="true">#</a></h2>
<div class="blk">
<p>Les pièges de toutes les briques, classés par gravité : <a :href="withBase('/guide/warns')">Catalogue des pièges</a>.</p>
<div class="wrn">
<h3 id="warn-001"><span class="wrn-id">WARN-001</span>Glob <code>*</code> vs <code>**</code><a class="header-anchor" href="#warn-001" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale (sémantique des globs).</p>
<p>Même piège que pour les permissions, détaillé dans <a :href="withBase('/concepts/settings#warn-003')">Settings, WARN-003</a> : dans <code>paths</code>, <code>"php-legacy/*"</code> ne couvre que le premier niveau ; écrire <code>"php-legacy/**"</code> pour inclure les sous-dossiers.</p>
</div>
<div class="wrn">
<h3 id="warn-002"><span class="wrn-id">WARN-002</span>Rule sans renfort settings<a class="header-anchor" href="#warn-002" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet (« Une rule seule peut être contournée ») ; le legacy a d'abord été protégé par la rule seule, avant l'ajout d'un <code>settings.json</code>.</p>
<p>Une rule « lecture seule » n'est que du texte : elle n'empêche pas Claude d'écrire. Le blocage vient d'un <code>deny</code> <code>Edit(/php-legacy/**)</code> dans <code>settings.json</code> : exemple complet dans <a :href="withBase('/concepts/settings#warn-002')">Settings, WARN-002</a>, même piège côté CLAUDE.md dans <a :href="withBase('/concepts/claude-md#warn-005')">CLAUDE.md, WARN-005</a>.</p>
<p>Ce <code>deny</code> couvre les outils d'écriture de Claude <b>et</b> les écritures Bash que Claude Code reconnaît : redirections (<code>&gt;</code>, <code>&gt;&gt;</code>), <code>tee</code>, <code class="w">sed -i</code>… En revanche, une commande qui écrit sans que Claude Code identifie la cible (un script Python ou Node qui ouvre ses fichiers lui-même, par exemple) passe : pour celles-là, un <a :href="withBase('/concepts/hooks')">hook</a> <code>PreToolUse</code> ou le <a :href="withBase('/reference/glossary#sandbox')">sandbox</a> (<a href="https://code.claude.com/docs/en/permissions#read-and-edit">source</a>).</p>
</div>
<div class="wrn">
<h3 id="warn-003"><span class="wrn-id">WARN-003</span>Rule trop longue<a class="header-anchor" href="#warn-003" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet : <code>symfony-api</code> est passée de 29 à 14 lignes en déléguant ses conventions aux skills (commit <code>e0b87b5</code>).</p>
<p>Une fois chargée, une rule reste dans le contexte pour toute la suite de la session : une rule volumineuse pollue le contexte en permanence.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — 80 lignes de conventions détaillées</pre><p>80 lignes qui restent en contexte pour toute la session saturent inutilement la fenêtre de contexte.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Rule courte + délégation
Charger skill `sym-api-conventions`. Rappels : Docker, TDD.</pre><p>La rule rappelle l'essentiel, la skill porte le détail. Pas de duplication.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-004"><span class="wrn-id">WARN-004</span>Glob <code>**</code> seul<a class="header-anchor" href="#warn-004" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : bonne pratique générale.</p>
<p>Un glob <code>**</code> sans préfixe de dossier revient presque à une rule globale, en moins lisible.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Injectée PARTOUT (quasi équivalent à une globale)
paths: ["**"]</pre><p>La rule est injectée pour chaque fichier de tout le projet, sans discrimination.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Ciblée
paths: ["api-rest-symfony-target/**"]</pre><p>Cibler un dossier précis limite l'injection aux fichiers réellement concernés.</p></div>
</div>
</div>
<div class="wrn">
<h3 id="warn-005"><span class="wrn-id">WARN-005</span>Path obsolète<a class="header-anchor" href="#warn-005" aria-hidden="true">#</a></h3>
<p class="wrn-o">Origine : vécu sur ce projet : à sa création, <code>legacy-readonly</code> ciblait <code>php-classified-ads-legacy/**</code> alors que le CLAUDE.md déclarait <code class="p">./php-legacy</code> (corrigé, commit <code>847ccc2</code>).</p>
<p>Si le dossier ciblé est renommé, le glob ne matche plus rien, sans aucun message d'erreur.</p>
<div class="wrn-ps">
<div class="wrn-p"><span class="wrn-k">Problème</span><pre># ❌ — Dossier renommé, rule silencieusement inactive
paths: ["php-classified-ads-legacy/**"]</pre><p>Aucune erreur visible si le glob ne matche rien. La rule est ignorée en silence.</p></div>
<div class="wrn-s"><span class="wrn-k">Solution</span><pre># ✅ — Correspond au dossier actuel
paths: ["php-legacy/**"]</pre><p>Vérifier que le path correspond au nom de dossier actuel à chaque renommage.</p></div>
</div>
</div>
</div>
<h2 id="exemples-prets-a-l-emploi">Exemples prêts à l'emploi<a class="header-anchor" href="#exemples-prets-a-l-emploi" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="exm" id="exemple-1-protection-lecture-seule">
<div class="exm-h"><span class="exm-n">1</span><div><b>Protection lecture seule</b><small>la rule explique, le <code>deny</code> bloque</small></div></div><pre>---
paths:
  - "php-legacy/**"
---
<span></span>
# Code legacy — lecture seule
<span></span>
Ce code est la référence de l'analyse : il doit rester intact pour comparer
avec l'implémentation cible. Documenter ses écarts dans `output/`, jamais ici.</pre><div class="tips">
<p><b>Double protection</b></p>
<p>L'interdiction est déjà appliquée par <code>deny</code> : la rule n'a pas à la répéter en majuscules, elle donne le <b>pourquoi</b> et l'alternative. (<span class="hm-t">Chez nous</span>la rule réelle est celle-ci, à ceci près qu'elle désigne les dossiers de sortie par leurs alias de la table PATHS : <code>SOURCE_TECHNICAL_DIR</code>, <code>FEATURE_SPECS_DIR</code>…) Le <code>settings.json</code> applique l'interdiction :</p><pre>{
  "permissions": {
    "deny": ["Edit(/php-legacy/**)"]
  }
}</pre></div>
</div>
<div class="exm" id="exemple-2-rule-globale-git">
<div class="exm-h"><span class="exm-n">2</span><div><b>Rule globale (git)</b><small><span class="hm-t">Chez nous</span><code class="p">.claude/rules/git.md</code> (sans frontmatter, donc sans <code>paths</code> : chargée à chaque session)</small></div></div><pre># Git - Conventions
<span></span>
- Ne pas lancer `git commit` : quand un commit est pertinent, proposer a l'utilisateur de taper `/dev:commit` (commande reservee a l'utilisateur).
- Exception : le launcher `/mod-migrate-feature` commite chaque lot verifie (commit soumis a `ask`).
- Format Conventional Commits : `type(scope): description`</pre><div class="tips">
<p><b>Ce qu'un réglage fait mieux</b></p>
<ul>
<li>Sans <code>paths</code>, cette rule coûte comme une ligne de CLAUDE.md : la garder courte.</li>
<li>Claude Code injecte déjà ses propres instructions de commit/PR. Si une skill maison (<code>/dev:commit</code>) les remplace, <code class="w">"includeGitInstructions": false</code> évite deux consignes concurrentes.</li>
<li>Le trailer <code>Co-Authored-By</code> se règle avec <code>attribution</code> (ex. <code>{ "commit": "", "pr": "" }</code> pour le retirer), pas avec une phrase.</li>
</ul>
<p>Voir <a href="https://code.claude.com/docs/en/settings"><code>includeGitInstructions</code>, <code>attribution</code></a> et <a :href="withBase('/concepts/settings')">Settings</a>.</p>
</div>
<div class="home">
<p class="home-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M9 22V12h6v10"></path></svg>Chez nous : notation <code>/dev/commit</code> vs <code>/dev:commit</code></p>
<p>Cet extrait reprend tel quel la rule du projet, qui écrit <b><code>/dev:commit</code></b> : la command étant dans <code class="p">.claude/commands/dev/commit.md</code>, c'est son invocation réelle (chaque sous-dossier devient un préfixe suivi de <code>:</code>). La notation <code>/dev/commit</code> est l'ancienne forme, à ne pas reproduire : voir <a href="https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name">documentation officielle, Skills</a>.</p>
</div>
</div>
<div class="exm" id="exemple-3-delegation-vers-skill">
<div class="exm-h"><span class="exm-n">3</span><div><b>Délégation vers skill</b><small><span class="hm-t">Chez nous</span>la rule réelle <code>frontend</code>, citée telle quelle</small></div></div><pre>---
paths:
  - "app-react-target/**"
---
<span></span>
# Conventions Frontend (auto-injecte)
<span></span>
Les conventions frontend completes sont definies dans les skills :
- `front-app-conventions` — Architecture, patterns, standards de code
- `front-testing-conventions` — Tests, TDD, mocking MSW
<span></span>
Rappels critiques :
- Appels HTTP directs (pas d'adaptateurs)
- Responsive obligatoire, pas de pixels hardcodes
- Consulter `OPENAPI_SPEC` (table PATHS de CLAUDE.md) avant integration</pre><div class="tips">
<p><b>Pattern de délégation</b></p>
<p>La rule rappelle 3-4 points. La skill détaille. Pas de duplication.</p>
</div>
</div>
<div class="exm" id="exemple-4-format-de-sortie">
<div class="exm-h"><span class="exm-n">4</span><div><b>Format de sortie</b><small><span class="hm-t">Chez nous</span>la rule réelle <code>output-format</code>, citée telle quelle (sans accents dans l'original)</small></div></div><pre>---
paths:
  - "output/**"
---
<span></span>
# Conventions de sortie (auto-injecte)
<span></span>
## Langue
- Tous les documents generes DOIVENT etre rediges en **francais**
- Titres, descriptions, findings, recommandations, conclusions — tout en francais
- Seuls les noms de code restent en anglais (classes, methodes, fichiers, variables)
<span></span>
## Format
- Markdown avec diagrammes Mermaid pour les flux et architectures
- Donnees structurees en tableaux Markdown (pas de listes quand un tableau est plus lisible)</pre></div>
<h3 id="exemples-de-reference">Exemples de référence<a class="header-anchor" href="#exemples-de-reference" aria-hidden="true">#</a></h3>
<div class="rfs">
<a class="rf" href="https://github.com/trailofbits/claude-code-config" style="grid-column:1/-1"><b>Trail of Bits, claude-code-config</b><span>Publie des rules personnelles par langage (<code>rules/python.md</code>, <code>typescript.md</code>, <code>rust.md</code>, <code>bash.md</code>, <code>github-actions.md</code>) : chacune cible ses fichiers via <code>paths</code> et tient en un tableau « usage → outil » (lint, formatage, tests), en complément d'un <code class="p">~/.claude/CLAUDE.md</code> court.</span></a>
</div>
</div>
<h2 id="avant-de-mettre-en-service">Avant de mettre en service<a class="header-anchor" href="#avant-de-mettre-en-service" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="chk">
<div class="chk-g"><p class="chk-h">Contenu</p><ul>
<li>Un sujet par fichier, liée à une zone du code (sinon CLAUDE.md ou skill)</li>
<li>Pas de répétition de ce qu'un <code>deny</code> ou un hook garantit déjà</li>
<li>Pas de duplication entre rule et skill</li>
<li>Rule courte ; le détail des conventions délégué à une skill (<a href="#warn-003">WARN-003</a>)</li>
<li>Instructions spécifiques et vérifiables (pas « bien formater le code »)</li>
<li>Commandes citées sous leur forme d'invocation réelle (<code>/dev:commit</code>)</li></ul></div>
<div class="chk-g"><p class="chk-h">Globs</p><ul>
<li>Globs précis et testés (<code>**</code> récursif, <code>*</code> un niveau)</li>
<li>Accolades pour plusieurs extensions (<code>*.{ts,tsx}</code>), sans multiplier les groupes</li>
<li>Pas de <code class="w">paths: ["**"]</code> (équivaut à une rule sans <code>paths</code>) (<a href="#warn-004">WARN-004</a>)</li>
<li><code>/context</code> pour les rules sans <code>paths</code> ; hook <code>InstructionsLoaded</code> pour les rules à <code>paths</code> (chargées à la demande)</li>
<li>Frontmatter YAML valide (<code class="w">claude --debug</code>), sinon la rule devient globale</li>
<li><code>paths</code> alignés sur les dossiers actuels : après un renommage, chercher l'ancien nom dans CLAUDE.md, <code>settings.json</code>, <code class="p">.claude/rules/</code> et les skills</li></ul></div>
<div class="chk-g"><p class="chk-h">Protection</p><ul>
<li>Rule "lecture seule" doublée d'un <code>deny</code> dans <a :href="withBase('/concepts/settings')"><code>settings.json</code></a></li></ul></div>
<div class="chk-g"><p class="chk-h">Organisation</p><ul>
<li>Fichier nommé d'après son sujet ; sous-dossiers possibles (découverte récursive)</li>
<li>Rules utilisateur dans <code class="p">~/.claude/rules/</code> pour les préférences personnelles</li>
<li>Symlinks si rules partagées entre projets (approbation requise si cible hors projet ; seules les rules sans <code>paths</code> s'y chargent alors)</li></ul></div>
</div>
</div>
<h2 id="pour-aller-plus-loin">Pour aller plus loin<a class="header-anchor" href="#pour-aller-plus-loin" aria-hidden="true">#</a></h2>
<div class="blk">
<div class="rfs">
<a class="rf rf-in" :href="withBase('/concepts/claude-md')"><b>CLAUDE.md</b><span>Ce qui vaut pour tout le projet, à chaque session.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/skills')"><b>Skills</b><span>Le détail vers lequel les rules renvoient.</span></a>
<a class="rf rf-in" :href="withBase('/concepts/settings')"><b>Settings</b><span>Le <code>deny</code> qui rend une interdiction effective.</span></a>
</div>
<p class="src-note">Documentation officielle : <a href="https://code.claude.com/docs/en/memory#path-specific-rules">Memory (rules)</a>. Page vérifiée avec <b>Claude Code v2.1.295</b> contre la documentation officielle le 10 octobre 2026 ; une fonctionnalité plus récente peut manquer : voir le <a href="https://code.claude.com/docs/en/changelog">journal des modifications</a>.</p>
</div>
<nav class="pn" aria-label="Pages Concepts">
<a :href="withBase('/concepts/claude-md')"><span>← Précédent</span><b>CLAUDE.md</b></a>
<a class="nx" :href="withBase('/concepts/skills')"><span>Suivant →</span><b>Skills</b></a>
</nav>
</main>
<aside class="otl" aria-label="Sur cette page">
<p class="otl-t">Sur cette page</p>
<nav class="otl-l">
<a class="cur" href="#en-bref">En bref</a>
<a href="#l-essentiel-en-2-minutes">L'essentiel en 2 minutes</a>
<a href="#bien-concevoir-ses-rules">Bien concevoir ses rules</a>
<a href="#la-configuration-reelle-du-projet">Nos rules</a>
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
